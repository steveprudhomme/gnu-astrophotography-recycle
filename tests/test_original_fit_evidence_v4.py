# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier les preuves originales sur JSON et texte fictifs.
EN: Check original evidence using fictional JSON and text."""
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
import subprocess

import sys

import uuid

import ast

import pytest

ROOT = Path(__file__).resolve().parents[1]

SCRIPT = ROOT / 'examples/recover_original_fit_evidence_v4.py'

PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d35-control/tests')))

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
    monkeypatch.setattr(subprocess,'run',denied)
    monkeypatch.setattr(subprocess,'Popen',denied)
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
                    assert target in (SCRIPT,ROOT/'examples/recover_original_fit_evidence.py',ROOT/'examples/recover_original_fit_evidence_v2.py',ROOT/'examples/recover_original_fit_evidence_v3.py'), 'Only assigned reader and preserved metadata guard may load'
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


def _primary(role,group):
    """FR : Déclarer une mesure originale fictive. EN: Declare a fictional original measurement."""
    return dict(case_id='primary',weighted_rss=64.,shape=dict(sigma_x=2.,sigma_y=3.,rho=.1),
        coefficients=[1.,2.,3.,4.],centre_native_pixels=[20.,22.],status='refused' if role=='F1' else 'accepted',
        accepted=role=='F2',nonlinear_success=True,nonlinear_active_bounds=[0]*5,linear_active_bounds=[0.]*4,
        full_parameter_count=9,full_jacobian_rank=9,conditional_covariance=True)


def _declared_history(kind='synthetic'):
    profiles={}
    for role in ('F1','F2','irrelevant_same_numbers'):
        profiles[role]=dict(groups=[dict(group_id=group,cases=[_primary(role,group)]) for group in ('parity_00','parity_01')])
    if kind=='private_local_copy':
        for profile in profiles.values():profile['profile_id']='guided_stellar_prf_by_parity_v1'
    report=dict(schema='gar-accepted-witness-synthetic-receipt-1' if kind=='synthetic' else 'gar-stellar-parity-fits-measurement-1',input_kind=kind,complete=True,products_valid=True,exit_code=0,frames=[dict(epoch=0,profiles=profiles)])
    if kind=='synthetic':report.update(no_fake_historical_receipt=True,statuses_forced=False)
    else:report.update(execution_complete=True,source_references=['Explicit fictional fixture for real-report metadata structure'])
    return report


def _manifest():
    return dict(frame=dict(epoch=0),reference_label='F1',witness_label='F2')


def _bundle(workspace,kind='synthetic'):
    history=_declared_history(kind);manifest=_manifest();snapshot=workspace/'snapshot.py'
    marker=workspace/'MUST-NOT-EXIST.txt'
    raw=("# SPDX-License-Identifier: GPL-3.0-or-later\n# Copyright (C) 2026 Steve Prud'Homme\n"
         "from pathlib import Path\nPath("+repr(str(marker))+").write_text('executed')\n"
         "CENTRE_LIMIT = 1.25\n"
         "def fit(centre_error, max_centre_error_px=CENTRE_LIMIT, ftol=1e-8):\n"
         "    reasons = []\n"
         "    if centre_error > max_centre_error_px:\n"
         "        reasons.append('centre_uncertainty_exceeded')\n"
         "    return reasons\n"
         "fit(2, max_centre_error_px=1.8)\n").encode('utf-8')
    snapshot.write_bytes(raw);origin='src/gar/science.py';digest=_sha(snapshot)
    if kind=='synthetic':
        nested=dict(h14_profile=dict(sources={origin:digest}))
        for key in ('s16_profile','s17_profile','s18_profile','s19_profile','s20_profile'):nested={key:nested}
        history['source_profile']=dict(schema='gar-accepted-witness-current-profile-1',**nested)
    else:
        history['source_profile']=dict(pipeline_profile=dict(sources={origin:digest}),driver_sha256='d'*64,reader_sha256='e'*64)
    hp=workspace/'history.json';_save(hp,history)
    manifest['history']=dict(path=hp.relative_to(workspace.parent).as_posix(),sha256=_sha(hp))
    roles={role:dict(selection=dict(source_cases=[copy.deepcopy(history['frames'][0]['profiles'][label]['groups'][g]['cases'][0]) for g in range(2)]),
        problems=[dict(problem_id=letter,epoch=0,label=label,group_id=group,case_id='primary')
                  for letter,group in zip(('A','B'),('parity_00','parity_01'))]) for role,label in (('reference','F1'),('witness','F2'))}
    protocol=dict(schema='gar-small-displacement-protocol-1',input_kind=kind,complete=True,products_valid=True,exit_code=0,
        execution_authorized=False,source_manifest=manifest,source_problem_context=roles,input_JSON_pins=[copy.deepcopy(manifest['history'])])
    pp=workspace/'protocol.json';_save(pp,protocol)
    index=dict(schema='gar-original-fit-source-index-1',history=copy.deepcopy(manifest['history']),
        sources=[dict(original_path=origin,sha256=digest,snapshot_path=snapshot.relative_to(workspace.parent).as_posix(),status='available',reason='Declared test snapshot')])
    ip=workspace/'source-index.json';_save(ip,index)
    return dict(protocol=pp,index=ip,history=hp,snapshot=snapshot,marker=marker),protocol,index,history


def _analyze(module,paths,output,**extra):
    return module.analyze(paths['protocol'],expected_protocol_sha=extra.get('protocol_sha',_sha(paths['protocol'])),
        source_index_path=paths['index'],expected_source_index_sha=extra.get('index_sha',_sha(paths['index'])),output=output)


def test_static_source_is_only_parsed_and_never_executes_side_effects(module,workspace):
    paths,protocol,index,history=_bundle(workspace)
    pin=dict(path=index['sources'][0]['snapshot_path'],sha256=_sha(paths['snapshot']))
    rules=module._static_rules(paths['snapshot'].read_bytes(),index['sources'][0]['original_path'],pin)
    assert not paths['marker'].exists()
    assert rules
    serialized=json.dumps(rules)
    assert 'centre_uncertainty_exceeded' in serialized and '1.25' in serialized
    assert 'historical_code_rule' in serialized and 'execution_recorded' not in serialized


def test_direct_primary_selection_uses_identity_not_numerical_nearness(module):
    history=_declared_history();before=copy.deepcopy(history)
    selected=module._select_cases(history,_manifest())
    assert len(selected)==4 and history==before
    assert 'irrelevant_same_numbers' not in json.dumps(selected)


@pytest.mark.parametrize('fault',['duplicate_primary','duplicate_group'])
def test_ambiguous_or_missing_identifiers_are_refused(module,fault):
    history=_declared_history()
    profile=history['frames'][0]['profiles']['F1']
    if fault=='duplicate_primary':profile['groups'][0]['cases'].append(copy.deepcopy(profile['groups'][0]['cases'][0]))
    elif fault=='missing_primary':profile['groups'][0]['cases'][0]['case_id']='other'
    elif fault=='missing_label':history['frames'][0]['profiles'].pop('F1')
    elif fault=='wrong_epoch':history['frames'][0]['epoch']=1
    else:profile['groups'][1]=copy.deepcopy(profile['groups'][0])
    with pytest.raises(ValueError):module._select_cases(history,_manifest())


def test_complete_recovery_keeps_execution_and_static_rules_separate(module,workspace):
    paths,protocol,index,history=_bundle(workspace);before={p:_sha(p) for p in paths.values() if p.is_file()}
    result=_analyze(module,paths,workspace/'out')
    assert result['schema']=='gar-original-fit-evidence-recovery-v4-1' and result['complete'] and result['products_valid']
    assert result['exit_code']==0 and not paths['marker'].exists()
    assert (workspace/'out/recovery.json').is_file() and (workspace/'out/report.md').is_file()
    assert all(_sha(p)==digest for p,digest in before.items())
    assert 'not_found_in_scope' in json.dumps(result)


@pytest.mark.parametrize('field',['protocol','index'])
def test_input_hash_mismatch_is_refused(module,workspace,field):
    paths,*_=_bundle(workspace)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out',**{field+'_sha':'0'*64})


@pytest.mark.parametrize('fault',['history','duplicate_source','source_hash','snapshot_hash','snapshot_missing','foreign_origin'])
def test_index_provenance_and_snapshot_identity_are_strict(module,workspace,fault):
    paths,protocol,index,history=_bundle(workspace)
    if fault=='history':index['history']['sha256']='0'*64
    elif fault=='duplicate_source':index['sources'].append(copy.deepcopy(index['sources'][0]))
    elif fault=='source_hash':index['sources'][0]['sha256']='0'*64
    elif fault=='snapshot_hash':paths['snapshot'].write_bytes(paths['snapshot'].read_bytes()+b'\n# altered\n')
    elif fault=='snapshot_missing':index['sources'][0]['snapshot_path']='local/not-found.py'
    else:index['sources'][0]['original_path']='../outside.py'
    _save(paths['index'],index)
    with pytest.raises((ValueError,FileNotFoundError)):_analyze(module,paths,workspace/'out')
    assert not paths['marker'].exists()


def test_not_found_source_is_a_scoped_gap_not_an_invalid_or_global_absence(module,workspace):
    paths,protocol,index,history=_bundle(workspace)
    index['sources'][0].update(status='not_found_in_scope',snapshot_path=None,reason='Missing in declared test snapshot scope')
    _save(paths['index'],index)
    result=_analyze(module,paths,workspace/'out')
    assert result['exit_code']==0 and result['complete']
    text=json.dumps(result)
    assert 'not_found_in_scope' in text and 'Missing in declared test snapshot scope' in text


def test_small_numeric_difference_cannot_replace_original_record(module,workspace):
    paths,protocol,index,history=_bundle(workspace)
    protocol['source_problem_context']['reference']['selection']['source_cases'][0]['weighted_rss']+=1e-12
    _save(paths['protocol'],protocol)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')


def test_late_source_snapshot_change_invalidates_publication(module,workspace,monkeypatch):
    paths,*_=_bundle(workspace);original=module._write
    def write(path,value):
        original(path,value)
        if Path(path).name=='recovery.json':
            paths['snapshot'].write_bytes(paths['snapshot'].read_bytes()+b'\n# late mutation\n')
    monkeypatch.setattr(module,'_write',write)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')
    recovered=json.loads((workspace/'out/recovery.json').read_text(encoding='utf-8'))
    assert recovered['exit_code']==2 and not recovered['complete'] and not recovered['products_valid']


def test_foreign_base_refused_without_any_filesystem_probe(module,monkeypatch):
    monkeypatch.setattr(module,'BASE',Path('D:/not-accessed'))
    def forbidden(*a,**k):raise AssertionError('No filesystem probe on foreign drive')
    monkeypatch.setattr(Path,'is_symlink',forbidden)
    with pytest.raises(ValueError):module._safe('local/never-opened.json')


@pytest.mark.parametrize('fault',['missing_primary','missing_label','wrong_epoch'])
def test_missing_identity_stays_scoped_without_nearest_match(module,fault):
    history=_declared_history();profile=history['frames'][0]['profiles']['F1']
    if fault=='missing_primary':profile['groups'][0]['cases'][0]['case_id']='other'
    elif fault=='missing_label':history['frames'][0]['profiles'].pop('F1')
    else:history['frames'][0]['epoch']=1
    selected=module._select_cases(history,_manifest())
    assert len(selected)==4 and any(s['case'] is None for s in selected)
    assert all(s['label']!='irrelevant_same_numbers' for s in selected)


def test_missing_original_diagnostics_are_not_replaced_by_static_defaults(module,workspace):
    paths,*_=_bundle(workspace);result=_analyze(module,paths,workspace/'out')
    for reference in result['references']:
        evidence=reference['evidence']
        for field in ('solver_status','solver_message','solver_optimality','recorded_options','recorded_tolerances','recorded_bounds'):
            assert all(v['tier']=='not_found_in_scope' for v in evidence[field])
        assert evidence['solver_success'][0]['tier']=='execution_recorded'
        assert evidence['solver_success'][0]['value'] is True
        assert len(evidence['active_masks'][0]['value'])==5
    assert result['stationarity_established'] is False and result['covariance_validated'] is False


def test_static_rules_do_not_use_exec_or_eval_after_reader_load(module,workspace,monkeypatch):
    paths,*_=_bundle(workspace)
    def denied(*args,**kwargs):raise AssertionError('Historical source must remain text')
    monkeypatch.setattr(builtins,'exec',denied)
    monkeypatch.setattr(builtins,'eval',denied)
    rules=module._static_rules(paths['snapshot'].read_bytes(),'src/gar/science.py',dict(path='local/snapshot.py',sha256=_sha(paths['snapshot'])))
    assert rules and not paths['marker'].exists()


def test_duplicate_json_keys_are_refused_before_recovery(module,workspace):
    paths,*_=_bundle(workspace)
    paths['protocol'].write_text('{"schema": "a", "schema": "b"}',encoding='utf-8')
    with pytest.raises(ValueError,match='Duplicate key'):_analyze(module,paths,workspace/'out')


@pytest.mark.parametrize('field,value',[('success',False),('optimality',0.),('nfev',0)])
def test_false_and_zero_are_execution_values_not_missing(module,field,value):
    c=_primary('F1','parity_00');c[field]=value
    evidence=module._case_evidence(c,dict(path='local/fake.json',sha256='a'*64),'/case')
    matches=[v for values in evidence.values() for v in values if v.get('source',{}).get('pointer')=='/case/'+field]
    assert matches and all(v['tier']=='execution_recorded' and type(v['value']) is type(value) and v['value']==value for v in matches)


@pytest.fixture
def preparation(workspace):
    """FR : Charger la préparation sans lancer Git. EN: Load preparation without starting Git."""
    path=ROOT/'scripts/prepare-original-source-index.py'
    spec=importlib.util.spec_from_file_location('prepare_'+uuid.uuid4().hex,path)
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
    return value


@pytest.mark.parametrize('name',['../outside.py','D:/never.py','examples/file.fit','/outside.py','examples\\bad.py'])
def test_preparation_refuses_external_or_image_paths_without_probe(preparation,name,monkeypatch):
    def forbidden(*args,**kwargs):raise AssertionError('No filesystem probe before lexical rejection')
    monkeypatch.setattr(Path,'is_file',forbidden)
    with pytest.raises(ValueError):preparation.checked_relative(name,'.py',('examples','src'))


def test_preparation_preserves_exact_declared_Git_bytes_without_execution(preparation,workspace,monkeypatch):
    root=workspace/'repo';(root/'examples').mkdir(parents=True)
    current=root/'examples/old.py';current.write_bytes(b"raise RuntimeError('current must not execute')\n")
    historical=b"raise RuntimeError('historical must not execute')\n"
    calls=[]
    def git(*args):
        calls.append(args)
        if args[0]=='log':return b'123abc\n'
        assert args==('show','123abc:examples/old.py')
        return historical
    monkeypatch.setattr(preparation,'ROOT',root);monkeypatch.setattr(preparation,'_git',git)
    raw,origin=preparation.exact_source('examples/old.py',hashlib.sha256(historical).hexdigest())
    assert raw==historical and origin['origin']=='local_git_exact_bytes'
    assert current.read_bytes()!=raw and all(c[0] in ('log','show') for c in calls)


def test_preparation_reports_missing_version_without_substituting_current_source(preparation,workspace,monkeypatch):
    root=workspace/'repo';(root/'examples').mkdir(parents=True)
    current=root/'examples/old.py';current.write_bytes(b'CURRENT=1\n')
    monkeypatch.setattr(preparation,'ROOT',root)
    monkeypatch.setattr(preparation,'_git',lambda *args:b'')
    raw,scope=preparation.exact_source('examples/old.py','0'*64)
    assert raw is None and scope['origin']=='not_found_in_scope'
    assert current.read_bytes()==b'CURRENT=1\n'


def test_source_declaration_is_recovered_from_explicit_protocol_JSON_closure(module,workspace):
    paths,protocol,index,history=_bundle(workspace)
    declared=history.pop('source_profile')
    _save(paths['history'],history)
    history_pin=dict(path=paths['history'].relative_to(workspace.parent).as_posix(),sha256=_sha(paths['history']))
    metadata=workspace/'parent-plan.json';_save(metadata,dict(meta_snapshot=dict(h14_profile=declared)))
    metadata_pin=dict(path=metadata.relative_to(workspace.parent).as_posix(),sha256=_sha(metadata))
    protocol['source_manifest']['history']=copy.deepcopy(history_pin)
    protocol['input_JSON_pins']=[copy.deepcopy(history_pin),metadata_pin]
    index['history']=copy.deepcopy(history_pin)
    _save(paths['protocol'],protocol);_save(paths['index'],index)
    result=_analyze(module,paths,workspace/'out')
    assert result['counts']['available_source_snapshots']==1
    assert 'centre_uncertainty_exceeded' in json.dumps(result['historical_rules'])


def test_required_cli_source_index_is_not_optional(module,workspace):
    path=workspace/'never-read.json'
    with pytest.raises(SystemExit) as error:module.main(['analyze',str(path),'--expected-protocol-sha','0'*64,'--output',str(workspace/'out')])
    assert error.value.code==2


def test_explicit_rule_call_is_only_static_name_match_not_runtime_proof(module,workspace):
    paths,*_=_bundle(workspace)
    rules=module._static_rules(paths['snapshot'].read_bytes(),'src/gar/science.py',dict(path='local/snapshot.py',sha256=_sha(paths['snapshot'])))
    calls=rules['explicit_rule_calls']
    assert calls and '1.8' in json.dumps(calls)
    assert all(c['tier']=='historical_code_rule' and c['runtime_use_proven'] is False and c['static_name_match_only'] is True and c['call_target_binding_proven'] is False for c in calls)
    assert not paths['marker'].exists()


def test_reference_and_witness_cannot_share_one_identity(module):
    manifest=_manifest();manifest['witness_label']=manifest['reference_label']
    with pytest.raises(ValueError):module._select_cases(_declared_history(),manifest)


def test_equal_values_do_not_merge_distinct_explicit_profile_identities(module):
    history=_declared_history();history['frames'][0]['profiles']['F2']=copy.deepcopy(history['frames'][0]['profiles']['F1'])
    selected=module._select_cases(history,_manifest())
    assert len(selected)==4 and len({s['pointer'] for s in selected})==4
    assert {s['label'] for s in selected}=={'F1','F2'}


def test_json_exponent_overflow_is_refused_before_recovery(module,workspace):
    paths,protocol,index,history=_bundle(workspace)
    raw=paths['history'].read_text(encoding='utf-8');assert '64.0' in raw
    paths['history'].write_text(raw.replace('64.0','1e309'),encoding='utf-8')
    pin=dict(path=paths['history'].relative_to(workspace.parent).as_posix(),sha256=_sha(paths['history']))
    protocol['source_manifest']['history']=pin;protocol['input_JSON_pins']=[copy.deepcopy(pin)];index['history']=copy.deepcopy(pin)
    _save(paths['protocol'],protocol);_save(paths['index'],index)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')


@pytest.mark.parametrize('kind',['synthetic','private_local_copy'])
def test_each_native_schema_and_profile_shape_is_accepted_without_images(module,workspace,kind):
    paths,protocol,index,history=_bundle(workspace,kind)
    expected='gar-accepted-witness-synthetic-receipt-1' if kind=='synthetic' else 'gar-stellar-parity-fits-measurement-1'
    assert history['schema']==expected and history['input_kind']==kind
    assert ('s20_profile' in history['source_profile']) is (kind=='synthetic')
    assert ('pipeline_profile' in history['source_profile']) is (kind!='synthetic')
    result=_analyze(module,paths,workspace/'out')
    assert result['input_kind']==kind and result['complete'] and result['counts']['matched_cases']==4
    assert not paths['marker'].exists()


@pytest.mark.parametrize('kind',['synthetic','private_local_copy'])
def test_crossed_or_unknown_native_schema_cannot_be_accepted(module,workspace,kind):
    paths,protocol,index,history=_bundle(workspace,kind)
    history['schema']='gar-stellar-parity-fits-measurement-1' if kind=='synthetic' else 'gar-accepted-witness-synthetic-receipt-1'
    _save(paths['history'],history)
    pin=dict(path=paths['history'].relative_to(workspace.parent).as_posix(),sha256=_sha(paths['history']))
    protocol['source_manifest']['history']=copy.deepcopy(pin);protocol['input_JSON_pins']=[copy.deepcopy(pin)];index['history']=copy.deepcopy(pin)
    _save(paths['protocol'],protocol);_save(paths['index'],index)
    with pytest.raises(ValueError,match='Invalid original report'):_analyze(module,paths,workspace/'out')


def test_unknown_schema_is_refused(module,workspace):
    paths,protocol,index,history=_bundle(workspace)
    history['schema']='invented-v99';_save(paths['history'],history)
    pin=dict(path=paths['history'].relative_to(workspace.parent).as_posix(),sha256=_sha(paths['history']))
    protocol['source_manifest']['history']=copy.deepcopy(pin);protocol['input_JSON_pins']=[copy.deepcopy(pin)];index['history']=copy.deepcopy(pin)
    _save(paths['protocol'],protocol);_save(paths['index'],index)
    with pytest.raises(ValueError,match='Invalid original report'):_analyze(module,paths,workspace/'out')


def test_historical_S32_reader_still_refuses_the_native_synthetic_schema(workspace):
    oldpath=ROOT/'examples/recover_original_fit_evidence.py';before=_sha(oldpath)
    spec=importlib.util.spec_from_file_location('preserved_'+uuid.uuid4().hex,oldpath)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    paths,*_=_bundle(workspace)
    with pytest.raises(ValueError,match='Invalid original report'):_analyze(old,paths,workspace/'out')
    assert _sha(oldpath)==before=='071c06b8e0ff730fee820081ad6ad27048ce4ebc7ce5f3489a1e2b13f6b0cef6'


def test_original_evidence_and_static_extraction_AST_are_unchanged():
    old=ast.parse((ROOT/'examples/recover_original_fit_evidence_v3.py').read_text(encoding='utf-8'))
    new=ast.parse(SCRIPT.read_text(encoding='utf-8'))
    for name in ('_select_cases','_case_evidence','_static_rules','_declared_sources','_links'):
        a=next(n for n in old.body if isinstance(n,ast.FunctionDef) and n.name==name)
        b=next(n for n in new.body if isinstance(n,ast.FunctionDef) and n.name==name)
        assert ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False)


def _repin_history(paths,protocol,index,history):
    """FR : Réépingler seulement une fixture. EN: Re-pin only a fixture."""
    _save(paths['history'],history)
    pin=dict(path=protocol['source_manifest']['history']['path'],sha256=_sha(paths['history']))
    protocol['source_manifest']['history']=copy.deepcopy(pin)
    protocol['input_JSON_pins']=[copy.deepcopy(pin)]
    index['history']=copy.deepcopy(pin)
    _save(paths['protocol'],protocol);_save(paths['index'],index)


@pytest.mark.parametrize('recipe',['guided_stellar_prf_by_parity_v1',' autre recette é / ~ ',' '])
def test_recipe_identifier_is_metadata_and_preserves_original_bytes(module,workspace,recipe):
    """FR : La recette ne choisit pas la mesure. EN: Recipe metadata never selects a measurement."""
    paths,protocol,index,history=_bundle(workspace,'private_local_copy')
    for profile in history['frames'][0]['profiles'].values():profile['profile_id']=recipe
    _repin_history(paths,protocol,index,history);before=paths['history'].read_bytes()
    result=_analyze(module,paths,workspace/'out')
    assert result['counts']['matched_cases']==4 and len({r['original_case_source']['pointer'] for r in result['references']})==4
    assert {r['identity']['label'] for r in result['references']}=={'F1','F2'}
    assert paths['history'].read_bytes()==before
    assert result['history_pin']['sha256']==hashlib.sha256(before).hexdigest()
    assert all(p['profile_id']==recipe for p in json.loads(before)['frames'][0]['profiles'].values())
    assert not paths['marker'].exists()


def test_absent_recipe_is_not_invented(module,workspace):
    paths,protocol,index,history=_bundle(workspace,'private_local_copy')
    for profile in history['frames'][0]['profiles'].values():profile.pop('profile_id')
    _repin_history(paths,protocol,index,history);before=paths['history'].read_bytes()
    result=_analyze(module,paths,workspace/'out')
    assert result['counts']['matched_cases']==4 and paths['history'].read_bytes()==before
    assert all('profile_id' not in p for p in json.loads(before)['frames'][0]['profiles'].values())


@pytest.mark.parametrize('invalid',[None,'',False,True,0,1,1.5,[],{},['recipe']])
def test_present_recipe_must_be_a_nonempty_string(module,workspace,invalid):
    paths,protocol,index,history=_bundle(workspace,'private_local_copy')
    history['frames'][0]['profiles']['F1']['profile_id']=invalid
    _repin_history(paths,protocol,index,history)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')
    assert not (workspace/'out').exists() and not paths['marker'].exists()


def test_recipe_cannot_substitute_for_the_declared_mapping_label(module):
    history=_declared_history('private_local_copy')
    profiles=history['frames'][0]['profiles'];profile=profiles.pop('F1')
    profile['profile_id']='F1';profiles['other_measurement']=profile
    selected=module._select_cases(history,_manifest())
    assert all(s['case'] is None for s in selected if s['role']=='reference')
    assert all(s['case'] is not None for s in selected if s['role']=='witness')


def test_recipe_change_cannot_select_a_different_case(module):
    history=_declared_history('private_local_copy');selected=module._select_cases(history,_manifest())
    before=[s['pointer'] for s in selected]
    for profile in history['frames'][0]['profiles'].values():profile['profile_id']='F2'
    assert [s['pointer'] for s in module._select_cases(history,_manifest())]==before


def test_preserved_S33_reader_refuses_native_shared_recipe_metadata(workspace):
    oldpath=ROOT/'examples/recover_original_fit_evidence_v2.py';before=_sha(oldpath)
    spec=importlib.util.spec_from_file_location('preserved_S33_'+uuid.uuid4().hex,oldpath)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    paths,*_=_bundle(workspace,'private_local_copy')
    with pytest.raises(ValueError,match='Inconsistent profile label'):_analyze(old,paths,workspace/'out')
    assert _sha(oldpath)==before=='9965ad50c9116db6ce8b638e28d3367d1dfbe676ab3109f144271bf93be412c1'
    assert not (workspace/'out').exists()


@pytest.fixture
def legacy_v3(workspace):
    """FR : Oracle JSON fictif uniquement. EN: JSON oracle for fictional data only."""
    path=ROOT/'examples/recover_original_fit_evidence_v3.py'
    spec=importlib.util.spec_from_file_location('fictional_v3_'+uuid.uuid4().hex,path)
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
    assert _sha(path)=='fb0e91d7c41314f6d8b098dbe6c6cad85068df551d6291bd2035f7c9b6c10d97'
    return value


def _pin(path,workspace):
    return dict(path=path.relative_to(workspace.parent).as_posix(),sha256=_sha(path))


def _branches(paths,protocol,workspace,padding=0):
    """FR : Huit documents, quatre branches. EN: Eight documents in four branches."""
    branches=[]
    for i in range(4):
        leaf=workspace/('leaf-'+str(i)+'.json');_save(leaf,dict(padding='x'*padding,leaf_id=i))
        branch=workspace/('branch-'+str(i)+'.json')
        _save(branch,dict(padding='y'*padding,child=_pin(leaf,workspace),branch_id=i))
        branches.append(_pin(branch,workspace))
    protocol['fixture_branches']=branches;_save(paths['protocol'],protocol)


def _same_results_except_reader_identity(a,b):
    """FR : Exclure seulement deux champs. EN: Exclude only two fields."""
    a=copy.deepcopy(a);b=copy.deepcopy(b)
    for doc in (a,b):doc.pop('schema');doc.pop('source_sha256')
    def typed_equal(x,y):
        if type(x) is not type(y):return False
        if isinstance(x,dict):return x.keys()==y.keys() and all(typed_equal(x[k],y[k]) for k in x)
        if isinstance(x,list):return len(x)==len(y) and all(typed_equal(a,b) for a,b in zip(x,y))
        return x==y
    assert typed_equal(a,b)


@pytest.mark.parametrize('kind',['synthetic','private_local_copy'])
def test_all_result_fields_match_v3_on_identical_branched_inputs(module,legacy_v3,workspace,kind):
    paths,protocol,index,history=_bundle(workspace,kind);_branches(paths,protocol,workspace)
    a=_analyze(legacy_v3,paths,workspace/'v3-out');b=_analyze(module,paths,workspace/'v4-out')
    _same_results_except_reader_identity(a,b)


def test_branched_allocation_peak_is_at_most_65_percent_of_v3(module,legacy_v3,workspace):
    """FR : Mesurer les allocations Python. EN: Measure Python allocations, not Windows RAM."""
    import gc
    import tracemalloc
    paths,protocol,index,history=_bundle(workspace);_branches(paths,protocol,workspace,padding=1024**2)
    peaks=[];results=[]
    for reader,name in ((legacy_v3,'v3'),(module,'v4')):
        gc.collect();tracemalloc.start()
        try:
            result=_analyze(reader,paths,workspace/(name+'-out'))
            current,peak=tracemalloc.get_traced_memory()
        finally:tracemalloc.stop()
        peaks.append(peak);results.append(result)
    _same_results_except_reader_identity(*results)
    proof=dict(fixture_documents=8,padding_bytes_per_document=1024**2,v3_python_peak_bytes=peaks[0],v4_python_peak_bytes=peaks[1],ratio=peaks[1]/peaks[0],maximum_ratio=.65,Windows_global_RAM_measured=False)
    _save(workspace/'allocation-proof.json',proof)
    print('ALLOCATION_PROOF '+json.dumps(proof))
    assert peaks[1]<=.65*peaks[0]


@pytest.mark.parametrize('encoding',['utf-8','utf-8-sig','utf-16','utf-16-le','utf-16-be','utf-32','utf-32-le','utf-32-be'])
def test_stream_loader_preserves_native_JSON_encodings_and_types(module,legacy_v3,workspace,encoding):
    path=workspace/'encoded.json';expected=dict(accent='étoile Δ',integer=5,decimal=1.25,zero=0,flag=False,nothing=None,array=[1,'é'])
    path.write_bytes(json.dumps(expected,ensure_ascii=False).encode(encoding));digest=_sha(path)
    old=legacy_v3._load(path,digest)[0];new=module._load(path,digest)[0]
    assert module._same(old,new) and module._same(new,expected)


@pytest.mark.parametrize('raw',['{"x":1,"x":2}','{"x":NaN}','{"x":Infinity}','{"x":-Infinity}','{"x":1e309}','[]','false','0'])
def test_stream_loader_keeps_strict_JSON_refusals(module,workspace,raw):
    path=workspace/'strict.json';path.write_text(raw,encoding='utf-8')
    with pytest.raises(ValueError):module._load(path,_sha(path))


def test_stream_loader_never_requires_Path_read_bytes(module,workspace,monkeypatch):
    path=workspace/'stream.json';_save(path,dict(a='é',b=False));digest=_sha(path)
    def denied(*args,**kwargs):raise AssertionError('No full raw byte copy')
    monkeypatch.setattr(Path,'read_bytes',denied)
    assert module._load(path,digest)[0]==dict(a='é',b=False)


def test_mutation_during_JSON_load_is_rejected_by_postparse_SHA(module,workspace,monkeypatch):
    path=workspace/'mutating.json';_save(path,dict(a=1));digest=_sha(path);original=module.json.load
    def changed(stream,*args,**kwargs):
        result=original(stream,*args,**kwargs)
        path.write_text('{"a":2}\n',encoding='utf-8')
        return result
    monkeypatch.setattr(module.json,'load',changed)
    with pytest.raises(ValueError):module._load(path,digest)


def test_duplicate_declared_links_are_loaded_once(module,workspace,monkeypatch):
    paths,protocol,index,history=_bundle(workspace);child=workspace/'child.json';_save(child,dict(a=1));pin=_pin(child,workspace)
    protocol['duplicates']=[pin,copy.deepcopy(pin)];_save(paths['protocol'],protocol);original=module._load;calls=[]
    def loaded(path,digest):
        calls.append(Path(path).name);return original(path,digest)
    monkeypatch.setattr(module,'_load',loaded)
    result=_analyze(module,paths,workspace/'out')
    assert calls.count('child.json')==1 and result['counts']['matched_cases']==4


def test_compact_queue_stops_synthetic_descriptor_cycles(module,workspace,monkeypatch):
    """FR : Simuler un cycle de descripteurs. EN: Simulate descriptor cycles without impossible self-hashes."""
    paths,protocol,index,history=_bundle(workspace);child=workspace/'child.json';_save(child,dict(cycle_fixture=True));pin=_pin(child,workspace)
    protocol['child']=pin;_save(paths['protocol'],protocol);protocol_pin=_pin(paths['protocol'],workspace);original=module._links;original_load=module._load;calls=[]
    def links(document,pointer=''):
        if isinstance(document,dict) and document.get('cycle_fixture') is True:
            yield pin['path'],pin['sha256'],'/synthetic_self_cycle'
            yield protocol_pin['path'],protocol_pin['sha256'],'/synthetic_parent_cycle'
        yield from original(document,pointer)
    def loaded(path,digest):calls.append(Path(path).name);return original_load(path,digest)
    monkeypatch.setattr(module,'_links',links);monkeypatch.setattr(module,'_load',loaded)
    result=_analyze(module,paths,workspace/'out')
    assert calls.count('child.json')==calls.count('protocol.json')==1
    assert result['counts']['matched_cases']==4


def test_conflicting_SHA_for_one_declared_child_is_not_silently_skipped(module,workspace):
    paths,protocol,index,history=_bundle(workspace);child=workspace/'child.json';_save(child,dict(a=1));pin=_pin(child,workspace)
    protocol['conflict']=[pin,dict(path=pin['path'],sha256='0'*64)];_save(paths['protocol'],protocol)
    with pytest.raises(ValueError):_analyze(module,paths,workspace/'out')
    assert not (workspace/'out').exists()


def test_outside_links_and_missing_children_stay_scoped_gaps(module,legacy_v3,workspace):
    paths,protocol,index,history=_bundle(workspace)
    protocol['gaps']=[dict(path='../outside.json',sha256='0'*64),dict(path='D:/not-probed.json',sha256='0'*64),dict(path='local/missing.json',sha256='0'*64)]
    _save(paths['protocol'],protocol);old=_analyze(legacy_v3,paths,workspace/'v3-out');new=_analyze(module,paths,workspace/'v4-out');_same_results_except_reader_identity(old,new)
    reasons=[x.get('reason') for x in new['explicit_JSON_links']]
    assert reasons.count('explicit_link_outside_local_JSON_scope')==2 and reasons.count('declared_JSON_file_not_found')==1
