# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Détecteur ponctuel séparé, avec voisinage de trois cases réduites.

Le seuil, le noyau et les filtres de forme restent fixés. Les centres (x, y)
commencent à zéro dans le plan fourni ; les tableaux se lisent [y, x]. L'appelant
assure le retour aux pixels natifs si ce plan est réduit. Une détection n'est
ni une mesure photométrique calibrée ni une identification de mobile.

EN: Separate fixed three-reduced-pixel neighbourhood point detector. Threshold,
kernel and shape filters remain fixed. Centres use zero-based (x, y) in the
supplied plane; arrays use [y, x]. The caller maps reduced planes back to native
pixels. A detection is neither calibrated photometry nor a moving-object identity.
"""
from hashlib import sha256
import warnings
import numpy as np
from astropy.stats import sigma_clipped_stats
import photutils
from photutils.detection import DAOStarFinder


def signature(noise, separation=3):
    """FR : Décrire une configuration de comparaison sans chercher de source.

    noise est le bruit positif fourni dans les unités du plan. Le paramètre
    separation décrit seulement cette signature ; il ne remplace pas le voisinage
    de trois utilisé par detect_sources. Le noyau DAO fixe le seuil effectif.
    EN: Describe a comparison configuration without searching sources. noise is
    positive noise in supplied-plane units. separation affects this signature
    only; it does not replace detect_sources' fixed three-pixel neighbourhood.
    The DAO kernel determines the effective threshold.
    """
    if separation not in (3,5) or not np.isfinite(noise) or noise<=0:
        raise ValueError('Bruit positif et voisinage 3 ou 5 requis.')
    finder=DAOStarFinder(threshold=5*noise,fwhm=3,min_separation=separation,exclude_border=True)
    return describe(finder)


def describe(finder):
    """FR : Conserver réglages et empreinte du noyau pour comparer les recettes.

    Les distances sont en pixels réduits. L'empreinte aide à vérifier le noyau,
    sans prouver une sensibilité réelle ou une précision astrométrique.
    EN: Record settings and kernel hash for recipe comparison. Distances use
    reduced pixels. The hash helps verify the kernel, not real-data sensitivity
    or celestial measurement accuracy.
    """
    return dict(threshold_sigma=5.,threshold_effective=float(finder.threshold_eff),fwhm_reduced=3.,
                minimum_separation_reduced=int(finder.min_separation),exclude_border=bool(finder.exclude_border),
                sharpness_range=list(finder.sharpness_range),roundness_range=list(finder.roundness_range),
                kernel_sha256=sha256(finder.kernel.data.tobytes()).hexdigest(),margin_reduced=8,
                saturation_adu=65000,maximum_sources=500,photutils_version=photutils.__version__)


def detect_sources(image):
    """FR : Mesurer des centres avec Photutils et les paramètres gelés du profil.

    La version exacte protège la reproductibilité du noyau et des filtres. Le
    masque écarte les valeurs non finies ou saturées ; marge et plafond bornent
    le catalogue. Une limite dépassée est refusée, sans troncature silencieuse.
    EN: Measure centres with the profile's frozen Photutils configuration. The
    exact version protects kernel/filter reproducibility. Mask nonfinite or
    saturated samples; margin and source cap bound the catalogue. Exceeding the
    cap raises an error instead of silently truncating results.
    """
    if photutils.__version__!='3.1.1':
        raise ValueError('Ce profil exige Photutils 3.1.1.')
    plane=np.asarray(image,dtype=float)
    if plane.ndim!=2 or min(plane.shape)<32:
        raise ValueError('Un plan 2D d’au moins 32 cases par côté est requis.')
    mask=~np.isfinite(plane)|(plane>=65000)
    _,background,noise=sigma_clipped_stats(plane,mask=mask,sigma=3,maxiters=5)
    if not np.isfinite(noise) or noise<=0:
        raise ValueError('Bruit non mesurable.')
    finder=DAOStarFinder(threshold=5*noise,fwhm=3,min_separation=3,exclude_border=True)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        found=finder(np.where(mask,background,plane)-background,mask=mask)
    xy=np.empty((0,2)) if found is None else np.column_stack([found['x_centroid'],found['y_centroid']])
    h,w=plane.shape
    keep=np.isfinite(xy).all(axis=1)&(xy>=8).all(axis=1)&(xy<[w-8,h-8]).all(axis=1)
    xy=xy[keep]
    if len(xy)>500:
        raise ValueError('Plus de 500 sources : hors limites du profil, sans troncature.')
    return xy,dict(selected=len(xy),background=float(background),noise_sigma=float(noise),
                   warnings=[str(v.message) for v in caught],detector_signature=describe(finder))
