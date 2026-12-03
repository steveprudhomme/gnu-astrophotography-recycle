# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Examiner UNE référence native avant une future mesure guidée.

Le centre fourni est un choix manuel, jamais un centroïde mesuré. Les cinq
rôles stellaires ne sont ni un modèle ajusté, ni des contrôles déjà réussis.
Aucune trajectoire, vitesse, identité ou conversion céleste n'est calculée.
EN: Assess ONE native reference before a future guided measurement.
The supplied centre is a manual choice, never a measured centroid. Five stellar
roles establish neither a fitted model nor successful independent controls.
No trajectory, speed, identity or celestial conversion is calculated.
"""
from pathlib import Path, PureWindowsPath
import argparse
import csv
import hashlib
import importlib.util
from itertools import combinations
import json
import math
import sys
import warnings

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

import numpy as np
from astropy.io import fits
from PIL import Image, ImageDraw
from gar.registration import detect


S1_SOURCE = ROOT / 'examples/inspect_natural_session.py'
S1_SHA256 = '78516c1de7325296a8f9ae3e5a8d82d3b77ec76c60e9dc379a69417606e388bf'
if hashlib.sha256(S1_SOURCE.read_bytes()).hexdigest() != S1_SHA256:
    raise ValueError('The unchanged S1 input guards do not match their pinned source.')
_spec = importlib.util.spec_from_file_location('_gar_s1_reference_input_guards', S1_SOURCE)
S1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S1)

# FR : Réutiliser les gardes publiées ; ne jamais appeler l'inspection S1.
# EN: Reuse published guards; never invoke S1 session inspection or any fit.
_read_header = S1._read_header
_read_image = S1._read_image
resource_snapshot = S1.resource_snapshot
_resource_check = S1._resource_check
estimate_loading = S1.estimate_loading

PLAN_MAXIMUM_BYTES = 1024**2
EVIDENCE_MAXIMUM_BYTES = 4 * 1024**2
PARAMETERS = dict(aperture_radii_pixels=[8, 16, 24, 32, 48, 64],
    background_inner_radius_pixels=80, background_outer_radius_pixels=120,
    background_statistic='median_without_clipping', saturation_adu=65000,
    stellar_support_radius_pixels=8, minimum_eligible_points=5,
    maximum_geometry_points=80, minimum_triangle_height_pixels=20,
    triangle_selection='maximum_area_then_lexicographic_indices',
    control_selection='maximum_distance_then_lexicographic_indices')


def _relative(name, base):
    """FR : Une entrée relative au dossier courant doit rester sous local/.
    EN: Inputs relative to the explicit working base must remain below local/.
    Reject traversal/absolute labels before any filesystem probe.
    """
    if (not isinstance(name, str) or not name or '\0' in name
            or Path(name).is_absolute() or PureWindowsPath(name).drive
            or any(part in ('.', '..') for part in name.replace('\\', '/').split('/'))):
        raise ValueError('A relative local path without dot traversal is required.')
    return S1._safe(Path(base) / name, base, regular=True)


def _read_json(path, maximum):
    """FR : Lire au plus la borne plus un octet, puis refuser les JSON ambigus.
    EN: Read at most the limit plus one byte; reject duplicate keys/nonfinite JSON.
    This limit also protects against a file growing between stat and read.
    """
    if path.suffix.casefold() != '.json':
        raise ValueError('A JSON metadata file is required.')
    with path.open('rb') as stream:
        raw = stream.read(maximum + 1)
    if len(raw) > maximum:
        raise ValueError('Metadata exceeds its bounded JSON input budget.')
    value = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=S1._unique,
                       parse_constant=S1._reject_constant)
    def finite(item):
        if isinstance(item, float) and not math.isfinite(item):
            raise ValueError('Non-finite JSON number.')
        if isinstance(item, dict):
            for child in item.values():
                finite(child)
        elif isinstance(item, list):
            for child in item:
                finite(child)
    finite(value)
    return value, hashlib.sha256(raw).hexdigest()


def _number(value):
    return type(value) in (int, float) and math.isfinite(value)


def _region(region):
    """FR : Coordonnées natives (x,y) et rayon, sans mesure du centre.
    EN: Native zero-based (x,y) and radius; validating them does not measure a centre.
    """
    if (not isinstance(region, dict) or set(region) != {'x', 'y', 'exclusion_radius_pixels'}
            or any(not _number(v) for v in region.values())
            or region['x'] < 0 or region['y'] < 0 or region['exclusion_radius_pixels'] <= 0):
        raise ValueError('Finite nonnegative native coordinates and positive exclusion radius are required.')
    return dict(region)


def _validate_plan(plan, base):
    """FR : Valider toutes les étiquettes avant les octets FITS.
    EN: Validate all labels before FITS bytes; the plan names exactly one local copy.
    """
    if (not isinstance(plan, dict) or set(plan) - {'reference_plan_schema_version',
            'input_kind', 'frame', 'region', 's1_evidence'}
            or plan.get('reference_plan_schema_version') != '1.0'
            or plan.get('input_kind') not in ('synthetic', 'private_local_copy')):
        raise ValueError('A reference plan 1.0 with explicit input kind is required.')
    frame = plan.get('frame')
    if (not isinstance(frame, dict) or set(frame) != {'local_copy', 'sha256', 'record_id'}
            or type(frame.get('record_id')) is not int or frame['record_id'] < 0
            or not isinstance(frame.get('sha256'), str) or not S1.SHA256.fullmatch(frame['sha256'])):
        raise ValueError('The frame needs a relative copy, SHA-256 and nonnegative integer record_id.')
    copy = _relative(frame['local_copy'], base)
    region = _region(plan.get('region'))
    evidence = plan.get('s1_evidence')
    if plan['input_kind'] == 'private_local_copy' and evidence is None:
        raise ValueError('A private reference requires pinned S1 evidence.')
    evidence_path = None
    if evidence is not None:
        if (not isinstance(evidence, dict) or set(evidence) != {'path', 'sha256'}
                or not isinstance(evidence.get('sha256'), str)
                or not S1.SHA256.fullmatch(evidence['sha256'])):
            raise ValueError('S1 evidence requires a relative JSON path and SHA-256.')
        evidence_path = _relative(evidence.get('path'), base)
    return copy, region, evidence_path


def _check_evidence(evidence, frame):
    """FR : Relier la première époque observée et ses trois empreintes au plan.
    EN: Bind the observed first reference and its three hashes to the plan.
    This is retained software provenance, not an independent physical identity.
    """
    if (not isinstance(evidence, dict) or evidence.get('observation_schema_version') != '1.0'
            or evidence.get('record_kind') != 'session_observation'):
        raise ValueError('S1 session-observation evidence is required.')
    epochs = evidence.get('epochs')
    inputs = evidence.get('inputs')
    if (not isinstance(epochs, list) or not epochs or not isinstance(inputs, list)
            or not isinstance(epochs[0], dict)):
        raise ValueError('S1 reference epoch and input ledger are required.')
    first = epochs[0]
    if (type(first.get('epoch')) is not int or first['epoch'] != 0
            or sum(isinstance(e, dict) and type(e.get('epoch')) is int and e['epoch'] == 0 for e in epochs) != 1
            or type(first.get('record_id')) is not int or first['record_id'] != frame['record_id']
            or first.get('status') != 'reference_identity' or first.get('pixels_decoded') is not True):
        raise ValueError('The plan must identify the uniquely observed first S1 reference.')
    matches = [item for item in inputs if isinstance(item, dict)
               and type(item.get('record_id')) is int and item['record_id'] == frame['record_id']]
    if (len(matches) != 1 or matches[0].get('integrity') != 'unchanged'
            or any(matches[0].get(key) != frame['sha256'] for key in
                   ('expected_sha256', 'before_sha256', 'after_sha256'))):
        raise ValueError('The reference input hashes do not match the pinned S1 ledger.')
    return dict(status='matched', first_epoch_record_id=frame['record_id'],
                reference_observed_in_s1=True, independent_identity_verified=False)


def _sample_stats(image, x, y, outer, inner=0):
    """FR : Statistiques des centres de pixels dans un disque ou anneau fermé.
    Aucun pixel invalide n'est remplacé. Les statistiques finies restent décrites
    même lorsqu'un bord, une valeur non finie ou une saturation refuse le support.
    EN: Statistics of pixel centres in a closed disk/annulus. Never replace invalid
    pixels; retain finite statistics alongside explicit support refusal reasons.
    """
    h, w = image.shape
    left, right = max(0, math.ceil(x - outer)), min(w - 1, math.floor(x + outer))
    bottom, top = max(0, math.ceil(y - outer)), min(h - 1, math.floor(y + outer))
    yy, xx = np.mgrid[bottom:top + 1, left:right + 1]
    squared = (xx - x)**2 + (yy - y)**2
    mask = (squared <= outer**2) & (squared >= inner**2)
    values = image[bottom:top + 1, left:right + 1][mask]
    finite = values[np.isfinite(values)]
    full = x - outer >= 0 and y - outer >= 0 and x + outer <= w - 1 and y + outer <= h - 1
    nonfinite = len(values) - len(finite)
    saturated = int(np.count_nonzero(finite >= PARAMETERS['saturation_adu']))
    reasons = []
    if not full:
        reasons.append('border_truncated')
    if nonfinite:
        reasons.append('non_finite_pixels')
    if saturated:
        reasons.append('saturation_present')
    if not len(values):
        reasons.append('empty_support')
    return dict(status='refused' if reasons else 'valid', refusal_reasons=reasons,
        full_support=bool(full), pixel_count=len(values), finite_count=len(finite),
        nonfinite_count=nonfinite, saturated_count=saturated,
        min_adu=float(finite.min()) if len(finite) else None,
        max_adu=float(finite.max()) if len(finite) else None,
        mean_adu=float(finite.mean()) if len(finite) else None,
        median_adu=float(np.median(finite)) if len(finite) else None,
        std_adu=float(finite.std()) if len(finite) else None)


def select_roles(points, region):
    """FR : Trois futurs repères par aire maximale, puis deux contrôles séparés.
    Les indices sont ceux de la liste reçue. Une égalité garde les plus petits
    indices lexicographiques. Le plafond refuse tout le choix, sans sous-lot.
    EN: Select three future fit points by maximum triangle area, then two separate
    controls by maximum distance. Indices refer to the supplied list, ties keep
    lexicographically smallest indices. Above the cap, refuse without truncation.
    """
    region = _region(region)
    points = np.asarray(points, dtype=float)
    if points.ndim == 1 and points.size == 0:
        points = points.reshape(0, 2)
    if points.ndim != 2 or points.shape[1] != 2 or not np.isfinite(points).all():
        raise ValueError('Finite native (x,y) points are required.')
    n = len(points)
    result = dict(status='refused', reason=None, eligible_count=n, fit_indices=[],
        control_indices=[], triangle_area_pixels2=None, triangle_minimum_height_pixels=None,
        control_distance_pixels=None, region_center_inside_triangle=None,
        exclusion_circle_inside_triangle=None, prepared_for_guided_stellar_fit=False,
        stellar_model_fitted=False, independent_controls_validated=False,
        historical_strict_criteria_evaluated=False, triangles_evaluated=0)
    if n < PARAMETERS['minimum_eligible_points']:
        return result | dict(reason='fewer_than_five_eligible_points')
    if n > PARAMETERS['maximum_geometry_points']:
        return result | dict(reason='resource_geometry_limit')
    best, best_area = None, -1.
    for indices in combinations(range(n), 3):
        a, b, c = points[list(indices)]
        area = abs(float((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))) / 2
        result['triangles_evaluated'] += 1
        if area > best_area:
            best, best_area = indices, area
    a, b, c = points[list(best)]
    longest = max(float(np.linalg.norm(a - b)), float(np.linalg.norm(b - c)), float(np.linalg.norm(c - a)))
    height = 2 * best_area / longest if longest else 0.
    remaining = [i for i in range(n) if i not in best]
    pair, distance_squared = None, -1.
    for indices in combinations(remaining, 2):
        distance = float(np.sum((points[indices[0]] - points[indices[1]])**2))
        if distance > distance_squared:
            pair, distance_squared = indices, distance
    center = np.array([region['x'], region['y']])
    orientation = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    distances = []
    if best_area > 0:
        for start, end in ((a, b), (b, c), (c, a)):
            edge, offset = end - start, center - start
            cross = edge[0] * offset[1] - edge[1] * offset[0]
            distances.append(float(np.sign(orientation) * cross / np.linalg.norm(edge)))
    center_inside = bool(distances and min(distances) >= 0)
    circle_inside = bool(distances and min(distances) >= region['exclusion_radius_pixels'])
    prepared = height >= PARAMETERS['minimum_triangle_height_pixels'] and distance_squared > 0
    return result | dict(status='prepared' if prepared else 'refused',
        reason=None if prepared else 'degenerate_or_insufficient_triangle_height',
        fit_indices=list(best), control_indices=list(pair), triangle_area_pixels2=best_area,
        triangle_minimum_height_pixels=height, control_distance_pixels=math.sqrt(distance_squared),
        region_center_inside_triangle=center_inside, exclusion_circle_inside_triangle=circle_inside,
        prepared_for_guided_stellar_fit=bool(prepared))


def analyse_image(image, region):
    """FR : Décrire ouvertures et points historiques, sans ajuster de modèle.
    Le fond est la médiane annulaire brute, sans clipping ni correction des
    images. Le drapeau de chevauchement n'ajoute pas une porte non planifiée.
    EN: Describe apertures and historical detections without fitting a model.
    Background is the raw annular median, without clipping or image correction.
    Overlap with the exclusion is a warning flag, not an unplanned eligibility gate.
    """
    region = _region(region)
    image = np.asarray(image)
    if image.ndim != 2:
        raise ValueError('A native 2D image is required.')
    x, y = region['x'], region['y']
    if x >= image.shape[1] or y >= image.shape[0]:
        raise ValueError('The fixed region centre is outside the native image.')
    finite = image[np.isfinite(image)]
    image_stats = dict(pixel_count=image.size, finite_count=len(finite),
        nonfinite_count=image.size - len(finite),
        saturated_count=int(np.count_nonzero(finite >= PARAMETERS['saturation_adu'])),
        min_adu=float(finite.min()) if len(finite) else None,
        max_adu=float(finite.max()) if len(finite) else None)
    del finite
    background = _sample_stats(image, x, y, PARAMETERS['background_outer_radius_pixels'],
                               PARAMETERS['background_inner_radius_pixels'])
    background.update(inner_radius_pixels=80, outer_radius_pixels=120,
                      estimate_adu=background['median_adu'] if background['status'] == 'valid' else None,
                      statistic='median_without_clipping')
    apertures = [dict(radius_pixels=radius, **_sample_stats(image, x, y, radius))
                 for radius in PARAMETERS['aperture_radii_pixels']]
    detection = dict(status='complete', reason=None, statistics=None, warnings=[])
    stars = []
    caught = []
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            points, statistics = detect(image)
            points = np.asarray(points, dtype=float)
            if points.ndim != 2 or points.shape[1] != 2 or not np.isfinite(points).all():
                raise ValueError('Historical detections are malformed.')
            detection['statistics'] = statistics
    except ValueError as exc:
        detection.update(status='refused', reason=str(exc))
        points = np.empty((0, 2))
    finally:
        detection['warnings'] = [str(w.message) for w in caught]
    for index, (sx, sy) in enumerate(points):
        distance = float(math.hypot(sx - x, sy - y))
        support = _sample_stats(image, float(sx), float(sy), PARAMETERS['stellar_support_radius_pixels'])
        reasons = list(support['refusal_reasons'])
        if distance <= region['exclusion_radius_pixels']:
            reasons.insert(0, 'inside_exclusion_region')
        stars.append(dict(detection_index=index, x=float(sx), y=float(sy),
            distance_to_region_pixels=distance, eligible=not reasons,
            refusal_reasons=reasons, support=support,
            support_overlaps_exclusion=bool(distance <= region['exclusion_radius_pixels'] + 8),
            future_role=None))
    eligible = [s for s in stars if s['eligible']]
    geometry = select_roles([[s['x'], s['y']] for s in eligible], region)
    geometry['fit_detection_indices'] = [eligible[i]['detection_index'] for i in geometry['fit_indices']]
    geometry['control_detection_indices'] = [eligible[i]['detection_index'] for i in geometry['control_indices']]
    for star in stars:
        if star['detection_index'] in geometry['fit_detection_indices']:
            star['future_role'] = 'fit'
        elif star['detection_index'] in geometry['control_detection_indices']:
            star['future_role'] = 'control'
    return dict(image_stats=image_stats, background=background, apertures=apertures,
                stars=stars, detection=detection, geometry=geometry)


def source_profile():
    """FR : Code et bibliothèques réellement importés, sans lire une image.
    EN: Actually imported code and library versions, without reading any image.
    """
    profile = S1.source_profile()
    profile['sources']['examples/assess_guided_reference.py'] = S1._digest(Path(__file__))
    profile['reused_s1_source_sha256'] = S1_SHA256
    return profile


def _render(image, region, analysis, output, *, media=None):
    """FR : Deux schémas sur une vue native ; aucun rendu ne sert aux mesures.
    EN: Two annotations on a native view; display normalisation never feeds measurements.
    """
    valid = image[np.isfinite(image) & (image < PARAMETERS['saturation_adu'])]
    bounds = np.percentile(valid, [5, 99.7]) if len(valid) else [0., 0.]
    del valid
    if bounds[1] > bounds[0]:
        values = np.arcsinh(10 * np.clip((image - bounds[0]) / (bounds[1] - bounds[0]), 0, 1)) / np.arcsinh(10)
        pixels = (255 * np.nan_to_num(values, nan=0, posinf=0, neginf=0)).astype(np.uint8)
        view = Image.fromarray(pixels).convert('RGB')
    else:
        view = Image.new('RGB', (image.shape[1], image.shape[0]), 'black')
    view.thumbnail((960, 960), Image.Resampling.LANCZOS)
    sx, sy = view.width / image.shape[1], view.height / image.shape[0]
    # FR : La liste partagée conserve le premier PNG si le suivant échoue.
    # EN: The shared list retains the first PNG if the next write fails.
    media = [] if media is None else media
    for name in ('reference.png', 'apertures.png'):
        panel = view.copy()
        draw = ImageDraw.Draw(panel)
        def circle(radius, colour):
            draw.ellipse(((region['x'] - radius) * sx, (region['y'] - radius) * sy,
                          (region['x'] + radius) * sx, (region['y'] + radius) * sy), outline=colour, width=2)
        if name == 'reference.png':
            circle(region['exclusion_radius_pixels'], 'red')
            fit = set(analysis['geometry']['fit_detection_indices'])
            selected = {s['detection_index']: s for s in analysis['stars']}
            triangle = [(selected[i]['x'] * sx, selected[i]['y'] * sy) for i in sorted(fit)]
            if triangle:
                draw.line(triangle + triangle[:1], fill='lime', width=2)
            for star in analysis['stars']:
                role = star['future_role']
                colour = 'lime' if role == 'fit' else 'cyan' if role == 'control' else 'white' if star['eligible'] else 'yellow'
                px, py = star['x'] * sx, star['y'] * sy
                draw.line((px - 4, py, px + 4, py), fill=colour)
                draw.line((px, py - 4, px, py + 4), fill=colour)
                draw.text((px + 5, py + 3), ('F' if role == 'fit' else 'C' if role == 'control' else 'P') + str(star['detection_index']), fill=colour)
            label = 'F: futurs ajustements / future fit; C: futurs controles / future controls'
        else:
            for radius in PARAMETERS['aperture_radii_pixels']:
                circle(radius, 'white')
            circle(80, 'cyan'); circle(120, 'cyan')
            label = 'Ouvertures / apertures: 8,16,24,32,48,64; fond / background: 80-120'
        draw.rectangle((0, 0, panel.width, 22), fill='black')
        draw.text((3, 4), label, fill='white')
        if not bounds[1] > bounds[0]:
            draw.text((4, 28), 'Contraste indisponible / display contrast unavailable', fill='white')
        panel.save(output / name)
        media.append(name)
    return dict(media=media, contrast=dict(percentiles=[5, 99.7], low=float(bounds[0]), high=float(bounds[1]),
                available=bool(bounds[1] > bounds[0]), measurements_use_display=False))


def assess_reference(plan_path, output, *, base=None):
    """FR : Vérifier une copie et sa preuve, puis conserver tout le diagnostic.
    Une entrée invalide refuse avant sortie. Un refus scientifique décrit reste
    un diagnostic complet ; une interruption ou réserve inconnue reste partielle.
    EN: Verify one copy and its evidence, then retain the diagnostic. Invalid
    inputs refuse before output. Explained feasibility refusals remain complete;
    interruptions or unknown resources produce partial diagnostics.
    """
    base = Path.cwd() if base is None else Path(base).absolute()
    plan_path = S1._safe(plan_path, base, regular=True)
    output = S1._safe(output, base)
    if output.exists():
        raise ValueError('Output already exists; choose a new local folder.')
    plan, plan_sha = _read_json(plan_path, PLAN_MAXIMUM_BYTES)
    copy, region, evidence_path = _validate_plan(plan, base)
    evidence_status = dict(status='not_required_for_synthetic', reference_observed_in_s1=False)
    watched = [(plan_path, plan_sha, 'plan')]
    if evidence_path is not None:
        evidence, evidence_sha = _read_json(evidence_path, EVIDENCE_MAXIMUM_BYTES)
        if evidence_sha != plan['s1_evidence']['sha256']:
            raise ValueError('S1 evidence hash differs from its plan pin.')
        evidence_status = _check_evidence(evidence, plan['frame'])
        watched.append((evidence_path, evidence_sha, 's1_evidence'))
    before = S1._digest(copy)
    if before != plan['frame']['sha256']:
        raise ValueError('The local reference hash differs from the plan.')
    descriptor = _read_header(copy)
    if region['x'] >= descriptor['dimensions'][1] or region['y'] >= descriptor['dimensions'][0]:
        raise ValueError('The manual region centre is outside the image.')
    if descriptor['synthetic'] != (plan['input_kind'] == 'synthetic'):
        raise ValueError('Plan input kind disagrees with the explicit GARSYNTH header.')
    estimate = estimate_loading(descriptor['dimensions'])
    report = dict(reference_assessment_schema_version='1.0', record_kind='guided_reference_diagnostic',
        input_kind=plan['input_kind'], record_id=plan['frame']['record_id'], status='partial',
        diagnostic_complete=False, prepared_for_guided_stellar_fit=False,
        parameters=dict(PARAMETERS), region=region, region_centre_manually_supplied=True,
        s1_evidence=evidence_status, source_profile=source_profile(),
        expected_sha256=plan['frame']['sha256'], before_sha256=before, after_sha256=None,
        plan_sha256=plan_sha, header_dimensions=descriptor['dimensions'],
        estimated_loading_bytes=estimate, process_peak_measured=False,
        motion_measured=False, condensation_centroid_measured=False, stellar_model_fitted=False,
        independent_controls_validated=False, automatic_search_run=False,
        natural_positive_validated=False, identities_confirmed=False,
        clock_qualified=False, astrometry_qualified=False, source_paths_accessed=False,
        analysis=None, media=[], errors=[], warnings=[], integrity={},
        limitations=['The supplied centre is a manual region, not a measured condensation centroid.',
          'Future fit/control roles are preparation, not successful independent controls or historical model_usable.',
          'Centre inclusion and whole exclusion-circle inclusion in the triangle are separate flags.',
          'A stellar support can overlap the exclusion despite its centre being outside; the flag is retained.',
          'The source is a raw native image; ADU and Bayer response are not photometrically calibrated.',
          'No movement, trajectory, celestial position, identification or qualified UTC is established.',
          'The loading estimate is not measured process-wide peak RAM.'])
    ready = True
    try:
        _resource_check(resource_snapshot(base), estimate)
    except (OSError, ValueError) as exc:
        ready = False
        report['errors'].append(str(exc))
    S1._safe(output, base)
    output.mkdir(parents=True, exist_ok=False)
    image = None
    if ready:
        caught = []
        try:
            if S1._digest(S1._safe(copy, base, regular=True)) != before:
                raise ValueError('Reference changed after preflight.')
            _resource_check(resource_snapshot(base), estimate)
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                image, current = _read_image(copy)
                if current != descriptor:
                    raise ValueError('Primary descriptor changed after preflight.')
                report['analysis'] = analyse_image(image, region)
            report['prepared_for_guided_stellar_fit'] = report['analysis']['geometry']['prepared_for_guided_stellar_fit']
            _resource_check(resource_snapshot(base), estimate)
            rendered = _render(image, region, report['analysis'], output, media=report['media'])
            report.update(rendered)
        except (OSError, ValueError, RuntimeError, TypeError, IndexError, KeyError) as exc:
            report['errors'].append(str(exc))
        finally:
            report['warnings'] = [str(w.message) for w in caught]
            image = None
    try:
        report['after_sha256'] = S1._digest(S1._safe(copy, base, regular=True))
        report['integrity']['frame'] = 'unchanged' if report['after_sha256'] == before else 'changed'
    except (OSError, ValueError) as exc:
        report['integrity']['frame'] = 'unreadable'
        report['errors'].append(str(exc))
    for path, expected, name in watched:
        try:
            report['integrity'][name] = 'unchanged' if S1._digest(S1._safe(path, base, regular=True)) == expected else 'changed'
        except (OSError, ValueError) as exc:
            report['integrity'][name] = 'unreadable'
            report['errors'].append(str(exc))
    report['all_inputs_unchanged'] = all(state == 'unchanged' for state in report['integrity'].values())
    for name, rows, fields in [
        ('stars.csv', report['analysis']['stars'] if report['analysis'] else [],
         ['detection_index', 'x', 'y', 'eligible', 'future_role', 'distance_to_region_pixels', 'support_overlaps_exclusion', 'refusal_reasons']),
        ('apertures.csv', report['analysis']['apertures'] if report['analysis'] else [],
         ['radius_pixels', 'status', 'full_support', 'pixel_count', 'finite_count', 'nonfinite_count', 'saturated_count', 'min_adu', 'max_adu', 'mean_adu', 'median_adu', 'std_adu', 'refusal_reasons'])]:
        try:
            with (output / name).open('x', encoding='utf-8', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
                writer.writeheader()
                writer.writerows(rows)
        except (OSError, ValueError, csv.Error) as exc:
            report['errors'].append(name + '_write_error: ' + str(exc))
    # FR : Déclarer la fin après les CSV ; un échec d'écriture reste partiel.
    # EN: Declare completion after CSV writes; an output failure remains partial.
    report['diagnostic_complete'] = bool(report['analysis'] is not None and not report['errors'] and report['all_inputs_unchanged'])
    report['prepared_for_guided_stellar_fit'] = bool(report['diagnostic_complete'] and
        report['analysis']['geometry']['prepared_for_guided_stellar_fit'])
    report['status'] = 'complete' if report['diagnostic_complete'] else 'partial'
    S1._save(output / 'reference.json', report)
    return S1._strict(report)


def make_demo(output, *, base=None):
    """FR : Une référence inventée avec une condensation immobile et huit étoiles.
    Aucun autre FITS, catalogue ou support source n'est consulté.
    EN: One invented reference with a stationary condensation and eight stars.
    No other FITS, catalogue or source device is consulted.
    """
    base = Path.cwd() if base is None else Path(base).absolute()
    output = S1._safe(output, base)
    if output.exists():
        raise ValueError('Demo output already exists.')
    _resource_check(resource_snapshot(base), estimate_loading([512, 512]))
    yy, xx = np.mgrid[:512, :512]
    image = np.random.default_rng(2026120302).normal(1000, 3, (512, 512))
    for x, y in [(90, 85), (422, 80), (435, 423), (80, 430), (256, 70), (70, 270), (440, 270), (270, 440)]:
        image += 5000 * np.exp(-((xx - x)**2 + (yy - y)**2) / (2 * 1.6**2))
    image += 300 * np.exp(-((xx - 256)**2 + (yy - 256)**2) / (2 * 18**2))
    image = np.clip(image, 0, 65535).astype(np.uint16)
    output.mkdir(parents=True, exist_ok=False)
    path = output / 'reference.fit'
    fits.writeto(path, image, fits.Header({'GARSYNTH': True, 'OBJECT': 'Invented stationary condensation'}), overwrite=False)
    relative = path.relative_to(Path(base).absolute()).as_posix()
    plan = dict(reference_plan_schema_version='1.0', input_kind='synthetic',
        frame=dict(local_copy=relative, sha256=S1._digest(path), record_id=0),
        region=dict(x=256., y=256., exclusion_radius_pixels=72.))
    S1._save(output / 'plan.json', plan)
    return dict(input_kind='synthetic', frame_count=1, image_shape=[512, 512],
                seed=2026120302, moving_object_added=False, plan='plan.json')


def main(argv=None):
    parser = argparse.ArgumentParser(description='Assess one guided reference; no centroid, fit or motion measurement.')
    parser.add_argument('--plan')
    parser.add_argument('--output')
    parser.add_argument('--make-demo', metavar='NEW_LOCAL_FOLDER')
    args = parser.parse_args(argv)
    try:
        if args.make_demo:
            if args.plan or args.output:
                parser.error('--make-demo cannot be combined with --plan or --output.')
            make_demo(args.make_demo)
            print('Synthetic stationary reference created.')
            return 0
        if not args.plan or not args.output:
            parser.error('Supply --plan and --output, or --make-demo alone.')
        report = assess_reference(args.plan, args.output)
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print('Reference diagnostic complete.' if report['diagnostic_complete'] else 'Partial reference diagnostic; read retained errors.')
    return 0 if report['diagnostic_complete'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
