# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier une clôture comptable avec des enregistrements inventés.
EN: Check an accounting closure using invented records, without refitting.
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
import subprocess
import uuid

import pytest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'examples/close_stellar_diagnosis.py'
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/s2d36-control/tests')))/'closure'


def _sha(path):
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def _save(path,value):
    Path(path).write_text(json.dumps(value,allow_nan=False)+'\n',encoding='utf-8')


@pytest.fixture
def module(monkeypatch):
    """FR : Refuser images et calculs nouveaux. EN: Refuse images and new numerical work."""
    box=PRIVATE/uuid.uuid4().hex;(box/'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(box))
    def denied(*args,**kwargs):raise AssertionError('No network, subprocess, numerical fit, or historical execution')
    monkeypatch.setattr(socket.socket,'connect',denied);monkeypatch.setattr(socket,'create_connection',denied);monkeypatch.setattr(socket,'getaddrinfo',denied)
    monkeypatch.setattr(subprocess,'run',denied);monkeypatch.setattr(subprocess,'Popen',denied)
    original_import=builtins.__import__
    def imported(name,*args,**kwargs):
        if name.split('.')[0] in ('numpy','scipy','astropy','PIL','gar'):denied()
        return original_import(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',imported)
    def guard(original):
        def opened(path,*args,**kwargs):
            if not isinstance(path,int):
                target=Path(os.path.abspath(os.fsdecode(path)))
                assert target.suffix.lower() not in ('.fit','.fits','.fts','.npy'),'No image read'
                if target.suffix=='.json' and ROOT/'local' in target.parents:assert box in target.parents,'No selected real JSON'
            return original(path,*args,**kwargs)
        return opened
    monkeypatch.setattr(builtins,'open',guard(builtins.open));monkeypatch.setattr(io,'open',guard(io.open))
    original_stat=os.stat
    def stat(path,*args,**kwargs):
        if not isinstance(path,int):assert Path(os.fsdecode(path)).suffix.lower() not in ('.fit','.fits','.fts','.npy'),'No image stat'
        return original_stat(path,*args,**kwargs)
    monkeypatch.setattr(os,'stat',stat)
    spec=importlib.util.spec_from_file_location('closure_fixture_'+uuid.uuid4().hex,SCRIPT)
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value);value.test_box=box
    return value


def _demo(module):
    path=Path(module.make_demo(module.test_box/'local/demo'))
    return path,json.loads(path.read_text(encoding='utf-8'))


def _run(module,path):
    return module.analyze(path,expected_plan_sha=_sha(path),output=module.test_box/'local/closure')


def _refused(call):
    try:result=call()
    except (ValueError,OSError,RuntimeError):return
    assert result.get('complete') is False or result.get('products_valid') is False or result.get('exit_code')==2


def test_synthetic_closure_preserves_all_original_inputs(module):
    path,plan=_demo(module)
    inputs={k:module.test_box/v['path'] for k,v in plan.items() if isinstance(v,dict) and set(v)>={'path','sha256'}}
    before={k:_sha(v) for k,v in inputs.items()}
    _run(module,path)
    report=json.loads((module.test_box/'local/closure/closure.json').read_text())
    assert report['complete'] is True and report['products_valid'] is True and report['exit_code']==0
    assert before=={k:_sha(v) for k,v in inputs.items()}
    for field in ('covariance_validated','stationarity_established','physical_cause_inferred','historical_decisions_changed'):
        if field in report:assert report[field] is False


@pytest.mark.parametrize('pin',['recovery','original_report','historical_fit_source','historical_prf_source'])
def test_wrong_declared_SHA_is_refused(module,pin):
    path,plan=_demo(module);plan[pin]['sha256']='0'*64;_save(path,plan)
    _refused(lambda:_run(module,path))


def test_wrong_plan_SHA_is_refused(module):
    path,plan=_demo(module)
    _refused(lambda:module.analyze(path,expected_plan_sha='0'*64,output=module.test_box/'local/closure'))


@pytest.mark.parametrize('external',['D:/not-probed.json','../outside.json','local/image.fit'])
def test_outside_or_image_original_is_refused(module,external):
    path,plan=_demo(module);plan['original_report']['path']=external;_save(path,plan)
    _refused(lambda:_run(module,path))


def test_historical_code_is_never_executed_or_evaluated(module,monkeypatch):
    path,plan=_demo(module)
    def denied(*args,**kwargs):raise AssertionError('Historical text must remain text')
    monkeypatch.setattr(builtins,'exec',denied);monkeypatch.setattr(builtins,'eval',denied)
    _run(module,path)


def test_duplicate_JSON_keys_are_not_silently_accepted(module):
    path,plan=_demo(module);raw=path.read_text(encoding='utf-8');assert raw.startswith('{')
    path.write_text('{"input_kind":"synthetic",'+raw[1:],encoding='utf-8')
    _refused(lambda:_run(module,path))


def _case(a=.36,d=.64,b=.12,upper=None):
    """FR : Matrice enregistrée inventée, jamais estimée. EN: Invent a recorded matrix, never estimate it."""
    upper=b if upper is None else upper
    covariance=[[float(i==j) for j in range(9)] for i in range(9)]
    covariance[0][0]=a;covariance[1][1]=d;covariance[1][0]=b;covariance[0][1]=upper
    error=math.sqrt((a+d+math.hypot(a-d,2*b))/2)
    refused=error>.5
    return dict(formal_parameter_covariance=covariance,formal_centre_covariance_pixels2=[[a,upper],[b,d]],centre_max_standard_error_pixels=error,status='refused' if refused else 'accepted',accepted=not refused,refusal_reasons=['centre_uncertainty_exceeded'] if refused else [])


def test_recorded_scalar_is_reproduced_without_new_covariance(module):
    case=_case();before=copy.deepcopy(case);result=module._case_check(case)
    assert result['coherent'] is True and all(result['checks'].values())
    assert math.isclose(result['derived_scalar_error_pixels'],case['centre_max_standard_error_pixels'],rel_tol=1e-10,abs_tol=1e-12)
    assert result['covariance_recomputed'] is False and result['scientific_validity_established'] is False
    assert case==before


def test_lower_triangle_is_used_without_silent_symmetrisation(module):
    case=_case(b=.08,upper=.18);result=module._case_check(case)
    expected=math.sqrt((.36+.64+math.hypot(.36-.64,2*.08))/2)
    assert result['derived_scalar_error_pixels']==pytest.approx(expected,rel=1e-13)
    assert result['checks']['error_matches_lower_triangle'] is True
    assert result['checks']['full_matrix_symmetric'] is False
    assert result['checks']['centre_matrix_symmetric'] is False and result['coherent'] is False


@pytest.mark.parametrize('fault',['full_size','centre_size','nonfinite_full','nonfinite_centre','centre_block','recorded_negative','recorded_nonfinite','wrong_error','wrong_reason'])
def test_incoherent_records_keep_original_decisions_and_failed_checks(module,fault):
    case=_case()
    if fault=='full_size':case['formal_parameter_covariance'].pop()
    elif fault=='centre_size':case['formal_centre_covariance_pixels2']=[[1.]]
    elif fault=='nonfinite_full':case['formal_parameter_covariance'][8][8]=float('inf')
    elif fault=='nonfinite_centre':case['formal_centre_covariance_pixels2'][0][0]=float('nan')
    elif fault=='centre_block':case['formal_centre_covariance_pixels2'][0][0]+=.01
    elif fault=='recorded_negative':case['centre_max_standard_error_pixels']=-1.
    elif fault=='recorded_nonfinite':case['centre_max_standard_error_pixels']=float('nan')
    elif fault=='wrong_error':case['centre_max_standard_error_pixels']+=.01
    else:case['refusal_reasons']=[]
    result=module._case_check(case)
    assert result['coherent'] is False and result['failed_checks']
    assert result['recorded_status']==case['status'] and result['recorded_accepted'] is case['accepted']
    assert result['recorded_refusal_reasons']==case['refusal_reasons']


@pytest.mark.parametrize('error',[.49,.5,.51])
def test_exact_historical_half_pixel_rule_is_preserved(module,error):
    case=_case(a=error**2,d=(error/2)**2,b=0.)
    result=module._case_check(case)
    assert result['coherent'] is True
    assert result['recorded_accepted'] is (error<=.5)
    assert ('centre_uncertainty_exceeded' in result['recorded_refusal_reasons']) is (error>.5)


@pytest.mark.parametrize('factor,expected',[(1+5e-11,True),(1+5e-9,False)])
def test_accounting_tolerance_is_fixed_without_changing_scientific_rule(module,factor,expected):
    case=_case(a=.16,d=.09,b=0.);case['centre_max_standard_error_pixels']*=factor
    result=module._case_check(case)
    assert result['checks']['error_matches_lower_triangle'] is expected


def test_demo_closes_four_exact_cases_two_refused_two_accepted(module):
    path,plan=_demo(module);_run(module,path)
    report=json.loads((module.test_box/'local/closure/closure.json').read_text())
    assert report['schema']=='gar-stellar-diagnosis-closure-1'
    assert len(report['cases'])==4 and report['coherent'] is True
    assert sum(c['recorded_accepted'] is True for c in report['cases'])==2
    assert sum(c['recorded_accepted'] is False for c in report['cases'])==2
    assert len({json.dumps(c['identity'],sort_keys=True) for c in report['cases']})==4
    assert all(c['scientific_validity_established'] is False for c in report['cases'])


@pytest.mark.parametrize('fault',['duplicate_identity','substituted_pointer','changed_recorded_evidence'])
def test_ambiguous_identity_or_substituted_execution_evidence_is_refused(module,fault):
    """FR : Ne pas remplacer une preuve originale. EN: Never substitute original evidence."""
    path,plan=_demo(module);rp=module.test_box/plan['recovery']['path'];recovery=json.loads(rp.read_text())
    if fault=='duplicate_identity':recovery['references'][1]=copy.deepcopy(recovery['references'][0])
    elif fault=='substituted_pointer':recovery['references'][0]['original_case_source']['pointer']='/wrong'
    else:recovery['references'][0]['evidence']['fields'][0]['value']='substituted'
    _save(rp,recovery);plan['recovery']['sha256']=_sha(rp);_save(path,plan)
    _refused(lambda:_run(module,path))


def test_changed_historical_threshold_is_refused_even_with_new_matching_source_SHA(module):
    path,plan=_demo(module);source=module.test_box/plan['historical_fit_source']['path']
    text=source.read_text();assert 'error > .5' in text
    source.write_text(text.replace('error > .5','error > .6'),encoding='utf-8')
    plan['historical_fit_source']['sha256']=_sha(source);_save(path,plan)
    _refused(lambda:_run(module,path))
