# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Recherche bornée avec recalages figés, sans nouvel ajustement stellaire.
EN: Bounded search with frozen registration and no new stellar fitting.
Native arrays remain unchanged. Mapped centroids are not independent extra
measurements. Proposals remain unidentified and may include artifacts.
"""
from copy import deepcopy

import numpy as np

from .archive_processing import intensity, _map, _inverse, PROCESSING_PARAMETERS
from .archive_detection import detect_features, associate_tracks, detect_streaks, PROFILES, STREAK_PARAMETERS
from .window_readiness import model_evidence


def common_field(shape, models):
    """FR : Intersection géométrique historique, pas une sensibilité mesurée.
    EN: Historical geometric intersection, not measured sensitivity. Shape is
    native (height, width); sample centres belong to the reduced reference grid.
    Nonfinite and saturated image blocks are excluded separately by intensity().
    """
    h, w = (n//2 for n in shape)
    yy, xx = np.indices((h, w), dtype=float)
    grid = np.column_stack((2*xx.ravel()+.5, 2*yy.ravel()+.5))
    keep = _inside_all(grid, shape, models)
    return dict(reference_reduced_pixels=int(keep.sum()), reference_reduced_shape=[h, w],
                fraction_of_reference=float(keep.mean()), native_margin_pixels=16,
                saturation_excluded_separately=True, full_field_registration_controlled=True)


def _inside_all(points, shape, models):
    """FR : Réutiliser les bornes du pipeline historique.
    EN: Reuse historical pipeline bounds in native pixels; no coverage gate is
    introduced. This routine maps coordinates analytically, never image values.
    """
    h, w = shape
    keep = np.isfinite(points).all(axis=1)
    for model in models:
        native = _inverse(points, model)
        keep &= (native >= 16).all(axis=1) & (native < [w-16, h-16]).all(axis=1)
    return keep


def search(images, times_seconds, frame_ids, models, progress=None):
    """FR : Conserver chaque résultat ou refus des trois profils historiques.
    EN: Retain every outcome or refusal for the three historical profiles.
    Exactly eight common-shape native frames and seven strictly admitted models
    are required. Expected search refusals are retained; resource errors propagate.
    No stationary-star subtraction, interpolation, tuning or catalogue is used.
    """
    times = np.asarray(times_seconds, dtype=float)
    if (len(images) != 8 or len(frame_ids) != 8 or len(set(frame_ids)) != 8
            or any(not isinstance(f, str) or not f for f in frame_ids)
            or times.shape != (8,) or not np.isfinite(times).all()
            or times[0] != 0 or np.any(np.diff(times) <= 0)
            or any(np.asarray(a).ndim != 2 or np.asarray(a).shape != np.asarray(images[0]).shape for a in images)
            or set(models) != set(frame_ids)):
        raise ValueError('Huit poses communes ordonnées requises. / Eight ordered common frames required.')
    for i, fid in enumerate(frame_ids):
        evidence = model_evidence(models[fid], fid, frame_ids[0], i == 0)
        if (i == 0 and evidence['status'] != 'reference_identity'
                or i > 0 and not evidence['eligible_for_preparation']):
            raise ValueError('Modèles REG-10 admis requis. / Admitted REG-10 models required.')
    model_list = [models[f] for f in frame_ids]
    planes = [intensity(a) for a in images]
    coverage = common_field(np.asarray(images[0]).shape, model_list)
    result = dict(schema='gar-bounded-passage-search-1', status='searching',
        frame_ids=list(frame_ids), reference_frame_id=frame_ids[0], common_field=coverage,
        models=deepcopy(models), profiles={}, candidates=[], search_complete=False,
        processing_parameters=deepcopy(PROCESSING_PARAMETERS),
        profile_parameters=deepcopy(PROFILES), streak_parameters=deepcopy(STREAK_PARAMETERS),
        declared_times_seconds=times.tolist(), stellar_detector_calls=0, registration_fit_calls=0,
        shift_stack_requested=False, pixels_interpolated=False, COM01_executed=False,
        clock_qualified=False, absolute_astrometry_qualified=False,
        physical_identity_established=False, historical_results_replaced=False)

    def emit():
        if progress is not None:
            progress(deepcopy(result))

    emit()
    for profile in ('point', 'diffuse'):
        state = dict(status='not_run', frames=[], candidate_count=0)
        result['profiles'][profile] = state
        if coverage['reference_reduced_pixels'] == 0:
            state.update(status='unavailable', reason='empty_geometric_common_field')
            emit()
            continue
        cats = []
        state['status'] = 'detecting'
        emit()
        for fid, plane, model in zip(frame_ids, planes, model_list):
            row = dict(frame_id=fid, status='running')
            state['frames'].append(row)
            emit()
            try:
                detections, statistics = detect_features(plane, profile)
                measured = 2*np.asarray(detections).reshape(-1, 2)+.5
                mapped = _map(measured, model)
                keep = _inside_all(mapped, np.asarray(images[0]).shape, model_list)
                catalogue = (mapped[keep]-.5)/2
                cats.append(catalogue)
                row.update(status='complete', statistics=statistics,
                    native_centres=measured.tolist(), selected_detection_indices=np.flatnonzero(keep).tolist(),
                    common_reduced_centres=catalogue.tolist(), overlap_excluded=int((~keep).sum()))
            except ValueError as error:
                cats.append(None)
                row.update(status='refused', reason=str(error), limit_details=getattr(error, 'details', None))
            emit()
        if any(c is None for c in cats):
            state.update(status='unavailable', reason='incomplete_detection_catalogues')
            emit()
            continue
        state['status'] = 'associating'
        emit()
        try:
            tracks, statistics = associate_tracks(cats, times, profile)
            for track in tracks:
                points = []
                for point in track['points']:
                    i, j = point['frame_index'], point['detection_index']
                    original_index = state['frames'][i]['selected_detection_indices'][j]
                    native = state['frames'][i]['native_centres'][original_index]
                    ref = 2*np.array([point['x'], point['y']])+.5
                    points.append(dict(frame_id=frame_ids[i], x=native[0], y=native[1],
                        aligned_x=float(ref[0]), aligned_y=float(ref[1]), time_seconds=float(times[i]),
                        native_detection_index=original_index, position_kind='native_centroid_mapped_rigidly'))
                result['candidates'].append(dict(kind=profile, points=points, detection=track,
                    review_status='unreviewed_not_a_discovery',
                    velocity_pixels_per_declared_second=(2*np.asarray(track['velocity_pixels_per_declared_second'])).tolist(),
                    rms_native_pixels=2*track['rms_pixels']))
            state.update(status='complete', association=statistics, candidate_count=len(tracks))
        except ValueError as error:
            state.update(status='unavailable', reason=str(error), limit_details=getattr(error, 'details', None))
        emit()
    state = dict(status='searching', frames=[], candidate_count=0,
                 domain='individual_native_frames_with_historical_masks_not_common_field')
    result['profiles']['streak'] = state
    emit()
    for i, (fid, plane) in enumerate(zip(frame_ids, planes)):
        row = dict(frame_id=fid, status='running')
        state['frames'].append(row)
        emit()
        try:
            segments, statistics = detect_streaks(plane)
            for segment in segments:
                points = [dict(frame_id=fid, x=float(2*p[0]+.5), y=float(2*p[1]+.5),
                    time_seconds=float(times[i]), position_kind='segment_endpoint')
                    for p in segment['endpoints_pixels']]
                result['candidates'].append(dict(kind='streak', points=points, detection=segment,
                    review_status='isolated_trace_unidentified',
                    interpretation='satellite_aircraft_or_artifact_not_identified'))
            state['candidate_count'] += len(segments)
            row.update(status='complete', statistics=statistics, candidate_count=len(segments))
        except ValueError as error:
            row.update(status='refused', reason=str(error), limit_details=getattr(error, 'details', None))
        emit()
    completed = sum(row['status'] == 'complete' for row in state['frames'])
    state['status'] = 'complete' if completed == 8 else 'partial' if completed else 'unavailable'
    for i, candidate in enumerate(result['candidates'], 1):
        candidate['proposal_id'] = f'P{i:04d}'
    complete = all(p['status'] == 'complete' for p in result['profiles'].values())
    result.update(status='complete' if complete else 'partial', search_complete=complete,
                  proposal_count=len(result['candidates']), proposals_are_distinct_objects=False)
    emit()
    return result
