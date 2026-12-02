# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: conservative groups from inventory metadata.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
"""FR : Regrouper les poses depuis un manifeste, sans relire les FITS.

Une séance réunit des déclarations compatibles. Elle ne certifie ni l'horloge,
ni une nuit d'observation, ni la présence d'un objet mobile. Les exclusions
restent visibles et les métadonnées du rapport peuvent être privées.

EN: Group declared dates; never read FITS or assert an astronomical time scale.
A session groups compatible declarations. It certifies neither clock accuracy,
an observing night nor a moving object. Exclusions remain visible, and report
metadata may be private.
"""
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re

from .contracts import parse_declared_time

# FR : Ces valeurs déclarées définissent les groupes, même lorsqu'elles manquent.
# EN: These declared values define grouping keys, including missing values.
CONFIG_KEYS = ('OBJECT', 'INSTRUME', 'FILTER', 'BAYERPAT', 'EQMODE', 'TIMESYS',
               'GAIN', 'BITPIX', 'BUNIT', 'BSCALE', 'BZERO', 'SITELAT', 'SITELONG')
HASH_PATTERN = re.compile(r'[0-9a-f]{64}\Z')


def _reject_constant(value):
    """FR : Refuser NaN et Infinity dans le JSON. EN: Reject nonstandard numbers."""
    raise ValueError(f'Constante JSON non standard : {value}')


def load_manifest(path):
    """FR : Lire le manifeste et vérifier son schéma avant de créer une sortie.

    L'empreinte porte sur les octets lus. Une structure acceptée ne prouve pas
    que les métadonnées décrivent correctement l'instrument ou les fichiers.
    EN: Validate the supported contract before creating output files.
    The hash covers the bytes read. Accepted structure does not establish that
    metadata accurately describe the instrument or its files.
    """
    data = path.read_bytes()
    try:
        document = json.loads(data, parse_constant=_reject_constant)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError('Le manifeste doit être un document JSON UTF-8 valide.') from exc
    validate_manifest(document)
    return document, hashlib.sha256(data).hexdigest()


def validate_manifest(document):
    """FR : Contrôler types, identifiants et valeurs simples sans ouvrir les FITS.

    L'identifiant d'une unité FITS combine l'empreinte et son indice HDU.
    Cet indice commence à zéro. Une ambiguïté de structure lève ValueError.
    EN: Check types, identifiers and primitive values without opening FITS files.
    An HDU identifier combines the file hash and zero-based HDU index.
    Structural ambiguity raises ValueError.
    """
    if not isinstance(document, dict) or document.get('schema_version') != '1.0':
        raise ValueError('Schéma de manifeste non pris en charge (1.0 attendu).')
    if not isinstance(document.get('input_root'), str) or not Path(document['input_root']).is_absolute():
        raise ValueError('Le manifeste doit déclarer une racine d’archives absolue.')
    if not isinstance(document.get('files'), list):
        raise ValueError('La liste files est absente ou incorrecte.')
    if not isinstance(document.get('traversal_incidents', []), list):
        raise ValueError('La liste des incidents est incorrecte.')
    paths = set()
    for file in document['files']:
        if (not isinstance(file, dict) or not isinstance(file.get('path'), str)
                or not isinstance(file.get('status'), str)
                or file.get('status') not in {'ok', 'warning', 'error', 'changed'}
                or not isinstance(file.get('hdus'), list)):
            raise ValueError('Enregistrement de fichier incorrect.')
        if not file['path'] or file['path'] in paths:
            raise ValueError('Chemin de fichier vide ou répété dans le manifeste.')
        paths.add(file['path'])
        if file['hdus'] and not HASH_PATTERN.fullmatch(str(file.get('sha256', ''))):
            raise ValueError('Empreinte SHA-256 de fichier incorrecte.')
        indices = set()
        for hdu in file['hdus']:
            if not isinstance(hdu, dict):
                raise ValueError('Enregistrement HDU incorrect.')
            index = hdu.get('hdu_index')
            if type(index) is not int or index < 0 or index in indices:
                raise ValueError('Index HDU absent, négatif ou dupliqué.')
            indices.add(index)
            if hdu.get('frame_id') != f"{file['sha256']}:{index}":
                raise ValueError('Identifiant HDU incohérent avec son fichier.')
            meta = hdu.get('metadata')
            if (not isinstance(hdu.get('kind'), str) or not isinstance(meta, dict)
                    or not isinstance(hdu.get('dimensions_fits_order'), list)):
                raise ValueError('Métadonnées ou dimensions HDU incorrectes.')
            if any(type(v) not in (str, int, float, bool, type(None)) for v in meta.values()):
                raise ValueError('Les métadonnées doivent contenir des valeurs simples.')
            if any(isinstance(v, float) and not math.isfinite(v) for v in meta.values()):
                raise ValueError('Métadonnée numérique non finie.')
            if 'raw_cards' in hdu and (not isinstance(hdu['raw_cards'], list) or
                                      any(not isinstance(c, dict) for c in hdu['raw_cards'])):
                raise ValueError('Les cartes brutes doivent être une liste de cartes JSON.')


def check_session_output(manifest, output, document):
    """FR : Garder une sortie nouvelle en dehors des archives déclarées.

    Ce contrôle examine des chemins ; il ne lit aucun pixel ni en-tête FITS.
    EN: Keep a new output outside the declared archive location.
    This check examines paths but reads no FITS pixels or headers.
    """
    manifest = manifest.resolve(strict=True)
    if output.is_symlink() or getattr(output, 'is_junction', lambda: False)():
        raise ValueError('La sortie ne peut pas être un lien ou une jonction.')
    output = output.resolve()
    source = Path(document['input_root']).resolve()
    if source == output or source in output.parents or output in source.parents:
        raise ValueError('La sortie doit rester distincte et extérieure aux archives déclarées.')
    if output.exists() or output == manifest:
        raise ValueError('La sortie existe déjà : choisir un nouveau dossier.')
    return output


def _exposure(value):
    """FR : Garder une durée positive finie déclarée. EN: Keep a declared duration.

    FR : Une valeur inconnue reste None ; elle ne contribue pas comme un zéro.
    EN: An unknown value stays None rather than contributing a measured zero.
    """
    try:
        return value if type(value) in (int, float) and math.isfinite(value) and value > 0 else None
    except OverflowError:
        return None


def group_sessions(document, gap_seconds=1800):
    """FR : Regrouper par configuration, dossier, date déclarée et interruptions.

    gap_seconds est en secondes. Seul un intervalle strictement supérieur coupe
    la séance. Les heures sont interprétées sans conversion d'échelle de temps.
    EN: Group by configuration, directory, declared date and temporal gaps.
    gap_seconds uses seconds. Only a strictly larger gap splits a session.
    Timestamp differences are computed without time-scale conversion.
    """
    validate_manifest(document)
    if type(gap_seconds) not in (int, float) or not math.isfinite(gap_seconds) or gap_seconds <= 0:
        raise ValueError('Le seuil d’interruption doit être un nombre positif fini, en secondes.')
    buckets, excluded, file_events, seen = defaultdict(list), [], [], set()
    for file in sorted(document['files'], key=lambda f: f['path']):
        if file['status'] != 'ok':
            file_events.append({'path': file['path'], 'reason': f"file_{file['status']}"})
        for hdu in file['hdus']:
            # FR : Chaque unité est retenue ou exclue avec une raison explicite.
            # Une unité répétée n'ajoute pas une nouvelle pose indépendante.
            # EN: Every HDU is retained or excluded with an explicit reason.
            # A repeated HDU does not add an independent exposure.
            ref = {'path': file['path'], 'hdu_index': hdu['hdu_index'], 'frame_id': hdu['frame_id']}
            reason = None
            dimensions = hdu['dimensions_fits_order']
            if file['status'] != 'ok':
                reason = f"file_{file['status']}"
            elif hdu['kind'] != 'image_2d_candidate':
                reason = 'not_individual_2d_candidate'
            elif len(dimensions) != 2 or any(type(d) is not int or d <= 0 for d in dimensions):
                reason = 'invalid_dimensions'
            elif hdu['frame_id'] in seen:
                reason = 'duplicate_frame'
            else:
                try:
                    time = parse_declared_time(hdu['metadata'].get('DATE-OBS'))
                except ValueError:
                    reason = 'missing_invalid_or_unsupported_date'
            if reason:
                excluded.append(dict(ref, reason=reason))
                continue
            seen.add(hdu['frame_id'])
            meta = hdu['metadata']
            config = {key: meta.get(key) for key in CONFIG_KEYS}
            # FR : Garder le dossier parent ; des identités inconnues dans deux
            # dossiers ne suffisent pas à former une seule séance.
            # EN: Always retain the parent directory: unknown identities cannot
            # merge across folders.
            config['directory'] = str(PurePosixPath(file['path']).parent)
            config['dimensions_fits_order'] = dimensions
            config['declared_date'] = time.date().isoformat()
            key = json.dumps(config, sort_keys=True, ensure_ascii=False, allow_nan=False)
            frame = dict(ref, date_obs_raw=meta.get('DATE-OBS'),
                         exptime_seconds_declared=_exposure(meta.get('EXPTIME')))
            buckets[key].append((time, frame))
    sessions = []
    for key, frames in sorted(buckets.items()):
        frames.sort(key=lambda item: (item[0], item[1]['frame_id'], item[1]['path']))
        chunks = [[]]
        for item in frames:
            if chunks[-1] and (item[0] - chunks[-1][-1][0]).total_seconds() > gap_seconds:
                chunks.append([])
            chunks[-1].append(item)
        for chunk in chunks:
            config = json.loads(key)
            members = [item[1] for item in chunk]
            gaps = [(b[0] - a[0]).total_seconds() for a, b in zip(chunk, chunk[1:])]
            exposures = [m['exptime_seconds_declared'] for m in members]
            known = [v for v in exposures if v is not None]
            missing = len(exposures) - len(known)
            # FR : Une date civile n'est pas nécessairement une nuit astronomique.
            # EN: A calendar date does not necessarily describe an observing night.
            flags = ['time_semantics_unverified', 'declared_calendar_date_not_observing_night']
            if config['TIMESYS'] is None:
                flags.append('missing_timesys')
            if any(config[key] in (None, '') for key in ('OBJECT', 'INSTRUME', 'FILTER', 'BAYERPAT', 'EQMODE')):
                flags.append('incomplete_configuration')
            if missing:
                flags.append('incomplete_exposure_sum')
            duplicate_times = sum(g == 0 for g in gaps)
            if duplicate_times:
                flags.append('duplicate_timestamps')
            identity = json.dumps({'method': 'sessions-1.0', 'configuration': config,
                                   'members': [m['frame_id'] for m in members]},
                                  sort_keys=True, ensure_ascii=False)
            sessions.append({'session_id': hashlib.sha256(identity.encode()).hexdigest(),
                             'configuration': config, 'frame_count': len(members), 'frames': members,
                             'first_time_raw': members[0]['date_obs_raw'],
                             'last_time_raw': members[-1]['date_obs_raw'],
                             'timestamp_span_seconds': (chunk[-1][0] - chunk[0][0]).total_seconds(),
                             'largest_gap_seconds': max(gaps, default=0),
                             # FR : Séparer somme connue et total entièrement déclaré.
                             # EN: Separate the known sum from a fully declared total.
                             'known_exposure_sum_seconds': sum(known) if known else None,
                             'total_exposure_seconds_declared': sum(known) if not missing else None,
                             'unknown_exposure_count': missing, 'duplicate_timestamp_count': duplicate_times,
                             'flags': flags, 'time_validated': False})
    sessions.sort(key=lambda item: (item['first_time_raw'], item['session_id']))
    hdus = sum(len(f['hdus']) for f in document['files'])
    summary = {'input_files': len(document['files']), 'input_hdus': hdus,
               'grouped_hdus': sum(s['frame_count'] for s in sessions),
               'excluded_hdus': len(excluded), 'session_count': len(sessions),
               'exclusion_reasons': dict(Counter(e['reason'] for e in excluded)),
               'file_incidents': len(file_events),
               'inventory_traversal_incidents': len(document.get('traversal_incidents', []))}
    # FR : Vérifier la comptabilité des unités, pas leur validité scientifique.
    # EN: Check HDU accounting, not scientific validity.
    assert summary['input_hdus'] == summary['grouped_hdus'] + summary['excluded_hdus']
    return {'session_schema_version': '1.0',
            'parameters': {'gap_seconds': gap_seconds, 'split_declared_date': True,
                           'separate_directories': True, 'time_conversion': 'none'},
            'sessions': sessions, 'excluded': excluded, 'file_events': file_events, 'summary': summary}
