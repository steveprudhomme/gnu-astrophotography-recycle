# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tester le pilote réel avec des fixtures exclusivement fictives.
EN: Test the real-data driver with exclusively fictional fixtures.

No selected observation, private historical receipt or reserved H2 fit is read.
Synthetic ledgers test contracts; they are never fabricated D10 measurements.
"""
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
from types import SimpleNamespace
import uuid

import pytest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'examples/profile_real_stellar_rho.py'
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/s2d21-control/tests')))


def _sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def _save(path,value):Path(path).write_text(json.dumps(value,allow_nan=False)+'\n',encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    base=PRIVATE/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(base))
    for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        monkeypatch.setenv(key,'1')
    def forbidden(*args,**kwargs):raise AssertionError('No network in fictional H2-driver tests')
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    monkeypatch.setattr(socket,'getaddrinfo',forbidden)
    def guard(original):
        def opened(path,*args,**kwargs):
            if not isinstance(path,int):
                target=Path(os.path.abspath(os.fsdecode(path)))
                if target.suffix.lower() in ('.fit','.fits','.fts','.npy'):
                    assert base.absolute() in target.parents,'Only newly declared fixture pixels'
                if target.suffix.lower()=='.json' and (ROOT/'local').absolute() in target.parents:
                    assert base.absolute() in target.parents,'No selected historical JSON receipt'
                assert target.name.casefold()!='truth.json','No generator truth access'
            return original(path,*args,**kwargs)
        return opened
    monkeypatch.setattr(builtins,'open',guard(builtins.open))
    monkeypatch.setattr(io,'open',guard(io.open))
    return base


@pytest.fixture
def driver(workspace):
    spec=importlib.util.spec_from_file_location('_real_rho_'+uuid.uuid4().hex,SCRIPT)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def test_native_reader_keeps_one_scaling_and_original_axes_on_a_new_fixture(driver,workspace):
    """FR : Le motif asymétrique contrôle axes et étalonnage sans vraie image.
    EN: An asymmetric pattern checks axes and scaling without a real image.
    """
    import numpy as np
    from astropy.io import fits
    yy,xx=np.indices((70,78));raw=(13*xx+97*yy-1800).astype(np.int16)
    path=workspace/'local'/'typed-off-selection.fit'
    hdu=fits.PrimaryHDU(raw);hdu.header['GARSYNTH']=True
    hdu.header['BSCALE']=3;hdu.header['BZERO']=131
    hdu.header['BAYERPAT']='BGGR';hdu.header['ROWORDER']='BOTTOM-UP'
    hdu.header['DATE-OBS']='2045-05-06T07:08:09';hdu.writeto(path)
    before=path.read_bytes();reader=driver._s15()._load_s1()
    image,descriptor=reader._read_image(path)
    assert np.array_equal(image,raw.astype(np.float64)*3+131)
    assert image.shape==raw.shape and descriptor['dimensions']==[70,78] and descriptor['bscale']==3 and descriptor['bzero']==131
    assert path.read_bytes()==before
    assert 'gar' in driver._check_loaded_paths()


def _arguments(workspace,command):
    """FR : JSON volontairement invalide, sans fabriquer un ancien reçu D10.
    EN: Deliberately invalid JSON without fabricating a historical D10 receipt.
    """
    path=workspace/'local'/'declared-invalid-input.json';_save(path,{'declared_unit_fixture':True})
    if command=='prepare':
        return [command,str(path),'--expected-manifest-sha','0'*64,'--s15',str(path),'--expected-s15-sha',_sha(path),
            '--s20-plan',str(path),'--expected-s20-plan-sha',_sha(path),'--s20-summary',str(path),
            '--expected-s20-summary-sha',_sha(path),'--output',str(workspace/'local'/'never-prepared')]
    return [command,str(path),'--expected-plan-sha',_sha(path),'--zero',str(workspace/'local'/'no-zero'),
            '--output',str(workspace/'local'/'never-summarized')]


def test_invalid_manifest_digest_is_rejected_before_fits_or_numerical_imports(driver,workspace,monkeypatch):
    original=builtins.__import__;attempts=[]
    def imported(name,*args,**kwargs):
        if name.split('.')[0] in ('numpy','scipy','astropy','photutils','PIL'):
            attempts.append(name);raise AssertionError('JSON preparation must precede numerical imports')
        return original(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',imported)
    assert driver.main(_arguments(workspace,'prepare'))==2
    assert attempts==[] and not (workspace/'local'/'never-prepared').exists()


def test_invalid_summary_plan_is_rejected_without_a_numerical_engine(driver,workspace,monkeypatch):
    original=builtins.__import__;attempts=[]
    def imported(name,*args,**kwargs):
        if name.split('.')[0] in ('numpy','scipy','astropy','photutils','PIL'):
            attempts.append(name);raise AssertionError('Summary is a JSON-only operation')
        return original(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',imported)
    assert driver.main(_arguments(workspace,'summarize'))==2
    assert attempts==[] and not (workspace/'local'/'never-summarized').exists()


def _provenance_fixture(driver,workspace,monkeypatch):
    """FR : Petit historique de provenance déclaré, sans reçu de mesures D10.
    EN: Declare small provenance metadata without a D10 measurement receipt.
    """
    legacy=driver._s15();h14=driver._h14()
    old=b'# Declared unit fixture\n__version__ = "0.17.0a15"\nmarker = 42\n'
    current=old.replace(b'0.17.0a15',b'0.17.0a25')
    target=workspace/'src/gar/__init__.py';target.parent.mkdir(parents=True);target.write_bytes(current)
    hashes={name:'a'*64 for name in legacy.GAR_FILES};hashes['src/gar/__init__.py']=hashlib.sha256(current).hexdigest()
    profile={'gar_sources':hashes,'pillow':{'version':'13.0.0','code_sha256':'b'*64}}
    saved={name:hashes[name] for name in legacy.FUNCTIONAL_GAR}
    saved.update({'src/gar/__init__.py':hashlib.sha256(old).hexdigest(),'Pillow':copy.deepcopy(profile['pillow'])})
    history={'source_profile':{'reader_sha256':legacy.S1_SHA,'s1_dependencies':saved,'pipeline_profile':{'libraries':{'declared':'pinned'}}}}
    manifest={'input_kind':'private_local_copy','historical_python_version':'0.17.0a15'}
    monkeypatch.setattr(driver,'ROOT',workspace)
    monkeypatch.setattr(h14,'_profile',lambda:{'libraries':{'declared':'pinned'}})
    def forbidden(*a,**k):raise AssertionError('Never invoke a historical fixed-version gate')
    monkeypatch.setattr(legacy,'_profile',forbidden);monkeypatch.setattr(legacy,'_check_provenance',forbidden)
    return SimpleNamespace(history=history,manifest=manifest,profile=profile,target=target,current=current,old=old)


def test_current_provenance_explains_25_to_15_only_in_memory_without_old_gates(driver,workspace,monkeypatch):
    fixture=_provenance_fixture(driver,workspace,monkeypatch)
    before=copy.deepcopy((fixture.history,fixture.manifest,fixture.profile));raw=fixture.target.read_bytes()
    proof=driver._check_provenance(fixture.history,fixture.manifest,fixture.profile)
    package=proof['package_metadata']
    assert package['current_version']=='0.17.0a25' and package['historical_version']=='0.17.0a15'
    assert package['only_version_literal_explains_change'] is True
    assert package['normalised_bytes_written'] is package['normalised_bytes_executed'] is False
    assert proof['D10_gates_invoked'] is proof['D10_gates_bypassed'] is proof['old_receipts_requalified'] is False
    assert fixture.target.read_bytes()==raw and (fixture.history,fixture.manifest,fixture.profile)==before


@pytest.mark.parametrize('fault',['functional','pillow','reader','pipeline','nonversion','old_version'])
def test_changed_provenance_never_becomes_a_version_only_exception(driver,workspace,monkeypatch,fault):
    f=_provenance_fixture(driver,workspace,monkeypatch)
    saved=f.history['source_profile']['s1_dependencies']
    if fault=='functional':saved[driver._s15().FUNCTIONAL_GAR[0]]='0'*64
    elif fault=='pillow':saved['Pillow']['code_sha256']='0'*64
    elif fault=='reader':f.history['source_profile']['reader_sha256']='0'*64
    elif fault=='pipeline':f.history['source_profile']['pipeline_profile']['libraries']={}
    elif fault=='nonversion':f.target.write_bytes(f.current.replace(b'marker = 42',b'marker = 43'))
    else:f.manifest['historical_python_version']='0.17.0a19'
    with pytest.raises(ValueError):driver._check_provenance(f.history,f.manifest,f.profile)


def _synthetic_selection(driver,monkeypatch):
    legacy=driver._s15();monkeypatch.setattr(legacy,'_validate_plan',lambda _:None)
    monkeypatch.setattr(driver._h14(),'_validate_case',lambda _:None)
    problems=[{'problem_id':'A','group_id':'parity_00','label':'unit'}, {'problem_id':'B','group_id':'parity_01','label':'unit'}]
    frame={'guides':{'unit':{'x':17.,'y':18.}},'shape_native':[48,50],'reader_descriptor':{'declared':True}}
    manifest={'input_kind':'synthetic','problems':problems,'frame':copy.deepcopy(frame)}
    receipt={'schema':'gar-real-rho-synthetic-receipt-1','complete':True,'products_valid':True,'exit_code':0,'no_fake_D10_ledger':True,
        'cases':[dict(**p,result={'declared_baseline':i}) for i,p in enumerate(problems)],'frame':copy.deepcopy(frame)}
    return manifest,receipt


def test_synthetic_receipt_cannot_be_an_extra_case_or_fake_D10_ledger(driver,monkeypatch):
    manifest,receipt=_synthetic_selection(driver,monkeypatch)
    valid=driver._selection(manifest,receipt)
    assert len(valid['source_cases'])==2
    extra=copy.deepcopy(receipt);extra['cases'].append(copy.deepcopy(receipt['cases'][0]))
    with pytest.raises(ValueError):driver._selection(manifest,extra)
    old=copy.deepcopy(receipt);old['schema']='gar-measured-stellar-parity-fits-1'
    with pytest.raises(ValueError):driver._selection(manifest,old)


def test_group_order_is_exact_even_when_legacy_structural_reader_is_doubled(driver,monkeypatch):
    manifest,receipt=_synthetic_selection(driver,monkeypatch)
    manifest['problems'].reverse();receipt['cases'].reverse()
    with pytest.raises(ValueError):driver._selection(manifest,receipt)


@pytest.mark.parametrize('fault',['source','input_json'])
def test_late_plan_integrity_error_invalidates_the_written_plan_and_keeps_failure(driver,workspace,monkeypatch,fault):
    parent=driver._parent();original_write=parent._write;changed=[False]
    source=workspace/'local'/'source-meta.json';_save(source,{'declared':True})
    pins=[{'path':'local/source-meta.json','sha256':_sha(source)}]
    profile={'unit_profile':True}
    monkeypatch.setattr(driver,'_current_profile',lambda:{'changed':True} if changed[0] and fault=='source' else profile)
    monkeypatch.setattr(driver,'_bundle',lambda *a,**k:{'manifest':{'input_kind':'synthetic'},'selection':{},
        'historical_provenance':{},'source_json_pins':copy.deepcopy(pins),'references':{'unit_declared':True}})
    def written(path,*args,**kwargs):
        answer=original_write(path,*args,**kwargs)
        if Path(path).name=='plan.json':
            changed[0]=True
            if fault=='input_json':_save(source,{'changed':True})
        return answer
    monkeypatch.setattr(parent,'_write',written)
    output=workspace/'local'/'late-integrity'
    with pytest.raises(ValueError):
        driver.prepare(source,expected_manifest_sha='0'*64,s15_path=source,expected_s15_sha='0'*64,
            s20_plan=source,expected_s20_plan_sha='0'*64,s20_summary=source,expected_s20_summary_sha='0'*64,output=output)
    failed=json.loads((output/'plan.json').read_text(encoding='utf-8'))
    assert failed['complete'] is failed['products_valid'] is False and failed['exit_code']==2
    assert (output/'failure.json').is_file()


def test_synthetic_plan_without_preparation_lineage_cannot_reach_reader(driver,workspace,monkeypatch):
    profile={'declared_current':True};monkeypatch.setattr(driver,'_current_profile',lambda:profile)
    plan={'schema':'gar-real-stellar-rho-plan-1','input_kind':'synthetic','complete':True,'products_valid':True,
        'exit_code':0,'source_profile':profile,'pixels_read':False,'references':None,**driver._flags()}
    path=workspace/'local'/'unprepared-plan.json';_save(path,plan)
    with pytest.raises(ValueError):driver._load_plan(path,_sha(path))


def _io_fixture(driver,workspace,monkeypatch,*,lower_zero=False,failed_profile=False):
    """FR : Isoler l'ordre IO avec des états déclarés, jamais des mesures D10.
    EN: Isolate IO ordering with declared states, never D10 measurements.
    The fake reader counts calls; it does not decode a selected FITS file.
    """
    import numpy as np
    path=workspace/'local'/'declared-reader.fit';path.write_bytes(b'Declared test-only reader payload')
    pp=workspace/'local'/'declared-plan.json';_save(pp,{'unit_io_only':True})
    image=np.arange(32*34,dtype=np.float64).reshape(32,34)
    header={'dimensions':[32,34],'unit_descriptor':True}
    bases=[{'weighted_rss':10.,'centre_native_pixels':[17.,16.], 'shape':{'sigma_x':2.1,'sigma_y':2.7,'rho':.03},
        'degrees_of_freedom':16,'coefficients':[100.,0.,0.,0.]} for _ in range(2)]
    problems=[{'problem_id':'A','group_id':'parity_00','label':'unit'}, {'problem_id':'B','group_id':'parity_01','label':'unit'}]
    plan={'input_kind':'synthetic','manifest':{'frame':{'local_copy':'local/declared-reader.fit','sha256':_sha(path)},'problems':problems},
        'selection':{'shape_native':[32,34],'reader_descriptor':header,'guide':{'x':17.,'y':16.},'source_cases':bases},'source_json_pins':[]}
    before={'declared_unit_profile':True};calls=[];decodes=[];legacy=driver._s15();h14=driver._h14();s16=driver._s16()
    engine=SimpleNamespace(least_squares=object(),lsq_linear=object(),np=np,prf=object())
    def read_image(selected):
        assert Path(selected)==path;decodes.append(str(selected));return image.copy(),copy.deepcopy(header)
    reader=SimpleNamespace(_read_header=lambda selected:copy.deepcopy(header),_read_image=read_image)
    monkeypatch.setattr(driver,'_load_plan',lambda selected,digest:(plan,pp,before))
    monkeypatch.setattr(driver,'_current_profile',lambda:before)
    monkeypatch.setattr(legacy,'_load_s1',lambda:reader)
    monkeypatch.setattr(legacy,'_budget',lambda *a:None)
    monkeypatch.setattr(legacy,'_check_module_paths',lambda:{'declared_module':'unit-only'})
    monkeypatch.setattr(driver,'_check_loaded_paths',lambda:{'declared_module':'unit-only'})
    monkeypatch.setattr(legacy,'_context',lambda *a:('declared_context',))
    monkeypatch.setattr(h14,'_engines',lambda:engine)
    monkeypatch.setattr(h14,'_parent_snapshot',lambda _:None)
    monkeypatch.setattr(h14,'_check_parent',lambda *a:None)
    monkeypatch.setattr(h14,'_snapshot',lambda _:('unchanged',))
    monkeypatch.setattr(s16,'_baseline_reconstruction',lambda *a,**k:10.)
    original_validate=driver._validate_row
    def declared_validate(row,entry,p,zero_only):
        assert all(row[k]==v for k,v in entry.items())
        assert row['result']['initial_nuisance']==[math.log(2.1),math.log(2.7),.03]
        if zero_only:assert row['zero_reproduction_passed'] is True
    def fit(engine_,context,base,delta,group):
        assert engine_ is engine and base is bases[group]
        calls.append({'group':group,'delta':list(delta),'baseline':copy.deepcopy(base)})
        q=5. if lower_zero and delta==[0.,0.] else 10.+sum(v*v for v in delta)
        failed=failed_profile and delta!=[0.,0.] and group==0 and delta==[-.5,-.5]
        result={'status':'failed' if failed else 'computed','reason':'declared_unit_failure' if failed else None,
            'Q_final':None if failed else q,'Q_fixed_nuisance':q+2.,'Q_initial_projection':q+1.,'residual_calls':2,
            'initial_nuisance':[math.log(2.1),math.log(2.7),.03],'held_centre_native_pixels':[base['centre_native_pixels'][i]+delta[i] for i in range(2)],
            'nonlinear_success':not failed,'delta_pixels':list(delta),'global_nuisance_minimum_verified':False,
            'baseline_coefficients':base['coefficients'],'historical_degrees_of_freedom':16,'nuisance_parameter_count':7,
            'fixed_centre_parameter_count':2,'centre_on_original_bound':False,
            'quadratic':s16._cell_quadratic(base,delta,[17.,16.]),'valid_pixel_count':25,
            'delta_Q':None if failed else q-10.,'final_shape':copy.deepcopy(base['shape']),
            'final_coefficients':[100.,0.,0.,0.],'linear_active_bounds':[0]*4,'nonlinear_active_bounds':[0]*3}
        options={'bounds':[[math.log(.5),math.log(.5),-.8],[math.log(4.),math.log(4.),.8]],'method':'trf','jac':'3-point','diff_step':1e-4,'x_scale':'jac','loss':'linear','ftol':1e-8,'xtol':1e-8,'gtol':1e-8,'max_nfev':300}
        record={'mode':'rho_absolute','initial':result['initial_nuisance'],'original_options':options,'jacobians':[],
            'observed_residual_calls':0,'trf_calls':1,'solver_returned':True,'error':None}
        return {'result':result,'adapter_records':[record], 'diagnostic':driver._s19()._extract_new_diagnostics(None,result,base)}
    monkeypatch.setattr(driver,'_fit_cell',fit)
    return SimpleNamespace(path=pp,plan=plan,profile=before,calls=calls,decodes=decodes,bases=bases,
        original_validate=original_validate,source_path=path,reader=reader,engine=engine)


def test_two_origins_then_48_states_use_one_decode_per_phase_and_original_starts(driver,workspace,monkeypatch):
    f=_io_fixture(driver,workspace,monkeypatch,failed_profile=True);before=copy.deepcopy(f.bases)
    zero_dir=workspace/'local'/'zeros';profile_dir=workspace/'local'/'profiles'
    zeros=driver.zero(f.path,expected_plan_sha=_sha(f.path),output=zero_dir)
    assert len(f.calls)==2 and len(f.decodes)==1 and zeros['counts']['native_pixel_decodes']==1
    profile=driver.profile(f.path,expected_plan_sha=_sha(f.path),zero_path=zero_dir,output=profile_dir)
    assert len(f.calls)==50 and len(f.decodes)==2 and profile['counts']['native_pixel_decodes']==1
    assert len(profile['cells'])==48 and f.bases==before
    failed=[r for r in profile['cells'] if r['result']['status']=='failed']
    assert len(failed)==1 and failed[0]['result']['Q_final'] is None and failed[0]['diagnostic']['complete'] is False
    original=builtins.__import__;imports=[]
    def imported(name,*a,**k):
        if name.split('.')[0] in ('numpy','scipy','astropy','photutils','PIL'):imports.append(name);raise AssertionError('No numerical import in summary')
        return original(name,*a,**k)
    monkeypatch.setattr(builtins,'__import__',imported)
    summary=driver.summarize(f.path,expected_plan_sha=_sha(f.path),zero_path=zero_dir,profile_path=profile_dir,output=workspace/'local'/'summary')
    assert summary['complete'] and summary['products_valid'] and summary['execution_complete'] and summary['exit_code']==0
    assert len(summary['cells'])==50 and len(f.calls)==50 and len(f.decodes)==2 and imports==[]
    assert any(c['result']['status']=='failed' and c['diagnostic']['complete'] is False for c in summary['cells'])


def test_improved_origin_blocks_48_and_retains_fifty_state_boundary(driver,workspace,monkeypatch):
    f=_io_fixture(driver,workspace,monkeypatch,lower_zero=True);zero_dir=workspace/'local'/'failed-zero'
    with pytest.raises(ValueError):driver.zero(f.path,expected_plan_sha=_sha(f.path),output=zero_dir)
    failure=json.loads((zero_dir/'failure.json').read_text(encoding='utf-8'))
    assert len(failure['cells'])==1 and len(failure['unprocessed_cells'])==1 and len(failure['blocked_nonzero_cells'])==48
    assert failure['cells'][0]['zero_relation']=='lower_outside_marker' and failure['cells'][0]['result']['Q_final']==5.
    assert len(f.calls)==len(f.decodes)==1
    with pytest.raises(ValueError):driver.profile(f.path,expected_plan_sha=_sha(f.path),zero_path=zero_dir,output=workspace/'local'/'blocked-profile')
    assert len(f.calls)==len(f.decodes)==1
    summary=driver.summarize(f.path,expected_plan_sha=_sha(f.path),zero_path=zero_dir,output=workspace/'local'/'boundary')
    assert summary['complete'] and summary['products_valid'] and summary['execution_complete'] is False and summary['exit_code']==2
    assert summary['counts']['recorded_states']==50 and len(summary['cells'])==50 and len(f.calls)==1


@pytest.mark.parametrize('fault',['delta','group','status','cost'])
def test_received_boundary_cannot_substitute_delta_group_status_or_cost(driver,workspace,monkeypatch,fault):
    f=_io_fixture(driver,workspace,monkeypatch,lower_zero=True);zero_dir=workspace/'local'/'failed-zero'
    with pytest.raises(ValueError):driver.zero(f.path,expected_plan_sha=_sha(f.path),output=zero_dir)
    path=zero_dir/'failure.json';failure=json.loads(path.read_text(encoding='utf-8'));row=failure['cells'][0]
    if fault=='delta':row['delta_pixels']=[.5,.5]
    elif fault=='group':row['group_id']='parity_11'
    elif fault=='status':row['result']['status']='invented-success'
    else:row['result']['Q_final']=-1.
    _save(path,failure)
    with pytest.raises(ValueError):driver.summarize(f.path,expected_plan_sha=_sha(f.path),zero_path=zero_dir,output=workspace/'local'/'invalid-boundary')
    if (workspace/'local'/'invalid-boundary/summary.json').exists():
        product=json.loads((workspace/'local'/'invalid-boundary/summary.json').read_text(encoding='utf-8'))
        assert product['complete'] is product['products_valid'] is False
    assert len(f.calls)==len(f.decodes)==1


def test_native_fit_cell_reuses_the_exact_rho_adapter_without_mutating_its_parent(driver,monkeypatch):
    """FR : Un petit contexte analytique teste le nouveau relais seulement.
    EN: A small analytic context tests only the new forwarding function.
    The helper generates no file and differs from the selected observations.
    """
    helper_path=ROOT/'tests/test_stellar_rho_step.py'
    spec=importlib.util.spec_from_file_location('_rho_context_'+uuid.uuid4().hex,helper_path)
    helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
    engine=driver._h14()._engines();context,baseline=helper._tiny_context(engine)
    parent_before=engine.__dict__.copy();baseline_before=copy.deepcopy(baseline)
    adapter=driver._s19()._adapter;calls=[]
    def forwarded(original,**options):
        assert original is engine.least_squares and options['mode']=='rho_absolute';calls.append(1)
        return adapter(original,**options)
    monkeypatch.setattr(driver._s19(),'_adapter',forwarded)
    result=driver._fit_cell(engine,context,baseline,[.25,0.],0)
    assert calls==[1] and result['result']['status']=='computed'
    assert result['diagnostic']['complete'] is True and result['adapter_records'][0]['trf_calls']==1
    assert result['result']['held_centre_native_pixels']==[baseline['centre_native_pixels'][0]+.25,baseline['centre_native_pixels'][1]]
    assert baseline==baseline_before and engine.__dict__==parent_before


def test_received_product_cannot_claim_a_second_decode(driver,workspace,monkeypatch):
    f=_io_fixture(driver,workspace,monkeypatch);zero_dir=workspace/'local'/'zero-ledger'
    driver.zero(f.path,expected_plan_sha=_sha(f.path),output=zero_dir)
    product=json.loads((zero_dir/'zero.json').read_text(encoding='utf-8'));product['counts']['native_pixel_decodes']=2
    _save(zero_dir/'zero.json',product)
    seal=json.loads((zero_dir/'zero-seal.json').read_text(encoding='utf-8'));seal['product_sha256']=_sha(zero_dir/'zero.json');_save(zero_dir/'zero-seal.json',seal)
    with pytest.raises(ValueError):driver._read_product(zero_dir,'zero',f.plan,_sha(f.path),f.profile)
    assert len(f.decodes)==1


def test_late_boundary_summary_integrity_error_never_leaves_a_valid_product(driver,workspace,monkeypatch):
    f=_io_fixture(driver,workspace,monkeypatch,lower_zero=True);zero_dir=workspace/'local'/'failed-origin'
    with pytest.raises(ValueError):driver.zero(f.path,expected_plan_sha=_sha(f.path),output=zero_dir)
    parent=driver._parent();original=parent._write;changed=[False]
    def written(path,*args,**kwargs):
        answer=original(path,*args,**kwargs)
        if Path(path).name=='summary.json':changed[0]=True
        return answer
    monkeypatch.setattr(parent,'_write',written)
    monkeypatch.setattr(driver,'_current_profile',lambda:{'changed':True} if changed[0] else f.profile)
    output=workspace/'local'/'late-summary'
    with pytest.raises(ValueError):driver.summarize(f.path,expected_plan_sha=_sha(f.path),zero_path=zero_dir,output=output)
    value=json.loads((output/'summary.json').read_text(encoding='utf-8'))
    assert value['complete'] is value['products_valid'] is False and value['exit_code']==2
    assert (output/'failure.json').is_file() and len(f.calls)==len(f.decodes)==1


def test_received_computed_state_cannot_hide_a_missing_final_cost(driver,workspace,monkeypatch):
    f=_io_fixture(driver,workspace,monkeypatch);entry=driver._entries(f.plan,False)[0]
    base=f.bases[0];row=dict(**entry,**driver._fit_cell(f.engine,('declared_context',),base,entry['delta_pixels'],0),
        baseline_reconstructed_Q=10.,baseline_reconstruction_passed=True,zero_reproduction_passed=None)
    row['result'].update(status='computed',Q_final=None,nonlinear_success=True)
    row['adapter_records']=[]
    with pytest.raises(ValueError):f.original_validate(row,entry,f.plan,False)


def test_loaded_pillow_module_from_another_directory_is_refused(driver,workspace,monkeypatch):
    driver._s15()._load_s1()
    foreign=workspace/'foreign'/'_imaging.cp313-win_amd64.pyd'
    monkeypatch.setitem(sys.modules,'PIL._imaging',SimpleNamespace(__file__=str(foreign)))
    with pytest.raises(ValueError):driver._check_loaded_paths()


def test_cache_incident_retains_the_partial_stencil_and_real_call_count(driver,monkeypatch):
    """FR : Une exception de cache doit garder les valeurs déjà évaluées.
    EN: A cache exception must retain values already evaluated.
    The solver is doubled; no native model or fitted observation is used.
    """
    import numpy as np
    count=[0]
    def residual(point):
        count[0]+=1
        if count[0]==4:raise driver._s19()._AdapterError('Declared cache incident')
        return np.array([point[0]**2,point[1]**2,point[2]**2,1.],dtype=np.float64)
    def solver(fun,initial,**options):
        fun(initial)
        return options['jac'](initial)
    def profile(engine,context,base,delta,*,group):
        return engine.least_squares(residual,np.array([math.log(2.1),math.log(2.7),.03]),
            bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8])),
            method='trf',jac='3-point',diff_step=1e-4,x_scale='jac',loss='linear',ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
    monkeypatch.setattr(driver._s16(),'_fit_profile_cell',profile)
    with pytest.raises(driver._CellIncident) as caught:
        driver._fit_cell(SimpleNamespace(least_squares=solver),None,{'shape':{'sigma_x':2.1,'sigma_y':2.7,'rho':.03}},[0.,0.],0)
    records=caught.value.records
    assert len(records)==1 and records[0]['observed_residual_calls']==count[0]==4
    assert records[0]['error'] and len(records[0]['jacobians'])==1
    assert len(records[0]['jacobians'][0]['evaluations'])==2


def test_cell_incident_stencils_survive_in_the_phase_failure_receipt(driver,workspace,monkeypatch):
    f=_io_fixture(driver,workspace,monkeypatch);records=[{'declared_partial_stencil':True}]
    def interrupted(*a,**k):raise driver._CellIncident('Declared unit incident',records)
    monkeypatch.setattr(driver,'_fit_cell',interrupted);out=workspace/'local'/'partial-stencil'
    with pytest.raises(driver._CellIncident):driver.zero(f.path,expected_plan_sha=_sha(f.path),output=out)
    failure=json.loads((out/'failure.json').read_text(encoding='utf-8'))
    assert failure['cells'][0]['adapter_records']==records
    assert failure['cells'][0]['result'] is None and len(failure['unprocessed_cells'])==1
    assert len(failure['blocked_nonzero_cells'])==48 and len(f.decodes)==1
