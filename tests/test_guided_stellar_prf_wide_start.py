# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Nouveaux cas ouverts erf, sans ancien tableau ou réponse réservée.
EN: New erf fixtures use open seed2026121311. No old reserved array or answer
informs these tests. The historical profile is not required to fail.
"""
import importlib.util
import ast
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

ROOT=Path(__file__).resolve().parents[1]


@pytest.fixture
def model():
    spec=importlib.util.spec_from_file_location('_test_guided_stellar_prf_wide_start',ROOT/'examples/guided_stellar_prf_wide_start.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def analytic_image(*,flux=250000.,centre=(62.19,64.67),noise=0.,widths=(2.4,2.2)):
    """FR : Produit erf indépendant, avec réponses et fonds Bayer connus.
    EN: Independent erf product with known Bayer responses and backgrounds.
    No production model or reserved generator is called for these open pixels.
    """
    y,x=np.indices((128,129));q=(y%2)*2+x%2
    def axis(values,origin,sigma):
        return np.fromiter((.5*(math.erf((v+.5-origin)/(sigma*math.sqrt(2)))-math.erf((v-.5-origin)/(sigma*math.sqrt(2)))) for v in values.ravel()),float).reshape(values.shape)
    kernel=axis(x,centre[0],widths[0])*axis(y,centre[1],widths[1])
    image=np.array([6500.,11500.,17000.,8500.])[q]+.25*(x-64)-.15*(y-64)
    image+=flux*kernel*np.array([.9,1.1,.8,1.2])[q]
    if noise:image+=np.random.default_rng(2026121311).normal(size=image.shape)*noise
    return image


def test_open_erf_source_recovers_nine_cases_and_full_parameter_counts(model,monkeypatch):
    starts=[];original_solver=model.least_squares
    def solver(residual,initial,**kwargs):
        starts.append(np.array(initial));return original_solver(residual,initial,**kwargs)
    monkeypatch.setattr(model,'least_squares',solver)
    image=analytic_image(noise=2.);original=image.copy()
    result=model.fit_star(image,dict(x=61.8,y=65.1))
    assert result['accepted'] is True,result
    np.testing.assert_allclose(result['centre_native_pixels'],[62.19,64.67],rtol=0,atol=.02)
    assert [r['full_parameter_count'] for r in result['cases']]==[15,15,15,15,13,6,6,6,6]
    assert all(r['full_jacobian_rank']==r['full_parameter_count'] for r in result['cases'])
    assert all(r['residual_calls']<=4000 and r['nonlinear_nfev']<=300 for r in result['cases'])
    assert all(r['weighted_rss_per_dof']<=5 for r in result['cases'])
    assert all(r['centre_max_standard_error_pixels']<=.5 for r in result['cases'])
    assert result['stellar_identity_confirmed'] is False
    assert model.PARAMETERS['profile_id']=='guided_stellar_prf_wide_start_v1'
    assert model.PARAMETERS['initial_sigma_pixels']==3.5
    for initial in starts[:5]:np.testing.assert_array_equal(initial,[0.,0.,math.log(3.5),math.log(3.5),0.])
    np.testing.assert_array_equal(image,original)


def test_only_declared_parameter_changes_from_historical_source(model):
    """FR : Lire seulement les AST sources, sans appeler l'ancien profil.
    EN: Compare source AST metadata without importing/fitting the old profile.
    """
    def keywords(path):
        tree=ast.parse(path.read_text(encoding='utf-8'))
        call=next(node.value for node in tree.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='PARAMETERS' for t in node.targets))
        return {item.arg:ast.dump(item.value) for item in call.keywords if item.arg not in ('initial_sigma_pixels','profile_id')}
    assert keywords(ROOT/'examples/guided_stellar_prf.py')==keywords(ROOT/'examples/guided_stellar_prf_wide_start.py')


@pytest.mark.parametrize('widths',[(1.2,1.3),(2.4,2.2),(1.2,2.8),(2.8,1.2)])
@pytest.mark.parametrize('corner',[(-4.,-4.),(-4.,4.),(4.,-4.),(4.,4.)])
@pytest.mark.parametrize('phase',[(.19,.67),(.43,.29),(.77,.83),(.06,.38)])
def test_new_open_erf_grid_checks_all_nine_sensitivities(model,widths,corner,phase):
    """FR : Soixante-quatre cas prédéfinis ; aucun résultat ancien choisi.
    EN: Cross four widths, four guide corners and four new phases before fits.
    These open cases test the new hypothesis; no outcome of the old fit is used.
    """
    centre=(62.+phase[0],64.+phase[1]);rng=np.random.default_rng(2026121311)
    y,x=np.indices((128,129));q=(y%2)*2+x%2
    def integrated(axis,origin,sigma):
        return np.fromiter((.5*(math.erf((v+.5-origin)/(sigma*math.sqrt(2)))-math.erf((v-.5-origin)/(sigma*math.sqrt(2)))) for v in axis.ravel()),float).reshape(axis.shape)
    kernel=integrated(x,centre[0],widths[0])*integrated(y,centre[1],widths[1])
    backgrounds=rng.uniform(5000,33000,4);responses=rng.uniform(.75,1.25,4);noise=rng.uniform(150,450,4)
    flux=20000.*2*math.pi*widths[0]*widths[1]
    image=backgrounds[q]+.3*(x-64)-.2*(y-64)+flux*kernel*responses[q]+rng.normal(size=x.shape)*noise[q]
    assert image.max()<65000
    result=model.fit_star(image,dict(x=centre[0]+corner[0],y=centre[1]+corner[1]))
    assert result['accepted'] is True,result
    assert math.dist(result['centre_native_pixels'],centre)<=.5
    assert len(result['cases'])==9 and all(c['accepted'] for c in result['cases'])


def test_open_saturated_source_is_masked_without_changing_input(model):
    image=np.minimum(analytic_image(flux=8000000.,noise=2.),65535.);original=image.copy()
    result=model.fit_star(image,dict(x=62.,y=65.))
    assert result['accepted'] is True,result
    np.testing.assert_allclose(result['centre_native_pixels'],[62.19,64.67],rtol=0,atol=.05)
    assert sum(result['cases'][3]['valid_pixel_count_by_parity'].values())<sum(result['cases'][0]['valid_pixel_count_by_parity'].values())
    np.testing.assert_array_equal(image,original)


def test_complete_covariance_preserves_small_columns_and_inflation(model):
    rng=np.random.default_rng(2026121311);q,_=np.linalg.qr(rng.normal(size=(70,15)))
    scales=np.geomspace(1e-6,1e6,15);jac=q*scales
    covariance,rank,condition=model._full_covariance(jac,110.,55)
    assert rank==15 and abs(condition-1)<1e-10
    expected=np.diag(2/scales**2)
    np.testing.assert_allclose(covariance,expected,rtol=1e-10,atol=5e-4)


def test_rank_failure_is_refused_instead_of_a_dropped_covariance_component(model):
    jac=np.column_stack([np.ones(50),np.ones(50)])
    covariance,rank,_=model._full_covariance(jac,1.,48)
    assert covariance is None and rank<2


def test_native_parities_rounding_and_combined_invalid_mask(model):
    image=np.arange(10000.).reshape(100,100);image[50,50]=65000;image[49,50]=np.nan
    values,x,y,q,invalid,complete=model._cutout(image,np.array([49.5,49.5]))
    assert complete and x[0,0]==26 and y[0,0]==26
    np.testing.assert_array_equal(q,(y.astype(int)%2)*2+x.astype(int)%2)
    assert invalid[(x==50)&(y==50)].item() and invalid[(x==50)&(y==49)].item()
    assert values[(x==50)&(y==50)].item()==65000


@pytest.mark.parametrize('kind',['edge','empty','nonfinite'])
def test_primary_refusal_retains_eight_not_run_variants(model,kind):
    image=np.ones((120,120))*10000.;guide=dict(x=60.,y=60.)
    if kind=='edge':guide=dict(x=2.,y=60.)
    if kind=='nonfinite':image[:]=np.nan
    result=model.fit_star(image,guide)
    assert result['accepted'] is False
    assert len(result['cases'])==9
    assert all(r['status']=='not_run_primary_refused' for r in result['cases'][1:])


@pytest.mark.parametrize('position',[dict(x=True,y=40.),dict(x=np.nan,y=40.),dict(x=30.,y=40.,extra=True),None])
def test_invalid_guides_are_not_silently_used(model,position):
    with pytest.raises(ValueError):model.fit_star(np.ones((100,100)),position)


def _stars(offset=(0.,0.)):
    coords=[[38.,42.],[170.,66.],[88.,190.],[15.,224.],[225.,146.]]
    return {label:dict(accepted=True,centre_native_pixels=(np.asarray(xy)+offset).tolist())
        for label,xy in zip(('F1','F2','F3','C1','C2'),coords)}


def test_registration_direction_and_reference_identity_are_distinct(model):
    ref=_stars();current=_stars((3.,-4.))
    result=model.fit_stellar_registration(current,ref,training_labels=['F1','F2','F3'],control_labels=['C1','C2'])
    assert result['accepted'] is True
    np.testing.assert_allclose(result['T'],[-3.,4.],atol=1e-10)
    assert result['independent_control_test_performed'] is True
    identity=model.fit_stellar_registration(ref,ref,training_labels=['F1','F2','F3'],control_labels=['C1','C2'],is_reference=True)
    assert identity['reference_identity_by_definition'] is True
    assert identity['independent_control_test_performed'] is False
    assert all(c['independent_test'] is False for c in identity['controls'])


def test_bad_control_cannot_refit_registration_and_bad_reference_blocks_all(model):
    ref=_stars();current=_stars((3.,-4.));current['C1']['centre_native_pixels'][0]+=8
    result=model.fit_stellar_registration(current,ref,training_labels=['F1','F2','F3'],control_labels=['C1','C2'])
    assert result['accepted'] is False and 'control_residual_exceeded' in result['refusal_reasons']
    np.testing.assert_allclose(result['T'],[-3.,4.],atol=1e-10)
    ref['C2']['accepted']=False
    blocked=model.fit_stellar_registration(_stars(),ref,training_labels=['F1','F2','F3'],control_labels=['C1','C2'])
    assert blocked['accepted'] is False and blocked['R'] is None
    assert blocked['refusal_reasons']==['reference_stellar_profiles_not_accepted']


def test_duplicate_roles_are_invalid(model):
    with pytest.raises(ValueError):model.fit_stellar_registration(_stars(),_stars(),training_labels=['F1','F2','F3'],control_labels=['F1','C2'])


def test_residual_budget_prevents_a_4001st_model_evaluation(model,monkeypatch):
    """FR : Doubler les solveurs pour éprouver la borne sans calcul lourd.
    EN: Double solvers to exercise the effective-call bound without expensive fits.
    """
    calls=0
    def light(x,y,**kwargs):
        nonlocal calls
        calls+=1
        return np.ones_like(x)
    monkeypatch.setattr(model.prf,'evaluate_prf',light)
    monkeypatch.setattr(model,'lsq_linear',lambda matrix,data,**kwargs:SimpleNamespace(
        success=True,x=np.ones(matrix.shape[1]),active_mask=np.zeros(matrix.shape[1])))
    def outer(residual,initial,**kwargs):
        for _ in range(4001):residual(initial)
        raise AssertionError('Residual budget failed to stop the4001st call')
    monkeypatch.setattr(model,'least_squares',outer)
    guide=np.array([50.,50.]);values,x,y,q,invalid,_=model._cutout(np.ones((100,100)),guide)
    background=[dict(noise_proxy_adu=1.,median_adu=1.) for _ in range(4)]
    case=model._fit_case(values,x,y,q,invalid,guide,background,name='unit-budget')
    assert case['accepted'] is False and calls==case['residual_calls']==4000
    assert 'residual_call_budget_exceeded' in case['refusal_reasons']
