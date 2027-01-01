# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Rejouer un recalage historique sans recherche de mobiles.
EN: Replay historical registration without searching for moving objects.
Saved models are deliberately absent from the fitting interface. The first
frame is a reference identity, not a successful independent control.
"""
from copy import deepcopy
import math

import numpy as np

from .registration import detect
from .archive_processing import fit_registration
from .window_readiness import model_evidence


def replay(images, frame_ids, progress=None):
    """FR : Huit détections et au plus sept essais fixes, sans solution de repli.
    EN: Eight detections and at most seven fixed trials without fallback.
    Native pixel coordinates and brightness ordering stay unchanged. Expected
    per-frame numerical refusals are retained; resource failures propagate.
    """
    if (len(images) != 8 or len(frame_ids) != 8
            or any(not isinstance(fid, str) or not fid for fid in frame_ids) or len(set(frame_ids)) != 8
            or any(np.asarray(a).ndim != 2 or np.asarray(a).shape != np.asarray(images[0]).shape for a in images)):
        raise ValueError('Huit images natives communes requises. / Eight common native images required.')
    rows = [dict(epoch=i, frame_id=fid, detection_status='not_run', model_status='not_run')
            for i, fid in enumerate(frame_ids)]
    result = dict(schema='gar-registration-replay-1', status='detecting', frames=rows,
        frame_ids=list(frame_ids), reference_frame_id=frame_ids[0], detector_calls=0, fit_calls=0,
        registration_passed=False, reference_is_a_control=False, clock_qualified=False,
        fit_performed=False,
        absolute_astrometry_qualified=False, physical_identity_established=False,
        old_results_replaced=False, new_candidate_search=False, COM01_executed=False)

    def emit():
        if progress is not None:
            progress(deepcopy(result))

    stars = []
    emit()
    for row, image in zip(rows, images):
        result['detector_calls'] += 1
        row['detection_status'] = 'running'
        emit()
        try:
            points, stats = detect(image)
            points = np.asarray(points)
            if points.ndim != 2 or points.shape[1] != 2 or not np.isfinite(points).all():
                raise ValueError('Centres natifs invalides. / Invalid native centres.')
            stars.append(points)
            row.update(detection_status='complete', native_centres=points.tolist(), statistics=stats)
        except ValueError as error:
            stars.append(None)
            row.update(detection_status='refused', detection_reason=str(error))
        emit()
    if any(p is None for p in stars):
        for row in rows:
            row['model_status'] = 'not_run_detection_incomplete'
        result['status'] = 'blocked_detection'
        emit()
        return result
    result['status'] = 'fitting'
    rows[0].update(model_status='reference_identity', model=dict(
        rotation_matrix=np.eye(2).tolist(), translation_pixels=[0., 0.],
        model_usable=True, reference_identity=True, units='native_pixels',
        reference_frame_id=frame_ids[0]))
    emit()
    for row, points in zip(rows[1:], stars[1:]):
        result['fit_calls'] += 1
        if result['fit_performed'] is not True:
            result['fit_performed'] = None
        row['fit_attempted'] = True
        row['model_status'] = 'fitting'
        emit()
        try:
            model = fit_registration(points, stars[0], np.asarray(images[0]).shape)
            result['fit_performed'] = True
            model['reference_frame_id'] = frame_ids[0]
            check = model_evidence(model, row['frame_id'], frame_ids[0], False)
            row.update(model=model, criteria_check=check,
                       model_status='accepted' if check['eligible_for_preparation'] else 'refused')
        except (ValueError, np.linalg.LinAlgError) as error:
            row.update(model_status='refused_exception', model_reason=str(error))
        emit()
    result.update(status='registration_complete',
        registration_passed=all(r['model_status'] == 'accepted' for r in rows[1:]))
    emit()
    return result


def _differences(new, old):
    """FR : Écarts numériques descriptifs, pas seuil d'admission.
    EN: Descriptive numerical differences, not an admission threshold. Compare
    common numeric leaves; structural or Boolean differences remain separate.
    """
    if type(new) in (int, float) and type(old) in (int, float):
        try:
            if math.isfinite(new) and math.isfinite(old):
                value = abs(float(new)-float(old))
                return [value] if math.isfinite(value) else []
        except (ValueError, OverflowError):
            pass
        return []
    if isinstance(new, dict) and isinstance(old, dict):
        return [v for k in new.keys() & old.keys() for v in _differences(new[k], old[k])]
    if isinstance(new, list) and isinstance(old, list) and len(new) == len(old):
        return [v for a, b in zip(new, old) for v in _differences(a, b)]
    return []


def _exact(new, old):
    """FR : Comparer valeurs et types. EN: Compare values and types, including flags."""
    if type(new) is not type(old):
        return False
    if isinstance(new, dict):
        return new.keys() == old.keys() and all(_exact(new[k], old[k]) for k in new)
    if isinstance(new, list):
        return len(new) == len(old) and all(_exact(a, b) for a, b in zip(new, old))
    return new == old


def compare_saved(frozen, historical):
    """FR : Comparer après le calcul, sans changer le résultat figé.
    EN: Compare after calculation without changing the frozen outcome. Cached
    transforms never enter replay(); exact equality does not prove UTC or WCS.
    """
    if historical.get('frame_ids') != frozen['frame_ids'] or not isinstance(historical.get('frames_models'), dict):
        raise ValueError('Historique de même fenêtre requis. / Same-window history required.')
    result = []
    for row in frozen['frames']:
        fid = row['frame_id']
        new, old = row.get('model'), historical['frames_models'].get(fid)
        values = _differences(new, old)
        result.append(dict(frame_id=fid, role='reference_identity' if fid == frozen['reference_frame_id'] else 'comparison',
            historical_model_present=isinstance(old, dict), new_model_present=isinstance(new, dict),
            exact_model_equal=_exact(new, old) if new is not None and old is not None else None,
            maximum_numeric_difference=max(values) if values else None,
            numeric_leaves_compared=len(values),
            historical_model_usable=old.get('model_usable') if isinstance(old, dict) else None,
            new_model_usable=new.get('model_usable') if isinstance(new, dict) else None,
            historical_strict_criteria_passed=old.get('strict_criteria_passed') if isinstance(old, dict) else None,
            new_strict_criteria_passed=new.get('strict_criteria_passed') if isinstance(new, dict) else None))
    return dict(schema='gar-registration-replay-comparison-1', frames=result,
                replay_frozen_before_comparison=True, historical_models_used_for_fitting=False,
                historical_results_replaced=False, qualification_scope='relative_stellar_registration_only')
