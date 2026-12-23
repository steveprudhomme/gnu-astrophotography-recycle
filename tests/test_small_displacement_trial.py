# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tester un protocole non exécuté sur JSON fictifs.
EN: Test an unexecuted protocol using fictional JSON."""
import builtins

import copy

import hashlib

import importlib.util

import io

import json

import math

import os

from pathlib import Path

import socket

import sys

import uuid
import weakref

import pytest

ROOT = Path(__file__).resolve().parents[1]

SCRIPT = ROOT / 'examples/prepare_small_displacement_trial.py'

PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d24-control/tests')))

def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def _save(path, value):
    Path(path).write_text(json.dumps(value, allow_nan=False) + '\n', encoding='utf-8')

@pytest.fixture
def workspace(monkeypatch):
    """FR : Bloquer images, observations et réseau. EN: Block images, observations and network."""
    base = PRIVATE / uuid.uuid4().hex / 'local'
    base.mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(base.parent))
    def denied(*args, **kwargs):
        raise AssertionError('No network, numerical package or historical driver in JSON tests')
    monkeypatch.setattr(socket.socket, 'connect', denied)
    monkeypatch.setattr(socket, 'create_connection', denied)
    monkeypatch.setattr(socket, 'getaddrinfo', denied)
    original_import = builtins.__import__
    def imported(name, *args, **kwargs):
        if name.split('.')[0] in ('numpy', 'scipy', 'PIL', 'astropy', 'gar'):
            denied()
        return original_import(name, *args, **kwargs)
    monkeypatch.setattr(builtins, '__import__', imported)
    def guard(original):
        def opened(path, *args, **kwargs):
            if not isinstance(path, int):
                target = Path(os.path.abspath(os.fsdecode(path)))
                assert target.suffix.lower() not in ('.fit', '.fits', '.fts', '.npy'), 'No image access'
                if target.suffix.lower() == '.json' and (ROOT / 'local').absolute() in target.parents:
                    assert base.absolute() in target.parents, 'No selected historical JSON'
                if target.parent == ROOT / 'examples' and target.suffix == '.py':
                    assert target in (SCRIPT, ROOT / 'examples/describe_stellar_locality.py'), 'No historical driver execution'
            return original(path, *args, **kwargs)
        return opened
    monkeypatch.setattr(builtins, 'open', guard(builtins.open))
    monkeypatch.setattr(io, 'open', guard(io.open))
    return base

@pytest.fixture
def module(workspace):
    """FR : Charger seulement le nouveau pilote. EN: Load only the new driver."""
    spec = importlib.util.spec_from_file_location('locality_' + uuid.uuid4().hex, SCRIPT)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value

def _baseline(role='reference'):
    """FR : Deux coûts propres distincts, sans observation. EN: Distinct own costs, no observation."""
    return dict(weighted_rss=10. if role == 'reference' else 1000.,
                status='refused' if role == 'reference' else 'accepted', accepted=role == 'witness',
                shape=dict(sigma_x=2., sigma_y=4.))

def _quadratic(delta):
    radius2 = sum(x*x for x in delta)
    return dict(available=True, reason=None, I=2., predicted_delta_Q=8.*radius2,
                prerequisites=dict(rank='met', condition='met', bounds='met', convergence='met',
                                   historical_scale='met', centre_covariance='met'), regular_interpretation=True)

def _state(delta=(.25, .5), role='reference'):
    """FR : Déclarer un état arithmétique fictif. EN: Declare a fictional arithmetic state."""
    base = _baseline(role)
    entry = dict(cell_id='A/3/4', problem_id='A', group_id='parity_00', group_index=0, delta_pixels=list(delta))
    quad = _quadratic(delta)
    pair = dict(state='computed', historical_baseline_status=base['status'], historical_baseline_accepted=base['accepted'],
                historical_Q0=base['weighted_rss'], delta_Q=4., diagnostic={'retained': True},
                linear_active_bounds=[0]*4, nonlinear_active_bounds=[0]*5, historical_quadratic=quad)
    row = dict(**entry, execution_state='computed', historical_Q0=base['weighted_rss'], observed_delta_Q=4.,
               diagnostic=copy.deepcopy(pair['diagnostic']), historical_quadratic=copy.deepcopy(quad),
               result=dict(status='computed', Q_final=base['weighted_rss']+4., nonlinear_success=True,
                           linear_active_bounds=[0]*4, nonlinear_active_bounds=[0]*5, quadratic=copy.deepcopy(quad)))
    return entry, base, pair, row

def _bundle(base):
    """FR : Créer 50 paires fictives, jamais une preuve historique.
    EN: Create 50 fictional pairs, never a historical receipt.
    """
    profile = {'declared_fixture': True}
    common = dict(complete=True, products_valid=True, exit_code=0, input_kind='synthetic')
    common.update({key:False for key in ('historical_decisions_changed','new_covariance_computed',
                  'old_receipts_requalified','physical_cause_inferred','global_nuisance_minimum_verified',
                  'instrumental_precision_qualified','best_cell_selected')})
    frame=dict(epoch=0,local_copy='local/never-opened.fit',sha256='1'*64,shape_native=[64,64],
               reader_descriptor=dict(dimensions=[64,64],synthetic=True))
    manifest=dict(input_kind='synthetic',frame={k:frame[k] for k in ('epoch','local_copy','sha256','shape_native')},
                  reference_label='reference-zone',witness_label='witness-zone')
    roles = {}
    for role in ('reference', 'witness'):
        roles[role] = dict(selection=dict(source_cases=[_baseline(role), _baseline(role)],frame=copy.deepcopy(frame),
                                         shape_native=[64,64],reader_descriptor=copy.deepcopy(frame['reader_descriptor'])),
                           problems=[dict(problem_id=letter, group_id=group,epoch=0,label=manifest[role+'_label'],case_id='primary') for letter, group in
                                     zip(('A','B'), ('parity_00','parity_01'))])
    plan = dict(**common, schema='gar-accepted-witness-plan-1', source_profile=profile,
                roles=roles, manifest=manifest, source_json_pins=[])
    pp = base/'plan.json'; _save(pp, plan); pd = _sha(pp)
    summaries = {role: dict(**common, schema='gar-accepted-witness-summary-1', role=role,
                           source_profile_before=profile, source_profile_after=profile,
                           plan_sha256=pd, execution_complete=True, cells=[]) for role in roles}
    pairs = []
    for g, group in enumerate(('parity_00','parity_01')):
        for ix, x in enumerate((-.5,-.25,0.,.25,.5)):
            for iy, y in enumerate((-.5,-.25,0.,.25,.5)):
                cid = f'{"AB"[g]}/{ix}/{iy}'
                p = dict(cell_id=cid, group_id=group, delta_pixels=[x,y])
                for role in roles:
                    entry, baseline, pr, row = _state((x,y), role)
                    entry.update(cell_id=cid, group_id=group, group_index=g, problem_id='AB'[g])
                    row.update(entry)
                    pairs_count = _quadratic([x,y])['predicted_delta_Q']
                    # FR : Variation déclarée par la fixture, pas un ajustement.
                    # EN: Variation declared by the fixture, not a fit.
                    pr['delta_Q'] = pairs_count
                    row['observed_delta_Q'] = pairs_count
                    row['result']['Q_final'] = baseline['weighted_rss'] + pairs_count
                    p[role] = pr
                    summaries[role]['cells'].append(row)
                pairs.append(p)
    pins=[]
    for role, summary in summaries.items():
        path=base/(role+'.json');_save(path,summary)
        pins.append(dict(path=str(path),sha256=_sha(path)))
    comparison=dict(**common,schema='gar-accepted-witness-comparison-1',source_profile_before=profile,
                    source_profile_after=profile,plan_sha256=pd,execution_complete=True,pairs=pairs,
                    summary_pins=pins,absolute_costs_cross_subtracted=False)
    cp=base/'comparison.json';_save(cp,comparison)
    return pp,cp,plan,comparison,summaries


def _analysis(base):
    """FR : Composer des descriptions connues à partir de nombres déclarés.
    EN: Compose known descriptions from declared numbers, without an old driver.
    """
    pp,cp,plan,comparison,summaries=_bundle(base)
    states=[]
    for pair in comparison['pairs']:
        dx,dy=pair['delta_pixels'];radius=dx*dx+dy*dy
        for role in ('reference','witness'):
            p=pair[role];basecase=plan['roles'][role]['selection']['source_cases'][0]
            states.append(dict(role=role,cell_id=pair['cell_id'],group_id=pair['group_id'],delta_pixels=[dx,dy],state='computed',
                historical_baseline_status=basecase['status'],historical_baseline_accepted=basecase['accepted'],
                native_radius_squared_pixels2=radius,native_distance_pixels=math.hypot(dx,dy),axis_displacement_widths=[dx/2.,dy/4.],
                width_relative_distance=math.hypot(dx/2.,dy/4.),formal_distance=math.sqrt(p['historical_quadratic']['predicted_delta_Q'])/math.sqrt(2.),
                stored_GN=copy.deepcopy(p['historical_quadratic']),own_delta_Q=p['delta_Q'],own_Q0=basecase['weighted_rss'],
                own_relative_cost_change=p['delta_Q']/basecase['weighted_rss'],observed_over_predicted_ratio=None if radius==0 else 1.,
                unknown_reasons={'observed_over_predicted_ratio':'centre_has_no_ratio'} if radius==0 else {},
                diagnostic=copy.deepcopy(p['diagnostic']),linear_active_bounds=p['linear_active_bounds'],nonlinear_active_bounds=p['nonlinear_active_bounds']))
    bins=[]
    for role in ('reference','witness'):
        for group in ('parity_00','parity_01'):
            for radius in (0.,.0625,.125,.25,.3125,.5):
                subset=[s for s in states if (s['role'],s['group_id'],s['native_radius_squared_pixels2'])==(role,group,radius)]
                metrics={}
                for key in ('native_distance_pixels','width_relative_distance','formal_distance','own_relative_cost_change','observed_over_predicted_ratio'):
                    values=[s[key] for s in subset if s[key] is not None]
                    metrics[key]=dict(known=len(values),unknown=len(subset)-len(values),minimum=min(values) if values else None,maximum=max(values) if values else None)
                bins.append(dict(role=role,group_id=group,native_radius_squared_pixels2=radius,states=len(subset),cell_ids=[s['cell_id'] for s in subset],metrics=metrics))
    paths=[pp,cp,base/'reference.json',base/'witness.json']
    doc=dict(schema='gar-stellar-locality-analysis-1',input_kind='synthetic',complete=True,products_valid=True,exit_code=0,
        source_sha256=_sha(ROOT/'examples/describe_stellar_locality.py'),S22_source_profile=plan['source_profile'],
        input_plan_sha256=_sha(pp),input_comparison_sha256=_sha(cp),input_JSON_pins=[dict(path=p.relative_to(base.parent).as_posix(),sha256=_sha(p)) for p in paths],
        counts=dict(pairs=50,states=100),states=states,bins=bins,predeclared_native_radius_squared_pixels2=[0.,.0625,.125,.25,.3125,.5],
        new_fits=0,new_pixel_decodes=0,new_PRF_calls=0,new_gradient_calls=0,new_covariance_computed=False,historical_decisions_changed=False,
        locality_threshold_fitted=False,correlation_fitted=False,best_position_selected=False,physical_cause_inferred=False,instrumental_precision_qualified=False)
    path=base/'analysis.json';_save(path,doc)
    return path,doc


def test_full_protocol_preserves_all_levels_and_duplicate_identities(module,workspace):
    ap,doc=_analysis(workspace);before={p:_sha(p) for p in workspace.glob('*.json')}
    result=module.prepare(ap,expected_analysis_sha=_sha(ap),output=workspace/'out')
    assert result['complete'] and result['products_valid'] and result['exit_code']==0
    assert result['execution_authorized'] is False
    assert all(result[k]==0 for k in ('new_fits','new_pixel_decodes','new_PRF_calls','new_gradient_calls'))
    plan=json.loads((workspace/'plan.json').read_text(encoding='utf-8'))
    assert result['source_problem_context']==plan['roles']
    assert result['source_manifest']==plan['manifest']
    contract=result['future_contract']
    assert contract['execution_authorized'] is False and contract['separate_mandate_and_executor_required'] is True
    assert contract['maximum_new_fits']==400 and contract['maximum_native_decodes']==16
    assert contract['zero_reference']==1e-6 and contract['zero_equality_included'] is True
    assert contract['stop_on_increase_or_decrease_outside_reference'] is True
    assert contract['start_each_cell_from_original_historical_nuisance'] is True
    assert result['counts']==dict(proposals=400,zero=16,nonzero=384,unique_positions=292,repeated_positions=108)
    proposals=result['proposals'];assert len(proposals)==400
    assert {p['factor'] for p in proposals}=={.5,.25,.125,.0625}
    assert all(p['observed_new_delta_Q'] is None and p['observed_over_predicted_ratio'] is None for p in proposals)
    seen={}
    for p in proposals:
        key=(p['role'],p['group_id'],*p['delta_pixels'])
        assert p['repeated_position'] is (key in seen)
        seen.setdefault(key,p['proposal_id']);assert p['first_proposal_id']==seen[key]
    assert all(_sha(p)==h for p,h in before.items())
    for name in ('protocol.json','report.md','grids.svg'):assert (workspace/'out'/name).is_file()


def test_bad_explicit_sha_is_refused(module,workspace):
    ap,_=_analysis(workspace)
    with pytest.raises(ValueError):module.prepare(ap,expected_analysis_sha='0'*64,output=workspace/'out')


@pytest.mark.parametrize('change',['missing_state','duplicate_state','source_profile','incomplete','observed_value',
    'width','bounds','diagnostic','group','bins','source_pin','new_fit'])
def test_source_closure_and_state_substitutions_are_refused(module,workspace,change):
    ap,doc=_analysis(workspace)
    if change=='missing_state':doc['states'].pop()
    elif change=='duplicate_state':doc['states'][-1]=copy.deepcopy(doc['states'][0])
    elif change=='source_profile':doc['S22_source_profile']={'substituted':True}
    elif change=='incomplete':doc['complete']=False
    elif change=='observed_value':doc['states'][0]['own_delta_Q']+=1.
    elif change=='width':doc['states'][0]['axis_displacement_widths'][0]=100.
    elif change=='bounds':doc['states'][0]['linear_active_bounds']=[1,0,0,0]
    elif change=='diagnostic':doc['states'][0]['diagnostic']={'substituted':True}
    elif change=='group':doc['states'][0]['group_id']='parity_10'
    elif change=='bins':doc['bins'][0]['states']=100
    elif change=='source_pin':doc['input_JSON_pins'][0]['sha256']='0'*64
    elif change=='new_fit':doc['new_fits']=1
    _save(ap,doc)
    with pytest.raises((ValueError,RuntimeError)):module.prepare(ap,expected_analysis_sha=_sha(ap),output=workspace/'out')


def test_late_mutation_invalidates_protocol(module,workspace,monkeypatch):
    ap,doc=_analysis(workspace);original=module._publish
    def publish(out,result,integrity):
        calls=0
        def changed():
            nonlocal calls
            integrity();calls+=1
            if calls==1:ap.write_text(ap.read_text(encoding='utf-8')+' ',encoding='utf-8')
        return original(out,result,changed)
    monkeypatch.setattr(module,'_publish',publish)
    with pytest.raises((ValueError,RuntimeError)):module.prepare(ap,expected_analysis_sha=_sha(ap),output=workspace/'out')
    result=json.loads((workspace/'out'/'protocol.json').read_text(encoding='utf-8'))
    assert result['exit_code']==2 and result['complete'] is False and result['products_valid'] is False


@pytest.mark.parametrize('factor',[.5,.25,.125,.0625])
def test_algebraic_forecast_scales_only_descriptors(module,workspace,factor):
    _,doc=_analysis(workspace);state=copy.deepcopy(doc['states'][0]);before=copy.deepcopy(state)
    p=module._propose(state,factor,(.5,.25,.125,.0625).index(factor))
    assert p['delta_pixels']==[factor*x for x in state['delta_pixels']]
    preview=p['preview']
    for key in ('native_distance_pixels','width_relative_distance','formal_distance'):
        assert preview[key]==pytest.approx(factor*state[key])
    assert preview['axis_displacement_widths']==[factor*x for x in state['axis_displacement_widths']]
    assert preview['predicted_delta_Q']==pytest.approx(factor*factor*state['stored_GN']['predicted_delta_Q'])
    assert p['observed_new_delta_Q'] is None and p['observed_over_predicted_ratio'] is None
    assert 'not_executed' in str(p['unknown_reasons'])
    assert state==before


@pytest.mark.parametrize('key',['formal_distance','width_relative_distance'])
def test_unknown_descriptor_never_becomes_zero(module,workspace,key):
    _,doc=_analysis(workspace);state=doc['states'][0];state[key]=None
    state['unknown_reasons'][key]='fixture_unknown'
    p=module._propose(state,.5,0)
    assert p['preview'][key] is None
    assert p['unknown_reasons']


def test_zero_proposal_has_no_new_observation_or_ratio(module,workspace):
    _,doc=_analysis(workspace)
    state=next(s for s in doc['states'] if s['delta_pixels']==[0.,0.])
    p=module._propose(state,.0625,3)
    assert p['delta_pixels']==[0.,0.]
    assert p['preview']['predicted_delta_Q']==0.
    assert p['observed_new_delta_Q'] is None and p['observed_over_predicted_ratio'] is None
    assert 'not_executed' in str(p['unknown_reasons'])


@pytest.mark.parametrize('field',['formal_distance','width_relative_distance'])
def test_underflow_descriptor_is_unknown_not_zero(module,workspace,field):
    _,doc=_analysis(workspace);state=doc['states'][0]
    state[field]=5e-324
    p=module._propose(state,.0625,3)
    assert p['preview'][field] is None
    assert p['unknown_reasons']


def test_underflow_prediction_is_unknown_not_zero(module,workspace):
    _,doc=_analysis(workspace);state=doc['states'][0]
    state['stored_GN']['predicted_delta_Q']=5e-324
    p=module._propose(state,.0625,3)
    assert p['preview']['predicted_delta_Q'] is None
    assert p['unknown_reasons']


@pytest.mark.parametrize('change',['available','prerequisite','inflation','missing'])
def test_no_forecast_when_historical_gn_is_unavailable(module,workspace,change):
    _,doc=_analysis(workspace);state=doc['states'][0];gn=state['stored_GN']
    if change=='available':gn['available']=False
    elif change=='prerequisite':gn['prerequisites']['rank']='not_met'
    elif change=='inflation':gn['I']=None
    else:state['stored_GN']=None
    p=module._propose(state,.5,0)
    assert p['preview']['predicted_delta_Q'] is None
    assert p['observed_new_Q'] is None and p['observed_new_relative_cost_change'] is None


@pytest.mark.parametrize('factor,index',[(1.,0),(.5,1),(.25,True)])
def test_nonpreregistered_level_is_refused(module,workspace,factor,index):
    _,doc=_analysis(workspace)
    with pytest.raises(ValueError):module._propose(doc['states'][0],factor,index)


def test_unrepresentable_or_overflow_value_is_unknown(module):
    assert module._scaled(1e308,2.)[0] is None
    assert module._scaled(float('inf'),.5)[0] is None


def test_incomplete_analysis_returns_cli_two(module,workspace):
    ap,doc=_analysis(workspace);doc['complete']=False;_save(ap,doc)
    assert module.main(['prepare',str(ap),'--expected-analysis-sha',_sha(ap),'--output',str(workspace/'out')])==2


def test_foreign_base_is_refused_before_filesystem_probe(module,monkeypatch):
    """FR : Refuser une base sur un autre disque avant tout accès.
    EN: Refuse a base on another drive before any access.
    """
    monkeypatch.setattr(module,'BASE',Path('D:/not-accessed'))
    def forbidden(*args,**kwargs):raise AssertionError('No filesystem probe on foreign base')
    monkeypatch.setattr(Path,'is_symlink',forbidden)
    with pytest.raises(ValueError):module._safe('local/unused.json')


def test_unrelated_json_documents_are_released_during_closure_check(module,workspace,monkeypatch):
    """FR : Ne pas retenir toute l'archive pendant la vérification.
    EN: Do not retain the whole archive during verification.
    Tiny tracked objects measure retention without large memory allocations.
    """
    ap,doc=_analysis(workspace)
    extras=set()
    for index in range(30):
        path=workspace/f'extra-{index}.json';_save(path,{'declared_fixture':index})
        extras.add(path)
        doc['input_JSON_pins'].append(dict(path=path.relative_to(workspace.parent).as_posix(),sha256=_sha(path)))
    _save(ap,doc)
    original=module._load_verified;references=[];peak=0
    class Tracked(dict):pass
    def loaded(path,digest=None):
        nonlocal peak
        value,p,d=original(path,digest)
        if p in extras:
            value=Tracked(value);references.append(weakref.ref(value))
            peak=max(peak,sum(ref() is not None for ref in references))
        return value,p,d
    monkeypatch.setattr(module,'_load_verified',loaded)
    result=module.prepare(ap,expected_analysis_sha=_sha(ap),output=workspace/'out')
    assert result['complete'] and peak<=2
