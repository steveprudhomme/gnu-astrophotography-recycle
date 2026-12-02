# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Contrôler quatre mesures guidées sur les seules poses publiques fixées.

Les nouveaux rapports restent privés. Ce contrôle ne cherche aucun objet et ne
qualifie ni l'horloge, ni une identité, ni la précision scientifique.
EN: Audit four guided measurements on only the fixed published frames.
New reports stay private. This audit searches for no object and qualifies
neither a clock, an identity nor scientific accuracy.
"""
from pathlib import Path
from types import SimpleNamespace
import argparse
import ast
import copy
import csv
import hashlib
import json
import os
import shutil
import stat
import warnings

import astropy
from astropy.io import fits
from astropy.stats import sigma_clipped_stats
import numpy as np
import scipy
from scipy import ndimage, optimize


ROOT = Path(__file__).resolve().parents[1]
DATA = 'examples/data/seestar-series34'
FRAME_IDS = ('S03-03', 'S03-08', 'S04-01', 'S04-04')
MANIFEST_SHA256 = '53e3f1666433b7d17a841509af03755d4531f6f00141a80e3f32ba5d88445629'
SELECTION_SHA256 = 'a71f5da7dc810068dce00c20393f1a8d21f190acac7b2759dbb422e37a61fdff'
FACTORY_SOURCE = 'examples/diagnose_line_measurement.py'
FACTORY_SHA256 = '4b29aa77afca6772e28917e2d85b3a4cb7fc70d10acd9017939709171d8fe937'
ORIGINAL_SOURCE = 'examples/satellite_recipe/imaging.py'
HISTORICAL_SHA256 = '81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9'
MAXIMUM_LOAD_BYTES = 256 * 1024**2
DISK_RESERVE_BYTES = 3 * 1024**3


def _checked_path(path, *, beneath, regular=False):
    """FR : Contrôler la frontière lexicale et chaque lien avant toute lecture.
    EN: Check the lexical boundary and each link before any read.
    """
    path = Path(os.path.abspath(os.fspath(path)))
    beneath = Path(os.path.abspath(os.fspath(beneath)))
    if path != beneath and beneath not in path.parents:
        raise ValueError('Path is outside its allowed root.')
    current = beneath
    for part in [None, *path.relative_to(beneath).parts]:
        if part is not None:
            current = current / part
        try:
            metadata = current.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(metadata.st_mode)
                or getattr(metadata, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError('Links and junctions are not permitted.')
        if current != path and not stat.S_ISDIR(metadata.st_mode):
            raise ValueError('An input or output parent is not a directory.')
    if regular and not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError('A regular source file is required.')
    return path


def _digest(path):
    """FR : Lire les octets, sans décoder de pixels. EN: Stream bytes without pixel decoding."""
    path = _checked_path(path, beneath=ROOT, regular=True)
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def _new_output(output):
    """FR : Refuser liens, dossier existant et sortie hors local avant écriture.
    EN: Reject links, existing destinations and paths outside local before writing.
    """
    local = Path(os.path.abspath(os.fspath(ROOT / 'local')))
    output = Path(os.path.abspath(os.fspath(output)))
    if output == local or local not in output.parents:
        raise ValueError('Choose a new dedicated folder beneath this checkout local/.')
    output = _checked_path(output, beneath=local)
    if output.exists():
        raise ValueError('Output already exists; choose a new folder.')
    return output


def _unique_object(pairs):
    """FR : Ne pas écraser une clé JSON répétée. EN: Do not overwrite a repeated JSON key."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Repeated metadata key.')
        result[key] = value
    return result


def _pinned_json(relative, expected):
    """FR : Vérifier les octets des métadonnées avant leur interprétation.
    EN: Verify metadata bytes before interpreting them.
    """
    path = _checked_path(ROOT / relative, beneath=ROOT, regular=True)
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('Pinned public metadata hash differs: ' + relative)
    return json.loads(raw.decode('utf-8'), object_pairs_hook=_unique_object)


def _factory():
    """FR : Extraire seulement la fabrique L1 vérifiée, jamais son diagnostic fictif.
    Les imports, cas, CLI et calculs orbitaux des recettes ne sont pas exécutés.
    EN: Extract only the checked L1 factory, never its synthetic diagnostic.
    Recipe imports, cases, CLI and orbital calculations are not executed.
    """
    path = _checked_path(ROOT / FACTORY_SOURCE, beneath=ROOT, regular=True)
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != FACTORY_SHA256:
        raise ValueError('Pinned L1 factory hash differs; extraction refused.')
    tree = ast.parse(raw.decode('utf-8'), filename=FACTORY_SOURCE)
    names = ('_source_function', '_isolated_line_fit')
    nodes = [copy.deepcopy(node) for node in tree.body
             if isinstance(node, ast.FunctionDef) and node.name in names]
    if [node.name for node in nodes] != list(names):
        raise ValueError('Expected isolated factory functions are missing.')
    _checked_path(ROOT / ORIGINAL_SOURCE, beneath=ROOT, regular=True)
    environment = dict(ROOT=ROOT, ORIGINAL_SOURCE=ORIGINAL_SOURCE, EXPECTED_SHA256=HISTORICAL_SHA256,
                       ast=ast, copy=copy, hashlib=hashlib, np=np, ndimage=ndimage,
                       optimize=optimize, sigma_clipped_stats=sigma_clipped_stats,
                       SimpleNamespace=SimpleNamespace)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), FACTORY_SOURCE + ':factory_only', 'exec'), environment)
    # FR : Vérifier aussi imaging avant toute compilation de sa fonction.
    # EN: Also verify imaging before compiling its function.
    fidelity = environment['_source_function']()[1]
    return environment['_isolated_line_fit'], fidelity


def source_profile():
    """FR : Lire seulement les métadonnées et sources publiques épinglées.
    Aucun FITS n'est ouvert ici. Les dates, lieux et noms privés ne sont pas
    recopiés dans ce profil volontairement réduit.
    EN: Read only pinned public metadata and sources. No FITS is opened here.
    Dates, locations and private names are not copied into this reduced profile.
    """
    manifest_path, selection_path = DATA + '/manifest.json', DATA + '/review-selection.json'
    manifest = _pinned_json(manifest_path, MANIFEST_SHA256)
    selection = _pinned_json(selection_path, SELECTION_SHA256)
    if manifest.get('license') != 'CC0-1.0':
        raise ValueError('Expected public data licence is missing.')
    rows = manifest['frames']
    if len({row['frame_id'] for row in rows}) != len(rows):
        raise ValueError('Duplicate manifest frame identifier.')
    chosen = selection['selection']
    if [row['frame_id'] for row in chosen] != list(FRAME_IDS):
        raise ValueError('Published selection order differs.')
    by_id = {row['frame_id']: row for row in rows}
    frames = []
    for item in chosen:
        row = by_id[item['frame_id']]
        if row['file'] != item['frame_id'] + '.fit':
            raise ValueError('Published file name differs.')
        frames.append(dict(frame_id=item['frame_id'], file=DATA + '/' + row['file'],
                           sha256=row['sha256'], bytes=row['bytes'],
                           initial_native_endpoints=copy.deepcopy(item['initial_native_endpoints']),
                           visual_status=item['visual_status']))
    _, fidelity = _factory()
    return dict(input_kind='public_real_frames', frame_ids=list(FRAME_IDS), frames=frames,
                expected_shape=[1920, 1080],
                metadata=dict(manifest=dict(source=manifest_path, sha256=MANIFEST_SHA256),
                              selection=dict(source=selection_path, sha256=SELECTION_SHA256)),
                factory=dict(source=FACTORY_SOURCE, sha256=FACTORY_SHA256),
                historical_function=fidelity, scientific_status='not_assessed', identities_confirmed=False)


def _safe(value, nonfinite, path='$'):
    """FR : Décrire les non-finis ; null reste une absence, pas une correction.
    EN: Describe nonfinite values; null remains missing, not a correction.
    """
    if isinstance(value, np.ndarray):
        value = value.tolist()
    if isinstance(value, np.generic):
        value = value.item()
    if isinstance(value, dict):
        return {key: _safe(item, nonfinite, f'{path}.{key}') for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_safe(item, nonfinite, f'{path}[{index}]') for index, item in enumerate(value)]
    if isinstance(value, float) and not np.isfinite(value):
        kind = 'nan' if np.isnan(value) else ('positive_infinity' if value > 0 else 'negative_infinity')
        nonfinite.append(dict(path=path, kind=kind))
        return None
    return value


def _error(error):
    """FR : Conserver type et message. EN: Retain exception type and message."""
    return dict(type=type(error).__name__, message=str(error))


def trace_measurement(image, initial, *, input_kind='synthetic_fixture'):
    """FR : Observer les vrais appels, avec une provenance explicitement nommée.
    Les points initiaux peuvent dépasser le cadre ; ne pas les écrêter.
    Ce traçage n'accepte aucun retour d'optimiseur simulé.
    EN: Observe actual calls with explicitly named provenance.
    Initial points may extend beyond the frame; do not clip them.
    This trace accepts no simulated optimizer response.
    """
    if input_kind not in ('public_real_frames', 'synthetic_fixture'):
        raise ValueError('Explicit public or synthetic provenance is required.')
    statistics, optimizations = [], []

    def statistic(*args, **kwargs):
        # FR : Arguments inchangés, objet de retour exact. EN: Unchanged arguments and exact return object.
        result = sigma_clipped_stats(*args, **kwargs)
        noise = float(result[2])
        statistics.append(dict(result=result, noise_sigma=noise,
                               noise_finite=bool(np.isfinite(noise)), noise_positive=bool(noise > 0)))
        return result

    def minimize(*args, **kwargs):
        x0 = args[1] if len(args) > 1 else kwargs['x0']
        record = dict(method=kwargs.get('method'), x0=copy.deepcopy(x0),
                      bounds=copy.deepcopy(kwargs.get('bounds')), options=copy.deepcopy(kwargs.get('options')),
                      simulation=False, powell_called=True, result=None, exception=None)
        optimizations.append(record)
        try:
            result = optimize.minimize(*args, **kwargs)
            record['result'] = {key: copy.deepcopy(getattr(result, key, None))
                                for key in ('x', 'success', 'status', 'message', 'nit', 'nfev', 'fun')}
            return result
        except Exception as error:
            record['exception'] = _error(error)
            raise

    factory, _ = _factory()
    function = factory(statistic, minimize)
    historical, failure = None, None
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        try:
            historical = function(image, initial)
        except Exception as error:
            failure = _error(error)
    serialization = dict(attempted=historical is not None, success=None, error=None)
    if historical is not None:
        try:
            json.dumps(historical, ensure_ascii=False, indent=2, allow_nan=False)
            serialization['success'] = True
        except (ValueError, TypeError, OverflowError) as error:
            serialization.update(success=False, error=_error(error))
    result_nonfinite = []
    if historical is not None:
        _safe(historical, result_nonfinite, '$.historical_result')
    raw = dict(input_kind=input_kind, scientific_status='not_assessed', identities_confirmed=False,
               execution=dict(returned=historical is not None, exception=failure,
                              warnings=[dict(category=item.category.__name__, message=str(item.message)) for item in caught]),
               statistic=dict(call_count=len(statistics), calls=statistics),
               optimizer=dict(call_count=len(optimizations), powell_call_count=len(optimizations),
                              controlled_simulation=False, calls=optimizations),
               historical_result=historical,
               result_finiteness=dict(all_numeric_finite=not result_nonfinite if historical is not None else None,
                                     native_endpoints_finite=bool(np.isfinite(historical['native_endpoints']).all())
                                     if historical is not None else None,
                                     nonfinite_paths=[item['path'] for item in result_nonfinite]),
               historical_serialization=serialization)
    nonfinite = []
    result = _safe(raw, nonfinite)
    result['nonfinite_values'] = nonfinite
    return result


def _resources():
    """FR : Mesurer l'espace variable séparément du rapport reproductible.
    EN: Measure variable free space separately from the reproducible report.
    """
    return dict(disk_free_bytes=shutil.disk_usage(ROOT).free,
                disk_reserve_bytes=DISK_RESERVE_BYTES, process_peak_measured=False)


def audit(output, *, _fixture_profile=None):
    """FR : Précontrôler les quatre fichiers avant pixels, puis traiter un à un.
    Le profil privé de test exige une provenance fictive et des chemins sous
    local ; la CLI ne propose aucun remplacement des fichiers publics fixés.
    EN: Preflight all four files before pixels, then process one at a time.
    The private testing profile requires synthetic provenance and paths under
    local; the CLI offers no replacement for the fixed published files.
    """
    output = _new_output(output)
    profile = source_profile() if _fixture_profile is None else copy.deepcopy(_fixture_profile)
    synthetic = _fixture_profile is not None
    if synthetic and profile.get('input_kind') != 'synthetic_fixture':
        raise ValueError('Testing overrides must be explicitly synthetic.')
    if profile.get('input_kind') not in ('public_real_frames', 'synthetic_fixture'):
        raise ValueError('Unknown input provenance.')
    rows = profile['frames']
    if [row['frame_id'] for row in rows] != list(FRAME_IDS):
        raise ValueError('Exactly the four fixed frame identifiers in order are required.')
    shape = profile['expected_shape']
    if (not isinstance(shape, (list, tuple)) or len(shape) != 2
            or any(type(n) is not int or n <= 0 for n in shape)):
        raise ValueError('Two positive integer dimensions are required.')
    if not synthetic and list(shape) != [1920, 1080]:
        raise ValueError('Published frames require native dimensions 1920 by 1080.')
    estimated = 8 * int(shape[0]) * int(shape[1]) * 8
    if estimated > MAXIMUM_LOAD_BYTES:
        raise ValueError('Eight-plane float64 loading estimate exceeds 256 MiB.')
    resources = _resources()
    if resources['disk_free_bytes'] < DISK_RESERVE_BYTES:
        raise ValueError('The 3 GiB free-disk reserve is unavailable.')
    _, fidelity = _factory()
    paths, before = [], []
    # FR : Vérifier les QUATRE empreintes avant même la première ouverture FITS.
    # EN: Check ALL FOUR hashes before even the first FITS opening.
    for row in rows:
        relative = Path(row['file'])
        if relative.is_absolute():
            raise ValueError('Only relative source names are permitted.')
        path = _checked_path(ROOT / relative, beneath=ROOT / 'local' if synthetic else ROOT / DATA, regular=True)
        if not synthetic and path != Path(os.path.abspath(os.fspath(ROOT / DATA / (row['frame_id'] + '.fit')))):
            raise ValueError('Unexpected published source path.')
        initial = row['initial_native_endpoints']
        if np.asarray(initial).shape != (2, 2) or not np.isfinite(np.asarray(initial, dtype=float)).all():
            raise ValueError('Two finite initial x/y points are required.')
        if type(row['bytes']) is not int or row['bytes'] <= 0 or path.stat().st_size != row['bytes']:
            raise ValueError('Source size differs from the declared size.')
        digest = _digest(path)
        if digest != row['sha256']:
            raise ValueError('Source hash differs for ' + row['frame_id'])
        paths.append(path)
        before.append(digest)
    if len(set(paths)) != 4:
        raise ValueError('Repeated source path.')
    # FR : En-têtes seulement : aucune propriété .data avant ces quatre contrôles.
    # EN: Headers only: no .data property before all four format checks.
    for path in paths:
        _checked_path(path, beneath=ROOT, regular=True)
        with fits.open(path, mode='readonly', memmap=False, do_not_scale_image_data=True) as hdus:
            header = hdus[0].header
            if (len(hdus) != 1 or type(hdus[0]) is not fits.PrimaryHDU
                    or header.get('NAXIS') != 2 or header.get('NAXIS2') != shape[0]
                    or header.get('NAXIS1') != shape[1]
                    or header.get('BITPIX') not in (8, 16, 32, 64, -32, -64)):
                raise ValueError('Ordinary primary two-dimensional FITS required with the fixed shape.')
    records = []
    for row, path, digest in zip(rows, paths, before):
        _checked_path(path, beneath=ROOT, regular=True)
        if _digest(path) != digest:
            raise ValueError('Source changed after preflight.')
        # FR : Décodage Astropy ordinaire, comme getdata ; une seule pose est gardée.
        # EN: Ordinary Astropy decoding, like getdata; retain only one frame at a time.
        with fits.open(path, mode='readonly', memmap=False) as hdus:
            image = hdus[0].data
            if image.shape != tuple(shape):
                raise ValueError('Decoded image shape differs from preflight.')
            measurement = trace_measurement(image, row['initial_native_endpoints'], input_kind=profile['input_kind'])
            del image
        after = _digest(path)
        records.append(dict(frame_id=row['frame_id'], measurement=measurement,
                            input_integrity=dict(before_sha256=digest, after_sha256=after,
                                                 status='unchanged' if after == digest else 'changed')))
    # FR : Une altération reste visible ; aucune mesure historique n'est remplacée.
    # EN: An alteration stays visible; no historical measurement is replaced.
    final = [_digest(path) for path in paths]
    for record, digest in zip(records, final):
        record['input_integrity'].update(after_sha256=digest,
            status='unchanged' if digest == record['input_integrity']['before_sha256'] else 'changed')
    if _factory()[1] != fidelity:
        raise ValueError('Historical source changed during the audit.')
    if not synthetic and source_profile() != profile:
        raise ValueError('Pinned metadata changed during the audit.')
    report = dict(schema_version='1.0', input_kind=profile['input_kind'], scientific_status='not_assessed',
                  identities_confirmed=False, frame_ids=list(FRAME_IDS), records=records,
                  source_profile=profile, historical_function=fidelity,
                  versions=dict(numpy=np.__version__, scipy=scipy.__version__, astropy=astropy.__version__),
                  loading_policy=dict(float64_planes=8, bytes_per_pixel=8, estimated_bytes_per_frame=estimated,
                                      maximum_load_bytes=MAXIMUM_LOAD_BYTES, simultaneous_frames=1, process_peak_measured=False),
                  all_inputs_unchanged=all(record['input_integrity']['status'] == 'unchanged' for record in records),
                  limitations=['Guided measurements only; no new detection, registration or orbital identification.',
                               'Finite outputs, serialization and optimizer success do not establish scientific accuracy.',
                               'UTC, sky coordinates, site, complete headers and execution timing are omitted.',
                               'New real reports remain private; historical candidates and results are unchanged.'])
    document = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
    resources['disk_free_bytes_before_write'] = _resources()['disk_free_bytes']
    if resources['disk_free_bytes_before_write'] < DISK_RESERVE_BYTES:
        raise ValueError('The 3 GiB disk reserve is unavailable before writing.')
    output = _new_output(output)
    output.mkdir(parents=True)
    (output / 'audit.json').write_text(document, encoding='utf-8')
    (output / 'resources.json').write_text(json.dumps(resources, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    fields = ['frame_id', 'input_kind', 'returned', 'warning_count', 'noise_sigma', 'optimizer_success',
              'optimizer_status', 'native_endpoints_finite', 'all_numeric_finite', 'historical_json_success', 'input_integrity']
    with (output / 'summary.csv').open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for record in records:
            measured = record['measurement']
            noise = measured['statistic']['calls'][0] if measured['statistic']['calls'] else {}
            optimizer = measured['optimizer']['calls'][-1] if measured['optimizer']['calls'] else {}
            result = optimizer.get('result') or {}
            writer.writerow(dict(frame_id=record['frame_id'], input_kind=profile['input_kind'],
                returned=measured['execution']['returned'], warning_count=len(measured['execution']['warnings']),
                noise_sigma=noise.get('noise_sigma'), optimizer_success=result.get('success'), optimizer_status=result.get('status'),
                native_endpoints_finite=measured['result_finiteness']['native_endpoints_finite'],
                all_numeric_finite=measured['result_finiteness']['all_numeric_finite'],
                historical_json_success=measured['historical_serialization']['success'],
                input_integrity=record['input_integrity']['status']))
    return report


def main(argv=None):
    """FR : Zéro signifie rapport écrit, deux arrêt global. EN: Zero means written, two global stop."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        report = audit(args.output)
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(f'Arrêt / stopped: {error}')
        return 2
    print(json.dumps(dict(frame_count=len(report['records']), scientific_status='not_assessed', identities_confirmed=False)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
