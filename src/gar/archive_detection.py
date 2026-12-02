# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""Search prepared image planes with bounded exploratory profiles.

EN: Positions are zero-based (x, y) pixels in the supplied plane; NumPy arrays
are indexed [y, x]. Velocities use these pixels per declared second. The caller
owns registration and mapping back to native pixels. No file, instrument clock,
WCS, catalogue or known answer is opened by these searches. A candidate needs
review; it is neither an identification nor a calibrated probability.

FR : Chercher dans un plan d'image déjà préparé, avec des limites de calcul.
Les positions (x, y) commencent à zéro ; un tableau se lit [y, x]. Les vitesses
sont en pixels de ce plan par seconde déclarée, sans qualification de l'horloge.
L'appelant assure le recalage et le retour aux pixels natifs. Les moteurs
historiques restent intacts. Une proposition doit être examinée avant conclusion.
"""
from copy import deepcopy
import math

import numpy as np
from astropy.stats import sigma_clipped_stats
from scipy import ndimage
from scipy.spatial import cKDTree
from .archive_time_coverage import temporal_seed_domain

from .nearby_moving import detect_sources as _point_detector


# FR : Paramètres expérimentaux figés, exprimés dans le plan fourni. Le plancher
# de variance stabilise un score interne ; ce n'est pas une erreur instrumentale.
# EN: Fixed experimental parameters use supplied-plane pixels. The variance floor
# stabilizes an internal score; it is not a calibrated measurement uncertainty.
_ASSOCIATION = dict(minimum_frames=3, minimum_speed_pixels_per_declared_second=.0001,
    maximum_speed_pixels_per_declared_second=.15, minimum_displacement_pixels=1.5,
    association_radius_pixels=1.5, rms_max_pixels=.75, p95_max_pixels=1.5,
    variance_floor_pixels_squared=.25**2, fixed_linear_improvement_min=25.,
    maximum_hypotheses=100000, seed_min_span_fraction=.5, refit_iterations=2,
    maximum_frames=64, maximum_detections=500)
PROFILES = {
    'point': dict(_ASSOCIATION, threshold_sigma=5., fwhm_pixels=3.,
        minimum_separation_pixels=3, margin_pixels=8, saturation_adu=65000,
        detection_metric='historical_radius_three_DAOStarFinder'),
    'diffuse': dict(_ASSOCIATION, threshold_sigma=5., smoothing_sigma_pixels=3.,
        minimum_separation_pixels=9, centroid_radius_pixels=7,
        minimum_moment_sigma_pixels=1.8, maximum_moment_axis_ratio=4.,
        margin_pixels=12, saturation_adu=65000,
        detection_metric='five_sigma_of_smoothed_plane_not_same_point_statistic'),
}
STREAK_PARAMETERS = dict(threshold_sigma=5., smoothing_sigma_pixels=.7,
    minimum_component_pixels=10, minimum_length_pixels=12., minimum_axis_ratio=5.,
    margin_pixels=8, saturation_adu=65000, maximum_components=5000)
STACK_PARAMETERS = dict(threshold_sigma=5., maximum_frames=64, maximum_velocities=81,
    maximum_pixel_evaluations=100000000, maximum_speed_pixels_per_declared_second=.15,
    minimum_frames=3, interpolation_order=1, minimum_weight_per_frame=.99,
    minimum_total_support_fraction=.75)


class SearchLimitError(ValueError):
    """Report an incomplete search; never translate this into zero detections.

    FR : Un plafond de calcul conserve un état incomplet et sa raison. Il ne
    permet pas de conclure qu'aucun mobile n'est présent.
    """

    def __init__(self, message, **details):
        super().__init__(message)
        self.details = dict(search_complete=False, **details)


def _profile(name):
    """Select the fixed configuration; callers must not tune the returned mapping.

    FR : Choisir le profil figé. Les rapports en reçoivent une copie indépendante.
    """
    if not isinstance(name, str) or name not in PROFILES:
        raise ValueError('Choisir le profil point ou diffuse.')
    return PROFILES[name]


def _plane(image):
    """Validate a numeric plane and mark nonfinite or saturated samples.

    FR : Contrôler la forme et produire un masque. Un pixel masqué ne participe
    pas à l'estimation du fond ; la marge de bord est appliquée plus loin.
    """
    try:
        plane = np.asarray(image, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError('Un plan numérique 2D est requis.') from exc
    if plane.ndim != 2 or min(plane.shape) < 32:
        raise ValueError('Un plan 2D d’au moins 32 pixels par côté est requis.')
    invalid = ~np.isfinite(plane) | (plane >= 65000)
    if np.count_nonzero(~invalid) < plane.size//2:
        raise ValueError('Au moins la moitié du plan doit être finie et non saturée.')
    return plane, invalid


def _background(plane, invalid):
    """Estimate background and noise by clipping outlying unmasked samples.

    FR : Écarter les valeurs extrêmes pour estimer le fond et le bruit du plan.
    Le bruit estimé reste une statistique interne, sans calibration photométrique.
    """
    _, background, noise = sigma_clipped_stats(plane, mask=invalid, sigma=3, maxiters=5)
    if not np.isfinite(background) or not np.isfinite(noise) or noise <= 0:
        raise ValueError('Bruit positif non mesurable dans le plan fourni.')
    return float(background), float(noise)


def _smoothed(plane, invalid, sigma):
    """Smooth residuals with a validity weight; return raw and filtered statistics.

    FR : Lisser l'image après retrait du fond. Lisser aussi le masque de validité
    évite de traiter les zones manquantes comme un fond mesuré. ``sigma`` est
    la largeur du lissage en pixels du plan fourni.
    """
    background, raw_noise = _background(plane, invalid)
    residual = np.where(invalid, 0., plane-background)
    weights = ndimage.gaussian_filter((~invalid).astype(float), sigma, mode='constant')
    filtered = ndimage.gaussian_filter(residual, sigma, mode='constant')
    filtered = np.divide(filtered, weights, out=np.zeros_like(filtered), where=weights > 0)
    # FR : Les voisins invalides et le bord diminuent le poids disponible.
    # EN: Missing neighbours and image edges reduce the available filter weight.
    bad = weights < .99
    _, filtered_background, noise = sigma_clipped_stats(filtered, mask=bad, sigma=3, maxiters=5)
    if not np.isfinite(noise) or noise <= 0:
        raise ValueError('Bruit positif non mesurable après lissage.')
    return residual, filtered-float(filtered_background), bad, dict(
        background=background, raw_noise_sigma=raw_noise, filtered_noise_sigma=float(noise))


def detect_features(image, profile='point'):
    """Return ``(xy, diagnostics)`` for point or diffuse positive features.

    Diffuse filtering has its own noise statistic: its 5-sigma threshold is not
    statistically equivalent to the unchanged DAO point detector's threshold.
    Raw-plane moments are a morphology screen, not a physical comet classifier.

    FR : Renvoyer les centres (x, y) et les diagnostics. Le profil ponctuel
    réutilise le détecteur historique à voisinage réduit. Le profil diffus
    cherche sur le plan lissé, puis mesure la forme sur les résidus non lissés.
    Ses centres ne prouvent pas la présence d'une comète. L'entrée reste intacte.
    """
    parameters = _profile(profile)
    plane, invalid = _plane(image)
    if profile == 'point':
        try:
            xy, stats = _point_detector(plane)
        except ValueError as exc:
            if '500' in str(exc):
                raise SearchLimitError(str(exc), stage='point_detection', maximum_detections=500) from exc
            raise
        return xy, dict(stats, profile=profile, search_complete=True,
            parameters=deepcopy(parameters), coordinate_system='supplied_plane_zero_based_pixels')
    residual, filtered, bad, stats = _smoothed(plane, invalid, parameters['smoothing_sigma_pixels'])
    margin = parameters['margin_pixels']
    bad = bad.copy()
    bad[:margin, :] = True; bad[-margin:, :] = True
    bad[:, :margin] = True; bad[:, -margin:] = True
    separation = parameters['minimum_separation_pixels']
    maxima = ((filtered == ndimage.maximum_filter(filtered, size=2*separation+1))
              & (filtered > 5*stats['filtered_noise_sigma']) & ~bad)
    # FR : Regrouper les cases voisines d'un même maximum avant le plafond.
    # EN: Group adjacent maximum pixels before enforcing the catalogue limit.
    labels, count = ndimage.label(maxima)
    if count > parameters['maximum_detections']:
        raise SearchLimitError('Plus de 500 maxima diffus : recherche incomplète, sans troncature.',
            stage='diffuse_detection', observed_maxima=int(count), maximum_detections=500)
    selected, moments, rejected = [], [], 0
    radius = parameters['centroid_radius_pixels']
    for label_id, region_slice in enumerate(ndimage.find_objects(labels), 1):
        if region_slice is None:
            continue
        yy, xx = np.nonzero(labels[region_slice] == label_id)
        yy += region_slice[0].start
        xx += region_slice[1].start
        best = np.argmax(filtered[yy, xx])
        y, x = int(yy[best]), int(xx[best])
        region = residual[y-radius:y+radius+1, x-radius:x+radius+1]
        valid = ~invalid[y-radius:y+radius+1, x-radius:x+radius+1]
        if not valid.all():
            rejected += 1
            continue
        # FR : Les résidus positifs pondèrent le centre et les largeurs de forme.
        # EN: Positive residuals weight the centroid and morphology widths.
        weights = np.maximum(region, 0.)
        total = float(weights.sum())
        if total <= 0:
            rejected += 1
            continue
        gy, gx = np.indices(region.shape, dtype=float)
        gx += x-radius; gy += y-radius
        center = np.array([(gx*weights).sum(), (gy*weights).sum()])/total
        dx, dy = gx-center[0], gy-center[1]
        covariance = np.array([[(weights*dx*dx).sum(), (weights*dx*dy).sum()],
                               [(weights*dx*dy).sum(), (weights*dy*dy).sum()]])/total
        widths = np.sqrt(np.maximum(np.linalg.eigvalsh(covariance), 0.))
        ratio = float(widths[1]/max(widths[0], 1e-12))
        if (widths[0] < parameters['minimum_moment_sigma_pixels']
                or ratio > parameters['maximum_moment_axis_ratio']):
            rejected += 1
            continue
        selected.append(center)
        moments.append(dict(moment_sigma_pixels=widths.tolist(), moment_axis_ratio=ratio,
            smoothed_peak_over_noise=float(filtered[y, x]/stats['filtered_noise_sigma'])))
    xy = np.asarray(selected, dtype=float).reshape(-1, 2)
    return xy, dict(stats, profile=profile, selected=len(xy), raw_maxima=int(count),
        morphology_rejected=rejected, moments=moments, search_complete=True,
        parameters=deepcopy(parameters), coordinate_system='supplied_plane_zero_based_pixels')


def _times(times, count, minimum=3):
    """Validate ordered declared seconds and move the origin to the first frame.

    FR : Travailler sur des écarts de temps. Changer l'origine numérique ne
    corrige ni le fuseau, ni la convention début/milieu/fin d'une exposition.
    """
    values = np.asarray(times, dtype=float)
    if (values.shape != (count,) or not minimum <= count <= 64
            or not np.isfinite(values).all() or np.any(np.diff(values) <= 0)):
        raise ValueError(f'{minimum} à 64 temps déclarés finis, strictement croissants, sont requis.')
    return values-values[0]


def _fit(points, times):
    """Fit x and y with a constant velocity and return Euclidean residuals.

    FR : Ajuster séparément x et y par moindres carrés, depuis le premier temps
    fourni. Les résidus sont en pixels de ce repère, pas en secondes d'arc.
    """
    epoch = float(times[0])
    design = np.column_stack([np.ones(len(times)), times-epoch])
    coefficients = np.linalg.lstsq(design, points, rcond=None)[0]
    residual = np.linalg.norm(points-design@coefficients, axis=1)
    return epoch, coefficients, residual


def associate_tracks(detections, times, profile='point'):
    """Associate catalogues with no truth and no prior stationary-star removal.

    All seeded hypotheses in the declared domain are counted. Resource refusal
    is an explicit error rather than a truncated successful empty catalogue.
    This is a constant-velocity, three-or-more-pose exploratory profile.

    FR : Associer les catalogues sans réponses connues ou retrait préalable des
    étoiles fixes. Les paramètres et l'amorçage restent figés. Le diagnostic
    temporel final décrit les paires permises ; il n'élargit pas la recherche.
    Un déplacement est recherché sur au moins trois poses, mais une paire
    d'amorçage doit aussi couvrir la moitié de la fenêtre totale. Trois poses
    rapprochées peuvent donc rester hors de ce domaine, même avec un mouvement.

    EN: The seed-span restriction is additional to the minimum frame count.
    Temporally allowed frame pairs do not count geometric hypotheses or establish
    detection sensitivity. Input catalogues and times are not modified.
    """
    p = _profile(profile)
    times = _times(times, len(detections), p['minimum_frames'])
    cats = [np.asarray(points, dtype=float) for points in detections]
    if any(c.ndim != 2 or c.shape[1] != 2 or not np.isfinite(c).all() for c in cats):
        raise ValueError('Chaque catalogue doit contenir des positions finies à deux coordonnées.')
    if any(len(c) > p['maximum_detections'] for c in cats):
        raise SearchLimitError('Plus de 500 positions dans une pose : association incomplète.',
            stage='association', detections_per_frame=[len(c) for c in cats], maximum_detections=500)
    trees = [cKDTree(c) if len(c) else None for c in cats]
    hypotheses, candidates = 0, {}
    minimum, maximum = (p['minimum_speed_pixels_per_declared_second'],
                        p['maximum_speed_pixels_per_declared_second'])

    def associate(epoch, offset, velocity):
        """Choose at most one nearest measured position in each frame.

        FR : Le rayon borne le rapprochement à la trajectoire prédite. Un point
        proche n'est pas automatiquement attribué à un objet réel identifié.
        """
        rows = []
        for frame, tree in enumerate(trees):
            if tree is not None:
                distance, index = tree.query(offset+(times[frame]-epoch)*velocity)
                if distance <= p['association_radius_pixels']:
                    rows.append((frame, int(index)))
        return rows

    # FR : Amorcer seulement avec une séparation temporelle suffisante. Un arbre
    # spatial évite de comparer toutes les paires de points au-delà de la vitesse.
    # EN: Seed only across the fixed time span. A spatial tree limits point pairs
    # to the radius allowed by the maximum speed and the declared time interval.
    for a in range(len(cats)-1):
        for b in range(a+1, len(cats)):
            delta = times[b]-times[a]
            if delta < p['seed_min_span_fraction']*times[-1] or trees[b] is None:
                continue
            for position in cats[a]:
                for j in sorted(trees[b].query_ball_point(position, maximum*delta)):
                    velocity = (cats[b][j]-position)/delta
                    if not minimum <= np.linalg.norm(velocity) <= maximum:
                        continue
                    # FR : Compter les essais géométriques avant leurs ajustements.
                    # EN: Count geometric hypotheses before fitting and selection.
                    hypotheses += 1
                    if hypotheses > p['maximum_hypotheses']:
                        raise SearchLimitError('Plus de 100000 hypothèses : association incomplète.',
                            stage='association', hypotheses=hypotheses,
                            maximum_hypotheses=p['maximum_hypotheses'])
                    # FR : Réassocier après chaque ajustement sans consulter de
                    # réponses connues ni changer les règles pour un cas manqué.
                    # EN: Reassociate after each fit without using known answers
                    # or adapting the rules to a missed example.
                    rows = associate(times[a], position, velocity)
                    for _ in range(p['refit_iterations']):
                        if len(rows) < p['minimum_frames']:
                            break
                        xy = np.array([cats[k][m] for k, m in rows])
                        t = np.array([times[k] for k, _ in rows])
                        epoch, coefficients, _ = _fit(xy, t)
                        rows = associate(epoch, coefficients[0], coefficients[1])
                    if len(rows) < p['minimum_frames']:
                        continue
                    xy = np.array([cats[k][m] for k, m in rows])
                    t = np.array([times[k] for k, _ in rows])
                    epoch, coefficients, residual = _fit(xy, t)
                    span = float(t[-1]-t[0]); speed = float(np.linalg.norm(coefficients[1]))
                    linear_sse = float(np.sum(residual**2))
                    fixed_sse = float(np.sum((xy-xy.mean(axis=0))**2))
                    # FR : Comparer au modèle fixe ; deux coordonnées par pose
                    # donnent 2*n mesures et quatre coefficients linéaires.
                    # EN: Compare with a fixed model. Two coordinates per frame
                    # give 2*n observations and four fitted linear coefficients.
                    variance = max(p['variance_floor_pixels_squared'], linear_sse/(2*len(rows)-4))
                    improvement = (fixed_sse-linear_sse)/variance
                    rms = float(np.sqrt(np.mean(residual**2)))
                    p95 = float(np.percentile(residual, 95))
                    if (not minimum <= speed <= maximum or span*speed < p['minimum_displacement_pixels']
                            or rms > p['rms_max_pixels'] or p95 > p['p95_max_pixels']
                            or improvement < p['fixed_linear_improvement_min']):
                        continue
                    candidates[tuple(rows)] = dict(profile=profile, epoch_relative_declared_seconds=epoch,
                        position_at_epoch_pixels=coefficients[0].tolist(),
                        velocity_pixels_per_declared_second=coefficients[1].tolist(),
                        rms_pixels=rms, p95_pixels=p95, span_declared_seconds=span,
                        displacement_pixels=span*speed, fixed_linear_improvement=improvement,
                        variance_used_pixels_squared=variance,
                        review_status='unreviewed_not_a_discovery',
                        coordinate_system='supplied_plane_zero_based_pixels',
                        points=[dict(frame_index=k, detection_index=m,
                            x=float(cats[k][m, 0]), y=float(cats[k][m, 1])) for k, m in rows])
    # FR : Départager les propositions partageant au moins trois détections.
    # Ce regroupement déterministe ne compte pas des objets identifiés distincts.
    # EN: Resolve proposals sharing at least three detections deterministically;
    # the result is not a count of independently identified physical objects.
    chosen, identities = [], []
    for key, candidate in sorted(candidates.items(), key=lambda item:
            (-len(item[0]), item[1]['rms_pixels'], item[0])):
        used = set(key)
        if any(len(used & previous) >= 3 for previous in identities):
            continue
        candidate['candidate_id'] = len(chosen)+1
        chosen.append(candidate); identities.append(used)
    # FR : « complet » porte sur les hypothèses configurées, pas tous les mobiles.
    # EN: "complete" covers configured hypotheses, not every moving object.
    return chosen, dict(search_complete=True, profile=profile, hypotheses=hypotheses,
        candidate_count=len(chosen), detections_per_frame=[len(c) for c in cats],
        span_declared_seconds=float(times[-1]), parameters=deepcopy(p),
        temporal_seed_domain=temporal_seed_domain(times.tolist(),[len(c) for c in cats],
            seed_min_span_fraction=p['seed_min_span_fraction'],minimum_frames=p['minimum_frames']),
        uncertainty='internal_residual_not_absolute_astrometry_or_clock_qualification')


def detect_streaks(image):
    """Return positive elongated components; a segment is not a satellite ID.

    FR : Mesurer des composantes connexes allongées. Les extrémités et longueurs
    utilisent les pixels du plan fourni. Une trace faible, fragmentée ou courbe
    peut échapper à ce profil ; un segment peut aussi être un artefact ou un avion.
    """
    plane, invalid = _plane(image)
    p = STREAK_PARAMETERS
    _, filtered, bad, stats = _smoothed(plane, invalid, p['smoothing_sigma_pixels'])
    margin = p['margin_pixels']
    bad = bad.copy()
    bad[:margin, :] = True; bad[-margin:, :] = True
    bad[:, :margin] = True; bad[:, -margin:] = True
    labels, count = ndimage.label((filtered > 5*stats['filtered_noise_sigma']) & ~bad,
                                  structure=np.ones((3, 3)))
    if count > p['maximum_components']:
        raise SearchLimitError('Trop de composantes : recherche de traînées incomplète.',
            stage='streak_detection', observed_components=int(count), maximum_components=p['maximum_components'])
    candidates = []
    for label_id, region in enumerate(ndimage.find_objects(labels), 1):
        if region is None:
            continue
        yy, xx = np.nonzero(labels[region] == label_id)
        if len(xx) < p['minimum_component_pixels']:
            continue
        xy = np.column_stack([xx+region[1].start, yy+region[0].start]).astype(float)
        center = xy.mean(axis=0)
        # FR : L'axe de plus grande dispersion fournit l'orientation du segment.
        # EN: The largest spatial variance determines the segment orientation.
        eigenvalues, vectors = np.linalg.eigh((xy-center).T@(xy-center)/len(xy))
        axis = vectors[:, 1]
        if axis[0] < 0 or (axis[0] == 0 and axis[1] < 0):
            axis = -axis
        projection = (xy-center)@axis
        length = float(np.ptp(projection)+1.)
        ratio = math.sqrt(float(eigenvalues[1])/max(float(eigenvalues[0]), .25))
        if length < p['minimum_length_pixels'] or ratio < p['minimum_axis_ratio']:
            continue
        endpoints = np.stack([center+projection.min()*axis, center+projection.max()*axis])
        candidates.append(dict(candidate_id=len(candidates)+1, profile='streak',
            center_pixels=center.tolist(), endpoints_pixels=endpoints.tolist(),
            length_pixels=length, axis_ratio=ratio, component_pixels=len(xy),
            angle_degrees=float(np.degrees(np.arctan2(axis[1], axis[0]))),
            review_status='isolated_trace_unidentified',
            coordinate_system='supplied_plane_zero_based_pixels'))
    return candidates, dict(stats, search_complete=True, components=int(count),
        candidate_count=len(candidates), parameters=deepcopy(p),
        limitation='connected_positive_segments_only_not_complete_for_faint_fragmented_or_curved_trails')


def shift_stack(images, times, velocities):
    """Evaluate a supplied small velocity grid on prepared, registered planes.

    Returns peaks for review, plus the exact grid and per-grid diagnostics. Input
    planes should already have stationary/background treatment appropriate to the
    experiment. Without it fixed stars may dominate. Linear interpolation changes
    noise correlations, so SNR here is an internal statistic, not a false-alarm
    probability. Nothing in this function searches an unlimited velocity space.

    FR : Décaler les images selon chaque vitesse proposée, puis additionner.
    Les images doivent déjà partager un repère. La grille est explicite et
    bornée : un mouvement absent de cette grille n'est pas recherché en continu.
    Un pic de somme reste à examiner ; ce n'est pas une trajectoire mesurée
    séparément dans chaque pose. Les plans d'entrée ne sont pas réécrits.
    """
    p = STACK_PARAMETERS
    times = _times(times, len(images), p['minimum_frames'])
    grid = np.asarray(velocities, dtype=float)
    if (grid.ndim != 2 or grid.shape[1] != 2 or not 1 <= len(grid) <= p['maximum_velocities']
            or not np.isfinite(grid).all()
            or np.any(np.linalg.norm(grid, axis=1) > p['maximum_speed_pixels_per_declared_second'])):
        raise ValueError('Une grille de 1 à 81 vitesses finies, de norme au plus 0,15 pixel/s, est requise.')
    shape = np.shape(images[0])
    if len(shape) != 2 or min(shape) < 32 or any(np.shape(image) != shape for image in images):
        raise ValueError('Des plans 2D de même forme, au moins 32×32, sont requis.')
    # FR : Vérifier le budget avant de préparer les pixels de toutes les images.
    # EN: Check the evaluation budget before preparing all input pixel planes.
    cost = int(len(images)*len(grid)*shape[0]*shape[1])
    if cost > p['maximum_pixel_evaluations']:
        raise SearchLimitError('Grille trop coûteuse : addition décalée non lancée.',
            stage='shift_stack', pixel_evaluations=cost,
            maximum_pixel_evaluations=p['maximum_pixel_evaluations'])
    prepared = []
    for image in images:
        plane, invalid = _plane(image)
        background, _ = _background(plane, invalid)
        prepared.append((np.where(invalid, 0., plane-background), (~invalid).astype(float)))
    peaks, grid_diagnostics = [], []
    minimum_support = max(p['minimum_frames'], math.ceil(p['minimum_total_support_fraction']*len(images)))
    for velocity_index, velocity in enumerate(grid):
        total, support = np.zeros(shape), np.zeros(shape, dtype=np.int16)
        for (plane, valid), time in zip(prepared, times):
            # FR : Annuler le déplacement supposé. SciPy attend (y, x), tandis
            # que la grille de vitesses suit l'ordre (x, y).
            # EN: Undo the assumed motion; SciPy shifts use (y, x), while the
            # velocity grid uses (x, y).
            offset = (-float(velocity[1]*time), -float(velocity[0]*time))
            moved = ndimage.shift(plane, offset, order=1, mode='constant', cval=0., prefilter=False)
            weight = ndimage.shift(valid, offset, order=1, mode='constant', cval=0., prefilter=False)
            good = weight >= p['minimum_weight_per_frame']
            total += np.where(good, moved/np.maximum(weight, 1e-12), 0.)
            support += good
        # FR : Le support compte les pixels valides, pas les détections de l'objet.
        # La normalisation ne transforme pas le score en probabilité calibrée.
        # EN: Support counts valid input pixels, not object detections. This
        # normalization does not turn the score into a calibrated probability.
        eligible = support >= minimum_support
        stack = np.divide(total, np.sqrt(np.maximum(support, 1)), out=np.zeros(shape), where=eligible)
        stack[~eligible] = np.nan
        try:
            xy, stats = detect_features(stack, 'point')
        except SearchLimitError:
            raise
        except ValueError as exc:
            grid_diagnostics.append(dict(velocity_index=velocity_index, status='unavailable', reason=str(exc),
                eligible_pixels=int(eligible.sum())))
            continue
        grid_diagnostics.append(dict(velocity_index=velocity_index, status='complete', selected=len(xy),
            eligible_pixels=int(eligible.sum()), detector=stats))
        for position in xy:
            peaks.append(dict(candidate_id=len(peaks)+1, profile='shift_stack',
                position_at_epoch_pixels=position.tolist(), velocity_index=velocity_index,
                velocity_pixels_per_declared_second=velocity.tolist(),
                epoch_relative_declared_seconds=0., minimum_frame_support=minimum_support,
                review_status='stack_peak_to_review_not_individual_track',
                coordinate_system='supplied_plane_zero_based_pixels'))
    # FR : Chaque vitesse garde son état. Des pics sur plusieurs vitesses peuvent
    # désigner le même signal ; ce sont des occurrences, pas autant d'objets.
    # EN: Keep each grid velocity's status. Peaks at different velocities may
    # refer to the same signal; occurrences are not distinct physical objects.
    return peaks, dict(search_complete=all(d['status'] == 'complete' for d in grid_diagnostics),
        grid_pixels_per_declared_second=grid.tolist(), grid_diagnostics=grid_diagnostics,
        pixel_evaluations=cost, minimum_frame_support=minimum_support,
        candidate_occurrences=len(peaks), parameters=deepcopy(p),
        limitation='internal_correlated_noise_statistic_explicit_grid_only_no_catalogue_identification')
