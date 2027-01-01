# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Capacité diagnostique avant plafond, sans nouvelle paire admise.
EN: Diagnostic capacity before the cap, without new admitted pairs. A graph
witness proves a combinatorial possibility, not physical stellar identity,
spatial coverage, a common rigid transform or a qualified registration.
"""
import heapq

import numpy as np
from scipy.spatial import cKDTree

from .registration import PARAMETERS, CRITERIA, triangles
from .catalogue_pairing import read_catalogue, unique_mutual_votes
from .vote_feasibility import matching_certificate


def check_certificate(graph, certificate):
    """FR : Vérifier témoin et couverture sans chercher un autre optimum.
    EN: Check witness and cover without searching for another optimum. Equal
    sizes bound the optimum from below and above independently of traversal.
    """
    g = np.asarray(graph, dtype=bool)
    pairs = certificate['witness']
    left, right = certificate['cover_source'], certificate['cover_reference']
    k = certificate['cardinality']
    if (type(k) is not int or k < 0 or len(pairs) != k
            or len({i for i, j in pairs}) != k or len({j for i, j in pairs}) != k
            or any(type(i) is not int or type(j) is not int
                   or not 0 <= i < g.shape[0] or not 0 <= j < g.shape[1]
                   or not g[i, j] for i, j in pairs)
            or any(type(i) is not int or not 0 <= i < g.shape[0] for i in left)
            or any(type(j) is not int or not 0 <= j < g.shape[1] for j in right)
            or len(set(left)) != len(left) or len(set(right)) != len(right)
            or len(left) + len(right) != k
            or any(i not in left and j not in right for i, j in zip(*np.nonzero(g)))):
        raise ValueError('Certificat refusé. / Certificate refused.')
    return True


def replay_pair(source, reference, saved, trace, saved_positive):
    """FR : Rejouer le tas gelé et accumuler une union booléenne bornée.
    EN: Replay the frozen heap and accumulate a bounded Boolean union. Native
    pixels, 80 centres, length-vector radius 2 and the 1000-candidate heap stay
    unchanged. Counting all compatibility edges does not enlarge that heap.
    """
    arrays = []
    for values in (source, reference):
        p = np.asarray(values, dtype=float)
        if p.ndim != 2 or p.shape[1] != 2 or not np.isfinite(p).all():
            raise ValueError('Centres finis requis. / Finite centres required.')
        arrays.append(p[:PARAMETERS['triangle_brightest']])
    a, b = arrays

    def available(points):
        return (triangles(points) if len(points) >= 3 else
                (np.empty((0, 3)), np.empty((0, 3), dtype=int), np.empty(0)))

    la, ia, sa = available(a)
    lb, ib, sb = available(b)
    graph = np.zeros((len(a), len(b)), dtype=bool)
    votes = np.zeros(graph.shape, dtype=np.int64)
    before_a = np.zeros(len(a), dtype=np.int64)
    before_b = np.zeros(len(b), dtype=np.int64)
    heap, seen = [], 0
    limit = PARAMETERS['max_hypotheses']
    radius = PARAMETERS['triangle_tolerance_pixels']
    if len(la) and len(lb):
        tree = cKDTree(lb)
        for i, lengths in enumerate(la):
            for j in tree.query_ball_point(lengths, r=radius):
                distance = float(np.linalg.norm(lengths - lb[j]))
                if distance > radius or sa[i] != sb[j]:
                    continue
                seen += 1
                # FR : L'union ignore les poids, pas la compatibilité.
                # EN: The union ignores weights, not compatibility.
                graph[ia[i], ib[j]] = True
                np.add.at(before_a, ia[i], 1)
                np.add.at(before_b, ib[j], 1)
                key = (-distance, -i, -int(j))
                if len(heap) < limit:
                    heapq.heappush(heap, key)
                elif key > heap[0]:
                    heapq.heapreplace(heap, key)
    kept = sorted((-d, -i, -j) for d, i, j in heap)
    for _, i, j in kept:
        np.add.at(votes, (ia[i], ib[j]), 1)
    pairs, ambiguous = unique_mutual_votes(votes)
    if (not np.array_equal(votes, np.asarray(saved['votes']))
            or seen != saved['compatible_edges_seen']
            or len(kept) != saved['triangles_used']
            or (seen > limit) != saved['cap_hit']
            or [list(p) for p in pairs] != saved['pairs']
            or ambiguous != saved['ambiguous_source']):
        raise ValueError('Votes historiques non reproduits. / Historical votes not reproduced.')
    if (trace['compatible_edges_seen'] != seen or trace['triangles_used'] != len(kept)
            or trace['cap_hit'] != (seen > limit)
            or trace.get('votes_reproduced_exactly') is not True):
        raise ValueError('Trace historique incohérente. / Inconsistent historical trace.')
    for side, total, before, after in (
            ('source', len(source), before_a, votes.sum(axis=1)),
            ('reference', len(reference), before_b, votes.sum(axis=0))):
        rows = trace[side]
        if len(rows) != total or [r['index'] for r in rows] != list(range(total)):
            raise ValueError('Indices de trace incohérents. / Inconsistent trace indices.')
        for i, row in enumerate(rows):
            if i >= len(before):
                if row.get('cause') != 'outside_centre_cap':
                    raise ValueError('Limite des centres incohérente. / Inconsistent centre cap.')
            elif (row['support_before_cap'] != int(before[i])
                  or row['support_after_cap'] != int(after[i])):
                raise ValueError('Incidences non reproduites. / Incidences not reproduced.')

    after_graph = votes > 0
    before = matching_certificate(graph)
    after = matching_certificate(after_graph)
    check_certificate(graph, before)
    check_certificate(after_graph, after)
    check_certificate(after_graph, saved_positive)
    bound = min(int((before_a > 0).sum()), int((before_b > 0).sum()))
    if (saved_positive != after or np.any(after_graph & ~graph)
            or not after['cardinality'] <= before['cardinality'] <= bound):
        raise ValueError('Inclusion ou bornes incohérentes. / Inconsistent inclusion or bounds.')
    required = CRITERIA['min_training'] + CRITERIA['min_control']
    return dict(before_graph=graph.astype(int).tolist(), before_certificate=before,
                after_certificate=after, before_marginal_bound=bound,
                capacity_gain=before['cardinality'] - after['cardinality'],
                required_pairs=required, necessary_count_possible=before['cardinality'] >= required,
                decision=('count_possible_not_admitted' if before['cardinality'] >= required
                          else 'insufficient_same_centres_and_compatibility'),
                votes_reproduced_exactly=True, incidences_reproduced_exactly=True,
                after_graph_subset_before=True, certificates_checked=True,
                compatible_triangle_pairs=seen, retained_triangle_pairs=len(kept), cap_hit=seen > limit,
                proof_witness_is_not_an_admitted_pairing=True,
                fit_performed=False, pairing_admitted=False, physical_identity_established=False,
                spatial_coverage_established=False, COM01_gate_passed=False)


def diagnose_catalogues(catalogues, previous, trace, feasibility):
    """FR : Garder référence, absences et résultats historiques.
    EN: Retain the reference, absent comparisons and historical outcomes. No
    fit routine, profile selection or moving-object search is called here.
    """
    data = [read_catalogue(c) for c in catalogues]
    expected = ('gar-catalogue-pairing-all-1', 'gar-triangle-budget-trace-1',
                'gar-vote-feasibility-1')
    reports = (previous, trace, feasibility)
    if tuple(r.get('schema') for r in reports) != expected:
        raise ValueError('Rapports REG-04/05/06 requis. / REG-04/05/06 reports required.')
    ref = previous['reference_epoch']
    if (type(ref) is not int or not 0 <= ref < len(data)
            or any(r['reference_epoch'] != ref for r in reports)
            or any([e['epoch'] for e in r['epochs']] != list(range(len(data))) for r in reports)
            or any(row[2] != data[ref][2] for row in data)):
        raise ValueError('Référence ou ordre incohérent. / Inconsistent reference or order.')
    result = dict(schema='gar-precap-capacity-1', reference_epoch=ref, epochs=[],
                  fit_performed=False, pairing_admitted=False, old_results_replaced=False,
                  COM01_gate_passed=False, thresholds_changed=False, cap_changed=False)
    for old, traced, feas in zip(*(r['epochs'] for r in reports)):
        record = dict(epoch=old['epoch'], saved_status=old['status'])
        if 'assignment' not in old:
            if (traced['status'] != 'not_traced_no_saved_matrix'
                    or feas['status'] != 'not_analyzed_no_saved_matrix'):
                raise ValueError('Absence incohérente. / Inconsistent absence.')
            result['epochs'].append(dict(record, status='not_examined_no_saved_matrix'))
            continue
        if traced['status'] != 'exact_replay' or feas['status'] != 'feasibility_assessed':
            raise ValueError('Prérequis incomplet. / Incomplete prerequisite.')
        diagnosed = replay_pair(data[old['epoch']][0], data[ref][0], old['assignment'],
                                traced['trace'], feas['analysis']['positive_graph'])
        if diagnosed['before_marginal_bound'] != feas['before_cap_marginal_bound']:
            raise ValueError('Borne historique incohérente. / Inconsistent historical bound.')
        result['epochs'].append(dict(record, status='capacity_certified', diagnosis=diagnosed))
    return dict(result, status='diagnostic_complete')
