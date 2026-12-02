# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Traitement exploratoire en pixels ; moteurs historiques inchangés.

Les centres mesurés restent liés aux pixels natifs. Les vues interpolées et les
positions prédites sont distinguées ; aucune mesure céleste absolue n'est fournie.
EN: Exploratory native-pixel processing; historical engines remain unchanged.
Measured native centroids, interpolated views and predicted positions stay distinct.
No absolute celestial astrometry is supplied by this module.
"""
import warnings
import numpy as np
from scipy.ndimage import affine_transform
from .registration import detect, solve, mutual, metrics, CRITERIA

# FR : Paramètres fixés avant essais. Une vitesse réduite doit être doublée
# pour être exprimée en pixels natifs par seconde déclarée.
# EN: Parameters fixed before evaluation. Double a reduced-pixel velocity
# to express it in native pixels per declared second.
PROCESSING_PARAMETERS = dict(binning=2, saturation_adu=65000, window_max_frames=8,
    maximum_native_pixels=20_000_000, common_margin_reduced=8,
    shift_stack_grid_reduced_pixels_per_second=[[-.02, -.02], [-.02, 0], [-.02, .02],
        [0, -.02], [0, 0], [0, .02], [.02, -.02], [.02, 0], [.02, .02]])


def intensity(image):
    """FR : Moyenne de blocs 2 × 2, sans calibration de couleur ou de luminosité.

    Un bloc contenant un pixel non fini ou saturé reste masqué par NaN.
    EN: 2x2 intensity, not colour/photometric calibration. Invalid blocks stay masked.
    """
    a = np.asarray(image)
    # FR : Contrôler la géométrie avant d'allouer la conversion flottante.
    # EN: Check geometry before allocating the floating-point conversion.
    if a.ndim != 2 or min(a.shape) < 64 or any(n % 2 for n in a.shape):
        raise ValueError('Plan natif 2D pair, au moins 64 pixels par côté, requis.')
    if a.size > PROCESSING_PARAMETERS['maximum_native_pixels']:
        raise ValueError('Budget de pixels par pose dépassé.')
    a = np.asarray(a, dtype=float)
    blocks = a.reshape(a.shape[0]//2, 2, a.shape[1]//2, 2)
    mask = (~np.isfinite(blocks) | (blocks >= 65000)).any(axis=(1, 3))
    reduced = blocks.mean(axis=(1, 3))
    reduced[mask] = np.nan
    return reduced


def fit_registration(points, reference, shape):
    """FR : Réserver des étoiles réparties avant de chercher le recalage.

    Les étoiles réservées contrôlent le résultat ; elles ne règlent pas le modèle.
    Les résidus sont en pixels natifs, sans qualification astrométrique absolue.
    EN: Spatial holdout selected before hypothesis generation; never used to fit.
    Residuals use native pixels and do not qualify absolute celestial astrometry.
    """
    p = np.asarray(points, dtype=float)
    h, w = shape
    buckets = {}
    for i, (x, y) in enumerate(p):
        key = (int(y >= h/2), int(x >= w/2), int(3*y/h), int(3*x/w))
        buckets.setdefault(key, []).append(i)
    rng = np.random.default_rng(20261118)
    # FR : Une graine fixe rend cette répartition reproductible, sans la régler
    # selon le succès d'un candidat mobile.
    # EN: A fixed seed makes the split reproducible, without tuning it to a
    # moving candidate's recovery.
    buckets = {k: list(rng.permutation(v)) for k, v in sorted(buckets.items())}
    selected = []
    while len(selected) < max(1, len(p)//4):
        progress = False
        for quadrant in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            choices = [k for k, v in buckets.items() if k[:2] == quadrant and v]
            if choices:
                key = min(choices, key=lambda k: (-len(buckets[k]), k))
                selected.append(int(buckets[key].pop()))
                progress = True
            if len(selected) >= max(1, len(p)//4):
                break
        if not progress:
            raise ValueError('Contrôles spatiaux insuffisants.')
    controls = np.sort(selected)
    training = np.setdiff1d(np.arange(len(p)), controls)
    if len(training) < 3:
        raise ValueError('Étoiles insuffisantes pour le recalage.')
    rotation, translation, count = solve(p[training], reference)
    # FR : Appliquer le même modèle aux groupes d'ajustement et de contrôle.
    # EN: Evaluate the same fitted model on training and held-out control stars.
    stats = {}
    for name, indices in [('training', training), ('control', controls)]:
        i, j = mutual(p[indices], reference, rotation, translation)
        chosen = p[indices[i]]
        residuals = chosen@rotation.T+translation-reference[j]
        stats[name] = metrics(chosen, residuals, shape)
        stats[name]['max_pixels'] = float(np.linalg.norm(residuals, axis=1).max()) if len(residuals) else None
    t, c = stats['training'], stats['control']
    usable = (t['matches'] >= CRITERIA['min_training'] and c['matches'] >= CRITERIA['min_control']
        and c['median_pixels'] <= CRITERIA['median_max_pixels']
        and c['p95_pixels'] <= CRITERIA['p95_max_pixels']
        and c['grid_cells_occupied'] >= CRITERIA['min_grid_cells']
        and c['quadrants_occupied'] == CRITERIA['required_quadrants'])
    return dict(rotation_matrix=rotation.tolist(), translation_pixels=translation.tolist(),
        model_usable=bool(usable), strict_criteria_passed=bool(usable), metrics=stats, control_indices=controls.tolist(),
        training_indices=training.tolist(), hypotheses=count,
        selection='spatial_holdout_20261118', units='native_pixels')


def _map(xy, model):
    """FR : Pixels natifs vers repère de référence. EN: Native to reference pixels."""
    return np.asarray(xy).reshape(-1, 2)@np.asarray(model['rotation_matrix']).T+model['translation_pixels']


def _inverse(xy, model):
    """FR : Repère de référence vers pixels natifs. EN: Reference to native pixels."""
    return (np.asarray(xy).reshape(-1, 2)-model['translation_pixels'])@np.asarray(model['rotation_matrix'])


def _aligned_plane(plane, model):
    """FR : Interpoler pour proposer ou afficher, sans mesurer un nouveau centre.

    EN: Interpolation for exploratory proposals/display; never native measurement.
    """
    r = np.asarray(model['rotation_matrix'])
    t = np.asarray(model['translation_pixels'])
    offset = (np.array([.5, .5])-t)@r/2-.25
    # FR : La moyenne 2 × 2 place le centre natif en 2*x + 0,5.
    # affine_transform reçoit l'ordre (y, x), différent des points (x, y).
    # EN: A 2x2 average places its native center at 2*x + 0.5.
    # affine_transform receives output (y,x) and returns source (y,x).
    return affine_transform(plane, r.T[::-1, ::-1], offset=offset[::-1],
        order=1, mode='constant', cval=np.nan, prefilter=False)


def process_window(images, times_seconds, frame_ids, *, metadata=None, exploratory_registration=False, enable_shift_stack=False):
    """FR : Rendre des propositions et le domaine parcouru pour chaque profil.

    Les poses contiennent des pixels natifs. Les temps sont des secondes déclarées,
    sans garantie UTC. Les centres mesurés sont transformés analytiquement.
    L'addition décalée produit des positions prédites, pas des mesures indépendantes.

    EN: Return candidate proposals and explicit per-profile search domains.

    Native feature centroids are mapped analytically; resampled shift-stack
    proposals have predicted, rather than independently measured, positions.
    """
    from .archive_detection import detect_features, associate_tracks, detect_streaks, shift_stack
    if not images or len(images) != len(frame_ids) or len(images) > 8:
        raise ValueError('Une à huit poses et leurs identifiants sont requis.')
    if len(set(frame_ids)) != len(frame_ids):
        raise ValueError('Les identifiants de poses doivent être distincts.')
    if times_seconds is not None:
        declared = np.asarray(times_seconds, dtype=float)
        if declared.shape != (len(images),) or not np.isfinite(declared).all() or np.any(np.diff(declared) <= 0):
            raise ValueError('Temps finis strictement croissants requis.')
    planes = [intensity(a) for a in images]
    if len({p.shape for p in planes}) != 1:
        raise ValueError('Dimensions incompatibles dans la fenêtre.')
    h, w = planes[0].shape
    candidates, diagnostics, models = [], {}, {}
    metadata = metadata or [{} for _ in images]
    # FR : Une traînée peut être cherchée sans heure utilisable ni recalage commun.
    # EN: Streaks do not require usable times or a common stellar registration.
    streak_count = 0
    streak_errors = []
    streak_frames = []
    for i, plane in enumerate(planes):
        try:
            segments, stats = detect_streaks(plane)
            streak_frames.append(dict(frame_id=frame_ids[i], status='complete', statistics=stats))
            for segment in segments:
                endpoints = segment.get('endpoints', segment.get('endpoints_pixels'))
                if endpoints is None:
                    endpoints = [segment.get('start'), segment.get('end')]
                if endpoints[0] is None:
                    continue
                # FR : Revenir du centre réduit au centre natif ; une traînée
                # isolée peut aussi provenir d'un avion ou d'un artefact.
                # EN: Convert reduced centers back to native centers; an isolated
                # streak may also come from an aircraft or an artifact.
                points = [dict(frame_id=frame_ids[i], x=float(2*p[0]+.5), y=float(2*p[1]+.5),
                    time_seconds=None if times_seconds is None else float(times_seconds[i]),
                    position_kind='segment_endpoint') for p in endpoints]
                candidates.append(dict(kind='streak', review_status='unreviewed_not_a_discovery',
                    reasons=['Trace allongée isolée ; satellite, avion ou artefact à examiner.'],
                    points=points, detection=segment))
                streak_count += 1
        except ValueError as exc:
            streak_errors.append(dict(frame_id=frame_ids[i], error=str(exc), limit_details=getattr(exc, 'details', None)))
    diagnostics['streak'] = dict(status='partial' if streak_errors else 'complete',
        errors=streak_errors, candidate_count=streak_count, native_frame_ids=frame_ids,
        completed_frames=streak_frames)
    if not streak_frames:
        diagnostics['streak']['status'] = 'unavailable'
    early_status = 'partial' if streak_frames else 'refused'
    if times_seconds is None or len(images) < 3:
        # FR : Garder les traînées déjà trouvées malgré l'absence de suivi temporel.
        # EN: Retain recovered streaks even when temporal tracking is unavailable.
        for profile in ['point', 'diffuse', 'shift_stack']:
            diagnostics[profile] = dict(status='unavailable', reason='Au moins trois temps déclarés utilisables sont requis.')
        # FR : Une option désactivée n'est pas une recherche tentée puis échouée.
        # EN: A disabled option is not a search that was attempted and failed.
        if not enable_shift_stack:
            diagnostics['shift_stack'] = dict(status='not_requested', reason='Recherche profonde séparée, activation explicite requise.')
        return dict(status=early_status, candidates=candidates, diagnostics=diagnostics, frames_models=models)
    times = np.asarray(times_seconds, dtype=float)
    if times.shape != (len(images),) or not np.isfinite(times).all() or np.any(np.diff(times) <= 0):
        raise ValueError('Temps finis strictement croissants requis.')
    try:
        stars = [detect(a)[0] for a in images]
        ref_id = frame_ids[0]
        for i, (fid, detections) in enumerate(zip(frame_ids, stars)):
            if i == 0:
                model = dict(rotation_matrix=np.eye(2).tolist(), translation_pixels=[0., 0.],
                    model_usable=True, reference_identity=True, units='native_pixels')
            else:
                model = fit_registration(detections, stars[0], images[0].shape)
                c, t = model['metrics']['control'], model['metrics']['training']
                if exploratory_registration and not model['model_usable']:
                    # FR : Ce choix explicite conserve l'échec du contrôle strict.
                    # Le recalage faible reste exploratoire et rend le lot partiel.
                    # EN: This opt-in retains the failed strict-control result.
                    # Weak registration stays exploratory and makes coverage partial.
                    weak = t['matches'] >= 3 and c['matches'] >= 1 and c['max_pixels'] <= 1.5
                    model.update(model_usable=bool(weak), exploratory_only=bool(weak),
                        limitation='weak_spatial_control_not_full_field_or_absolute_qualification')
            model['reference_frame_id'] = ref_id
            models[fid] = model
        refused = [fid for fid, model in models.items() if not model['model_usable']]
        if refused:
            raise ValueError('Recalage refusé pour '+', '.join(refused))
    except ValueError as exc:
        for profile in ['point', 'diffuse', 'shift_stack']:
            diagnostics[profile] = dict(status='unavailable', reason=str(exc), limit_details=getattr(exc, 'details', None))
        # FR : Garder le refus de recalage pour la recherche profonde demandée.
        # EN: Preserve registration refusal for an explicitly requested deep search.
        if not enable_shift_stack:
            diagnostics['shift_stack'] = dict(status='not_requested', reason='Recherche profonde séparée, activation explicite requise.')
        return dict(status=early_status, candidates=candidates, diagnostics=diagnostics, frames_models=models)
    model_list = [models[fid] for fid in frame_ids]
    weak_registration = any(m.get('exploratory_only') for m in model_list)
    yy, xx = np.indices((h, w), dtype=float)
    reference_grid = np.column_stack((2*xx.ravel()+.5, 2*yy.ravel()+.5))
    geometric = np.ones(h*w, dtype=bool)
    # FR : Garder l'intersection des champs, avec une marge de 16 pixels natifs.
    # Ce masque géométrique ne remplace pas le masque des pixels saturés.
    # EN: Keep the common field with a margin of 16 native pixels.
    # This geometric mask does not replace the saturated-pixel mask.
    for model in model_list:
        native = _inverse(reference_grid, model)
        geometric &= (native >= 16).all(axis=1) & (native < [2*w-16, 2*h-16]).all(axis=1)
    common_area = dict(reference_reduced_pixels=int(geometric.sum()),
        reference_reduced_shape=[h, w], fraction_of_reference=float(geometric.mean()),
        mask='inverse rigid fields with native margin 16; saturation separately excluded',
        full_field_registration_controlled=not weak_registration)
    for profile in ['point', 'diffuse']:
        try:
            catalogues, selections, excluded = [], [], []
            for plane, model in zip(planes, model_list):
                detections, selection = detect_features(plane, profile)
                native = _map(2*np.asarray(detections).reshape(-1, 2)+.5, model)
                keep = np.isfinite(native).all(axis=1)
                for other in model_list:
                    p = _inverse(native, other)
                    keep &= (p >= 16).all(axis=1) & (p < [2*w-16, 2*h-16]).all(axis=1)
                catalogues.append((native[keep]-.5)/2)
                selections.append(selection)
                excluded.append(int((~keep).sum()))
            tracks, stats = associate_tracks(catalogues, times, profile)
            for track in tracks:
                points = []
                for p in track['points']:
                    # FR : Conserver deux repères : centre natif mesuré et position
                    # dans le champ commun pour l'affichage et l'association.
                    # EN: Keep two frames: the measured native center and its
                    # common-field position for display and association.
                    i = p['frame_index']
                    ref = 2*np.array([p['x'], p['y']])+.5
                    native = _inverse([ref], model_list[i])[0]
                    points.append(dict(frame_id=frame_ids[i], x=float(native[0]), y=float(native[1]),
                        aligned_x=float(ref[0]), aligned_y=float(ref[1]), time_seconds=float(times[i]),
                        position_kind='native_centroid_mapped_rigidly'))
                candidates.append(dict(kind=profile, review_status='unreviewed_not_a_discovery',
                    reasons=['Association linéaire exploratoire sur centres mesurés dans les pixels natifs.'],
                    points=points, velocity_pixels_per_declared_second=(2*np.asarray(track['velocity_pixels_per_declared_second'])).tolist(),
                    rms_native_pixels=2*track['rms_pixels'], detection=track))
            diagnostics[profile] = dict(status='complete', selections=selections,
                overlap_excluded_per_frame=excluded, association=stats, candidate_count=len(tracks),
                area_description='intersection des champs inverses, marge native 16 pixels',
                geometric_coverage=common_area, self_subtraction=False, reference_frame_id=frame_ids[0],
                weak_registration=weak_registration)
        except ValueError as exc:
            diagnostics[profile] = dict(status='unavailable', reason=str(exc), limit_details=getattr(exc, 'details', None))
    if not enable_shift_stack:
        # FR : « Complet » concerne seulement les recherches demandées et leur
        # domaine configuré ; aucun taux de récupération n'est déduit.
        # EN: Complete covers only requested, configured searches; it does not
        # imply a measured moving-object recovery rate.
        complete = all(d['status'] == 'complete' for d in diagnostics.values()) and not weak_registration
        diagnostics['shift_stack'] = dict(status='not_requested', reason='Recherche profonde séparée, activation explicite requise.')
        any_success = bool(streak_frames) or any(d['status'] == 'complete' for d in diagnostics.values())
        return dict(status='analysed' if complete else 'partial' if any_success else 'refused',
            candidates=candidates, diagnostics=diagnostics, frames_models=models,
            processing_parameters=PROCESSING_PARAMETERS, shift_stack_requested=False,
            clock_qualified=False, absolute_astrometry_qualified=False, scientific_submission_certified=False)
    try:
        warped = [_aligned_plane(plane, model) for plane, model in zip(planes, model_list)]
        # FR : La médiane atténue les étoiles fixes, mais peut aussi effacer
        # un mobile lent. La grille de vitesses reste bornée et fixée.
        # EN: The median suppresses fixed stars but may also attenuate slow
        # movers. The velocity grid stays bounded and fixed.
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            reference = np.nanmedian(np.asarray(warped), axis=0)
        residuals = [p-reference for p in warped]
        grid = PROCESSING_PARAMETERS['shift_stack_grid_reduced_pixels_per_second']
        peaks, stats = shift_stack(residuals, times, grid)
        for peak in peaks:
            velocity = np.asarray(peak.get('velocity_pixels_per_declared_second', peak.get('velocity')))
            if velocity.shape != (2,) or np.linalg.norm(velocity) == 0:
                continue
            origin = np.asarray(peak['position_at_epoch_pixels'])
            points = []
            for i, model in enumerate(model_list):
                # FR : Ces positions suivent un modèle collectif ; elles ne
                # constituent pas autant de détections indépendantes.
                # EN: These positions follow a collective model; they are not
                # independent detections in each individual frame.
                ref = 2*(origin+(times[i]-times[0])*velocity)+.5
                native = _inverse([ref], model)[0]
                points.append(dict(frame_id=frame_ids[i], x=float(native[0]), y=float(native[1]),
                    aligned_x=float(ref[0]), aligned_y=float(ref[1]), time_seconds=float(times[i]),
                    position_kind='predicted_from_resampled_collective_proposal'))
            candidates.append(dict(kind='shift_stack', review_status='unreviewed_not_a_discovery',
                reasons=['Proposition collective sur images rééchantillonnées ; positions prédites, à mesurer séparément.',
                    'Référence médiane susceptible d’atténuer les mouvements lents ; grille limitée.'],
                points=points, velocity_pixels_per_declared_second=(2*velocity).tolist(), detection=peak))
        diagnostics['shift_stack'] = dict(status='complete' if stats['search_complete'] else 'partial', search=stats, grid=grid,
            pixel_measurements_native=False, median_self_subtraction_risk=True,
            candidate_count=sum(c['kind'] == 'shift_stack' for c in candidates))
    except ValueError as exc:
        diagnostics['shift_stack'] = dict(status='unavailable', reason=str(exc), limit_details=getattr(exc, 'details', None))
    complete = all(d['status'] == 'complete' for d in diagnostics.values()) and not weak_registration
    return dict(status='analysed' if complete else 'partial', candidates=candidates, diagnostics=diagnostics, frames_models=models,
        processing_parameters=PROCESSING_PARAMETERS, clock_qualified=False,
        absolute_astrometry_qualified=False, scientific_submission_certified=False)


def process_window_exploratory(images, times_seconds, frame_ids, *, metadata=None):
    """FR : Activer le recalage faible ; conserver les critères stricts.

    EN: Opt-in weak registration; strict criteria are still recorded unchanged.
    """
    return process_window(images, times_seconds, frame_ids, metadata=metadata, exploratory_registration=True)


def process_window_deep(images, times_seconds, frame_ids, *, metadata=None):
    """FR : Activer explicitement la recherche profonde sur une grille bornée.

    EN: Explicit bounded deep search; not the default archive survey.
    """
    return process_window(images, times_seconds, frame_ids, metadata=metadata, enable_shift_stack=True)


def process_window_exploratory_deep(images, times_seconds, frame_ids, *, metadata=None):
    """FR : Associer les deux options explicites. EN: Combine both opt-in modes."""
    return process_window(images, times_seconds, frame_ids, metadata=metadata,
        exploratory_registration=True, enable_shift_stack=True)


# FR : Le chargeur lit ces capacités avant tout tableau de pixels.
# EN: The loader reads these declarations before opening any pixel array.
for _processor in (process_window, process_window_exploratory,
                   process_window_deep, process_window_exploratory_deep):
    _processor.archive_load_capabilities = dict(
        maximum_frames=PROCESSING_PARAMETERS['window_max_frames'],
        maximum_native_pixels=PROCESSING_PARAMETERS['maximum_native_pixels'],
        minimum_axis=64, require_even=True, require_common_shape=True)
