# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Diagnostic fictif ouvert du centre commun, sans réglage du modèle.
EN: Open synthetic common-centre diagnostic, without changing the fitted model.

Preparation integrates the density independently. Prediction never opens the
answer file. Comparison first checks a complete sealed prediction ledger.
This is not reserved validation or evidence of a physical cause in real data.
"""
import argparse
from collections import Counter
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
PROFILE_ID = 'guided_stellar_prf_wide_start_v1'
MODEL_PATH = 'examples/guided_stellar_prf_wide_start.py'
MODEL_SHA256 = '694d795eb646ea90b1ab5a873423e590d2cb5c977fd4ffb5a3413dfdfb2ff1a6'
PRF_PATH = 'examples/pixel_integrated_prf.py'
PRF_SHA256 = '10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a'
VARIANTS = ('primary', 'radius_10', 'radius_14', 'dilated_mask',
            'constant_background', 'parity_00', 'parity_01', 'parity_10', 'parity_11')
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
        MODEL_PATH, PRF_PATH, 'examples/measure_guided_stars_wide_start.py',
        'examples/diagnose_parity_model.py')}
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
        anchor = [40 + p, 40 + p]
        for c in range(2):
            for f in range(2):
                for n in range(4):
                    offsets = [-1, 1, 1, -1] if c else [0] * 4
                    cases.append(dict(case_id=f'C{c}-F{f}-P{p}-N{n}', C=c, F=f, P=p, N=n,
                        guide=dict(x=anchor[0], y=anchor[1]),
                        seed=None if n == 0 else 2026121406 + 10*p + n,
                        centres_xy=[[anchor[0] + offset, anchor[1]] for offset in offsets],
                        sigmas_pixels=[1, 2, 3, 2] if f else [2] * 4))
    return dict(schema='gar-parity-model-specification-1', diagnostic='open_synthetic_only',
        shape=[81, 81], parity_order_yx=[[0, 0], [0, 1], [1, 0], [1, 1]],
        background_adu=8000, integrated_flux_per_group_adu=200000, noise_sigma_adu=250,
        rho=0, quadrature_orders=[32, 64], maximum_gl_difference_adu=MAX_GL_DIFFERENCE_ADU,
        noise_generator='numpy.random.Generator(PCG64(seed)).normal', cases=cases,
        physical_colour_mapping=False, minimum_refusal_rate=None)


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
    if manifest.get('schema') != 'gar-parity-model-manifest-1' or manifest.get('complete') is not True:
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
    """FR : Produire réponses séparées et manifeste, dans un dossier neuf.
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
                sigmas_pixels=case['sigmas_pixels'], common_centre_exists=case['C'] == 0))
        _save(out / 'truth.json', dict(schema='gar-parity-model-truth-1', cases=truth))
        after = _profile()
        if not _exact(before, after):
            raise ValueError('Sources modifiées pendant génération. / Sources changed during generation.')
        manifest = dict(schema='gar-parity-model-manifest-1', complete=True, source_profile=before,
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
    if not isinstance(profile, dict) or type(profile.get('accepted')) is not bool:
        raise ValueError('Profil incomplet. / Incomplete profile.')
    if tuple(row.get('case_id') for row in profile.get('cases', ())) != VARIANTS:
        raise ValueError('Neuf variantes requises. / Nine variants required.')
    for row in profile['cases']:
        if (type(row.get('accepted')) is not bool or not isinstance(row.get('refusal_reasons'), list)
                or row.get('status') not in ('accepted', 'refused', 'not_run_primary_refused')):
            raise ValueError('Variante incomplète. / Incomplete variant.')
        if row['accepted'] != (row['status'] == 'accepted') or bool(row['refusal_reasons']) == row['accepted']:
            raise ValueError('État incohérent. / Inconsistent variant state.')
        centre = row.get('centre_native_pixels')
        if centre is not None and (not isinstance(centre, list) or len(centre) != 2 or any(
                type(value) not in (int, float) or not math.isfinite(value) for value in centre)):
            raise ValueError('Centre non fini/invalide. / Nonfinite or invalid centre.')
        if row['accepted'] and centre is None:
            raise ValueError('Centre admis absent. / Accepted centre missing.')
    if profile.get('status') != ('accepted' if profile['accepted'] else 'refused') or profile['accepted'] != all(
            row['accepted'] for row in profile['cases']):
        raise ValueError('Bilan incohérent. / Inconsistent profile verdict.')
    if not profile['cases'][0]['accepted'] and any(
            row['status'] != 'not_run_primary_refused' for row in profile['cases'][1:]):
        raise ValueError('Dépendance primaire incohérente. / Invalid primary dependency.')
    if profile['cases'][0]['accepted'] and any(
            row['status'] == 'not_run_primary_refused' for row in profile['cases'][1:]):
        raise ValueError('Variante manquante. / Missing sensitivity variant.')
    if not _exact(profile.get('centre_native_pixels'), profile['cases'][0].get('centre_native_pixels')):
        raise ValueError('Centre primaire incohérent. / Inconsistent primary centre.')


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
    report = dict(schema='gar-parity-model-predictions-1', complete=complete, results=results,
        errors=errors, manifest_sha256=manifest_sha, source_profile_before=before,
        source_profile_after=after, parameters=engine.PARAMETERS,
        inputs_unchanged=inputs_unchanged, sources_unchanged=sources_unchanged,
        elapsed_seconds=time.monotonic() - started, exit_code=0 if complete else 2)
    _save(out / 'predictions.json', report)
    _save(out / 'prediction-seal.json', dict(predictions_sha256=_sha(out / 'predictions.json'),
        case_ids=[r['case_id'] for r in results], manifest_sha256=manifest_sha, complete=complete))
    return report


def compare(manifest_path, prediction_path, output):
    """FR : Vérifier le sceau complet avant d'ouvrir les réponses séparées.
    EN: Verify the complete sealed ledger before opening the separate answer file.
    There is no required rejection rate and no common physical truth for C1.
    """
    manifest_path, prediction_path = _safe_local(manifest_path), _safe_local(prediction_path)
    seal_path = _safe_local(prediction_path.parent / 'prediction-seal.json')
    seal_sha, manifest_sha = _sha(seal_path), _sha(manifest_path)
    seal = _load(seal_path)
    expected_ids = [r['case_id'] for r in build_specification()['cases']]
    if (seal.get('complete') is not True or seal.get('predictions_sha256') != _sha(prediction_path)
            or seal.get('manifest_sha256') != _sha(manifest_path) or seal.get('case_ids') != expected_ids):
        raise ValueError('Sceau incomplet/modifié. / Incomplete or changed prediction seal.')
    report = _load(prediction_path)
    if (report.get('complete') is not True or report.get('inputs_unchanged') is not True
            or report.get('sources_unchanged') is not True or report.get('exit_code') != 0
            or report.get('manifest_sha256') != _sha(manifest_path)
            or [r.get('case_id') for r in report.get('results', [])] != expected_ids):
        raise ValueError('Prédictions incomplètes. / Incomplete predictions.')
    for row in report['results']:
        _validate_result(row['profile'])
    manifest = _load(manifest_path)
    _validate_manifest(manifest, manifest_path.parent)
    if not _exact(_load(_pin(manifest_path.parent, manifest['specification'])), build_specification()):
        raise ValueError('Spécification différente. / Specification differs.')
    current = _profile()
    if not all(_exact(current, candidate) for candidate in (
            manifest['source_profile'], report['source_profile_before'], report['source_profile_after'])):
        raise ValueError('Sources modifiées avant comparaison. / Sources changed before comparison.')
    # FR : Le journal est désormais complet et vérifié ; seulement alors lire truth.
    # EN: Only now, after checking the complete prediction ledger, read truth.
    truth = _load(_pin(manifest_path.parent, manifest['truth']))
    expected_truth = [dict(case_id=c['case_id'], centres_xy=c['centres_xy'], sigmas_pixels=c['sigmas_pixels'],
                           common_centre_exists=c['C'] == 0) for c in build_specification()['cases']]
    if not _exact(truth, dict(schema='gar-parity-model-truth-1', cases=expected_truth)):
        raise ValueError('Réponses différentes. / Answer ledger differs.')
    out = _new(output)
    summaries, rows = {}, []
    for entry, answer, predicted in zip(manifest['cases'], truth['cases'], report['results']):
        profile = predicted['profile']
        centre = profile.get('centre_native_pixels')
        anchor = [entry['guide']['x'], entry['guide']['y']]
        delta = None if centre is None else [centre[i] - anchor[i] for i in range(2)]
        parities = []
        for i, variant in enumerate(profile['cases'][5:]):
            found = variant.get('centre_native_pixels')
            target = answer['centres_xy'][i]
            parities.append(dict(case_id=variant['case_id'], accepted=variant['accepted'],
                conditional_delta_from_group_truth_pixels=None if found is None else
                [found[j] - target[j] for j in range(2)]))
        rows.append(dict(case_id=entry['case_id'], factors=entry['factors'], accepted=profile['accepted'],
            common_centre_exists=answer['common_centre_exists'],
            common_centre_error_pixels=delta if answer['common_centre_exists'] else None,
            common_centre_error_norm_pixels=None if delta is None or not answer['common_centre_exists']
            else math.hypot(*delta),
            conventional_anchor_delta_pixels=delta, parity_diagnostics=parities,
            conventional_anchor_distance_pixels=None if delta is None else math.hypot(*delta),
            refusal_reasons=profile.get('refusal_reasons', []),
            variants=[dict(case_id=v['case_id'], status=v['status'], accepted=v['accepted'],
                           refusal_reasons=v['refusal_reasons']) for v in profile['cases']]))
        for factor in ('C', 'F', 'P', 'N'):
            key = factor + str(entry['factors'][factor])
            group = summaries.setdefault(key, dict(count=0, accepted=0, refused=0, variant_refusal_counts=Counter()))
            group['count'] += 1
            group['accepted' if profile['accepted'] else 'refused'] += 1
            for variant in profile['cases']:
                for reason in variant['refusal_reasons']:
                    group['variant_refusal_counts'][variant['case_id'] + ':' + reason] += 1
    controls = [r for r in rows if r['factors']['C'] == r['factors']['F'] == r['factors']['N'] == 0]
    # FR : Contrastes appariés descriptifs ; aucune indépendance statistique supposée.
    # EN: Descriptive paired contrasts; no statistical independence is assumed.
    by_factors = {tuple(r['factors'][k] for k in ('C', 'F', 'P', 'N')): r for r in rows}
    contrasts = []
    for row in rows:
        for factor in ('C', 'F', 'N'):
            if row['factors'][factor] == 0:
                continue
            baseline = dict(row['factors'])
            baseline[factor] = 0
            reference = by_factors[tuple(baseline[k] for k in ('C', 'F', 'P', 'N'))]
            left, right = reference['conventional_anchor_delta_pixels'], row['conventional_anchor_delta_pixels']
            contrasts.append(dict(factor=factor, reference_case_id=reference['case_id'], case_id=row['case_id'],
                accepted_difference=int(row['accepted']) - int(reference['accepted']),
                conditional_centre_difference_pixels=None if left is None or right is None else
                [right[i] - left[i] for i in range(2)], physical_error_interpretation=False))
    result = dict(schema='gar-parity-model-comparison-1', complete=True, exit_code=0,
        case_count=32, accepted=sum(r['accepted'] for r in rows), results=rows, factors=summaries,
        paired_contrasts=contrasts,
        aligned_noiseless_controls=controls,
        controls_require_generation_review=any(not r['accepted'] for r in controls),
        minimum_refusal_rate=None, reserved_validation=False, real_physical_cause_demonstrated=False,
        manifest_sha256=_sha(manifest_path), predictions_sha256=_sha(prediction_path),
        prediction_seal_sha256=seal_sha,
        source_profile=current)
    # FR : Revérifier après lecture, sans réajuster aucun centre.
    # EN: Recheck after comparison, without refitting any centre.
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
