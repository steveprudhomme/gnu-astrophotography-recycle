# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Trier des preuves enregistrées, sans image ni nouvel ajustement.
EN: Sort recorded evidence without images or new fitting. Saved models belong
to one window. Counts, catalogue positions and model metrics have different
scopes; none of them independently proves stellar identity or clock accuracy.
"""
import math

from .registration import CRITERIA, PARAMETERS
from .catalogue_pairing import read_catalogue

GATES = {
    'min_training': ('training', 'matches', 'ge', True, None),
    'min_control': ('control', 'matches', 'ge', True, None),
    'median_max_pixels': ('control', 'median_pixels', 'le', False, None),
    'p95_max_pixels': ('control', 'p95_pixels', 'le', False, None),
    'min_grid_cells': ('control', 'grid_cells_occupied', 'ge', True, 9),
    'required_quadrants': ('control', 'quadrants_occupied', 'eq', True, 4),
}


def catalogue_evidence(catalogue):
    """FR : Répartition des centres conservés, pas des contrôles appariés.
    EN: Distribution of retained centres, not matched controls. Use native,
    zero-based pixels, with the historical first-80-centre limit unchanged.
    """
    points, _, shape = read_catalogue(catalogue)
    p = points[:PARAMETERS['triangle_brightest']]
    h, w = shape
    cells = {(int(3*y/h), int(3*x/w)) for x, y in p}
    quadrants = {(bool(y >= h/2), bool(x >= w/2)) for x, y in p}
    return dict(status='positions_retained', profile=catalogue.get('profile', 'unspecified'),
                measured_count=len(points), considered_count=len(p),
                grid_cells=len(cells), quadrants=len(quadrants),
                count_and_spread_possible=(len(p) >= CRITERIA['min_training'] + CRITERIA['min_control']
                    and len(cells) >= CRITERIA['min_grid_cells']
                    and len(quadrants) == CRITERIA['required_quadrants']),
                coverage_scope='all_retained_centres_not_matched_controls',
                controls_qualified=False, paired_count=None)


def catalogue_index(report, manifest, manifest_sha256):
    """FR : Rattacher seulement les empreintes primaires explicitement connues.
    EN: Link only explicitly known primary-HDU hashes. Observation paths are
    labels and are never opened, resolved or inspected by this function.
    """
    if (report.get('schema') != 'gar-reg02-results-1' or report.get('complete') is not True
            or report.get('manifest_sha256') != manifest_sha256
            or manifest.get('schema') != 'gar-reg02-input-1'):
        raise ValueError('Provenance REG-02 requise. / REG-02 provenance required.')
    frames, epochs = manifest['frames'], report['epochs']
    if (len(frames) != 8 or len(epochs) != 8
            or [e['epoch'] for e in frames] != list(range(8))
            or [e['epoch'] for e in epochs] != list(range(8))):
        raise ValueError('Huit catalogues ordonnés requis. / Eight ordered catalogues required.')
    result = {}
    for frame, epoch in zip(frames, epochs):
        sha = frame['sha256']
        if (not isinstance(sha, str) or len(sha) != 64
                or any(c not in '0123456789abcdef' for c in sha)
                or epoch['input_sha256'] != sha or frame['shape'] != epoch['local']['shape']
                or sha + ':0' in result):
            raise ValueError('Identité ou dimensions incohérentes. / Inconsistent identity or dimensions.')
        result[sha + ':0'] = catalogue_evidence(epoch['local'])
    return result


def model_evidence(model, frame_id, reference_id, is_reference):
    """FR : Vérifier six métriques et le contexte, sans revalider la matrice.
    EN: Check six metrics and context without revalidating the matrix. Missing
    values remain unknown; malformed values never turn into passing zeroes.
    """
    result = dict(status='unknown', eligible_for_preparation=False, gates={}, reasons=[],
                  full_catalogue_count=None, fit_performed=False, matrix_revalidated=False)
    if model is None:
        return dict(result, reasons=['saved_model_missing'])
    if not isinstance(model, dict):
        return dict(result, status='malformed', reasons=['saved_model_not_object'])
    reasons = result['reasons']
    if model.get('reference_frame_id') != reference_id:
        reasons.append('reference_binding_missing_or_different')
    if model.get('units') != 'native_pixels':
        reasons.append('native_units_missing_or_different')
    bad_flags = any(k in model and type(model[k]) is not bool for k in (
        'model_usable', 'strict_criteria_passed', 'exploratory_only', 'reference_identity'))
    if bad_flags:
        reasons.append('malformed_boolean_flag')
    if is_reference:
        if (frame_id != reference_id or model.get('reference_identity') is not True
                or 'metrics' in model or model.get('model_usable') is not True
                or model.get('strict_criteria_passed') is True
                or model.get('exploratory_only') is True):
            reasons.append('identity_reference_not_declared_consistently')
        return dict(result, status='reference_identity' if not reasons else 'unknown',
                    eligible_for_preparation=not reasons,
                    identity_is_not_a_successful_control=True)
    if model.get('reference_identity') is True:
        reasons.append('identity_on_nonreference_frame')
    for name, (group, key, comparison, integer, ceiling) in GATES.items():
        group_data = model.get('metrics', {}).get(group, {}) if isinstance(model.get('metrics', {}), dict) else {}
        value = group_data.get(key) if isinstance(group_data, dict) else None
        valid = (type(value) is int if integer else type(value) in (int, float))
        try:
            valid = valid and math.isfinite(value) and value >= 0 and (ceiling is None or value <= ceiling)
        except (TypeError, OverflowError):
            valid = False
        threshold = CRITERIA[name]
        passed = valid and (value >= threshold if comparison == 'ge' else
                            value <= threshold if comparison == 'le' else value == threshold)
        result['gates'][name] = dict(status=('unknown' if value is None else 'malformed')
                                    if not valid else 'pass' if passed else 'fail',
                                    observed=value if valid else None, required=threshold)
    states = [g['status'] for g in result['gates'].values()]
    if all(s in ('pass', 'fail') for s in states):
        t = result['gates']['min_training']['observed']
        c = result['gates']['min_control']['observed']
        result['saved_matched_pair_count'] = t + c
        if result['gates']['p95_max_pixels']['observed'] < result['gates']['median_max_pixels']['observed']:
            reasons.append('inconsistent_residual_quantiles')
    # FR : Vérifier uniquement la partition enregistrée, sans en choisir une.
    # EN: Check only the saved partition; do not choose one.
    train, control = model.get('training_indices'), model.get('control_indices')
    partition = all(isinstance(v, list) and all(type(i) is int and i >= 0 for i in v)
                    and len(set(v)) == len(v) for v in (train, control))
    partition = partition and not set(train) & set(control)
    if partition and all(s in ('pass', 'fail') for s in states):
        partition = len(train) >= t and len(control) >= c
    if not partition:
        reasons.append('saved_disjoint_partition_missing_or_invalid')
    if (model.get('model_usable') is not True or model.get('strict_criteria_passed') is not True
            or model.get('exploratory_only') is True):
        reasons.append('strict_flags_not_satisfied')
    eligible = all(s == 'pass' for s in states) and not reasons
    status = ('saved_strict_evidence' if eligible else 'malformed' if 'malformed' in states or bad_flags
              else 'unknown' if 'unknown' in states else 'saved_evidence_refused')
    return dict(result, status=status, eligible_for_preparation=eligible,
                saved_partition_valid=bool(partition), recorded_model_usable=model.get('model_usable'),
                recorded_strict_criteria_passed=model.get('strict_criteria_passed'),
                exploratory_only=model.get('exploratory_only', False))


def assess_window(window, context, catalogues=None):
    """FR : Ne pas transporter un modèle vers une autre fenêtre.
    EN: Never transfer a model into another window. The first frame is the
    saved reference of this archive schema; its identity is not a sixth-gate test.
    """
    catalogue_map = {} if catalogues is None else catalogues
    ids = window.get('frame_ids')
    if (not isinstance(window.get('window_id'), str) or not window['window_id']
            or not isinstance(window.get('session_id'), str) or not window['session_id']
            or not isinstance(ids, list) or not ids
            or any(not isinstance(v, str) or not v for v in ids) or len(set(ids)) != len(ids)):
        raise ValueError('Identités de fenêtre invalides. / Invalid window identities.')
    models = window.get('frames_models', {})
    if not isinstance(models, dict) or set(models) - set(ids):
        raise ValueError('Modèles hors contexte. / Models outside context.')
    frames = []
    for index, fid in enumerate(ids):
        frames.append(dict(frame_id=fid, saved_model=model_evidence(models.get(fid), fid, ids[0], index == 0),
            catalogue=catalogue_map.get(fid, dict(status='positions_not_retained_in_selected_reports',
                measured_count=None, considered_count=None, grid_cells=None, quadrants=None)),
            catalogue_and_saved_model_profiles_are_distinct=True))
    eligible = len(ids) == 8 and all(f['saved_model']['eligible_for_preparation'] for f in frames)
    return dict(context=context, window_id=window['window_id'], session_id=window['session_id'],
                frame_ids=ids.copy(), reference_frame_id=ids[0], frames=frames,
                status='prepared_evidence' if eligible else 'not_prepared',
                eligible_for_preparation=eligible,
                reason='saved_context_passes' if eligible else 'eight_frames_and_saved_strict_evidence_required',
                fit_performed=False, copy_availability='not_rechecked',
                session_metadata_revalidated=False, clock_qualified=False, absolute_astrometry_qualified=False)


def summarize_windows(records):
    """FR : Premier contexte/identifiant admissible, sans score de mobile.
    EN: First eligible context/identifier, without a moving-object score.
    Duplicate frame selections retain their contexts without merging metrics.
    """
    ordered = sorted(records, key=lambda r: (r['context'], r['window_id']))
    keys = [(r['context'], r['window_id']) for r in ordered]
    if len(set(keys)) != len(keys):
        raise ValueError('Contexte répété. / Repeated context.')
    candidates, seen = [], set()
    for record in ordered:
        if record.get('eligible_for_preparation') is not True:
            continue
        identity = (record['session_id'], tuple(record['frame_ids']))
        if identity not in seen:
            candidates.append(record)
            seen.add(identity)
    chosen = candidates[0] if candidates else None
    selection = (dict(context=chosen['context'], window_id=chosen['window_id'],
        session_id=chosen['session_id'], frame_ids=chosen['frame_ids'],
        reference_frame_id=chosen['reference_frame_id'],
        basis='six_saved_gates_flags_binding_partition_not_new_registration',
        next_contract_required=True, copy_and_metadata_recheck_required=True)
        if chosen else None)
    return dict(schema='gar-window-readiness-1', status='preparatory_selection' if selection else 'no_selection',
        windows=ordered, proposed_selection=selection,
        eligible_unique_windows=len(candidates), records_accounted_for=len(ordered),
        selection_rule='lexical_context_then_window_id',
        COM01_executed=False, fit_performed=False, new_candidate_search=False,
        historical_results_replaced=False, observations_requalified=False)
