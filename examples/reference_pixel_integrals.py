# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Référence indépendante par intégration directe de la densité gaussienne.

La quadrature Gauss–Legendre tensorielle travaille dans les pixels natifs,
bornés par leur centre ±0,5. Aucun adaptateur, modèle Photutils, fonction
cumulative ou ajustement n'est utilisé. Les ordres 32 et 64 constituent une
vérification de convergence ouverte, pas une preuve analytique universelle.
EN: Integrate a Gaussian density directly over native unit-square pixels.
This independent reference uses tensor-product Gauss–Legendre quadrature,
without Photutils, production adapters, cumulative functions or fitting.
Orders 32 and 64 check convergence on the declared open cases. They do not
certify arbitrary covariance matrices. Computation is bounded in pixel blocks.
"""
from functools import lru_cache
import math
from numbers import Real

import numpy as np


MAX_ARRAY_BYTES = 256 * 1024**2
DEFAULT_WORKING_BYTES = 32 * 1024**2
DERIVATIVE_PARAMETERS = ('x_0', 'y_0', 'log_sigma_x', 'log_sigma_y', 'rho')


def _number(value, name):
    """FR : Refuser les booléens et conversions implicites de texte.
    EN: Reject booleans, text coercion and nonfinite scalar parameters.
    """
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Real):
        raise ValueError('Nombre réel requis / Real number required: '+name)
    result = float(value)
    if not math.isfinite(result):
        raise ValueError('Nombre fini requis / Finite number required: '+name)
    return result


def _parameters(flux, x_0, y_0, sigma_x, sigma_y, rho):
    """FR : Covariance native positive, en pixels et pixels carrés.
    EN: Validate a positive native covariance; scales are in pixel units.
    """
    values = {name:_number(value, name) for name, value in
              zip(('flux','x_0','y_0','sigma_x','sigma_y','rho'),
                  (flux,x_0,y_0,sigma_x,sigma_y,rho))}
    if values['flux'] <= 0 or min(values['sigma_x'], values['sigma_y']) <= 0 or abs(values['rho']) >= 1:
        raise ValueError('Flux et covariance positifs requis. / Positive flux and covariance required.')
    try:
        norm = values['flux']/(2*math.pi*values['sigma_x']*values['sigma_y']*math.sqrt(1-values['rho']**2))
    except (OverflowError, ZeroDivisionError) as exc:
        raise ValueError('Échelle non représentable. / Unrepresentable scale.') from exc
    if not math.isfinite(norm) or norm <= 0:
        raise ValueError('Normalisation non représentable. / Unrepresentable normalization.')
    return values, norm


@lru_cache(maxsize=2)
def _rule(order):
    """FR : Transformer [-1,1] vers un pixel de largeur unitaire.
    EN: Map the quadrature rule onto the native interval [-0.5, 0.5].
    """
    if type(order) is not int or order not in (32, 64):
        raise ValueError('Ordre 32 ou 64 requis. / Order 32 or 64 required.')
    nodes, weights = np.polynomial.legendre.leggauss(order)
    nodes = nodes*.5
    weights = weights*.5
    nodes.setflags(write=False); weights.setflags(write=False)
    return nodes, weights


def _coordinates(x, y, working_bytes):
    """FR : Borner la diffusion avant de matérialiser les coordonnées.
    EN: Bound broadcast storage before materializing float64 coordinates.
    The 128-byte allowance per point also covers derivative result arrays.
    """
    if type(working_bytes) is not int or not 1024 <= working_bytes <= MAX_ARRAY_BYTES:
        raise ValueError('Budget de quadrature invalide. / Invalid quadrature budget.')
    xx, yy = np.asarray(x), np.asarray(y)
    if xx.dtype.kind not in 'ifu' or yy.dtype.kind not in 'ifu':
        raise ValueError('Coordonnées numériques requises. / Numeric coordinates required.')
    try:
        shape = np.broadcast_shapes(xx.shape, yy.shape)
    except ValueError as exc:
        raise ValueError('Formes incompatibles. / Incompatible coordinate shapes.') from exc
    count = math.prod(shape)
    if count*128+working_bytes > MAX_ARRAY_BYTES:
        raise ValueError('Plafond de tableaux dépassé. / Array budget exceeded.')
    if not np.isfinite(xx).all() or not np.isfinite(yy).all():
        raise ValueError('Coordonnées finies requises. / Finite coordinates required.')
    xx = np.asarray(np.broadcast_to(xx, shape), dtype=np.float64).ravel()
    yy = np.asarray(np.broadcast_to(yy, shape), dtype=np.float64).ravel()
    return xx, yy, shape


def reference_integrals(x, y, *, order=64, flux=1., x_0=0., y_0=0.,
                        sigma_x=1., sigma_y=1., rho=0.,
                        max_working_bytes=DEFAULT_WORKING_BYTES):
    """FR : Intégrer une densité corrélée sur chaque carré de pixel.
    Le centre est (x_0,y_0), rho est sans unité. Le flux porte sur le plan entier.
    EN: Integrate the correlated density over each native unit-square pixel.
    Coordinates broadcast without modification. Flux refers to the whole plane,
    not a finite output grid. Values are never clipped to conceal an error.
    """
    params, norm = _parameters(flux,x_0,y_0,sigma_x,sigma_y,rho)
    nodes, weights = _rule(order)
    xx, yy, shape = _coordinates(x, y, max_working_bytes)
    # FR : Huit matrices denses par bloc majorent les temporaires NumPy.
    # EN: Allow eight dense matrices per block to bound NumPy intermediates.
    per_pixel = 8*order*order*8 + 8*order*8
    if max_working_bytes < per_pixel:
        raise ValueError('Budget trop petit pour un pixel. / Budget too small for one pixel.')
    block_size = max_working_bytes//per_pixel
    out = np.empty(xx.size, dtype=np.float64)
    denominator = 2*(1-params['rho']**2)
    try:
        with np.errstate(over='raise', invalid='raise', divide='raise', under='ignore'):
            for start in range(0, xx.size, block_size):
                stop = min(start+block_size, xx.size)
                dx = (xx[start:stop, None]+nodes-params['x_0'])/params['sigma_x']
                dy = (yy[start:stop, None]+nodes-params['y_0'])/params['sigma_y']
                squared = (dx[:,:,None]**2 + dy[:,None,:]**2
                           - 2*params['rho']*dx[:,:,None]*dy[:,None,:])
                density = norm*np.exp(-squared/denominator)
                out[start:stop] = np.einsum('nij,i,j->n', density, weights, weights)
    except FloatingPointError as exc:
        raise ValueError('Densité non représentable. / Unrepresentable density.') from exc
    if not np.isfinite(out).all():
        raise ValueError('Intégrale non finie. / Nonfinite integral.')
    return out.reshape(shape)


def reference_derivatives(x, y, *, order=64, step=1e-4, flux=1., x_0=0., y_0=0.,
                          sigma_x=1., sigma_y=1., rho=0.,
                          max_working_bytes=DEFAULT_WORKING_BYTES):
    """FR : Différences centrées de cinq paramètres, sans dérivée de production.
    Les largeurs sont perturbées dans leur logarithme naturel, sans unité.
    EN: Independently compute five central finite differences. Log-width steps
    are dimensionless. Two calls per parameter retain the same quadrature order.
    Domain-crossing perturbations are refused rather than silently shortened.
    """
    params, _ = _parameters(flux,x_0,y_0,sigma_x,sigma_y,rho)
    h = _number(step, 'step')
    if h <= 0:
        raise ValueError('Pas positif requis. / Positive difference step required.')
    _coordinates(x, y, max_working_bytes)
    result = {}
    for name in DERIVATIVE_PARAMETERS:
        plus, minus = dict(params), dict(params)
        if name.startswith('log_'):
            scale = name[4:]
            try:
                plus[scale] *= math.exp(h); minus[scale] *= math.exp(-h)
            except OverflowError as exc:
                raise ValueError('Pas hors domaine. / Difference step outside domain.') from exc
        else:
            plus[name] += h; minus[name] -= h
        upper = reference_integrals(x,y,order=order,max_working_bytes=max_working_bytes,**plus)
        lower = reference_integrals(x,y,order=order,max_working_bytes=max_working_bytes,**minus)
        result[name] = (upper-lower)/(2*h)
    return result
