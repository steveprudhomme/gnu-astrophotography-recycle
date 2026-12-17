# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tracer les arrêts sur des fixtures distinctes des vingt cas réservés.
EN: Trace solver stops using fixtures distinct from the twenty reserved cases.

Declared receipts test ordering and completeness, not recovered image values.
No retained S16 pixel file, generator truth or real observation is required.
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
from types import SimpleNamespace
import uuid

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'examples/trace_stellar_nuisance_stops.py'
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d17-control/tests')))
DIAGNOSTIC_FIELDS = frozenset(('status','message','optimality','njev','jac','grad','x','fun',
                               'cost','nfev','active_mask','success'))


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name + uuid.uuid4().hex, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _save(path,document):
    Path(path).write_text(json.dumps(document,allow_nan=False)+'\n',encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    base = PRIVATE / uuid.uuid4().hex
    (base / 'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(base))
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        monkeypatch.setenv(name, '1')

    def forbidden(*args, **kwargs):
        raise AssertionError('No network in off-selection nuisance-stop tests')

    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    monkeypatch.setattr(socket, 'getaddrinfo', forbidden)
    original_open, original_io_open = builtins.open, io.open

    def guard(original):
        def opened(path, *args, **kwargs):
            if not isinstance(path, int):
                target = Path(os.path.abspath(os.fsdecode(path)))
                assert target.name != 'truth.json', 'No generator truth access'
                assert target.suffix.lower() not in ('.fit','.fits','.fts'), 'No FITS in S17 tests'
                if target.suffix.lower() == '.npy':
                    assert base.absolute() in target.parents, 'Only new off-selection fixture pixels'
            return original(path, *args, **kwargs)
        return opened

    monkeypatch.setattr(builtins, 'open', guard(original_open))
    monkeypatch.setattr(io, 'open', guard(original_io_open))
    return base


@pytest.fixture
def driver(workspace):
    return _load(SCRIPT, '_nuisance_stops_')


class DiagnosticSpy:
    """FR : Refuser la lecture prématurée ; garder le même objet de résultat.
    EN: Reject premature reads while retaining the identical result object.
    """
    def __init__(self, values, permission=lambda: False):
        object.__setattr__(self, '_values', values)
        object.__setattr__(self, '_permission', permission)
        object.__setattr__(self, '_reads', [])

    def __getattribute__(self, name):
        if name in DIAGNOSTIC_FIELDS:
            object.__getattribute__(self, '_reads').append(name)
            assert object.__getattribute__(self, '_permission')(), 'Diagnostic read before the global gate'
            values = object.__getattribute__(self, '_values')
            if name not in values:
                raise AttributeError(name)
            return values[name]
        return object.__getattribute__(self, name)


def test_relay_forwards_identical_arguments_and_retains_result_without_reads(driver):
    retained, calls = [], []
    result = DiagnosticSpy({})
    residual, initial, bounds, jac = object(), object(), object(), object()
    kwargs = dict(bounds=bounds, jac=jac, method='trf', loss='linear',
                  diff_step=1e-4, x_scale='jac', ftol=1e-8, xtol=1e-8, gtol=1e-8, max_nfev=300)
    before = kwargs.copy()

    def original(*args, **options):
        calls.append((args, options))
        return result

    relay = driver._relay(original, retained)
    assert relay(residual, initial, **kwargs) is result
    assert len(calls) == 1 and calls[0][0] == (residual, initial)
    assert calls[0][1] == before and all(calls[0][1][k] is before[k] for k in before)
    assert kwargs == before and retained == [result]
    assert result._reads == []


def test_relay_propagates_original_exception_without_inventing_result(driver):
    retained = []
    incident = RuntimeError('declared original solver incident')

    def original(*args, **kwargs):
        raise incident

    with pytest.raises(RuntimeError) as caught:
        driver._relay(original, retained)(object(), object(), jac='3-point')
    assert caught.value is incident and retained == []


def test_changed_pinned_s16_source_is_rejected_before_execution_or_native_loading(driver,workspace,monkeypatch):
    source = workspace/'local'/'declared-s16-source.py'
    source.write_text("raise AssertionError('Unverified source must never execute')\n",encoding='utf-8')
    monkeypatch.setattr(driver,'S16_PATH',str(source))
    monkeypatch.setattr(driver,'S16_SHA','0'*64)
    monkeypatch.setattr(driver,'_S16',None)
    with pytest.raises(ValueError,match='S16'):
        driver._s16()
    assert driver._S16 is None


@pytest.mark.parametrize('name',['missing.fit','missing.npy','sentinel.bin','truth.json'])
def test_non_json_or_truth_argument_is_rejected_before_any_hash_or_body_read(driver,workspace,monkeypatch,name):
    path=workspace/'local'/name
    if name=='sentinel.bin': path.write_bytes(b'declared non-JSON sentinel')
    parent=driver._s16()._h14()._parent()

    def forbidden(*args,**kwargs):
        raise AssertionError('Lexical rejection must precede hashing or opening the argument')

    monkeypatch.setattr(parent,'_sha',forbidden)
    monkeypatch.setattr(parent,'_load',forbidden)
    with pytest.raises(ValueError): driver._json_pin(path)


@pytest.mark.parametrize('left,right,expected', [
    (0.,1e-10,True), (1e-10,0.,True), (0.,1.0001e-10,False),
    (1,1.,False), (True,1,False), (None,0.,False), (None,None,True),
    ([1.],(1.,),False), ({'reason':None},{'reason':''},False),
    ({'status':'computed','count':7},{'status':'computed','count':8},False),
    ({'nested':[1.,None,False]},{'nested':[1.+5e-11,None,False]},True),
    (float('nan'),float('nan'),False), (float('inf'),float('inf'),False),
])
def test_complete_result_equivalence_preserves_types_absences_and_float_boundary(driver,left,right,expected):
    assert driver._equivalent_strict(left,right) is expected


def test_equivalence_checks_whole_dictionary_including_unselected_nested_field(driver):
    original = {'Q_final':12.,'status':'computed','reason':None,
                'details':{'shape':[2.6,2.8,.13],'integer_evaluations':7}}
    altered = copy.deepcopy(original)
    altered['details']['integer_evaluations'] = 7.
    assert driver._equivalent_strict(original,altered) is False
    altered = copy.deepcopy(original)
    altered['new_unrecorded_field'] = None
    assert driver._equivalent_strict(original,altered) is False


def _declared_replays():
    """FR : Vingt cas déclarés arbitraires, jamais les résultats S16 conservés.
    EN: Twenty arbitrary declared cases, never the retained S16 results.
    No native model or optimization is performed by this ledger fixture.
    """
    return [dict(cell_id='off-selection-' + str(i), group_index=i % 4,
                 baseline={'weighted_rss':73.5+i,'coefficients':[145678.,7.,.8,-1.2]},
                 delta_pixels=[.125,-.375],
                 original_result={'status':'computed','reason':None,'Q_final':74.25+i,
                                  'nonlinear_nfev':7,'residual_calls':33,
                                  'details':{'shape':[2.6,2.8,.13],'missing':None}})
            for i in range(20)]


def _install_declared_replays(driver,monkeypatch,*,mismatch=None,incident=None):
    cases = _declared_replays()
    contexts = {c['cell_id']:{'samples':[13.5,27.25],'mask':[False,True],'guide':[23.,26.]}
                for c in cases}
    original_contexts = copy.deepcopy(contexts)
    results = [DiagnosticSpy({}) for _ in cases]
    calls, solver_calls = [], []
    fit_index = [0]
    marker = object()

    def original_solver(*args,**kwargs):
        solver_calls.append((args,kwargs))
        return results[fit_index[0]]

    engine = SimpleNamespace(least_squares=original_solver, unchanged_global=marker,
                             original_options={'jac':'3-point','max_nfev':300})
    original_globals = engine.__dict__.copy()

    def fit(proxy,context,baseline,delta,*,group):
        i = len(calls); fit_index[0] = i
        assert proxy is not engine and proxy.unchanged_global is marker
        assert engine.least_squares is original_solver
        assert context is contexts[cases[i]['cell_id']]
        assert baseline is cases[i]['baseline'] and delta == cases[i]['delta_pixels']
        assert group == cases[i]['group_index']
        calls.append((i,context,baseline,delta,group))
        if i == incident:
            raise RuntimeError('declared solver interruption')
        # No residual is evaluated: these are bookkeeping cases only.
        assert proxy.least_squares(context,baseline,jac='3-point',max_nfev=300) is results[i]
        row = copy.deepcopy(cases[i]['original_result'])
        if i == mismatch:
            row['details']['missing'] = 0.
        return row

    monkeypatch.setattr(driver,'_s16',lambda:SimpleNamespace(_fit_profile_cell=fit))
    return SimpleNamespace(cases=cases,contexts=contexts,original_contexts=original_contexts,
        results=results,calls=calls,solver_calls=solver_calls,engine=engine,
        original_globals=original_globals,context_for=lambda c:contexts[c['cell_id']])


def test_twentieth_complete_result_mismatch_blocks_every_diagnostic_read(driver,monkeypatch):
    fixture = _install_declared_replays(driver,monkeypatch,mismatch=19)

    def forbidden(*args,**kwargs):
        raise AssertionError('No extraction after any full-result mismatch')

    monkeypatch.setattr(driver,'_extract_diagnostics',forbidden)
    with pytest.raises(driver._ReplayError) as caught:
        driver._run_replays(fixture.engine,fixture.cases,fixture.context_for)
    error = caught.value
    assert len(fixture.calls) == len(fixture.solver_calls) == 20
    assert error.diagnostics == [] and error.diagnostics_released is False
    assert error.equivalence_gate_passed is False
    assert all(result._reads == [] for result in fixture.results)
    assert fixture.engine.__dict__ == fixture.original_globals
    assert fixture.contexts == fixture.original_contexts


def test_diagnostics_are_released_only_after_all_twenty_whole_results_match(driver,monkeypatch):
    fixture = _install_declared_replays(driver,monkeypatch)
    extracted = []

    def extraction(result,recorded,baseline):
        assert len(fixture.calls) == 20
        i = len(extracted)
        assert result is fixture.results[i]
        assert recorded == fixture.cases[i]['original_result']
        assert baseline is fixture.cases[i]['baseline']
        assert all(r._reads == [] for r in fixture.results)
        extracted.append(result)
        return {'complete':True,'status':'complete','declared_test_only':True}

    monkeypatch.setattr(driver,'_extract_diagnostics',extraction)
    before_cases = copy.deepcopy(fixture.cases)
    answer = driver._run_replays(fixture.engine,fixture.cases,fixture.context_for)
    assert answer['equivalence_gate_passed'] is answer['diagnostics_released'] is True
    assert len(extracted) == len(answer['diagnostics']) == 20
    assert len(fixture.calls) == len(fixture.solver_calls) == 20
    assert fixture.engine.__dict__ == fixture.original_globals
    assert fixture.cases == before_cases and fixture.contexts == fixture.original_contexts


def test_interrupted_replay_preserves_completed_and_pending_cases_without_diagnostics(driver,monkeypatch):
    fixture = _install_declared_replays(driver,monkeypatch,incident=6)

    def forbidden(*args,**kwargs):
        raise AssertionError('No extraction for an interrupted replay')

    monkeypatch.setattr(driver,'_extract_diagnostics',forbidden)
    with pytest.raises(driver._ReplayError) as caught:
        driver._run_replays(fixture.engine,fixture.cases,fixture.context_for)
    error = caught.value
    assert len(fixture.calls) == 7 and len(fixture.solver_calls) == 6
    assert error.diagnostics == [] and error.diagnostics_released is False
    assert error.equivalence_gate_passed is False
    completed = [r['cell_id'] for r in error.rows]
    pending = [r['cell_id'] for r in error.pending]
    assert len(set(completed+pending)) == len(completed+pending) == 20
    assert set(completed+pending) == {c['cell_id'] for c in fixture.cases}
    assert all(r.get('reason') for r in error.pending)
    assert all(result._reads == [] for result in fixture.results)


@pytest.mark.parametrize('references',[0,2])
def test_replay_requires_exactly_one_retained_solver_object_per_case(driver,monkeypatch,references):
    fixture = _install_declared_replays(driver,monkeypatch)

    def fit(proxy,context,baseline,delta,*,group):
        for _ in range(references):
            proxy.least_squares(context,baseline,jac='3-point')
        return copy.deepcopy(fixture.cases[0]['original_result'])

    monkeypatch.setattr(driver,'_s16',lambda:SimpleNamespace(_fit_profile_cell=fit))
    with pytest.raises(driver._ReplayError) as caught:
        driver._run_replays(fixture.engine,fixture.cases,fixture.context_for)
    assert caught.value.equivalence_gate_passed is False
    assert caught.value.diagnostics == []
    assert len(caught.value.rows) == 1 and len(caught.value.pending) == 19
    assert all(result._reads == [] for result in fixture.results)


def _diagnostic_fixture():
    """FR : Arrêt déclaré de dimension 25×3, sans calcul de modèle.
    EN: Declare a 25-by-3 stop without evaluating a model.
    The residual has norm squared 100; no derivative is evaluated here.
    """
    values = dict(status=2,message='Declared ftol stop',optimality=.04,njev=1,
                  jac=[[0.,0.,0.] for _ in range(25)],grad=[.01,-.04,.03],
                  x=[math.log(2.6),math.log(2.8),.13],fun=[6.,8.]+[0.]*23,
                  cost=50.,nfev=2,active_mask=[0,0,0],success=True)
    result = dict(status='computed',reason=None,Q_final=100.,nonlinear_nfev=2,
                  nonlinear_active_bounds=[0,0,0],nonlinear_success=True,
                  residual_calls=10,valid_pixel_count=25,historical_degrees_of_freedom=16,
                  final_shape={'sigma_x':2.6,'sigma_y':2.8,'rho':.13})
    baseline = dict(weighted_rss=101.,degrees_of_freedom=16,
                    valid_pixel_count_by_parity={'0':25})
    return values,result,baseline


def test_complete_diagnostics_transcribe_fields_without_new_model_calls(driver):
    values,result,baseline = _diagnostic_fixture()
    opt = DiagnosticSpy(values,lambda:True)
    before_values,before_result,before_baseline = copy.deepcopy((values,result,baseline))
    diagnostic = driver._extract_diagnostics(opt,result,baseline)
    assert diagnostic['complete'] is True
    assert diagnostic['fields'] == values
    assert diagnostic['checks']['gradient_recomputed'] is False
    assert diagnostic['checks']['model_evaluations_added'] == 0
    assert set(opt._reads) == DIAGNOSTIC_FIELDS
    assert values == before_values and result == before_result and baseline == before_baseline


@pytest.mark.parametrize('fault', ['missing_optimality','nonfinite_optimality','nonfinite_jac',
                                  'missing_njev','nonfinite_fun','missing_message'])
def test_absent_or_nonfinite_diagnostics_are_incomplete_and_never_imputed_zero(driver,fault):
    values,result,baseline = _diagnostic_fixture()
    if fault == 'missing_optimality': del values['optimality']
    elif fault == 'nonfinite_optimality': values['optimality'] = float('nan')
    elif fault == 'nonfinite_jac': values['jac'][7][2] = float('inf')
    elif fault == 'missing_njev': del values['njev']
    elif fault == 'nonfinite_fun': values['fun'][4] = float('nan')
    elif fault == 'missing_message': del values['message']
    before = copy.deepcopy(result)
    with pytest.raises(ValueError):
        driver._extract_diagnostics(DiagnosticSpy(values,lambda:True),result,baseline)
    assert result == before


@pytest.mark.parametrize('fault', ['cost','residual_norm','nfev','active_mask','success','shape',
                                  'jac_dimension','grad_dimension','residual_call_count'])
def test_diagnostic_relations_cannot_claim_complete_for_an_inconsistent_saved_result(driver,fault):
    values,result,baseline = _diagnostic_fixture()
    if fault == 'cost': values['cost'] = 49.
    elif fault == 'residual_norm': values['fun'][0] = 5.
    elif fault == 'nfev': values['nfev'] = 3
    elif fault == 'active_mask': values['active_mask'][0] = 1
    elif fault == 'success': values['success'] = False
    elif fault == 'shape': values['x'][0] += .01
    elif fault == 'jac_dimension': values['jac'].pop()
    elif fault == 'grad_dimension': values['grad'].append(0.)
    elif fault == 'residual_call_count': result['residual_calls'] += 1
    with pytest.raises(ValueError):
        driver._extract_diagnostics(DiagnosticSpy(values,lambda:True),result,baseline)


def test_missing_diagnostic_after_global_gate_keeps_trace_explicitly_incomplete(driver,monkeypatch):
    fixture = _install_declared_replays(driver,monkeypatch)
    values,result,baseline = _diagnostic_fixture()
    del values['optimality']
    for case in fixture.cases:
        case['original_result'] = copy.deepcopy(result)
        case['baseline'] = copy.deepcopy(baseline)
    fixture.results[:] = [DiagnosticSpy(copy.deepcopy(values),lambda:len(fixture.calls)==20)
                          for _ in range(20)]
    with pytest.raises(driver._ReplayError) as caught:
        driver._run_replays(fixture.engine,fixture.cases,fixture.context_for)
    error = caught.value
    assert len(fixture.calls) == 20 and error.equivalence_gate_passed is True
    assert error.diagnostics == [] and error.diagnostics_released is False
    assert 'optimality' not in values


def test_actual_off_selection_relay_adds_no_residual_projection_or_model_evaluation(driver):
    """FR : Comparer deux calculs de test, loin des pixels et centres retenus.
    EN: Compare two test computations away from retained pixels and centres.
    This checks observational overhead; it is not another scientific calibration.
    """
    s16 = driver._s16()
    parent = s16._h14()._engines()
    np = parent.np
    guide = np.array([28.,29.])
    xx,yy = np.meshgrid(np.arange(7,50,dtype=float),np.arange(9,50,dtype=float))
    centre,shape = [28.31,28.77],{'sigma_x':2.6,'sigma_y':2.8,'rho':0.}

    def axis(coords,origin,width):
        return np.array([.5*(math.erf((v+.5-origin)/(width*math.sqrt(2.)))
                            -math.erf((v-.5-origin)/(width*math.sqrt(2.)))) for v in coords])

    image = (6021.+145678.*np.outer(axis(yy[:,0],centre[1],2.8),axis(xx[0],centre[0],2.6))
             +4.-.5*(xx-guide[0])+.9*(yy-guide[1]))
    parity = 2*(yy.astype(int)%2)+xx.astype(int)%2
    invalid = np.zeros(image.shape,dtype=bool);invalid[16,19] = True
    selected = ((xx-guide[0])**2+(yy-guide[1])**2 <= 144.) & ~invalid & (parity==0)
    count = int(np.count_nonzero(selected))
    baseline = dict(case_id='primary',status='accepted',accepted=True,refusal_reasons=[],
        centre_native_pixels=centre,shape=shape,coefficients=[145678.,4.,-.5,.9],weighted_rss=0.,
        degrees_of_freedom=count-9,valid_pixel_count_by_parity={'0':count},full_parameter_count=9,
        full_jacobian_rank=9,normalised_jacobian_condition=2.,nonlinear_success=True,
        linear_active_bounds=[0.]*4,nonlinear_active_bounds=[0]*5,
        formal_centre_covariance_pixels2=[[.004,.0005],[.0005,.008]])
    context = (image,xx,yy,parity,invalid,guide,
               [{'median_adu':6021.,'noise_proxy_adu':float(11+q)} for q in range(4)])
    before_context = [a.tobytes() for a in context[:6]]
    before_baseline = copy.deepcopy(baseline)
    before_parameters = copy.deepcopy(parent.PARAMETERS)
    original_solver = parent.least_squares
    retained = []
    answers,counts = [],[]
    for relay_enabled in (False,True):
        engine = SimpleNamespace(**parent.__dict__)
        evaluations = {'model':0,'linear':0,'solver':0}

        def kernel(*args,**kwargs):
            evaluations['model'] += 1
            return parent.prf.evaluate_prf(*args,**kwargs)

        def linear(*args,**kwargs):
            evaluations['linear'] += 1
            return parent.lsq_linear(*args,**kwargs)

        def solve(*args,**kwargs):
            evaluations['solver'] += 1
            return original_solver(*args,**kwargs)

        engine.prf = SimpleNamespace(evaluate_prf=kernel)
        engine.lsq_linear = linear
        engine.least_squares = driver._relay(solve,retained) if relay_enabled else solve
        answers.append(s16._fit_profile_cell(engine,context,baseline,(.25,-.5),group=0))
        counts.append(evaluations.copy())
    assert answers[0]['status'] == answers[1]['status'] == 'computed'
    assert driver._equivalent_strict(answers[0],answers[1]) is True
    assert counts[0] == counts[1] and counts[0]['solver'] == 1
    assert counts[0]['linear'] == answers[0]['residual_calls']
    assert len(retained) == 1
    assert parent.least_squares is original_solver and parent.PARAMETERS == before_parameters
    assert context[6] == [{'median_adu':6021.,'noise_proxy_adu':float(11+q)} for q in range(4)]
    assert [a.tobytes() for a in context[:6]] == before_context and baseline == before_baseline


def _declared_history(driver,workspace,monkeypatch):
    """FR : Reçus propres sans fichiers de pixels ; le lecteur de phase reste réel.
    EN: Build fresh receipts without pixel files, retaining the real phase reader.
    Only the historical plan selector is doubled, since it has its own S16 tests.
    Fixed IDs label this schema; every numerical value below is declared anew.
    """
    s16 = driver._s16();h14 = s16._h14()
    root = workspace/'local'/('history-'+uuid.uuid4().hex);root.mkdir()
    old_profile = {'unit_fixture':'off-selection-S16-receipts'}
    current = {'s16_profile':old_profile,'unit_fixture':'off-selection-S17'}
    monkeypatch.setattr(driver,'_profile',lambda:copy.deepcopy(current))
    images=[]
    names = ['c0-r0','c0-noiseless','c7-r0','c7-noiseless']
    for i,name in enumerate(names):
        baselines=[]
        for q,group in enumerate(('parity_00','parity_01','parity_10','parity_11')):
            baseline=dict(case_id='primary',status='accepted',accepted=True,refusal_reasons=[],
                centre_native_pixels=[40.22+.01*q,40.79],shape={'sigma_x':2.6,'sigma_y':2.8,'rho':.13},
                coefficients=[145678.,7.,.8,-1.2],weighted_rss=100.,degrees_of_freedom=16,
                valid_pixel_count_by_parity={str(q):25},full_parameter_count=9,full_jacobian_rank=9,
                normalised_jacobian_condition=2.,nonlinear_success=True,
                linear_active_bounds=[0.]*4,nonlinear_active_bounds=[0]*5,
                formal_centre_covariance_pixels2=[[.004,.0005],[.0005,.008]])
            baselines.append({'group_id':group,'result':baseline})
        images.append(dict(image_index=i,descriptor=dict(image_id=name,condition=0 if i<2 else 7,
            realisation=0 if i%2==0 else 'noiseless',path='images/'+name+'.npy',
            sha256='a'*64,guide={'x':40,'y':41}),baselines=baselines))
    metadata = root/'historical-input.json';_save(metadata,{'declared':True})
    relative = lambda p:Path(p).relative_to(workspace).as_posix()
    plan=dict(schema='gar-stellar-centre-information-plan-1',source_profile=old_profile,
        bank_path=relative(root/'nonexistent-bank'),images=images,
        metadata_pins=[dict(path=relative(metadata),sha256=_sha(metadata))])
    plan_path=root/'s16-plan.json';_save(plan_path,plan);plan_sha=_sha(plan_path)

    def historical_plan(path,expected_sha):
        if Path(path)!=plan_path or _sha(path)!=expected_sha:
            raise ValueError('Declared historical plan hash differs')
        return copy.deepcopy(plan),plan_path,copy.deepcopy(old_profile)

    monkeypatch.setattr(s16,'_load_plan',historical_plan)
    all_rows=[]
    for image in images:
        for q,baseline in enumerate(image['baselines']):
            b=baseline['result'];initial=[math.log(2.6),math.log(2.8),.13]
            for x in s16.GRID:
                for y in s16.GRID:
                    cell_id=s16._cell_id(image['image_index'],baseline['group_id'],(x,y))
                    zero=x==y==0
                    final=100. if zero else 104.+abs(x)+abs(y)
                    unchanged=cell_id in driver.CELL_IDS[1:]
                    projected=final if zero or unchanged else final+2.
                    cell=dict(delta_pixels=[x,y],held_centre_native_pixels=[b['centre_native_pixels'][0]+x,b['centre_native_pixels'][1]+y],
                        status='computed',reason=None,initial_nuisance=initial.copy(),baseline_coefficients=b['coefficients'].copy(),
                        Q_fixed_nuisance=projected+3.,Q_initial_projection=projected,Q_final=final,delta_Q=final-100.,
                        final_coefficients=b['coefficients'].copy(),
                        final_shape={'sigma_x':math.exp(initial[0]),'sigma_y':math.exp(initial[1]),'rho':.13},
                        nonlinear_success=True,nonlinear_active_bounds=[0]*3,linear_active_bounds=[0.]*4,
                        nonlinear_nfev=2,residual_calls=10,valid_pixel_count=25,historical_degrees_of_freedom=16,
                        nuisance_parameter_count=7,fixed_centre_parameter_count=2,centre_on_original_bound=False,
                        quadratic=s16._cell_quadratic(b,(x,y),[40,41]),global_nuisance_minimum_verified=False)
                    all_rows.append(dict(cell_id=cell_id,image_index=image['image_index'],image_id=image['descriptor']['image_id'],
                        group_id=baseline['group_id'],group_index=q,delta_pixels=[x,y],result=cell,
                        baseline_reconstructed_Q=100.,baseline_reconstruction_passed=True,zero_reproduction_passed=zero))

    def product(stem,index,rows,directory,zero_pins):
        directory.mkdir()
        document=dict(schema='gar-stellar-centre-information-'+stem+'-1',source_profile_before=old_profile,
            source_profile_after=old_profile,plan_sha256=plan_sha,image_index=index,zero_gate_passed=True,cells=rows,
            counts={'cells':len(rows),'states':{'computed':len(rows),'not_executable':0,'failed':0}},
            truth_opened=False,truth_hashed=False,zero_product_pins=zero_pins,sources_unchanged=True,inputs_unchanged=True,
            free_centre_fits=0,best_cell_selected=False,warm_starts_used=False,new_covariance_computed=False,
            historical_decisions_changed=False,complete=True,products_valid=True,exit_code=0)
        path=directory/(stem+'.json');_save(path,document)
        seal=directory/(stem+'-seal.json')
        _save(seal,dict(schema='gar-centre-information-'+stem+'-seal-1',complete=True,plan_sha256=plan_sha,
                       product_sha256=_sha(path),cell_ids=[r['cell_id'] for r in rows],image_index=index))
        return [(path,_sha(path)),(seal,_sha(seal))]

    zero=root/'zero';pins=product('zero',None,[r for r in all_rows if r['delta_pixels']==[0.,0.]],zero,[])
    zero_pins=[dict(path=relative(p),sha256=h) for p,h in pins]
    profiles=[]
    for i in range(4):
        directory=root/('profile'+str(i));profiles.append(directory)
        pins.extend(product('profile',i,[r for r in all_rows if r['image_index']==i and r['delta_pixels']!=[0.,0.]],directory,zero_pins))
    problems=[]
    for image in images:
        for baseline in image['baselines']:
            rows=copy.deepcopy([r for r in all_rows if r['image_index']==image['image_index'] and r['group_id']==baseline['group_id']])
            for row in rows:
                cell=row['result'];cell['profile_minus_quadratic']=cell['delta_Q']-cell['quadratic']['predicted_delta_Q']
            problems.append(dict(image_index=image['image_index'],image_id=image['descriptor']['image_id'],
                                 group_id=baseline['group_id'],baseline=copy.deepcopy(baseline['result']),cells=rows))
    comparison=dict(schema='gar-stellar-centre-information-comparison-1',complete=True,products_valid=True,exit_code=0,
        source_profile_before=old_profile,source_profile_after=old_profile,plan_sha256=plan_sha,
        sources_unchanged=True,inputs_unchanged=True,zero_gate_passed=True,
        truth_opened=False,truth_hashed=False,new_covariance_computed=False,best_cell_selected=False,
        warm_starts_used=False,historical_decisions_changed=False,physical_cause_inferred=False,real_images_authorized=False,
        counts=dict(images=4,problems=16,zero_cells=16,nonzero_cells=384,cells=400,nuisance_fits=400,free_centre_fits=0,
                    states={'computed':400,'not_executable':0,'failed':0},unknown_quadratic=0),problems=problems,
        algebra_controls=s16._algebra_controls(),
        sealed_phase_pins=[dict(path=relative(p),sha256=h) for p,h in pins])
    comparison_path=root/'comparison.json';_save(comparison_path,comparison)
    def no_pixels(*args,**kwargs):
        raise AssertionError('Metadata preparation must stop before pixels or native engines')
    monkeypatch.setattr(h14,'_read_image',no_pixels)
    monkeypatch.setattr(h14,'_engines',no_pixels)
    return SimpleNamespace(root=root,s16=s16,plan=plan,plan_path=plan_path,plan_sha=plan_sha,zero=zero,
        profiles=profiles,comparison=comparison,comparison_path=comparison_path,all_rows=all_rows,profile=current)


def _prepare_declared(driver,fixture,name='trace-plan'):
    output=fixture.root/name
    plan=driver.prepare(fixture.plan_path,expected_plan_sha=fixture.plan_sha,zero_path=fixture.zero,
        profiles=fixture.profiles,comparison_path=fixture.comparison_path,
        expected_comparison_sha=_sha(fixture.comparison_path),output=output)
    return plan,output/'plan.json'


def test_prepare_uses_twenty_raw_phase_results_and_seals_before_any_pixels(driver,workspace,monkeypatch):
    fixture=_declared_history(driver,workspace,monkeypatch)
    plan,path=_prepare_declared(driver,fixture)
    assert plan['complete'] is True and plan['products_valid'] is True
    assert plan['cell_ids']==list(driver.CELL_IDS)
    assert plan['counts']==dict(cells=20,unchanged_known=19,gain_control=1,images=3,free_centre_fits=0)
    raw={r['cell_id']:r['result'] for r in fixture.all_rows}
    assert [c['original_result'] for c in plan['cases']]==[raw[cell_id] for cell_id in driver.CELL_IDS]
    assert all('profile_minus_quadratic' not in c['original_result'] for c in plan['cases'])
    assert all(plan[k] is False for k in ['pixels_read','truth_opened','truth_hashed','blind_study'])
    assert driver._load_plan(path,_sha(path))[0]==plan


@pytest.mark.parametrize('fault',['comparison_row','comparison_source_pin','phase_seal','source_profile','missing_case'])
def test_incoherent_source_comparison_or_seal_is_rejected_before_native_loading(driver,workspace,monkeypatch,fault):
    fixture=_declared_history(driver,workspace,monkeypatch)
    if fault=='comparison_row': fixture.comparison['problems'][0]['cells'][0]['result']['Q_final']+=1.
    elif fault=='comparison_source_pin': fixture.comparison['sealed_phase_pins'][0]['sha256']='0'*64
    elif fault=='phase_seal':
        seal=fixture.profiles[3]/'profile-seal.json';document=json.loads(seal.read_text())
        document['product_sha256']='0'*64;_save(seal,document)
    elif fault=='source_profile': fixture.comparison['source_profile_after']={'different':True}
    elif fault=='missing_case': fixture.comparison['problems'][5]['cells'].pop()
    _save(fixture.comparison_path,fixture.comparison)
    with pytest.raises(ValueError):
        _prepare_declared(driver,fixture)
    assert not (fixture.root/'trace-plan').exists()


def test_resealed_trace_plan_cannot_change_selection_or_original_result(driver,workspace,monkeypatch):
    fixture=_declared_history(driver,workspace,monkeypatch)
    plan,path=_prepare_declared(driver,fixture)
    plan['cases'][-1]['original_result']['residual_calls']+=1
    _save(path,plan)
    with pytest.raises(ValueError):
        driver._load_plan(path,_sha(path))


def test_source_change_during_final_plan_write_invalidates_created_product(driver,workspace,monkeypatch):
    fixture=_declared_history(driver,workspace,monkeypatch)
    parent=fixture.s16._h14()._parent()
    original=parent._write;changed=[False]

    def write(path,*args,**kwargs):
        answer=original(path,*args,**kwargs)
        if Path(path).name=='plan.json': changed[0]=True
        return answer

    monkeypatch.setattr(parent,'_write',write)
    monkeypatch.setattr(driver,'_profile',lambda: {'changed':True} if changed[0] else copy.deepcopy(fixture.profile))
    with pytest.raises(ValueError):
        _prepare_declared(driver,fixture)
    output=fixture.root/'trace-plan'
    invalid=json.loads((output/'plan.json').read_text())
    assert invalid['complete'] is False and invalid['products_valid'] is False and invalid['exit_code']==2
    assert (output/'failure.json').exists()


def test_twentieth_mismatch_writes_twenty_progress_rows_and_failure_without_diagnostics(driver,workspace,monkeypatch):
    fixture=_declared_history(driver,workspace,monkeypatch)
    plan,path=_prepare_declared(driver,fixture)
    h14=fixture.s16._h14()
    # FR : Tableaux de contexte propres, sans fichier de pixels ou modèle.
    # EN: New context arrays without any pixel-file or model evaluation.
    import numpy as np
    traps=[DiagnosticSpy({}) for _ in range(20)]
    calls=[]

    def solver(*args,**kwargs): return traps[len(calls)-1]

    engine=SimpleNamespace(least_squares=solver,lsq_linear=object(),np=np,prf=object())
    monkeypatch.setattr(h14,'_engines',lambda:engine)
    monkeypatch.setattr(h14,'_parent_snapshot',lambda e:{'declared':True})
    monkeypatch.setattr(h14,'_check_parent',lambda e,b:None)
    monkeypatch.setattr(h14,'_read_image',lambda bank,row:np.full((3,4),23.,dtype=float))

    def context(e,pixels,guide):
        yy,xx=np.indices(pixels.shape)
        return (pixels,xx,yy,xx%4,np.zeros(pixels.shape,dtype=bool),np.array([guide['x'],guide['y']]),
                [{'median_adu':23.,'noise_proxy_adu':11.} for _ in range(4)])

    monkeypatch.setattr(h14,'_context',context)

    def fit(proxy,context,baseline,delta,*,group):
        index=len(calls);calls.append(index)
        proxy.least_squares(object(),object(),jac='3-point')
        result=copy.deepcopy(plan['cases'][index]['original_result'])
        if index==19: result['final_coefficients'][1]+=.01
        return result

    monkeypatch.setattr(fixture.s16,'_fit_profile_cell',fit)
    output=fixture.root/'failed-trace'
    with pytest.raises(driver._ReplayError):
        driver.trace(path,expected_plan_sha=_sha(path),output=output)
    failure=json.loads((output/'failure.json').read_text())
    progress=[json.loads(line) for line in (output/'progress.jsonl').read_text().splitlines()]
    assert len(progress)==failure['completed_replays']==20 and failure['matched']==19
    assert failure['unprocessed_cells']==[] and failure['partial_diagnostics']==[]
    assert failure['equivalence_gate_passed'] is failure['diagnostics_released'] is False
    assert failure['diagnostics_complete'] is False
    assert all('diagnostic' not in row for row in progress)
    assert all(trap._reads==[] for trap in traps)
    assert not (output/'trace.json').exists()


def test_summary_preserves_all_twenty_cases_and_uses_only_completed_trace_json(driver,workspace,monkeypatch):
    fixture=_declared_history(driver,workspace,monkeypatch)
    plan,_=_prepare_declared(driver,fixture)
    cases=[]
    for reference in plan['cases']:
        case=copy.deepcopy(reference);result=case['original_result']
        values,_,_=_diagnostic_fixture()
        values['x']=result['initial_nuisance'].copy()
        values['cost']=result['Q_final']/2.
        values['fun']=[math.sqrt(result['Q_final'])]+[0.]*24
        diagnostic=driver._extract_diagnostics(DiagnosticSpy(values,lambda:True),result,case['baseline'])
        case.update(replay_result=copy.deepcopy(result),matched_original=True,diagnostic=diagnostic)
        cases.append(case)
    trace=dict(schema='gar-stellar-nuisance-stop-trace-1',complete=True,products_valid=True,exit_code=0,
        source_profile_before=fixture.profile,source_profile_after=fixture.profile,cell_ids=list(driver.CELL_IDS),
        cases=cases,counts=dict(cells=20,matched=20,diagnostics=20,nuisance_fits=20,images=3,free_centre_fits=0,
            extra_model_evaluations=0,extra_residual_evaluations=0,extra_jacobian_evaluations=0,extra_gradient_evaluations=0),
        equivalence_gate_passed=True,diagnostics_released=True,diagnostics_complete=True,sources_unchanged=True,
        inputs_unchanged=True,relay_forwarded_unchanged=True,parent_application_unchanged=True,
        truth_opened=False,truth_hashed=False,best_cell_selected=False,historical_decisions_changed=False,
        new_covariance_computed=False,real_images_authorized=False,old_receipts_requalified=False,blind_study=False,
        physical_cause_inferred=False,global_minimum_verified=False)
    trace_path=fixture.root/'declared-trace.json';_save(trace_path,trace)
    original_import=builtins.__import__

    def no_native(name,*args,**kwargs):
        assert name.split('.')[0] not in {'numpy','scipy','astropy','photutils','PIL'}, 'Summary must remain standard-library only'
        return original_import(name,*args,**kwargs)

    monkeypatch.setattr(builtins,'__import__',no_native)
    answer=driver.summarize(trace_path,expected_trace_sha=_sha(trace_path),output=fixture.root/'summary')
    assert answer['cases']==cases and answer['counts']['solver_statuses']=={'2':20}
    assert answer['complete'] is True and answer['native_modules_imported_by_summarize'] is False
    assert answer['truth_opened'] is answer['truth_hashed'] is answer['best_cell_selected'] is False
    assert len(answer['cases'])==20 and all(c['matched_original'] for c in answer['cases'])
    assert (fixture.root/'summary/report.md').exists() and (fixture.root/'summary/stops.svg').exists()
