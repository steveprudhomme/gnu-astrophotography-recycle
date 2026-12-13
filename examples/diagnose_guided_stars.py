# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Décrire des vignettes guidées, sans détection ou ajustement.

Les positions sont fournies avant lecture. Les supports théoriques, les bords,
les valeurs manquantes et les quatre parités natives restent distincts.
EN: Describe predeclared cutouts without detection or fitting. Keep theoretical
supports, image edges, missing values and four native parities separate. A label
is neither a stellar identity nor a training/control role in a new fit.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
import warnings

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
S2B_SOURCE = ROOT/'examples/measure_guided_profile.py'
S2B_SHA256 = '6b33c21d4f4bf69960b7e99063dece72f14baddda28603012ab9e29febeefa7b'
S2B_MATH_SHA256 = 'ba8b3a04838f5dba13bcb6e27533f37d59f7e080680e2e8c2135dd7982e52fd0'
for path, expected in [(S2B_SOURCE, S2B_SHA256), (ROOT/'examples/guided_profile_math.py', S2B_MATH_SHA256)]:
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('Source historique différente. / A frozen historical source differs.')
_spec = importlib.util.spec_from_file_location('_gar_s2c_frozen_s2b', S2B_SOURCE)
S2B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S2B)
S1 = S2B.S1
_read_image = S2B._read_image
_read_header = S2B._read_header
_preflight = S2B._preflight
resource_snapshot = S2B.resource_snapshot
_resource_check = S2B._resource_check
estimate_loading = S2B.estimate_loading
PARAMETERS = dict(window_side_pixels=49, central_radius_pixels=8,
    background_inner_radius_pixels=16, background_outer_radius_pixels=24,
    saturation_adu=65000, background_mad='unscaled_median_absolute_deviation',
    rounding='floor(coordinate+0.5); half ties toward positive infinity',
    parity_order_yx=[[0, 0], [0, 1], [1, 0], [1, 1]],
    coordinates='native_zero_based_pixels', display_quantiles=[.01, .99])
REQUIRED_LABELS = {'F1', 'F2', 'F3', 'C1', 'C2'}


def _flags():
    """FR : Succès descriptif sans qualification physique.
    EN: Descriptive completion never implies physical qualification.
    """
    return dict(profile_fit_run=False, stellar_registration_run=False,
        measured_centroid_available=False, motion_validated=False,
        physical_nucleus_measured=False, natural_positive_validated=False,
        clock_qualified=False, astrometry_qualified=False, identities_confirmed=False,
        new_detection_run=False, association_performed=False,
        automatic_search_run=False, source_paths_accessed=False,
        scientific_submission_certified=False)


def _position(value, shape=None):
    """FR : Coordonnées natives fournies, avec une borne de taille finie.
    EN: Validate supplied native coordinates, including bounded off-image choices.
    No optimisation, snapping or fitted correction changes these coordinates.
    """
    if value is None:
        return None
    if (not isinstance(value, dict) or set(value) != {'x', 'y'}
            or any(type(v) not in (int, float) or not math.isfinite(v) for v in value.values())):
        raise ValueError('Position native finie requise. / A finite native position is required.')
    if shape is not None:
        height, width = shape
        if not (-49 <= value['x'] <= width+49 and -49 <= value['y'] <= height+49):
            raise ValueError('Position hors borne descriptive. / Position exceeds the descriptive boundary.')
    return dict(value)


def _catalogue(points):
    """FR : Relire des coordonnées existantes, sans détecteur.
    EN: Validate existing catalogue coordinates without running a detector.
    """
    raw = np.asarray(points)
    if raw.size == 0:
        return np.empty((0, 2), dtype=float)
    if raw.dtype.kind not in 'ifu' or raw.ndim != 2 or raw.shape[1] != 2:
        raise ValueError('Catalogue numérique Nx2 requis. / A numeric Nx2 catalogue is required.')
    result = np.asarray(raw, dtype=float)
    if not np.isfinite(result).all():
        raise ValueError('Catalogue non fini. / Catalogue coordinates are nonfinite.')
    return result


def _support_stats(values, present, support, *, background=False):
    """FR : Dénombrer avant de calculer, sans transformer une absence en zéro.
    EN: Count support before computing statistics. Missing image pixels are never
    zero-valued measurements; background statistics exclude saturated pixels.
    """
    available = support & present
    finite = available & np.isfinite(values)
    saturated = finite & (values >= PARAMETERS['saturation_adu'])
    usable = finite & ~saturated if background else finite
    data = values[usable]
    median = float(np.median(data)) if data.size else None
    result = dict(theoretical_pixel_count=int(support.sum()),
        present_pixel_count=int(available.sum()),
        out_of_image_pixel_count=int(np.count_nonzero(support & ~present)),
        finite_pixel_count=int(finite.sum()),
        nonfinite_pixel_count=int(np.count_nonzero(available & ~np.isfinite(values))),
        saturated_pixel_count=int(saturated.sum()), full_support=bool(not np.any(support & ~present)),
        min_adu=float(data.min()) if data.size else None, median_adu=median,
        max_adu=float(data.max()) if data.size else None,
        statistics_unavailable_reason=None if data.size else ('no_finite_unsaturated_pixels' if background else 'no_finite_pixels'),
        statistics_population='finite_unsaturated' if background else 'finite_including_saturated')
    if background:
        result.update(usable_pixel_count=int(usable.sum()),
            mad_adu=float(np.median(np.abs(data-median))) if data.size else None,
            mad_scale_factor=1, calibrated_noise_available=False)
    return result


def describe_cutout(image, position, points):
    """FR : Décrire 49×49 pixels, disque 8 et anneau fermé 16–24.
    Les cercles sont centrés sur le choix fractionnaire, pas sur l'entier arrondi.
    EN: Describe a 49×49 window, radius-8 core and inclusive 16–24 annulus.
    Circles use the supplied fractional position; native global parities are
    preserved. This function does not mutate an image or estimate any centre.
    """
    result = dict(status='position_absent', position=position, rounded_centre_xy=None,
        window=None, core=None, background=None, contrast_median_adu=None,
        contrast_unavailable_reason='position_not_supplied',
        parities=[], catalogue=None, measured_centroid_available=False,
        signal_to_noise_ratio_available=False, calibrated_flux_available=False)
    if position is None:
        return result
    raw = np.asarray(image)
    if raw.ndim != 2 or raw.dtype.kind not in 'ifu':
        raise ValueError('Image native numérique 2D requise. / A native numeric 2D image is required.')
    position = _position(position, raw.shape); catalogue = _catalogue(points)
    height, width = raw.shape
    cx, cy = math.floor(position['x']+.5), math.floor(position['y']+.5)
    left, top, right, bottom = cx-24, cy-24, cx+25, cy+25
    xx, yy = np.meshgrid(np.arange(left, right, dtype=int), np.arange(top, bottom, dtype=int))
    present = (xx >= 0) & (xx < width) & (yy >= 0) & (yy < height)
    values = np.full((49, 49), np.nan, dtype=float)
    values[present] = raw[yy[present], xx[present]]
    squared = (xx-position['x'])**2+(yy-position['y'])**2
    window = np.ones((49, 49), dtype=bool)
    core = squared <= 8**2
    annulus = (squared >= 16**2) & (squared <= 24**2)
    result.update(status='described' if present.any() else 'outside_image', position=position,
        rounded_centre_xy=[cx, cy], window=_support_stats(values, present, window),
        core=_support_stats(values, present, core),
        background=_support_stats(values, present, annulus, background=True))
    result['contrast_unavailable_reason'] = ('core_or_background_statistics_unavailable'
        if result['core']['median_adu'] is None or result['background']['median_adu'] is None else None)
    result['window'].update(theoretical_bounds_xyxy=[left, top, right, bottom],
        clipped_bounds_xyxy=[max(0, min(width, left)), max(0, min(height, top)),
                             max(0, min(width, right)), max(0, min(height, bottom))])
    if result['core']['median_adu'] is not None and result['background']['median_adu'] is not None:
        result['contrast_median_adu'] = result['core']['median_adu']-result['background']['median_adu']
    for oy, ox in PARAMETERS['parity_order_yx']:
        parity = (yy % 2 == oy) & (xx % 2 == ox)
        entry = dict(y_mod2=oy, x_mod2=ox, window=_support_stats(values, present, parity),
            core=_support_stats(values, present, core & parity),
            background=_support_stats(values, present, annulus & parity, background=True),
            contrast_median_adu=None, contrast_unavailable_reason=None)
        if entry['core']['median_adu'] is not None and entry['background']['median_adu'] is not None:
            entry['contrast_median_adu'] = entry['core']['median_adu']-entry['background']['median_adu']
        else:
            entry['contrast_unavailable_reason'] = 'core_or_background_statistics_unavailable'
        result['parities'].append(entry)
    distance = np.linalg.norm(catalogue-[position['x'], position['y']], axis=1)
    inside = ((catalogue[:, 0] >= left) & (catalogue[:, 0] < right)
              & (catalogue[:, 1] >= top) & (catalogue[:, 1] < bottom))
    result['catalogue'] = dict(count=len(catalogue), distances_pixels=distance.tolist(),
        nearest_distance_pixels=float(distance.min()) if len(distance) else None,
        indices_in_window=np.flatnonzero(inside).tolist(),
        association_performed=False, stellar_identity_confirmed=False)
    return result


def _source_profile():
    """FR : Sources et bibliothèques courantes, sans réécrire la provenance.
    EN: Record current sources/libraries separately from earlier evidence versions.
    """
    profile = S2B.source_profile()
    profile['sources']['examples/diagnose_guided_stars.py'] = S1._digest(Path(__file__))
    return profile


def _validate_plan(plan):
    """FR : Libellés et huit listes cohérentes, avant toute lecture de pixels.
    EN: Check labels and eight coherent choice lists before any pixel read.
    """
    if (not isinstance(plan, dict) or set(plan) != {'guided_star_diagnostic_plan_schema_version',
            'input_kind', 'preparation', 'labels', 'epochs'}
            or plan.get('guided_star_diagnostic_plan_schema_version') != '1.0'
            or plan.get('input_kind') not in ('synthetic', 'private_local_copy')):
        raise ValueError('Plan descriptif 1.0 requis. / Descriptive plan 1.0 required.')
    labels = plan['labels']
    if (not isinstance(labels, list) or not 5 <= len(labels) <= 10
            or any(not isinstance(s, str) or not s.strip() or len(s) > 32 or any(ord(c) < 32 for c in s) for s in labels)
            or len(set(labels)) != len(labels) or not REQUIRED_LABELS.issubset(labels)):
        raise ValueError('Cinq à dix libellés distincts avec F1/F2/F3/C1/C2 requis. / Five to ten distinct labels including F1/F2/F3/C1/C2 are required.')
    epochs = plan['epochs']
    if not isinstance(epochs, list) or len(epochs) != 8:
        raise ValueError('Huit époques requises. / Eight epochs are required.')
    ordered = []
    for epoch, entry in enumerate(epochs):
        if (not isinstance(entry, dict) or set(entry) != {'epoch', 'choices'}
                or type(entry.get('epoch')) is not int or entry['epoch'] != epoch
                or not isinstance(entry['choices'], list) or len(entry['choices']) != len(labels)):
            raise ValueError('Choix d’époque invalides. / Invalid epoch choices: '+str(epoch))
        choices = {}
        for choice in entry['choices']:
            if (not isinstance(choice, dict) or set(choice) != {'label', 'position', 'reason'}
                    or not isinstance(choice['label'], str) or choice['label'] not in labels
                    or choice['label'] in choices or not isinstance(choice['reason'], str)):
                raise ValueError('Choix de repère invalide. / Invalid spot choice.')
            _position(choice['position'])
            if choice['position'] is None and not choice['reason'].strip():
                raise ValueError('Une absence exige une raison. / An absent position requires a reason.')
            choices[choice['label']] = dict(choice)
        ordered.append([choices[label] for label in labels])
    return labels, ordered


def _evidence(plan, base):
    """FR : Relier préparation, plan initial et preuves sans égalité de version.
    EN: Rebind preparation, original plan and evidence without version equality.
    Frozen source hashes are checked; earlier library versions remain provenance,
    not a claim that this newer descriptive run exactly repeats an old run.
    """
    prepared, prep_path, prep_sha = S2B._pin(plan['preparation'], base)
    S2B._prepared(prepared)
    if prepared['input_kind'] != plan['input_kind']:
        raise ValueError('Type de préparation différent. / Preparation input kind differs.')
    original, original_path, original_sha = S2B._pin(prepared.get('preparation_plan'), base)
    if (not isinstance(original, dict) or original.get('guided_preparation_plan_schema_version') != '1.0'
            or original.get('input_kind') != plan['input_kind']):
        raise ValueError('Plan de préparation d’origine invalide. / Original preparation plan is invalid.')
    frames = S2B._frame_rows(original.get('frames'), base)
    keys = ('epoch', 'record_id', 'local_copy', 'sha256', 'declared_time')
    stored = S2B._frame_rows([{k:r[k] for k in keys} for r in prepared['frames']], base)
    if [r for r, _ in frames] != [r for r, _ in stored]:
        raise ValueError('Époques différentes du plan initial. / Prepared epochs differ from the original plan.')
    references = {k:original[k] for k in ('s1_evidence', 's2a_evidence') if k in original}
    if references != prepared.get('evidence_references'):
        raise ValueError('Liens de preuves différents. / Evidence references differ.')
    watched, roles = S2B._check_private_evidence(original, frames, base)
    if roles != prepared.get('reference_roles'):
        raise ValueError('Rôles historiques différents. / Historical reference roles differ.')
    old_profile = prepared.get('source_profile')
    current_historical_sources = S2B.source_profile()['sources']
    if not isinstance(old_profile, dict) or old_profile.get('sources') != current_historical_sources:
        raise ValueError('Empreintes des sources historiques différentes. / Historical source hashes differ.')
    for frame in prepared['frames']:
        _catalogue(frame['points'])
    if roles is not None and prepared['frames'][0]['points'] != roles['reference_points']:
        raise ValueError('Catalogue de référence historique différent. / Historical reference catalogue differs.')
    return prepared, frames, [(prep_path, prep_sha, 'preparation'),
        (original_path, original_sha, 'original_preparation_plan'), *watched]


def _tile(image, choice, diagnostic):
    """FR : Agrandir les pixels par voisin proche, sans mesure sur le rendu.
    EN: Enlarge pixels with nearest-neighbour display; never measure the rendering.
    """
    tile = Image.new('RGB', (220, 270), '#20242b'); draw = ImageDraw.Draw(tile)
    draw.text((8, 6), choice['label']+' | '+diagnostic['status'], fill='white')
    if choice['position'] is None:
        draw.text((8, 40), 'Absent / non fourni', fill='white')
        draw.text((8, 65), choice['reason'][:28], fill='white')
        return tile
    cx, cy = diagnostic['rounded_centre_xy']
    xx, yy = np.meshgrid(np.arange(cx-24, cx+25), np.arange(cy-24, cy+25))
    present = (xx >= 0) & (xx < image.shape[1]) & (yy >= 0) & (yy < image.shape[0])
    values = np.full((49, 49), np.nan); values[present] = image[yy[present], xx[present]]
    finite = present & np.isfinite(values)
    rgb = np.full((49, 49, 3), [70, 30, 75], dtype=np.uint8)
    if finite.any():
        low, high = np.quantile(values[finite], PARAMETERS['display_quantiles'])
        if high <= low:
            high = low+1
        gray = np.clip((values[finite]-low)/(high-low)*255, 0, 255).astype(np.uint8)
        rgb[finite] = gray[:, None]
    # FR : Magenta = hors image, orange = valeur non finie ; pas de zéro ajouté.
    # EN: Magenta marks outside-image samples; orange marks nonfinite values.
    rgb[present & ~finite] = [210, 100, 20]
    enlarged = Image.fromarray(rgb).resize((196, 196), resample=Image.Resampling.NEAREST)
    tile.paste(enlarged, (12, 28)); draw = ImageDraw.Draw(tile)
    draw.text((8, 230), '49x49 native | NN display x4', fill='white')
    draw.text((8, 246), 'No fit / aucun ajustement', fill='white')
    return tile


def _frame_view(image, choices, rows, epoch):
    """FR : Une planche conserve chaque emplacement, même absent.
    EN: Keep every slot in a frame sheet, including absent positions.
    """
    height = math.ceil(len(choices)/5)*270+30
    canvas = Image.new('RGB', (1100, height), '#101722'); draw = ImageDraw.Draw(canvas)
    draw.text((8, 8), f'Epoch {epoch} | supplied positions / choix fournis | descriptive only', fill='white')
    for i, (choice, row) in enumerate(zip(choices, rows)):
        canvas.paste(_tile(image, choice, row['diagnostic']), ((i%5)*220, (i//5)*270+30))
    return canvas


def _contact(views, count, output):
    """FR : Huit places explicites. EN: Keep eight explicit frame slots."""
    tile_width, tile_height = 550, math.ceil(count/5)*135+15
    sheet = Image.new('RGB', (2*tile_width, 4*tile_height), '#20242b')
    for epoch, view in enumerate(views):
        if view is None:
            tile = Image.new('RGB', (tile_width, tile_height), '#20242b')
            ImageDraw.Draw(tile).text((8, 8), f'Epoch {epoch}: unavailable / indisponible', fill='white')
        else:
            tile = view.resize((tile_width, tile_height), resample=Image.Resampling.NEAREST)
        sheet.paste(tile, ((epoch%2)*tile_width, (epoch//2)*tile_height))
    sheet.save(output/'contact-sheet.png')


def _spots_csv(path, report):
    """FR : Une ligne par choix, sans remplacer les inconnues.
    EN: Write one row per choice, retaining unknown values rather than zeros.
    """
    fields = ['epoch', 'label', 'choice_reason', 'status', 'supplied_x', 'supplied_y',
        'window_theoretical', 'window_present', 'window_missing', 'window_nonfinite',
        'core_finite', 'core_saturated', 'core_min_adu', 'core_median_adu', 'core_max_adu',
        'background_usable', 'background_median_adu', 'background_mad_adu',
        'contrast_median_adu', 'nearest_catalogue_distance_pixels', 'catalogue_indices_in_window']
    with path.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields); writer.writeheader()
        for frame in report['frames']:
            for row in frame['choices']:
                diagnostic = row['diagnostic']; position = row['position'] or {}
                window = diagnostic.get('window') or {}; core = diagnostic.get('core') or {}
                background = diagnostic.get('background') or {}; catalogue = diagnostic.get('catalogue') or {}
                writer.writerow(dict(epoch=frame['epoch'], label=row['label'], choice_reason=row['reason'],
                    status=diagnostic['status'], supplied_x=position.get('x'), supplied_y=position.get('y'),
                    window_theoretical=window.get('theoretical_pixel_count'), window_present=window.get('present_pixel_count'),
                    window_missing=window.get('out_of_image_pixel_count'), window_nonfinite=window.get('nonfinite_pixel_count'),
                    core_finite=core.get('finite_pixel_count'), core_saturated=core.get('saturated_pixel_count'),
                    core_min_adu=core.get('min_adu'), core_median_adu=core.get('median_adu'), core_max_adu=core.get('max_adu'),
                    background_usable=background.get('usable_pixel_count'), background_median_adu=background.get('median_adu'),
                    background_mad_adu=background.get('mad_adu'), contrast_median_adu=diagnostic.get('contrast_median_adu'),
                    nearest_catalogue_distance_pixels=catalogue.get('nearest_distance_pixels'),
                    catalogue_indices_in_window=json.dumps(catalogue['indices_in_window']) if 'indices_in_window' in catalogue else None))


def diagnose_session(plan, output, *, base=None):
    """FR : Décrire les huit copies sans détecteur ou ajustement.
    EN: Describe eight copies without detection or fitting. Expected absence,
    saturation or image edges can complete a diagnostic. IO/resource/integrity
    failures remain partial; canonical JSON is written after final input checks.
    """
    base = Path.cwd() if base is None else Path(base).absolute()
    plan_path = S1._safe(plan, base, regular=True); output = S1._safe(output, base)
    if output.exists():
        raise ValueError('Sortie déjà présente. / Output already exists.')
    document, digest = S2B._read_json(plan_path, 1024**2)
    labels, choices = _validate_plan(document)
    prepared, frames, watched = _evidence(document, base)
    descriptors = _preflight(frames, document['input_kind'], base)
    for epoch_choices, descriptor in zip(choices, descriptors):
        for choice in epoch_choices:
            _position(choice['position'], descriptor['dimensions'])
    watched = [(plan_path, digest, 'diagnostic_plan'), *watched,
        *((path, row['sha256'], 'frame_'+str(row['epoch'])) for row, path in frames)]
    report = dict(guided_star_diagnostic_schema_version='1.0', record_kind='guided_star_cutout_diagnostic',
        input_kind=document['input_kind'], status='partial', diagnostic_complete=False,
        parameters=dict(PARAMETERS), labels=labels, frames=[], spot_count=8*len(labels),
        described_spot_count=0, absent_spot_count=0, unavailable_spot_count=0,
        source_profile=_source_profile(), prepared_source_profile=prepared['source_profile'],
        preparation=document['preparation'], plan_sha256=digest,
        previous_environment_reproduced=False, source_hashes_verified=True,
        errors=[], media=[], integrity={}, **_flags())
    initial_sources = dict(report['source_profile']['sources'])
    output.mkdir(parents=True, exist_ok=False); views = [None]*8
    for epoch, ((frame, path), descriptor, epoch_choices) in enumerate(zip(frames, descriptors, choices)):
        rows = [dict(choice, diagnostic=dict(status='position_absent' if choice['position'] is None else 'unavailable',
            reason=choice['reason'] if choice['position'] is None else 'frame_not_processed',
            window=None, core=None, background=None, parities=[], catalogue=None, contrast_median_adu=None,
            measured_centroid_available=False)) for choice in epoch_choices]
        entry = dict(epoch=epoch, record_id=frame['record_id'], local_copy=frame['local_copy'],
            expected_sha256=frame['sha256'], pixels_decoded=False, choices=rows, warnings=[], error=None)
        report['frames'].append(entry)
        try:
            _resource_check(resource_snapshot(base), estimate_loading(descriptor['dimensions']))
            if S1._digest(S1._safe(path, base, regular=True)) != frame['sha256']:
                raise ValueError('Copie changée après prélecture. / Copy changed after preflight.')
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                image, current = _read_image(path); entry['pixels_decoded'] = True
                if current != descriptor:
                    raise ValueError('En-tête changé après prélecture. / Header changed after preflight.')
                points = prepared['frames'][epoch]['points']
                for row in rows:
                    row['diagnostic'] = describe_cutout(image, row['position'], points)
                    if row['position'] is None:
                        row['diagnostic']['reason'] = row['reason']
                view = _frame_view(image, epoch_choices, rows, epoch)
                view.save(output/f'frame-{epoch:02d}.png'); views[epoch] = view
                image = None
            entry['warnings'] = [str(w.message) for w in caught]
            _resource_check(resource_snapshot(base), estimate_loading(descriptor['dimensions']))
        except (OSError, ValueError, TypeError, RuntimeError, IndexError, KeyError) as exc:
            entry['error'] = str(exc); report['errors'].append('epoch_'+str(epoch)+': '+str(exc))
        finally:
            image = None
    try:
        _contact(views, len(labels), output)
        report['media'] = ['contact-sheet.png', *[f'frame-{i:02d}.png' for i, view in enumerate(views) if view is not None]]
        _spots_csv(output/'spots.csv', report)
    except (OSError, ValueError, TypeError) as exc:
        report['errors'].append('output_write_error: '+str(exc))
    # FR : Dernier contrôle après médias et CSV, avant le JSON canonique.
    # EN: Check inputs after media/CSV output, before canonical JSON publication.
    report['integrity'] = S2B._integrity(watched, base)
    report['data_inputs_unchanged'] = all(v == 'unchanged' for v in report['integrity'].values())
    # FR : Le code fait aussi partie des entrées. Ne comparer ici que les
    # empreintes courantes, pas les versions d'environnement des anciennes preuves.
    # EN: Executed code is also input. Compare current source hashes here, not
    # environment versions retained in earlier evidence.
    try:
        final_sources = _source_profile()['sources']
        report['source_integrity'] = {name:'unchanged' if name in initial_sources and name in final_sources
            and initial_sources[name] == final_sources[name] else 'changed'
            for name in sorted(set(initial_sources) | set(final_sources))}
    except (OSError, ValueError, TypeError, KeyError) as exc:
        report['source_integrity'] = {'current_source_profile':'unreadable'}
        report['errors'].append('source_profile_recheck_error: '+str(exc))
    report['all_sources_unchanged'] = all(v == 'unchanged' for v in report['source_integrity'].values())
    if not report['all_sources_unchanged']:
        report['errors'].append('source_integrity_failed')
    report['all_inputs_unchanged'] = report['data_inputs_unchanged'] and report['all_sources_unchanged']
    report['all_generated_products_invalidated'] = not report['all_inputs_unchanged']
    report['product_interpretation_warning'] = ('Intégrité refusée : ne pas interpréter les CSV ou images. / '
        'Input integrity failed: do not interpret any CSV or image.') if not report['all_inputs_unchanged'] else None
    if not report['all_inputs_unchanged']:
        report['errors'].append('input_integrity_failed')
    statuses = [r['diagnostic']['status'] for f in report['frames'] for r in f['choices']]
    report['described_spot_count'] = sum(s in ('described', 'outside_image') for s in statuses)
    report['absent_spot_count'] = statuses.count('position_absent')
    report['unavailable_spot_count'] = statuses.count('unavailable')
    report['diagnostic_complete'] = bool(not report['errors'] and report['all_inputs_unchanged']
        and all(f['pixels_decoded'] and f['error'] is None for f in report['frames']))
    report['status'] = 'complete' if report['diagnostic_complete'] else 'partial'
    S2B._save(output/'diagnostic.json', report)
    return S1._strict(report)


def make_demo(output, *, base=None):
    """FR : Réutiliser S2B fictif, sans lire ses réponses de mouvement.
    EN: Reuse the frozen S2B synthetic generator/preparation, without reading its
    movement answers. Add only a descriptive plan, not another fitted estimator.
    """
    base = Path.cwd() if base is None else Path(base).absolute(); output = S1._safe(output, base)
    if output.exists():
        raise ValueError('Démo déjà présente. / Demo output already exists.')
    _resource_check(resource_snapshot(base), estimate_loading([512, 512]))
    output.mkdir(parents=True, exist_ok=False)
    S2B.make_demo(output/'inputs', base=base)
    S2B.prepare_session(output/'inputs/prepare-plan.json', output/'preparation', base=base)
    preparation_path = output/'preparation/preparation.json'
    prepared, prep_sha = S2B._read_json(preparation_path); S2B._prepared(prepared)
    guidance, _ = S2B._read_json(output/'inputs/demo-guidance.json')
    S2B._guidance_document(guidance)
    labels = ['F1', 'F2', 'F3', 'C1', 'C2', 'R1', 'R2']; epochs = []
    for epoch, row in enumerate(guidance['frames']):
        choices = []
        for label, xy in zip(labels[:5], [*row['training_seeds'], *row['control_seeds']]):
            absent = epoch == 3 and label == 'C1'
            choices.append(dict(label=label, position=None if absent else dict(x=xy[0], y=xy[1]),
                reason='Deliberately unprovided synthetic choice; not a measured absence.' if absent else 'Approximate synthetic stellar guide, not a measured centre.'))
        choices.append(dict(label='R1', position=dict(x=5.25, y=5.5), reason='Synthetic edge-region specimen; not a stellar identity.'))
        choices.append(dict(label='R2', position=dict(x=256., y=256.), reason='Saturated synthetic condensation specimen; not a stellar reference.'))
        epochs.append(dict(epoch=epoch, choices=choices))
    document = dict(guided_star_diagnostic_plan_schema_version='1.0', input_kind='synthetic',
        preparation=dict(path=preparation_path.relative_to(base).as_posix(), sha256=prep_sha), labels=labels, epochs=epochs)
    _validate_plan(document); S2B._save(output/'plan.json', document)
    return dict(status='complete', input_kind='synthetic', frame_count=8, label_count=7,
        plan=str(output/'plan.json'), movement_answers_read=False, **_flags())


def main(argv=None):
    """FR : 0 achevé, 2 partiel, 1 refus global ; lire aussi le rapport.
    EN: Return 0 complete, 2 partial, 1 global refusal; always read the report.
    Argument-parser syntax errors can also return 2 before any report exists.
    """
    parser = argparse.ArgumentParser(description='Décrire les repères guidés, sans ajustement. / Describe guided spots without fitting.')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--make-demo', help='Nouvelle démo fictive. / New synthetic demo.')
    mode.add_argument('--plan', help='Plan descriptif scellé. / Sealed descriptive plan.')
    parser.add_argument('--output', help='Nouvelle sortie locale. / New local output.')
    args = parser.parse_args(argv)
    try:
        if args.make_demo:
            if args.output:
                raise ValueError('--make-demo accepte sa propre destination. / --make-demo accepts its own destination.')
            make_demo(args.make_demo); return 0
        if not args.output:
            raise ValueError('--output est requis. / --output is required.')
        report = diagnose_session(args.plan, args.output)
        print('Diagnostic achevé / Diagnostic complete.' if report['diagnostic_complete'] else 'Diagnostic partiel : lire le rapport. / Partial diagnostic: read the report.')
        return 0 if report['diagnostic_complete'] else 2
    except (OSError, ValueError, TypeError, KeyError, RuntimeError) as exc:
        print('Entrée refusée / Input refused: '+str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
