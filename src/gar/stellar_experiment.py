# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Expérience stellaire fictive distincte ; moteur historique conservé.
EN: Separate fictional stellar experiment. Truth is used only after extraction
and registration; no observation, clock or natural-object recovery is qualified.
"""
import hashlib
import math

import numpy as np
from astropy.stats import sigma_clipped_stats
from photutils.detection import DAOStarFinder
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree

from . import registration
from .archive_processing import fit_registration


def generate_scene(scene, cohort, recipe):
    """FR : Produire la recette REG-17 sans modifier ses tirages ou paramètres.
    EN: Render the REG-17 recipe with its declared draw order. Flux is the
    continuous Gaussian integral in ADU; integer pixel sampling is not a pixel
    integral or a detector calibration. Returned truth never enters extraction.
    """
    if cohort not in ('design', 'reserved'):
        raise ValueError('Ensemble inconnu. / Unknown cohort.')
    rng = np.random.Generator(np.random.PCG64(scene[cohort+'_seed']))
    points = []
    for _ in range(recipe['maximum_centre_trials']):
        if len(points) == scene['sources']:
            break
        point = rng.uniform(32, 480, size=2)
        if not points or np.min(np.linalg.norm(np.asarray(points)-point, axis=1)) >= 24:
            points.append(point)
    if len(points) != scene['sources']:
        raise ValueError('Génération refusée. / Centre generation failed.')
    points = np.asarray(points, dtype=float).reshape(-1, 2)
    flux = rng.uniform(2000, 6000, size=len(points))
    y, x = np.indices(scene['native_shape'], dtype=float)
    sigma = scene['native_fwhm_pixels']/np.sqrt(8*np.log(2))
    images, truth = [], []
    for offset in recipe['translations_native_pixels']:
        shifted = points+offset
        plane = np.full(scene['native_shape'], recipe['background_adu'], dtype=float)
        for (cx, cy), value in zip(shifted, flux):
            plane += value/(2*np.pi*sigma*sigma)*np.exp(-((x-cx)**2+(y-cy)**2)/(2*sigma*sigma))
        plane += rng.normal(0, recipe['independent_gaussian_noise_sigma_adu'], size=plane.shape)
        images.append(plane)
        truth.append(shifted)
    return images, truth


class ExtractionRefusal(ValueError):
    """FR : Conserver les comptages disponibles. EN: Keep available refusal counts."""

    def __init__(self, message, statistics):
        super().__init__(message)
        self.statistics = statistics


def extract(image, width):
    """FR : Extraire sans vérité ; seule la largeur 2 ou 3 varie.
    EN: Extract without truth. This separate copy follows registration.detect
    exactly at width 2. All constants, masks, defaults and sorting are retained.
    Extra counts on refusal are diagnostics, never relaxed admission rules.
    """
    if type(width) is not int or width not in (2, 3):
        raise ValueError('Largeur 2 ou 3 requise. / Width 2 or 3 required.')
    image = np.asarray(image, dtype=float)
    if image.ndim == 3 and image.shape[0] == 3:
        invalid = np.any(~np.isfinite(image) | (image >= 65000), axis=0)
        plane = image.mean(axis=0)
    elif image.ndim == 2:
        invalid = ~np.isfinite(image) | (image >= 65000)
        plane = image
    else:
        raise ValueError('Image 2D ou cube de trois plans requis.')
    height, w_native = plane.shape
    h, w = height//2, w_native//2
    if min(h, w) < 16:
        raise ValueError('Image trop petite.')
    reduced = plane[:2*h, :2*w].reshape(h, 2, w, 2).mean(axis=(1, 3))
    mask = invalid[:2*h, :2*w].reshape(h, 2, w, 2).any(axis=(1, 3))
    _, background, noise = sigma_clipped_stats(reduced, mask=mask, sigma=3, maxiters=5)
    if not np.isfinite(noise) or noise <= 0:
        raise ValueError('Bruit non mesurable.')
    finder = DAOStarFinder(threshold=5*noise, fwhm=width, min_separation=4, exclude_border=True)
    found = finder(np.where(mask, background, reduced)-background, mask=mask)
    if found is None:
        raise ExtractionRefusal('Aucune étoile détectée.', dict(detected=0, selected=0))
    xy = 2*np.column_stack([found['x_centroid'], found['y_centroid']])+.5
    flux = np.asarray(found['flux'])
    keep = np.isfinite(xy).all(axis=1) & np.isfinite(flux)
    keep &= (xy[:, 0] >= 10) & (xy[:, 0] < w_native-10) & (xy[:, 1] >= 10) & (xy[:, 1] < height-10)
    xy, flux = xy[keep], flux[keep]
    if len(xy) < 3:
        raise ExtractionRefusal('Trop peu de détections.', dict(detected=len(found), selected=None,
                                                              before_isolation=len(xy)))
    distances, _ = cKDTree(xy).query(xy, k=2)
    keep = distances[:, 1] >= 8
    xy, flux = xy[keep], flux[keep]
    order = np.argsort(-flux, kind='stable')
    return xy[order], dict(detected=len(found), selected=len(xy),
                          masked_native_pixels=int(invalid.sum()), shape=[height, w_native],
                          background_binned=float(background), noise_binned=float(noise))


def match_truth(truth, detections, radius=3):
    """FR : Maximiser les paires, minimiser le coût, départager par indices.
    EN: Maximum-cardinality then minimum squared-distance assignment. Resolve
    exactly equal float64 objective values lexicographically by truth then
    detection index; unmatched sorts last. No truth coordinate alters detection.
    """
    truth, detections = (np.asarray(a, dtype=float).reshape(-1, 2) for a in (truth, detections))
    n, m = len(truth), len(detections)
    if not np.isfinite(truth).all() or not np.isfinite(detections).all() or radius != 3:
        raise ValueError('Vérité finie et rayon 3 requis. / Finite truth and radius 3 required.')
    distance2 = np.sum((truth[:, None, :]-detections[None, :, :])**2, axis=2)
    penalty = (n+1)*(radius*radius+1)

    def solve(rows, columns):
        if not rows:
            return []
        d = distance2[np.ix_(rows, columns)]
        costs = np.full((len(rows), len(columns)+len(rows)), float(penalty))
        costs[:, :len(columns)] = np.where(d <= radius*radius, d, penalty*(n+2))
        a, b = linear_sum_assignment(costs)
        return [(rows[i], columns[j]) for i, j in zip(a, b) if j < len(columns) and d[i, j] <= radius*radius]

    def objective(pairs):
        return len(pairs), math.fsum(float(distance2[i, j]) for i, j in sorted(pairs))

    optimum = objective(solve(list(range(n)), list(range(m))))
    fixed, available = [], list(range(m))
    for i in range(n):
        choices = [j for j in available if distance2[i, j] <= radius*radius]+[None]
        for j in choices:
            proposal = fixed+([] if j is None else [(i, j)])
            rest = solve(list(range(i+1, n)), [k for k in available if k != j])
            if objective(proposal+rest) == optimum:
                fixed = proposal
                if j is not None:
                    available.remove(j)
                break
        else:
            raise ValueError('Objectif numérique incohérent. / Inconsistent numeric assignment objective.')
    errors = [float(np.sqrt(distance2[i, j])) for i, j in fixed]
    return dict(pairs=[list(p) for p in fixed], recovered=len(fixed), truth_count=n,
                unmatched_detections=m-len(fixed), missed_truth=n-len(fixed),
                recovery_fraction=len(fixed)/n if n else None,
                error_median_native_pixels=float(np.median(errors)) if errors else None,
                error_p95_native_pixels=float(np.percentile(errors, 95)) if errors else None)


def trial(protocol, scene_index, cohort, width, progress=lambda value: None):
    """FR : Exécuter une scène ; conserver refus et contrôles séparément.
    EN: Run one scene/width arm. Historical registration receives only extracted
    centres, never truth or declared translations. Width-2 parity is checked on
    every frame, including historical errors. Inputs are hashed for arm parity.
    """
    scene = protocol['scenes'][scene_index]
    images, truth = generate_scene(scene, cohort, protocol['scene_recipe'])
    hashes = [hashlib.sha256(a.tobytes()).hexdigest() for a in images]
    rows, measured = [], []
    for i, image in enumerate(images):
        row = dict(frame=i, status='refused')
        try:
            points, stats = extract(image, width)
            row.update(status='complete', statistics=stats)
        except ValueError as error:
            points = None
            row.update(reason=str(error), statistics=getattr(error, 'statistics', None))
        if width == 2:
            try:
                old_points, old_stats = registration.detect(image)
            except ValueError as error:
                if points is not None or row['reason'] != str(error):
                    raise ValueError('Refus historique différent. / Historical refusal differs.')
            else:
                if points is None or not np.array_equal(points, old_points) or row['statistics'] != old_stats:
                    raise ValueError('Parité historique différente. / Historical parity differs.')
            row['historical_parity_verified'] = True
        measured.append(points)
        rows.append(row)
        progress(dict(phase='extraction', completed_frames=i+1))

    # FR : D'abord figer extraction et recalage ; comparer à la vérité ensuite.
    # EN: Freeze extraction and registration first, then compare with truth.
    for i, points in enumerate(measured):
        if i == 0:
            rows[i]['registration'] = dict(status='reference_not_independent_control')
        elif points is None or measured[0] is None:
            rows[i]['registration'] = dict(status='unavailable', reason='extraction_refused')
        else:
            try:
                model = fit_registration(points, measured[0], images[0].shape)
                rows[i]['registration'] = dict(status='accepted' if model['model_usable'] else 'refused', model=model)
                t, c = model['metrics']['training'], model['metrics']['control']
                gates = registration.CRITERIA
                rows[i]['registration']['gates'] = dict(
                    training=t['matches'] >= gates['min_training'],
                    control=c['matches'] >= gates['min_control'],
                    median=c['median_pixels'] is not None and c['median_pixels'] <= gates['median_max_pixels'],
                    p95=c['p95_pixels'] is not None and c['p95_pixels'] <= gates['p95_max_pixels'],
                    grid=c['grid_cells_occupied'] >= gates['min_grid_cells'],
                    quadrants=c['quadrants_occupied'] == gates['required_quadrants'])
            except ValueError as error:
                rows[i]['registration'] = dict(status='refused', reason=str(error))
        progress(dict(phase='registration', completed_frames=i+1))
    for i, points in enumerate(measured):
        if points is not None:
            rows[i]['truth'] = match_truth(truth[i], points)
            rows[i]['reserved_control_capacity'] = max(1, len(points)//4)
        else:
            stats = rows[i]['statistics'] or {}
            rows[i]['truth'] = match_truth(truth[i], []) if stats.get('detected') == 0 else None
            rows[i]['reserved_control_capacity'] = None
        progress(dict(phase='truth_evaluation', completed_frames=i+1))
    return dict(scene=scene['id'], cohort=cohort, width_reduced_pixels=width,
                input_hashes=hashes, frames=rows, status='complete',
                real_images_used=False, natural_recovery_qualified=False)


def guard_reason(sample, limits):
    """FR : Contrôler les limites strictes. EN: Check unchanged strict resource limits."""
    if sample['seconds'] > limits['seconds_max']:
        return 'duration_limit'
    for key, limit, comparison, reason in [
        ('resident', 'resident_bytes_strictly_below', lambda a, b: a >= b, 'resident_limit'),
        ('free_ram', 'free_ram_bytes_strictly_above', lambda a, b: a <= b, 'free_ram_limit'),
        ('free_disk', 'free_disk_bytes_strictly_above', lambda a, b: a <= b, 'free_disk_limit')]:
        if comparison(sample[key], limits[limit]):
            return reason
    return None
