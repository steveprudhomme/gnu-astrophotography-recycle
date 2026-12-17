# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Comparer cinq départs internes sur des images fictives séparées.
EN: Compare five internal starts on separate synthetic images.

Prepare uses an independent erf generator. Predict changes only two initial
centre literals in a verified AST clone of D7. Compare reads sealed predictions
before truth, with no numerical imports. The public design is not blind.
No real image, FITS reader, registration, best-start selection or readmission.
"""
import argparse
import ast
from collections import Counter
import contextlib
import copy
import hashlib
import html
import importlib.metadata
import importlib.util
import io
import itertools
import json
import math
import os
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[1]
D11_PATH = ROOT / 'examples/diagnose_stellar_parity_refusals.py'
D11_SHA = 'a2b6ca4a7080546623a24cf84d0810121b91d51663e6dfc1486821c3393184bf'
D7_PATH = 'examples/guided_stellar_prf_by_parity.py'
D7_SHA = '7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4'
PRF_PATH = 'examples/pixel_integrated_prf.py'
PRF_SHA = '10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a'
PROTOCOL_PATH = 'docs/protocols/t1-hypotheses.json'
PROTOCOL_SHA = 'dbfa81404394d464167aff67b418565e73e5c6c94d0106f7da7a69c1a7bfc736'
STARTS = ((0., 0.), (-1., 0.), (1., 0.), (0., -1.), (0., 1.))
GROUP_IDS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
REQUIRED_VERSIONS = dict(numpy='2.4.1', scipy='1.18.1', photutils='3.1.1', astropy='7.2.0')
THREAD_KEYS = ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS')
CENTRE_TOLERANCE = 1e-3
OBJECTIVE_TOLERANCE = 1e-6
DIRECT_TOLERANCE = 1e-10
PAIR_CATEGORIES = ('agreement', 'centre_and_objective_disagreement',
    'equivalent_objective_different_centres', 'centre_equivalent_objective_disagreement',
    'start_dependent_failure', 'both_failed', 'missing_fields')
_D11 = None
_D7 = None


def _parent():
    """FR : Réutiliser D11 standard, après vérification des octets exécutés.
    EN: Reuse standard-library D11 after checking the exact executed bytes.
    D8/D10 are hashed transitively, never imported as numerical engines.
    """
    global _D11
    if _D11 is None:
        for path in (D11_PATH, *D11_PATH.parents):
            if path.is_symlink() or getattr(path, 'is_junction', lambda: False)():
                raise ValueError('Source liée refusée. / Linked source refused.')
        raw = D11_PATH.read_bytes()
        if hashlib.sha256(raw).hexdigest() != D11_SHA:
            raise ValueError('Source D11 différente. / Frozen D11 source differs.')
        spec = importlib.util.spec_from_file_location('_gar_start_probe_d11', D11_PATH)
        module = importlib.util.module_from_spec(spec)
        exec(compile(raw, str(D11_PATH), 'exec'), module.__dict__)
        _D11 = module
    return _D11


def _profile():
    """FR : Sceller sources et code installé, sans importer de moteur natif.
    EN: Seal sources and installed code without importing numerical engines.
    Requested thread counts are recorded, not a measured parallelism guarantee.
    """
    parent = _parent()
    historical = parent._source_profile()
    if historical['diagnostic_sha256'] != D11_SHA:
        raise ValueError('Filiation D11 différente. / D11 provenance differs.')
    sources = dict(historical['sources'])
    sources['examples/diagnose_stellar_parity_refusals.py'] = D11_SHA
    for name, expected in ((D7_PATH, D7_SHA), (PRF_PATH, PRF_SHA), (PROTOCOL_PATH, PROTOCOL_SHA)):
        actual = parent._sha(ROOT / name)
        if actual != expected:
            raise ValueError('Source ou protocole différent / Source or protocol differs: ' + name)
        sources[name] = actual
    sources['examples/probe_stellar_start_points.py'] = parent._sha(Path(__file__))
    if sys.version_info[:3] != (3, 13, 6):
        raise ValueError('Python 3.13.6 requis. / Python 3.13.6 required.')
    libraries = {}
    for name, version in REQUIRED_VERSIONS.items():
        distribution = importlib.metadata.distribution(name)
        if distribution.version != version:
            raise ValueError('Version de dépendance différente / Dependency version differs: ' + name)
        digest, count = hashlib.sha256(), 0
        for entry in sorted(distribution.files or (), key=str):
            if Path(entry).suffix.lower() not in ('.py', '.pyd', '.so', '.dll'):
                continue
            digest.update(str(entry).encode('utf-8') + b'\0')
            digest.update(parent._sha(distribution.locate_file(entry)).encode('ascii') + b'\n')
            count += 1
        if not count:
            raise ValueError('Code de dépendance absent. / Dependency code missing: ' + name)
        libraries[name] = dict(version=version, code_files=count, code_sha256=digest.hexdigest())
    threads = {name: os.environ.get(name) for name in THREAD_KEYS}
    if any(value != '1' for value in threads.values()):
        raise ValueError('Demander un fil avant import. / Request one thread before import.')
    return dict(sources=sources, libraries=libraries, python=sys.version,
                python_executable_sha256=parent._sha(Path(sys.executable)),
                platform=platform.platform(), requested_thread_environment=threads)


def _numeric_environment():
    """FR : Consigner BLAS pendant prepare/predict seulement.
    EN: Record BLAS during prepare/predict only; compare remains standard-only.
    """
    import numpy as np
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        np.show_config()
    return dict(numpy_configuration=stream.getvalue(),
                requested_threads={name: os.environ.get(name) for name in THREAD_KEYS},
                actual_single_thread_guaranteed=False)


def _relative(a, b):
    return abs(a-b)/max(1., abs(a), abs(b))


def _finite(value, name, *, nonnegative=False):
    if type(value) not in (int, float) or not math.isfinite(value) or (nonnegative and value < 0):
        raise ValueError('Nombre invalide / Invalid number: ' + name)
    return value


def _equivalent(a, b):
    """FR : Comparer tout le résultat direct ; entiers et structures exacts.
    EN: Compare complete direct results; integers and structures stay exact.
    Floating-point tolerance is the separate engineering marker, not H1's limit.
    """
    if type(a) is bool or type(b) is bool or a is None or b is None:
        return type(a) is type(b) and a == b
    if type(a) is int or type(b) is int:
        return type(a) is type(b) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isfinite(a) and math.isfinite(b) and _relative(a, b) <= DIRECT_TOLERANCE
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(_equivalent(a[key], b[key]) for key in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_equivalent(x, y) for x, y in zip(a, b))
    return type(a) is type(b) and a == b


def _render_image(*, shape, phase, sigma, flux, offsets, noise_sigma, seed):
    """FR : Intégrer une gaussienne par erf, sans la PRF de production.
    EN: Integrate a Gaussian using erf without the production PRF.
    Arbitrary small parameters support off-bank tests; prepare owns the recipe.
    One per-group coefficient is sampled on its parity, with no factor four.
    """
    import numpy as np
    if (len(shape) != 2 or any(type(n) is not int or n <= 0 for n in shape)
            or math.prod(shape) > 1024*1024 or len(phase) != 2 or len(offsets) != 4):
        raise ValueError('Géométrie fictive invalide. / Invalid synthetic geometry.')
    for value in (*phase, sigma, flux, noise_sigma, *(v for pair in offsets for v in pair)):
        _finite(value, 'generator parameter')
    if sigma <= 0 or flux <= 0 or noise_sigma < 0 or any(len(pair) != 2 for pair in offsets):
        raise ValueError('Paramètres fictifs hors domaine. / Synthetic parameters outside domain.')
    if seed is not None and (type(seed) is not int or seed < 0):
        raise ValueError('Graine entière requise. / Integer seed required.')
    if noise_sigma and seed is None:
        raise ValueError('Graine de bruit absente. / Missing noise seed.')
    image = np.full(shape, 8000., dtype=np.float64)
    denominator = math.sqrt(2.)*sigma
    for group, (dx, dy) in enumerate(offsets):
        cx, cy = phase[0]+dx, phase[1]+dy
        ex = [.5*(math.erf((x+.5-cx)/denominator)-math.erf((x-.5-cx)/denominator))
              for x in range(shape[1])]
        ey = [.5*(math.erf((y+.5-cy)/denominator)-math.erf((y-.5-cy)/denominator))
              for y in range(shape[0])]
        for y in range(group//2, shape[0], 2):
            for x in range(group % 2, shape[1], 2):
                image[y, x] += flux*ex[x]*ey[y]
    if noise_sigma:
        image += np.random.Generator(np.random.PCG64(seed)).normal(0., noise_sigma, size=shape)
    if not np.isfinite(image).all():
        raise ValueError('Image fictive non finie. / Nonfinite synthetic image.')
    return image


def _engines():
    """FR : Charger D7 seulement en prédiction, depuis des octets vérifiés.
    EN: Load D7 only during prediction from verified source bytes.
    D7 itself pins PRF; neither historical module is edited or monkeypatched.
    """
    global _D7
    if _D7 is None:
        parent = _parent()
        if parent._sha(ROOT / D7_PATH) != D7_SHA or parent._sha(ROOT / PRF_PATH) != PRF_SHA:
            raise ValueError('Moteur différent. / Frozen engine differs.')
        raw = (ROOT / D7_PATH).read_bytes()
        if hashlib.sha256(raw).hexdigest() != D7_SHA:
            raise ValueError('Octets D7 différents. / D7 bytes differ.')
        spec = importlib.util.spec_from_file_location('_gar_start_probe_d7', ROOT / D7_PATH)
        module = importlib.util.module_from_spec(spec)
        exec(compile(raw, str(ROOT / D7_PATH), 'exec'), module.__dict__)
        _D7 = module
    return _D7


def _clone_fit_case(parent, offset):
    """FR : Changer seulement les deux constantes de départ du centre.
    EN: Change only the two initial centre literals in a separate AST clone.
    Restoring them must restore the complete function AST, excluding locations.
    """
    if (not isinstance(offset, (list, tuple)) or len(offset) != 2
            or any(type(value) not in (int, float) or not math.isfinite(value) for value in offset)
            or tuple(offset) not in STARTS):
        raise ValueError('Départ non prévu. / Unregistered start.')
    raw = (ROOT / D7_PATH).read_bytes()
    if hashlib.sha256(raw).hexdigest() != D7_SHA:
        raise ValueError('Source D7 différente. / D7 source differs.')
    functions = [node for node in ast.parse(raw).body if isinstance(node, ast.FunctionDef) and node.name == '_fit_case']
    if len(functions) != 1:
        raise ValueError('Fonction D7 ambiguë. / Ambiguous D7 function.')
    original = functions[0]
    clone = copy.deepcopy(original)
    matches = [node for node in ast.walk(clone) if isinstance(node, ast.Assign)
               and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
               and node.targets[0].id == 'initial']
    if len(matches) != 1:
        raise ValueError('Initialisation ambiguë. / Ambiguous initial assignment.')
    call = matches[0].value
    if (not isinstance(call, ast.Call) or not isinstance(call.func, ast.Attribute)
            or not isinstance(call.func.value, ast.Name) or call.func.value.id != 'np'
            or call.func.attr != 'array' or len(call.args) != 1 or call.keywords
            or not isinstance(call.args[0], ast.List) or len(call.args[0].elts) != 5
            or any(not isinstance(item, ast.Constant) or type(item.value) is not float or item.value != 0.
                   for item in call.args[0].elts[:2])):
        raise ValueError('Structure initiale différente. / Initial structure differs.')
    original_literals = copy.deepcopy(call.args[0].elts[:2])
    for index, value in enumerate(offset):
        call.args[0].elts[index] = ast.copy_location(ast.Constant(value=float(value)), original_literals[index])
    changed_dump = ast.dump(clone, include_attributes=False)
    restored = copy.deepcopy(clone)
    target = next(node for node in ast.walk(restored) if isinstance(node, ast.Assign)
                  and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
                  and node.targets[0].id == 'initial')
    target.value.args[0].elts[:2] = original_literals
    expected = ast.dump(original, include_attributes=False)
    if ast.dump(restored, include_attributes=False) != expected:
        raise ValueError('Modification AST supplémentaire. / Additional AST change.')
    zero_identical = tuple(offset) == STARTS[0] and changed_dump == expected
    if tuple(offset) == STARTS[0] and not zero_identical:
        raise ValueError('Clone zéro différent. / Zero-start AST differs.')
    namespace = parent.__dict__.copy()
    exec(compile(ast.fix_missing_locations(ast.Module(body=[clone], type_ignores=[])),
                 str(ROOT / D7_PATH), 'exec'), namespace)
    proof = dict(ast_restored_identical=True, zero_ast_identical=zero_identical,
                 only_initial_centre_changed=True, start_offset_pixels=list(offset))
    return namespace['_fit_case'], proof


def _context(parent, image, guide):
    """FR : Préparer une fois pixels, guide et quatre fonds, sans les déplacer.
    EN: Prepare pixels, guide and four backgrounds once without moving them.
    """
    guide_array = parent._position(guide)
    values, xx, yy, parity, invalid, complete = parent._cutout(image, guide_array)
    if not complete:
        raise ValueError('Fenêtre fictive incomplète. / Incomplete synthetic window.')
    backgrounds = [parent._background(values, xx, yy, parity, invalid, guide_array, group)
                   for group in range(4)]
    for array in (values, xx, yy, parity, invalid, guide_array):
        array.setflags(write=False)
    return values, xx, yy, parity, invalid, guide_array, backgrounds


def _snapshot(context):
    arrays = context[:6]
    digest = hashlib.sha256()
    for array in arrays:
        digest.update(str(array.shape).encode('ascii') + str(array.dtype).encode('ascii') + array.tobytes())
    digest.update(json.dumps(context[6], sort_keys=True, allow_nan=False).encode('utf-8'))
    return digest.hexdigest()


def _compare_endpoints(results):
    """FR : Conserver les dix paires, sans choix du meilleur départ.
    EN: Retain all ten pairs without selecting the best start.
    Historical refusal is independent of finite-field endpoint comparison.
    """
    if not isinstance(results, list) or len(results) != 5 or any(not isinstance(r, dict) for r in results):
        raise ValueError('Cinq résultats requis. / Five results required.')
    pairs = []
    for left, right in itertools.combinations(range(5), 2):
        a, b = results[left], results[right]
        successes = [case.get('nonlinear_success') for case in (a, b)]
        if any(value is not None and type(value) is not bool for value in successes):
            raise ValueError('Convergence invalide. / Invalid convergence flag.')
        active = False
        missing_bounds = False
        for case in (a, b):
            for name in ('linear_active_bounds', 'nonlinear_active_bounds'):
                flags = case.get(name)
                if flags is None:
                    missing_bounds = True
                elif (not isinstance(flags, list) or len(flags) != (4 if name == 'linear_active_bounds' else 5) or
                      any(type(v) not in (int, float) or not math.isfinite(v) or v not in (-1, 0, 1) for v in flags)):
                    raise ValueError('Bornes invalides. / Invalid active bounds.')
                else:
                    active = active or any(flags)
        centres = [case.get('centre_native_pixels') for case in (a, b)]
        objectives = [case.get('weighted_rss') for case in (a, b)]
        for centre in centres:
            if centre is not None:
                if not isinstance(centre, list) or len(centre) != 2:
                    raise ValueError('Centre invalide. / Invalid centre.')
                for value in centre:
                    _finite(value, 'centre')
        for objective in objectives:
            if objective is not None:
                _finite(objective, 'weighted_rss', nonnegative=True)
        distance = None if None in centres else math.hypot(centres[0][0]-centres[1][0], centres[0][1]-centres[1][1])
        difference = None if None in objectives else _relative(*objectives)
        centre_agreement = None if distance is None else distance <= CENTRE_TOLERANCE
        objective_agreement = None if difference is None else difference <= OBJECTIVE_TOLERANCE
        if successes.count(False) == 1 and successes.count(True) == 1:
            category = 'start_dependent_failure'
        elif successes == [False, False]:
            category = 'both_failed'
        elif None in successes or distance is None or difference is None:
            category = 'missing_fields'
        elif centre_agreement and objective_agreement:
            category = 'agreement'
        elif not centre_agreement and not objective_agreement:
            category = 'centre_and_objective_disagreement'
        elif not centre_agreement:
            category = 'equivalent_objective_different_centres'
        else:
            category = 'centre_equivalent_objective_disagreement'
        pairs.append(dict(left_start_id=left, right_start_id=right,
            centre_distance_pixels=distance, objective_relative_difference=difference,
            centre_agreement=centre_agreement, objective_agreement=objective_agreement,
            category=category, active_bounds_present=bool(active),
            convergence_left=successes[0], convergence_right=successes[1],
            interpretation_limited=bool(active or missing_bounds or successes != [True, True]
                                        or distance is None or difference is None)))
    return pairs


def _image_rows():
    rows = []
    for condition in range(8):
        phase = ((40.25, 40.75), (40.65, 40.10))[condition//4]
        for realisation in (*range(8), 'noiseless'):
            image_id = 'c' + str(condition) + '-' + ('noiseless' if realisation == 'noiseless' else 'r'+str(realisation))
            rows.append(dict(image_id=image_id, condition=condition, realisation=realisation,
                path='images/'+image_id+'.npy', guide=dict(x=math.floor(phase[0]+.5), y=math.floor(phase[1]+.5))))
    return rows


def _manifest(bank, expected_profile=None):
    """FR : Valider 72 chemins précis sans ouvrir pixels ou vérité.
    EN: Validate 72 exact paths without opening pixels or truth.
    Only the nine selected NPY files are read later by predict.
    """
    parent = _parent()
    base = parent._safe_local(bank)
    path = base / 'manifest.json'
    digest = parent._sha(path)
    document = parent._load(path)
    if (document.get('schema') != 'gar-stellar-start-bank-1' or document.get('complete') is not True
            or document.get('products_valid') is not True
            or document.get('blind_study') is not False
            or not isinstance(document.get('images'), list) or len(document['images']) != 72
            or not isinstance(document.get('truth_sha256'), str)
            or not parent.SHA256.fullmatch(document['truth_sha256'])):
        raise ValueError('Manifeste incomplet. / Incomplete bank manifest.')
    if expected_profile is not None and document.get('source_profile') != expected_profile:
        raise ValueError('Environnement du banc différent. / Bank environment differs.')
    for row, expected in zip(document['images'], _image_rows()):
        if (not isinstance(row, dict) or set(row) != set(expected) | {'sha256'}
                or any(type(row.get(key)) is not type(value) or row.get(key) != value for key, value in expected.items())
                or not isinstance(row.get('sha256'), str) or not parent.SHA256.fullmatch(row['sha256'])):
            raise ValueError('Registre des images différent. / Image ledger differs.')
    return document, path, digest


def _read_image(bank, row):
    """FR : Lire ce seul NPY nommé, sans pickle ni remappage mémoire.
    EN: Read only this named NPY, without pickle or memory mapping.
    Header size and file size are bounded before the array is used.
    """
    import numpy as np
    parent = _parent()
    expected = {item['image_id']: item for item in _image_rows()}.get(row.get('image_id'))
    if expected is None or row.get('path') != expected['path']:
        raise ValueError('Chemin NPY non prévu. / Unregistered NPY path.')
    path = parent._safe_local(Path(bank) / expected['path'])
    if path.stat().st_size > 128*1024 or parent._sha(path) != row['sha256']:
        raise ValueError('NPY modifié ou trop grand. / Changed or oversized NPY.')
    with path.open('rb') as stream:
        # FR : Contrôler la forme déclarée avant toute allocation par np.load.
        # EN: Check declared shape before np.load can allocate an array.
        version = np.lib.format.read_magic(stream)
        if version == (1, 0):
            shape, fortran, dtype = np.lib.format.read_array_header_1_0(stream, max_header_size=4096)
        elif version == (2, 0):
            shape, fortran, dtype = np.lib.format.read_array_header_2_0(stream, max_header_size=4096)
        else:
            raise ValueError('Version NPY non prévue. / Unsupported NPY version.')
        if (shape != (81, 81) or fortran or dtype != np.dtype('float64') or dtype.hasobject
                or path.stat().st_size != stream.tell()+81*81*8):
            raise ValueError('En-tête NPY hors contrat. / NPY header outside contract.')
        stream.seek(0)
        image = np.load(stream, allow_pickle=False, max_header_size=4096)
        if stream.read(1):
            raise ValueError('Octets NPY supplémentaires. / Trailing NPY bytes.')
    if (not isinstance(image, np.ndarray) or image.dtype != np.dtype('float64')
            or image.shape != (81, 81) or not np.isfinite(image).all()):
        raise ValueError('Tableau NPY hors contrat. / NPY array outside contract.')
    image.setflags(write=False)
    return image


def _write_failure(out, exc, **details):
    _parent()._write(out / 'failure.json', dict(complete=False, products_valid=False, exit_code=2,
        error=type(exc).__name__ + ': ' + str(exc), **details), json_document=True)


def _invalidate_created(out, filename, document, exc):
    """FR : Invalider seulement notre produit neuf, sans supprimer les preuves.
    EN: Invalidate only our new product without deleting partial evidence.
    """
    parent = _parent()
    destination = parent._safe_local(out / filename)
    if destination.exists() and isinstance(document, dict):
        document.update(complete=False, products_valid=False, exit_code=2,
                        integrity_error=type(exc).__name__+': '+str(exc))
        with destination.open('w', encoding='utf-8', newline='\n') as stream:
            json.dump(document, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write('\n')


def _save_completed(out, filename, document, integrity):
    """FR : Vérifier avant/après le JSON final ; invalider notre propre sortie.
    EN: Check before/after final JSON; invalidate only our newly created output.
    Completion covers this final check, never future file immutability.
    """
    parent = _parent()
    integrity()
    document.update(complete=True, products_valid=True, exit_code=0,
                    completion_scope='through_final_integrity_check_only')
    parent._write(out / filename, document, json_document=True)
    try:
        integrity()
    except Exception as exc:
        document.update(complete=False, products_valid=False, exit_code=2,
                        sources_unchanged=False, inputs_unchanged=False,
                        integrity_error=type(exc).__name__+': '+str(exc))
        destination = parent._safe_local(out / filename)
        with destination.open('w', encoding='utf-8', newline='\n') as stream:
            json.dump(document, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write('\n')
        raise


def prepare(output):
    """FR : Créer une fois le banc fixé, vérité séparée du manifeste.
    EN: Create the fixed bank once, separating truth from prediction metadata.
    This reserved generator must run only after publication of frozen sources.
    """
    import numpy as np
    parent = _parent()
    before = _profile()
    out = parent._new(output)
    try:
        images = parent._safe_local(out / 'images')
        images.mkdir()
        offsets = ((-.2, .1), (.3, -.2), (.1, .4), (-.3, -.1))
        rows, answers = [], []
        for descriptor in _image_rows():
            row = copy.deepcopy(descriptor)
            condition, realisation = row['condition'], row['realisation']
            phase = ((40.25, 40.75), (40.65, 40.10))[condition//4]
            sigma = (1.6, 2.8)[(condition//2) % 2]
            flux = (80000., 200000.)[condition % 2]
            seed = None if realisation == 'noiseless' else 2026121612+100*condition+realisation
            image = _render_image(shape=(81, 81), phase=phase, sigma=sigma, flux=flux,
                offsets=offsets, noise_sigma=0. if seed is None else 250., seed=seed)
            path = parent._safe_local(out / row['path'])
            with path.open('xb') as stream:
                np.save(stream, image, allow_pickle=False)
            row['sha256'] = parent._sha(path)
            rows.append(row)
            answers.append(dict(image_id=row['image_id'], centres_native_pixels={group: [phase[0]+dx, phase[1]+dy]
                for group, (dx, dy) in zip(GROUP_IDS, offsets)}, phase=list(phase), sigma_pixels=sigma,
                flux_coefficient_adu=flux, noise_seed=seed))
        truth = dict(schema='gar-stellar-start-truth-1', known_public_design=True, images=answers)
        parent._write(out / 'truth.json', truth, json_document=True)
        truth_sha = parent._sha(out / 'truth.json')
        document = dict(schema='gar-stellar-start-bank-1', complete=True, products_valid=True,
            exit_code=0, blind_study=False, source_profile=before, images=rows, truth_sha256=truth_sha)
        def integrity():
            if _profile() != before or parent._sha(out / 'truth.json') != truth_sha:
                raise ValueError('Source ou vérité modifiée. / Changed source or truth.')
            if any(parent._sha(out / row['path']) != row['sha256'] for row in rows):
                raise ValueError('Image préparée modifiée. / Prepared image changed.')
        generation = dict(schema='gar-stellar-start-generation-1', source_profile_before=before,
            source_profile_after=before, numerical_environment=_numeric_environment(),
            synthetic_images_generated=72, sources_unchanged=True, inputs_unchanged=True,
            real_images_read=False, production_prf_imported=False)
        parent._write(out / 'generation.json', generation, json_document=True)
        _save_completed(out, 'manifest.json', document, integrity)
        return document
    except Exception as exc:
        _write_failure(out, exc)
        raise


def _parent_snapshot(parent):
    # FR : État applicatif ciblé ; les caches internes NumPy ne sont pas comparés.
    # EN: Target application state; do not compare internal NumPy caches.
    names = ('_fit_case', '_position', '_cutout', '_background', '_empty_case', '_full_covariance', 'prf')
    return ({name: parent.__dict__[name] for name in names}, copy.deepcopy(parent.PARAMETERS))


def _check_parent(parent, snapshot):
    objects, parameters = snapshot
    if any(parent.__dict__.get(name) is not value for name, value in objects.items()) or parent.PARAMETERS != parameters:
        raise ValueError('État parent modifié. / Parent application state changed.')


def predict(bank, *, condition, output):
    """FR : Prédire un lot, sans ouvrir ni hacher la vérité.
    EN: Predict one batch without opening or hashing truth.
    Preserve all cases and direct controls; no best endpoint supplies another start.
    """
    if type(condition) is not int or condition not in range(8):
        raise ValueError('Condition entière 0..7 requise. / Integer condition 0..7 required.')
    parent = _parent()
    before = _profile()
    document, manifest_path, manifest_sha = _manifest(bank, before)
    selected = [row for row in document['images'] if row['condition'] == condition]
    engine = _engines()
    application = _parent_snapshot(engine)
    clones, proofs = [], []
    for offset in STARTS:
        function, proof = _clone_fit_case(engine, offset)
        clones.append(function)
        proofs.append(proof)
    out = parent._new(output)
    rows, controls = [], []
    result, seal = None, None
    try:
        progress = parent._safe_local(out / 'progress.jsonl')
        with progress.open('x', encoding='utf-8', newline='\n') as stream:
            for descriptor in selected:
                image = _read_image(bank, descriptor)
                image_before = hashlib.sha256(image.tobytes()).hexdigest()
                context = _context(engine, image, descriptor['guide'])
                snapshot = _snapshot(context)
                values, xx, yy, parity, invalid, guide, backgrounds = context
                for group, group_id in enumerate(GROUP_IDS):
                    zero = None
                    for start_id, function in enumerate(clones):
                        result = function(values, xx, yy, parity, invalid, guide, backgrounds[group],
                                          group=group, name='primary', radius=12, constant=False)
                        row = dict(image_id=descriptor['image_id'], condition=condition,
                            realisation=descriptor['realisation'], group_id=group_id, start_id=start_id,
                            start_offset_pixels=list(STARTS[start_id]), result=result)
                        rows.append(row)
                        stream.write(json.dumps(dict(kind='clone', **row), ensure_ascii=False, allow_nan=False)+'\n')
                        stream.flush()
                        if start_id == 0:
                            zero = result
                        if _snapshot(context) != snapshot:
                            raise ValueError('Entrée du clone modifiée. / Clone input changed.')
                        _check_parent(engine, application)
                    if condition in (0, 7) and descriptor['realisation'] in (0, 'noiseless'):
                        direct = engine._fit_case(values, xx, yy, parity, invalid, guide, backgrounds[group],
                                                  group=group, name='primary', radius=12, constant=False)
                        control = dict(image_id=descriptor['image_id'], group_id=group_id,
                                       result=direct, matches_zero_clone=_equivalent(direct, zero))
                        controls.append(control)
                        stream.write(json.dumps(dict(kind='direct_control', **control), ensure_ascii=False, allow_nan=False)+'\n')
                        stream.flush()
                        if not control['matches_zero_clone']:
                            raise ValueError('Contrôle direct différent. / Direct zero-start control differs.')
                        if _snapshot(context) != snapshot:
                            raise ValueError('Entrée du parent modifiée. / Direct parent input changed.')
                        _check_parent(engine, application)
                if hashlib.sha256(image.tobytes()).hexdigest() != image_before:
                    raise ValueError('Image mémoire modifiée. / In-memory image changed.')
        expected_controls = 8 if condition in (0, 7) else 0
        if len(rows) != 180 or len(controls) != expected_controls:
            raise ValueError('Lot incomplet. / Incomplete prediction batch.')
        result = dict(schema='gar-stellar-start-prediction-1', condition=condition,
            source_profile_before=before, source_profile_after=before, manifest_sha256=manifest_sha,
            declared_truth_sha256=document['truth_sha256'], truth_opened=False, truth_hashed=False,
            blind_study=False, rows=rows, direct_controls=controls, clone_proofs=proofs,
            counts=dict(clone_fits=len(rows), direct_parent_controls=len(controls)),
            numerical_environment=_numeric_environment(), sources_unchanged=True, inputs_unchanged=True,
            parent_application_unchanged=True, best_start_selected=False, mean_centre_computed=False,
            historical_decisions_changed=False)
        def integrity():
            _check_parent(engine, application)
            if _profile() != before or parent._sha(manifest_path) != manifest_sha:
                raise ValueError('Source ou manifeste modifié. / Source or manifest changed.')
            for descriptor in selected:
                if parent._sha(parent._safe_local(Path(bank) / descriptor['path'])) != descriptor['sha256']:
                    raise ValueError('NPY sélectionné modifié. / Selected NPY changed.')
        _save_completed(out, 'predictions.json', result, integrity)
        seal = dict(schema='gar-stellar-start-prediction-seal-1', complete=True, condition=condition,
            image_ids=[row['image_id'] for row in selected], manifest_sha256=manifest_sha,
            predictions_sha256=parent._sha(out / 'predictions.json'))
        parent._write(out / 'prediction-seal.json', seal, json_document=True)
        integrity()
        if parent._sha(out / 'predictions.json') != seal['predictions_sha256']:
            raise ValueError('Prédiction modifiée après sceau. / Prediction changed after sealing.')
        return result
    except Exception as exc:
        _invalidate_created(out, 'predictions.json', result, exc)
        _invalidate_created(out, 'prediction-seal.json', seal, exc)
        completed = {(row['image_id'], row['group_id'], row['start_id']) for row in rows}
        pending = [dict(image_id=descriptor['image_id'], group_id=group_id, start_id=start_id,
                        reason='batch_interrupted: '+type(exc).__name__)
                   for descriptor in selected for group_id in GROUP_IDS for start_id in range(5)
                   if (descriptor['image_id'], group_id, start_id) not in completed]
        completed_direct = {(control['image_id'], control['group_id']) for control in controls}
        pending_direct = [dict(image_id=descriptor['image_id'], group_id=group_id,
                               reason='batch_interrupted: '+type(exc).__name__)
            for descriptor in selected if condition in (0, 7) and descriptor['realisation'] in (0, 'noiseless')
            for group_id in GROUP_IDS if (descriptor['image_id'], group_id) not in completed_direct]
        _write_failure(out, exc, completed_clone_fits=len(rows), completed_direct_controls=len(controls),
                       unprocessed_cases=pending, unprocessed_direct_controls=pending_direct)
        raise


def _validate_case(result):
    if (not isinstance(result, dict) or result.get('case_id') != 'primary'
            or result.get('status') not in ('accepted', 'refused')
            or type(result.get('accepted')) is not bool
            or result['accepted'] != (result['status'] == 'accepted')
            or not isinstance(result.get('refusal_reasons'), list)
            or any(not isinstance(reason, str) or not reason for reason in result['refusal_reasons'])
            or bool(result['refusal_reasons']) == result['accepted']
            or type(result.get('full_parameter_count')) is not int or result['full_parameter_count'] != 9):
        raise ValueError('Résultat D7 mal formé. / Malformed D7 case result.')


def _prediction(bank_document, manifest_sha, directory, condition, profile):
    """FR : Contrôler un sceau complet sans ouvrir la vérité ou un NPY.
    EN: Check one complete seal without opening truth or any NPY.
    Declared control equality is checked again against the saved zero clone.
    """
    parent = _parent()
    directory = parent._safe_local(directory)
    if (directory / 'failure.json').exists():
        raise ValueError('Lot ayant échoué. / Prediction batch has a failure record.')
    path, seal_path = directory / 'predictions.json', directory / 'prediction-seal.json'
    seal = parent._load(seal_path)
    predicted_sha = parent._sha(path)
    selected = [row for row in bank_document['images'] if row['condition'] == condition]
    if (seal.get('schema') != 'gar-stellar-start-prediction-seal-1' or seal.get('complete') is not True
            or type(seal.get('condition')) is not int or seal['condition'] != condition
            or seal.get('image_ids') != [row['image_id'] for row in selected]
            or seal.get('manifest_sha256') != manifest_sha or seal.get('predictions_sha256') != predicted_sha):
        raise ValueError('Sceau de prédiction invalide. / Invalid prediction seal.')
    document = parent._load(path)
    for flag in ('complete', 'products_valid', 'sources_unchanged', 'inputs_unchanged', 'parent_application_unchanged'):
        if document.get(flag) is not True:
            raise ValueError('Prédiction incomplète / Incomplete prediction: ' + flag)
    for flag in ('truth_opened', 'truth_hashed', 'blind_study', 'best_start_selected',
                 'mean_centre_computed', 'historical_decisions_changed'):
        if document.get(flag) is not False:
            raise ValueError('Drapeau de prédiction invalide / Invalid prediction flag: ' + flag)
    direct_count = 8 if condition in (0, 7) else 0
    if (document.get('schema') != 'gar-stellar-start-prediction-1'
            or type(document.get('condition')) is not int or document['condition'] != condition
            or type(document.get('exit_code')) is not int or document['exit_code'] != 0
            or document.get('source_profile_before') != profile or document.get('source_profile_after') != profile
            or document.get('manifest_sha256') != manifest_sha
            or document.get('declared_truth_sha256') != bank_document['truth_sha256']
            or document.get('counts') != dict(clone_fits=180, direct_parent_controls=direct_count)):
        raise ValueError('Filiation de prédiction différente. / Prediction provenance differs.')
    proofs = document.get('clone_proofs')
    if not isinstance(proofs, list) or len(proofs) != 5:
        raise ValueError('Preuves AST absentes. / Missing AST proofs.')
    for index, proof in enumerate(proofs):
        if (proof.get('ast_restored_identical') is not True or proof.get('only_initial_centre_changed') is not True
                or proof.get('zero_ast_identical') is not (index == 0)
                or proof.get('start_offset_pixels') != list(STARTS[index])):
            raise ValueError('Preuve AST différente. / AST proof differs.')
    rows = document.get('rows')
    if not isinstance(rows, list) or len(rows) != 180:
        raise ValueError('180 cas primaires requis. / 180 primary cases required.')
    index = 0
    lookup = {}
    for descriptor in selected:
        for group_id in GROUP_IDS:
            endpoints = []
            for start_id in range(5):
                row = rows[index]
                index += 1
                expected = dict(image_id=descriptor['image_id'], condition=condition,
                    realisation=descriptor['realisation'], group_id=group_id, start_id=start_id,
                    start_offset_pixels=list(STARTS[start_id]))
                if not isinstance(row, dict) or any(row.get(key) != value for key, value in expected.items()):
                    raise ValueError('Ordre des cas différent. / Case ledger order differs.')
                if type(row.get('condition')) is not int or type(row.get('start_id')) is not int:
                    raise ValueError('Indice non entier. / Noninteger case index.')
                _validate_case(row.get('result'))
                endpoints.append(row['result'])
            # FR : Vérifier les nombres même avant l'ouverture des réponses.
            # EN: Validate endpoint numbers even before answers are opened.
            _compare_endpoints(endpoints)
            lookup[(descriptor['image_id'], group_id)] = endpoints
    controls = document.get('direct_controls')
    expected_controls = [(row['image_id'], group_id) for row in selected
                         if condition in (0, 7) and row['realisation'] in (0, 'noiseless') for group_id in GROUP_IDS]
    if not isinstance(controls, list) or len(controls) != direct_count:
        raise ValueError('Contrôles directs incomplets. / Incomplete direct controls.')
    for control, key in zip(controls, expected_controls):
        if (control.get('image_id') != key[0] or control.get('group_id') != key[1]
                or control.get('matches_zero_clone') is not True
                or not _equivalent(control.get('result'), lookup[key][0])):
            raise ValueError('Contrôle direct incohérent. / Inconsistent direct control.')
    return document, [(path, predicted_sha), (seal_path, parent._sha(seal_path))]


def _comparator_controls():
    """FR : Déclarer cinq réponses pour chaque témoin, sans solveur.
    EN: Declare five answers for each comparator control without a solver.
    Four positive-control pairs differ; six unchanged pairs still agree.
    """
    baseline = dict(centre_native_pixels=[0., 0.], weighted_rss=1., nonlinear_success=True,
                    linear_active_bounds=[0]*4, nonlinear_active_bounds=[0]*5)
    negative = [copy.deepcopy(baseline) for _ in range(5)]
    positive = copy.deepcopy(negative)
    positive[-1].update(centre_native_pixels=[.01, 0.], weighted_rss=2.)
    results = []
    for name, data, expected in (('negative', negative, {'agreement': 10}),
            ('positive', positive, {'agreement': 6, 'centre_and_objective_disagreement': 4})):
        pairs = _compare_endpoints(data)
        counts = dict(Counter(pair['category'] for pair in pairs))
        results.append(dict(control_id=name, declared_endpoints=data, pairs=pairs,
                            expected_categories=expected, observed_categories=counts,
                            answers_match=counts == expected, solver_called=False))
    return results


def _comparison_report(result):
    counts = result['counts']
    lines = ['# Départs internes / Internal starts', '',
        'Banc fictif public, non aveugle. / Public synthetic bank, not blind.',
        'Aucune sélection du meilleur départ ou moyenne des centres. / No best-start selection or centre averaging.', '',
        '| Objet / Item | Nombre / Count |', '|---|---:|']
    for key in ('clone_fits', 'direct_parent_controls', 'problems', 'pairs'):
        lines.append('| '+key+' | '+str(counts[key])+' |')
    for key, value in counts['pair_categories'].items():
        lines.append('| '+key+' | '+str(value)+' |')
    lines += ['', '`1e-3` pixel pour les centres ; `1e-6` relatif pour weighted_rss.',
        '`1e-3` pixel for centres; `1e-6` relative for weighted_rss.',
        'Égalité à la tolérance incluse. / Equality at a tolerance is included.',
        'Les limites historiques d’admission restent séparées. / Historical admission limits stay separate.',
        'Chaque refus, non-convergence, borne et champ absent reste dans comparison.json et les prédictions.',
        'Every refusal, nonconvergence, bound and missing field remains in comparison.json and predictions.',
        'Les distances à la vérité sont descriptives, sans nouvelle admission. / Truth distances are descriptive, without new admission.',
        'Un accord ne prouve ni optimum global, unicité ou précision instrumentale.',
        'Agreement establishes neither a global optimum, uniqueness nor instrumental precision.',
        'Des centres différents avec objectif équivalent restent compatibles avec plusieurs mécanismes, dont H2.',
        'Different centres with equivalent objectives remain compatible with multiple mechanisms, including H2.',
        'Aucune image réelle, identité, horloge, orientation, mobilité ou astrométrie absolue qualifiée.',
        'No real image, identity, clock, orientation, motion or absolute astrometry is qualified.']
    return '\n'.join(lines)


def _comparison_svg(result):
    rows = list(result['counts']['pair_categories'].items())
    height = 110+40*len(rows)
    description = '; '.join(name+': '+str(count) for name, count in rows)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="'+str(height)+'" viewBox="0 0 1000 '+str(height)+'" role="img" aria-labelledby="title desc">',
        '<title id="title">Départs fictifs / Synthetic starts</title>',
        '<desc id="desc">'+html.escape(description)+'. Non aveugle / Not blind.</desc>',
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="sans-serif" font-size="17" fill="#17212b">',
        '<text x="24" y="32">2880 paires conservées / 2880 retained pairs; aucun meilleur départ / no best start</text>']
    for index, (name, count) in enumerate(rows):
        parts.append('<text x="24" y="'+str(75+40*index)+'">'+html.escape(name)+': '+str(count)+'</text>')
    return '\n'.join(parts+['</g></svg>'])


def compare(bank, *, predictions, output):
    """FR : Vérifier les huit sceaux avant toute lecture de vérité.
    EN: Verify all eight seals before any truth read, using standard libraries.
    Failure and bound signatures coexist with pair distances; no endpoint is selected.
    """
    parent = _parent()
    before = _profile()
    bank_document, manifest_path, manifest_sha = _manifest(bank, before)
    if (not isinstance(predictions, (list, tuple)) or len(predictions) != 8
            or len({str(parent._safe_local(path)) for path in predictions}) != 8):
        raise ValueError('Huit lots distincts requis. / Eight distinct prediction batches required.')
    batches, pins = [], [(manifest_path, manifest_sha)]
    # FR : Aucun chemin truth.json n'est lu ou haché dans cette boucle.
    # EN: No truth.json path is read or hashed within this loop.
    for condition, directory in enumerate(predictions):
        document, batch_pins = _prediction(bank_document, manifest_sha, directory, condition, before)
        batches.append(document)
        pins.extend(batch_pins)
    controls = _comparator_controls()
    if not all(control['answers_match'] for control in controls):
        raise ValueError('Témoin du comparateur différent. / Comparator control differs.')
    def integrity():
        if _profile() != before or any(parent._sha(path) != digest for path, digest in pins):
            raise ValueError('Source ou entrée modifiée. / Source or sealed input changed.')
    integrity()
    truth_path = parent._safe_local(Path(bank) / 'truth.json')
    if parent._sha(truth_path) != bank_document['truth_sha256']:
        raise ValueError('Vérité modifiée. / Truth hash differs.')
    truth = parent._load(truth_path)
    pins.append((truth_path, bank_document['truth_sha256']))
    answers = truth.get('images')
    if (truth.get('schema') != 'gar-stellar-start-truth-1' or truth.get('known_public_design') is not True
            or not isinstance(answers, list) or len(answers) != 72
            or [row.get('image_id') for row in answers] != [row['image_id'] for row in bank_document['images']]):
        raise ValueError('Registre de vérité différent. / Truth ledger differs.')
    truth_lookup = {}
    for answer in answers:
        centres = answer.get('centres_native_pixels')
        if not isinstance(centres, dict) or set(centres) != set(GROUP_IDS):
            raise ValueError('Quatre vérités de groupe requises. / Four group truths required.')
        for group_id, centre in centres.items():
            if not isinstance(centre, list) or len(centre) != 2:
                raise ValueError('Vérité de centre invalide. / Invalid true centre.')
            for value in centre:
                _finite(value, 'truth coordinate')
            truth_lookup[(answer['image_id'], group_id)] = centre
    out = parent._new(output)
    try:
        problems = []
        statuses = Counter()
        for batch in batches:
            rows = batch['rows']
            for index in range(0, len(rows), 5):
                subset = rows[index:index+5]
                key = (subset[0]['image_id'], subset[0]['group_id'])
                endpoints = [row['result'] for row in subset]
                target = truth_lookup[key]
                distances = []
                for endpoint in endpoints:
                    statuses[endpoint['status']] += 1
                    centre = endpoint.get('centre_native_pixels')
                    distances.append(None if centre is None else math.hypot(centre[0]-target[0], centre[1]-target[1]))
                problems.append(dict(image_id=key[0], group_id=key[1],
                    condition=batch['condition'], truth_distances_pixels=distances,
                    recorded_statuses=[endpoint['status'] for endpoint in endpoints],
                    recorded_refusal_reasons=[copy.deepcopy(endpoint['refusal_reasons']) for endpoint in endpoints],
                    pairs=_compare_endpoints(endpoints)))
        pair_counts = Counter(pair['category'] for problem in problems for pair in problem['pairs'])
        counts = dict(clone_fits=sum(len(batch['rows']) for batch in batches),
            direct_parent_controls=sum(len(batch['direct_controls']) for batch in batches),
            problems=len(problems), pairs=sum(pair_counts.values()),
            pair_categories={name: pair_counts[name] for name in PAIR_CATEGORIES},
            recorded_statuses={name: statuses[name] for name in ('accepted', 'refused')},
            pairs_with_active_bounds=sum(pair['active_bounds_present'] for p in problems for pair in p['pairs']),
            pairs_with_limited_interpretation=sum(pair['interpretation_limited'] for p in problems for pair in p['pairs']))
        if [counts[key] for key in ('clone_fits', 'direct_parent_controls', 'problems', 'pairs')] != [1440, 16, 288, 2880]:
            raise ValueError('Comparaison incomplète. / Incomplete full comparison.')
        result = dict(schema='gar-stellar-start-comparison-1', source_profile_before=before,
            source_profile_after=before, manifest_sha256=manifest_sha, truth_opened=True,
            truth_opened_after_eight_verified_seals=True, native_modules_imported_by_compare=False,
            blind_study=False, best_start_selected=False, mean_centre_computed=False,
            historical_decisions_changed=False, instrumental_precision_qualified=False,
            input_pins=[dict(path=path.relative_to(parent.BENCHMARK_BASE).as_posix(), sha256=digest)
                        for path, digest in pins],
            sources_unchanged=True, inputs_unchanged=True, counts=counts,
            numerical_markers=dict(centre_pixels=CENTRE_TOLERANCE, objective_relative=OBJECTIVE_TOLERANCE,
                                   direct_control_relative=DIRECT_TOLERANCE),
            problems=problems, comparator_controls=controls,
            h1_scope='synthetic grid only; mixed signatures can remain indecisive')
        parent._write(out / 'report.md', _comparison_report(result))
        parent._write(out / 'starts.svg', _comparison_svg(result))
        _save_completed(out, 'comparison.json', result, integrity)
        return result
    except Exception as exc:
        _write_failure(out, exc)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    child = commands.add_parser('prepare', help='Créer le banc fictif après gel / Prepare synthetic bank after freeze')
    child.add_argument('output', type=Path)
    child = commands.add_parser('predict', help='Prédire une condition sans vérité / Predict one condition without truth')
    child.add_argument('bank', type=Path)
    child.add_argument('--condition', type=int, required=True)
    child.add_argument('--output', type=Path, required=True)
    child = commands.add_parser('compare', help='Comparer huit lots scellés / Compare eight sealed batches')
    child.add_argument('bank', type=Path)
    child.add_argument('--predictions', type=Path, nargs=8, required=True)
    child.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'prepare':
            prepare(args.output)
        elif args.command == 'predict':
            predict(args.bank, condition=args.condition, output=args.output)
        else:
            compare(args.bank, predictions=args.predictions, output=args.output)
        return 0
    except (ValueError, OSError, TypeError, KeyError, RecursionError, OverflowError) as exc:
        print('Départs interrompus / Start probe stopped: '+str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
