# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Centres mesurés avec fond local, sans recalage ni identification.
EN: Measured centres with local background, without registration or identity.
The factor five is preserved, but the detection statistic differs from the
historical global-noise profile. Neither sensitivity nor purity is equivalent.
"""
from copy import deepcopy
import numpy as np
from astropy.stats import SigmaClip
from photutils.background import Background2D, MedianBackground
from photutils.detection import DAOStarFinder
from scipy.spatial import cKDTree
from .registration import CRITERIA, metrics

LOCAL_PARAMETERS = dict(binning=2, saturation_adu=65000, threshold_sigma=5,
    fwhm_reduced=2, separation_reduced=4, margin_native=10, isolation_native=8,
    tile_reduced=64, filter_tiles=3, clip_sigma=3, clip_iterations=5,
    exclude_percentile=10, maximum_native_pixels=20_000_000)


def partition_catalogue(points, shape):
    """FR : Réserver des témoins avant modèle. EN: Reserve controls before any model.
    Input order must be brightness order. Geometry cannot prove pair identity.
    """
    p = np.asarray(points, dtype=float).reshape(-1, 2)
    h, w = shape
    if not np.isfinite(p).all() or np.any(p < 0) or np.any(p >= [w,h]):
        raise ValueError('Centres hors domaine. / Centres outside domain.')
    buckets = {}
    for i,(x,y) in enumerate(p):
        key=(int(y>=h/2),int(x>=w/2),int(3*y/h),int(3*x/w))
        buckets.setdefault(key,[]).append(i)
    selected=[]; target=max(1,len(p)//4) if len(p) else 0
    while len(selected)<target:
        for quadrant in [(0,0),(0,1),(1,0),(1,1)]:
            choices=[k for k,v in buckets.items() if k[:2]==quadrant and v]
            if choices:
                key=min(choices,key=lambda k:(-len(buckets[k]),k))
                selected.append(buckets[key].pop(0))
            if len(selected)==target:break
    controls=np.sort(selected).astype(int)
    training=np.setdiff1d(np.arange(len(p)),controls)
    spread=metrics(p[controls],np.zeros((len(controls),2)),shape)
    gates=dict(training=len(training)>=CRITERIA['min_training'],
        controls=len(controls)>=CRITERIA['min_control'],
        cells=spread['grid_cells_occupied']>=CRITERIA['min_grid_cells'],
        quadrants=spread['quadrants_occupied']==CRITERIA['required_quadrants'])
    return dict(training_indices=training.tolist(),control_indices=controls.tolist(),
        control_coverage={k:spread[k] for k in ('grid_cells_occupied','quadrants_occupied')},
        gates=gates,eligible_for_pairing=all(gates.values()),
        pair_identity_verified=False,registration_qualified=False)


def select_local_stars(image):
    """FR : Mesurer chaque centre sur les pixels, sans prédiction de position.
    EN: Measure each centre from pixels, without a predicted position. Mask
    invalid/saturated blocks before estimating background. Keep historical
    DAO shape defaults; do not loosen filters after looking at real images.
    """
    raw=np.asarray(image)
    if raw.ndim!=2 or min(raw.shape)<128 or any(n%2 for n in raw.shape) or raw.size>20_000_000:
        raise ValueError('Plan pair 2D de 128 pixels minimum requis. / Even 2D plane, minimum 128 pixels, required.')
    a=np.asarray(raw,dtype=float);h,w=a.shape
    invalid=~np.isfinite(a)|(a>=65000)
    blocks=a.reshape(h//2,2,w//2,2)
    reduced=blocks.mean(axis=(1,3))
    mask=invalid.reshape(h//2,2,w//2,2).any(axis=(1,3))
    if mask.all():
        raise ValueError('Tous les pixels sont masqués. / All pixels are masked.')
    # FR : Paramètres fixés avant les images réelles, sans optimisation.
    # EN: Parameters fixed before real images, without optimization.
    background=Background2D(np.where(mask,0,reduced),box_size=64,filter_size=3,
        mask=mask,sigma_clip=SigmaClip(sigma=3,maxiters=5),
        bkg_estimator=MedianBackground(),exclude_percentile=10)
    sky=background.background;noise=background.background_rms
    mask=mask|~np.isfinite(sky)|~np.isfinite(noise)|(noise<=0)
    if mask.all():
        raise ValueError('Bruit local indisponible. / Local noise unavailable.')
    normalized=np.zeros_like(reduced)
    np.divide(reduced-sky,noise,out=normalized,where=~mask)
    finder=DAOStarFinder(threshold=5,fwhm=2,min_separation=4,exclude_border=True)
    found=finder(normalized,mask=mask)
    xy=np.empty((0,2));flux=np.empty(0);detected=0
    if found is not None:
        detected=len(found)
        xy=2*np.column_stack([found['x_centroid'],found['y_centroid']])+.5
        flux=np.asarray(found['flux'],dtype=float)
        keep=np.isfinite(xy).all(axis=1)&np.isfinite(flux)
        keep&=(xy[:,0]>=10)&(xy[:,0]<w-10)&(xy[:,1]>=10)&(xy[:,1]<h-10)
        xy,flux=xy[keep],flux[keep]
        if len(xy)>1:
            distances,_=cKDTree(xy).query(xy,k=2);keep=distances[:,1]>=8
            xy,flux=xy[keep],flux[keep]
        order=np.argsort(-flux,kind='stable');xy,flux=xy[order],flux[order]
    rows=[dict(local_id=f'star-{i:05d}',x_native=float(p[0]),y_native=float(p[1]),
               normalized_flux=float(f)) for i,(p,f) in enumerate(zip(xy,flux))]
    return dict(schema='gar-local-star-selection-1',profile='local_noise_v1',
        parameters=deepcopy(LOCAL_PARAMETERS),units='native_pixels',shape=[h,w],
        detected=detected,selected=len(xy),catalogue=rows,
        partition=partition_catalogue(xy,[h,w]),
        background_median=float(np.median(sky[~mask])),
        noise_median=float(np.median(noise[~mask])),
        invalid_native_pixels=int(invalid.sum()),invalid_reduced_pixels=int(mask.sum()),
        identity_qualified=False,clock_qualified=False,absolute_astrometry_qualified=False)
