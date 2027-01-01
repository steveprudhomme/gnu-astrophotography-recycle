# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Niveaux de preuve et critères gelés. EN: Evidence levels and frozen gates."""
from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import patch

import pytest

from gar import window_readiness as readiness
from gar.registration import CRITERIA, PARAMETERS

spec = importlib.util.spec_from_file_location('readiness_demo', Path(__file__).parents[1] / 'examples/window_readiness_demo.py')
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


def model():
    window = demo.fictional_window('W')
    fid, ref = window['frame_ids'][1], window['frame_ids'][0]
    return window['frames_models'][fid], fid, ref


def test_three_evidence_levels_without_fit_or_mutation():
    before = deepcopy((CRITERIA, PARAMETERS))
    with patch('numpy.linalg.svd', side_effect=AssertionError('no fit')):
        result, inputs = demo.workshop()
    assert result['proposed_selection']['window_id'] == 'W-rich'
    states = {w['window_id']: w for w in result['windows']}
    assert states['W-concentrated']['status'] == 'not_prepared'
    assert states['W-incomplete']['frames'][3]['saved_model']['status'] == 'unknown'
    assert states['W-rich']['frames'][1]['catalogue']['status'] == 'positions_retained'
    assert not result['fit_performed'] and not result['observations_requalified']
    assert (CRITERIA, PARAMETERS) == before


@pytest.mark.parametrize('gate,value', [
    ('min_training', 19), ('min_control', 9), ('median_max_pixels', .750001),
    ('p95_max_pixels', 1.500001), ('min_grid_cells', 5), ('required_quadrants', 3)])
def test_each_historical_boundary_refuses(gate, value):
    m, fid, ref = model()
    group, key, *_ = readiness.GATES[gate]
    m['metrics'][group][key] = value
    got = readiness.model_evidence(m, fid, ref, False)
    assert got['gates'][gate]['status'] == 'fail'
    assert not got['eligible_for_preparation']


def test_exact_inclusive_boundaries_pass():
    m, fid, ref = model()
    for gate, (group, key, *_) in readiness.GATES.items():
        m['metrics'][group][key] = CRITERIA[gate]
    got = readiness.model_evidence(m, fid, ref, False)
    assert got['eligible_for_preparation']
    assert all(g['status'] == 'pass' for g in got['gates'].values())


@pytest.mark.parametrize('value', [None, True, -1, float('nan'), float('inf'), '10'])
def test_missing_or_invalid_counts_never_pass(value):
    m, fid, ref = model()
    m['metrics']['control']['matches'] = value
    assert not readiness.model_evidence(m, fid, ref, False)['eligible_for_preparation']


@pytest.mark.parametrize('change', [
    'exploratory', 'false_strict', 'false_usable', 'numeric_flag', 'missing_units',
    'foreign_units', 'reference', 'identity', 'partition_overlap', 'partition_duplicate',
    'partition_missing', 'partition_short', 'quantiles'])
def test_flags_binding_and_saved_partition_are_required(change):
    m, fid, ref = model()
    if change == 'exploratory': m['exploratory_only'] = True
    elif change == 'false_strict': m['strict_criteria_passed'] = False
    elif change == 'false_usable': m['model_usable'] = False
    elif change == 'numeric_flag': m['strict_criteria_passed'] = 1
    elif change == 'missing_units': del m['units']
    elif change == 'foreign_units': m['units'] = 'reduced_pixels'
    elif change == 'reference': m['reference_frame_id'] = 'other'
    elif change == 'identity': m['reference_identity'] = True
    elif change == 'partition_overlap': m['control_indices'][0] = 0
    elif change == 'partition_duplicate': m['training_indices'][0] = 1
    elif change == 'partition_missing': del m['control_indices']
    elif change == 'partition_short': m['training_indices'].pop()
    else: m['metrics']['control']['p95_pixels'] = .1
    assert not readiness.model_evidence(m, fid, ref, False)['eligible_for_preparation']


def test_identity_is_never_reported_as_six_passing_gates():
    w = demo.fictional_window('W')
    fid = w['frame_ids'][0]
    result = readiness.model_evidence(w['frames_models'][fid], fid, fid, True)
    assert result['status'] == 'reference_identity' and result['gates'] == {}
    assert result['identity_is_not_a_successful_control']


def test_catalogue_cap_and_spread_do_not_admit_pairs_or_controls():
    cat = demo.fictional_catalogue()
    for i in range(40, 90):
        cat['catalogue'].append(dict(local_id=str(i), x_native=200+i, y_native=300+.1*i))
    result = readiness.catalogue_evidence(cat)
    assert result['measured_count'] == 90 and result['considered_count'] == 80
    assert result['count_and_spread_possible']
    assert not result['controls_qualified'] and result['paired_count'] is None
    concentrated = readiness.catalogue_evidence(demo.fictional_catalogue(True))
    assert concentrated['considered_count'] >= 30 and not concentrated['count_and_spread_possible']


def test_unknown_positions_do_not_inherit_another_frames_catalogue():
    w = demo.fictional_window('W')
    positions = {w['frame_ids'][1]: readiness.catalogue_evidence(demo.fictional_catalogue())}
    result = readiness.assess_window(w, 'ctx', positions)
    assert result['frames'][1]['catalogue']['status'] == 'positions_retained'
    assert result['frames'][2]['catalogue']['grid_cells'] is None
    assert result['eligible_for_preparation']  # Saved strict evidence is a separate level.


def test_lexical_selection_is_order_independent_and_duplicates_keep_context():
    w = demo.fictional_window('W-a')
    later = deepcopy(w)
    later['window_id'] = 'W-b'
    a = readiness.assess_window(w, 'A')
    b = readiness.assess_window(later, 'B')
    assert readiness.summarize_windows([b, a]) == readiness.summarize_windows([a, b])
    result = readiness.summarize_windows([b, a])
    assert result['eligible_unique_windows'] == 1 and len(result['windows']) == 2
    assert result['proposed_selection']['context'] == 'A'
    with pytest.raises(ValueError): readiness.summarize_windows([a, a])


def test_no_selection_and_other_frame_counts_are_retained():
    w = demo.fictional_window('W')
    w['frame_ids'].pop()
    w['frames_models'].pop(next(reversed(w['frames_models'])))
    result = readiness.summarize_windows([readiness.assess_window(w, 'ctx')])
    assert result['status'] == 'no_selection' and result['proposed_selection'] is None


def test_foreign_model_is_not_imported_into_a_window():
    w = demo.fictional_window('W')
    w['frames_models']['other'] = {}
    with pytest.raises(ValueError): readiness.assess_window(w, 'ctx')


def catalogue_fixture():
    """FR : Identités de HDU primaire. EN: Primary-HDU identities, never filename guesses."""
    frames = [dict(epoch=i, sha256=f'{i+100:064x}', shape=[1000, 1000], path='X:/USB/do-not-open.fit') for i in range(8)]
    epochs = [dict(epoch=i, input_sha256=f['sha256'], local=demo.fictional_catalogue()) for i, f in enumerate(frames)]
    return dict(schema='gar-reg02-results-1', complete=True, manifest_sha256='test', epochs=epochs), dict(schema='gar-reg02-input-1', frames=frames)


@pytest.mark.parametrize('change', ['none', 'shape', 'hash', 'duplicate', 'order', 'manifest'])
def test_catalogue_link_uses_hash_and_primary_hdu_only(change):
    report, manifest = catalogue_fixture()
    if change == 'shape': manifest['frames'][0]['shape'] = [999, 999]
    elif change == 'hash': report['epochs'][0]['input_sha256'] = 'wrong'
    elif change == 'duplicate':
        manifest['frames'][1]['sha256'] = manifest['frames'][0]['sha256']
        report['epochs'][1]['input_sha256'] = manifest['frames'][0]['sha256']
    elif change == 'order': report['epochs'].reverse()
    elif change == 'manifest': report['manifest_sha256'] = 'wrong'
    if change == 'none':
        result = readiness.catalogue_index(report, manifest, 'test')
        assert len(result) == 8 and all(k.endswith(':0') for k in result)
    else:
        with pytest.raises(ValueError): readiness.catalogue_index(report, manifest, 'test')
