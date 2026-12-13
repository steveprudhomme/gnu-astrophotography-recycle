# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Cas ouverts et réponses analytiques ; aucun résultat réservé utilisé.
EN: Open analytic fixtures only; no reserved answers inform these software tests.
"""
import importlib.util
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

ROOT=Path(__file__).resolve().parents[1]


@pytest.fixture
def model():
    spec=importlib.util.spec_from_file_location('_test_guided_stellar_prf',ROOT/'examples/guided_stellar_prf.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def analytic_image(*,flux=250000.,centre=(60.2,59.7),noise=0.):
    """FR : Produit erf indépendant, avec réponses et fonds Bayer connus.
    EN: Independent erf product with known Bayer responses and backgrounds.
    No production model or reserved generator is called for these open pixels.
    """
    y,x=np.indices((120,121));q=(y%2)*2+x%2
    def axis(values,origin,sigma):
        return np.fromiter((.5*(math.erf((v+.5-origin)/(sigma*math.sqrt(2)))-math.erf((v-.5-origin)/(sigma*math.sqrt(2)))) for v in values.ravel()),float).reshape(values.shape)
    kernel=axis(x,centre[0],1.7)*axis(y,centre[1],2.1)
    image=np.array([6000.,9000.,13000.,10000.])[q]+.3*(x-60)-.2*(y-60)
    image+=flux*kernel*np.array([1.,.8,1.2,.9])[q]
    if noise:image+=np.random.default_rng(41121).normal(size=image.shape)*noise
    return image


def test_open_erf_source_recovers_nine_cases_and_full_parameter_counts(model):
    image=analytic_image(noise=2.);original=image.copy()
    result=model.fit_star(image,dict(x=59.8,y=60.1))
    assert result['accepted'] is True,result
    np.testing.assert_allclose(result['centre_native_pixels'],[60.2,59.7],rtol=0,atol=.02)
    assert [r['full_parameter_count'] for r in result['cases']]==[15,15,15,15,13,6,6,6,6]
    assert all(r['full_jacobian_rank']==r['full_parameter_count'] for r in result['cases'])
    assert all(r['residual_calls']<=4000 and r['nonlinear_nfev']<=300 for r in result['cases'])
    assert all(r['weighted_rss_per_dof']<=5 for r in result['cases'])
    assert all(r['centre_max_standard_error_pixels']<=.5 for r in result['cases'])
    assert result['stellar_identity_confirmed'] is False
    np.testing.assert_array_equal(image,original)


def test_open_saturated_source_is_masked_without_changing_input(model):
    image=np.minimum(analytic_image(flux=8000000.,noise=2.),65535.);original=image.copy()
    result=model.fit_star(image,dict(x=60.,y=60.))
    assert result['accepted'] is True,result
    np.testing.assert_allclose(result['centre_native_pixels'],[60.2,59.7],rtol=0,atol=.05)
    assert sum(result['cases'][3]['valid_pixel_count_by_parity'].values())<sum(result['cases'][0]['valid_pixel_count_by_parity'].values())
    np.testing.assert_array_equal(image,original)


def test_complete_covariance_preserves_small_columns_and_inflation(model):
    rng=np.random.default_rng(5523);q,_=np.linalg.qr(rng.normal(size=(70,15)))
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
    coords=[[30.,40.],[160.,50.],[70.,180.],[10.,210.],[210.,140.]]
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
