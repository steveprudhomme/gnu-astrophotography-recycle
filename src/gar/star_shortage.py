# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Tracer la sélection stellaire sans changer ses décisions.
EN: Observe stellar selection without changing decisions. Proposed peaks are
not confirmed stars. Tile statistics are descriptive and never feed detection.
"""
from importlib.metadata import version
from types import FunctionType

import numpy as np
from astropy.stats import sigma_clipped_stats
from photutils.detection import DAOStarFinder
from scipy.spatial import cKDTree

from . import registration

ATTRS = ('x_centroid', 'y_centroid', 'hx', 'hy', 'sharpness', 'roundness1', 'roundness2', 'peak', 'flux')


def background_grid(data, mask, global_noise, background):
    """FR : Décrire neuf tuiles, sans soustraire un nouveau fond.
    EN: Describe nine tiles, without applying any new background correction.
    A global/local ratio or spatial variation is not a causal test or gate.
    """
    ys, xs = np.array_split(np.arange(data.shape[0]), 3), np.array_split(np.arange(data.shape[1]), 3)
    rows = []
    for i, y in enumerate(ys):
        for j, x in enumerate(xs):
            tile, bad = data[np.ix_(y, x)], mask[np.ix_(y, x)]
            if not np.any(~bad):
                rows.append(dict(row=i, column=j, median_adu=None, noise_adu=None))
                continue
            _, median, noise = sigma_clipped_stats(tile, mask=bad, sigma=3, maxiters=5)
            rows.append(dict(row=i, column=j, median_adu=float(median+background), noise_adu=float(noise)))
    medians = [r['median_adu'] for r in rows if r['median_adu'] is not None]
    noises = [r['noise_adu'] for r in rows if r['noise_adu'] is not None and r['noise_adu']>0]
    local = float(np.median(noises)) if noises else None
    return dict(tiles=rows, median_tile_noise_adu=local,
                global_over_median_tile_noise=float(global_noise/local) if local else None,
                tile_median_range_adu=max(medians)-min(medians) if medians else None,
                used_to_change_detection=False, causal_conclusion_established=False)


def diagnose(image, expected_centres=None, expected_statistics=None):
    """FR : Un appel instrumenté du code historique ; comparer au cache fourni.
    EN: Run historical bytecode once with an isolated observer subclass. Global
    module objects are not patched. The original finder still applies its own
    filters; reconstructed masks must reproduce the actual final centres.
    """
    if version('photutils') != '3.1.1':
        raise ValueError('Photutils 3.1.1 épinglé requis. / Pinned Photutils 3.1.1 required.')
    captured = {}

    class Observer(DAOStarFinder):
        def _get_raw_catalog(self, data, *, mask=None):
            catalog = super()._get_raw_catalog(data, mask=mask)
            captured.update(catalog=catalog, data=data, mask=mask, finder=self)
            return catalog

    namespace = dict(registration.detect.__globals__, DAOStarFinder=Observer)
    observed = FunctionType(registration.detect.__code__, namespace, 'observed_historical_detect')
    error, centres, statistics = None, None, None
    try:
        centres, statistics = observed(image)
    except ValueError as failure:
        error = str(failure)
    if not captured:
        if expected_centres is not None or expected_statistics is not None:
            raise ValueError('Cache historique différent. / Historical cache differs.')
        return dict(schema='gar-star-shortage-frame-1', status='refused', reason=error,
                    parity_verified=False, stages=[], proposals=[], new_fit=False)
    finder, catalog = captured['finder'], captured['catalog']
    if finder.n_brightest is not None or finder.peak_max is not None:
        raise ValueError('Options de trace incompatibles. / Unsupported trace options.')
    stages, rows = [], []
    if catalog is not None:
        values = {name: np.asarray(getattr(catalog, name)) for name in ATTRS}
        xy = 2*np.column_stack([values['x_centroid'], values['y_centroid']])+.5
        peak_xy = 2*np.asarray(catalog.xypos)+.5
        kept = np.ones(len(catalog), dtype=bool)
        rejected = np.full(len(catalog), '', dtype=object)
        stages.append(dict(stage='proposed_peaks', remaining=len(catalog), rejected_here=0))

        def apply(criterion, name):
            lost = kept & ~criterion
            rejected[lost] = name
            kept[:] &= criterion
            stages.append(dict(stage=name, remaining=int(kept.sum()), rejected_here=int(lost.sum())))

        apply(np.logical_and.reduce([np.isfinite(values[n]) for n in ATTRS]), 'nonfinite')
        h, w = captured['data'].shape
        apply((values['x_centroid']>=-.5)&(values['x_centroid']<=w-.5)
              &(values['y_centroid']>=-.5)&(values['y_centroid']<=h-.5), 'centroid_bounds')
        for attr, bounds in [('sharpness', finder.sharpness_range),
                             ('roundness1', finder.roundness_range), ('roundness2', finder.roundness_range)]:
            apply((values[attr]>=bounds[0])&(values[attr]<=bounds[1]), attr)
        after_dao = int(kept.sum())
        height, width = np.asarray(image).shape[-2:]
        apply((xy[:, 0]>=10)&(xy[:, 0]<width-10)&(xy[:, 1]>=10)&(xy[:, 1]<height-10), 'native_margin')
        if kept.sum()>=3:
            indices = np.flatnonzero(kept)
            distances, _ = cKDTree(xy[indices]).query(xy[indices], k=2)
            isolated = np.ones(len(catalog), dtype=bool)
            isolated[indices] = distances[:, 1]>=8
            apply(isolated, 'isolation')
        if centres is not None:
            ids = np.flatnonzero(kept)
            ids = ids[np.argsort(-values['flux'][ids], kind='stable')]
            if not np.array_equal(xy[ids], centres) or after_dao != statistics['detected']:
                raise ValueError('Trace différente du moteur. / Trace differs from engine.')
        for index in range(len(catalog)):
            def number(v):
                return float(v) if np.isfinite(v) else None
            rows.append(dict(raw_index=index, native_centroid=[number(v) for v in xy[index]],
                             native_peak=[float(v) for v in peak_xy[index]],
                             properties={n:number(values[n][index]) for n in ATTRS},
                             decision=('selected' if centres is not None else 'unassessed_after_refusal')
                             if kept[index] else rejected[index]))
    else:
        stages.append(dict(stage='proposed_peaks', remaining=0, rejected_here=0))
    parity = None
    if expected_centres is not None or expected_statistics is not None:
        parity = (centres is not None and np.array_equal(centres, np.asarray(expected_centres, dtype=float))
                  and statistics == expected_statistics)
        if not parity:
            raise ValueError('Cache historique différent. / Historical cache differs.')
    grid = background_grid(captured['data'], captured['mask'], float(finder.threshold)/5,
                           statistics['background_binned'] if statistics else 0)
    return dict(schema='gar-star-shortage-frame-1', status='complete' if centres is not None else 'refused',
                reason=error, stages=stages, proposals=rows, statistics=statistics,
                native_centres=centres.tolist() if centres is not None else None,
                parity_verified=parity, detector_calls=1, historical_engine_unchanged=True,
                threshold_adu=float(finder.threshold), effective_threshold_adu=float(finder.threshold_eff),
                grid=grid, new_fit=False, new_candidate_search=False)


def annotated_view(image, result, path, label):
    """FR : Rendre les pixels et marqueurs comme figure de diagnostic.
    EN: Render an uncalibrated asinh display and exact measured/proposed markers.
    Colours label decisions, never astronomical identities. Real views stay local.
    """
    from PIL import Image, ImageDraw
    a = np.asarray(image, dtype=float)
    step = max(1, int(np.ceil(max(a.shape)/960)))
    a = a[::step, ::step]
    finite = a[np.isfinite(a)]
    low, high = np.percentile(finite, [1, 99.8])
    scaled = np.clip((np.nan_to_num(a, nan=low)-low)/max(high-low, 1), 0, 1)
    pixels = (255*np.arcsinh(10*scaled)/np.arcsinh(10)).astype(np.uint8)
    view = Image.fromarray(pixels).convert('RGB')
    draw = ImageDraw.Draw(view)
    for row in result['proposals']:
        point = row['native_centroid']
        if any(v is None for v in point):
            point = row['native_peak']
        x, y = (v/step for v in point)
        if row['decision']=='selected':
            draw.ellipse((x-3,y-3,x+3,y+3),outline='#59ff9c',width=1)
        else:
            draw.line((x-3,y-3,x+3,y+3),fill='#ff826e',width=1)
            draw.line((x-3,y+3,x+3,y-3),fill='#ff826e',width=1)
    draw.rectangle((0,0,view.width,28),fill='black')
    draw.text((5,5),label+' | circles=selected; crosses=rejected proposals',fill='white')
    view.save(path)
