# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Profil lumineux guidé, géométrie réservée et déplacements exploratoires.

Les coordonnées sont natives, à base zéro, même après moyenne de blocs 2×2.
Une gaussienne décrit une forme ; son centre n'est pas un noyau physique validé.
EN: Guided light-profile fitting, held-out geometry and exploratory displacements.
Coordinates remain native and zero-based after 2×2 averaging. A Gaussian models
a shape; its fitted centre is not a validated physical nucleus. No file IO here.
"""
from datetime import datetime
import hashlib
import math
from pathlib import Path
import sys

import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.registration import rigid_fit


PARAMETERS = dict(saturation_adu=65000, binning=2, search_radius_pixels=160,
    seed_smoothing_native_pixels=4, primary_radius_pixels=32,
    sensitivity_radii_pixels=[24, 48], background_inner_pixels=80,
    background_outer_pixels=120, minimum_background_samples=500,
    minimum_profile_samples=100, minimum_valid_coverage=.5,
    centre_bound_native_pixels=16, minimum_sigma_native_pixels=1,
    maximum_sigma_native_pixels=32, initial_sigma_native_pixels=8,
    maximum_absolute_correlation=.95, maximum_evaluations=3000,
    tolerance=1e-8, maximum_normalised_condition=1e8,
    minimum_amplitude_to_noise=5, maximum_reduced_quadratic_residual=5,
    maximum_sensitivity_native_pixels=2, minimum_triangle_height_pixels=20,
    maximum_training_rms_pixels=1.5, maximum_control_residual_pixels=1.5,
    minimum_trend_epochs=4)


def _finite_number(value):
    """FR : Exclure booléens et non-finis. EN: Exclude booleans and nonfinite values."""
    return type(value) in (int, float) and math.isfinite(value)


def validate_region(region):
    """FR : Région déclarée, jamais une mesure ; rayon expérimental fixé.
    EN: Validate a declared region, never a measurement; keep the fixed radius.
    """
    if (not isinstance(region, dict) or set(region) != {'x', 'y', 'search_radius_pixels'}
            or not all(_finite_number(v) for v in region.values())
            or min(region['x'], region['y']) < 0
            or region['search_radius_pixels'] != PARAMETERS['search_radius_pixels']):
        raise ValueError('Région native finie de rayon 160 requise. / A finite native region with radius 160 is required.')
    return dict(region)


def _blocks(image, origin=(0, 0)):
    """FR : Moyenne ADU de quatre pixels ; exclure tout bloc contaminé.
    Le masque ne remplace pas un pixel saturé par zéro dans l'ajustement.
    EN: Average four ADU values; exclude a whole contaminated block. Never
    interpret a zero substituted during reduction as an admissible observation.
    """
    oy, ox = origin
    h, w = (image.shape[0]-oy)//2, (image.shape[1]-ox)//2
    native = image[oy:oy+2*h, ox:ox+2*w]
    valid_native = np.isfinite(native) & (native < PARAMETERS['saturation_adu'])
    valid = valid_native.reshape(h, 2, w, 2).all(axis=(1, 3))
    values = np.where(valid_native, native, 0).reshape(h, 2, w, 2).mean(axis=(1, 3))
    yy, xx = np.indices((h, w), dtype=float)
    return values, valid, 2*xx+.5+ox, 2*yy+.5+oy


def _seed(image, region):
    """FR : Point de départ déterministe après lissage normalisé du masque.
    EN: Obtain a deterministic seed with mask-normalised smoothing. This maximum
    is only an optimiser starting point, not a centroid or a source identity.
    """
    values, valid, xx, yy = _blocks(image)
    search = np.hypot(xx-region['x'], yy-region['y']) <= region['search_radius_pixels']
    if not np.any(valid & search):
        raise ValueError('Aucun bloc valide dans la région. / No valid block in the region.')
    level = float(np.median(values[valid & search]))
    sigma = PARAMETERS['seed_smoothing_native_pixels']/2
    denominator = gaussian_filter(valid.astype(float), sigma=sigma)
    numerator = gaussian_filter(np.where(valid, values-level, 0), sigma=sigma)
    smoothed = np.divide(numerator, denominator, out=np.full_like(numerator, -np.inf), where=denominator >= .25)
    available = search & (denominator >= .25)
    smoothed[~available] = -np.inf
    if not np.isfinite(smoothed).any():
        raise ValueError('Lissage indisponible. / Smoothed seed unavailable.')
    # FR : argmax choisit le premier indice de ligne en cas d'égalité.
    # EN: Row-major argmax supplies deterministic tie handling.
    iy, ix = np.unravel_index(int(np.argmax(smoothed)), smoothed.shape)
    return np.array([xx[iy, ix], yy[iy, ix]], dtype=float)


def _background(values, valid, xx, yy, seed, mode):
    """FR : Fond dans l'anneau fixé, sans rechercher un anneau favorable.
    EN: Estimate background in the fixed annulus, without favourable reselection.
    The robust residual MAD is a background-noise proxy, not a photon-noise model.
    """
    radius = np.hypot(xx-seed[0], yy-seed[1])
    use = valid & (radius >= 80) & (radius <= 120)
    count = int(use.sum())
    if count < PARAMETERS['minimum_background_samples']:
        raise ValueError('Fond insuffisamment échantillonné. / Too few background samples.')
    scale = float(PARAMETERS['background_outer_pixels'])
    design = np.column_stack([np.ones(count), (xx[use]-seed[0])/scale, (yy[use]-seed[1])/scale])
    observed = values[use]
    if mode == 'plane':
        coefficients, _, rank, _ = np.linalg.lstsq(design, observed, rcond=None)
        if rank != 3:
            raise ValueError('Fond plan dégénéré. / Degenerate background plane.')
    elif mode == 'median':
        coefficients = np.array([np.median(observed), 0., 0.])
    else:
        raise ValueError('Fond inconnu. / Unknown background mode.')
    residual = observed-design@coefficients
    noise = float(1.4826*np.median(np.abs(residual-np.median(residual))))
    if not np.isfinite(noise) or noise <= 0:
        raise ValueError('Bruit de fond non mesurable. / Background noise is not measurable.')
    plane = coefficients[0]+coefficients[1]*(xx-seed[0])/scale+coefficients[2]*(yy-seed[1])/scale
    return plane, dict(mode=mode, samples=count, coefficients_scaled=coefficients.tolist(),
        coordinate_scale_native_pixels=scale, residual_mad_adu=noise,
        photon_noise_modelled=False, tail_contamination_excluded=False)


def _gaussian(parameters, x, y):
    """FR : Covariance elliptique via deux largeurs et une corrélation.
    EN: Use two widths and correlation; avoid the undefined angle of a circle.
    Parameters are amplitude, native x/y, log sigma_x/y and rho.
    """
    amplitude, cx, cy, lx, ly, rho = parameters
    dx, dy = (x-cx)/np.exp(lx), (y-cy)/np.exp(ly)
    return amplitude*np.exp(-.5*(dx*dx-2*rho*dx*dy+dy*dy)/(1-rho*rho))


def _fit_case(image, seed, radius, origin, background):
    """FR : Ajuster un cas et conserver aussi toute raison de refus.
    EN: Fit one predeclared case and retain every refusal. Formal covariance is
    conditional on this Gaussian, background and independent constant-noise model.
    """
    result = dict(radius_native_pixels=radius, block_origin_yx=list(origin), background_mode=background,
        status='refused', centre_native_pixels=None, formal_centre_covariance_pixels2=None,
        refusal_reasons=[], optimiser_converged=False, physical_nucleus_measured=False)
    try:
        values, valid, xx, yy = _blocks(image, origin)
        distance = np.hypot(xx-seed[0], yy-seed[1])
        footprint = distance <= radius
        # FR : Le dénominateur est le disque théorique, même près d'un bord.
        # EN: Count the theoretical disk, including samples beyond image edges.
        oy, ox = origin
        native_axis = lambda centre, offset: 2*np.arange(
            math.floor((centre-radius-offset-.5)/2),
            math.ceil((centre+radius-offset-.5)/2)+1, dtype=float)+.5+offset
        gx, gy = np.meshgrid(native_axis(seed[0], ox)-seed[0], native_axis(seed[1], oy)-seed[1])
        nominal = max(int(np.count_nonzero(gx*gx+gy*gy <= radius*radius)), 1)
        use = footprint & valid
        samples = int(use.sum())
        coverage = min(samples/nominal, 1.)
        result.update(samples=samples, valid_coverage=coverage,
            excluded_samples=int(np.count_nonzero(footprint & ~valid)),
            full_profile_support=bool(seed[0]-radius >= 0 and seed[1]-radius >= 0
                and seed[0]+radius < image.shape[1] and seed[1]+radius < image.shape[0]))
        if samples < 100 or coverage < .5:
            raise ValueError('Échantillons de profil insuffisants. / Too few valid profile samples.')
        plane, background_stats = _background(values, valid, xx, yy, seed, background)
        result['background'] = background_stats
        data = values[use]-plane[use]
        noise = background_stats['residual_mad_adu']
        amplitude = max(float(np.max(data)), noise)
        start = np.array([amplitude, seed[0], seed[1], math.log(8), math.log(8), 0.])
        lower = [0, seed[0]-16, seed[1]-16, math.log(1), math.log(1), -.95]
        upper = [np.inf, seed[0]+16, seed[1]+16, math.log(32), math.log(32), .95]
        fit = least_squares(lambda p: (_gaussian(p, xx[use], yy[use])-data)/noise,
            start, bounds=(lower, upper), method='trf', loss='linear', x_scale='jac',
            ftol=1e-8, xtol=1e-8, gtol=1e-8, max_nfev=3000)
        parameters = np.asarray(fit.x, dtype=float)
        dof = samples-len(parameters)
        chi = float(np.sum(np.square(fit.fun))/dof) if dof > 0 else None
        jac = np.asarray(fit.jac, dtype=float)
        column_norms = np.linalg.norm(jac, axis=0)
        normalised = np.divide(jac, column_norms, out=np.zeros_like(jac), where=column_norms > 0)
        _, singular, right = np.linalg.svd(normalised, full_matrices=False)
        rank = int(np.count_nonzero(singular > singular[0]*1e-12)) if len(singular) else 0
        condition = float(singular[0]/singular[-1]) if len(singular) and singular[-1] > 0 else None
        centre_covariance = None
        if rank == 6 and chi is not None and np.isfinite(chi):
            # FR : Inverser après normalisation évite de perdre l'amplitude
            # à cause d'unités très différentes entre ADU et pixels.
            # EN: Undo column scaling after inversion; differing ADU/pixel
            # units must not silently remove the amplitude direction.
            normalised_covariance = (right.T/np.square(singular))@right
            covariance = normalised_covariance/np.outer(column_norms, column_norms)*chi
            candidate = covariance[1:3, 1:3]
            if np.isfinite(candidate).all() and np.linalg.eigvalsh(candidate).min() >= -1e-10:
                centre_covariance = candidate.tolist()
        result.update(centre_native_pixels=parameters[1:3].tolist(),
            formal_centre_covariance_pixels2=centre_covariance,
            amplitude_adu=float(parameters[0]), sigma_native_pixels=np.exp(parameters[3:5]).tolist(),
            correlation=float(parameters[5]), amplitude_to_background_noise=float(parameters[0]/noise),
            reduced_quadratic_residual=chi, normalised_jacobian_condition=condition,
            jacobian_rank=rank, optimiser_converged=bool(fit.success),
            optimiser_evaluations=int(fit.nfev), active_bounds=np.asarray(fit.active_mask).tolist())
        reasons = result['refusal_reasons']
        if not fit.success:
            reasons.append('optimiser_not_converged')
        if np.any(fit.active_mask):
            reasons.append('active_parameter_bound')
        if rank != 6 or centre_covariance is None:
            reasons.append('insufficient_jacobian_rank_or_covariance')
        if condition is None or condition > 1e8:
            reasons.append('ill_conditioned_normalised_jacobian')
        if parameters[0]/noise < 5:
            reasons.append('amplitude_to_background_noise_below_5')
        if chi is None or not np.isfinite(chi) or chi > 5:
            reasons.append('reduced_quadratic_residual_above_5')
        result['status'] = 'accepted' if not reasons else 'refused'
    except (ValueError, TypeError, RuntimeError, FloatingPointError, np.linalg.LinAlgError) as exc:
        result['refusal_reasons'].append(str(exc))
    return result


def fit_profile(image, region):
    """FR : Appliquer les sept cas fixes, sans choisir le cas favorable.
    EN: Apply all seven fixed cases without favourable selection. Input is never
    mutated; rejected numerical fits remain visible but cannot authorise motion.
    """
    region = validate_region(region)
    image = np.asarray(image, dtype=float)
    if image.ndim != 2 or min(image.shape) < 64:
        raise ValueError('Image 2D native requise. / A native 2D image is required.')
    if region['x'] >= image.shape[1] or region['y'] >= image.shape[0]:
        raise ValueError('Région hors image. / Region outside the image.')
    result = dict(status='refused', profile_centre_fitted=False, centre_native_pixels=None,
        formal_centre_covariance_pixels2=None, seed_native_pixels=None, cases=[],
        sensitivity_max_pixels=None, refusal_reasons=[], physical_nucleus_measured=False,
        physical_uncertainty_complete=False, clock_qualified=False, motion_validated=False)
    try:
        seed = _seed(image, region)
        result['seed_native_pixels'] = seed.tolist()
    except (ValueError, RuntimeError) as exc:
        result['refusal_reasons'].append(str(exc))
        return result
    recipe = [(32, (0, 0), 'plane'), (24, (0, 0), 'plane'), (48, (0, 0), 'plane'),
              (32, (1, 0), 'plane'), (32, (0, 1), 'plane'), (32, (1, 1), 'plane'),
              (32, (0, 0), 'median')]
    result['cases'] = [_fit_case(image, seed, radius, origin, background) for radius, origin, background in recipe]
    primary = result['cases'][0]
    result['centre_native_pixels'] = primary['centre_native_pixels']
    result['formal_centre_covariance_pixels2'] = primary['formal_centre_covariance_pixels2']
    result['profile_centre_fitted'] = primary['optimiser_converged']
    for index, case in enumerate(result['cases']):
        if case['status'] != 'accepted':
            result['refusal_reasons'].append('case_'+str(index)+'_refused')
    centres = [c['centre_native_pixels'] for c in result['cases']]
    if all(c is not None for c in centres):
        spread = float(np.linalg.norm(np.asarray(centres)-centres[0], axis=1).max())
        result['sensitivity_max_pixels'] = spread
        if spread >= 2:
            result['refusal_reasons'].append('sensitivity_disagreement_at_least_2_native_pixels')
    result['status'] = 'accepted' if not result['refusal_reasons'] else 'refused'
    return result


def _points(value):
    """FR : Tableau fini, sans interpréter de réponses. EN: Finite points, never truth labels."""
    raw = np.asarray(value)
    if raw.dtype.kind not in 'ifu':
        raise ValueError('Coordonnées numériques requises. / Numeric point coordinates are required.')
    points = np.asarray(raw, dtype=float)
    if points.ndim != 2 or points.shape[1] != 2 or not np.isfinite(points).all():
        raise ValueError('Catalogue fini Nx2 requis. / A finite Nx2 catalogue is required.')
    return points


def _indices(training, controls, length):
    """FR : Cinq identifiants distincts, fixés avant ajustement.
    EN: Check five distinct identifiers declared before any fit.
    """
    if (not isinstance(training, (list, tuple)) or not isinstance(controls, (list, tuple))
            or len(training) != 3 or len(controls) != 2
            or any(type(i) is not int or i < 0 or i >= length for i in (*training, *controls))
            or len(set((*training, *controls))) != 5):
        raise ValueError('Trois F et deux C distincts requis. / Three distinct F and two C identifiers are required.')
    return np.asarray(training), np.asarray(controls)


def _geometry(triangle, point=None):
    """FR : Hauteur minimale et extrapolation, distinctes des résidus.
    EN: Describe minimum altitude and extrapolation separately from residuals.
    """
    edges = np.linalg.norm(triangle-np.roll(triangle, 1, axis=0), axis=1)
    cross = float(np.linalg.det(np.stack([triangle[1]-triangle[0], triangle[2]-triangle[0]])))
    height = abs(cross)/float(edges.max()) if edges.max() else 0.
    inside = None
    if point is not None and abs(cross) > 1e-12:
        uv = np.linalg.solve(np.column_stack([triangle[1]-triangle[0], triangle[2]-triangle[0]]), np.asarray(point)-triangle[0])
        inside = bool(uv.min() >= -1e-10 and uv.sum() <= 1+1e-10)
    return dict(minimum_height_pixels=height, centre_inside_triangle=inside,
        centre_distance_to_training_barycentre_pixels=None if point is None else float(np.linalg.norm(np.asarray(point)-triangle.mean(axis=0))))


def fit_guided_registration(points, reference_points, training_indices, reference_training_indices,
                            control_indices, reference_control_indices, *, shape=None, centre=None):
    """FR : Trois F ajustent le repère ; deux C sont vérifiés après, jamais réajustés.
    EN: Fit only three F correspondences; inspect two C afterwards, never refit.
    These controls are held out from this fit, not a blind or independent campaign.
    """
    source, reference = _points(points), _points(reference_points)
    fit_ids, control_ids = _indices(training_indices, control_indices, len(source))
    ref_fit_ids, ref_control_ids = _indices(reference_training_indices, reference_control_indices, len(reference))
    if centre is not None and (np.asarray(centre).shape != (2,) or not np.isfinite(centre).all()):
        raise ValueError('Centre fini requis. / A finite centre is required.')
    source_triangle, target_triangle = source[fit_ids], reference[ref_fit_ids]
    result = dict(accepted=False, rotation_matrix=None, translation_pixels=None, controls=[],
        training_rms_pixels=None, refusal_reasons=[], historical_criteria_passed=False,
        historical_model_usable=False, controls_used_to_fit=False, motion_validated=False,
        independent_physical_validation=False, formal_registration_centre_covariance_pixels2=None)
    source_geometry = _geometry(source_triangle, centre)
    target_geometry = _geometry(target_triangle)
    result['source_geometry'] = source_geometry
    result['reference_geometry'] = target_geometry
    if min(source_geometry['minimum_height_pixels'], target_geometry['minimum_height_pixels']) < 20:
        result['refusal_reasons'].append('triangle_minimum_height_below_20_pixels')
        return result
    rotation, translation = rigid_fit(source_triangle, target_triangle)
    fit_residual = source_triangle@rotation.T+translation-target_triangle
    residual = source[control_ids]@rotation.T+translation-reference[ref_control_ids]
    rms = float(np.sqrt(np.mean(np.sum(fit_residual*fit_residual, axis=1))))
    result.update(rotation_matrix=rotation.tolist(), translation_pixels=translation.tolist(), training_rms_pixels=rms,
        training_indices=list(training_indices), reference_training_indices=list(reference_training_indices),
        control_indices=list(control_indices), reference_control_indices=list(reference_control_indices))
    if rms > 1.5:
        result['refusal_reasons'].append('training_rms_above_1_5_pixels')
    for i, (source_id, reference_id) in enumerate(zip(control_ids, ref_control_ids)):
        distance = float(np.linalg.norm(residual[i]))
        result['controls'].append(dict(detection_index=int(source_id), reference_index=int(reference_id),
            residual_xy_pixels=residual[i].tolist(), residual_pixels=distance, passed=bool(distance <= 1.5)))
        if distance > 1.5:
            result['refusal_reasons'].append('control_'+str(i)+'_residual_above_1_5_pixels')
    if centre is not None:
        mapped = rotation@np.asarray(centre)+translation
        result['mapped_centre_native_pixels'] = mapped.tolist()
        result['reference_geometry'] = _geometry(target_triangle, mapped)
        result['extrapolated'] = not result['reference_geometry']['centre_inside_triangle']
        # FR : Erreur formelle conditionnelle : les trois étoiles de référence
        # et leur covariance partagée ne sont pas supposées parfaitement connues.
        # EN: Conditional formal error only; shared reference-star uncertainty is
        # missing and is never represented as an absolute uncertainty budget.
        centred = source_triangle-source_triangle.mean(axis=0)
        rotated = centred@rotation.T
        jac = np.vstack([np.array([[1., 0., -p[1]], [0., 1., p[0]]]) for p in rotated])
        variance = float(np.sum(fit_residual*fit_residual)/3)
        covariance = np.linalg.pinv(jac.T@jac)*variance
        q = rotation@(np.asarray(centre)-source_triangle.mean(axis=0))
        propagation = np.array([[1., 0., -q[1]], [0., 1., q[0]]])
        result['formal_registration_centre_covariance_pixels2'] = (propagation@covariance@propagation.T).tolist()
    else:
        result['extrapolated'] = None
    result['shared_reference_star_covariance_included'] = False
    result['accepted'] = not result['refusal_reasons']
    return result


def summarise_displacements(rows):
    """FR : Déplacements du profil et tendance, jamais vitesse angulaire.
    EN: Summarise profile offsets and a trend, never angular velocity. OLS residual
    scatter excludes shared reference errors, morphology, timing and calibration.
    """
    if not isinstance(rows, list) or not rows:
        raise ValueError('Époques requises. / Epoch rows are required.')
    result = dict(per_epoch=[], trend=None, relative_profile_displacement_available=False,
        physical_nucleus_measured=False, motion_validated=False, natural_positive_validated=False,
        clock_qualified=False, astrometry_qualified=False, identities_confirmed=False,
        shared_reference_covariance_included_in_trend=False)
    reference_profile = rows[0].get('profile') or {}
    reference_registration = rows[0].get('registration') or {}
    reference_centre = reference_profile.get('centre_native_pixels') if reference_profile.get('status') == 'accepted' else None
    reference_anchor = None
    if reference_centre is not None and reference_registration.get('accepted') is True:
        reference_anchor = np.asarray(reference_registration['rotation_matrix'])@np.asarray(reference_centre)+reference_registration['translation_pixels']
    dates = [datetime.fromisoformat(str(row['declared_time']).replace('Z', '+00:00')) for row in rows]
    times = [(date-dates[0]).total_seconds() for date in dates]
    if any(not math.isfinite(t) for t in times) or any(b <= a for a, b in zip(times, times[1:])):
        raise ValueError('Dates déclarées strictement croissantes requises. / Strictly increasing declared times are required.')
    accepted_time, accepted_centres = [], []
    for index, row in enumerate(rows):
        profile, registration = row.get('profile') or {}, row.get('registration') or {}
        output = dict(epoch=row.get('epoch', index), declared_seconds_from_reference=times[index],
            status='unavailable', relative_xy_pixels=None, mapped_profile_centre_pixels=None,
            formal_displacement_covariance_pixels2=None, extrapolated=registration.get('extrapolated'), refusal_reasons=[])
        if reference_centre is None:
            output['refusal_reasons'].append('reference_profile_not_accepted')
        if reference_registration.get('accepted') is not True:
            output['refusal_reasons'].append('reference_stellar_controls_not_accepted')
        if profile.get('status') != 'accepted':
            output['refusal_reasons'].append('profile_not_accepted')
        if registration.get('accepted') is not True:
            output['refusal_reasons'].append('stellar_controls_not_accepted')
        if not output['refusal_reasons']:
            rotation = np.asarray(registration['rotation_matrix'])
            mapped = rotation@np.asarray(profile['centre_native_pixels'])+registration['translation_pixels']
            output.update(status='exploratory', mapped_profile_centre_pixels=mapped.tolist(),
                relative_xy_pixels=(np.zeros(2) if index == 0 else mapped-reference_anchor).tolist())
            covariance = profile.get('formal_centre_covariance_pixels2')
            ref_covariance = reference_profile.get('formal_centre_covariance_pixels2')
            model_covariance = registration.get('formal_registration_centre_covariance_pixels2')
            if covariance is not None and ref_covariance is not None and model_covariance is not None:
                combined = rotation@np.asarray(covariance)@rotation.T+np.asarray(ref_covariance)+np.asarray(model_covariance)
                output['formal_displacement_covariance_pixels2'] = (np.zeros((2, 2)) if index == 0 else combined).tolist()
            accepted_time.append(times[index]); accepted_centres.append(mapped)
        result['per_epoch'].append(output)
    result['relative_profile_displacement_available'] = len(accepted_time) >= 2
    if len(accepted_time) >= 4:
        time = np.asarray(accepted_time); values = np.asarray(accepted_centres)
        design = np.column_stack([np.ones(len(time)), time-time.mean()])
        parameters, _, rank, _ = np.linalg.lstsq(design, values, rcond=None)
        if rank == 2:
            residual = values-design@parameters
            variance = np.sum(residual*residual, axis=0)/(len(time)-2)
            denominator = float(np.sum(np.square(time-time.mean())))
            result['trend'] = dict(epochs=len(time), span_declared_seconds=float(time.max()-time.min()),
                slope_pixels_per_declared_second=parameters[1].tolist(),
                conditional_ols_standard_error_pixels_per_declared_second=np.sqrt(variance/denominator).tolist(),
                residual_rms_pixels=np.sqrt(np.mean(residual*residual, axis=0)).tolist(),
                shared_covariance_accounted=False, morphology_error_accounted=False,
                timing_error_accounted=False, physical_velocity_validated=False)
    return result
