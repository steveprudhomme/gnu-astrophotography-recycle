# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Adapter la PRF officielle intégrée ; aucun centre n'est ajusté.

EN: Adapt the official pixel-integrated Gaussian PRF without fitting a centre.
The mathematical domain is positive finite covariance, not an assertion that
every supported shape has been qualified on observations or numerical fixtures.
Coordinates and widths use native pixels. Flux is an arbitrary positive unit.
"""
import math
import numbers

import numpy as np
import photutils
from photutils.psf import GaussianPRF

REQUIRED_PHOTUTILS_VERSION = '3.1.1'
MAXIMUM_ARRAY_BYTES = 256 * 1024**2
# FR : Réserve prudente pour les tableaux temporaires de la bibliothèque.
# EN: Conservative allowance for library temporaries, not measured peak RAM.
BYTES_PER_COORDINATE_ESTIMATE = 64 * 8
MAXIMUM_COORDINATES = MAXIMUM_ARRAY_BYTES // BYTES_PER_COORDINATE_ESTIMATE
DERIVATIVE_PARAMETERS = ('x_0', 'y_0', 'log_sigma_x', 'log_sigma_y', 'rho')


def check_version():
    """FR : Refuser une autre version avant le calcul.
    EN: Refuse another library version instead of silently broadening evidence.
    """
    if photutils.__version__ != REQUIRED_PHOTUTILS_VERSION:
        raise ValueError('Photutils 3.1.1 requis. / Photutils 3.1.1 is required.')


def _number(value, name):
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, numbers.Real):
        raise ValueError('Nombre réel requis / Real number required: '+name)
    value = float(value)
    if not math.isfinite(value):
        raise ValueError('Nombre fini requis / Finite number required: '+name)
    return value


def covariance_parameters(sigma_x, sigma_y, rho):
    """FR : Convertir une covariance native en axes principaux et angle.
    EN: Convert covariance to official principal-axis FWHMs and degrees.
    The circular case has an arbitrary angle but identical integrated values.
    No covariance, angle, width or negative model value is silently clipped.
    """
    sx, sy, correlation = [_number(v, n) for v, n in
        [(sigma_x, 'sigma_x'), (sigma_y, 'sigma_y'), (rho, 'rho')]]
    if sx <= 0 or sy <= 0 or abs(correlation) >= 1:
        raise ValueError('Covariance positive requise. / Positive covariance is required.')
    with np.errstate(over='ignore', under='ignore', invalid='ignore'):
        covariance = np.array([[sx*sx, correlation*sx*sy],
                               [correlation*sx*sy, sy*sy]], dtype=float)
    if not np.isfinite(covariance).all():
        raise ValueError('Covariance hors domaine numérique. / Covariance exceeds the numeric domain.')
    values, vectors = np.linalg.eigh(covariance)
    if not np.isfinite(values).all() or np.any(values <= 0):
        raise ValueError('Covariance non définie positive. / Covariance is not positive definite.')
    major = vectors[:, 1]
    theta = math.degrees(math.atan2(float(major[1]), float(major[0])))
    factor = 2 * math.sqrt(2 * math.log(2))
    return dict(x_fwhm=factor*math.sqrt(float(values[1])),
                y_fwhm=factor*math.sqrt(float(values[0])), theta_degrees=theta,
                covariance_xy=covariance.tolist())


def _coordinates(x, y):
    # FR : Contrôler les formes avant diffusion/allocation ; préserver les entrées.
    # EN: Check shapes before broadcasting/allocation; never mutate input arrays.
    def contains_boolean(value):
        if isinstance(value, (bool, np.bool_)):
            return True
        if isinstance(value, (list, tuple)):
            return any(contains_boolean(child) for child in value)
        return False
    if contains_boolean(x) or contains_boolean(y):
        raise ValueError('Coordonnée booléenne refusée. / Boolean coordinates are refused.')
    raw_x, raw_y = np.asarray(x), np.asarray(y)
    if raw_x.dtype.kind not in 'ifu' or raw_y.dtype.kind not in 'ifu':
        raise ValueError('Coordonnées numériques requises. / Numeric coordinates are required.')
    try:
        shape = np.broadcast_shapes(raw_x.shape, raw_y.shape)
    except ValueError as exc:
        raise ValueError('Formes incompatibles. / Coordinate shapes are incompatible.') from exc
    if math.prod(shape) > MAXIMUM_COORDINATES:
        raise ValueError('Budget de tableaux dépassé. / Coordinate array budget exceeded.')
    if not np.isfinite(raw_x).all() or not np.isfinite(raw_y).all():
        raise ValueError('Coordonnées finies requises. / Finite coordinates are required.')
    return np.broadcast_arrays(raw_x.astype(float, copy=False), raw_y.astype(float, copy=False))


def evaluate_prf(x, y, *, flux=1., x_0=0., y_0=0., sigma_x=1., sigma_y=1., rho=0.):
    """FR : Évaluer GaussianPRF 3.1.1 sur la surface des pixels unitaires.
    EN: Evaluate official GaussianPRF 3.1.1 over unit native-pixel areas.
    This primitive permits grids or masked coordinates, but performs no masking,
    detection, centre search, resampling, stellar fitting or flux calibration.
    """
    check_version()
    amplitude = _number(flux, 'flux')
    centre_x, centre_y = _number(x_0, 'x_0'), _number(y_0, 'y_0')
    if amplitude <= 0:
        raise ValueError('Flux positif requis. / Positive flux is required.')
    parameters = covariance_parameters(sigma_x, sigma_y, rho)
    xx, yy = _coordinates(x, y)
    model = GaussianPRF(flux=amplitude, x_0=centre_x, y_0=centre_y,
        x_fwhm=parameters['x_fwhm'], y_fwhm=parameters['y_fwhm'],
        theta=parameters['theta_degrees'])
    result = np.asarray(model(xx, yy), dtype=float)
    if not np.isfinite(result).all():
        raise ValueError('Résultat PRF non fini. / PRF result is nonfinite.')
    return result


def centered_derivatives(x, y, *, step=1e-4, flux=1., x_0=0., y_0=0., sigma_x=1., sigma_y=1., rho=0.):
    """FR : Différences centrées en pixels, logarithmes de largeur et corrélation.
    EN: Central differences in native centres, log widths and correlation.
    These derivatives qualify evaluation only; no optimizer or fitted covariance
    is constructed. Invalid perturbed covariances are refused, not projected.
    """
    delta = _number(step, 'step')
    if delta <= 0:
        raise ValueError('Pas positif requis. / A positive difference step is required.')
    parameters = dict(flux=flux, x_0=x_0, y_0=y_0, sigma_x=sigma_x, sigma_y=sigma_y, rho=rho)
    evaluate_prf(x, y, **parameters)  # Validate even when a later perturbation fails.
    result = {}
    for name in DERIVATIVE_PARAMETERS:
        plus, minus = dict(parameters), dict(parameters)
        if name.startswith('log_'):
            key = name[4:]
            plus[key] = _number(parameters[key], key) * math.exp(delta)
            minus[key] = _number(parameters[key], key) * math.exp(-delta)
        else:
            plus[name] = _number(parameters[name], name) + delta
            minus[name] = _number(parameters[name], name) - delta
        result[name] = (evaluate_prf(x, y, **plus)-evaluate_prf(x, y, **minus))/(2*delta)
    return result
