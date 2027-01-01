# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Oracles indépendants et refus. EN: Independent oracles and refusals."""
from copy import deepcopy
from itertools import product
from unittest.mock import patch

import numpy as np
import pytest

from gar import precap_capacity as capacity
from gar.registration import PARAMETERS, CRITERIA, triangles
from gar.catalogue_pairing_all import geometric_pairs_all
from gar.triangle_budget_trace import trace_pair
from gar.vote_feasibility import matching_certificate


def oracle_size(graph):
    """FR : Énumérer sans chemin augmentant. EN: Enumerate without augmenting paths."""
    def visit(i, used):
        if i == len(graph):
            return 0
        return max([visit(i + 1, used)] +
                   [1 + visit(i + 1, used | {j}) for j, edge in enumerate(graph[i])
                    if edge and j not in used])
    return visit(0, set())


def oracle_graph(a, b):
    """FR : Comparer tous les couples sans arbre ni tas.
    EN: Compare every triangle pair without a tree or heap. The official
    triangle filters remain shared, while traversal and cap selection differ.
    """
    la, ia, sa = a
    lb, ib, sb = b
    candidates = []
    graph = np.zeros((80, 80), dtype=bool)
    for i, x in enumerate(la):
        for j, y in enumerate(lb):
            distance = float(np.sqrt(sum((x - y) ** 2)))
            if distance <= 2 and sa[i] == sb[j]:
                candidates.append((distance, i, j))
                for source, target in zip(ia[i], ib[j]):
                    graph[source, target] = True
    votes = np.zeros((80, 80), dtype=int)
    for _, i, j in sorted(candidates)[:1000]:
        for source, target in zip(ia[i], ib[j]):
            votes[source, target] += 1
    return graph, votes


def saved_inputs(a, b, triangle_data=None):
    """FR : Préparer les seuls rapports fictifs. EN: Prepare fictional reports only."""
    if triangle_data is None:
        saved = geometric_pairs_all(a, b)
        trace = trace_pair(a, b, saved)
    else:
        with patch('gar.catalogue_pairing_all.triangles', side_effect=triangle_data):
            saved = geometric_pairs_all(a, b)
        with patch('gar.triangle_budget_trace.triangles', side_effect=triangle_data):
            trace = trace_pair(a, b, saved)
    return saved, trace, matching_certificate(np.asarray(saved['votes']) > 0)


def test_all_small_graph_certificates_and_marginal_collision():
    for bits in product((False, True), repeat=9):
        graph = np.array(bits).reshape(3, 3)
        cert = matching_certificate(graph)
        assert capacity.check_certificate(graph, cert)
        assert cert['cardinality'] == oracle_size(graph.tolist())
    # FR : Trois sommets soutenus de chaque côté ne garantissent pas trois paires.
    # EN: Three supported vertices on each side do not guarantee three pairs.
    collision = np.array([[1, 0, 0], [1, 0, 0], [0, 1, 1]], dtype=bool)
    assert min(collision.any(axis=1).sum(), collision.any(axis=0).sum()) == 3
    assert matching_certificate(collision)['cardinality'] == 2


@pytest.mark.parametrize('bad', ['missing_cover', 'duplicate_source', 'nonedge', 'bad_index'])
def test_certificate_tampering_refused(bad):
    graph = np.eye(3, dtype=bool)
    cert = matching_certificate(graph)
    if bad == 'missing_cover':
        cert['cover_source'].pop()
    elif bad == 'duplicate_source':
        cert['witness'][1][0] = 0
    elif bad == 'nonedge':
        cert['witness'] = [[0, 1], [1, 0], [2, 2]]
    else:
        cert['witness'][0][0] = 9
    with pytest.raises(ValueError):
        capacity.check_certificate(graph, cert)


def test_geometry_matches_all_pairs_oracle_without_fit_or_mutation():
    rng = np.random.default_rng(20270109)
    a = rng.uniform(100, 700, (8, 2))
    b = a + [8, -5]
    saved, trace, positive = saved_inputs(a, b)
    before = deepcopy((saved, trace, positive, PARAMETERS, CRITERIA))
    graph, votes = oracle_graph(triangles(a), triangles(b))
    with patch('numpy.linalg.svd', side_effect=AssertionError('no fit')):
        result = capacity.replay_pair(a, b, saved, trace, positive)
    np.testing.assert_array_equal(result['before_graph'], graph[:8, :8])
    np.testing.assert_array_equal(saved['votes'], votes[:8, :8])
    assert result['before_certificate']['cardinality'] == oracle_size(graph[:8, :8].tolist())
    assert (saved, trace, positive, PARAMETERS, CRITERIA) == before
    assert not result['fit_performed'] and not result['pairing_admitted']
    assert not result['physical_identity_established'] and not result['COM01_gate_passed']


def test_capacity_gain_at_same_1000_cap_with_independent_triangle_oracle():
    lengths = np.tile([21., 25., 29.], (1105, 1))
    lengths[1000:, 0] += .1
    ids = np.tile([0, 1, 2], (1105, 1))
    ids[1000:, 2] = 3
    td = [(lengths, ids, np.ones(1105)),
          (np.array([[21., 25., 29.], [21.1, 25., 29.]]),
           np.array([[0, 1, 2], [0, 1, 3]]), np.ones(2))]
    a = np.zeros((82, 2))
    b = np.zeros((80, 2))
    saved, trace, positive = saved_inputs(a, b, td)
    expected, votes = oracle_graph(*td)
    with patch('gar.precap_capacity.triangles', side_effect=td):
        result = capacity.replay_pair(a, b, saved, trace, positive)
    np.testing.assert_array_equal(result['before_graph'], expected)
    np.testing.assert_array_equal(saved['votes'], votes)
    assert result['cap_hit'] and result['retained_triangle_pairs'] == 1000
    assert result['before_certificate']['cardinality'] == 4
    assert result['after_certificate']['cardinality'] == 3
    assert result['capacity_gain'] == 1
    assert result['decision'] == 'insufficient_same_centres_and_compatibility'


@pytest.mark.parametrize('mode', ['filtered', 'length', 'orientation', 'boundary', 'over_boundary'])
def test_compatibility_filters_and_radius_boundary(mode):
    ta = (np.array([[21., 25., 29.]]), np.array([[0, 1, 2]]), np.ones(1))
    tb = deepcopy(ta)
    if mode == 'filtered':
        ta = (np.empty((0, 3)), np.empty((0, 3), int), np.empty(0))
    elif mode == 'length':
        tb[0][0] += 20
    elif mode == 'orientation':
        tb[2][:] = -1
    elif mode == 'boundary':
        tb[0][0, 0] += 2
    else:
        tb[0][0, 0] += 2.000001
    a = b = np.zeros((3, 2))
    saved, trace, positive = saved_inputs(a, b, [ta, tb])
    with patch('gar.precap_capacity.triangles', side_effect=[ta, tb]):
        got = capacity.replay_pair(a, b, saved, trace, positive)
    assert got['before_certificate']['cardinality'] == (3 if mode == 'boundary' else 0)


def test_fewer_than_three_centres_is_valid_zero_graph():
    a = b = np.zeros((2, 2))
    saved, trace, positive = saved_inputs(a, b)
    got = capacity.replay_pair(a, b, saved, trace, positive)
    assert got['before_certificate']['cardinality'] == 0


@pytest.mark.parametrize('target', ['votes', 'cap', 'counts', 'pairs', 'ambiguity', 'trace_before', 'trace_after', 'certificate'])
def test_historical_drift_stops_diagnosis(target):
    a = np.array([[100., 100.], [157., 103.], [113., 191.]])
    b = a + [8, -5]
    saved, trace, positive = saved_inputs(a, b)
    if target == 'votes':
        saved['votes'][0][0] += 1
    elif target == 'cap':
        saved['cap_hit'] = True
    elif target == 'counts':
        saved['compatible_edges_seen'] += 1
    elif target == 'pairs':
        saved['pairs'] = []
    elif target == 'ambiguity':
        saved['ambiguous_source'] = [0]
    elif target == 'certificate':
        positive['cardinality'] -= 1
    else:
        trace['source'][0]['support_before_cap' if target == 'trace_before' else 'support_after_cap'] += 1
    with pytest.raises(ValueError):
        capacity.replay_pair(a, b, saved, trace, positive)


def report_fixture():
    """FR : Deux comparaisons absentes, une examinée. EN: Two absent comparisons, one examined."""
    a = np.array([[100., 100.], [157., 103.], [113., 191.]])
    b = a + [8, -5]
    saved, trace, positive = saved_inputs(a, b)
    def cat(points):
        return dict(shape=[1000, 1000], catalogue=[dict(local_id=str(i), x_native=float(x),
                    y_native=float(y)) for i, (x, y) in enumerate(points)])
    catalogues = [cat(b), cat(a), cat(a[:2])]
    old = dict(schema='gar-catalogue-pairing-all-1', reference_epoch=0, epochs=[
        dict(epoch=0, status='reference_identity_not_a_control'),
        dict(epoch=1, status='blocked_paired_count_or_coverage', assignment=saved),
        dict(epoch=2, status='blocked_catalogue_count')])
    traced = dict(schema='gar-triangle-budget-trace-1', reference_epoch=0, epochs=[
        dict(epoch=0, status='not_traced_no_saved_matrix'),
        dict(epoch=1, status='exact_replay', trace=trace),
        dict(epoch=2, status='not_traced_no_saved_matrix')])
    feas = dict(schema='gar-vote-feasibility-1', reference_epoch=0, epochs=[
        dict(epoch=0, status='not_analyzed_no_saved_matrix'),
        dict(epoch=1, status='feasibility_assessed', analysis=dict(positive_graph=positive), before_cap_marginal_bound=3),
        dict(epoch=2, status='not_analyzed_no_saved_matrix')])
    return catalogues, old, traced, feas


def test_absent_comparisons_remain_absent_and_no_fit():
    data = report_fixture()
    before = deepcopy(data)
    with patch('numpy.linalg.svd', side_effect=AssertionError('no fit')):
        result = capacity.diagnose_catalogues(*data)
    assert data == before
    assert [r['status'] for r in result['epochs']] == [
        'not_examined_no_saved_matrix', 'capacity_certified', 'not_examined_no_saved_matrix']
    assert not result['fit_performed'] and not result['old_results_replaced']


@pytest.mark.parametrize('target', ['schema', 'reference', 'order', 'missing_status', 'trace_status', 'marginal_bound'])
def test_report_contract_drift_refused(target):
    data = report_fixture()
    if target == 'schema':
        data[1]['schema'] = 'wrong'
    elif target == 'reference':
        data[2]['reference_epoch'] = 1
    elif target == 'order':
        data[3]['epochs'].reverse()
    elif target == 'missing_status':
        data[3]['epochs'][0]['status'] = 'feasibility_assessed'
    elif target == 'trace_status':
        data[2]['epochs'][1]['status'] = 'wrong'
    else:
        data[3]['epochs'][1]['before_cap_marginal_bound'] = 4
    with pytest.raises(ValueError):
        capacity.diagnose_catalogues(*data)
