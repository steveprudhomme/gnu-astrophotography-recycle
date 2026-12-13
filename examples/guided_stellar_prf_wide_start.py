# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Centres stellaires conditionnels, guides scellés et neuf sensibilités.
EN: Conditional guided stellar centres with nine predeclared sensitivity cases.
No detection, peak search, identity matching or comet measurement is performed.
The four native parity responses are nuisance parameters, not calibrated fluxes.
FR : Copie explicite S2D-3 ; seul le depart sigma au guide devient 3,5 pixels.
EN: Explicit S2D-3 copy; only guide-start sigma changes to 3.5 native pixels.
"""
import hashlib
import importlib.util
import math
from pathlib import Path
import sys

import numpy as np
from scipy.ndimage import binary_dilation
from scipy.optimize import least_squares, lsq_linear

ROOT = Path(__file__).resolve().parents[1]
PRF_PATH = ROOT/'examples/pixel_integrated_prf.py'
PRF_SHA256 = '10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a'
if hashlib.sha256(PRF_PATH.read_bytes()).hexdigest() != PRF_SHA256:
    raise ValueError('Adaptateur PRF différent. / Frozen PRF adapter differs.')
_spec = importlib.util.spec_from_file_location('_gar_wide_start_prf_adapter',PRF_PATH)
prf = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(prf)
sys.path.insert(0,str(ROOT/'src'))
from gar.registration import rigid_fit

PARITIES = ((0,0),(0,1),(1,0),(1,1))
VARIANTS = ('primary','radius_10','radius_14','dilated_mask','constant_background',
            'parity_00','parity_01','parity_10','parity_11')
PROFILE_ID = 'guided_stellar_prf_wide_start_v1'
PARAMETERS = dict(profile_id=PROFILE_ID,window_side=49,background_annulus=[16,24],saturation_adu=65000,
    background_minimum_per_parity=100,fit_minimum_per_parity=25,
    background_noise='max(1 ADU,1.4826*unscaled_MAD)',weights_fixed_across_variants=True,
    centre_offset_bounds_pixels=[-6.,6.],sigma_bounds_pixels=[.5,4.],rho_bounds=[-.8,.8],
    initial_sigma_pixels=3.5,initial_rho=0.,variants=list(VARIANTS),primary_radius_pixels=12,
    linear_method='bvls',linear_solver='exact',linear_tolerance=1e-10,linear_maximum_iterations=100,
    nonlinear_method='trf',nonlinear_jacobian='3-point',nonlinear_diff_step=1e-4,
    nonlinear_tolerance=1e-8,nonlinear_maximum_nfev=300,residual_maximum_calls=4000,
    maximum_normalised_condition=1e8,minimum_peak_over_noise_per_parity=5.,
    maximum_weighted_rss_per_dof=5.,maximum_centre_standard_error_pixels=.5,
    maximum_sensitivity_distance_pixels=.5,minimum_triangle_height_pixels=20.,
    maximum_training_rms_pixels=1.5,maximum_control_residual_pixels=1.5,
    full_jacobian_step=1e-4,covariance_inflation='max(1,weighted_RSS/dof)',
    mathematical_acceptance_only=True,parity_order_yx=[list(p) for p in PARITIES])


def _position(position):
    if (not isinstance(position,dict) or set(position)!={'x','y'} or
        any(type(v) not in (int,float) or not math.isfinite(v) for v in position.values())):
        raise ValueError('Guide natif fini requis. / Finite native guide required.')
    return np.array([position['x'],position['y']],dtype=float)


def _cutout(image,guide):
    """FR : Conserver les coordonnées globales et les pixels manquants.
    EN: Keep global coordinates/parities; missing support is not zero-valued data.
    """
    raw=np.asarray(image)
    if raw.ndim!=2 or raw.dtype.kind not in 'ifu':
        raise ValueError('Image numérique 2D requise. / Numeric 2D image required.')
    if raw.size*8>256*1024**2:
        raise ValueError('Budget de pixels dépassé. / Pixel budget exceeded.')
    if np.any(guide < -49) or guide[0]>raw.shape[1]+49 or guide[1]>raw.shape[0]+49:
        raise ValueError('Guide hors borne native. / Guide exceeds native coordinate bounds.')
    centre=np.floor(guide+.5).astype(int)
    xx,yy=np.meshgrid(np.arange(centre[0]-24,centre[0]+25),np.arange(centre[1]-24,centre[1]+25))
    present=(xx>=0)&(xx<raw.shape[1])&(yy>=0)&(yy<raw.shape[0])
    values=np.full((49,49),np.nan,dtype=float)
    values[present]=raw[yy[present],xx[present]]
    parity=2*(yy%2)+(xx%2)
    invalid=~np.isfinite(values)|(values>=65000)
    return values,xx.astype(float),yy.astype(float),parity,invalid,bool(present.all())


def _background(values,xx,yy,parity,invalid,guide):
    radius2=(xx-guide[0])**2+(yy-guide[1])**2
    annulus=(radius2>=16**2)&(radius2<=24**2)&~invalid
    result=[]
    for p in range(4):
        data=values[annulus&(parity==p)]
        if len(data)<100:
            raise ValueError('insufficient_background_parity_'+str(p))
        median=float(np.median(data)); mad=float(np.median(np.abs(data-median)))
        result.append(dict(y_mod2=p//2,x_mod2=p%2,count=len(data),median_adu=median,
            mad_adu=mad,noise_proxy_adu=max(1.,1.4826*mad)))
    return result


def _full_covariance(jacobian,rss,dof):
    """FR : SVD des colonnes normalisées, puis remise aux unités natives.
    EN: Use the complete Jacobian, not the five-column profiled residual Jacobian.
    Inflation is conditional on fixed background proxies, not calibrated chi-square.
    """
    norms=np.linalg.norm(jacobian,axis=0)
    if np.any(~np.isfinite(norms)) or np.any(norms<=0):
        return None,0,None
    _,singular,right=np.linalg.svd(jacobian/norms,full_matrices=False)
    threshold=np.finfo(float).eps*max(jacobian.shape)*singular[0]
    rank=int(np.count_nonzero(singular>threshold))
    condition=float(singular[0]/singular[-1]) if singular[-1]>0 else None
    if rank!=jacobian.shape[1] or condition is None or condition>1e8 or dof<=0:
        return None,rank,condition
    covariance=(right.T/np.square(singular))@right
    covariance=covariance/np.outer(norms,norms)*max(1.,rss/dof)
    if not np.isfinite(covariance).all() or np.any(np.diag(covariance)<=0):
        return None,rank,condition
    # FR : Vérifier la positivité sans mélanger flux ADU et petits écarts pixels.
    # EN: Test positivity after unit normalization; mixed raw units lose precision.
    deviations=np.sqrt(np.diag(covariance))
    if np.linalg.eigvalsh(covariance/np.outer(deviations,deviations)).min()<=0:
        return None,rank,condition
    return covariance,rank,condition


def _fit_case(values,xx,yy,parity,invalid,guide,background,*,name,radius=12,
              constant=False,single_parity=None,primary=None):
    """FR : Projection variable bornée ; une seule initialisation autorisée.
    EN: Bound nonlinear shape/centre, solve nonnegative parity responses exactly
    at every residual call, and retain every numerical/model-quality refusal.
    """
    result=dict(case_id=name,status='refused',accepted=False,refusal_reasons=[],
        centre_native_pixels=None,formal_centre_covariance_pixels2=None,
        centre_max_standard_error_pixels=None,nonlinear_nfev=None,residual_calls=0,
        conditional_covariance=True,shape_fixed_to_primary=single_parity is not None)
    try:
        selected=((xx-guide[0])**2+(yy-guide[1])**2<=radius*radius)&~invalid
        phases=[single_parity] if single_parity is not None else list(range(4))
        if single_parity is not None:selected &= parity==single_parity
        counts={str(p):int(np.count_nonzero(selected&(parity==p))) for p in phases}
        result['valid_pixel_count_by_parity']=counts
        if any(n<25 for n in counts.values()):raise ValueError('insufficient_fit_pixels_per_parity')
        x,y,data,ids=xx[selected],yy[selected],values[selected],parity[selected]
        noise=np.array([r['noise_proxy_adu'] for r in background])[ids]
        baseline=np.array([r['median_adu'] for r in background])[ids]
        response_columns=len(phases); slope_count=0 if constant else 2
        nonlinear_count=2 if single_parity is not None else 5
        parameter_count=nonlinear_count+2*response_columns+slope_count
        dof=len(data)-parameter_count
        if dof<=0:raise ValueError('nonpositive_degrees_of_freedom')
        lower=np.array([-6.,-6.,math.log(.5),math.log(.5),-.8])[:nonlinear_count]
        upper=np.array([6.,6.,math.log(4.),math.log(4.),.8])[:nonlinear_count]
        initial=np.array([0.,0.,math.log(3.5),math.log(3.5),0.])[:nonlinear_count]
        if single_parity is not None:
            initial=np.asarray(primary['centre_native_pixels'])-guide
        def shape(theta):
            if single_parity is not None:return primary['shape']
            return dict(sigma_x=math.exp(theta[2]),sigma_y=math.exp(theta[3]),rho=float(theta[4]))
        def kernel(theta):
            return prf.evaluate_prf(x,y,flux=1.,x_0=guide[0]+theta[0],y_0=guide[1]+theta[1],**shape(theta))
        def design(light):
            columns=[light*(ids==p) for p in phases]+[(ids==p).astype(float) for p in phases]
            if not constant:columns += [x-guide[0],y-guide[1]]
            return np.column_stack(columns)
        latest={}; calls=0
        def residual(theta):
            nonlocal calls
            if calls>=4000:raise ValueError('residual_call_budget_exceeded')
            calls+=1;result['residual_calls']=calls
            light=kernel(theta); matrix=design(light)/noise[:,None]
            norms=np.linalg.norm(matrix,axis=0)
            if np.any(norms<=0) or not np.isfinite(norms).all():raise ValueError('zero_linear_column')
            lb=np.r_[np.zeros(response_columns),np.full(matrix.shape[1]-response_columns,-np.inf)]
            solution=lsq_linear(matrix/norms,(data-baseline)/noise,bounds=(lb,np.inf),
                method='bvls',lsq_solver='exact',tol=1e-10,max_iter=100)
            if not solution.success:raise ValueError('inner_linear_nonconvergence')
            coefficients=solution.x/norms
            resid=(design(light)@coefficients+baseline-data)/noise
            latest.update(theta=np.array(theta),light=light,coefficients=coefficients,
                residual=resid,linear_active=np.asarray(solution.active_mask).tolist())
            return resid
        fit=least_squares(residual,initial,bounds=(lower,upper),method='trf',jac='3-point',
            diff_step=1e-4,x_scale='jac',loss='linear',ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
        residual(fit.x)
        coefficients=latest['coefficients']; light=latest['light']; rss=float(latest['residual']@latest['residual'])
        # FR : Dériver le modèle complet en tenant ses coefficients fixes.
        # EN: Hold linear coefficients fixed when constructing the full Jacobian.
        amp=np.zeros(len(data))
        for index,p in enumerate(phases):amp[ids==p]=coefficients[index]
        derivatives=prf.centered_derivatives(x,y,step=1e-4,flux=1.,
            x_0=guide[0]+fit.x[0],y_0=guide[1]+fit.x[1],**shape(fit.x))
        names=('x_0','y_0') if single_parity is not None else prf.DERIVATIVE_PARAMETERS
        jac=np.column_stack([amp*derivatives[key] for key in names]+[design(light)[:,i]
            for i in range(len(coefficients))])/noise[:,None]
        covariance,rank,condition=_full_covariance(jac,rss,dof)
        centre_cov=None if covariance is None else covariance[:2,:2]
        error=None if centre_cov is None else float(np.sqrt(np.linalg.eigvalsh(centre_cov).max()))
        peaks={str(p):float(coefficients[i]*np.max(light[ids==p])/background[p]['noise_proxy_adu'])
               for i,p in enumerate(phases)}
        result.update(centre_native_pixels=(guide+fit.x[:2]).tolist(),shape=shape(fit.x),
            response_by_parity={str(p):float(coefficients[i]) for i,p in enumerate(phases)},
            coefficients=coefficients.tolist(),linear_active_bounds=latest['linear_active'],
            nonlinear_active_bounds=np.asarray(fit.active_mask).tolist(),nonlinear_nfev=int(fit.nfev),
            nonlinear_success=bool(fit.success),weighted_rss=rss,degrees_of_freedom=dof,
            weighted_rss_per_dof=rss/dof,full_parameter_count=parameter_count,
            full_jacobian_rank=rank,normalised_jacobian_condition=condition,
            formal_parameter_covariance=None if covariance is None else covariance.tolist(),
            formal_centre_covariance_pixels2=None if centre_cov is None else centre_cov.tolist(),
            centre_max_standard_error_pixels=error,peak_over_noise_by_parity=peaks,
            residual_rms_adu=float(np.sqrt(np.mean((latest['residual']*noise)**2))))
        reasons=result['refusal_reasons']
        if not fit.success:reasons.append('outer_nonconvergence')
        if np.any(fit.active_mask):reasons.append('nonlinear_active_bound')
        if any(v<=0 for v in coefficients[:response_columns]) or any(latest['linear_active'][:response_columns]):
            reasons.append('zero_or_bounded_response')
        if rank!=parameter_count:reasons.append('insufficient_full_jacobian_rank')
        if condition is None or condition>1e8:reasons.append('ill_conditioned_full_jacobian')
        if covariance is None or error is None:reasons.append('invalid_conditional_covariance')
        elif error>.5:reasons.append('centre_uncertainty_exceeded')
        if any(v<5 for v in peaks.values()):reasons.append('weak_valid_pixel_peak_in_parity')
        if rss/dof>5:reasons.append('weighted_residual_proxy_exceeded')
        result['accepted']=not reasons;result['status']='accepted' if not reasons else 'refused'
    except (ValueError,RuntimeError,FloatingPointError,OverflowError,np.linalg.LinAlgError) as exc:
        result['refusal_reasons'].append(str(exc))
    return result


def fit_star(image,position):
    """FR : Neuf cas obligatoires ; un primaire refusé n'est jamais remplacé.
    EN: Fit one predeclared guide. A refused primary blocks all eight sensitivity
    cases. Accepted centres remain conditional on model, proxies and fixed guides.
    """
    guide=_position(position);values,xx,yy,parity,invalid,complete=_cutout(image,guide)
    output=dict(status='refused',accepted=False,guide=dict(position),cases=[],
        centre_native_pixels=None,formal_centre_covariance_pixels2=None,
        centre_max_standard_error_pixels=None,background_proxy_by_parity=[],
        refusal_reasons=[],stellar_identity_confirmed=False,physical_model_validated=False)
    try:
        if not complete:raise ValueError('incomplete_native_window')
        background=_background(values,xx,yy,parity,invalid,guide)
        output['background_proxy_by_parity']=background
        primary=_fit_case(values,xx,yy,parity,invalid,guide,background,name='primary')
    except (ValueError,RuntimeError,FloatingPointError) as exc:
        primary=dict(case_id='primary',status='refused',accepted=False,refusal_reasons=[str(exc)],
            centre_native_pixels=None,formal_centre_covariance_pixels2=None,centre_max_standard_error_pixels=None)
    output['cases'].append(primary)
    for key in ('centre_native_pixels','formal_centre_covariance_pixels2','centre_max_standard_error_pixels'):
        output[key]=primary[key]
    if not primary['accepted']:
        output['refusal_reasons']=['primary_refused']
        output['cases'].extend(dict(case_id=name,status='not_run_primary_refused',accepted=False,
            refusal_reasons=['primary_refused']) for name in VARIANTS[1:])
        return output
    variants=[dict(name='radius_10',radius=10),dict(name='radius_14',radius=14),
        dict(name='dilated_mask'),dict(name='constant_background',constant=True)]
    variants += [dict(name='parity_'+str(p//2)+str(p%2),single_parity=p,primary=primary) for p in range(4)]
    for configuration in variants:
        mask=binary_dilation(invalid,structure=np.ones((3,3),dtype=bool),iterations=1) if configuration['name']=='dilated_mask' else invalid
        result=_fit_case(values,xx,yy,parity,mask,guide,background,**configuration)
        centre=result.get('centre_native_pixels')
        distance=None if centre is None else float(np.linalg.norm(np.asarray(centre)-primary['centre_native_pixels']))
        result['distance_from_primary_pixels']=distance
        if distance is None or distance>.5:
            result['refusal_reasons'].append('sensitivity_distance_exceeded_or_unavailable')
            result.update(accepted=False,status='refused')
        output['cases'].append(result)
    output['accepted']=all(row['accepted'] for row in output['cases'])
    output['status']='accepted' if output['accepted'] else 'refused'
    output['refusal_reasons']=[] if output['accepted'] else ['one_or_more_sensitivities_refused']
    return output


def _geometry(points):
    p=np.asarray(points,dtype=float)
    longest=max(np.linalg.norm(p[a]-p[b]) for a,b in ((0,1),(1,2),(2,0)))
    cross=float(np.linalg.det(np.column_stack([p[1]-p[0],p[2]-p[0]])))
    return abs(cross)/longest if longest>0 else 0.


def fit_stellar_registration(stars,reference_stars,*,training_labels,control_labels,is_reference=False):
    """FR : Recalage historique sur trois F, contrôles exclus et référence fixe.
    EN: Use unchanged rigid_fit only on F. E0 is identity by definition, not an
    independent control. No comet centre, motion, slope or celestial position.
    """
    labels=[*training_labels,*control_labels]
    if (len(training_labels)!=3 or len(control_labels)!=2 or len(set(labels))!=5
        or any(not isinstance(s,str) or not s for s in labels)):
        raise ValueError('Trois F et deux C distincts requis. / Three distinct F and two C required.')
    result=dict(accepted=False,status='unavailable',refusal_reasons=[],R=None,T=None,
        training_rms_pixels=None,controls=[],independent_control_test_performed=False,
        reference_identity_by_definition=bool(is_reference),identities_confirmed=False,
        formal_registration_covariance_available=False,motion_validated=False)
    if any(label not in reference_stars or reference_stars[label].get('accepted') is not True for label in labels):
        result['refusal_reasons']=['reference_stellar_profiles_not_accepted'];return result
    if any(label not in stars or stars[label].get('accepted') is not True for label in labels):
        result['refusal_reasons']=['current_stellar_profiles_not_accepted'];return result
    def coords(source,names):
        a=np.asarray([source[s]['centre_native_pixels'] for s in names],dtype=float)
        if a.shape!=(len(names),2) or not np.isfinite(a).all():raise ValueError('Invalid accepted centres')
        return a
    current=coords(stars,training_labels);reference=coords(reference_stars,training_labels)
    heights=[_geometry(current),_geometry(reference)];result['triangle_minimum_heights_pixels']=heights
    if min(heights)<20:result['refusal_reasons']=['insufficient_training_triangle_height'];return result
    rotation,translation=(np.eye(2),np.zeros(2)) if is_reference else rigid_fit(current,reference)
    residual=np.linalg.norm(current@rotation.T+translation-reference,axis=1)
    rms=float(np.sqrt(np.mean(residual**2)))
    result.update(R=rotation.tolist(),T=translation.tolist(),training_rms_pixels=rms,
        independent_control_test_performed=not is_reference)
    for label in control_labels:
        point=coords(stars,[label])[0];target=coords(reference_stars,[label])[0]
        displacement=rotation@point+translation-target
        bary=np.linalg.solve(np.vstack([reference.T,np.ones(3)]),np.r_[target,1.])
        result['controls'].append(dict(label=label,residual_vector_pixels=displacement.tolist(),
            residual_pixels=float(np.linalg.norm(displacement)),extrapolated=bool(np.any(bary<0)),
            reference_triangle_barycentric=bary.tolist(),independent_test=not is_reference))
    if rms>1.5:result['refusal_reasons'].append('training_rms_exceeded')
    if any(c['residual_pixels']>1.5 for c in result['controls']):result['refusal_reasons'].append('control_residual_exceeded')
    result['accepted']=not result['refusal_reasons'];result['status']='accepted' if result['accepted'] else 'refused'
    return result


def register_epoch(current_profiles,reference_profiles,training_labels,control_labels,*,is_reference=False):
    """FR : Alias lisible du même recalage. EN: Readable alias of the same fit."""
    return fit_stellar_registration(current_profiles,reference_profiles,training_labels=training_labels,
        control_labels=control_labels,is_reference=is_reference)
