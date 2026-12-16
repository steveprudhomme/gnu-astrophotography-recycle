# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Oracles manuels sur d'autres coordonnées, sans réservé S2D-8.
EN: Manual oracles use other coordinates, never the S2D-8 reserved generator.
Only declared coordinate contracts are tested; no image or stellar fit is used.
"""
import ast
import copy
import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
GROUPS = ('parity_00','parity_01','parity_10','parity_11')
TRAINING, CONTROLS = ['F1','F2','F3'], ['C1','C2']
POINTS = {'F1':[20.,30.], 'F2':[180.,40.], 'F3':[70.,220.],
          'C1':[65.,90.], 'C2':[230.,185.]}


@pytest.fixture
def model():
    spec = importlib.util.spec_from_file_location('_test_parity_registration',ROOT/'examples/register_stellar_parities.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _scene(*, angle=7.5, shift=(-8.,13.)):
    """FR : Autres triangles et angles ; aucune recette réservée appelée.
    EN: Different triangles and angles; no reserved recipe is called.
    """
    reference,current,oracles = {},{},{}
    for q,group in enumerate(GROUPS):
        radians = math.radians(angle+q*.7)
        rotation = np.array([[math.cos(radians),-math.sin(radians)],
                             [math.sin(radians),math.cos(radians)]])
        translation = np.array([shift[0]+q,shift[1]-2*q])
        reference[group],current[group] = {},{}
        for label,point in POINTS.items():
            origin = np.array(point)+[3*q,-2*q]
            reference[group][label] = dict(accepted=True,centre_native_pixels=origin.tolist())
            current[group][label] = dict(accepted=True,centre_native_pixels=(rotation@origin+translation).tolist())
        oracles[group] = rotation.T,-rotation.T@translation
    return current,reference,oracles


def _register(model,current,reference,**kwargs):
    return model.register_epoch(current,reference,training_labels=TRAINING,control_labels=CONTROLS,**kwargs)


@pytest.mark.parametrize('angle', [7.5,-11.25,0.])
def test_four_rigid_inverses_match_manual_oracles_without_global_transform(model,angle):
    current,reference,expected = _scene(angle=angle)
    before = copy.deepcopy((current,reference))
    result = _register(model,current,reference)
    assert result['accepted'] is True
    assert result['global_transform_defined'] is result['pixel_pipeline_qualified'] is result['real_images_authorized'] is False
    assert not {'R','T'} & set(result)
    assert [g['group_id'] for g in result['groups']] == list(GROUPS)
    for group in result['groups']:
        rotation,translation = expected[group['group_id']]
        np.testing.assert_allclose(group['R'],rotation,rtol=0,atol=1e-13)
        np.testing.assert_allclose(group['T'],translation,rtol=0,atol=2e-12)
        assert abs(np.linalg.det(group['R'])-1) < 1e-12
        assert group['independent_control_test_performed'] is True
        assert group['reference_identity_by_definition'] is False
        assert [c['extrapolated'] for c in group['controls']] == [False,True]
        assert all(c['independent_test'] and c['residual_pixels'] < 1e-10 for c in group['controls'])
    assert (current,reference) == before


def test_controls_are_excluded_and_bad_control_does_not_refit_transform(model,monkeypatch):
    current,reference,_ = _scene()
    baseline = _register(model,current,reference)
    solver,calls = model.rigid_fit,[]
    def traced(source,target):
        calls.append((source.copy(),target.copy()))
        assert source.shape == target.shape == (3,2)
        return solver(source,target)
    monkeypatch.setattr(model,'rigid_fit',traced)
    current['parity_00']['C2']['centre_native_pixels'][0] += 35.
    result = _register(model,current,reference)
    assert len(calls) == 4
    assert result['accepted'] is False
    assert [g['accepted'] for g in result['groups']] == [False,True,True,True]
    bad = result['groups'][0]
    assert bad['status'] == 'refused' and 'control_residual_exceeded' in bad['refusal_reasons']
    np.testing.assert_array_equal(bad['R'],baseline['groups'][0]['R'])
    np.testing.assert_array_equal(bad['T'],baseline['groups'][0]['T'])
    for q,(source,target) in enumerate(calls):
        np.testing.assert_array_equal(source,[current[GROUPS[q]][label]['centre_native_pixels'] for label in TRAINING])
        np.testing.assert_array_equal(target,[reference[GROUPS[q]][label]['centre_native_pixels'] for label in TRAINING])


def test_reference_is_exact_identity_by_definition_and_not_an_independent_control(model):
    _,reference,_ = _scene()
    result = _register(model,copy.deepcopy(reference),reference,is_reference=True)
    assert result['accepted'] is True
    for group in result['groups']:
        assert group['R'] == [[1.,0.],[0.,1.]] and group['T'] == [0.,0.]
        assert group['reference_identity_by_definition'] is True
        assert group['independent_control_test_performed'] is False
        assert all(c['independent_test'] is False for c in group['controls'])


def test_reference_identity_refuses_even_small_current_difference_without_replacement(model):
    _,reference,_ = _scene()
    current = copy.deepcopy(reference)
    current['parity_10']['C1']['centre_native_pixels'][0] += .0001
    result = _register(model,current,reference,is_reference=True)
    assert [g['accepted'] for g in result['groups']] == [True,True,False,True]
    group = result['groups'][2]
    assert group['status'] == 'unavailable' and group['R'] is group['T'] is None
    assert 'reference_epoch_measurements_not_identical' in group['refusal_reasons']


@pytest.mark.parametrize('fault', ['reference_refused','current_refused','reference_degenerate','current_degenerate',
                                    'missing_group','missing_label','extra_label','nonfinite','boolean','text'])
def test_local_failure_blocks_only_affected_group_and_exposes_no_partial_transform(model,fault):
    current,reference,_ = _scene()
    group = 'parity_01'
    if fault.endswith('refused'):
        side = reference if fault.startswith('reference') else current
        side[group]['F2']['accepted'] = False
    elif fault.endswith('degenerate'):
        side = reference if fault.startswith('reference') else current
        for index,label in enumerate(TRAINING):side[group][label]['centre_native_pixels'] = [25.+50*index,15.]
    elif fault == 'missing_group':
        current.pop(group)
    elif fault == 'missing_label':
        current[group].pop('F1')
    elif fault == 'extra_label':
        current[group]['spare'] = copy.deepcopy(current[group]['F1'])
    else:
        current[group]['F1']['centre_native_pixels'][0] = {'nonfinite':float('nan'),'boolean':True,'text':'25'}[fault]
    result = _register(model,current,reference)
    assert [g['accepted'] for g in result['groups']] == [True,False,True,True]
    bad = result['groups'][1]
    assert bad['status'] == 'unavailable' and bad['R'] is bad['T'] is None
    assert bad['controls'] == [] and bad['refusal_reasons']


@pytest.mark.parametrize('fault', ['reflection','scale'])
def test_rigid_contract_does_not_hide_reflection_or_scale(model,fault):
    _,reference,_ = _scene()
    current = copy.deepcopy(reference)
    for measurement in current['parity_00'].values():
        x,y = measurement['centre_native_pixels']
        measurement['centre_native_pixels'] = [-x,y] if fault == 'reflection' else [1.4*x,1.4*y]
    result = _register(model,current,reference)
    assert result['groups'][0]['accepted'] is False
    assert 'training_rms_exceeded' in result['groups'][0]['refusal_reasons']
    assert abs(np.linalg.det(result['groups'][0]['R'])-1) < 1e-12
    assert all(g['accepted'] for g in result['groups'][1:])


@pytest.mark.parametrize('roles', [(['F1','F1','F3'],CONTROLS), (TRAINING,['C1','F1']), (['F1','F2'],CONTROLS)])
def test_invalid_roles_fail_before_any_fit(model,monkeypatch,roles):
    current,reference,_ = _scene()
    def forbidden(*args,**kwargs):raise AssertionError('Invalid roles reached fitting')
    monkeypatch.setattr(model,'rigid_fit',forbidden)
    with pytest.raises(ValueError):model.register_epoch(current,reference,training_labels=roles[0],control_labels=roles[1])


def test_unknown_group_is_not_silently_ignored(model):
    current,reference,_ = _scene()
    current['parity_unknown'] = copy.deepcopy(current['parity_00'])
    with pytest.raises(ValueError):_register(model,current,reference)


def test_historical_rigid_formula_body_is_an_exact_ast_copy():
    def function(path):
        return next(n for n in ast.parse(path.read_text(encoding='utf-8')).body if isinstance(n,ast.FunctionDef) and n.name == 'rigid_fit')
    assert ast.dump(function(ROOT/'examples/register_stellar_parities.py')) == ast.dump(function(ROOT/'src/gar/registration.py'))


def _declared_profile(point,refused_group=None):
    """FR : Profils D7 simulés ; aucune estimation de pixel n'est revendiquée.
    EN: Simulated D7 profiles; no pixel estimation is claimed.
    """
    groups = []
    for index,name in enumerate(GROUPS):
        refused = index == refused_group
        centre = [point[0]+index,point[1]-index]
        cases = []
        for i,variant in enumerate(['primary','radius_10','radius_14','dilated_mask','constant_background']):
            cases.append(dict(case_id=variant,accepted=not refused,
                status=('refused' if i == 0 else 'not_run_primary_refused') if refused else 'accepted',
                refusal_reasons=['primary_refused'] if refused else [],
                centre_native_pixels=None if refused else list(centre),
                formal_centre_covariance_pixels2=None if refused else [[.01,0.],[0.,.01]],
                centre_max_standard_error_pixels=None if refused else .1))
        groups.append(dict(group_id=name,parity_yx=[index//2,index%2],accepted=not refused,
            status='refused' if refused else 'accepted',refusal_reasons=['primary_refused'] if refused else [],
            centre_native_pixels=cases[0]['centre_native_pixels'],formal_centre_covariance_pixels2=cases[0]['formal_centre_covariance_pixels2'],
            centre_max_standard_error_pixels=cases[0]['centre_max_standard_error_pixels'],cases=cases))
    return dict(profile_id='guided_stellar_prf_by_parity_v1',groups=groups,accepted=refused_group is None,
        status='accepted' if refused_group is None else 'refused',common_centre_defined=False,
        intergroup_covariance_available=False,refusal_reasons=[] if refused_group is None else ['one_or_more_groups_refused'])


def test_adapter_preserves_group_admission_from_explicit_profiles_and_copies_centres(model):
    profiles = {label:_declared_profile(point,refused_group=1 if label == 'F2' else None) for label,point in POINTS.items()}
    result = model.adapt_profiles(profiles)
    assert result['parity_00']['F2']['accepted'] is True and result['parity_01']['F2']['accepted'] is False
    assert result['parity_01']['F2']['centre_native_pixels'] is None
    before = list(result['parity_00']['F1']['centre_native_pixels'])
    profiles['F1']['groups'][0]['centre_native_pixels'][0] += 99
    assert result['parity_00']['F1']['centre_native_pixels'] == before
    profiles['F3']['groups'][0]['cases'].pop()
    with pytest.raises(ValueError):model.adapt_profiles(profiles)
