# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Exercice ouvert de quatre centres propres, avec réponses séparées.
EN: Open exercise of four independent parity centres with separate answers.

Explicit new pipeline: no old array, prediction, answer or fitter is reused.
Generation integrates Gaussian densities without the production PRF. Every
prediction retains four groups and twenty states. A complete open comparison
can fail its declared targets; it creates no receipt authorizing real images.
"""
import argparse
from collections import Counter
from statistics import median
import hashlib
import importlib.metadata
import importlib.util
import json
import math
import os
from pathlib import Path
import stat
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_BASE = Path(os.environ.get('GAR_BENCHMARK_BASE', str(
    next((p.parent for p in ROOT.parents if p.name == 'local'), ROOT)))).absolute()
PROFILE_ID = 'guided_stellar_prf_by_parity_v1'
MODEL_PATH = 'examples/guided_stellar_prf_by_parity.py'
MODEL_SHA256 = '7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4'
PRF_PATH = 'examples/pixel_integrated_prf.py'
PRF_SHA256 = '10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a'
VARIANTS = ('primary', 'radius_10', 'radius_14', 'dilated_mask',
            'constant_background')
GROUP_IDS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
CRITERIA = dict(profiles_expected=32, centres_expected=128, maximum_centre_error_pixels=.5,
                maximum_median_bias_norm_pixels=.15)
TIME_LIMIT_SECONDS = 600
MAX_GL_DIFFERENCE_ADU = .0001


def _sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024**2), b''):
            h.update(block)
    return h.hexdigest()


def _safe_local(path):
    """FR : Refuser traversée, lien et point de réanalyse avant toute lecture.
    EN: Refuse traversal, links and reparse points before artifact access.
    """
    path = Path(path).absolute()
    if '..' in path.parts:
        raise ValueError('Traversée refusée. / Parent traversal refused.')
    try:
        relative = path.relative_to(BENCHMARK_BASE)
    except ValueError as exc:
        raise ValueError('Hors base locale. / Outside benchmark base.') from exc
    if not relative.parts or relative.parts[0] != 'local':
        raise ValueError('Dossier local/ requis. / local/ directory required.')
    for candidate in (path, *path.parents):
        if candidate.is_symlink() or getattr(candidate, 'is_junction', lambda: False)():
            raise ValueError('Lien refusé. / Link or junction refused.')
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            continue
        if getattr(info, 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 1024):
            raise ValueError('Point de réanalyse refusé. / Reparse point refused.')
    return path


def _save(path, value):
    path = _safe_local(path)
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)


def _load(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Clé répétée. / Duplicate JSON key: ' + key)
            result[key] = value
        return result
    def constant(value):
        raise ValueError('JSON non fini. / Nonfinite JSON: ' + value)
    with _safe_local(path).open(encoding='utf-8') as stream:
        return json.load(stream, object_pairs_hook=pairs, parse_constant=constant)


def _exact(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return set(a) == set(b) and all(_exact(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(_exact(x, y) for x, y in zip(a, b))
    return a == b


def _new(output):
    out = _safe_local(output)
    if out.exists():
        raise ValueError('Sortie déjà présente. / Output already exists.')
    out.mkdir(parents=True, exist_ok=False)
    return out


def _pin(base, pin):
    if not isinstance(pin, dict) or set(pin) != {'path', 'sha256'}:
        raise ValueError('Empreinte invalide. / Invalid evidence pin.')
    relative = Path(pin['path'])
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Chemin relatif requis. / Relative path required.')
    path = _safe_local(base / relative)
    if _sha(path) != pin['sha256']:
        raise ValueError('Artefact modifié. / Changed artifact: ' + relative.as_posix())
    return path


def _profile():
    """FR : Hacher sources et véritables fichiers des dépendances installées.
    EN: Hash source bytes and actual installed dependency code, not RECORD alone.
    This uses metadata and streamed files; it does not import native libraries.
    """
    for name, expected in ((MODEL_PATH, MODEL_SHA256), (PRF_PATH, PRF_SHA256)):
        if _sha(ROOT / name) != expected:
            raise ValueError('Source figée modifiée. / Frozen source changed: ' + name)
    sources = {name: _sha(ROOT / name) for name in (
        MODEL_PATH, PRF_PATH,
        'examples/validate_stellar_prf_by_parity_open.py')}
    # FR : Ces imports transitifs sont conservés, même sans appel à leur CLI.
    # EN: Preserve transitive project imports, without calling their CLIs.
    sources.update({p.relative_to(ROOT).as_posix(): _sha(p)
                    for p in sorted((ROOT / 'src/gar').glob('*.py'))})
    libraries = {}
    for name in ('numpy', 'scipy', 'photutils', 'astropy'):
        distribution = importlib.metadata.distribution(name)
        digest = hashlib.sha256()
        count = 0
        for entry in sorted(distribution.files or (), key=str):
            if Path(entry).suffix.lower() not in ('.py', '.pyd', '.so', '.dll'):
                continue
            path = distribution.locate_file(entry)
            digest.update(str(entry).encode('utf-8') + b'\0')
            digest.update(_sha(path).encode('ascii') + b'\n')
            count += 1
        if not count:
            raise ValueError('Dépendance sans fichiers. / Dependency has no code files: ' + name)
        libraries[name] = dict(version=distribution.version, code_files=count,
                               code_sha256=digest.hexdigest())
    return dict(sources=sources, libraries=libraries, python=sys.version)


def build_specification():
    """FR : Retourner les 32 cas prévus, sans import ou calcul numérique natif.
    EN: Return all 32 declared cases without native imports or numerical work.
    """
    cases = []
    for p in range(2):
        anchor = [[40.25, 40.75], [41.60, 41.10]][p]
        for c in range(2):
            for f in range(2):
                for n in range(4):
                    offsets = [-1, 1, 1, -1] if c else [0] * 4
                    cases.append(dict(case_id=f'C{c}-F{f}-P{p}-N{n}', C=c, F=f, P=p, N=n,
                        guide=dict(x=anchor[0], y=anchor[1]),
                        seed=None if n == 0 else 2026121507 + 10*p + n,
                        centres_xy=[[anchor[0] + offset, anchor[1]] for offset in offsets],
                        sigmas_pixels=[1, 2, 3, 2] if f else [2] * 4))
    return dict(schema='gar-stellar-by-parity-open-specification-1', diagnostic='open_synthetic_only',
        shape=[81, 81], parity_order_yx=[[0, 0], [0, 1], [1, 0], [1, 1]],
        background_adu=8000, integrated_flux_per_group_adu=200000, noise_sigma_adu=250,
        rho=0, quadrature_orders=[32, 64], maximum_gl_difference_adu=MAX_GL_DIFFERENCE_ADU,
        noise_generator='numpy.random.Generator(PCG64(seed)).normal', cases=cases,
        physical_colour_mapping=False, common_centre_defined=False, criteria=dict(CRITERIA))


def render_case(case):
    """FR : Intégrer deux densités 1D indépendantes ; aucun PRF de production.
    EN: Integrate separable densities directly, independently of production PRFs.
    Unit-square pixels use GL32/64; the whole-plane flux coefficient stays fixed.
    """
    import numpy as np
    expected = next((r for r in build_specification()['cases'] if r['case_id'] == case.get('case_id')), None)
    if not _exact(case, expected):
        raise ValueError('Cas hors recette. / Case differs from the fixed recipe.')
    coordinates = np.arange(81, dtype=np.float64)
    images = []
    for order in (32, 64):
        nodes, weights = np.polynomial.legendre.leggauss(order)
        nodes, weights = nodes*.5, weights*.5
        image = np.full((81, 81), 8000., dtype=np.float64)
        for group, (centre, sigma) in enumerate(zip(case['centres_xy'], case['sigmas_pixels'])):
            integrals = []
            for location in centre:
                normalized = (coordinates[:, None] + nodes - location) / sigma
                density = np.exp(-.5*normalized**2) / (math.sqrt(2*math.pi)*sigma)
                integrals.append(density @ weights)
            signal = 200000. * np.outer(integrals[1], integrals[0])
            ymod, xmod = divmod(group, 2)
            image[ymod::2, xmod::2] += signal[ymod::2, xmod::2]
        images.append(image)
    maximum = float(np.max(np.abs(images[0] - images[1])))
    if not math.isfinite(maximum) or maximum > MAX_GL_DIFFERENCE_ADU:
        raise ValueError('Quadrature non convergée. / Quadrature convergence failed.')
    image = images[1]
    if case['seed'] is not None:
        # FR : Même graine et forme => bruit identique entre C/F appariés.
        # EN: The same seed and shape pair noise across all C/F combinations.
        image = image + np.random.Generator(np.random.PCG64(case['seed'])).normal(0., 250., image.shape)
    if not np.isfinite(image).all() or np.any(image >= 65000):
        raise ValueError('Image fictive invalide. / Invalid synthetic image.')
    return dict(image=image, max_gl32_gl64_adu=maximum)


def _validate_manifest(manifest, base):
    """FR : Vérifier toute la liste avant le premier décodage NPY.
    EN: Check the complete ledger before the first NPY decode; do not open truth.
    """
    specification = build_specification()
    if manifest.get('schema') != 'gar-stellar-by-parity-open-manifest-1' or manifest.get('complete') is not True:
        raise ValueError('Manifeste incomplet. / Incomplete manifest.')
    rows = manifest.get('cases')
    if not isinstance(rows, list) or len(rows) != 32:
        raise ValueError('32 cas requis. / Exactly 32 cases required.')
    _pin(base, manifest['specification'])
    for row, case in zip(rows, specification['cases']):
        expected = dict(case_id=case['case_id'], factors={k: case[k] for k in ('C', 'F', 'P', 'N')},
                        guide=case['guide'], path='arrays/' + case['case_id'] + '.npy')
        if set(row) != {*expected, 'sha256', 'max_gl32_gl64_adu'} or not all(
                _exact(row[key], value) for key, value in expected.items()):
            raise ValueError('Liste de cas différente. / Case ledger differs.')
        maximum = row['max_gl32_gl64_adu']
        if type(maximum) not in (float, int) or not math.isfinite(maximum) or not 0 <= maximum <= MAX_GL_DIFFERENCE_ADU:
            raise ValueError('Contrôle GL invalide. / Invalid GL check.')
        _pin(base, dict(path=row['path'], sha256=row['sha256']))
    # FR : Hacher la spécification suffit ici ; ne pas ouvrir ses réponses.
    # EN: Only hash the specification here; do not open its answer-bearing body.


def _read_array(path):
    """FR : Contrôler taille et type avant allocation ; ne jamais ouvrir de FITS.
    EN: Validate NPY header and length before allocation; never open a FITS file.
    """
    import numpy as np
    path = _safe_local(path)
    with path.open('rb') as stream:
        version = np.lib.format.read_magic(stream)
        if version == (1, 0):
            shape, fortran, dtype = np.lib.format.read_array_header_1_0(stream)
        elif version == (2, 0):
            shape, fortran, dtype = np.lib.format.read_array_header_2_0(stream)
        else:
            raise ValueError('Version NPY refusée. / Unsupported NPY version.')
        if shape != (81, 81) or fortran or dtype != np.dtype('float64') or path.stat().st_size != stream.tell() + 81*81*8:
            raise ValueError('Tableau NPY invalide. / Invalid NPY array.')
    image = np.load(path, allow_pickle=False)
    if not np.isfinite(image).all() or np.any(image >= 65000):
        raise ValueError('Pixels fictifs invalides. / Invalid synthetic pixels.')
    return image


def prepare(output):
    """FR : Produire réponses séparées et manifeste, dans un dossier vingt.
    EN: Prepare separate answers and a manifest in a new output directory.
    """
    import numpy as np
    before = _profile()
    out = _new(output)
    _save(out / 'specification.json', build_specification())
    (out / 'arrays').mkdir()
    rows, truth = [], []
    started = time.monotonic()
    try:
        for case in build_specification()['cases']:
            if time.monotonic() - started > TIME_LIMIT_SECONDS:
                raise RuntimeError('Budget de dix minutes. / Ten-minute budget exceeded.')
            rendered = render_case(case)
            relative = 'arrays/' + case['case_id'] + '.npy'
            path = _safe_local(out / relative)
            with path.open('xb') as stream:
                np.save(stream, rendered['image'], allow_pickle=False)
            rows.append(dict(case_id=case['case_id'], factors={k: case[k] for k in ('C', 'F', 'P', 'N')},
                guide=case['guide'], path=relative, sha256=_sha(path),
                max_gl32_gl64_adu=rendered['max_gl32_gl64_adu']))
            truth.append(dict(case_id=case['case_id'], centres_xy=case['centres_xy'],
                sigmas_pixels=case['sigmas_pixels']))
        _save(out / 'truth.json', dict(schema='gar-stellar-by-parity-open-truth-1', cases=truth))
        after = _profile()
        if not _exact(before, after):
            raise ValueError('Sources modifiées pendant génération. / Sources changed during generation.')
        manifest = dict(schema='gar-stellar-by-parity-open-manifest-1', complete=True, source_profile=before,
            cases=rows, specification=dict(path='specification.json', sha256=_sha(out / 'specification.json')),
            truth=dict(path='truth.json', sha256=_sha(out / 'truth.json')), exit_code=0)
        _validate_manifest(manifest, out)
        _save(out / 'manifest.json', manifest)
        return manifest
    except Exception as exc:
        _save(out / 'failure.json', dict(stage='prepare', complete=False, completed_case_ids=[r['case_id'] for r in rows],
            error=type(exc).__name__ + ': ' + str(exc), exit_code=2))
        raise


def _engine():
    """FR : Charger seulement le modèle figé ; aucune recherche de pic.
    EN: Load the frozen model only, without detection or a new estimator.
    """
    if _sha(ROOT / MODEL_PATH) != MODEL_SHA256 or _sha(ROOT / PRF_PATH) != PRF_SHA256:
        raise ValueError('Source figée différente. / Frozen source differs.')
    spec = importlib.util.spec_from_file_location('_gar_parity_diagnostic_frozen_engine', ROOT / MODEL_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _validate_result(profile):
    """FR : Refuser un centre global ou un groupe/état manquant.
    EN: Refuse global positions, missing groups and inconsistent state ledgers.
    """
    if (not isinstance(profile, dict) or type(profile.get('accepted')) is not bool
            or profile.get('profile_id') != PROFILE_ID
            or profile.get('common_centre_defined') is not False
            or profile.get('intergroup_covariance_available') is not False
            or any(key in profile for key in ('centre_native_pixels', 'formal_centre_covariance_pixels2',
                                              'centre_max_standard_error_pixels'))):
        raise ValueError('Contrat par groupe requis. / Per-group contract required.')
    groups = profile.get('groups')
    if not isinstance(groups, list) or [g.get('group_id') for g in groups] != list(GROUP_IDS):
        raise ValueError('Quatre groupes requis. / Four ordered groups required.')
    for index, group in enumerate(groups):
        if group.get('parity_yx') != [index//2, index%2] or type(group.get('accepted')) is not bool:
            raise ValueError('Parité incohérente. / Inconsistent parity.')
        cases = group.get('cases')
        if not isinstance(cases, list) or [v.get('case_id') for v in cases] != list(VARIANTS):
            raise ValueError('Cinq variantes requises. / Five variants required per group.')
        for row in cases:
            if (type(row.get('accepted')) is not bool or not isinstance(row.get('refusal_reasons'), list)
                    or row.get('status') not in ('accepted', 'refused', 'not_run_primary_refused')
                    or row['accepted'] != (row['status'] == 'accepted')
                    or bool(row['refusal_reasons']) == row['accepted']):
                raise ValueError('État incohérent. / Inconsistent variant state.')
            centre = row.get('centre_native_pixels')
            if centre is not None and (not isinstance(centre, list) or len(centre) != 2 or any(
                    type(v) not in (int, float) or not math.isfinite(v) for v in centre)):
                raise ValueError('Centre non fini/invalide. / Invalid or nonfinite centre.')
            if row['accepted'] and centre is None:
                raise ValueError('Centre admis absent. / Accepted centre missing.')
            covariance = row.get('formal_centre_covariance_pixels2')
            if covariance is not None:
                if (not isinstance(covariance, list) or len(covariance) != 2
                        or any(not isinstance(line, list) or len(line) != 2 for line in covariance)
                        or any(type(v) not in (int, float) or not math.isfinite(v)
                               for line in covariance for v in line)
                        or covariance[0][0] <= 0 or covariance[1][1] <= 0
                        or not math.isclose(covariance[0][1], covariance[1][0], rel_tol=1e-10, abs_tol=1e-12)
                        or covariance[0][0]*covariance[1][1]-covariance[0][1]*covariance[1][0] <= 0):
                    raise ValueError('Covariance de centre invalide. / Invalid centre covariance.')
            if row['accepted'] and covariance is None:
                raise ValueError('Covariance admise absente. / Accepted covariance missing.')
        if (group.get('status') != ('accepted' if group['accepted'] else 'refused')
                or group['accepted'] != all(v['accepted'] for v in cases)
                or not isinstance(group.get('refusal_reasons'), list)
                or any(not _exact(group.get(key), cases[0].get(key)) for key in (
                    'centre_native_pixels', 'formal_centre_covariance_pixels2', 'centre_max_standard_error_pixels'))):
            raise ValueError('Bilan de groupe incohérent. / Inconsistent group verdict.')
        if cases[0]['accepted']:
            if any(v['status'] == 'not_run_primary_refused' for v in cases[1:]):
                raise ValueError('Variante manquante. / Missing sensitivity variant.')
        elif any(v['status'] != 'not_run_primary_refused' for v in cases[1:]):
            raise ValueError('Dépendance primaire incohérente. / Invalid primary dependency.')
    if (profile.get('status') != ('accepted' if profile['accepted'] else 'refused')
            or profile['accepted'] != all(g['accepted'] for g in groups)):
        raise ValueError('Bilan global incohérent. / Inconsistent overall verdict.')


def predict(manifest_path, output):
    """FR : Sceller tous les résultats avant toute lecture des réponses.
    EN: Seal all predictions before reading any answer; refusals are complete results.
    """
    path = _safe_local(manifest_path)
    manifest_sha = _sha(path)
    manifest = _load(path)
    _validate_manifest(manifest, path.parent)
    before = _profile()
    if not _exact(before, manifest['source_profile']):
        raise ValueError('Sources/dépendances différentes. / Source/dependency profile differs.')
    engine = _engine()
    if engine.PARAMETERS.get('profile_id') != PROFILE_ID or engine.PARAMETERS.get('initial_sigma_pixels') != 3.5:
        raise ValueError('Profil figé requis. / Frozen profile required.')
    out = _new(output)
    results, errors = [], []
    started = time.monotonic()
    try:
        for row in manifest['cases']:
            if time.monotonic() - started > TIME_LIMIT_SECONDS:
                raise RuntimeError('Budget de dix minutes. / Ten-minute budget exceeded.')
            array_path = _pin(path.parent, dict(path=row['path'], sha256=row['sha256']))
            image = _read_array(array_path)
            profile = engine.fit_star(image, row['guide'])
            image = None
            _validate_result(profile)
            results.append(dict(case_id=row['case_id'], profile=profile))
            _save(out / f'progress-{len(results):02d}.json', dict(complete=False, results=results))
    except Exception as exc:
        errors.append(type(exc).__name__ + ': ' + str(exc))
    try:
        after = _profile()
        _validate_manifest(manifest, path.parent)
        inputs_unchanged = _sha(path) == manifest_sha
        sources_unchanged = _exact(before, after)
    except Exception as exc:
        after = None
        inputs_unchanged = sources_unchanged = False
        errors.append(type(exc).__name__ + ': ' + str(exc))
    complete = len(results) == 32 and not errors and inputs_unchanged and sources_unchanged
    report = dict(schema='gar-stellar-by-parity-open-predictions-1', complete=complete, results=results,
        errors=errors, manifest_sha256=manifest_sha, source_profile_before=before,
        source_profile_after=after, parameters=engine.PARAMETERS,
        inputs_unchanged=inputs_unchanged, sources_unchanged=sources_unchanged,
        elapsed_seconds=time.monotonic() - started, exit_code=0 if complete else 2)
    _save(out / 'predictions.json', report)
    _save(out / 'prediction-seal.json', dict(predictions_sha256=_sha(out / 'predictions.json'),
        case_ids=[r['case_id'] for r in results], manifest_sha256=manifest_sha, complete=complete))
    return report


def compare(manifest_path, prediction_path, output):
    """FR : Comparer chaque centre à sa propre réponse, après le sceau.
    EN: Compare each group with its own truth after checking the sealed ledger.
    Target failure keeps a complete report but returns exit code 2. No fit runs.
    """
    manifest_path, prediction_path = _safe_local(manifest_path), _safe_local(prediction_path)
    seal_path = _safe_local(prediction_path.parent / 'prediction-seal.json')
    seal_sha, manifest_sha = _sha(seal_path), _sha(manifest_path)
    seal = _load(seal_path)
    expected_ids = [r['case_id'] for r in build_specification()['cases']]
    if (seal.get('complete') is not True or seal.get('predictions_sha256') != _sha(prediction_path)
            or seal.get('manifest_sha256') != manifest_sha or seal.get('case_ids') != expected_ids):
        raise ValueError('Sceau incomplet/modifié. / Incomplete or changed prediction seal.')
    report = _load(prediction_path)
    if (report.get('complete') is not True or report.get('inputs_unchanged') is not True
            or report.get('sources_unchanged') is not True or report.get('exit_code') != 0
            or report.get('manifest_sha256') != manifest_sha
            or [r.get('case_id') for r in report.get('results', [])] != expected_ids):
        raise ValueError('Prédictions incomplètes. / Incomplete predictions.')
    for row in report['results']:
        _validate_result(row['profile'])
    manifest = _load(manifest_path)
    _validate_manifest(manifest, manifest_path.parent)
    current = _profile()
    if not all(_exact(current, candidate) for candidate in (
            manifest['source_profile'], report['source_profile_before'], report['source_profile_after'])):
        raise ValueError('Sources modifiées avant comparaison. / Sources changed before comparison.')
    # FR : Les réponses ne sont ouvertes qu'après la vérification du journal.
    # EN: Open answers only after checking the complete prediction ledger.
    truth = _load(_pin(manifest_path.parent, manifest['truth']))
    expected_truth = [dict(case_id=c['case_id'], centres_xy=c['centres_xy'],
                           sigmas_pixels=c['sigmas_pixels']) for c in build_specification()['cases']]
    if not _exact(truth, dict(schema='gar-stellar-by-parity-open-truth-1', cases=expected_truth)):
        raise ValueError('Réponses différentes. / Answer ledger differs.')
    out = _new(output)
    rows, accepted_errors, summaries = [], [], {}
    for entry, answer, predicted in zip(manifest['cases'], truth['cases'], report['results']):
        profile = predicted['profile']
        groups = []
        for index, group in enumerate(profile['groups']):
            centre, target = group.get('centre_native_pixels'), answer['centres_xy'][index]
            delta = None if centre is None else [centre[i]-target[i] for i in range(2)]
            norm = None if delta is None else math.hypot(*delta)
            if group['accepted']:
                accepted_errors.append(delta)
            groups.append(dict(group_id=group['group_id'], parity_yx=group['parity_yx'],
                accepted=group['accepted'], centre_error_pixels=delta, centre_error_norm_pixels=norm,
                refusal_reasons=group['refusal_reasons'], variants=[dict(case_id=v['case_id'],
                    status=v['status'], accepted=v['accepted'], refusal_reasons=v['refusal_reasons'])
                    for v in group['cases']]))
        # FR : Distances descriptives, jamais moyennées en une position globale.
        # EN: Distances are descriptive; never average them into a global position.
        separations = []
        for i in range(4):
            for j in range(i+1, 4):
                left, right = profile['groups'][i]['centre_native_pixels'], profile['groups'][j]['centre_native_pixels']
                separations.append(dict(groups=[GROUP_IDS[i], GROUP_IDS[j]], distance_pixels=None
                    if left is None or right is None else math.dist(left, right), descriptive_only=True))
        rows.append(dict(case_id=entry['case_id'], factors=entry['factors'], accepted=profile['accepted'],
            groups=groups, intergroup_separations=separations, refusal_reasons=profile['refusal_reasons']))
        for factor in ('C', 'F', 'P', 'N'):
            key = factor + str(entry['factors'][factor])
            summary = summaries.setdefault(key, dict(count=0, accepted=0, refused=0, accepted_groups=0,
                                                      variant_refusal_counts=Counter()))
            summary['count'] += 1
            summary['accepted' if profile['accepted'] else 'refused'] += 1
            summary['accepted_groups'] += sum(g['accepted'] for g in groups)
            for group in profile['groups']:
                for variant in group['cases']:
                    for reason in variant['refusal_reasons']:
                        summary['variant_refusal_counts'][group['group_id']+':'+variant['case_id']+':'+reason] += 1
    accepted_profiles = sum(r['accepted'] for r in rows)
    maximum = max((math.hypot(*delta) for delta in accepted_errors), default=None)
    median_bias = None if not accepted_errors else [median(d[i] for d in accepted_errors) for i in range(2)]
    bias_norm = None if median_bias is None else math.hypot(*median_bias)
    checks = dict(profiles=accepted_profiles == CRITERIA['profiles_expected'],
        centres=len(accepted_errors) == CRITERIA['centres_expected'],
        maximum_error=maximum is not None and maximum <= CRITERIA['maximum_centre_error_pixels'],
        median_bias=bias_norm is not None and bias_norm <= CRITERIA['maximum_median_bias_norm_pixels'])
    passed = all(checks.values())
    result = dict(schema='gar-stellar-by-parity-open-comparison-1', complete=True,
        exit_code=0 if passed else 2, open_targets_passed=passed, target_checks=checks, criteria=dict(CRITERIA),
        case_count=32, group_count=128, variant_state_count=640, accepted=accepted_profiles,
        accepted_centres=len(accepted_errors), maximum_accepted_centre_error_pixels=maximum,
        median_accepted_centre_bias_pixels=median_bias, median_accepted_centre_bias_norm_pixels=bias_norm,
        results=rows, factors=summaries, common_centre_defined=False,
        intergroup_covariance_available=False, reserved_validation=False, real_images_authorized=False,
        real_physical_cause_demonstrated=False, manifest_sha256=manifest_sha,
        predictions_sha256=_sha(prediction_path), prediction_seal_sha256=seal_sha, source_profile=current)
    final_profile = _profile()
    _validate_manifest(manifest, manifest_path.parent)
    _pin(manifest_path.parent, manifest['truth'])
    if (_sha(prediction_path) != seal['predictions_sha256'] or _sha(manifest_path) != manifest_sha
            or _sha(seal_path) != seal_sha or not _exact(final_profile, current)):
        raise ValueError('Intégrité finale refusée. / Final integrity check failed.')
    _save(out / 'comparison.json', result)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser('prepare')
    command.add_argument('output')
    for name in ('predict', 'compare'):
        command = commands.add_parser(name)
        command.add_argument('manifest')
        command.add_argument('--output', required=True)
        if name == 'compare':
            command.add_argument('--predictions', required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'prepare':
            result = prepare(args.output)
        elif args.command == 'predict':
            result = predict(args.manifest, args.output)
        else:
            result = compare(args.manifest, args.predictions, args.output)
        print(json.dumps(dict(command=args.command, exit_code=result['exit_code']), ensure_ascii=False))
        return result['exit_code']
    except Exception as exc:
        print(type(exc).__name__ + ': ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
