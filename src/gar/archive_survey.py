# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Fouille reprenable des seules copies locales, avec registre de couverture.

Les chemins sources sont des étiquettes : ils ne servent jamais à ouvrir les
archives originales. Chaque ligne garde son état et la raison d'un refus.
La fin d'un traitement ne qualifie ni l'horloge, ni les mesures, ni une identité.

EN: Resumable, local-copy-only archive survey with an explicit coverage ledger.

Inventory source paths are identifiers, never filesystem inputs. Only copies
named by local worksets can be opened. This exploratory orchestration does not
qualify an instrument clock, astrometry, identification or scientific fitness.
"""
from collections import Counter, defaultdict
import hashlib
import inspect
import json
import math
from pathlib import Path, PureWindowsPath
import re
from time import perf_counter

from astropy.io import fits
import numpy as np

from . import __version__
from .astrometry import local_path
from .contracts import parse_declared_time
from .workset import digest
from .archive_provenance import SourceResolver, normalize_source, normalize_source_map, resolve_copy_source
from .archive_load_budget import (DEFAULT_MAXIMUM_LOAD_BYTES, assess_window_load,
                                  normalize_capabilities, validate_budget)


SURVEY_VERSION = '1.0'
SESSION_GAP_SECONDS = 1800
SHA256 = re.compile(r'[0-9a-f]{64}\Z')


def _json_bytes(value):
    """FR : Sérialiser de façon stable, sans NaN. EN: Stable JSON, without NaN."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      allow_nan=False, separators=(',', ':')).encode('utf-8')


def _identity(value):
    """FR : Identifier un contenu JSON. EN: Identify canonical JSON content."""
    return hashlib.sha256(_json_bytes(value)).hexdigest()


def _save(path, value):
    """FR : Remplacer via un fichier voisin. EN: Replace through a sibling file.

    FR : Ce remplacement ne promet pas une sauvegarde contre une panne disque.
    EN: Replacement alone does not promise durability against disk failure.
    """
    temporary = path.with_suffix(path.suffix + '.tmp')
    with temporary.open('w', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
    temporary.replace(path)


def _read(path):
    """FR : Lire un JSON local déjà confiné. EN: Read already-confined local JSON."""
    return json.loads(path.read_text(encoding='utf-8'))


def _normal(path):
    """FR : Comparer les étiquettes Windows. EN: Compare Windows-style labels."""
    return str(path).replace('\\', '/').rstrip('/').casefold()


def _records(document):
    """FR : Accepter l'ancien inventaire et le manifeste public 1.0.

    Un fichier peut décrire plusieurs HDU : chacun devient une ligne suivie.
    HDU désigne une unité d'en-tête et de données dans un FITS.
    EN: Accept the initial header inventory and the public inventory 1.0.
    Each image/header-data unit (HDU) receives its own tracked record.
    """
    records = []
    if isinstance(document, list):
        for index, item in enumerate(document):
            if not isinstance(item, dict) or not isinstance(item.get('path'), str):
                raise ValueError('Ligne d’inventaire sans chemin relatif.')
            hdu = item.get('hdu', 0)
            if type(hdu) is not int or hdu < 0:
                raise ValueError('Indice HDU d’inventaire incorrect.')
            records.append(dict(record_id=f'R{index:07}', path=item['path'],
                hdu_index=hdu, kind=item.get('kind', 'unknown'), metadata=item,
                historical_sha256=item.get('sha256'),
                inventory_status=item.get('status', 'unknown')))
            if 'source_identifier' in item:
                # FR : Même vide, une déclaration explicite doit être conservée.
                # EN: Even an empty explicit declaration must reach validation.
                records[-1]['source_identifier'] = item['source_identifier']
    elif isinstance(document, dict) and document.get('schema_version') == '1.0':
        for file in document.get('files', []):
            path = file.get('path')
            normalize_source(path)
            if PureWindowsPath(path).anchor:
                raise ValueError('Le chemin du manifeste structuré doit être relatif à input_root.')
            hdus = file.get('hdus') or [dict(hdu_index=None, kind='no_image_hdu', metadata={})]
            for hdu in hdus:
                root = document.get('input_root', '')
                source = str(PureWindowsPath(root) / file['path']) if root else file['path']
                records.append(dict(record_id=f'R{len(records):07}', path=file['path'],
                    hdu_index=hdu.get('hdu_index'),
                    kind=hdu.get('kind', 'unknown'), metadata=hdu.get('metadata', {}),
                    historical_sha256=file.get('sha256'),
                    inventory_status=file.get('status', 'unknown')))
                if root:
                    records[-1]['source_identifier'] = source
    else:
        raise ValueError('Inventaire exploratoire ou manifeste 1.0 attendu.')
    return records


def _admissible(record):
    """FR : Filtrer la déclaration, pas les pixels. EN: Filter declarations only."""
    return (record['inventory_status'] in ('header_read', 'ok') and
            record['kind'] in ('individual_candidate', 'image_2d_candidate') and
            type(record['hdu_index']) is int)


def _copy_index(workset_paths, base):
    """FR : Indexer les copies autorisées et vérifier leur empreinte SHA-256.

    EN: Index declared local copies and check their SHA-256 content hashes.
    FR : Une copie manquante reste une anomalie consignée, sans recherche ailleurs.
    EN: A missing copy stays a recorded issue; no other location is searched.
    """
    index, watched, issues = defaultdict(list), {}, []
    for name in sorted(set(map(str, workset_paths))):
        wp = local_path(name, base)
        watched[str(wp)] = digest(wp)
        workset = _read(wp)
        if workset.get('workset_schema_version') != '1.0' or workset.get('success') is not True:
            raise ValueError('Un workset local n’est pas complet ou compatible.')
        for number, entry in enumerate(workset.get('files', [])):
            if not isinstance(entry.get('source'), str) or not entry['source']:
                raise ValueError('Identifiant source absent du workset.')
            expected = entry.get('sha256_copy', '')
            if not isinstance(expected, str) or not SHA256.fullmatch(expected):
                raise ValueError('Empreinte de copie incorrecte dans le workset.')
            if not isinstance(entry.get('local_copy'), str):
                raise ValueError('Chemin de copie manquant dans le workset.')
            # FR : Confiner le chemin avant toute lecture de son contenu.
            # EN: Confine the path before reading its content.
            cp = local_path(wp.parent / entry['local_copy'], base)
            try:
                actual = digest(cp)
                if actual != expected:
                    raise ValueError('Empreinte de copie différente.')
                watched[str(cp)] = actual
                index[_normal(entry['source'])].append(dict(local_copy=str(cp),
                    sha256=actual, workset_path=str(wp), workset_file_index=number))
            except (OSError, ValueError) as exc:
                issues.append(dict(workset_path=str(wp), file_index=number,
                                   source_identifier=entry['source'], reason=str(exc)))
    return index, watched, issues


def _find_copies(record, index, source_map=None):
    """FR : Résoudre une origine exacte. EN: Resolve an exact declared origin."""
    decision = resolve_copy_source(record, index, source_map)
    return index.get(decision['source_identifier'], []) if decision['status'] == 'matched' else []


def _plain_hdus(copy, *, decode=False):
    """FR : Ouvrir sans écriture ; décoder les pixels seulement sur demande.

    EN: Open read-only; decode image scaling only when explicitly requested.
    """
    # FR : Refuser les enveloppes gzip/zip avant un éventuel décompresseur.
    # EN: Reject gzip/zip wrappers before any implicit decompression.
    with Path(copy).open('rb') as stream:
        if stream.read(8) != b'SIMPLE  ':
            raise ValueError('FITS standard non compressé requis pour le budget préparé.')
    return fits.open(copy, mode='readonly', memmap=False, lazy_load_hdus=True,
                     do_not_scale_image_data=not decode)


def _storage_descriptor(hdu):
    """FR : Décrire le stockage sans lire les pixels. EN: Describe storage only."""
    # FR : GroupsHDU hérite de PrimaryHDU, mais son stockage diffère d'une image.
    # EN: GroupsHDU inherits PrimaryHDU but does not use this image-storage model.
    if type(hdu) not in (fits.PrimaryHDU, fits.ImageHDU):
        raise ValueError('HDU image standard non compressé requis pour le budget préparé.')
    header = hdu.header
    if header.get('PCOUNT', 0) != 0 or header.get('GCOUNT', 1) != 1:
        raise ValueError('Paramètres de groupe incompatibles avec une image standard.')
    shape = [header.get('NAXIS2'), header.get('NAXIS1')]
    if header.get('NAXIS') != 2 or any(type(n) is not int or n <= 0 for n in shape):
        raise ValueError('Dimensions natives 2D entières positives requises.')
    scale, zero = header.get('BSCALE', 1), header.get('BZERO', 0)
    if any(type(n) not in (int, float) or not math.isfinite(n) for n in (scale, zero)):
        raise ValueError('Mise à l’échelle FITS finie requise.')
    return dict(dimensions=shape, bitpix=header.get('BITPIX'), compressed=False,
                bscale=scale, bzero=zero)


def _header_metadata(copy, hdu_index):
    """FR : Lire en-tête et dimensions, sans pixels. EN: Read header/shape only."""
    with _plain_hdus(copy) as hdus:
        hdu = hdus[hdu_index]
        descriptor = _storage_descriptor(hdu)
        header = hdu.header
        if header.get('STACKCNT', 1) not in (None, 1):
            raise ValueError('Empilement déclaré : pas une pose individuelle.')
        keys = ('GARSYNTH', 'DATE-OBS', 'OBJECT', 'INSTRUME', 'FILTER', 'BAYERPAT', 'EXPTIME',
                'EXPOSURE', 'EQMODE', 'TIMESYS', 'SITELAT', 'SITELONG', 'BITPIX', 'BSCALE', 'BZERO')
        meta = {key: header.get(key) for key in keys}
        # FR : Ces métadonnées restent dans le rapport local privé.
        # EN: These header metadata remain in the private local report.
        return meta, descriptor['dimensions']


def _prepare_records(records, index, source_map=None):
    """FR : Relier chaque ligne à une copie vérifiée, sans repli par nom.

    EN: Link every record to a verified copy, without filename fallback.
    FR : L'empreinte et l'indice HDU évitent de traiter deux fois les mêmes pixels.
    EN: Content hash plus HDU index prevent processing identical image data twice.
    """
    frames, by_hash = [], {}
    resolver = SourceResolver(index, source_map)
    for row in records:
        row.update(status='unavailable', reason='local_copy_unavailable', frame_ids=[])
        if not _admissible(row):
            row.update(status='unsupported', reason='not_an_individual_2d_candidate')
            continue
        provenance = resolver.resolve(row)
        row['copy_provenance'] = provenance
        if provenance['status'] != 'matched':
            row.update(status=provenance['status'], reason=provenance['reason'])
            continue
        copies = index[provenance['source_identifier']]
        hashes = {copy['sha256'] for copy in copies}
        if len(hashes) > 1:
            row.update(status='refused', reason='ambiguous_local_copies')
            continue
        if not copies:
            continue
        copy = sorted(copies, key=lambda item: item['local_copy'])[0]
        historical = row['historical_sha256']
        if historical is not None and historical != copy['sha256']:
            row.update(status='refused', reason='historical_hash_mismatch')
            continue
        identity = (copy['sha256'], row['hdu_index'])
        if identity in by_hash:
            frame = by_hash[identity]
            frame['inventory_record_ids'].append(row['record_id'])
            row.update(status='pending', reason='verified_local_copy', frame_ids=[frame['frame_id']],
                       duplicate_of=frame['inventory_record_ids'][0])
            continue
        try:
            meta, dimensions = _header_metadata(copy['local_copy'], row['hdu_index'])
        except (OSError, ValueError, IndexError, KeyError, TypeError) as exc:
            row.update(status='refused', reason='copy_not_usable', error=str(exc))
            continue
        frame_id = f"{copy['sha256']}:{row['hdu_index']}"
        frame = dict(copy, frame_id=frame_id, hdu_index=row['hdu_index'],
            copy_provenance=dict(provenance),
            inventory_record_ids=[row['record_id']], inventory_path=row['path'],
            dimensions=dimensions, declared_time=meta.get('DATE-OBS'),
            pixel_mode='bayer' if meta.get('BAYERPAT') else 'mono',
            bayer=meta.get('BAYERPAT'), metadata=meta, windows=[], status='pending',
            clock_qualified=False, astrometry_qualified=False,
            historical_hash_checked=historical is not None)
        frames.append(frame)
        by_hash[identity] = frame
        row.update(status='pending', reason='verified_local_copy', frame_ids=[frame_id])
    return frames


def _date(value):
    """FR : Lire l'heure déclarée, sans la qualifier. EN: Parse declared time only."""
    try:
        return parse_declared_time(value)
    except (ValueError, TypeError):
        return None


def _sessions(frames):
    """FR : Grouper selon configuration, date déclarée et coupures temporelles.

    EN: Group by configuration, declared date and temporal gaps.
    FR : Une heure inconnue isole sa pose ; elle n'est pas inventée.
    EN: A frame with unknown time is isolated; no timestamp is fabricated.
    """
    buckets = defaultdict(list)
    for frame in frames:
        meta = frame['metadata']
        date = _date(frame['declared_time'])
        parent = _normal(frame['inventory_path']).rsplit('/', 1)[0]
        # FR : Un site variable limite l'identification, pas la recherche en pixels.
        # EN: Site variation limits identification, not the pixel search itself.
        key = dict(directory=parent, dimensions=frame['dimensions'],
                   **{name: meta.get(name) for name in
                      ('OBJECT', 'INSTRUME', 'FILTER', 'BAYERPAT', 'EXPTIME', 'EQMODE', 'TIMESYS')})
        key['declared_date'] = date.date().isoformat() if date else None
        if date is None:
            key['unknown_time_frame'] = frame['frame_id']
        buckets[_identity(key)].append(frame)
    sessions = []
    for key, members in sorted(buckets.items()):
        members.sort(key=lambda f: (f['declared_time'] or '', f['frame_id']))
        chunks = [[]]
        for frame in members:
            if chunks[-1]:
                previous = _date(chunks[-1][-1]['declared_time'])
                current = _date(frame['declared_time'])
                if previous and current and (current-previous).total_seconds() > SESSION_GAP_SECONDS:
                    chunks.append([])
            chunks[-1].append(frame)
        for chunk in chunks:
            sid = _identity([key, [f['frame_id'] for f in chunk]])
            epoch = _date(chunk[0]['declared_time'])
            for frame in chunk:
                frame['session_id'] = sid
                date = _date(frame['declared_time'])
                frame['session_time_seconds'] = (date-epoch).total_seconds() if date and epoch else None
            sites = {_identity([f['metadata'].get('SITELAT'), f['metadata'].get('SITELONG')]) for f in chunk}
            sessions.append(dict(session_id=sid, frames=chunk,
                declared_site_variants=len(sites), clock_qualified=False,
                grouping='exploratory_configuration_date_gap',
                site_variation_is_not_a_pixel_veto=True))
    return sessions


def _windows(sessions, window_size, overlap):
    """FR : Découper avec recouvrement, y compris la fin. EN: Include the tail.

    FR : Une fenêtre contient au plus window_size poses ; overlap est en poses.
    EN: A window contains at most window_size frames; overlap counts frames.
    """
    windows = []
    for session in sessions:
        frames = session['frames']
        starts = list(range(0, max(1, len(frames)-window_size+1), window_size-overlap))
        if len(frames) > window_size and starts[-1] != len(frames)-window_size:
            starts.append(len(frames)-window_size)
        for start in starts:
            chunk = frames[start:start+window_size]
            wid = 'W' + _identity([session['session_id'], [f['frame_id'] for f in chunk]])[:24]
            windows.append(dict(window_id=wid, session_id=session['session_id'], frames=chunk))
    return windows


def _sources_signature(detector):
    """FR : Signer le paquet et le processeur. EN: Fingerprint package/callback.

    FR : Même une modification de commentaire interdit la reprise précédente.
    EN: Even a comment edit invalidates a previous resume signature.
    """
    sources = {p.name: digest(p) for p in sorted(Path(__file__).parent.glob('*.py'))}
    try:
        implementation = inspect.getsource(detector)
    except (OSError, TypeError):
        implementation = repr(getattr(detector, '__code__', type(detector)))
    return dict(package_sources=sources, callback_module=detector.__module__,
                callback_name=detector.__qualname__, callback_source=_identity(implementation))


def _preflight_load(frames, capabilities=None, maximum_load_bytes=DEFAULT_MAXIMUM_LOAD_BYTES):
    """FR : Contrôler tous les en-têtes avant le premier tableau de pixels.

    EN: Check all headers before allocating the first image array.
    FR : Le budget estime le chargement, pas le pic mémoire du traitement entier.
    EN: The budget estimates loading, not peak memory of the entire pipeline.
    """
    descriptors = []
    for frame in frames:
        meta, shape = _header_metadata(frame['local_copy'], frame['hdu_index'])
        if shape != frame['dimensions']:
            raise ValueError('Dimensions de copie différentes du plan de fenêtre.')
        previous = frame.get('metadata', {})
        for key in ('BITPIX', 'BSCALE', 'BZERO'):
            if key in previous and meta.get(key) != previous[key]:
                raise ValueError('Format de copie différent du plan de fenêtre.')
        descriptors.append(dict(dimensions=shape, bitpix=meta['BITPIX'], compressed=False,
                                bscale=meta['BSCALE'] if meta['BSCALE'] is not None else 1,
                                bzero=meta['BZERO'] if meta['BZERO'] is not None else 0))
    return assess_window_load(descriptors, capabilities=capabilities,
                              maximum_load_bytes=maximum_load_bytes) | dict(descriptors=descriptors)


def _load_images(frames, capabilities=None, maximum_load_bytes=DEFAULT_MAXIMUM_LOAD_BYTES):
    """FR : Revalider puis charger les copies natives. EN: Recheck, then load.

    FR : Les tableaux copiés survivent à la fermeture des fichiers en lecture seule.
    EN: Copied arrays remain usable after the read-only files have been closed.
    """
    decision = _preflight_load(frames, capabilities, maximum_load_bytes)
    if decision['status'] != 'accepted':
        raise ValueError('Chargement refusé : '+decision['reason'])
    images = []
    for frame, expected in zip(frames, decision['descriptors']):
        with _plain_hdus(frame['local_copy'], decode=True) as hdus:
            hdu = hdus[frame['hdu_index']]
            if _storage_descriptor(hdu) != expected:
                raise ValueError('En-tête modifié après le contrôle de chargement.')
            image = np.asarray(hdu.data)
            if image.ndim != 2 or list(image.shape) != frame['dimensions']:
                raise ValueError('Dimensions de copie différentes du plan de fenêtre.')
            images.append(image.copy())
    return images


def _times(frames):
    """FR : Secondes déclarées depuis la première pose. EN: Declared seconds.

    FR : Retourner None si une heure manque ou si l'ordre n'est pas strict.
    EN: Return None for missing times or non-strict temporal ordering.
    """
    dates = [_date(f['declared_time']) for f in frames]
    if any(date is None for date in dates):
        return None
    seconds = [(date-dates[0]).total_seconds() for date in dates]
    return seconds if all(b > a for a, b in zip(seconds, seconds[1:])) else None


def _candidate_valid(candidate, frame_ids):
    """FR : Vérifier famille, poses et pixels finis. EN: Validate native records."""
    if not isinstance(candidate, dict) or not isinstance(candidate.get('kind'), str):
        raise ValueError('Candidat sans famille.')
    points = candidate.get('points')
    if not isinstance(points, list) or not points:
        raise ValueError('Candidat sans mesures natives.')
    for point in points:
        if point.get('frame_id') not in frame_ids:
            raise ValueError('Mesure liée à une pose hors de la fenêtre.')
        for name in ('x', 'y'):
            value = point.get(name)
            if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value):
                raise ValueError('Coordonnée native de candidat incorrecte.')


def _deduplicate(candidates):
    """FR : Réunir prudemment les occurrences de fenêtres qui se recouvrent.

    Cette opération n'identifie pas un objet et ne prouve pas une trajectoire.
    EN: Conservative window-occurrence reconciliation, not object identification.
    """
    merged = []
    for candidate in candidates:
        matched = None
        for old in merged:
            if candidate['kind'] != old['kind'] or candidate.get('session_id') != old.get('session_id'):
                continue
            if candidate['kind'] == 'streak':
                a, b = old['points'], candidate['points']
                agrees = (len(a) == len(b) and {p['frame_id'] for p in a} == {p['frame_id'] for p in b}
                    and all(any(p['frame_id'] == q['frame_id'] and math.hypot(p['x']-q['x'], p['y']-q['y']) <= 1
                                for q in b) for p in a))
            else:
                left = {p['frame_id']: p for p in old['points']}
                shared = [(left[p['frame_id']], p) for p in candidate['points'] if p['frame_id'] in left]
                required = 1 if len(candidate['points']) == len(old['points']) == 1 else 2
                agrees = len(shared) >= required and all(math.hypot(a['x']-b['x'], a['y']-b['y']) <= 1 for a, b in shared)
            if agrees:
                matched = old
                break
        if matched is None:
            old = dict(candidate)
            old['points'] = list(candidate['points'])
            old['window_ids'] = [candidate['window_id']]
            old['occurrence_count'] = 1
            merged.append(old)
        else:
            present = {p['frame_id'] for p in matched['points']}
            # FR : Garder le repère de la première fenêtre. Les points natifs
            # restent utiles ; les coordonnées alignées d'un autre repère, non.
            # EN: Keep the first window's reference. Extra native points remain
            # useful, but another window's aligned coordinates are incompatible.
            additions = [dict(p) for p in candidate['points'] if p['frame_id'] not in present]
            if candidate.get('reference_frame_id') != matched.get('reference_frame_id'):
                for point in additions:
                    point.pop('aligned_x', None)
                    point.pop('aligned_y', None)
                matched['aligned_display_complete'] = False
            matched['points'].extend(additions)
            matched['window_ids'].append(candidate['window_id'])
            matched['occurrence_count'] += 1
    for candidate in merged:
        candidate['candidate_id'] = 'C' + _identity([candidate['kind'], candidate.get('session_id'),
            sorted((p['frame_id'], round(p['x'], 3), round(p['y'], 3)) for p in candidate['points'])])[:24]
    return merged


def _summarize(result):
    """FR : Compter les états sans déduire une sensibilité. EN: Count coverage.

    FR : Sans réponses indépendantes, aucun taux de récupération n'est mesuré.
    EN: Without independent truth, no recovery or false-alert rate is measured.
    """
    rows, frames = result['inventory_records'], result['frames']
    states = Counter(row['status'] for row in rows)
    reasons = Counter(row['reason'] for row in rows)
    profiles = sorted({p for frame in frames for p in frame.get('profile_states', {})})
    profile_coverage = {p: dict(Counter(frame.get('profile_states', {}).get(p, 'not_processed')
                                      for frame in frames)) for p in profiles}
    result['summary'] = dict(inventory_records=len(rows),
        distinct_inventory_paths=len({row['path'] for row in rows}),
        inventory_states=dict(sorted(states.items())), inventory_reasons=dict(sorted(reasons.items())),
        local_unique_frames=len(frames), analysed_unique_frames=sum(f['status'] == 'analysed' for f in frames),
        partial_unique_frames=sum(f['status'] == 'partial' for f in frames),
        session_count=len(result['sessions']), window_count=len(result['windows']),
        candidate_count=len(result['candidates']),
        candidate_occurrences=sum(c['occurrence_count'] for c in result['candidates']),
        candidate_kinds=dict(Counter(c['kind'] for c in result['candidates'])),
        profile_frame_states=profile_coverage,
        all_inventory_records_accounted_for=sum(states.values()) == len(rows),
        archive_fully_analysed=bool(rows) and all(row['status'] == 'analysed' for row in rows),
        science_fitness_passed=False, natural_positive_validated=False,
        recovery_rate=None, false_alert_rate=None,
        rate_limit='No independent truth for the archive; candidate counts are not false-alert rates.')


def run_archive_survey(inventory_path, workset_paths, output, base, *,
                       window_size=8, overlap=4, resume=False, detector=None, source_map=None,
                       maximum_load_bytes=DEFAULT_MAXIMUM_LOAD_BYTES):
    """FR : Examiner les copies admissibles et conserver l'état de chaque ligne.

    Le processeur reçoit des tableaux natifs, des secondes déclarées et des
    identifiants. Une heure inconnue interdit les recherches temporelles seules.
    Un état « analysé » décrit les recherches configurées, pas tous les mobiles.

    EN: Survey every admissible verified local copy and account for every record.

    ``detector(images, times_seconds, frame_ids, metadata=frames)`` consumes at
    most ``window_size`` native arrays. It returns JSON-native ``candidates``,
    ``diagnostics`` and optional ``frames_models``. Unknown or nonmonotonic times
    are represented by None; only non-temporal searches remain possible then.
    """
    if type(window_size) is not int or window_size < 1 or window_size > 64:
        raise ValueError('Taille de fenêtre entière entre 1 et 64 attendue.')
    if type(overlap) is not int or not 0 <= overlap < window_size:
        raise ValueError('Recouvrement entier inférieur à la fenêtre attendu.')
    if detector is None:
        from .archive_processing import process_window
        detector = process_window
    # FR : Refuser une configuration incompatible avant la lecture des entrées.
    # EN: Reject incompatible configuration before reading any input file.
    capabilities = normalize_capabilities(getattr(detector, 'archive_load_capabilities', None))
    maximum_load_bytes = validate_budget(maximum_load_bytes)
    if window_size > capabilities['maximum_frames']:
        raise ValueError('Taille de fenêtre supérieure à la capacité déclarée du processeur.')
    ip = local_path(inventory_path, base)
    out = local_path(output, base)
    if out.exists() and not resume:
        raise ValueError('Choisir une nouvelle sortie ou demander explicitement la reprise.')
    records = _records(_read(ip))
    index, watched, copy_issues = _copy_index(workset_paths, base)
    watched[str(ip)] = digest(ip)
    source_map = normalize_source_map(source_map)
    frames = _prepare_records(records, index, source_map)
    sessions = _sessions(frames)
    windows = _windows(sessions, window_size, overlap)
    parameters = dict(window_size=window_size, overlap=overlap,
        source_map=source_map, copy_provenance_policy='exact-or-explicit-v1',
        maximum_load_bytes=maximum_load_bytes, load_capabilities=capabilities,
        load_budget_policy='decoded-inputs-preflight-v1',
        session_gap_seconds=SESSION_GAP_SECONDS, input_mode='local_verified_copies_only',
        pixel_coordinate_origin='zero_based_native', clock_qualified=False,
        deduplication='same_kind_session_two_shared_native_points_within_one_pixel; singletons_one_point')
    sources = _sources_signature(detector)
    # FR : La reprise exige les mêmes octets, paramètres et sources Python.
    # EN: Resuming requires identical input bytes, parameters and Python sources.
    signature = _identity(dict(version=SURVEY_VERSION, program_version=__version__,
        parameters=parameters, inputs=watched, sources=sources))
    checkpoint_path = out/'checkpoint.json'
    if out.exists():
        if not checkpoint_path.is_file():
            raise ValueError('Sortie existante sans point de reprise.')
        checkpoint = _read(checkpoint_path)
        if checkpoint.get('signature') != signature:
            raise ValueError('Entrées, paramètres ou code différents : reprise refusée.')
    else:
        out.mkdir(parents=True)
        (out/'windows').mkdir()
        checkpoint = dict(survey_version=SURVEY_VERSION, signature=signature,
                          status='running', completed_windows={})
        _save(checkpoint_path, checkpoint)
    result = dict(survey_version=SURVEY_VERSION, program_version=__version__, signature=signature,
        status='running', parameters=parameters, inventory_path=str(ip),
        input_sha256=watched, copy_issues=copy_issues, inventory_records=records,
        source_signature=sources,
        frames=frames, candidates=[], windows=[],
        # FR : Une absence de balise fictive ne prouve pas une observation réelle.
        # EN: Missing synthetic labels do not establish a real observation.
        input_kind=('synthetic' if frames and all(f['metadata'].get('GARSYNTH') is True for f in frames)
                    else 'unclassified_local_copies'),
        sessions=[{key: value for key, value in s.items() if key != 'frames'} |
                  dict(frame_ids=[f['frame_id'] for f in s['frames']]) for s in sessions],
        external_sources_accessed=False, network_requested=False,
        clock_qualified=False, science_fitness_passed=False, inputs_unchanged=None)
    report_path = out/'survey.json'
    occurrences = []
    try:
        for window in windows:
            wid = window['window_id']
            frame_ids = [f['frame_id'] for f in window['frames']]
            path = out/'windows'/(wid+'.json')
            cached = checkpoint['completed_windows'].get(wid)
            if cached:
                # FR : Une fenêtre conservée est relue seulement après son empreinte.
                # EN: A cached window is read only after its content hash is checked.
                safe = local_path(path, base)
                if digest(safe) != cached['sha256']:
                    raise ValueError('Résultat intermédiaire modifié : reprise refusée.')
                record = _read(safe)
                if record.get('window_id') != wid or record.get('frame_ids') != frame_ids:
                    raise ValueError('Résultat intermédiaire lié à une autre fenêtre.')
            else:
                started = perf_counter()
                record = dict(window_id=wid, session_id=window['session_id'],
                    frame_ids=frame_ids, candidates=[], diagnostics={}, status='running')
                try:
                    for frame in window['frames']:
                        if digest(Path(frame['local_copy'])) != frame['sha256']:
                            raise ValueError('Une copie a changé avant son analyse.')
                    record['load_preflight'] = _preflight_load(window['frames'], capabilities, maximum_load_bytes)
                    if record['load_preflight']['status'] != 'accepted':
                        raise ValueError('Chargement refusé : '+record['load_preflight']['reason'])
                    images = _load_images(window['frames'], capabilities, maximum_load_bytes)
                    try:
                        data = detector(images, _times(window['frames']), frame_ids,
                                        metadata=window['frames'])
                    finally:
                        del images
                    if not isinstance(data, dict) or not isinstance(data.get('candidates'), list):
                        raise ValueError('Réponse du processeur de fenêtre incorrecte.')
                    if any(key in data for key in ('window_id', 'session_id', 'frame_ids')):
                        raise ValueError('Le processeur ne peut pas remplacer l’identité de la fenêtre.')
                    for candidate in data['candidates']:
                        _candidate_valid(candidate, frame_ids)
                    # FR : JSON refuse les nombres non finis et objets non sérialisables.
                    # EN: JSON rejects nonfinite numbers and nonserializable objects.
                    _json_bytes(data)
                    status = data.get('status', 'analysed')
                    if status not in ('analysed', 'partial', 'refused'):
                        raise ValueError('État de couverture de fenêtre incorrect.')
                    record.update(data, status=status)
                except (OSError, ValueError, IndexError, KeyError, TypeError, RuntimeError) as exc:
                    record.update(status='refused', error=f'{type(exc).__name__}: {exc}')
                record['elapsed_seconds'] = perf_counter()-started
                _save(path, record)
                checkpoint['completed_windows'][wid] = dict(path=str(path.relative_to(out)), sha256=digest(path))
                _save(checkpoint_path, checkpoint)
            models = record.get('frames_models', {})
            profile_states = {name: info['status'] for name, info in record.get('diagnostics', {}).items()
                              if isinstance(info, dict) and info.get('status') in ('complete', 'partial', 'unavailable')}
            for frame in window['frames']:
                frame['windows'].append(dict(window_id=wid, status=record['status'], profile_states=profile_states))
                if frame['frame_id'] in models and 'model' not in frame:
                    frame['model'] = models[frame['frame_id']]
            for candidate in record['candidates']:
                value = dict(candidate, window_id=wid, session_id=window['session_id'])
                value.setdefault('models_by_frame', models)
                value.setdefault('reference_frame_id', next((model.get('reference_frame_id') for model in models.values()
                                                            if model.get('reference_frame_id')), None))
                by_id = {frame['frame_id']: frame for frame in window['frames']}
                value['points'] = [dict(point, window_time_seconds=point.get('time_seconds'),
                                       time_seconds=by_id[point['frame_id']]['session_time_seconds'])
                                   for point in candidate['points']]
                value.setdefault('review_status', 'to_review')
                value.setdefault('reasons', ['exploratory_signal'])
                value.setdefault('identification', dict(status='unidentified', externally_queried=False))
                occurrences.append(value)
            result['windows'].append({k: v for k, v in record.items() if k not in ('candidates', 'frames_models')} |
                                     dict(candidate_count=len(record['candidates']), result_path=str(path)))
            result['candidates'] = _deduplicate(occurrences)
            _update_frame_states(result)
            _summarize(result)
            _save(report_path, result)
        for name, expected in watched.items():
            if digest(Path(name)) != expected:
                raise ValueError('Une entrée a changé pendant la fouille.')
        if _sources_signature(detector) != sources:
            raise ValueError('Le code a changé pendant la fouille.')
        result.update(status='complete', inputs_unchanged=True)
        _update_frame_states(result)
        _summarize(result)
        checkpoint['status'] = 'complete'
        _save(checkpoint_path, checkpoint)
        _save(report_path, result)
    except BaseException as exc:
        # FR : Conserver aussi l'état lors d'une interruption demandée au clavier.
        # EN: Preserve progress even when a keyboard interruption ends the run.
        result.update(status='interrupted', error=f'{type(exc).__name__}: {exc}', inputs_unchanged=None)
        _update_frame_states(result)
        _summarize(result)
        _save(report_path, result)
        raise
    return result


def _update_frame_states(result):
    """FR : Reporter les états des fenêtres sur poses et lignes d'inventaire.

    EN: Propagate window coverage back to frames and inventory records.
    FR : Une réussite partielle ne masque pas les autres fenêtres refusées.
    EN: Partial success does not conceal refused overlapping windows.
    """
    frames = {f['frame_id']: f for f in result['frames']}
    for frame in frames.values():
        statuses = [w['status'] for w in frame['windows']]
        frame['status'] = ('analysed' if statuses and all(s == 'analysed' for s in statuses)
                           else 'partial' if any(s in ('analysed', 'partial') for s in statuses)
                           else 'refused' if statuses else 'pending')
        profiles = {p for window in frame['windows'] for p in window.get('profile_states', {})}
        frame['profile_states'] = {}
        for profile in sorted(profiles):
            states = [window.get('profile_states', {}).get(profile, 'unavailable') for window in frame['windows']]
            frame['profile_states'][profile] = ('complete' if all(s == 'complete' for s in states)
                else 'partial' if any(s in ('complete', 'partial') for s in states) else 'unavailable')
    for row in result['inventory_records']:
        if row['frame_ids']:
            status = frames[row['frame_ids'][0]]['status']
            row.update(status=status, reason=dict(analysed='available_windows_processed',
                partial='some_windows_refused', refused='all_windows_refused',
                pending='not_processed_yet')[status])
