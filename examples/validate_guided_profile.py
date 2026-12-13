# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Sceller un banc fictif distinct avant d'estimer ses profils guidés.

Les pixels sont intégrés sur des sous-pixels. Les réponses de condensation
restent séparées des régions et des étiquettes stellaires données à la méthode.
Une revue interne de ce banc ne valide ni noyau physique ni observation réelle.
EN: Seal a separate synthetic benchmark before guided-profile estimation.
Integrate pixels over subpixels. Keep condensation answers separate from the
regions and stellar labels supplied to the method. Internal benchmark review
establishes neither a physical nucleus nor any real observation.
"""
from pathlib import Path
import argparse
from datetime import datetime, timedelta
import hashlib
import importlib.util
import json
import math
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.registration import detect

SCHEMA = '1.0'
SEED = 2026121302
SHAPE = (512, 512)
CASE_NAMES = ('stationary', 'moving', 'saturated', 'changing_asymmetry',
              'edge', 'incorrect_control', 'photon_noise_stress')
STAR_REFERENCE = np.array([[72., 68.], [424., 76.], [398., 427.],
                           [84., 399.], [251., 67.], [439., 260.],
                           [64., 255.], [236., 448.]])
TRAINING_LABELS = (0, 1, 2)
CONTROL_LABELS = (3, 4)
CENTRE_TOLERANCE = .5
SLOPE_TOLERANCE = .005


def _sha(path):
    """FR : Hacher les octets, sans interprétation. EN: Hash bytes as stored."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _path(path, *, new=False):
    """FR : Confiner le banc au local du projet, sans suivre de lien.
    EN: Confine benchmark files below project local/ without following links.
    This synthetic harness is not a race-free operating-system isolation layer.
    """
    candidate = Path(path)
    candidate = candidate.absolute() if candidate.is_absolute() else (ROOT/candidate).absolute()
    if ROOT/'local' not in candidate.parents or '..' in candidate.parts:
        raise ValueError('Choose a dedicated path below project local/.')
    for item in (*reversed(candidate.parents), candidate):
        if item.is_symlink() or (item.exists() and getattr(item.lstat(), 'st_file_attributes', 0) & 0x400):
            raise ValueError('Links and junctions are refused.')
    if new and candidate.exists():
        raise ValueError('Keep previous evidence; choose a new output directory.')
    return candidate


def _json(path, value):
    """FR : Écrire sans NaN ni infini. EN: Write strict UTF-8 JSON, never NaN/inf."""
    Path(path).write_text(json.dumps(value, ensure_ascii=False, allow_nan=False,
                                   indent=2)+'\n', encoding='utf-8', newline='\n')


def _rotation(degrees):
    """FR : Rotation de la scène en pixels. EN: Rotate scene coordinates in pixels."""
    angle = math.radians(degrees)
    return np.array([[math.cos(angle), -math.sin(angle)],
                     [math.sin(angle), math.cos(angle)]])


def _integrated_source(image, centre, amplitude, widths, rotation=0.):
    """FR : Ajouter une source intégrée par quadrature 4×4, pas le modèle ponctuel.
    EN: Add a source using 4×4 pixel integration, not the point-sampled fit model.
    Work only in a six-sigma stamp; truncated tails are below this test's noise.
    """
    radius = int(math.ceil(6*max(widths)))
    x0, y0 = centre
    left, right = max(0, math.floor(x0)-radius), min(image.shape[1], math.ceil(x0)+radius+1)
    top, bottom = max(0, math.floor(y0)-radius), min(image.shape[0], math.ceil(y0)+radius+1)
    yy, xx = np.mgrid[top:bottom, left:right]
    out = np.zeros_like(xx, dtype=float)
    cosine, sine = math.cos(rotation), math.sin(rotation)
    for oy in (-.375, -.125, .125, .375):
        for ox in (-.375, -.125, .125, .375):
            dx, dy = xx+ox-x0, yy+oy-y0
            u, v = cosine*dx+sine*dy, -sine*dx+cosine*dy
            out += np.exp(-.5*((u/widths[0])**2+(v/widths[1])**2))
    image[top:bottom, left:right] += amplitude*out/16


def _case_pixels(name, rng):
    """FR : Fabriquer huit scènes ; les positions exactes vont aux seules réponses.
    EN: Make eight scenes; exact source positions go to the answer file only.
    Gaussian cases test conditional estimation. Asymmetry/Poisson cases expose
    domains that this fixed estimator may refuse or interpret imperfectly.
    """
    yy, xx = np.mgrid[:SHAPE[0], :SHAPE[1]]
    images, guidance, answers = [], [], []
    response = np.array([[1.2, .9], [1.1, .8]])
    for epoch in range(8):
        seconds = epoch*60.
        rotation = _rotation(.15*epoch)
        translation = np.array([1.2*epoch, -.5*epoch])
        pivot = np.array([256., 256.])
        stars = (STAR_REFERENCE-pivot) @ rotation.T+pivot+translation
        displacement = np.array([.7*epoch, -.3*epoch]) if name != 'stationary' else np.zeros(2)
        centre_ref = pivot+displacement
        if name == 'edge':
            centre_ref = np.array([35., 256.])+displacement
        centre = (centre_ref-pivot) @ rotation.T+pivot+translation
        image = 1300.+.06*(xx-256)-.04*(yy-256)
        for index, position in enumerate(stars):
            _integrated_source(image, position, 7500.+index*500., (1.6, 1.8), math.radians(.15*epoch))
        saturated = name in ('saturated', 'photon_noise_stress')
        amplitude = 110000. if saturated else 12000.
        _integrated_source(image, centre, amplitude, (7., 10.), math.radians(15.+.15*epoch))
        if name == 'changing_asymmetry':
            # FR : La queue change sans définir un nouveau noyau physique.
            # EN: The tail changes without defining a new physical nucleus.
            _integrated_source(image, centre+np.array([15., -3.]), 1800.*epoch, (25., 6.), .2)
        image *= np.tile(response, (SHAPE[0]//2, SHAPE[1]//2))
        if name == 'photon_noise_stress':
            image = rng.poisson(np.maximum(image, 0)*10)/10.
        image += rng.normal(0, 7., SHAPE)
        image = np.clip(np.rint(image), 0, 65535).astype(np.uint16)
        images.append(image)
        points, detection = detect(image)
        ids = []
        for expected in stars:
            # FR : Des étiquettes guidées grossières précèdent tout ajustement.
            # EN: Coarse guided labels precede any stellar/profile fitting.
            seed = 8*np.rint(expected/8)
            distance = np.linalg.norm(points-seed, axis=1)
            nearest = int(np.argmin(distance))
            ids.append(nearest if distance[nearest] <= 8 else None)
        controls = [ids[i] for i in CONTROL_LABELS]
        if name == 'incorrect_control' and epoch:
            controls[-1] = ids[7]
        guidance.append(dict(epoch=epoch, declared_time=(datetime(2026, 1, 1)+timedelta(seconds=seconds)).isoformat(),
            points=points.tolist(), detection=detection,
            training_indices=[ids[i] for i in TRAINING_LABELS], control_indices=controls,
            region=dict(x=float(8*np.rint(centre[0]/8)), y=float(8*np.rint(centre[1]/8)), search_radius_pixels=160)))
        answers.append(dict(epoch=epoch, centre_native_pixels=centre.tolist(),
                            centre_reference_pixels=centre_ref.tolist(), declared_seconds=seconds))
    return np.array(images), guidance, answers


def prepare_benchmark(output):
    """FR : Écrire et sceller toutes les entrées avant l'estimateur.
    EN: Write and seal all inputs before calling the estimator. Never overwrite.
    """
    output = _path(output, new=True)
    output.mkdir(parents=True)
    rng = np.random.default_rng(SEED)
    manifest = dict(guided_benchmark_schema_version=SCHEMA, synthetic=True, seed=SEED,
                    shape=list(SHAPE), source_integration='4x4_subpixel_quadrature', cases=[])
    answers = dict(synthetic=True, centres_are_gaussian_components_not_physical_nuclei=True, cases={})
    for name in CASE_NAMES:
        images, guidance, truth = _case_pixels(name, rng)
        filename = name+'.npy'
        np.save(output/filename, images, allow_pickle=False)
        manifest['cases'].append(dict(name=name, pixels=filename, sha256=_sha(output/filename), guidance=guidance))
        answers['cases'][name] = truth
    _json(output/'answers.json', answers)
    manifest['answers_sha256'] = _sha(output/'answers.json')
    _json(output/'manifest.json', manifest)
    _json(output/'seal.json', dict(manifest_sha256=_sha(output/'manifest.json'),
        answers_sha256=manifest['answers_sha256'], estimator_called=False,
        instruction_fr='Garder les réponses séparées ; estimer avant de les relire.',
        instruction_en='Keep answers separate; estimate before rereading them.'))
    return manifest


def _math_module():
    """FR : Charger seulement le nouveau calcul. EN: Load the new math module only."""
    spec = importlib.util.spec_from_file_location('_gar_guided_benchmark_math', ROOT/'examples/guided_profile_math.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_benchmark(manifest_path, output):
    """FR : Figer les prédictions avant de lire les réponses séparées.
    EN: Freeze predictions before reading separate answers. A refused domain is
    retained, not silently converted to a successful or physically valid result.
    """
    manifest_path = _path(manifest_path)
    source = manifest_path.parent
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    seal = json.loads((source/'seal.json').read_text(encoding='utf-8'))
    if seal['manifest_sha256'] != _sha(manifest_path) or manifest.get('synthetic') is not True:
        raise ValueError('The sealed synthetic input manifest differs.')
    output = _path(output, new=True)
    output.mkdir(parents=True)
    module = _math_module()
    sources = [Path(__file__), ROOT/'examples/guided_profile_math.py', ROOT/'src/gar/registration.py']
    source_hashes = {p.relative_to(ROOT).as_posix():_sha(p) for p in sources}
    predictions = dict(synthetic=True, answers_read=False, source_sha256=source_hashes,
                       answers_passed_to_estimator=False, cases={})
    for case in manifest['cases']:
        path = _path(source/case['pixels'])
        if _sha(path) != case['sha256']:
            raise ValueError('Synthetic pixels changed after sealing.')
        # FR : Vérifier la forme avant allocation de la pile en mémoire.
        # EN: Inspect shape through a read-only mapping before allocating a cube.
        images = np.load(path, allow_pickle=False, mmap_mode='r')
        if images.shape != (8, *SHAPE) or images.dtype != np.uint16:
            raise ValueError('Unexpected synthetic cube shape/type.')
        reference = case['guidance'][0]
        rows = []
        for image, guide in zip(images, case['guidance']):
            profile = module.fit_profile(image, guide['region'])
            roles = guide['training_indices']+guide['control_indices']
            if any(i is None for i in roles):
                registration = dict(accepted=False, refusal_reasons=['guided_star_missing'])
            else:
                registration = module.fit_guided_registration(guide['points'], reference['points'],
                    guide['training_indices'], reference['training_indices'],
                    guide['control_indices'], reference['control_indices'], shape=SHAPE,
                    centre=profile.get('centre_native_pixels'))
            rows.append(dict(epoch=guide['epoch'], declared_time=guide['declared_time'],
                             profile=profile, registration=registration))
        predictions['cases'][case['name']] = dict(rows=rows, summary=module.summarise_displacements(rows))
        if _sha(path) != case['sha256']:
            raise ValueError('Synthetic input changed during estimation.')
        _json(output/'progress.json', dict(completed_case_names=list(predictions['cases']),
                                           answers_read=False, estimation_complete=False))
        del images
    _json(output/'predictions.json', predictions)
    prediction_sha = _sha(output/'predictions.json')
    if source_hashes != {p.relative_to(ROOT).as_posix():_sha(p) for p in sources}:
        raise ValueError('An estimator or benchmark source changed during the run.')
    # FR : Les réponses ne sont ouvertes qu'après scellement des estimations.
    # EN: Open answers only after every estimate is frozen on disk.
    if _sha(source/'answers.json') != seal['answers_sha256']:
        raise ValueError('The sealed answer file differs.')
    answers = json.loads((source/'answers.json').read_text(encoding='utf-8'))
    verdicts = []
    for name, result in predictions['cases'].items():
        errors = []
        for row, answer in zip(result['rows'], answers['cases'][name]):
            point = row['profile'].get('centre_native_pixels')
            errors.append(float(np.linalg.norm(np.array(point)-answer['centre_native_pixels'])) if point is not None else None)
        required = name in ('stationary', 'moving', 'saturated')
        accepted = [row['profile'].get('status') == 'accepted' and row['registration'].get('accepted') is True for row in result['rows']]
        times = np.array([row['declared_seconds'] for row in answers['cases'][name]])
        centres = np.array([row['centre_reference_pixels'] for row in answers['cases'][name]])
        design = np.column_stack([np.ones(len(times)), times-times.mean()])
        true_slope = np.linalg.lstsq(design, centres, rcond=None)[0][1]
        trend = result['summary'].get('trend')
        measured_slope = trend.get('slope_pixels_per_declared_second') if trend else None
        slope_error = float(np.linalg.norm(np.array(measured_slope)-true_slope)) if measured_slope is not None else None
        assert all(row['profile'].get('physical_nucleus_measured') is False for row in result['rows'])
        verdicts.append(dict(case=name, required_admissible_case=required,
            accepted_epochs=sum(accepted), centre_errors_native_pixels=errors,
            centre_tolerance_pixels=CENTRE_TOLERANCE,
            centre_check_passed=all(ok and error is not None and error <= CENTRE_TOLERANCE for ok,error in zip(accepted,errors)) if required else None,
            slope_tolerance_pixels_per_declared_second=SLOPE_TOLERANCE,
            slope_error_pixels_per_declared_second=slope_error,
            slope_check_passed=slope_error is not None and slope_error <= SLOPE_TOLERANCE if required else None,
            control_refusals=sum(not row['registration'].get('accepted') for row in result['rows']),
            incorrect_control_outputs_blocked=(
                result['summary'].get('relative_profile_displacement_available') is False
                and result['summary'].get('trend') is None
                and all(row['relative_xy_pixels'] is None for row in result['summary']['per_epoch'][1:])
            ) if name == 'incorrect_control' else None,
            profile_or_physical_motion_validated=False))
    report = dict(guided_benchmark_report_schema_version=SCHEMA, synthetic=True,
        input_manifest_sha256=seal['manifest_sha256'], predictions_sha256=prediction_sha,
        source_sha256=source_hashes, sources_unchanged=True,
        answers_read_after_predictions_frozen=True, verdicts=verdicts,
        complete=True, physical_nucleus_validated=False, natural_positive_validated=False,
        required_accuracy_checks_passed=all(row['centre_check_passed'] and row['slope_check_passed'] for row in verdicts if row['required_admissible_case']),
        incorrect_control_rejected=any(row['case']=='incorrect_control' and row['control_refusals'] >= 1
                                       and row['incorrect_control_outputs_blocked'] for row in verdicts),
        limitations=['Internal software benchmark, not independent scientific validation.',
                     'Asymmetric and photon-noise cases retain their refused or imperfect domains.'])
    _json(output/'benchmark.json', report)
    return report


def main(argv=None):
    """FR : Deux étapes explicites, sans réseau. EN: Two explicit offline stages."""
    parser = argparse.ArgumentParser(description='Sceller et vérifier un banc fictif / Seal and check a synthetic benchmark.')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--prepare', action='store_true', help='Préparer sans estimation / Prepare without estimation.')
    group.add_argument('--run', metavar='MANIFEST', help='Estimer puis comparer / Estimate, then compare.')
    parser.add_argument('--output', required=True, help='Sortie neuve sous local/ / New output below local/.')
    args = parser.parse_args(argv)
    try:
        result = prepare_benchmark(args.output) if args.prepare else run_benchmark(args.run, args.output)
    except (OSError, ValueError, KeyError) as exc:
        print('Banc refusé / Benchmark refused: '+str(exc), file=sys.stderr)
        return 1
    print('Banc préparé / Benchmark prepared.' if args.prepare else 'Bilan écrit / Report written.')
    return 0 if args.prepare or (result['required_accuracy_checks_passed'] and result['incorrect_control_rejected']) else 2


if __name__ == '__main__':
    raise SystemExit(main())
