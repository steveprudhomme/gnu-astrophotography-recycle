# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tester une primitive numérique avec des références indépendantes.

Les cas sont ouverts et entièrement synthétiques. Aucun FITS, ajustement,
optimiseur ou signal réel n'est requis. Les intégrales séparables et certaines
dérivées possèdent une réponse analytique distincte de la quadrature.
EN: Test an open numerical primitive against independent analytic answers.
No FITS, fitting, optimizer or real signal is used. Passing software tests is
distinct from passing every scientific criterion in the open qualification.
"""
import builtins
import copy
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import socket
import uuid

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT/'local/t1-s2d2-verification')))
GIB = 1024**3


def _load(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT/relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def reference():
    return _load('_test_independent_pixel_reference', 'examples/reference_pixel_integrals.py')


@pytest.fixture
def adapter(monkeypatch):
    """FR : Lire la source attribuée dans ce worktree.
    EN: Load this checkout's adapter rather than an installed historical copy.
    """
    monkeypatch.syspath_prepend(str(ROOT/'examples'))
    return _load('_test_native_pixel_adapter', 'examples/pixel_integrated_prf.py')


def _axis_integral(coordinate, centre, sigma):
    """FR : Réponse analytique 1D. EN: Independent separable erf integral."""
    lower = (coordinate-.5-centre)/sigma
    upper = (coordinate+.5-centre)/sigma
    value = .5*(math.erf(upper/math.sqrt(2))-math.erf(lower/math.sqrt(2)))
    normal = lambda z: math.exp(-.5*z*z)/math.sqrt(2*math.pi)
    dcentre = (normal(lower)-normal(upper))/sigma
    dlogscale = lower*normal(lower)-upper*normal(upper)
    return value, dcentre, dlogscale, normal(lower)-normal(upper)


def _analytic(x, y, *, flux=1., x_0=0., y_0=0., sigma_x=1., sigma_y=1.):
    """FR : Produit analytique sans corrélation, sans modèle Photutils.
    EN: Build exact separable values and derivatives without a production model.
    The rho derivative at zero follows directly by integrating u*v times density.
    """
    xx, yy = np.broadcast_arrays(x,y)
    values = np.empty(xx.shape)
    derivatives = {name:np.empty(xx.shape) for name in
                   ('x_0','y_0','log_sigma_x','log_sigma_y','rho')}
    for index in np.ndindex(xx.shape):
        ix, dx, lx, rx = _axis_integral(float(xx[index]),x_0,sigma_x)
        iy, dy, ly, ry = _axis_integral(float(yy[index]),y_0,sigma_y)
        values[index] = flux*ix*iy
        for name,value in zip(derivatives,(flux*dx*iy,flux*ix*dy,flux*lx*iy,flux*ix*ly,flux*rx*ry)):
            derivatives[name][index] = value
    return values, derivatives


@pytest.mark.parametrize('order',[32,64])
@pytest.mark.parametrize('widths',[(.5,.5),(4.,4.),(.5,4.),(1.1,2.3)])
def test_reference_separable_integrals_match_independent_erf(reference, order, widths):
    x,y=np.meshgrid(np.arange(-3,4.),np.arange(-2,3.))
    params=dict(flux=2.5,x_0=.13,y_0=.71,sigma_x=widths[0],sigma_y=widths[1])
    expected,_=_analytic(x,y,**params)
    actual=reference.reference_integrals(x,y,order=order,**params)
    np.testing.assert_allclose(actual,expected,rtol=0,atol=5e-13)


@pytest.mark.parametrize('step',[1e-4,5e-5])
def test_reference_five_derivatives_match_independent_analytic_answers(reference,step):
    x,y=np.meshgrid(np.arange(-2,3.),np.arange(-1,3.))
    params=dict(flux=1.,x_0=.49,y_0=.51,sigma_x=1.2,sigma_y=.8)
    _,expected=_analytic(x,y,**params)
    actual=reference.reference_derivatives(x,y,step=step,order=64,**params)
    assert set(actual)==set(expected)
    for name in expected:
        np.testing.assert_allclose(actual[name],expected[name],rtol=0,atol=5e-8,err_msg=name)


@pytest.mark.parametrize('rho',[.8,-.8])
def test_reference_correlated_quadrant_integral_has_independent_arcsine_answer(reference,rho):
    """FR : Le quadrant teste la corrélation sans appeler une CDF.
    EN: Check a correlated quadrant against its analytic probability, without CDF.
    Positive-square pixels cover [0,41]²; omitted tails are negligible here.
    """
    x,y=np.meshgrid(np.arange(41.)+.5,np.arange(41.)+.5)
    values=reference.reference_integrals(x,y,sigma_x=.5,sigma_y=4.,rho=rho)
    expected=.25+math.asin(rho)/(2*math.pi)
    assert abs(float(values.sum())-expected)<=5e-11


def test_reference_has_no_production_import_or_return_dependency(reference,monkeypatch):
    original=builtins.__import__
    def guarded(name,*args,**kwargs):
        if name.startswith('photutils') or name in ('pixel_integrated_prf','qualify_pixel_integrated_prf'):
            raise AssertionError('Independent reference imported production code')
        return original(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',guarded)
    isolated=_load('_test_pixel_reference_without_production','examples/reference_pixel_integrals.py')
    assert isolated.reference_integrals(np.array([0.]),np.array([0.])).shape==(1,)


def test_reference_blocks_and_broadcasts_without_mutating_coordinates(reference,monkeypatch):
    x=np.arange(-4.,5.)[None,:]; y=np.arange(-3.,4.)[:,None]
    previous=(x.copy(),y.copy())
    sizes=[]; original=reference.np.exp
    def counted(values,*args,**kwargs):
        sizes.append(values.shape)
        return original(values,*args,**kwargs)
    monkeypatch.setattr(reference.np,'exp',counted)
    constrained=reference.reference_integrals(x,y,order=64,max_working_bytes=300000)
    assert len(sizes)>1 and max(s[0] for s in sizes)==1
    expected,_=_analytic(x,y)
    np.testing.assert_allclose(constrained,expected,rtol=0,atol=5e-13)
    np.testing.assert_array_equal(x,previous[0]); np.testing.assert_array_equal(y,previous[1])


@pytest.mark.parametrize('params',[dict(flux=True),dict(flux=0),dict(sigma_x=0),dict(sigma_y=-1),
    dict(rho=1),dict(rho=-1),dict(x_0=np.nan),dict(y_0='1'),dict(order=True),dict(order=16),
    dict(max_working_bytes=1024),dict(max_working_bytes=None)])
def test_reference_invalid_domain_is_explicitly_refused(reference,params):
    with pytest.raises(ValueError):
        reference.reference_integrals([0.],[0.],**params)


def test_reference_invalid_coordinates_and_oversized_broadcast_are_refused(reference):
    for x,y in [([True],[0.]),([np.inf],[0.]),([0.,1.],[0.,1.,2.])]:
        with pytest.raises(ValueError):
            reference.reference_integrals(x,y)
    with pytest.raises(ValueError):
        reference.reference_integrals(np.zeros((10000,1)),np.zeros((1,10000)))


def test_reference_difference_crossing_covariance_boundary_is_refused(reference):
    with pytest.raises(ValueError):
        reference.reference_derivatives([0.],[0.],rho=.99999,step=1e-4)


@pytest.mark.parametrize('widths',[(.5,.5),(4.,4.),(.5,4.),(1.1,2.3)])
def test_adapter_axis_aligned_values_match_erf_without_reference_calls(adapter,widths):
    x,y=np.meshgrid(np.arange(-3,4.),np.arange(-2,3.))
    params=dict(x_0=.13,y_0=.71,sigma_x=widths[0],sigma_y=widths[1])
    expected,_=_analytic(x,y,**params)
    actual=adapter.evaluate_prf(x,y,**params)
    np.testing.assert_allclose(actual,expected,rtol=0,atol=5e-10)


@pytest.mark.parametrize('covariance',[(.5,.5,0),(4,4,0),(.5,4,.8),(4,.5,-.8),
    (1.1,2.3,.35),(2.3,1.1,-.35),(1.5,1.5,1e-10),(1.5,1.5,-1e-10)])
def test_adapter_covariance_conversion_reconstructs_native_matrix(adapter,covariance):
    sx,sy,rho=covariance
    converted=adapter.covariance_parameters(sx,sy,rho)
    theta=math.radians(converted['theta_degrees'])
    rotation=np.array([[math.cos(theta),-math.sin(theta)],[math.sin(theta),math.cos(theta)]])
    factor=2*math.sqrt(2*math.log(2))
    variances=(np.array([converted['x_fwhm'],converted['y_fwhm']])/factor)**2
    rebuilt=rotation@np.diag(variances)@rotation.T
    expected=np.array([[sx*sx,rho*sx*sy],[rho*sx*sy,sy*sy]])
    np.testing.assert_allclose(rebuilt,expected,rtol=0,atol=5e-13)


def test_adapter_flux_mask_order_and_coordinate_immutability(adapter):
    x,y=np.meshgrid(np.arange(-12,13.),np.arange(-12,13.))
    previous=(x.copy(),y.copy()); mask=(x*x+y*y<=100)&(x.astype(int)%2==1)
    params=dict(x_0=.83,y_0=.27,sigma_x=1.1,sigma_y=2.3,rho=.35)
    whole=adapter.evaluate_prf(x,y,**params)
    masked=adapter.evaluate_prf(x[mask],y[mask],**params)
    np.testing.assert_allclose(masked,whole[mask],rtol=0,atol=5e-12)
    np.testing.assert_allclose(adapter.evaluate_prf(x,y,flux=2.5,**params),2.5*whole,rtol=0,atol=5e-12)
    np.testing.assert_array_equal(x,previous[0]); np.testing.assert_array_equal(y,previous[1])


@pytest.mark.parametrize('params',[dict(flux=True),dict(flux=0),dict(sigma_x=0),dict(sigma_y=-1),
    dict(rho=1),dict(rho=-1),dict(x_0=np.nan),dict(y_0='1')])
def test_adapter_invalid_domain_is_refused(adapter,params):
    with pytest.raises(ValueError):
        adapter.evaluate_prf([0.],[0.],**params)


def test_adapter_rejects_coordinate_budget_and_incompatible_version(adapter,monkeypatch):
    with pytest.raises(ValueError):
        adapter.evaluate_prf(np.zeros((1000,1)),np.zeros((1,1000)))
    monkeypatch.setattr(adapter.photutils,'__version__','3.1.0')
    with pytest.raises(ValueError):
        adapter.evaluate_prf([0.],[0.])


@pytest.mark.parametrize('step',[1e-4,5e-5])
def test_adapter_derivatives_have_native_and_log_width_units(adapter,step):
    x,y=np.meshgrid(np.arange(-2.,3.),np.arange(-2.,3.))
    params=dict(x_0=.49,y_0=.51,sigma_x=1.2,sigma_y=.8)
    _,expected=_analytic(x,y,**params)
    actual=adapter.centered_derivatives(x,y,step=step,**params)
    for name in expected:
        np.testing.assert_allclose(actual[name],expected[name],rtol=0,atol=5e-7,err_msg=name)


@pytest.fixture
def recipe(monkeypatch):
    """FR : Interdire réseau, ouverture FITS et optimisation.
    EN: Fail any network, FITS-open or optimizer call in this numerical stage.
    """
    def forbidden(*args,**kwargs):
        raise AssertionError('No network, FITS or optimizer in PRF qualification')
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    module=_load('_test_open_prf_qualification','examples/qualify_pixel_integrated_prf.py')
    import astropy.io.fits
    import scipy.optimize
    monkeypatch.setattr(astropy.io.fits,'open',forbidden)
    for name in ('least_squares','curve_fit','minimize'):
        monkeypatch.setattr(scipy.optimize,name,forbidden)
    monkeypatch.setattr(module,'resource_snapshot',lambda path:dict(
        disk_free_bytes=20*GIB,available_memory_bytes=12*GIB))
    return module


@pytest.fixture
def workspace():
    base=PRIVATE/'fixtures'/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


def _successful_rows(recipe):
    """FR : Résultats contrôlés pour isoler publication et codes de sortie.
    EN: Controlled rows isolate publication behavior from expensive arithmetic.
    These fixtures are not evidence that the official model passes qualification.
    """
    cases=[]; derivatives=[]
    for case in recipe.open_cases():
        cases.append(dict(case,computation_complete=True,error=None,
            reference_convergence_max_abs=0.,reference_converged=True,
            integrated_value_max_abs_error=0.,integrated_value_passed=True,
            finite_grid_sum=1.,finite_grid_flux_abs_error=0.,finite_grid_flux_passed=True,
            finite_grid_minimum=0.,numerical_positivity_passed=True,
            derivative_step_max_abs_difference=0.,derivatives_passed=True,numerical_passed=True))
        for step in (1e-4,5e-5):
            for name in ('x_0','y_0','log_sigma_x','log_sigma_y','rho'):
                derivatives.append(dict(case_id=case['case_id'],parameter=name,step=step,
                    reference_convergence_max_abs=0.,reference_converged=True,
                    derivative_max_abs_error=0.,derivative_passed=True))
    return cases,derivatives


def _fast_publication(recipe,monkeypatch):
    monkeypatch.setattr(recipe,'_numeric_cases',lambda:_successful_rows(recipe))
    monkeypatch.setattr(recipe,'_benchmark',lambda:dict(complete=True,
        repetitions=[dict(repetition=i,evaluation_count=720,duration_seconds=.01,
            masked_grid_max_abs_error=0.) for i in range(3)],
        evaluation_count=2160,durations_seconds=[.01]*3,total_duration_seconds=.03,
        masked_grid_max_abs_error=0.,masked_grid_passed=True,timing_passed=True))


def test_open_case_contract_and_limits_match_published_plan(recipe):
    shapes=[(.5,.5,0.),(4.,4.,0.),(.5,4.,.8),(4.,.5,-.8),(1.1,2.3,.35),
            (2.3,1.1,-.35),(1.5,1.5,1e-10),(1.5,1.5,-1e-10)]
    phases=[(0.,0.),(.13,.71),(.49,.51),(.83,.27)]
    rows=recipe.open_cases()
    assert len(rows)==32 and len({r['case_id'] for r in rows})==32
    assert [(r['sigma_x'],r['sigma_y'],r['rho'],r['x_0'],r['y_0']) for r in rows]==[
        (*shape,*phase) for shape in shapes for phase in phases]
    assert all(r['flux']==1. for r in rows)
    assert recipe.LIMITS==dict(reference_convergence=5e-11,integrated_value=5e-10,
        derivative=5e-7,finite_grid_flux=5e-10,minimum_value=-5e-13,
        masked_grid=5e-12,timed_evaluations_seconds=120.)


@pytest.mark.parametrize('fault',['value_reference','derivative_reference','value_bias','negative_value'])
def test_failed_or_unconverged_comparisons_remain_failed(recipe,monkeypatch,fault):
    """FR : Un oracle non convergé ne valide jamais sa propre comparaison.
    EN: Unconverged references never grant a passing value or derivative.
    """
    case=recipe.open_cases()[0]
    monkeypatch.setattr(recipe,'open_cases',lambda:[case])
    def integrals(x,y,*,order,**kwargs):
        values=np.full(np.broadcast_shapes(np.shape(x),np.shape(y)),1/np.size(x))
        if fault=='value_reference' and order==32: values+=1e-6
        return values
    def ref_derivatives(x,y,*,order,**kwargs):
        value=1e-6 if fault=='derivative_reference' and order==32 else 0.
        return {name:np.full(np.shape(x),value) for name in recipe.prf.DERIVATIVE_PARAMETERS}
    def actual(x,y,**kwargs):
        values=np.full(np.shape(x),1/np.size(x))
        if fault=='value_bias':values+=1e-8
        elif fault=='negative_value':values.flat[0]=-1e-6
        return values
    monkeypatch.setattr(recipe,'reference_integrals',integrals)
    monkeypatch.setattr(recipe,'reference_derivatives',ref_derivatives)
    monkeypatch.setattr(recipe.prf,'evaluate_prf',actual)
    monkeypatch.setattr(recipe.prf,'centered_derivatives',lambda x,y,**kwargs:{
        name:np.zeros_like(x) for name in recipe.prf.DERIVATIVE_PARAMETERS})
    cases,derivatives=recipe._numeric_cases()
    assert cases[0]['computation_complete'] is True
    assert cases[0]['numerical_passed'] is False
    if fault=='value_reference':
        assert cases[0]['reference_converged'] is False
        assert cases[0]['integrated_value_max_abs_error']==0.
        assert cases[0]['integrated_value_passed'] is False
        assert all(d['derivative_passed'] is False for d in derivatives)
    elif fault=='derivative_reference':
        assert cases[0]['reference_converged'] is True
        assert cases[0]['derivatives_passed'] is False
        assert all(d['reference_converged'] is False for d in derivatives)
    elif fault=='value_bias':
        assert cases[0]['integrated_value_passed'] is False
    else:
        assert cases[0]['finite_grid_minimum']==-1e-6
        assert cases[0]['numerical_positivity_passed'] is False


def test_benchmark_counts_full_and_masked_evaluations_without_an_optimizer(recipe,monkeypatch):
    calls=[]
    def evaluated(x,y,**kwargs):
        calls.append((np.shape(x),kwargs['x_0'],kwargs['y_0']))
        return np.asarray(x)+2*np.asarray(y)
    monkeypatch.setattr(recipe.prf,'evaluate_prf',evaluated)
    result=recipe._benchmark()
    assert result['complete'] is True and result['evaluation_count']==len(calls)==2160
    assert len(result['repetitions'])==3
    assert [v['evaluation_count'] for v in result['repetitions']]==[720]*3
    assert result['masked_grid_max_abs_error']==0.
    assert result['masked_grid_passed'] is True
    assert len(result['geometry'])==9
    assert [v['pixel_count'] for v in result['geometry'][:3]]==[317,441,613]
    assert sum(v['pixel_count'] for v in result['geometry'][3:7])==441
    assert result['fitted_centres']==0


@pytest.mark.parametrize('fault',[None,'numerical','timing'])
def test_complete_publication_distinguishes_execution_from_qualification(recipe,workspace,monkeypatch,fault):
    _fast_publication(recipe,monkeypatch)
    if fault=='numerical':
        cases,derivatives=_successful_rows(recipe)
        cases[3].update(numerical_passed=False,integrated_value_passed=False,
                        integrated_value_max_abs_error=1e-8)
        monkeypatch.setattr(recipe,'_numeric_cases',lambda:(cases,derivatives))
    elif fault=='timing':
        original=recipe._benchmark
        def too_slow():
            result=original();result.update(timing_passed=False,total_duration_seconds=121.)
            return result
        monkeypatch.setattr(recipe,'_benchmark',too_slow)
    out=workspace/'local/result'
    report=recipe.qualify_prf(out,base=workspace)
    assert report['execution_complete'] is True and report['status']=='complete'
    assert report['qualification_passed'] is (fault is None)
    assert report['exit_code']==(0 if fault is None else 2)
    assert report['all_sources_unchanged'] is True
    assert report['all_generated_products_invalidated'] is False
    assert report['fits_files_opened']==0 and report['stellar_fit_run'] is False
    assert len(report['cases'])==32 and len(report['derivatives'])==320
    assert (out/'qualification.json').is_file()
    assert set(report['products'])=={'cases.csv','derivatives.csv','benchmark.csv','qualification.png'}


@pytest.mark.parametrize('product',['csv','figure'])
def test_failed_product_write_keeps_partial_report(recipe,workspace,monkeypatch,product):
    _fast_publication(recipe,monkeypatch)
    def unavailable(*args,**kwargs):
        raise OSError('Injected synthetic publication failure')
    monkeypatch.setattr(recipe,'_csv' if product=='csv' else '_figure',unavailable)
    report=recipe.qualify_prf(workspace/'local/result',base=workspace)
    assert report['execution_complete'] is False and report['status']=='partial'
    assert report['qualification_passed'] is False and report['exit_code']==2
    assert report['all_sources_unchanged'] is True
    assert report['all_generated_products_invalidated'] is False
    assert any('product_error:' in v for v in report['errors'])


def test_source_mutation_during_last_media_write_invalidates_all_products(recipe,workspace,monkeypatch):
    """FR : Doubler les profils de source, sans modifier un vrai fichier.
    EN: Simulate a late source change without touching actual code on disk.
    Reusing one profile object also checks that the initial seal is copied.
    """
    _fast_publication(recipe,monkeypatch)
    shared=recipe.source_profile(); name=next(iter(shared['sources']))
    initial_hash=shared['sources'][name]
    monkeypatch.setattr(recipe,'source_profile',lambda:shared)
    original=recipe._figure
    def changed(*args,**kwargs):
        original(*args,**kwargs)
        shared['sources'][name]='0'*64
    monkeypatch.setattr(recipe,'_figure',changed)
    report=recipe.qualify_prf(workspace/'local/result',base=workspace)
    assert report['source_integrity'][name]=='changed'
    assert report['source_profile']['sources'][name]==initial_hash
    assert report['all_sources_unchanged'] is False
    assert report['all_generated_products_invalidated'] is True
    assert report['execution_complete'] is False and report['qualification_passed'] is False
    assert report['exit_code']==2 and report['product_interpretation_warning']


def test_existing_output_and_external_destination_are_not_overwritten(recipe,workspace,monkeypatch):
    _fast_publication(recipe,monkeypatch)
    out=workspace/'local/result';out.mkdir()
    sentinel=out/'old.txt';sentinel.write_text('retained evidence',encoding='utf-8')
    with pytest.raises(ValueError):recipe.qualify_prf(out,base=workspace)
    assert sentinel.read_text(encoding='utf-8')=='retained evidence'
    with pytest.raises(ValueError):recipe.qualify_prf(workspace/'outside-local',base=workspace)
    assert not (workspace/'outside-local').exists()


@pytest.mark.parametrize('snapshot',[dict(disk_free_bytes=None,available_memory_bytes=12*GIB),
    dict(disk_free_bytes=20*GIB,available_memory_bytes=None),
    dict(disk_free_bytes=3*GIB,available_memory_bytes=12*GIB)])
def test_initial_unknown_or_insufficient_resources_prevent_output(recipe,workspace,monkeypatch,snapshot):
    monkeypatch.setattr(recipe,'resource_snapshot',lambda path:snapshot)
    def forbidden():raise AssertionError('Arithmetic preceded resource guard')
    monkeypatch.setattr(recipe,'_numeric_cases',forbidden)
    with pytest.raises(ValueError):recipe.qualify_prf(workspace/'local/result',base=workspace)
    assert not (workspace/'local/result').exists()


def test_midrun_resource_loss_keeps_partial_evidence(recipe,workspace,monkeypatch):
    _fast_publication(recipe,monkeypatch)
    count=0
    def snapshots(path):
        nonlocal count
        count+=1
        return dict(disk_free_bytes=20*GIB,available_memory_bytes=12*GIB if count==1 else None)
    monkeypatch.setattr(recipe,'resource_snapshot',snapshots)
    report=recipe.qualify_prf(workspace/'local/result',base=workspace)
    assert report['execution_complete'] is False and report['exit_code']==2
    assert len(report['cases'])==32
    assert report['benchmark'] is None
    assert any('calculation_error' in v for v in report['errors'])


def test_unreadable_final_source_profile_invalidates_every_product(recipe,workspace,monkeypatch):
    _fast_publication(recipe,monkeypatch)
    initial=recipe.source_profile(); calls=0
    def unavailable():
        nonlocal calls
        calls+=1
        if calls>1:raise OSError('Injected final source-read error')
        return initial
    monkeypatch.setattr(recipe,'source_profile',unavailable)
    report=recipe.qualify_prf(workspace/'local/result',base=workspace)
    assert report['all_sources_unchanged'] is False
    assert report['all_generated_products_invalidated'] is True
    assert report['qualification_passed'] is False and report['exit_code']==2


def test_wrong_library_version_stops_before_any_output(recipe,workspace,monkeypatch):
    monkeypatch.setattr(recipe.prf.photutils,'__version__','3.1.0')
    def forbidden():raise AssertionError('Calculated with an unqualified library version')
    monkeypatch.setattr(recipe,'_numeric_cases',forbidden)
    with pytest.raises(ValueError):recipe.qualify_prf(workspace/'local/result',base=workspace)
    assert not (workspace/'local/result').exists()


def test_incomplete_derivative_ledger_cannot_report_success(recipe,workspace,monkeypatch):
    _fast_publication(recipe,monkeypatch)
    cases,derivatives=_successful_rows(recipe)
    monkeypatch.setattr(recipe,'_numeric_cases',lambda:(cases,derivatives[:-1]))
    report=recipe.qualify_prf(workspace/'local/result',base=workspace)
    assert report['execution_complete'] is False
    assert report['numerical_passed'] is False
    assert report['qualification_passed'] is False and report['exit_code']==2
