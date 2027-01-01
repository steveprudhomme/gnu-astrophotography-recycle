# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Recalage de paires déclarées, avec témoins exclus du calcul.

EN: Register declared pairs with controls excluded from fitting. This internal
experimental component does not detect or match stars and does not prove that
externally supplied identities are correct. Coordinates use native pixels.
"""
from copy import deepcopy
import numpy as np
from .registration import CRITERIA, PARAMETERS, metrics, rigid_fit


def count_bound(training_count, control_count):
    """FR : Borne nécessaire, jamais une admission. EN: Necessary bound, never acceptance."""
    if any(type(n) is not int or n < 0 for n in (training_count, control_count)):
        raise ValueError('Effectif entier positif ou nul requis. / Nonnegative integer count required.')
    minimum = CRITERIA['min_training'] + CRITERIA['min_control']
    total = training_count + control_count
    return dict(total_detections=total, minimum_total=minimum,
                any_partition_possible=total >= minimum,
                recorded_partition_possible=training_count >= CRITERIA['min_training']
                    and control_count >= CRITERIA['min_control'],
                model_qualified=False, sufficient_condition=False)


def assess_saved_indices(model):
    """FR : Borne sur une partition enregistrée complète, pas sur tout le ciel.
    EN: Bound a complete recorded partition, not every star in the sky. The
    producer's provenance must establish completeness; this cannot be inferred
    from an arbitrary pair of index lists alone.
    """
    if not isinstance(model, dict):
        raise ValueError('Modèle JSON requis. / JSON model required.')
    if model.get('reference_identity') is True:
        return dict(status='reference_identity_not_independent_test', model_qualified=False)
    keys = ('training_indices', 'control_indices')
    if any(k not in model for k in keys):
        return dict(status='unknown_missing_indices', model_qualified=False)
    groups = [model[k] for k in keys]
    if any(not isinstance(g,list) or any(type(i) is not int or i < 0 for i in g) for g in groups):
        raise ValueError('Indices invalides. / Invalid indices.')
    combined = groups[0] + groups[1]
    if len(set(combined)) != len(combined):
        raise ValueError('Indices partagés ou répétés. / Shared or repeated indices.')
    if set(combined) != set(range(len(combined))):
        raise ValueError('Partition incomplète. / Incomplete partition.')
    bound = count_bound(*map(len, groups))
    return dict(status='not_excluded_by_counts_only' if bound['any_partition_possible']
                else 'blocked_any_partition', bound=bound, model_qualified=False,
                conditional_on_complete_recorded_partition=True)


def _group(rows, shape):
    """FR : Vérifier identités, unités implicites et domaine. EN: Check identities and pixel domain."""
    if not isinstance(rows, list):
        raise ValueError('Liste de paires requise. / Pair list required.')
    sources, targets, source_ids, target_ids = [], [], [], []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {'source_id', 'reference_id', 'source', 'reference'}:
            raise ValueError('Paire mal formée. / Malformed pair.')
        for key, dest in [('source_id', source_ids), ('reference_id', target_ids)]:
            if not isinstance(row[key], str) or not row[key].strip():
                raise ValueError('Identité textuelle requise. / Text identity required.')
            dest.append(row[key])
        for key, dest in [('source', sources), ('reference', targets)]:
            value = row[key]
            if (not isinstance(value, (list, tuple)) or len(value) != 2 or
                    any(type(n) not in (int, float) or not np.isfinite(n) for n in value)):
                raise ValueError('Position finie requise. / Finite position required.')
            if not (0 <= value[0] < shape[1] and 0 <= value[1] < shape[0]):
                raise ValueError('Position hors image. / Position outside image.')
            dest.append(value)
    return (np.asarray(sources, dtype=float).reshape(-1, 2),
            np.asarray(targets, dtype=float).reshape(-1, 2), source_ids, target_ids)


def fit_controlled(training_pairs, control_pairs, shape):
    """FR : Ajuster une seule fois, puis contrôler sans modifier le modèle.

    Les listes sont fixées avant appel. Identités et coordonnées doivent être
    uniques dans chaque image, y compris entre apprentissage et contrôle.
    EN: Fit once, then check without changing the model. Lists must be fixed
    before this call. Identities and positions must be unique in each image,
    including across training and control. No rejection or refinement uses
    controls. Acceptance is conditional on the supplied pair identities.
    """
    if (not isinstance(shape, (list, tuple)) or len(shape) != 2 or
            any(type(n) is not int or n <= 0 for n in shape)):
        raise ValueError('Dimensions entières requises. / Integer image dimensions required.')
    a, b, ai, bi = _group(training_pairs, shape)
    c, d, ci, di = _group(control_pairs, shape)
    for ids in (ai + ci, bi + di):
        if len(set(ids)) != len(ids):
            raise ValueError('Identités répétées ou partagées. / Repeated or shared identities.')
    for coords in (np.concatenate([a, c]), np.concatenate([b, d])):
        if len(np.unique(coords, axis=0)) != len(coords):
            raise ValueError('Positions répétées ou partagées. / Repeated or shared positions.')
    result = dict(schema='gar-controlled-registration-1', units='native_pixels',
                  criteria=deepcopy(CRITERIA), bound=count_bound(len(a), len(c)),
                  model_usable=False, fit_performed=False, rotation_matrix=None,
                  translation_pixels=None, absolute_astrometry_qualified=False,
                  clock_qualified=False, pair_identities_independently_verified=False)
    if not result['bound']['recorded_partition_possible']:
        return dict(result, status='blocked', reason='insufficient_pairs_before_fit')
    # FR : Refuser les géométries dégénérées avant tout ajustement.
    # EN: Refuse degenerate geometry before any fit.
    if any(np.linalg.matrix_rank(x - x.mean(axis=0)) < 2 for x in (a, b, c, d)):
        return dict(result, status='blocked', reason='collinear_pairs')
    spread = metrics(c, np.zeros_like(c), shape)
    if (spread['grid_cells_occupied'] < CRITERIA['min_grid_cells'] or
            spread['quadrants_occupied'] != CRITERIA['required_quadrants']):
        return dict(result, status='blocked', reason='insufficient_control_coverage')
    rotation, translation = rigid_fit(a, b)
    if not np.isfinite(rotation).all() or not np.isfinite(translation).all():
        raise ValueError('Modèle non fini. / Nonfinite model.')
    stats = {'training': metrics(a, a @ rotation.T + translation - b, shape),
             'control': metrics(c, c @ rotation.T + translation - d, shape)}
    # FR : Les six règles historiques restent les seules portes numériques.
    # EN: The six historical rules remain the only numerical acceptance gates.
    t, v = stats['training'], stats['control']
    # FR : Compter les associations dans le rayon historique, sans enlever
    # les mauvais témoins des statistiques d'erreur.
    # EN: Count pairs inside the historical radius, but retain bad controls
    # in every error statistic; do not hide an outlier by clipping.
    for group, source, target in [('training', a, b), ('control', c, d)]:
        stats[group]['evaluated_pairs'] = len(source)
        stats[group]['matches'] = int((np.linalg.norm(source @ rotation.T + translation - target, axis=1)
                                       <= PARAMETERS['match_radius_pixels']).sum())
    gates = dict(training=t['matches'] >= CRITERIA['min_training'],
                 control=v['matches'] >= CRITERIA['min_control'],
                 median=v['median_pixels'] <= CRITERIA['median_max_pixels'],
                 p95=v['p95_pixels'] <= CRITERIA['p95_max_pixels'],
                 cells=v['grid_cells_occupied'] >= CRITERIA['min_grid_cells'],
                 quadrants=v['quadrants_occupied'] == CRITERIA['required_quadrants'])
    accepted = all(gates.values())
    return dict(result, status='accepted_conditional_on_pairs' if accepted else 'refused',
                reason='six_gates_pass' if accepted else 'control_error',
                model_usable=accepted, fit_performed=True, gates=gates, metrics=stats,
                rotation_matrix=rotation.tolist(), translation_pixels=translation.tolist())
