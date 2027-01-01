# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Préparer un rejeu depuis des copies vérifiées, sans l'exécuter.
EN: Prepare a replay from verified copies without executing it. File hashes
establish byte equality, not astronomical identity, astrometry or UTC accuracy.
External source paths remain labels throughout this module.
"""
from copy import deepcopy
import math
from pathlib import Path, PureWindowsPath

from .contracts import parse_declared_time
from .registration import PARAMETERS, CRITERIA
from .archive_processing import PROCESSING_PARAMETERS
from .archive_survey import SESSION_GAP_SECONDS

DEFAULTS = {'PCOUNT': 0, 'GCOUNT': 1, 'BSCALE': 1, 'BZERO': 0, 'STACKCNT': 1}
KEYS = ('SIMPLE', 'BITPIX', 'NAXIS', 'NAXIS1', 'NAXIS2', 'PCOUNT', 'GCOUNT',
        'BSCALE', 'BZERO', 'OBJECT', 'INSTRUME', 'FILTER', 'BAYERPAT', 'EXPTIME',
        'EQMODE', 'TIMESYS', 'GAIN', 'DATE-OBS', 'STACKCNT')
REQUIRED = ('SIMPLE', 'BITPIX', 'NAXIS', 'NAXIS1', 'NAXIS2', 'OBJECT',
            'INSTRUME', 'FILTER', 'EXPTIME', 'DATE-OBS')
CONFIGURATION = tuple(k for k in KEYS if k != 'DATE-OBS')


def finite_number(value):
    """FR : Refuser booléens et dépassements. EN: Reject booleans and overflows."""
    try:
        return type(value) in (int, float) and math.isfinite(value)
    except (ValueError, OverflowError):
        return False


def selected_identity(selection):
    """FR : Conserver huit identités ordonnées, HDU0 seulement.
    EN: Retain eight ordered identities, primary HDU0 only. No filename,
    target position or time is used as a substitute for a content hash.
    """
    ids = selection.get('frame_ids')
    if (not isinstance(ids, list) or len(ids) != 8 or any(not isinstance(i, str) for i in ids) or len(set(ids)) != 8
            or selection.get('reference_frame_id') != ids[0]
            or any(not isinstance(selection.get(k), str) or not selection[k]
                   for k in ('context', 'window_id', 'session_id'))):
        raise ValueError('Sélection de huit poses requise. / Eight-frame selection required.')
    for fid in ids:
        if (not isinstance(fid, str) or len(fid) != 66 or not fid.endswith(':0')
                or any(c not in '0123456789abcdef' for c in fid[:64])):
            raise ValueError('Identité primaire SHA-256:0 requise. / Primary SHA-256:0 identity required.')
    return ids.copy()


def cached_header(entry):
    """FR : Projeter les cartes utiles, sans perdre de doublon pertinent.
    EN: Project relevant cached cards without hiding relevant duplicate keys.
    COMMENT and HISTORY cards are not acquisition parameters.
    """
    hdus = [h for h in entry.get('hdus', []) if h.get('hdu_index') == 0]
    if len(hdus) != 1 or hdus[0].get('type') != 'PrimaryHDU':
        raise ValueError('HDU primaire en cache requis. / Cached primary HDU required.')
    values = {}
    for card in hdus[0]['cards']:
        key = card['keyword']
        if key in KEYS:
            if key in values:
                raise ValueError('Carte pertinente répétée. / Repeated relevant card.')
            values[key] = card['value']
    return {key: values.get(key, DEFAULTS.get(key)) for key in KEYS}


def resolve_copies(selection, worksets):
    """FR : Résoudre uniquement dans la liste explicite des worksets.
    EN: Resolve only within the explicit workset list. Order worksets first,
    then local paths lexically; retain aliases without changing the selection.
    This function constructs paths lexically and performs no filesystem read.
    """
    ids = selected_identity(selection)
    wanted = {fid[:64] for fid in ids}
    choices = {sha: [] for sha in wanted}
    for order, workset in enumerate(worksets):
        document = workset['document']
        if (not isinstance(document, dict) or document.get('workset_schema_version') != '1.0'
                or document.get('success') is not True or not isinstance(document.get('files'), list)):
            raise ValueError('Workset complet requis. / Complete workset required.')
        for index, item in enumerate(document['files']):
            sha = item.get('sha256_copy')
            if not isinstance(sha, str) or sha not in wanted:
                continue
            if item.get('sha256_before') != sha or item.get('sha256_after') != sha:
                raise ValueError('Empreintes de copie incohérentes. / Inconsistent copy hashes.')
            relative = item.get('local_copy')
            if (not isinstance(relative, str) or not relative or '\x00' in relative
                    or PureWindowsPath(relative).drive or relative.startswith(('/', '\\'))
                    or any(p in ('.', '..', '') for p in relative.replace('\\', '/').split('/'))):
                raise ValueError('Chemin relatif simple requis. / Simple relative path required.')
            path = str(Path(workset['path']).parent / Path(relative.replace('\\', '/')))
            choices[sha].append(dict(path=path, sha256=sha, hdu=0,
                workset_path=str(workset['path']), workset_file_index=index,
                workset_order=order, cached_header=cached_header(item)))
    result = []
    for fid in ids:
        candidates = sorted(choices[fid[:64]], key=lambda c: (c['workset_order'], c['path']))
        if not candidates:
            raise ValueError('Copie explicite introuvable. / Explicit copy not found.')
        chosen = candidates[0]
        if any(c['cached_header'] != chosen['cached_header'] for c in candidates):
            raise ValueError('Métadonnées des alias incohérentes. / Inconsistent alias metadata.')
        aliases = [dict(path=c['path'], workset_path=c['workset_path'],
                        workset_file_index=c['workset_file_index']) for c in candidates]
        result.append(dict(chosen, frame_id=fid, aliases=aliases))
    return result


def check_header(actual, expected):
    """FR : Compatibilité déclarée, sans décoder un pixel.
    EN: Declared compatibility without decoding a pixel. Structural checks
    and metadata equality are preparation guards, not changed detection gates.
    """
    reasons = []
    for key in REQUIRED:
        if actual.get(key) is None:
            reasons.append('missing_' + key)
    if any(actual.get(k) != expected.get(k) for k in KEYS):
        reasons.append('cached_header_differs')
    if actual.get('SIMPLE') is not True or type(actual.get('NAXIS')) is not int or actual['NAXIS'] != 2:
        reasons.append('primary_2d_required')
    if type(actual.get('BITPIX')) is not int or actual['BITPIX'] not in (8, 16, 32, 64, -32, -64):
        reasons.append('invalid_BITPIX')
    if any(type(actual.get(k)) is not int or actual[k] <= 0 for k in ('NAXIS1', 'NAXIS2')):
        reasons.append('invalid_dimensions')
    elif actual['NAXIS1'] * actual['NAXIS2'] > PROCESSING_PARAMETERS['maximum_native_pixels']:
        reasons.append('historical_native_pixel_budget_exceeded')
    if actual.get('PCOUNT') != 0 or actual.get('GCOUNT') != 1 or actual.get('STACKCNT') not in (None, 1):
        reasons.append('individual_standard_image_required')
    for key in ('BSCALE', 'BZERO', 'EXPTIME'):
        value = actual.get(key)
        if (not finite_number(value)
                or (key == 'EXPTIME' and value <= 0)):
            reasons.append('invalid_' + key)
    if any(not isinstance(actual.get(k), str) or not actual[k].strip()
           for k in ('OBJECT', 'INSTRUME', 'FILTER')):
        reasons.append('acquisition_labels_missing')
    try:
        parse_declared_time(actual.get('DATE-OBS'))
    except (TypeError, ValueError):
        reasons.append('declared_time_unreadable')
    return reasons


def assemble_contract(selection, frames, source_pins):
    """FR : Sceller seulement si les huit vérifications sont conformes.
    EN: Seal only when all eight checks conform. Parsed times retain their
    declared scale; no UTC inference or model admission occurs here.
    """
    ids = selected_identity(selection)
    if [f['frame_id'] for f in frames] != ids:
        raise ValueError('Ordre des copies modifié. / Copy order changed.')
    if any(name not in source_pins for name in ('src/gar/replay_contract.py',
            'src/gar/registration.py', 'src/gar/archive_processing.py')):
        raise ValueError('Sources du rejeu requises. / Replay sources required.')
    reasons = []
    for frame in frames:
        if frame['reasons']:
            reasons.append(dict(frame_id=frame['frame_id'], reasons=frame['reasons'].copy()))
        if (frame.get('hdu') != 0 or frame.get('sha256') != frame['frame_id'][:64]
                or frame.get('sha256_before') != frame.get('sha256')
                or frame.get('sha256_after') != frame.get('sha256')
                or frame.get('header_opened') is not True):
            reasons.append(dict(frame_id=frame['frame_id'], reason='incomplete_copy_verification'))
        if isinstance(frame.get('header'), dict):
            domain = check_header(frame['header'], frame['header'])
            if domain:
                reasons.append(dict(frame_id=frame['frame_id'], reasons=domain))
    headers = [f.get('header') for f in frames]
    times = None
    if all(isinstance(h, dict) for h in headers):
        for key in CONFIGURATION:
            if any(h.get(key) != headers[0].get(key) for h in headers[1:]):
                reasons.append(dict(reason='configuration_varies', keyword=key))
        try:
            parsed = [parse_declared_time(h.get('DATE-OBS')) for h in headers]
            gaps = [(b-a).total_seconds() for a, b in zip(parsed, parsed[1:])]
            if (any(g <= 0 or g > SESSION_GAP_SECONDS for g in gaps)
                    or any(t.date() != parsed[0].date() for t in parsed)):
                reasons.append(dict(reason='declared_time_order_date_or_gap'))
            else:
                times = [(t-parsed[0]).total_seconds() for t in parsed]
        except (TypeError, ValueError):
            reasons.append(dict(reason='declared_time_unreadable'))
    else:
        reasons.append(dict(reason='incomplete_header_checks'))
    result = dict(schema='gar-local-replay-preparation-1', status='blocked' if reasons else 'ready_for_future_replay',
        selection=deepcopy(selection), frames=deepcopy(frames), blocking_reasons=reasons,
        clock_qualified=False, absolute_astrometry_qualified=False, matrix_revalidated=False,
        pixels_decoded=False, fit_performed=False, new_candidate_search=False, COM01_executed=False)
    if reasons:
        return result, None
    contract = dict(schema='gar-local-replay-contract-1', status='sealed_not_executed',
        selection=deepcopy(selection), frames=[dict(frame_id=f['frame_id'], path=f['path'],
            sha256=f['sha256'], hdu=0, header=f['header'], seconds_declared=times[i]) for i, f in enumerate(frames)],
        operations=['gar.registration.detect', 'gar.archive_processing.fit_registration'],
        reference_frame_id=ids[0], reference_policy='fixed_first_selected_frame',
        registration_parameters=deepcopy(PARAMETERS), criteria=deepcopy(CRITERIA),
        processing_parameters=deepcopy(PROCESSING_PARAMETERS), source_pins=deepcopy(source_pins),
        execution_limits=dict(max_frames=8, max_seconds=600, process_memory_bytes=4*1024**3,
            minimum_free_ram_bytes=1024**3, minimum_free_disk_bytes=3*1024**3),
        old_results_replaced=False, clock_qualified=False, absolute_astrometry_qualified=False,
        image_processing_authorized_by_this_file=False, new_candidate_search=False,
        COM01_authorized=False, next_step_required=True)
    return result, contract
