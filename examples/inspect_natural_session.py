# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Observer huit époques d'une séance locale, sans chercher de mobile.

Les heures restent déclarées, les vues interpolées servent seulement à regarder.
La complétude est relative à l'inventaire fourni ; aucune identité, vitesse ou
qualification scientifique n'est déduite d'une animation.
EN: Inspect eight epochs of a local session without searching for moving objects.
Times remain declared, interpolated views are for display only, and completeness
is relative to the supplied inventory. An animation establishes neither an
identity, a speed nor scientific qualification. Real outputs remain private.
"""
from pathlib import Path, PureWindowsPath
import argparse
from collections import defaultdict
import csv
import ctypes
from datetime import datetime, timedelta
import hashlib
import importlib.util
import importlib.metadata
import json
import math
import os
import re
import shutil
import stat
import sys
import warnings

# FR : Charger le code de cette copie, avant un paquet installé ailleurs.
# EN: Prefer this checkout's source to a package installed in another checkout.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from astropy.io import fits
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy.ndimage import affine_transform

from gar.astrometry import local_path
from gar.archive_processing import fit_registration
from gar.contracts import parse_declared_time
from gar.registration import detect, CRITERIA, PARAMETERS
import gar
from gar import registration as registration_source, archive_processing as processing_source


GIB = 1024**3
MIB = 1024**2
MAXIMUM_LOAD_BYTES = 256 * MIB
CONFIG_KEYS = ('OBJECT', 'INSTRUME', 'FILTER', 'BAYERPAT', 'EXPTIME', 'EXPOSURE',
               'GAIN', 'EQMODE', 'TIMESYS', 'BITPIX', 'BSCALE', 'BZERO')
MATCH_KEYS = (*CONFIG_KEYS, 'DATE-OBS', 'NAXIS1', 'NAXIS2')
SHA256 = re.compile(r'[0-9a-f]{64}\Z')


def _unique(pairs):
    """FR : Ne jamais écraser une clé répétée. EN: Reject repeated JSON keys."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Repeated JSON key: ' + key)
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError('Non-finite JSON constant: ' + value)


def _safe(path, base, *, regular=False):
    """FR : Frontière lexicale, liens/reparse, puis garde historique local_path.
    Aucun chemin source d'archive n'est passé ici. Les parents sont vérifiés
    avant la lecture ; ce contrôle n'est pas une isolation contre tout accès
    concurrent malveillant.
    EN: Check lexical containment and reparse points before local_path. Archive
    source identifiers never enter this function. This is not race-free OS isolation.
    """
    local = Path(os.path.abspath(os.fspath(base))) / 'local'
    path = Path(path)
    if not path.is_absolute():
        path = Path(base) / path
    path = Path(os.path.abspath(os.fspath(path)))
    if local not in path.parents:
        raise ValueError('All inputs and outputs must be beneath the working directory local/.')
    for part in (*reversed(path.parents), path):
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(info.st_mode)
                or getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError('Links, junctions and reparse points are refused.')
    checked = local_path(path, local)
    if regular and not stat.S_ISREG(checked.lstat().st_mode):
        raise ValueError('A regular local file is required.')
    return checked


def _digest(path):
    """FR : Empreinte des octets, sans décodage. EN: Hash bytes without decoding."""
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def _read_json(path):
    raw = path.read_bytes()
    document = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=_unique,
                          parse_constant=_reject_constant)
    def finite(value):
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError('Non-finite JSON number.')
        if isinstance(value, dict):
            for child in value.values():
                finite(child)
        elif isinstance(value, list):
            for child in value:
                finite(child)
    finite(document)
    return document, hashlib.sha256(raw).hexdigest()


def _label(value):
    """FR : Étiquette lexicale Windows, jamais sondée. EN: Never probe this label."""
    if not isinstance(value, str) or not value.strip() or '\0' in value:
        raise ValueError('A nonempty source identifier is required.')
    text = value.replace('\\', '/').rstrip('/')
    if any(part in ('.', '..') for part in text.split('/')):
        raise ValueError('Source labels cannot contain dot traversals.')
    return text.casefold()


def _cards(entry):
    """FR : Lire les cartes primaires conservées, pas le FITS.
    EN: Read retained primary cards, not the FITS file. Repeated science or
    geometry keywords refuse; repeated COMMENT/HISTORY cards are not metadata.
    """
    hdus = entry.get('hdus')
    if (not isinstance(hdus, list) or not hdus or not isinstance(hdus[0], dict)
            or hdus[0].get('hdu_index', 0) != 0):
        raise ValueError('Primary workset cards are required.')
    cards = hdus[0].get('cards')
    if not isinstance(cards, list):
        raise ValueError('Workset primary cards must be a list.')
    result = {}
    for card in cards:
        if not isinstance(card, dict) or not isinstance(card.get('keyword'), str):
            raise ValueError('Malformed workset card.')
        key = card['keyword']
        if key in (*MATCH_KEYS, 'NAXIS', 'GARSYNTH', 'STACKCNT'):
            if key in result:
                raise ValueError('Repeated primary metadata keyword: ' + key)
            result[key] = card.get('value')
    return result


def quantile_indices(n):
    """FR : Huit indices à base zéro, fixés avant pixels.
    EN: Eight zero-based indices fixed before reading pixels; no result-based choice.
    """
    if type(n) is not int or n < 8:
        raise ValueError('At least eight frames are required.')
    return [math.floor(k * (n - 1) / 7 + .5) for k in range(8)]


def estimate_loading(shape):
    """FR : Huit plans float64 d'UNE pose, en octets ; pas un pic mesuré.
    EN: Eight float64 planes for ONE frame in bytes, not measured process peak RAM.
    """
    if (not isinstance(shape, (list, tuple)) or len(shape) != 2
            or any(type(n) is not int or n < 64 or n % 2 for n in shape)):
        raise ValueError('Even native 2D dimensions, at least 64 per axis, are required.')
    return 8 * shape[0] * shape[1] * 8


def select_session(inventory_rows, workset_document, *, workset_path, base, source_root_label):
    """FR : Réconcilier les ensembles avant de choisir la séance la plus longue.
    La racine explicitement fournie sert seulement d'étiquette Windows : aucune
    dérivation ni recherche de suffixe. Chaque association exige l'identifiant
    complet reconstruit, sans sonder le chemin source.
    EN: Reconcile sets before selecting the longest session. The explicitly
    supplied Windows root is only a label: no derivation or suffix search.
    Require complete reconstructed identity without probing the source path.
    """
    if not isinstance(inventory_rows, list) or not inventory_rows:
        raise ValueError('The initial inventory must be a nonempty list of flat records.')
    root = _label(source_root_label)
    if not isinstance(source_root_label, str) or not PureWindowsPath(source_root_label).is_absolute():
        raise ValueError('An absolute lexical Windows source root label is required.')
    if (not isinstance(workset_document, dict)
            or workset_document.get('workset_schema_version') != '1.0'
            or workset_document.get('success') is not True
            or not isinstance(workset_document.get('files'), list)):
        raise ValueError('A complete workset 1.0 is required.')
    copies = {}
    copy_paths = set()
    for entry in workset_document['files']:
        if not isinstance(entry, dict):
            raise ValueError('Malformed workset entry.')
        source = _label(entry.get('source'))
        if source in copies:
            raise ValueError('Repeated or colliding source identifier.')
        hashes = [entry.get(name) for name in ('sha256_before', 'sha256_copy', 'sha256_after')]
        if any(not isinstance(h, str) or not SHA256.fullmatch(h) for h in hashes) or len(set(hashes)) != 1:
            raise ValueError('Workset source/copy hashes must agree.')
        name = entry.get('local_copy')
        if (not isinstance(name, str) or not name or Path(name).is_absolute()
                or PureWindowsPath(name).drive or '..' in PureWindowsPath(name).parts):
            raise ValueError('A relative local-copy path is required.')
        copy = _safe(Path(workset_path).parent / name, base)
        if copy in copy_paths:
            raise ValueError('Repeated local copy.')
        copy_paths.add(copy)
        copies[source] = dict(local_copy=str(copy), sha256=hashes[0], metadata=_cards(entry))
    rows, seen, exclusions = [], set(), []
    for i, row in enumerate(inventory_rows):
        if not isinstance(row, dict):
            raise ValueError('Every inventory row must be an object.')
        path = _label(row.get('path'))
        hdu = row.get('hdu', 0)
        if type(hdu) is not int or hdu < 0 or (path, hdu) in seen:
            raise ValueError('Invalid or repeated inventory identity.')
        seen.add((path, hdu))
        if (hdu != 0 or row.get('status') not in ('header_read', 'ok')
                or row.get('kind') not in ('individual_candidate', 'image_2d_candidate')):
            exclusions.append(dict(record_id=i, reason='not_admissible_individual_primary'))
            continue
        if PureWindowsPath(path).is_absolute():
            if not path.startswith(root + '/'):
                raise ValueError('Absolute inventory identity is outside the declared source root.')
            relative = path[len(root) + 1:]
            source = path
        else:
            if ':' in path or path.startswith('/') or '//' in path:
                raise ValueError('Canonical relative inventory path required.')
            relative = path
            source = root + '/' + path
        if 'source_identifier' in row and _label(row['source_identifier']) != source:
            raise ValueError('Explicit source identity conflicts with root and inventory path.')
        rows.append((i, row, relative, source))
    groups = defaultdict(list)
    for i, row, path, source in rows:
        parent = row.get('group', path.rsplit('/', 1)[0] if '/' in path else '')
        if not isinstance(parent, str):
            raise ValueError('Inventory group must be text.')
        copy = copies.get(source)
        reason = None
        if copy is None:
            reason = 'local_copy_unavailable'
            metadata = row
        else:
            metadata = copy['metadata']
            if any(row[key] != metadata.get(key) for key in MATCH_KEYS if key in row):
                reason = 'inventory_workset_metadata_mismatch'
            if row.get('sha256') is not None and row['sha256'] != copy['sha256']:
                reason = 'inventory_workset_hash_mismatch'
        try:
            date = parse_declared_time(row.get('DATE-OBS'))
        except (ValueError, TypeError):
            exclusions.append(dict(record_id=i, reason='invalid_declared_time'))
            continue
        shape = [row.get('NAXIS2'), row.get('NAXIS1')]
        try:
            estimate_loading(shape)
        except ValueError:
            exclusions.append(dict(record_id=i, reason='invalid_dimensions'))
            continue
        key = json.dumps([parent.casefold(), shape, date.date().isoformat(),
                          [row.get(k) for k in CONFIG_KEYS]], sort_keys=True, allow_nan=False)
        frame = dict(record_id=i, inventory_path=row['path'], source_identifier=source,
                     local_copy=copy['local_copy'] if copy else None,
                     sha256=copy['sha256'] if copy else None, metadata=metadata,
                     dimensions=shape, declared_time=row['DATE-OBS'], selection_refusal=reason)
        groups[key].append((date, frame))
    candidates, selected = [], []
    for key, members in sorted(groups.items()):
        # FR : Seules les cohortes représentées par une copie exacte intéressent
        # ce lot ; leurs membres manquants restent cependant dans la séance.
        # EN: Limit this lot to cohorts represented by an exact local identity,
        # while retaining every missing inventoried member of those cohorts.
        if not any(member[1]['local_copy'] is not None for member in members):
            continue
        members.sort(key=lambda x: (x[0], _label(x[1]['inventory_path'])))
        chunks = [[]]
        for date, frame in members:
            if chunks[-1] and (date - chunks[-1][-1][0]).total_seconds() > 1800:
                chunks.append([])
            chunks[-1].append((date, frame))
        for chunk in chunks:
            frames = [frame for _, frame in chunk]
            dates = [date for date, _ in chunk]
            sid = hashlib.sha256((key + json.dumps([f['inventory_path'] for f in frames])).encode()).hexdigest()
            reasons = sorted({f['selection_refusal'] for f in frames if f['selection_refusal']})
            if len(frames) < 8:
                reasons.append('fewer_than_eight_frames')
            if any(b <= a for a, b in zip(dates, dates[1:])):
                reasons.append('non_strict_declared_times')
            if len({f['sha256'] for f in frames if f['sha256']}) != len(frames):
                reasons.append('duplicate_or_missing_content_hash')
            if len({json.dumps([f['metadata'].get(k) for k in CONFIG_KEYS], sort_keys=True,
                               allow_nan=False) for f in frames if f['local_copy'] is not None}) > 1:
                reasons.append('workset_configuration_varies_within_inventory_cohort')
            # FR : Aucun membre manquant n'est retiré pour rendre la séance admissible.
            # EN: Never drop a missing member to make a session appear complete.
            duration = (dates[-1] - dates[0]).total_seconds()
            candidates.append(dict(session_id=sid, frame_count=len(frames),
                                   declared_duration_seconds=duration, refusal_reasons=reasons))
            if not reasons:
                selected.append((-duration, key, sid, frames))
    if not selected:
        raise ValueError('No complete concordant session with at least eight frames is available.')
    _, _, sid, frames = min(selected, key=lambda item: item[:3])
    # FR : L'égalité est aussi inverse : une copie supplémentaire dans la
    # composante temporelle choisie interdit de déclarer cette séance complète.
    # Ne pas revenir à une autre séance après ce contrôle du choix déjà fixé.
    # EN: Equality is bidirectional: an extra copy in the chosen temporal
    # component prevents completeness. Do not fall back after this fixed choice.
    chosen_sources = {f['source_identifier'] for f in frames}
    parents = {source.rsplit('/', 1)[0] for source in chosen_sources}
    config = [frames[0]['metadata'].get(k) for k in CONFIG_KEYS]
    chosen_date = parse_declared_time(frames[0]['declared_time']).date()
    related = []
    for source, copy in copies.items():
        meta = copy['metadata']
        if (source.rsplit('/', 1)[0] not in parents
                or [meta.get(k) for k in CONFIG_KEYS] != config
                or [meta.get('NAXIS2'), meta.get('NAXIS1')] != frames[0]['dimensions']
                or meta.get('NAXIS') != 2 or meta.get('STACKCNT', 1) not in (None, 1)):
            continue
        try:
            date = parse_declared_time(meta.get('DATE-OBS'))
        except (ValueError, TypeError) as exc:
            raise ValueError('A related workset copy has an unclassifiable declared time.') from exc
        if date.date() == chosen_date:
            related.append((date, source))
    related.sort()
    chunks = [[]]
    for date, source in related:
        if chunks[-1] and (date - chunks[-1][-1][0]).total_seconds() > 1800:
            chunks.append([])
        chunks[-1].append((date, source))
    intersecting = [{source for _, source in chunk} for chunk in chunks
                    if chosen_sources.intersection(source for _, source in chunk)]
    if len(intersecting) != 1 or intersecting[0] != chosen_sources:
        raise ValueError('Workset and inventory identities differ in the selected session.')
    return dict(session_id=sid, frames=frames, epoch_indices=quantile_indices(len(frames)),
                session_candidates=candidates, coverage=dict(inventory_rows=len(inventory_rows),
                admissible_inventory_rows=len(rows), selected_session_frames=len(frames),
                excluded_records=exclusions, complete_relative_to_inventory=True,
                physical_archive_completeness_established=False), source_paths_accessed=False)


def resource_snapshot(path):
    """FR : Ressources disponibles, pas réservées ni pic mémoire mesuré.
    EN: Available resources, neither reserved memory nor measured peak usage.
    Unknown RAM refuses the run instead of silently assuming sufficient memory.
    """
    available = None
    if sys.platform == 'win32':
        class MemoryStatus(ctypes.Structure):
            _fields_ = [('length', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [
                (name, ctypes.c_ulonglong) for name in ('total', 'available', 'page_total',
                'page_available', 'virtual_total', 'virtual_available', 'extended')]
        status = MemoryStatus()
        status.length = ctypes.sizeof(status)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            available = int(status.available)
    else:
        try:
            available = os.sysconf('SC_AVPHYS_PAGES') * os.sysconf('SC_PAGE_SIZE')
        except (ValueError, OSError, AttributeError):
            pass
    return dict(disk_free_bytes=shutil.disk_usage(path).free,
                available_memory_bytes=available, process_peak_measured=False)


def _resource_check(snapshot, estimate):
    if (type(snapshot.get('disk_free_bytes')) is not int
            or snapshot['disk_free_bytes'] < 3 * GIB + 512 * MIB):
        raise ValueError('Insufficient or unknown disk reserve (3 GiB + 512 MiB).')
    if (type(snapshot.get('available_memory_bytes')) is not int
            or snapshot['available_memory_bytes'] < estimate + GIB):
        raise ValueError('Insufficient or unknown available physical memory.')
    if estimate > MAXIMUM_LOAD_BYTES:
        raise ValueError('Eight-plane loading estimate exceeds 256 MiB.')


def _open(path, *, decode):
    with path.open('rb') as stream:
        if stream.read(8) != b'SIMPLE  ':
            raise ValueError('Ordinary uncompressed primary FITS required.')
    return fits.open(path, mode='readonly', memmap=False, lazy_load_hdus=True,
                     do_not_scale_image_data=not decode)


def _descriptor(hdu):
    header = hdu.header
    if (type(hdu) is not fits.PrimaryHDU or header.get('NAXIS') != 2
            or header.get('PCOUNT', 0) != 0 or header.get('GCOUNT', 1) != 1
            or header.get('STACKCNT', 1) not in (None, 1)):
        raise ValueError('An ordinary individual primary 2D image is required.')
    shape = [header.get('NAXIS2'), header.get('NAXIS1')]
    estimate_loading(shape)
    if header.get('BITPIX') not in (8, 16, 32, 64, -32, -64):
        raise ValueError('Unsupported BITPIX.')
    if any(type(header.get(k, default)) not in (int, float)
           or not math.isfinite(header.get(k, default)) for k, default in (('BSCALE', 1), ('BZERO', 0))):
        raise ValueError('Finite FITS scaling is required.')
    return dict(dimensions=shape, bitpix=header['BITPIX'], bscale=header.get('BSCALE', 1),
                bzero=header.get('BZERO', 0),
                metadata={k: header.get(k) for k in MATCH_KEYS},
                synthetic=header.get('GARSYNTH') is True)


def _read_header(path):
    """FR : Prélecture sans propriété data. EN: Preflight without accessing data."""
    with _open(path, decode=False) as hdus:
        return _descriptor(hdus[0])


def _read_image(path):
    """FR : Décoder UNE pose en lecture seule, BSCALE/BZERO standards conservés.
    EN: Decode ONE readonly frame, preserving normal BSCALE/BZERO interpretation.
    """
    with _open(path, decode=True) as hdus:
        descriptor = _descriptor(hdus[0])
        image = np.array(hdus[0].data, dtype=np.float64, copy=True)
    if list(image.shape) != descriptor['dimensions']:
        raise ValueError('Decoded dimensions differ from the header.')
    return image, descriptor


def _strict(value):
    """FR : Non-finis explicitement remplacés, jamais JSON NaN.
    EN: Explicit null for nonfinite values; never emit nonstandard JSON NaN.
    """
    if isinstance(value, dict):
        return {k: _strict(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, np.ndarray)):
        return [_strict(v) for v in value]
    if isinstance(value, np.generic):
        return _strict(value.item())
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


def _view(image, low, high, size):
    """FR : Contraste unique asinh, pas une calibration photométrique.
    EN: One asinh stretch, not photometric calibration; invalid pixels stay black.
    """
    scaled = np.arcsinh(10 * np.clip((image - low) / (high - low), 0, 1)) / np.arcsinh(10)
    pixels = (255 * np.nan_to_num(scaled, nan=0, posinf=0, neginf=0)).astype(np.uint8)
    view = Image.fromarray(pixels).convert('RGB')
    view.thumbnail(size, Image.Resampling.LANCZOS)
    return ImageOps.pad(view, size, color='black')


def _panel(view, text):
    panel = view.copy() if view is not None else Image.new('RGB', (480, 270), '#242424')
    draw = ImageDraw.Draw(panel)
    draw.rectangle((0, 0, 479, 25), fill='black')
    draw.text((6, 6), text, fill='white')
    return panel


def _save(path, document):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(_strict(document), stream, ensure_ascii=False, indent=2, allow_nan=False)


def source_profile():
    """FR : Décrire le code réellement importé et les versions, sans image.
    EN: Describe actually imported source and package versions, without image access.
    Reject another checkout's cached engine rather than claiming this source ran.
    """
    sources = {}
    for name, path in [('examples/inspect_natural_session.py', Path(__file__)),
                       ('src/gar/registration.py', Path(registration_source.__file__)),
                       ('src/gar/archive_processing.py', Path(processing_source.__file__))]:
        if path.resolve() != (ROOT / name).resolve():
            raise ValueError('The imported calculation source belongs to another checkout.')
        sources[name] = _digest(path)
    versions = {name: importlib.metadata.version(name)
                for name in ('numpy', 'astropy', 'scipy', 'photutils', 'Pillow')}
    return dict(gar_version=gar.__version__, sources=sources, library_versions=versions,
                own_checkout_imports_verified=True)


def inspect_session(inventory, workset, output, *, source_root_label, base=None):
    """FR : Contrôles de toute la séance, huit décodages, puis observations privées.
    Les erreurs par pose restent dans le bilan. Aucun appel à process_window,
    recherche, contrôle faible, catalogue ou mesure de déplacement.
    EN: Check the whole session, decode eight epochs, write private observations.
    Retain frame failures. No process_window, search, weak control, catalogue or
    displacement measurement is called. The explicit base exists for synthetic tests.
    """
    base = Path.cwd() if base is None else Path(base)
    inventory, workset, output = [_safe(p, base) for p in (inventory, workset, output)]
    if output.exists():
        raise ValueError('Output exists; choose a new folder.')
    inventory = _safe(inventory, base, regular=True)
    workset = _safe(workset, base, regular=True)
    inv, inv_hash = _read_json(inventory)
    ws, ws_hash = _read_json(workset)
    selection = select_session(inv, ws, workset_path=workset, base=base,
                               source_root_label=source_root_label)
    frames = selection['frames']
    estimate = max(estimate_loading(f['dimensions']) for f in frames)
    report = dict(observation_schema_version='1.0', record_kind='session_observation',
        input_kind='unclassified', status='partial', inspection_complete=False,
        session_id=selection['session_id'], coverage=selection['coverage'],
        session_candidates=selection['session_candidates'], epoch_indices=selection['epoch_indices'],
        inventory_sha256=inv_hash, workset_sha256=ws_hash, source_paths_accessed=False,
        source_profile=source_profile(),
        motion_measured=False, automatic_search_run=False, natural_positive_validated=False,
        clock_qualified=False, astrometry_qualified=False, identities_confirmed=False,
        registration_criteria=dict(CRITERIA), detector_parameters=dict(PARAMETERS),
        budget=dict(estimated_loading_bytes=estimate, maximum_load_bytes=MAXIMUM_LOAD_BYTES,
                    planes_per_frame=8, bytes_per_pixel=8, process_peak_measured=False),
        contrast=None, inputs=[], epochs=[], media=[], errors=[],
        limitations=['Completeness is relative to this inventory, not the physical archive.',
          'Declared times are not qualified UTC; no celestial position or velocity is measured.',
          'Stars near the condensation are not excluded; this is not an independent motion control.',
          'An interpolated display or a strict stellar fit does not validate a natural positive.',
          'The loading estimate is not a measured process-wide peak or an OS memory reservation.'])
    descriptors = {}
    # FR : Toutes les empreintes et prélectures précèdent le premier pixel.
    # EN: All selected copies are hashed and preflighted before the first pixel.
    for frame in frames:
        item = dict(record_id=frame['record_id'], inventory_path=frame['inventory_path'],
                    expected_sha256=frame['sha256'], before_sha256=None, after_sha256=None,
                    status='pending', errors=[])
        report['inputs'].append(item)
        try:
            path = _safe(frame['local_copy'], base, regular=True)
            item['before_sha256'] = _digest(path)
            if item['before_sha256'] != frame['sha256']:
                raise ValueError('Local-copy hash differs from workset.')
            desc = _read_header(path)
            if desc['dimensions'] != frame['dimensions'] or any(
                    desc['metadata'][k] != frame['metadata'].get(k) for k in MATCH_KEYS):
                raise ValueError('Primary header differs from retained metadata.')
            descriptors[frame['record_id']] = desc
            item['status'] = 'preflight_ok'
        except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
            item['status'] = 'refused'
            item['errors'].append(str(exc))
    if descriptors and all(d['synthetic'] for d in descriptors.values()) and len(descriptors) == len(frames):
        report['input_kind'] = 'synthetic_fixture'
    else:
        report['input_kind'] = 'real_or_unclassified_local_copies'
    resource_error = None
    try:
        _resource_check(resource_snapshot(base), estimate)
    except (ValueError, OSError) as exc:
        resource_error = str(exc)
        report['errors'].append(resource_error)
    _safe(output, base)
    output.mkdir(parents=True, exist_ok=False)
    thumbnails, reference, contrast = [], None, None
    all_preflight = all(i['status'] == 'preflight_ok' for i in report['inputs'])
    for epoch, index in enumerate(selection['epoch_indices']):
        frame = frames[index]
        result = dict(epoch=epoch, session_index=index, record_id=frame['record_id'],
                      inventory_path=frame['inventory_path'], declared_time=frame['declared_time'],
                      status='unavailable', reason=None, detection=None, model=None,
                      pixels_decoded=False, warnings=[])
        raw = aligned = image = None
        if not all_preflight or resource_error:
            result['reason'] = 'session_preflight_or_resource_refused'
        else:
            try:
                _resource_check(resource_snapshot(base), estimate)
                path = _safe(frame['local_copy'], base, regular=True)
                if _digest(path) != frame['sha256']:
                    raise ValueError('Copy changed after preflight.')
                image, desc = _read_image(path)
                result['pixels_decoded'] = True
                if desc != descriptors[frame['record_id']]:
                    raise ValueError('Header changed after preflight.')
                if epoch == 0:
                    sample = image[np.isfinite(image) & (image < 65000)]
                    if not len(sample):
                        raise ValueError('First epoch has no finite unsaturated display pixels.')
                    low, high = np.percentile(sample, [5, 99.7])
                    del sample
                    if not high > low:
                        raise ValueError('First-epoch contrast range is empty.')
                    contrast = (float(low), float(high))
                    report['contrast'] = dict(transform='asinh(10*x)/asinh(10)',
                        percentiles=[5, 99.7], low=float(low), high=float(high),
                        source_epoch=0, per_image_adaptation=False)
                    _resource_check(resource_snapshot(base), estimate)
                    _view(image, *contrast, (960, 960)).save(output / 'first.png')
                    report['media'].append('first.png')
                if contrast is not None:
                    raw = _view(image, *contrast, (480, 270))
                caught = []
                try:
                    with warnings.catch_warnings(record=True) as caught:
                        warnings.simplefilter('always')
                        points, stats = detect(image)
                        result['detection'] = stats
                        if epoch == 0:
                            reference = points.copy()
                            model = dict(reference_identity=True, rotation_matrix=[[1., 0.], [0., 1.]],
                                translation_pixels=[0., 0.], model_usable=True,
                                strict_criteria_passed=None, units='native_pixels')
                        elif reference is None:
                            raise ValueError('Reference detections are unavailable; reference is not replaced.')
                        else:
                            model = fit_registration(points, reference, image.shape)
                        result['model'] = model
                finally:
                    result['warnings'] = [str(w.message) for w in caught]
                if model.get('model_usable') is True:
                    if epoch == 0:
                        aligned = raw.copy() if raw else None
                        result['status'] = 'reference_identity'
                    else:
                        rotation = np.asarray(model['rotation_matrix'])
                        translation = np.asarray(model['translation_pixels'])
                        # FR : Inverse du modèle natif ; interpolation uniquement visuelle.
                        # EN: Invert the native model; interpolation is for display only.
                        display = affine_transform(image, rotation.T[::-1, ::-1],
                            offset=(-translation @ rotation)[::-1], output_shape=image.shape,
                            order=1, mode='constant', cval=np.nan, prefilter=False)
                        aligned = _view(display, *contrast, (480, 270)) if contrast else None
                        del display
                        result['status'] = 'strict_model_accepted'
                else:
                    result['status'] = 'strict_model_refused'
                    result['reason'] = 'historical_strict_criteria_not_met'
                del image
            except (OSError, ValueError, TypeError, IndexError, KeyError, RuntimeError) as exc:
                result['reason'] = str(exc)
                result['status'] = 'unavailable'
            finally:
                # FR : Ne conserver aucun plan natif entre deux décodages.
                # EN: Retain no native plane between two frame decodes.
                image = None
        thumbnails.append((_panel(raw, f'Epoch {epoch + 1} / native'),
            _panel(aligned, f'Epoch {epoch + 1} / aligned: {result["status"]}')))
        report['epochs'].append(result)
    # FR : Recontrôler les ressources avant les médias et conserver les huit places.
    # EN: Recheck resources before media; keep all eight slots, including refusals.
    if contrast is not None:
        try:
            _resource_check(resource_snapshot(base), estimate)
            sheet = Image.new('RGB', (960, 8 * 270), 'black')
            animation = []
            # FR : Une palette de gris commune empêche une quantification
            # différente selon l'époque de modifier visuellement le contraste.
            # EN: One shared grayscale palette prevents per-epoch quantisation
            # from visually changing the already fixed intensity stretch.
            palette = Image.new('P', (1, 1))
            palette.putpalette([value for level in range(256) for value in (level, level, level)])
            for i, (raw, aligned) in enumerate(thumbnails):
                pair = Image.new('RGB', (960, 270), 'black')
                pair.paste(raw, (0, 0)); pair.paste(aligned, (480, 0))
                sheet.paste(pair, (0, i * 270))
                animation.append(pair.quantize(palette=palette, dither=Image.Dither.NONE))
            sheet.save(output / 'contact-sheet.png')
            report['media'].append('contact-sheet.png')
            animation[0].save(output / 'comparison.gif', save_all=True,
                append_images=animation[1:], duration=600, loop=0, optimize=False, disposal=2)
            report['media'].append('comparison.gif')
        except (OSError, ValueError) as exc:
            report['errors'].append('media_refused: ' + str(exc))
    for frame, item in zip(frames, report['inputs']):
        try:
            item['after_sha256'] = _digest(_safe(frame['local_copy'], base, regular=True))
            item['integrity'] = 'unchanged' if item['before_sha256'] == item['after_sha256'] == frame['sha256'] else 'changed'
        except (OSError, ValueError) as exc:
            item['integrity'] = 'unreadable'
            item['errors'].append(str(exc))
    report['metadata_integrity'] = {}
    for name, path, expected in [('inventory', inventory, inv_hash), ('workset', workset, ws_hash)]:
        try:
            report['metadata_integrity'][name] = 'unchanged' if _digest(_safe(path, base, regular=True)) == expected else 'changed'
        except (OSError, ValueError):
            report['metadata_integrity'][name] = 'unreadable'
    report['all_inputs_unchanged'] = (all(i['integrity'] == 'unchanged' for i in report['inputs'])
        and all(v == 'unchanged' for v in report['metadata_integrity'].values()))
    complete = (all_preflight and not report['errors'] and len(report['media']) == 3
        and all(e['status'] in ('reference_identity', 'strict_model_accepted', 'strict_model_refused') for e in report['epochs'])
        and all(i['integrity'] == 'unchanged' for i in report['inputs'])
        and all(v == 'unchanged' for v in report['metadata_integrity'].values()))
    report['inspection_complete'] = bool(complete)
    report['status'] = 'complete' if complete else 'partial'
    report['coverage']['decoded_epochs'] = sum(e['pixels_decoded'] for e in report['epochs'])
    report['coverage']['selected_epochs'] = 8
    _save(output / 'observation.json', report)
    with (output / 'epochs.csv').open('x', encoding='utf-8', newline='') as stream:
        fields = ['epoch', 'session_index', 'record_id', 'inventory_path', 'declared_time', 'status', 'reason']
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader(); writer.writerows(report['epochs'])
    return _strict(report)


def make_demo(output, *, base=None):
    """FR : Écrire 24 poses inventées, sans mobile ajouté, dans un dossier neuf.
    Réutiliser les deux fonctions du générateur original, pas sa commande.
    Le modèle pose vers référence possède une rotation totale de 0,2 degré et
    une dérive ajoutée totale (2,-1) pixels, fixées avant résultat. Les positions
    sont générées par sa relation inverse ; toutes les étoiles la partagent.
    EN: Write 24 invented frames, no added moving object, in a new folder.
    Reuse the original generator's two functions, not its command. The fixed
    frame-to-reference model has total rotation 0.2 degree and total added drift
    (2,-1) native pixels, fixed before results. Star positions are generated by
    the inverse relation, shared by all stars. These dates and noise are invented.
    """
    base = Path.cwd() if base is None else Path(base)
    output = _safe(output, base)
    if output.exists():
        raise ValueError('Demo output already exists.')
    _resource_check(resource_snapshot(base), estimate_loading([512, 512]))
    source = ROOT / 'examples' / 'make_registration_demo.py'
    spec = importlib.util.spec_from_file_location('_gar_original_synthetic_registration', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    points, flux = module.synthetic_points(seed=2026120301, size=512, count=80)
    output.mkdir(parents=True, exist_ok=False)
    (output / 'copies').mkdir()
    inventory, entries = [], []
    start = datetime(2025, 1, 1)
    for i in range(24):
        fraction = i / 23
        angle = np.deg2rad(.2 * fraction)
        rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        center = np.array([256., 256.])
        translation = center - rotation @ center + fraction * np.array([2., -1.])
        frame_points = (points - translation) @ rotation
        image = module.render(frame_points, flux, size=512, seed=2026120301 + i, bayer=True)
        hdu = fits.PrimaryHDU(image)
        metadata = dict(OBJECT='Invented field', INSTRUME='Fictional instrument',
            IMAGETYP='Light', EXPTIME=10, FILTER='SIMULATED', BAYERPAT='GRBG',
            TOTALEXP=10, GARSYNTH=True)
        metadata['DATE-OBS'] = (start + timedelta(seconds=120 * i)).isoformat()
        for key, value in metadata.items():
            hdu.header[key] = value
        relative = f'fictional-field/pose-{i + 1:02d}.fit'
        local_copy = f'copies/pose-{i + 1:02d}.fit'
        path = output / local_copy
        hdu.writeto(path, overwrite=False)
        sha = _digest(path)
        row = {key: hdu.header.get(key) for key in (*MATCH_KEYS, 'NAXIS', 'GARSYNTH', 'STACKCNT', 'TOTALEXP')}
        row.update(path=relative, group='fictional-field', size_bytes=path.stat().st_size,
            hdu=0, hdu_type='PrimaryHDU', status='header_read', kind='individual_candidate',
            NAXIS3=None, date_comment='Invented, unqualified', warnings='', sha256=sha)
        inventory.append(row)
        entries.append(dict(source='Z:/fictional-archive/' + relative, local_copy=local_copy,
            sha256_before=sha, sha256_copy=sha, sha256_after=sha,
            hdus=[dict(hdu_index=0, type='PrimaryHDU', cards=[dict(keyword=card.keyword,
                value=card.value, comment=card.comment, value_type=type(card.value).__name__,
                image=card.image) for card in hdu.header.cards])]))
    _save(output / 'inventory.json', inventory)
    _save(output / 'workset.json', dict(workset_schema_version='1.0', success=True,
        input_kind='synthetic_fixture', source_root_label='Z:/fictional-archive', files=entries,
        generator=dict(source='examples/make_registration_demo.py', sha256=_digest(source),
            points_seed=2026120301, size=512, requested_star_count=80,
            generated_star_count=len(points), frame_count=24, cadence_declared_seconds=120,
            total_rotation_degrees=.2, total_drift_native_pixels=[2., -1.],
            moving_object_added=False)))
    return dict(frame_count=24, input_kind='synthetic_fixture', source_root_label='Z:/fictional-archive',
                epoch_indices=quantile_indices(24))


def main(argv=None):
    parser = argparse.ArgumentParser(description='Eight fixed epochs; observation only, no moving-object search.')
    parser.add_argument('--inventory')
    parser.add_argument('--workset')
    parser.add_argument('--output')
    parser.add_argument('--source-root-label')
    parser.add_argument('--make-demo', metavar='NEW_LOCAL_FOLDER')
    args = parser.parse_args(argv)
    try:
        if args.make_demo:
            if any((args.inventory, args.workset, args.output, args.source_root_label)):
                parser.error('--make-demo cannot be combined with inspection arguments.')
            make_demo(args.make_demo)
            print('Synthetic demo created; no moving object was added.')
            return 0
        if not all((args.inventory, args.workset, args.output, args.source_root_label)):
            parser.error('Inspection requires --inventory, --workset, --output and --source-root-label.')
        report = inspect_session(args.inventory, args.workset, args.output,
                                 source_root_label=args.source_root_label)
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print('Observation complete.' if report['inspection_complete'] else 'Partial observation; inspect retained refusals.')
    return 0 if report['inspection_complete'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
