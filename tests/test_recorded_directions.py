# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier les composantes paire et impaire sur JSON fictifs.
EN: Check even and odd components on fictional JSON."""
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
import ast

import pytest

ROOT = Path(__file__).resolve().parents[1]

SCRIPT = ROOT / 'examples/trace_recorded_directions.py'

PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d30-control/tests')))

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
                    assert target in (SCRIPT, ROOT/'examples/inspect_cost_asymmetry.py',ROOT/'examples/inspect_cost_asymmetry_v2.py'), 'Only assigned reader and historical comparison sources'
            return original(path, *args, **kwargs)
        return opened
    monkeypatch.setattr(builtins, 'open', guard(builtins.open))
    monkeypatch.setattr(io, 'open', guard(io.open))
    def metadata_guard(original):
        def inspect_path(path,*args,**kwargs):
            if not isinstance(path,int):
                assert Path(os.fsdecode(path)).suffix.lower() not in ('.fit','.fits','.fts','.npy'), 'No image metadata access'
            return original(path,*args,**kwargs)
        return inspect_path
    monkeypatch.setattr(os,'stat',metadata_guard(os.stat))
    monkeypatch.setattr(os,'lstat',metadata_guard(os.lstat))
    return base

@pytest.fixture
def module(workspace):
    """FR : Charger seulement le nouveau pilote. EN: Load only the new driver."""
    spec = importlib.util.spec_from_file_location('locality_' + uuid.uuid4().hex, SCRIPT)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def _quadratic(delta):
    return dict(available=True,regular_interpretation=True,reason=None,I=2.,
        predicted_delta_Q=8.*delta[0]**2+16.*delta[1]**2,
        prerequisites={key:'met' for key in ('rank','condition','convergence','bounds','historical_scale','centre_covariance')})


def _row(delta,cid='L1/reference/A/0/0',*,bias=.125,q0=64.,linear=True):
    """FR : Coût polynomial déclaré, sans observation ou optimisation.
    EN: Declared polynomial cost, without observation or optimization.
    """
    dx,dy=delta;observed=bias+(2.*dx+4.*dy if linear else 0.)+8.*dx*dx+16.*dy*dy
    return dict(cell_id=cid,role='reference',group_id='parity_00',group_index=0,level=1,delta_pixels=list(delta),
        execution_state='computed',historical_Q0=q0,observed_delta_Q=observed,observed_relative_cost_change=observed/max(1.,abs(q0)),
        result=dict(status='computed',Q_final=q0+observed,quadratic=_quadratic(delta),nonlinear_success=True),
        diagnostic=dict(complete=True),repeated_position=False,first_proposal_id=cid)


def _proposal(delta,cid):
    return dict(proposal_id=cid,level_index=0,role='reference',group_id='parity_00',source_cell_id='A/0/0',
        delta_pixels=list(delta),is_zero=delta==[0.,0.],factor=.5,repeated_position=False,first_proposal_id=cid)


def _pair(module,delta=(.25,.125),**kwargs):
    plus=_row(delta,'plus',**kwargs);opposite=[-x for x in delta];minus=_row(opposite,'minus',**kwargs)
    baseline=dict(weighted_rss=kwargs.get('q0',64.),status='refused',accepted=False)
    return module._pair(plus,minus,baseline,_proposal(list(delta),'plus'),_proposal(opposite,'minus'))


def test_odd_and_even_polynomial_components_keep_the_nonzero_origin_bias(module):
    pair=_pair(module)
    assert pair['odd_component_O']==1.
    assert pair['even_component_E']==.875
    assert pair['directional_quotient_D']==pytest.approx(1./math.hypot(.25,.125))
    assert pair['odd_to_even_abs_ratio']==pytest.approx(1./.875)
    assert pair['stored_GN_prediction']==.75
    assert pair['even_over_GN_ratio']==pytest.approx(.875/.75)
    assert pair['own_Qref']==64.


def test_even_polynomial_never_creates_a_linear_component(module):
    pair=_pair(module,linear=False)
    assert pair['odd_component_O']==0.
    assert pair['directional_quotient_D']==0.
    assert pair['even_component_E']==.875


def test_each_problem_uses_its_own_baseline_cost(module):
    first=_pair(module,q0=64.);second=_pair(module,q0=4096.)
    for key in ('odd_component_O','even_component_E','directional_quotient_D'):assert first[key]==second[key]
    assert second['own_Qref']==4096.


def test_zero_even_component_yields_unknown_ratio_instead_of_zero(module):
    pair=_pair(module,bias=-.75)
    assert pair['even_component_E']==0.
    assert pair['odd_to_even_abs_ratio'] is None
    assert pair['unknown_reasons']


@pytest.mark.parametrize('fault',['missing','unavailable','asymmetric','prerequisite','zero_prediction'])
def test_gn_comparison_unknown_unless_available_and_symmetric(module,fault):
    plus=_row([.25,.125],'plus');minus=_row([-.25,-.125],'minus')
    if fault=='missing':plus['result']['quadratic']=None
    elif fault=='unavailable':plus['result']['quadratic']['available']=False
    elif fault=='asymmetric':plus['result']['quadratic']['predicted_delta_Q']+=.25
    elif fault=='prerequisite':plus['result']['quadratic']['prerequisites']['rank']='not_met'
    else:
        for row in (plus,minus):row['result']['quadratic']['predicted_delta_Q']=0.
    pair=module._pair(plus,minus,dict(weighted_rss=64.,status='refused',accepted=False),_proposal([.25,.125],'plus'),_proposal([-.25,-.125],'minus'))
    assert pair['even_over_GN_ratio'] is None
    assert pair['unknown_reasons']


@pytest.mark.parametrize('minus_prediction',[1e-12,2e-12])
def test_tiny_gn_predictions_use_strict_relative_symmetry_without_floor_one(module,minus_prediction):
    plus=_row([.25,.125],'plus');minus=_row([-.25,-.125],'minus')
    plus['result']['quadratic']['predicted_delta_Q']=1e-12
    minus['result']['quadratic']['predicted_delta_Q']=minus_prediction
    pair=module._pair(plus,minus,dict(weighted_rss=64.,status='refused',accepted=False),
                      _proposal([.25,.125],'plus'),_proposal([-.25,-.125],'minus'))
    if minus_prediction==1e-12:
        assert pair['stored_GN_prediction']==1e-12
        assert pair['even_over_GN_ratio']==pytest.approx(.875/1e-12)
    else:
        assert pair['stored_GN_prediction'] is pair['even_over_GN_ratio'] is None
        assert pair['unknown_reasons']['even_over_GN_ratio']=='GN_predictions_not_symmetric'


def _ledger():
    """FR : Déclarer 400 valeurs polynomiales, sans simuler un solveur.
    EN: Declare 400 polynomial values without simulating a solver.
    """
    roles={};rows=[];proposals=[];first={}
    for r,role in enumerate(('reference','witness')):
        roles[role]=dict(selection=dict(source_cases=[dict(weighted_rss=float(2**(6+2*r+g)),
            status='refused' if r==0 else 'accepted',accepted=bool(r)) for g in range(2)]))
    for level,factor in enumerate((.5,.25,.125,.0625)):
        for role in ('reference','witness'):
            for group,group_id in enumerate(('parity_00','parity_01')):
                baseline=roles[role]['selection']['source_cases'][group]
                for ix,x in enumerate((-.5,-.25,0.,.25,.5)):
                    for iy,y in enumerate((-.5,-.25,0.,.25,.5)):
                        cid=f'L{level+1}/{role}/{"AB"[group]}/{ix}/{iy}';delta=[x*factor,y*factor]
                        row=_row(delta,cid,q0=baseline['weighted_rss'])
                        key=(role,group_id,*delta);repeat=key in first;first.setdefault(key,cid)
                        row.update(role=role,group_id=group_id,group_index=group,level=level+1,
                            source_cell_id=f'{"AB"[group]}/{ix}/{iy}',factor=factor,proposal_id=cid,
                            repeated_position=repeat,first_proposal_id=first[key])
                        proposal=_proposal(delta,cid)
                        proposal.update(role=role,group_id=group_id,level_index=level,
                            source_cell_id=row['source_cell_id'],factor=factor,repeated_position=repeat,first_proposal_id=first[key])
                        rows.append(row);proposals.append(proposal)
    protocol=dict(schema='gar-small-displacement-protocol-1',input_kind='synthetic',execution_authorized=False,
        complete=True,products_valid=True,exit_code=0,proposals=proposals,source_problem_context=roles,
        source_manifest=dict(input_kind='synthetic',frame=dict(local_copy='local/never-opened.fit',sha256='1'*64)),
        counts=dict(proposals=400,zero=16,nonzero=384,unique_positions=292,repeated_positions=108),factors=[.5,.25,.125,.0625])
    summary=dict(schema='gar-real-small-displacement-summary-1',input_kind='synthetic',complete=True,products_valid=True,
        exit_code=0,execution_complete=True,cells=rows,counts=dict(requested_cells=400,recorded_states=400,
        states=dict(computed=400,blocked=0,interrupted=0,unprocessed=0)))
    return summary,protocol


def test_all_pairs_cover_nonzero_cells_once_and_keep_the_sixteen_biased_zeros_separate(module):
    summary,protocol=_ledger();before=copy.deepcopy((summary,protocol))
    pairs,zeros=module._analyze_rows(summary,protocol)
    assert len(pairs)==192 and len(zeros)==16
    used=[cid for p in pairs for cid in (p['plus_cell_id'],p['minus_cell_id'])]
    assert len(used)==len(set(used))==384
    for pair in pairs:
        dx,dy=pair['positive_delta_pixels'];assert dx>0 or dx==0 and dy>0
        assert pair['negative_delta_pixels']==[-dx,-dy]
        assert pair['odd_component_O']==pytest.approx(2.*dx+4.*dy)
        assert pair['even_component_E']==pytest.approx(.125+8.*dx*dx+16.*dy*dy)
    assert (summary,protocol)==before


@pytest.mark.parametrize('fault',['missing','duplicate','wrong_group','wrong_delta','wrong_Qref','nonfinite','wrong_zero'])
def test_malformed_full_ledger_is_refused(module,workspace,monkeypatch,fault):
    paths,summary,protocol=_pipeline(module,workspace,monkeypatch)
    if fault=='missing':summary['cells'].pop()
    elif fault=='duplicate':summary['cells'][-1]=copy.deepcopy(summary['cells'][0])
    elif fault=='wrong_group':summary['cells'][0]['group_id']='parity_10'
    elif fault=='wrong_delta':summary['cells'][0]['delta_pixels']=[99.,99.]
    elif fault=='wrong_Qref':summary['cells'][0]['historical_Q0']+=1.
    elif fault=='nonfinite':summary['cells'][0]['result']['Q_final']=float('nan')
    else:
        zero=next(r for r in summary['cells'] if r['delta_pixels']==[0.,0.]);zero['observed_delta_Q']=0.
    if fault=='nonfinite':
        paths['summary'].write_text(json.dumps(summary),encoding='utf-8')
    else:_save(paths['summary'],summary)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')


def test_foreign_base_refused_before_any_filesystem_probe(module,monkeypatch):
    monkeypatch.setattr(module,'BASE',Path('D:/not-accessed'))
    def forbidden(*a,**kw):raise AssertionError('No filesystem probe on another drive')
    monkeypatch.setattr(Path,'is_symlink',forbidden)
    with pytest.raises(ValueError):module._safe('local/unopened.json')


def _pipeline(module,workspace,monkeypatch,mask_representation='native'):
    """FR : Construire des preuves IO déclarées, pas des reçus astronomiques.
    EN: Build declared IO evidence, not astronomical receipts.
    Only the older lineage reconstruction is doubled; new guards remain real.
    """
    summary,protocol=_ledger();bias=2**-20
    for role in ('reference','witness'):
        for base in protocol['source_problem_context'][role]['selection']['source_cases']:
            base.update(shape=dict(sigma_x=2.,sigma_y=3.,rho=.1),centre_native_pixels=[20.,22.],
                        coefficients=[base['weighted_rss']/64.+j for j in range(4)],degrees_of_freedom=101)
    for row in summary['cells']:
        base=protocol['source_problem_context'][row['role']]['selection']['source_cases'][row['group_index']]
        declared=_row(row['delta_pixels'],row['cell_id'],bias=bias,q0=base['weighted_rss'])
        row.update({k:declared[k] for k in ('result','observed_delta_Q','observed_relative_cost_change')})
        initial=[math.log(2.),math.log(3.),.1]
        row['result'].update(delta_Q=row['observed_delta_Q'],initial_nuisance=initial,
            held_centre_native_pixels=[base['centre_native_pixels'][i]+row['delta_pixels'][i] for i in (0,1)],
            baseline_coefficients=base['coefficients'],historical_degrees_of_freedom=101,
            linear_active_bounds=([-1.,0,1.,-0.] if mask_representation=='mixed' else [0.0]*4 if mask_representation=='native' else [0]*4),
            nonlinear_active_bounds=[-1,0.,1] if mask_representation=='mixed' else [0]*3,residual_calls=2)
        dx,dy=row['delta_pixels']
        row['result'].update(final_shape=dict(sigma_x=2.+dx,sigma_y=3.+dy,rho=.1+dx-dy),
            final_coefficients=[base['coefficients'][j]+(j+1)*dx+(j+2)*dy for j in range(4)],nonlinear_nfev=1)
        row.update(reason=None,baseline_reconstructed_Q=base['weighted_rss'],baseline_reconstruction_passed=True,
            zero_reproduction_passed=True if row['delta_pixels']==[0.,0.] else None,
            diagnostic=dict(complete=True,status='complete',fields=dict(njev=0)),
            adapter_records=[dict(initial=initial,observed_residual_calls=0,jacobians=[],declared_IO_fixture=True)])
        row['diagnostic']['fields'].update(nfev=1,status=1,message='Declared fixture stop',success=True,optimality=abs(dx)+abs(dy))
    analysis=workspace/'lineage.json';_save(analysis,dict(input_kind='synthetic',declared_IO_fixture=True))
    protocol.update(source_sha256=module.S24_SOURCE_SHA,S23_source_sha256=module.S23_SOURCE_SHA,
        input_analysis_sha256=_sha(analysis),input_JSON_pins=[dict(path=analysis.relative_to(workspace.parent).as_posix(),sha256=_sha(analysis))])
    protocol.update({key:False for key in ('new_covariance_computed','historical_decisions_changed','locality_threshold_fitted',
        'correlation_fitted','best_position_selected','physical_cause_inferred','instrumental_precision_qualified')})
    original=copy.deepcopy(protocol)
    monkeypatch.setattr(module,'_validate_analysis',lambda a:dict(plan=dict(roles=original['source_problem_context'],manifest=original['source_manifest']),states=[]))
    monkeypatch.setattr(module,'_proposals',lambda s:copy.deepcopy(original['proposals']))
    pp=workspace/'protocol.json';_save(pp,protocol);pd=_sha(pp)
    authorization=dict(schema='gar-real-small-displacement-authorization-1',input_kind='synthetic',protocol_sha256=pd,
        frame=copy.deepcopy(protocol['source_manifest']['frame']),scope='S27_fixed_400_cell_trial',execution_authorized=True,
        maximum_new_fits=400,maximum_native_decodes=16,protocol_execution_authorized=False)
    ap=workspace/'authorization.json';_save(ap,authorization)
    apin=dict(path=ap.relative_to(workspace.parent).as_posix(),sha256=_sha(ap))
    before=dict(schema='gar-real-small-displacement-source-profile-1',tool_sha256=module.S27_SOURCE_SHA,primitive_sha256=module.PRIMITIVE_SHA,authorization_pin=apin,
        package_version='0.17.0a31',normalized_bytes_written=False,normalized_bytes_executed=False)
    scope=module._scope('synthetic');previous=[];zero_pins={}
    for level in (1,2,3,4):
        for role in ('reference','witness'):
            for stem in ('zero','profile'):
                folder=workspace/'runs'/f'level-{level}'/role/stem;folder.mkdir(parents=True)
                cells=[copy.deepcopy(row) for row in summary['cells'] if row['level']==level and row['role']==role
                       and (row['delta_pixels']==[0.,0.]) is (stem=='zero')]
                zp=[] if stem=='zero' else zero_pins[(level,role)]
                product=dict(schema='gar-real-small-displacement-'+stem+'-1',complete=True,products_valid=True,exit_code=0,
                    level=level,role=role,input_kind='synthetic',protocol_sha256=pd,authorization_pin=apin,
                    source_profile_before=before,source_profile_after=before,previous_phase_pins=copy.deepcopy(previous),
                    zero_product_pins=zp,zero_gate_passed=True,sources_unchanged=True,inputs_unchanged=True,cells=cells,**scope,
                    counts=dict(cells=len(cells),native_pixel_decodes=1,native_pixel_decode_attempts=1,new_fits_attempted=len(cells),
                    residual_calls=2*len(cells),known_residual_calls=2*len(cells),interrupted_fit_residual_calls_unknown=False,
                    retained_adapter_records=len(cells),retained_jacobian_records=0,complete_diagnostics=len(cells)))
                path=folder/(stem+'.json');_save(path,product)
                seal=dict(schema='gar-real-small-displacement-'+stem+'-seal-1',complete=True,products_valid=True,exit_code=0,
                    level=level,role=role,input_kind='synthetic',protocol_sha256=pd,authorization_pin=apin,source_profile=before,
                    zero_product_pins=zp,product_sha256=_sha(path),**scope)
                sp=folder/(stem+'-seal.json');_save(sp,seal)
                pins=[dict(path=p.relative_to(workspace.parent).as_posix(),sha256=_sha(p)) for p in (path,sp)]
                if stem=='zero':zero_pins[(level,role)]=pins
                previous+=pins
    summary.update(source_profile_before=before,source_profile_after=before,authorization_pin=apin,protocol_sha256=pd,
        sealed_phase_pins=previous,**scope,
        counts=dict(requested_cells=400,recorded_states=400,states=dict(computed=400,blocked=0,interrupted=0,unprocessed=0),
            new_fits_attempted=400,native_pixel_decodes=16,native_pixel_decode_attempts=16,known_residual_calls=800,
            retained_adapter_records=400,retained_jacobian_records=0,complete_diagnostics=400,residual_calls=800,
            interrupted_fit_residual_calls_unknown=False))
    path=workspace/'summary.json';_save(path,summary)
    pairs,zeros=module._analyze_rows(summary,protocol)
    asymmetry=dict(schema='gar-cost-asymmetry-v2-analysis-1',input_kind='synthetic',complete=True,products_valid=True,
        exit_code=0,source_sha256=_sha(ROOT/'examples/inspect_cost_asymmetry_v2.py'),
        input_summary_sha256=_sha(path),input_protocol_sha256=pd,authorization_pin=apin,
        input_JSON_pins=[dict(path=p.relative_to(workspace.parent).as_posix(),sha256=_sha(p)) for p in workspace.rglob('*.json')],
        counts=dict(source_cells=400,pairs=192,zeros=16),pairs=pairs,zeros=zeros,
        new_fits=0,new_pixel_decodes=0,new_PRF_calls=0,new_gradient_calls=0,new_covariance_computed=False,
        historical_decisions_changed=False,zero_costs_subtracted=False,costs_recentered=False,slope_fitted=False,
        best_direction_selected=False,locality_threshold_fitted=False,physical_cause_inferred=False,gradient_measured=False,
        instrumental_precision_qualified=False)
    asym=workspace/'asymmetry.json';_save(asym,asymmetry)
    return dict(summary=path,protocol=pp,authorization=ap,asymmetry=asym),summary,protocol


def _analyze(module,paths,output,**extra):
    return module.analyze(paths['summary'],expected_summary_sha=extra.get('summary_sha',_sha(paths['summary'])),
        protocol_path=paths['protocol'],expected_protocol_sha=extra.get('protocol_sha',_sha(paths['protocol'])),
        authorization_path=paths['authorization'],expected_authorization_sha=extra.get('authorization_sha',_sha(paths['authorization'])),
        asymmetry_path=paths['asymmetry'],expected_asymmetry_sha=extra.get('asymmetry_sha',_sha(paths['asymmetry'])),output=output)


@pytest.mark.parametrize('mask_representation',['native','integer','mixed'])
def test_complete_analysis_preserves_bias_zeros_and_has_no_new_fit_counters(module,workspace,monkeypatch,mask_representation):
    paths,summary,protocol=_pipeline(module,workspace,monkeypatch,mask_representation)
    original_masks=copy.deepcopy([r['result']['linear_active_bounds'] for r in summary['cells']])
    result=_analyze(module,paths,workspace/'out')
    assert result['schema']=='gar-recorded-direction-traces-1'
    assert result['counts']==dict(tracks=48,levels_per_track=4,pairs=192,nonzero_cells=384,zeros=16,
        position_groups=292,position_occurrences=400,repeated_occurrences=108)
    assert result['exit_code']==0 and result['complete'] and result['products_valid']
    assert all(z['observed_delta_Q']==2**-20 for z in result['zeros'])
    assert all(result[k]==0 for k in ('new_fits','new_pixel_decodes','new_PRF_calls','new_gradient_calls'))
    assert result['zero_costs_subtracted'] is result['costs_recentered'] is result['gradient_measured'] is False
    assert (workspace/'out/report.md').is_file()
    assert [r['result']['linear_active_bounds'] for r in summary['cells']]==original_masks
    expected_types=(float,int,float,float) if mask_representation=='mixed' else (float,)*4 if mask_representation=='native' else (int,)*4
    assert all(tuple(type(value) for value in zero['result']['linear_active_bounds'])==expected_types for zero in result['zeros'])


@pytest.mark.parametrize('field',['summary','protocol','authorization','asymmetry'])
def test_explicit_input_sha_is_enforced(module,workspace,monkeypatch,field):
    paths,*_=_pipeline(module,workspace,monkeypatch)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out',**{field+'_sha':'0'*64})


def test_phase_pin_modified_after_receipt_is_refused(module,workspace,monkeypatch):
    paths,summary,*_=_pipeline(module,workspace,monkeypatch)
    pin=summary['sealed_phase_pins'][0];path=workspace.parent/pin['path']
    path.write_text(path.read_text(encoding='utf-8')+' ',encoding='utf-8')
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')


def test_late_dependency_change_invalidates_published_analysis(module,workspace,monkeypatch):
    paths,*_=_pipeline(module,workspace,monkeypatch);original=module._publish
    def publish(out,result,integrity):
        checks=0
        def late():
            nonlocal checks
            integrity();checks+=1
            if checks==1:
                paths['authorization'].write_text(paths['authorization'].read_text(encoding='utf-8')+' ',encoding='utf-8')
        return original(out,result,late)
    monkeypatch.setattr(module,'_publish',publish)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')
    result=json.loads((workspace/'out/tracks.json').read_text(encoding='utf-8'))
    assert result['exit_code']==2 and not result['complete'] and not result['products_valid']


@pytest.mark.parametrize('field,size',[('linear_active_bounds',4),('nonlinear_active_bounds',3)])
@pytest.mark.parametrize('invalid',[True,False,'0',None,float('nan'),float('inf'),-float('inf'),2.,.9999999999999999,-1.0000000000000002])
def test_non_numeric_or_non_exact_mask_category_is_refused_without_rounding(module,workspace,monkeypatch,field,size,invalid):
    paths,summary,protocol=_pipeline(module,workspace,monkeypatch)
    summary['cells'][0]['result'][field]=[invalid]+[0]*(size-1)
    authorization=json.loads(paths['authorization'].read_text(encoding='utf-8'))
    pin=dict(path=paths['authorization'].relative_to(workspace.parent).as_posix(),sha256=_sha(paths['authorization']))
    with pytest.raises(ValueError,match='Invalid bounds'):
        module._validate_bundle(summary,protocol,authorization,_sha(paths['protocol']),pin)


@pytest.mark.parametrize('field,values',[('linear_active_bounds',[0.]*3),('nonlinear_active_bounds',[0]*4)])
def test_mask_historical_list_lengths_are_unchanged(module,workspace,monkeypatch,field,values):
    paths,summary,protocol=_pipeline(module,workspace,monkeypatch)
    summary['cells'][0]['result'][field]=values
    authorization=json.loads(paths['authorization'].read_text(encoding='utf-8'))
    pin=dict(path=paths['authorization'].relative_to(workspace.parent).as_posix(),sha256=_sha(paths['authorization']))
    with pytest.raises(ValueError,match='Invalid bounds'):
        module._validate_bundle(summary,protocol,authorization,_sha(paths['protocol']),pin)


def test_historical_reader_still_refuses_native_float_mask(workspace,monkeypatch):
    """FR : Conserver la vraie garde S28 ; seule la lignée IO est doublée.
    EN: Preserve the actual S28 guard; only the IO lineage is doubled.
    """
    path=ROOT/'examples/inspect_cost_asymmetry.py';before=_sha(path)
    spec=importlib.util.spec_from_file_location('old_mask_reader_'+uuid.uuid4().hex,path)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    paths,summary,protocol=_pipeline(old,workspace,monkeypatch)
    authorization=json.loads(paths['authorization'].read_text(encoding='utf-8'))
    pin=dict(path=paths['authorization'].relative_to(workspace.parent).as_posix(),sha256=_sha(paths['authorization']))
    with pytest.raises(ValueError,match='Invalid bounds'):
        old._validate_bundle(summary,protocol,authorization,_sha(paths['protocol']),pin)
    assert _sha(path)==before=='fb0d84ef6550167bd454ae060200a3d660b5feaed6e2db44c9cb67e0b883590c'


def test_pairing_and_arithmetic_AST_match_frozen_S28(workspace):
    old=ast.parse((ROOT/'examples/inspect_cost_asymmetry.py').read_text(encoding='utf-8'))
    new=ast.parse(SCRIPT.read_text(encoding='utf-8'))
    for name in ('_pair','_quotient','_analyze_rows'):
        a=next(n for n in old.body if isinstance(n,ast.FunctionDef) and n.name==name)
        b=next(n for n in new.body if isinstance(n,ast.FunctionDef) and n.name==name)
        assert ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False)


def test_nominal_direction_tracks_preserve_collinear_lengths_signs_and_own_references(module,workspace,monkeypatch):
    paths,summary,protocol=_pipeline(module,workspace,monkeypatch)
    asymmetry=json.loads(paths['asymmetry'].read_text(encoding='utf-8'))
    tracks,positions,zeros=module._trace_tracks(summary,protocol,asymmetry)
    assert len(tracks)==48 and len(positions)==292 and len(zeros)==16
    keys={(t['role'],t['group_id'],*t['nominal_positive_delta_pixels']) for t in tracks}
    assert len(keys)==48
    for role in ('reference','witness'):
        for group in ('parity_00','parity_01'):
            assert (role,group,0.,.25) in keys and (role,group,0.,.5) in keys
            assert (role,group,.25,.25) in keys and (role,group,.5,.5) in keys
    for track in tracks:
        assert [s['level'] for s in track['steps']]==[1,2,3,4]
        previous=None
        for step in track['steps']:
            h=[x*step['factor'] for x in track['nominal_positive_delta_pixels']]
            assert step['plus']['delta_pixels']==h and step['minus']['delta_pixels']==[-x for x in h]
            dx,dy=h;plus=step['plus'];minus=step['minus'];delta=step['differences_plus_minus']
            assert delta['shape']['sigma_x']==pytest.approx(2*dx)
            assert delta['shape']['sigma_y']==pytest.approx(2*dy)
            assert delta['shape']['rho']==pytest.approx(2*(dx-dy))
            assert delta['coefficients']==pytest.approx([2*((j+1)*dx+(j+2)*dy) for j in range(4)])
            baseline=protocol['source_problem_context'][track['role']]['selection']['source_cases'][0 if track['group_id']=='parity_00' else 1]
            assert plus['original_parameters']['coefficients']==baseline['coefficients']
            assert plus['own_Qref']==baseline['weighted_rss']
            assert step['differences_from_baseline']['plus']['shape']['sigma_x']==pytest.approx(dx)
            assert step['differences_from_baseline']['minus']['shape']['sigma_x']==pytest.approx(-dx)
            if previous is None:
                assert step['differences_previous_level'] is None and step['previous_level_unknown_reason']
            else:
                expected=dx-previous['plus']['delta_pixels'][0]
                assert step['differences_previous_level']['plus']['shape']['sigma_x']==pytest.approx(expected)
            previous=step


@pytest.mark.parametrize('bad',[None,True,'2',float('nan'),float('inf')])
def test_missing_or_invalid_parameter_values_remain_unknown_with_reasons(module,bad):
    params=module._parameters(dict(sigma_x=bad,sigma_y=3.,rho=.1),[1.,bad,3.,4.])
    assert params['shape']['sigma_x'] is None and params['coefficients'][1] is None
    assert params['unknown_reasons']['sigma_x'] and params['unknown_reasons']['coefficients.1']
    difference=module._parameter_difference(params,module._parameters(dict(sigma_x=2.,sigma_y=3.,rho=.1),[1.,2.,3.,4.]))
    assert difference['shape']['sigma_x'] is None and difference['coefficients'][1] is None
    assert difference['unknown_reasons']


def test_missing_stop_fields_and_native_masks_are_retained_without_invented_zeros(module,workspace,monkeypatch):
    _,summary,protocol=_pipeline(module,workspace,monkeypatch)
    row=copy.deepcopy(summary['cells'][0]);row['diagnostic']['fields'].pop('optimality')
    state=module._recorded_state(row,protocol['source_problem_context'][row['role']]['selection']['source_cases'][row['group_index']])
    assert state['stop']['optimality'] is None and state['unknown_reasons']['stop.optimality']
    assert all(type(v) is float for v in state['linear_active_bounds'])
    assert state['stop']['status']==1 and state['stop']['message']=='Declared fixture stop'


def test_repeated_offset_differences_are_preserved_and_never_a_rejection(module,workspace,monkeypatch):
    paths,summary,protocol=_pipeline(module,workspace,monkeypatch)
    asymmetry=json.loads(paths['asymmetry'].read_text(encoding='utf-8'))
    # FR : Même décalage au centre, valeur conservée différente à un autre niveau.
    # EN: Same central offset, different retained value at another level.
    changed=next(r for r in summary['cells'] if r['level']==2 and r['role']=='reference' and r['group_id']=='parity_00' and r['delta_pixels']==[0.,0.])
    changed['result']['final_shape']['sigma_x']+=.01
    asymmetry['zeros']=copy.deepcopy([r for r in summary['cells'] if r['delta_pixels']==[0.,0.]])
    tracks,groups,zeros=module._trace_tracks(summary,protocol,asymmetry)
    group=next(g for g in groups if g['role']=='reference' and g['group_id']=='parity_00' and g['delta_pixels']==[0.,0.])
    assert len(group['occurrences'])==4 and group['is_repeated'] is True
    assert group['all_recorded_values_equal'] is False and group['mismatch_is_descriptive_not_rejection'] is True
    assert sum(len(g['occurrences']) for g in groups)==400
    assert sum(len(g['occurrences'])-1 for g in groups)==108


@pytest.mark.parametrize('fault',['pair','zero','source','input_sha','scope'])
def test_s29_substitution_is_refused_before_direction_publication(module,workspace,monkeypatch,fault):
    paths,*_=_pipeline(module,workspace,monkeypatch)
    asymmetry=json.loads(paths['asymmetry'].read_text(encoding='utf-8'))
    if fault=='pair':asymmetry['pairs'][0]['odd_component_O']+=1.
    elif fault=='zero':asymmetry['zeros'][0]['observed_delta_Q']=0.
    elif fault=='source':asymmetry['source_sha256']='0'*64
    elif fault=='input_sha':asymmetry['input_summary_sha256']='0'*64
    else:asymmetry['gradient_measured']=True
    _save(paths['asymmetry'],asymmetry)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')
    assert not (workspace/'out/tracks.json').exists()


@pytest.mark.parametrize('fault',['missing','duplicate','nominal_sign'])
def test_direction_coverage_and_positive_nominal_contract_is_enforced(module,workspace,monkeypatch,fault):
    paths,summary,protocol=_pipeline(module,workspace,monkeypatch)
    asymmetry=json.loads(paths['asymmetry'].read_text(encoding='utf-8'))
    if fault=='missing':asymmetry['pairs'].pop()
    elif fault=='duplicate':asymmetry['pairs'].append(copy.deepcopy(asymmetry['pairs'][0]))
    else:asymmetry['pairs'][0]['positive_delta_pixels']=[-x for x in asymmetry['pairs'][0]['positive_delta_pixels']]
    with pytest.raises(ValueError):module._trace_tracks(summary,protocol,asymmetry)
