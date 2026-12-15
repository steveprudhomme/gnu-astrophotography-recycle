# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Quatre centres et formes conditionnels, sans position globale.
EN: Fit four conditional centres and shapes, without a global position.

Each native parity has five free-shape variants. This separate contract does
not reproduce the historical nine-variant common-centre model. No detection,
colour assignment, centre averaging, registration or stellar identity is made.
"""
import hashlib
import importlib.util
import math
from pathlib import Path

import numpy as np
from scipy.ndimage import binary_dilation
from scipy.optimize import least_squares, lsq_linear

ROOT = Path(__file__).resolve().parents[1]
PRF_PATH = ROOT / 'examples/pixel_integrated_prf.py'
PRF_SHA256 = '10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a'
if hashlib.sha256(PRF_PATH.read_bytes()).hexdigest() != PRF_SHA256:
    raise ValueError('Adaptateur PRF différent. / Frozen PRF adapter differs.')
_spec = importlib.util.spec_from_file_location('_gar_independent_parity_prf_adapter', PRF_PATH)
prf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(prf)

PARITIES = ((0, 0), (0, 1), (1, 0), (1, 1))
VARIANTS = ('primary', 'radius_10', 'radius_14', 'dilated_mask', 'constant_background')
PROFILE_ID = 'guided_stellar_prf_by_parity_v1'
PARAMETERS = dict(
    profile_id=PROFILE_ID, window_side=49, background_annulus=[16, 24], saturation_adu=65000,
    background_minimum_per_parity=100, fit_minimum_per_parity=25,
    background_noise='max(1 ADU,1.4826*unscaled_MAD)', weights_fixed_across_variants=True,
    centre_offset_bounds_pixels=[-6., 6.], sigma_bounds_pixels=[.5, 4.], rho_bounds=[-.8, .8],
    initial_sigma_pixels=3.5, initial_rho=0., initial_centre='guide_for_every_variant',
    variants=list(VARIANTS), primary_radius_pixels=12, sensitivity_radii_pixels=[10, 14],
    mask_dilation_side=3, mask_dilation_iterations=1,
    linear_method='bvls', linear_solver='exact', linear_tolerance=1e-10,
    linear_maximum_iterations=100, nonlinear_method='trf', nonlinear_jacobian='3-point',
    nonlinear_diff_step=1e-4, nonlinear_x_scale='jac', nonlinear_loss='linear',
    nonlinear_tolerance=1e-8, nonlinear_maximum_nfev=300, residual_maximum_calls=4000,
    maximum_normalised_condition=1e8, minimum_peak_over_noise_per_parity=5.,
    maximum_weighted_rss_per_dof=5., maximum_centre_standard_error_pixels=.5,
    maximum_sensitivity_distance_pixels=.5, full_jacobian_step=1e-4,
    covariance_inflation='max(1,weighted_RSS/dof)', full_parameter_count=9,
    constant_background_full_parameter_count=7, shape_free_in_every_variant=True,
    common_centre_defined=False, intergroup_covariance_available=False,
    mathematical_acceptance_only=True, parity_order_yx=[list(p) for p in PARITIES])


def _position(position):
    """FR : Guide natif (x,y), fini, sans conversion implicite de texte.
    EN: Require a finite native (x,y) guide without implicit text conversion.
    """
    if (not isinstance(position, dict) or set(position) != {'x', 'y'} or any(
            type(v) not in (int, float) or not math.isfinite(v) for v in position.values())):
        raise ValueError('Guide natif fini requis. / Finite native guide required.')
    return np.array([position['x'], position['y']], dtype=float)


def _cutout(image, guide):
    """FR : Garder coordonnées et parités globales ; ne pas retourner l'image.
    EN: Keep global coordinates and parities, without flipping or resampling.
    Missing pixels stay missing rather than becoming artificial zero values.
    """
    raw = np.asarray(image)
    if raw.ndim != 2 or raw.dtype.kind not in 'ifu':
        raise ValueError('Image numérique 2D requise. / Numeric 2D image required.')
    if raw.size * 8 > 256 * 1024**2:
        raise ValueError('Budget de pixels dépassé. / Pixel budget exceeded.')
    if np.any(guide < -49) or guide[0] > raw.shape[1] + 49 or guide[1] > raw.shape[0] + 49:
        raise ValueError('Guide hors borne native. / Guide exceeds native coordinate bounds.')
    centre = np.floor(guide + .5).astype(int)
    xx, yy = np.meshgrid(np.arange(centre[0]-24, centre[0]+25),
                         np.arange(centre[1]-24, centre[1]+25))
    present = (xx >= 0) & (xx < raw.shape[1]) & (yy >= 0) & (yy < raw.shape[0])
    values = np.full((49, 49), np.nan, dtype=float)
    values[present] = raw[yy[present], xx[present]]
    parity = 2*(yy % 2) + xx % 2
    invalid = ~np.isfinite(values) | (values >= 65000)
    return values, xx.astype(float), yy.astype(float), parity, invalid, bool(present.all())


def _background(values, xx, yy, parity, invalid, guide, group):
    """FR : Estimer un proxy propre au groupe, fixé pour ses cinq variantes.
    EN: Estimate one group's proxy and hold it fixed across its five variants.
    A missing annulus blocks only this group, never the other three groups.
    """
    radius2 = (xx-guide[0])**2 + (yy-guide[1])**2
    selected = (radius2 >= 16**2) & (radius2 <= 24**2) & ~invalid & (parity == group)
    data = values[selected]
    if len(data) < 100:
        raise ValueError('insufficient_background_parity_' + str(group))
    median = float(np.median(data))
    mad = float(np.median(np.abs(data-median)))
    return dict(y_mod2=group//2, x_mod2=group % 2, count=len(data), median_adu=median,
                mad_adu=mad, noise_proxy_adu=max(1., 1.4826*mad))


def _full_covariance(jacobian, rss, dof):
    """FR : Covariance des neuf ou sept paramètres, remise aux unités natives.
    EN: Use the full nine- or seven-column Jacobian, not the profiled five columns.
    Inflation and uncertainty are conditional on fixed noise proxies and model.
    """
    norms = np.linalg.norm(jacobian, axis=0)
    if np.any(~np.isfinite(norms)) or np.any(norms <= 0):
        return None, 0, None
    _, singular, right = np.linalg.svd(jacobian/norms, full_matrices=False)
    threshold = np.finfo(float).eps*max(jacobian.shape)*singular[0]
    rank = int(np.count_nonzero(singular > threshold))
    condition = float(singular[0]/singular[-1]) if singular[-1] > 0 else None
    if rank != jacobian.shape[1] or condition is None or condition > 1e8 or dof <= 0:
        return None, rank, condition
    covariance = (right.T/np.square(singular)) @ right
    covariance = covariance/np.outer(norms, norms)*max(1., rss/dof)
    if not np.isfinite(covariance).all() or np.any(np.diag(covariance) <= 0):
        return None, rank, condition
    # FR : Normaliser avant le contrôle positif, car les unités diffèrent.
    # EN: Normalize before positivity testing because parameter units differ.
    deviations = np.sqrt(np.diag(covariance))
    if np.linalg.eigvalsh(covariance/np.outer(deviations, deviations)).min() <= 0:
        return None, rank, condition
    return covariance, rank, condition


def _empty_case(name, *, constant=False):
    return dict(case_id=name, status='refused', accepted=False, refusal_reasons=[],
        centre_native_pixels=None, formal_centre_covariance_pixels2=None,
        centre_max_standard_error_pixels=None, nonlinear_nfev=None, residual_calls=0,
        conditional_covariance=True, shape_fixed_to_primary=False,
        full_parameter_count=7 if constant else 9)


def _fit_case(values, xx, yy, parity, invalid, guide, background, *, group,
              name, radius=12, constant=False):
    """FR : Une forme libre par groupe et variante ; départ unique au guide.
    EN: Fit a free shape for each group/variant, always starting at the guide.
    Variable projection solves a nonnegative response at every residual call.
    No previous fitted centre or shape supplies an alternative start.
    """
    result = _empty_case(name, constant=constant)
    try:
        selected = (((xx-guide[0])**2 + (yy-guide[1])**2 <= radius*radius)
                    & ~invalid & (parity == group))
        count = int(np.count_nonzero(selected))
        result['valid_pixel_count_by_parity'] = {str(group): count}
        if count < 25:
            raise ValueError('insufficient_fit_pixels_per_parity')
        x, y, data = xx[selected], yy[selected], values[selected]
        noise, baseline = background['noise_proxy_adu'], background['median_adu']
        parameter_count = 7 if constant else 9
        dof = len(data) - parameter_count
        if dof <= 0:
            raise ValueError('nonpositive_degrees_of_freedom')
        lower = np.array([-6., -6., math.log(.5), math.log(.5), -.8])
        upper = np.array([6., 6., math.log(4.), math.log(4.), .8])
        initial = np.array([0., 0., math.log(3.5), math.log(3.5), 0.])

        def shape(theta):
            return dict(sigma_x=math.exp(theta[2]), sigma_y=math.exp(theta[3]), rho=float(theta[4]))

        def kernel(theta):
            return prf.evaluate_prf(x, y, flux=1., x_0=guide[0]+theta[0],
                                    y_0=guide[1]+theta[1], **shape(theta))

        def design(light):
            columns = [light, np.ones(len(data))]
            if not constant:
                columns += [x-guide[0], y-guide[1]]
            return np.column_stack(columns)

        latest = {}
        calls = 0

        def residual(theta):
            nonlocal calls
            if calls >= 4000:
                raise ValueError('residual_call_budget_exceeded')
            calls += 1
            result['residual_calls'] = calls
            light = kernel(theta)
            matrix = design(light)/noise
            norms = np.linalg.norm(matrix, axis=0)
            if np.any(norms <= 0) or not np.isfinite(norms).all():
                raise ValueError('zero_linear_column')
            lb = np.r_[0., np.full(matrix.shape[1]-1, -np.inf)]
            solution = lsq_linear(matrix/norms, (data-baseline)/noise, bounds=(lb, np.inf),
                method='bvls', lsq_solver='exact', tol=1e-10, max_iter=100)
            if not solution.success:
                raise ValueError('inner_linear_nonconvergence')
            coefficients = solution.x/norms
            resid = (design(light) @ coefficients + baseline-data)/noise
            latest.update(light=light, coefficients=coefficients, residual=resid,
                          linear_active=np.asarray(solution.active_mask).tolist())
            return resid

        fit = least_squares(residual, initial, bounds=(lower, upper), method='trf', jac='3-point',
            diff_step=1e-4, x_scale='jac', loss='linear', ftol=1e-8, xtol=1e-8, gtol=1e-8,
            max_nfev=300)
        residual(fit.x)
        coefficients, light = latest['coefficients'], latest['light']
        rss = float(latest['residual'] @ latest['residual'])
        # FR : Les dérivées gardent les coefficients linéaires fixes ; le rang
        # porte ensuite sur les cinq colonnes de forme/centre et 4 ou 2 autres.
        # EN: Hold linear coefficients fixed for derivatives, then check all
        # five centre/shape columns plus four or two linear parameter columns.
        derivatives = prf.centered_derivatives(x, y, step=1e-4, flux=1.,
            x_0=guide[0]+fit.x[0], y_0=guide[1]+fit.x[1], **shape(fit.x))
        matrix = design(light)
        jacobian = np.column_stack([coefficients[0]*derivatives[key] for key in prf.DERIVATIVE_PARAMETERS]
                                   + [matrix[:, i] for i in range(len(coefficients))])/noise
        covariance, rank, condition = _full_covariance(jacobian, rss, dof)
        centre_covariance = None if covariance is None else covariance[:2, :2]
        error = None if centre_covariance is None else float(np.sqrt(np.linalg.eigvalsh(centre_covariance).max()))
        peak = float(coefficients[0]*np.max(light)/noise)
        result.update(centre_native_pixels=(guide+fit.x[:2]).tolist(), shape=shape(fit.x),
            response_by_parity={str(group): float(coefficients[0])},
            coefficients=coefficients.tolist(), linear_active_bounds=latest['linear_active'],
            nonlinear_active_bounds=np.asarray(fit.active_mask).tolist(), nonlinear_nfev=int(fit.nfev),
            nonlinear_success=bool(fit.success), weighted_rss=rss, degrees_of_freedom=dof,
            weighted_rss_per_dof=rss/dof, full_jacobian_rank=rank,
            normalised_jacobian_condition=condition,
            formal_parameter_covariance=None if covariance is None else covariance.tolist(),
            formal_centre_covariance_pixels2=None if centre_covariance is None else centre_covariance.tolist(),
            centre_max_standard_error_pixels=error, peak_over_noise_by_parity={str(group): peak},
            residual_rms_adu=float(np.sqrt(np.mean((latest['residual']*noise)**2))))
        reasons = result['refusal_reasons']
        if not fit.success:
            reasons.append('outer_nonconvergence')
        if np.any(fit.active_mask):
            reasons.append('nonlinear_active_bound')
        if coefficients[0] <= 0 or latest['linear_active'][0]:
            reasons.append('zero_or_bounded_response')
        if rank != parameter_count:
            reasons.append('insufficient_full_jacobian_rank')
        if condition is None or condition > 1e8:
            reasons.append('ill_conditioned_full_jacobian')
        if covariance is None or error is None:
            reasons.append('invalid_conditional_covariance')
        elif error > .5:
            reasons.append('centre_uncertainty_exceeded')
        if peak < 5:
            reasons.append('weak_valid_pixel_peak_in_parity')
        if rss/dof > 5:
            reasons.append('weighted_residual_proxy_exceeded')
        result['accepted'] = not reasons
        result['status'] = 'accepted' if not reasons else 'refused'
    except (ValueError, RuntimeError, FloatingPointError, OverflowError, np.linalg.LinAlgError) as exc:
        result['refusal_reasons'].append(str(exc))
    return result


def fit_star(image, position):
    """FR : Retourner quatre groupes et vingt états, sans moyenne des centres.
    EN: Return four groups and twenty states, with no average centre.
    A refused primary blocks only its group's four sensitivities. Other groups
    are still examined. Formal covariances never imply intergroup independence.
    """
    guide = _position(position)
    values, xx, yy, parity, invalid, complete = _cutout(image, guide)
    output = dict(profile_id=PROFILE_ID, guide=dict(position), groups=[], status='refused',
        accepted=False, refusal_reasons=[], common_centre_defined=False,
        intergroup_covariance_available=False, stellar_identity_confirmed=False,
        physical_model_validated=False)
    for group, yx in enumerate(PARITIES):
        record = dict(group_id='parity_'+str(yx[0])+str(yx[1]), parity_yx=list(yx),
            accepted=False, status='refused', refusal_reasons=[], background_proxy=None,
            centre_native_pixels=None, formal_centre_covariance_pixels2=None,
            centre_max_standard_error_pixels=None, conditional_covariance=True, cases=[])
        try:
            if not complete:
                raise ValueError('incomplete_native_window')
            background = _background(values, xx, yy, parity, invalid, guide, group)
            record['background_proxy'] = background
            primary = _fit_case(values, xx, yy, parity, invalid, guide, background,
                                group=group, name='primary')
        except (ValueError, RuntimeError, FloatingPointError, OverflowError, np.linalg.LinAlgError) as exc:
            primary = _empty_case('primary')
            primary['refusal_reasons'].append(str(exc))
        record['cases'].append(primary)
        for key in ('centre_native_pixels', 'formal_centre_covariance_pixels2',
                    'centre_max_standard_error_pixels'):
            record[key] = primary[key]
        if not primary['accepted']:
            record['refusal_reasons'] = ['primary_refused']
            for name in VARIANTS[1:]:
                skipped = _empty_case(name, constant=name == 'constant_background')
                skipped.update(status='not_run_primary_refused', refusal_reasons=['primary_refused'])
                record['cases'].append(skipped)
        else:
            variants = [dict(name='radius_10', radius=10), dict(name='radius_14', radius=14),
                        dict(name='dilated_mask'), dict(name='constant_background', constant=True)]
            for configuration in variants:
                mask = binary_dilation(invalid, structure=np.ones((3, 3), dtype=bool), iterations=1
                                       ) if configuration['name'] == 'dilated_mask' else invalid
                result = _fit_case(values, xx, yy, parity, mask, guide, background,
                                   group=group, **configuration)
                centre = result['centre_native_pixels']
                distance = None if centre is None else float(np.linalg.norm(
                    np.asarray(centre)-primary['centre_native_pixels']))
                result['distance_from_primary_pixels'] = distance
                if distance is None or distance > .5:
                    result['refusal_reasons'].append('sensitivity_distance_exceeded_or_unavailable')
                    result.update(accepted=False, status='refused')
                record['cases'].append(result)
            record['accepted'] = all(row['accepted'] for row in record['cases'])
            record['status'] = 'accepted' if record['accepted'] else 'refused'
            record['refusal_reasons'] = [] if record['accepted'] else ['one_or_more_sensitivities_refused']
        output['groups'].append(record)
    output['accepted'] = all(group['accepted'] for group in output['groups'])
    output['status'] = 'accepted' if output['accepted'] else 'refused'
    output['refusal_reasons'] = [] if output['accepted'] else ['one_or_more_groups_refused']
    return output
