# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier un exécuteur fictif sans archive sélectionnée.
EN: Check a fictional executor without a selected archive."""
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
import ast
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]

SCRIPT = ROOT / 'examples/run_real_small_displacement_trial.py'

PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d27-control/tests')))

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
                    assert target in (SCRIPT, ROOT / 'examples/describe_stellar_locality.py', ROOT / 'examples/profile_stellar_centre_information.py', ROOT / 'examples/small_displacement_profile.py', ROOT / 'examples/run_small_displacement_trial_v2.py'), 'Only pinned domain metadata modules'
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


def _protocol():
    """FR : Déclarer un registre de contrôle, sans reçu astronomique.
    EN: Declare an orchestration ledger without an astronomical receipt.
    """
    roles={}
    for role in ('reference','witness'):
        roles[role]=dict(selection=dict(source_cases=[dict(weighted_rss=10.+g+(490. if role=='witness' else 0.),centre_native_pixels=[20.,22.],
            coefficients=[3.,4.,5.,6.],shape=dict(sigma_x=2.,sigma_y=3.,rho=.1),declared_fixture=True) for g in range(2)],
            guide=dict(x=20.,y=22.),frame=dict(local_copy='local/never-opened.fit',sha256='1'*64),shape_native=[64,64],
            reader_descriptor=dict(dimensions=[64,64],synthetic=True)),
            problems=[dict(problem_id=label,group_id=group,epoch=0,label=role,case_id='primary')
                      for label,group in zip(('A','B'),('parity_00','parity_01'))])
    rows=[];seen={}
    for level,factor in enumerate((.5,.25,.125,.0625)):
        for role in ('reference','witness'):
            for g,group in enumerate(('parity_00','parity_01')):
                for ix,x in enumerate((-.5,-.25,0.,.25,.5)):
                    for iy,y in enumerate((-.5,-.25,0.,.25,.5)):
                        cid=f'{"AB"[g]}/{ix}/{iy}';pid=f'L{level+1}/{role}/{cid}';delta=[x*factor,y*factor]
                        key=(role,group,*delta);repeated=key in seen;seen.setdefault(key,pid)
                        rows.append(dict(proposal_id=pid,source_cell_id=cid,level_index=level,factor=factor,role=role,group_id=group,
                            delta_pixels=delta,is_zero=delta==[0.,0.],repeated_position=repeated,first_proposal_id=seen[key],
                            inherited_state=dict(role=role,cell_id=cid,group_id=group,delta_pixels=[x,y]),
                            observed_new_Q=None,observed_new_delta_Q=None,observed_over_predicted_ratio=None,executed=False))
    return dict(schema='gar-small-displacement-protocol-1',input_kind='synthetic',execution_authorized=False,
        complete=True,products_valid=True,exit_code=0,proposals=rows,source_problem_context=roles,
        source_manifest=dict(input_kind='synthetic',frame=dict(local_copy='local/never-opened.fit',sha256='1'*64)),factors=[.5,.25,.125,.0625])


def _authorization(protocol):
    """FR : Déclarer le seul mandat de la fixture. EN: Declare only this fixture's mandate."""
    return dict(schema='gar-real-small-displacement-authorization-1',input_kind=protocol.get('input_kind','synthetic'),
        protocol_sha256='a'*64,frame=copy.deepcopy(protocol.get('source_manifest',{}).get('frame',dict(local_copy='local/never-opened.fit',sha256='1'*64))),
        scope='S27_fixed_400_cell_trial',execution_authorized=True,maximum_new_fits=400,maximum_native_decodes=16,protocol_execution_authorized=False)


def _load(module,path,digest):
    protocol=json.loads(path.read_text(encoding='utf-8'));receipt=_authorization(protocol);receipt['protocol_sha256']=digest
    ap=path.parent/'authorization.json';_save(ap,receipt)
    return module._load_protocol(path,digest,ap,_sha(ap))


@pytest.mark.parametrize('level',[1,2,3,4])
@pytest.mark.parametrize('role',['reference','witness'])
def test_fixed_entries_preserve_level_role_groups_and_declared_deltas(module,level,role):
    protocol=_protocol();before=copy.deepcopy(protocol)
    zeros=module._entries(protocol,level,role,True);others=module._entries(protocol,level,role,False)
    assert len(zeros)==2 and len(others)==48
    assert [e['group_id'] for e in zeros]==['parity_00','parity_01']
    assert all(e['delta_pixels']==[0.,0.] for e in zeros)
    assert all(e['delta_pixels']!=[0.,0.] for e in others)
    assert len({e['cell_id'] for e in zeros+others})==50
    assert protocol==before


@pytest.mark.parametrize('kind',['private_local_copy','unknown',None])
def test_real_or_undeclared_protocol_refused_before_hash_or_old_driver(module,workspace,monkeypatch,kind):
    path=workspace/'protocol.json';_save(path,dict(input_kind=kind))
    def forbidden(*a,**k):raise AssertionError('Real protocol must stop before hashing or loading old driver')
    for name in ('_s21','_s24','_current_profile','_source_hash','_hash'):
        if hasattr(module,name):monkeypatch.setattr(module,name,forbidden)
    with pytest.raises(ValueError):_load(module,path,'0'*64)


def test_cli_entry_point_follows_all_implementations():
    text=SCRIPT.read_text(encoding='utf-8')
    main=text.rfind("if __name__=='__main__'")
    assert main>=0
    for name in ('_run','summarize','zero','profile'):assert text.index('def '+name+'(')<main


@pytest.mark.parametrize('level,role',[(0,'reference'),(5,'reference'),(True,'reference'),(1,'other')])
def test_outside_fixed_levels_and_roles_is_refused(module,level,role):
    with pytest.raises(ValueError):module._entries(_protocol(),level,role,True)


@pytest.mark.parametrize('text',['{"kind":1,"kind":2}','{"value":NaN}','[1,2]'])
def test_metadata_reader_rejects_ambiguous_or_nonfinite_json(module,workspace,text):
    path=workspace/'bad.json';path.write_text(text,encoding='utf-8')
    with pytest.raises(ValueError):module._load_verified(path,_sha(path))


def test_current_version_projection_delegates_only_pure_bytes(module,monkeypatch):
    """FR : Le relais ne doit jamais appeler une ancienne porte.
    EN: The adapter must never call an old gate.
    """
    old=b'__version__ = "0.17.0a26"\nmarker=42\n'
    raw=old.replace(b'0.17.0a26',b'0.17.0a31');calls=[]
    def pure(data,current,historical,saved):
        calls.append((data,current,historical,saved))
        assert data.replace(current.encode(),historical.encode())==old
        assert saved==hashlib.sha256(old).hexdigest()
        return dict(only_version_literal_explains_change=True,normalised_bytes_written=False,normalised_bytes_executed=False)
    def forbidden(*a,**k):raise AssertionError('No old version gates')
    legacy=SimpleNamespace(_version_proof=pure,_profile=forbidden)
    s21=SimpleNamespace(_s15=lambda:legacy,_current_profile=forbidden,_load_plan=forbidden,_selection=forbidden)
    monkeypatch.setattr(module,'_s21',lambda:s21)
    result=module._version_proof(raw,hashlib.sha256(old).hexdigest())
    assert len(calls)==1 and calls[0][1:3]==('0.17.0a31','0.17.0a26')
    assert result['normalised_bytes_written'] is result['normalised_bytes_executed'] is False
    assert raw.endswith(b'marker=42\n')


def test_internal_role_view_preserves_original_nuisance_and_is_not_a_receipt(module):
    protocol=_protocol();before=copy.deepcopy(protocol)
    view=module._role_plan(protocol,'witness')
    assert 'schema' not in view
    assert view['selection']==protocol['source_problem_context']['witness']['selection']
    view['selection']['source_cases'][0]['coefficients'][0]=-999.
    assert protocol==before


def _phase(module,root,protocol,level,role,stem,monkeypatch):
    """FR : Écrire un produit IO explicitement fictif. EN: Write an explicitly fictional IO product."""
    out=root/f'level-{level}'/role/stem;out.mkdir(parents=True)
    rows=[dict(**e,result=dict(status='computed',Q_final=10.,residual_calls=3),diagnostic=dict(complete=True))
          for e in module._entries(protocol,level,role,stem=='zero')]
    before={'declared_IO_profile':True,'primitive_sha256':'b'*64,'primitive_numerical_body_proof':{'numerical_body_AST_identical':True},
            'authorization_pin':{'path':'local/authorization.json','sha256':'c'*64}};scope=module._scope('synthetic')
    product=dict(schema='gar-real-small-displacement-'+stem+'-1',complete=True,products_valid=True,exit_code=0,
        input_kind='synthetic',protocol_sha256='a'*64,level=level,role=role,source_profile_before=before,
        source_profile_after=before,zero_gate_passed=True,sources_unchanged=True,inputs_unchanged=True,cells=rows,
        authorization_pin=copy.deepcopy(before['authorization_pin']),
        zero_product_pins=[],counts=dict(cells=len(rows),native_pixel_decodes=1,native_pixel_decode_attempts=1,
        new_fits_attempted=len(rows),residual_calls=3*len(rows),known_residual_calls=3*len(rows),
        interrupted_fit_residual_calls_unknown=False,retained_adapter_records=0,retained_jacobian_records=0,
        complete_diagnostics=len(rows)),**scope)
    _save(out/(stem+'.json'),product)
    seal=dict(schema='gar-real-small-displacement-'+stem+'-seal-1',complete=True,products_valid=True,exit_code=0,
        input_kind='synthetic',protocol_sha256='a'*64,level=level,role=role,source_profile=before,
        product_sha256=_sha(out/(stem+'.json')),zero_product_pins=[],**scope)
    seal['authorization_pin']=copy.deepcopy(before['authorization_pin'])
    _save(out/(stem+'-seal.json'),seal)
    def validate(row,entry,*args):
        assert all(row[k]==v for k,v in entry.items())
    monkeypatch.setattr(module,'_validate_row',validate)
    return out,product,seal,before


@pytest.mark.parametrize('fault',['none','role','level','hash','scope','missing','counter','primitive','authorization','kind'])
def test_phase_seal_binds_level_role_cells_and_scope(module,workspace,monkeypatch,fault):
    protocol=_protocol();out,product,seal,before=_phase(module,workspace/'runs',protocol,1,'reference','zero',monkeypatch)
    if fault=='role':seal['role']='witness'
    elif fault=='level':seal['level']=2
    elif fault=='hash':seal['product_sha256']='0'*64
    elif fault=='scope':seal['real_execution_authorized']=True
    elif fault=='missing':product['cells'].pop()
    elif fault=='counter':product['counts']['native_pixel_decodes']=2
    elif fault=='primitive':
        seal['source_profile']=copy.deepcopy(seal['source_profile']);seal['source_profile']['primitive_sha256']='0'*64
    elif fault=='authorization':
        seal['source_profile']=copy.deepcopy(seal['source_profile']);seal['source_profile']['authorization_pin']['sha256']='0'*64
    elif fault=='kind':product['input_kind']=seal['input_kind']='private_local_copy'
    if fault in ('missing','counter','kind'):
        _save(out/'zero.json',product);seal['product_sha256']=_sha(out/'zero.json')
    _save(out/'zero-seal.json',seal)
    args=(out,'zero',protocol,'a'*64,1,'reference',before)
    if fault=='none':
        doc,pins=module._read_product(*args);assert len(doc['cells'])==2 and len(pins)==2
    else:
        with pytest.raises(ValueError):module._read_product(*args)


def test_later_phase_cannot_start_when_predecessor_missing(module,workspace):
    with pytest.raises((ValueError,FileNotFoundError)):
        module._check_order(workspace/'runs',1,'reference','profile',_protocol(),'a'*64,{'declared':True})


def test_future_existing_phase_is_rejected_before_execution(module,workspace):
    (workspace/'runs/level-4/witness/profile').mkdir(parents=True)
    with pytest.raises(ValueError):
        module._check_order(workspace/'runs',1,'reference','zero',_protocol(),'a'*64,{'declared':True})


def test_wrong_synthetic_protocol_hash_stops_before_metadata_dependency(module,workspace,monkeypatch):
    path=workspace/'protocol.json';_save(path,_protocol())
    def forbidden():raise AssertionError('No metadata dependency before protocol SHA')
    monkeypatch.setattr(module,'_s24',forbidden)
    with pytest.raises(ValueError):_load(module,path,'0'*64)


def _io(module,workspace,monkeypatch,*,lower_zero=False,incident=False,decode_failure=False):
    """FR : Simuler explicitement le lecteur et le solveur, sans créer d'image.
    EN: Explicitly simulate reader and solver without creating an image.
    These doubles test orchestration, never scientific recovery.
    """
    protocol=_protocol();path=workspace/'protocol.json';_save(path,{'declared_IO_fixture':True})
    selection=protocol['source_problem_context']['reference']['selection'];header=selection['reader_descriptor']
    protocol['source_manifest']['frame']=dict(local_copy='local/never-opened.fit',sha256='1'*64)
    receipt=_authorization(protocol);authorization_path=workspace/'authorization.json';_save(authorization_path,receipt)
    authorization_pin=dict(path=authorization_path.relative_to(workspace.parent).as_posix(),sha256=_sha(authorization_path))
    before={'declared_IO_source':True,'authorization_pin':authorization_pin};calls=[];decodes=[]
    image=SimpleNamespace(shape=(64,64),tobytes=lambda:b'declared nonimage bytes')
    def decoded(*a):
        decodes.append(1)
        if decode_failure:raise ValueError('declared reader incident')
        return image,header
    reader=SimpleNamespace(_read_header=lambda p:header,_read_image=decoded)
    engine=SimpleNamespace(**{key:object() for key in ('least_squares','lsq_linear','np','prf')})
    s15=SimpleNamespace(_load_s1=lambda:reader,_budget=lambda *a:None,_context=lambda *a:{'original':True})
    h14=SimpleNamespace(_engines=lambda:engine,_parent_snapshot=lambda e:{'parent':True},_check_parent=lambda *a:None,
                        _snapshot=lambda c:copy.deepcopy(c))
    s16=SimpleNamespace(_baseline_reconstruction=lambda e,c,b,**kw:b['weighted_rss'],
                        _gate=lambda a,b:abs(a-b)<=1e-6*max(1.,abs(a),abs(b)))
    class Incident(ValueError):pass
    def fitted(e,context,base,delta,group):
        calls.append(dict(base=copy.deepcopy(base),delta=list(delta),group=group))
        if incident:
            error=Incident('declared partial solver incident');error.records=[{'residual_calls':7,'partial':True}];raise error
        q=base['weighted_rss']+sum(d*d for d in delta)
        if lower_zero and delta==[0.,0.]:q-=1.
        return dict(result=dict(status='computed',Q_final=q,residual_calls=3),diagnostic=dict(complete=True),adapter_records=[])
    s21=SimpleNamespace(_s15=lambda:s15,_s16=lambda:s16,_h14=lambda:h14,_fit_cell=fitted)
    monkeypatch.setattr(module,'_s21',lambda:s21)
    monkeypatch.setattr(module,'_fit_cell',lambda e,c,b,d,g,level:fitted(e,c,b,d,g))
    def loaded(p,d,a,ad):
        module._READ_PINS[str(authorization_path)]=authorization_pin['sha256']
        return protocol,path,dict(authorization=receipt,authorization_pin=authorization_pin)
    monkeypatch.setattr(module,'_load_protocol',loaded)
    monkeypatch.setattr(module,'_current_profile',lambda *a:before)
    monkeypatch.setattr(module,'_check_loaded_paths',lambda:{'declared_reader':True})
    original_hash=module._hash
    monkeypatch.setattr(module,'_hash',lambda p:'1'*64 if Path(p).suffix.lower() in ('.fit','.fits') else original_hash(p))
    def validate(row,entry,*args):assert all(row[k]==v for k,v in entry.items())
    monkeypatch.setattr(module,'_validate_row',validate)
    def zeros(row,base):
        return dict(zero_reproduction_passed=s16._gate(row['result']['Q_final'],base['weighted_rss']))
    monkeypatch.setattr(module,'_zero_checks',zeros)
    return SimpleNamespace(protocol=protocol,path=path,profile=before,calls=calls,decodes=decodes,authorization_path=authorization_path)


def _phase_run(module,f,workspace,level,role,stem):
    out=workspace/'runs'/f'level-{level}'/role/stem
    kwargs=dict(expected_protocol_sha='a'*64,authorization_path=f.authorization_path,expected_authorization_sha=_sha(f.authorization_path),level=level,role=role,output=out)
    if stem=='profile':kwargs['zero_path']=out.parent/'zero'
    return getattr(module,stem)(f.path,**kwargs)


def test_all_four_hundred_declared_cells_start_from_original_references_and_summary_is_json_only(module,workspace,monkeypatch):
    f=_io(module,workspace,monkeypatch);original=copy.deepcopy(f.protocol)
    for level,role,stem in module._phase_order():_phase_run(module,f,workspace,level,role,stem)
    assert len(f.calls)==400 and len(f.decodes)==16
    for call in f.calls:
        assert call['base']['coefficients']==[3.,4.,5.,6.]
        assert call['base']['centre_native_pixels']==[20.,22.]
    result=module.summarize(f.path,expected_protocol_sha='a'*64,authorization_path=f.authorization_path,expected_authorization_sha=_sha(f.authorization_path),runs=workspace/'runs',output=workspace/'summary')
    assert result['execution_complete'] is True and result['exit_code']==0
    assert result['counts']['states']['computed']==400
    assert result['counts']['new_fits_attempted']==400 and result['counts']['native_pixel_decodes']==16
    assert len(f.calls)==400 and len(f.decodes)==16 and f.protocol==original
    assert result['real_execution_authorized'] is False and f.protocol['execution_authorized'] is False


@pytest.mark.parametrize('kind',['lower_zero','incident','decode_failure'])
def test_gate_or_incident_stops_following_phases_and_retains_all_unknown_states(module,workspace,monkeypatch,kind):
    f=_io(module,workspace,monkeypatch,**{kind:True})
    with pytest.raises(ValueError):_phase_run(module,f,workspace,1,'reference','zero')
    with pytest.raises(ValueError):_phase_run(module,f,workspace,1,'reference','profile')
    before=(len(f.calls),len(f.decodes))
    result=module.summarize(f.path,expected_protocol_sha='a'*64,authorization_path=f.authorization_path,expected_authorization_sha=_sha(f.authorization_path),runs=workspace/'runs',output=workspace/'summary')
    assert result['exit_code']==2 and result['execution_complete'] is False
    assert result['counts']['recorded_states']==400
    assert (len(f.calls),len(f.decodes))==before
    rows=result['cells']
    unknown=[r for r in rows if r['result'] is None]
    assert unknown and all(r['observed_delta_Q'] is None for r in unknown)
    assert all(r['reason'] for r in unknown)
    if kind=='incident':
        partial=next(r for r in rows if r.get('adapter_records'))
        assert partial['adapter_records']==[{'residual_calls':7,'partial':True}]
        assert partial['result'] is None and partial['diagnostic'] is None
        assert result['counts']['residual_calls'] is None


@pytest.mark.parametrize('fault',['source','authorization'])
def test_late_source_change_invalidates_written_phase(module,workspace,monkeypatch,fault):
    f=_io(module,workspace,monkeypatch);original=module._save
    def save(out,stem,result,integrity,**kwargs):
        if stem=='zero':
            checks=0
            def late():
                nonlocal checks
                integrity();checks+=1
                if fault=='authorization' and checks==1:
                    f.authorization_path.write_text(f.authorization_path.read_text(encoding='utf-8')+' ',encoding='utf-8')
                if fault=='source' and checks>1:raise ValueError('declared late source mutation')
            return original(out,stem,result,late,**kwargs)
        return original(out,stem,result,integrity,**kwargs)
    monkeypatch.setattr(module,'_save',save)
    with pytest.raises(ValueError):_phase_run(module,f,workspace,1,'reference','zero')
    doc=json.loads((workspace/'runs/level-1/reference/zero/zero.json').read_text(encoding='utf-8'))
    assert doc['complete'] is False and doc['products_valid'] is False and doc['exit_code']==2


def _metadata(module,workspace,monkeypatch,kind='synthetic'):
    """FR : Double de fermeture déclaré, sans ancien pilote chargé.
    EN: Declared closure double, without loading an old driver.
    """
    protocol=_protocol();protocol['input_kind']=kind;protocol['source_manifest']['input_kind']=kind
    ap=workspace/'analysis.json';_save(ap,{'input_kind':kind,'declared_IO_fixture':True})
    protocol.update(source_sha256=module.S24_SHA,S23_source_sha256='f'*64,input_analysis_sha256=_sha(ap),
        input_JSON_pins=[dict(path=str(ap),sha256=_sha(ap))],
        counts=dict(proposals=400,zero=16,nonzero=384,unique_positions=292,repeated_positions=108),
        new_fits=0,new_pixel_decodes=0,new_PRF_calls=0,new_gradient_calls=0,new_covariance_computed=False,
        historical_decisions_changed=False,locality_threshold_fitted=False,correlation_fitted=False,
        best_position_selected=False,physical_cause_inferred=False,instrumental_precision_qualified=False,
        future_contract=dict(execution_authorized=False,separate_mandate_and_executor_required=True,maximum_new_fits=400,maximum_native_decodes=16,
            phases_per_level_and_role=['two_bilateral_zeros','48_nonzero_cells_after_both_pass'],zero_reference=1e-6,zero_equality_included=True,
            stop_on_increase_or_decrease_outside_reference=True,start_each_cell_from_original_historical_nuisance=True,
            residual='S16 unchanged',rho_adapter='S19 unchanged',solver='TRF/BVLS unchanged',parameters='historical tolerances, bounds and budgets unchanged',
            no_retuning_no_alternate_witness_no_scientific_retry=True))
    original=copy.deepcopy(protocol);legacy=SimpleNamespace(S23_SOURCE_SHA='f'*64,_READ_PINS={},FACTORS=(.5,.25,.125,.0625))
    def loaded(path,digest):
        assert Path(path)==ap and digest==_sha(ap)
        legacy._READ_PINS[str(ap)]=digest
        return json.loads(ap.read_text(encoding='utf-8')),ap,digest
    legacy._load_verified=loaded
    legacy._validate_analysis=lambda a:dict(plan=dict(roles=original['source_problem_context'],manifest=original['source_manifest']),states=[])
    legacy._proposals=lambda s:copy.deepcopy(original['proposals'])
    monkeypatch.setattr(module,'_s24',lambda:legacy)
    return protocol,ap


@pytest.mark.parametrize('fault',['none','contexts','proposals','authorized','counter','source','future_gate','real_lineage'])
def test_protocol_closure_substitution_refused_without_old_pipeline(module,workspace,monkeypatch,fault):
    protocol,ap=_metadata(module,workspace,monkeypatch)
    if fault=='contexts':protocol['source_problem_context']['reference']['selection']['source_cases'][0]['weighted_rss']+=1.
    elif fault=='proposals':protocol['proposals'][0]['delta_pixels'][0]+=1.
    elif fault=='authorized':protocol['execution_authorized']=True
    elif fault=='counter':protocol['new_fits']=1
    elif fault=='source':protocol['source_sha256']='0'*64
    elif fault=='future_gate':protocol['future_contract']['zero_equality_included']=False
    elif fault=='real_lineage':
        _save(ap,{'input_kind':'private_local_copy'});protocol['input_analysis_sha256']=_sha(ap)
        protocol['input_JSON_pins'][0]['sha256']=_sha(ap)
    path=workspace/'protocol.json';_save(path,protocol)
    if fault=='none':
        received,_,_=_load(module,path,_sha(path));assert received['execution_authorized'] is False
    else:
        with pytest.raises(ValueError):_load(module,path,_sha(path))


def _domain_module(path):
    """FR : Charger la garde réelle, sans moteur. EN: Load the real guard without an engine."""
    spec=importlib.util.spec_from_file_location('guard_'+uuid.uuid4().hex,path)
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value);return value


class DomainReached(RuntimeError):pass
class SentinelEngine:
    @property
    def np(self):raise DomainReached('Reached numerical body; no numerical package loaded')


def test_old_primitive_rejects_actual_missing_s25_coordinate_before_engine(workspace):
    path=ROOT/'examples/profile_stellar_centre_information.py';before=_sha(path)
    old=_domain_module(path)
    with pytest.raises(ValueError,match='Unregistered profile cell'):
        old._fit_profile_cell(None,None,None,[-.25,-.125],group=0)
    assert old.GRID==(-.5,-.25,0.,.25,.5) and _sha(path)==before


@pytest.mark.parametrize('level',[1,2,3,4])
def test_all_twenty_five_native_domain_pairs_reach_only_np_sentinel(workspace,level):
    primitive=_domain_module(ROOT/'examples/small_displacement_profile.py')
    historical=primitive._s16();snapshot=dict(historical.__dict__)
    alpha=(.5,.25,.125,.0625)[level-1]
    expected={(x*alpha,y*alpha) for x in (-.5,-.25,0.,.25,.5) for y in (-.5,-.25,0.,.25,.5)}
    assert set(primitive.allowed_offsets(level))==expected and len(primitive.allowed_offsets(level))==25
    for pair in sorted(expected):
        for group in (0,1):
            with pytest.raises(DomainReached):
                primitive.fit_profile_cell(SentinelEngine(),None,None,pair,level=level,group=group)
    assert historical.__dict__.keys()==snapshot.keys()
    assert all(historical.__dict__[key] is value for key,value in snapshot.items())
    assert historical.GRID==(-.5,-.25,0.,.25,.5)


@pytest.mark.parametrize('delta,level,group',[
    ([.123,0.],1,0),([.5,0.],1,0),([-.25,-.1250001],1,0),([True,0.],1,0),
    ([float('nan'),0.],1,0),([float('inf'),0.],1,0),([10**400,0.],1,0),([0.],1,0),([0.,0.],0,0),
    ([0.,0.],5,0),([0.,0.],True,0),([0.,0.],1,2),([0.,0.],1,True)])
def test_arbitrary_or_invalid_domain_is_rejected_before_np_sentinel(workspace,delta,level,group):
    primitive=_domain_module(ROOT/'examples/small_displacement_profile.py')
    with pytest.raises(ValueError):primitive.fit_profile_cell(SentinelEngine(),None,None,delta,level=level,group=group)


def test_numeric_ast_is_identical_to_frozen_s16_after_engine_np(workspace):
    old_path=ROOT/'examples/profile_stellar_centre_information.py';new_path=ROOT/'examples/small_displacement_profile.py'
    def body(path,name):
        module=ast.parse(path.read_text(encoding='utf-8'))
        fn=next(n for n in module.body if isinstance(n,ast.FunctionDef) and n.name==name)
        start=next(i for i,n in enumerate(fn.body) if isinstance(n,ast.Assign)
                   and any(isinstance(t,ast.Name) and t.id=='np' for t in n.targets))
        return ast.dump(ast.Module(body=fn.body[start:],type_ignores=[]),include_attributes=False)
    assert body(old_path,'_fit_profile_cell')==body(new_path,'fit_profile_cell')
    assert _sha(old_path)=='610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37'


def test_executor_wrapper_reaches_the_actual_distinct_primitive_for_s25_missing_coordinate(module,workspace,monkeypatch):
    """FR : Vérifier le raccord réel avant tout calcul de baseline.
    EN: Check the actual connection before any baseline calculation.
    Only helper aliases belong to this test double; the domain and body are real.
    """
    primitive=_domain_module(ROOT/'examples/small_displacement_profile.py');adapters=[]
    def reached(*a,**kw):raise DomainReached('Actual new body reached through executor')
    helpers=SimpleNamespace(**{name:reached for name in primitive._HELPERS})
    monkeypatch.setattr(primitive,'_s16',lambda:helpers)
    monkeypatch.setattr(module,'_primitive',lambda:primitive)
    def adapter(original,**kw):adapters.append(kw);return original
    legacy=SimpleNamespace(_adapter=adapter)
    monkeypatch.setattr(module,'_s21',lambda:SimpleNamespace(_s19=lambda:legacy))
    engine=SimpleNamespace(np=object(),least_squares=object())
    with pytest.raises(module._CellIncident) as error:
        module._fit_cell(engine,None,None,[-.25,-.125],0,1)
    assert isinstance(error.value.__cause__,DomainReached)
    assert len(adapters)==1 and adapters[0]['mode']=='rho_absolute'
    with pytest.raises(ValueError):module._fit_cell(engine,None,None,[-.25,-.123],0,1)
    assert len(adapters)==1


@pytest.mark.parametrize('kind',['synthetic','private_local_copy'])
def test_authorized_exact_protocol_is_accepted_without_any_image_access(module,workspace,monkeypatch,kind):
    protocol,_=_metadata(module,workspace,monkeypatch,kind)
    path=workspace/'protocol.json';_save(path,protocol)
    received,_,metadata=_load(module,path,_sha(path))
    assert received['input_kind']==kind and received['execution_authorized'] is False


@pytest.mark.parametrize('fault',['missing','sha','protocol','frame_path','frame_sha','kind','scope','authorized',
    'maximum_fits','maximum_decodes','protocol_authorized','unknown_key','float_limit','numeric_authorized','extra_frame_key'])
def test_bad_authorization_is_refused_before_dependency_or_image_access(module,workspace,monkeypatch,fault):
    protocol=_protocol();protocol['input_kind']='private_local_copy'
    path=workspace/'protocol.json';_save(path,protocol)
    authorization=_authorization(protocol);authorization['protocol_sha256']=_sha(path)
    if fault=='protocol':authorization['protocol_sha256']='0'*64
    elif fault=='frame_path':authorization['frame']['local_copy']='local/other.fit'
    elif fault=='frame_sha':authorization['frame']['sha256']='0'*64
    elif fault=='kind':authorization['input_kind']='synthetic'
    elif fault=='scope':authorization['scope']='all_images'
    elif fault=='authorized':authorization['execution_authorized']=False
    elif fault=='maximum_fits':authorization['maximum_new_fits']=401
    elif fault=='maximum_decodes':authorization['maximum_native_decodes']=17
    elif fault=='protocol_authorized':authorization['protocol_execution_authorized']=True
    elif fault=='unknown_key':authorization['extra_permission']=True
    elif fault=='float_limit':authorization['maximum_new_fits']=400.0
    elif fault=='numeric_authorized':authorization['execution_authorized']=1
    elif fault=='extra_frame_key':authorization['frame']['allow_any_copy']=True
    ap=workspace/'authorization.json';_save(ap,authorization)
    digest='0'*64 if fault=='sha' else _sha(ap)
    if fault=='missing':ap=workspace/'missing.json'
    def forbidden(*a,**kw):raise AssertionError('No dependency or FITS before valid receipt')
    monkeypatch.setattr(module,'_s24',forbidden);monkeypatch.setattr(module,'_s21',forbidden)
    with pytest.raises((ValueError,FileNotFoundError)):
        module._load_protocol(path,_sha(path),ap,digest)


def test_historical_v2_still_refuses_real_without_any_new_authorization_bypass(workspace):
    old=_domain_module(ROOT/'examples/run_small_displacement_trial_v2.py')
    path=workspace/'old-protocol.json';_save(path,{'input_kind':'private_local_copy'})
    with pytest.raises(ValueError,match='Fictional protocol only'):old._load_protocol(path,_sha(path))


def test_cli_requires_explicit_authorization_arguments(module,workspace):
    path=workspace/'protocol.json';_save(path,_protocol())
    with pytest.raises(SystemExit) as error:
        module.main(['zero',str(path),'--expected-protocol-sha',_sha(path),'--level','1','--role','reference',
                     '--output',str(workspace/'out')])
    assert error.value.code==2
