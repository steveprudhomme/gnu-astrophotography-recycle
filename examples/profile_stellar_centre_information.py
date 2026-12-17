# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Profiler seize centres fictifs fixés, sans refaire leur ajustement libre.
EN: Profile sixteen fixed synthetic centres without repeating free-centre fits.

Four retained H14 images only; sixteen zero cells precede 384 other cells.
Only three nonlinear shape nuisances and four linear coefficients are fitted.
No truth, real image, FITS, registration, admission or global-minimum claim.
Prepare/compare use standard libraries; native calculations are zero/profile only.
"""
import argparse
from collections import Counter
import copy
import hashlib
import html
import importlib.util
import json
import math
from pathlib import Path, PureWindowsPath
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
H14_PATH = 'examples/probe_stellar_start_points.py'
H14_SHA = 'fba65a85d7f59454a797abe41654e0ed7771c1744090851cb0d44403487926e7'
IMAGE_IDS = ('c0-r0','c0-noiseless','c7-r0','c7-noiseless')
GRID = (-.5,-.25,0.,.25,.5)
NONZERO = tuple((x,y) for x in GRID for y in GRID if (x,y) != (0.,0.))
TOLERANCE = 1e-6
_H14 = None


def _h14():
    """FR : Charger les octets H14 épinglés, sans moteur numérique anticipé.
    EN: Load pinned H14 bytes without an early numerical-engine import.
    D11 helpers enforce local paths and reject duplicate/nonfinite JSON values.
    """
    global _H14
    if _H14 is None:
        path = ROOT / H14_PATH
        for ancestor in (path,*path.parents):
            if ancestor.is_symlink() or getattr(ancestor,'is_junction',lambda:False)():
                raise ValueError('Source liée refusée. / Linked source refused.')
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != H14_SHA:
            raise ValueError('Source H14 différente. / Frozen H14 source differs.')
        spec = importlib.util.spec_from_file_location('_gar_information_h14',path)
        module = importlib.util.module_from_spec(spec)
        exec(compile(raw,str(path),'exec'),module.__dict__)
        _H14 = module
    return _H14


def _profile():
    h14 = _h14()
    parent = h14._parent()
    if parent._sha(ROOT/H14_PATH) != H14_SHA:
        raise ValueError('H14 modifié. / H14 changed.')
    return dict(schema='gar-centre-information-source-profile-1',h14_profile=h14._profile(),
                h14_sha256=H14_SHA,tool_sha256=parent._sha(Path(__file__)))


def _local(value, *, json_only=False):
    if not isinstance(value,str) or not value or '\\' in value:
        raise ValueError('Chemin local POSIX requis. / Relative local POSIX path required.')
    relative,windows = Path(value),PureWindowsPath(value)
    if (relative.is_absolute() or windows.drive or '..' in relative.parts
            or not relative.parts or relative.parts[0] != 'local'
            or (json_only and relative.suffix.lower() != '.json')):
        raise ValueError('Chemin local de type prévu requis. / Expected local path type required.')
    return _h14()._parent()._safe_local(_h14()._parent().BENCHMARK_BASE/relative)


def _relative_path(path):
    return _h14()._parent()._safe_local(path).relative_to(_h14()._parent().BENCHMARK_BASE).as_posix()


def _finite(value,name, *, positive=False,integer=False):
    if (type(value) not in ((int,) if integer else (int,float)) or not math.isfinite(value)
            or (positive and value <= 0)):
        raise ValueError('Nombre invalide / Invalid number: '+name)
    return value


def _gate(a,b):
    """FR : Identité à deux sens ; une amélioration excessive échoue aussi.
    EN: Two-sided reproduction; an excessive improvement also fails.
    """
    return _h14()._relative(_finite(a,'Q'),_finite(b,'Q')) <= TOLERANCE


def _covariance_form(block,delta):
    """FR : Résoudre le bloc 2×2 sans le modifier ou régulariser.
    EN: Solve the 2-by-2 block without modifying or regularising it.
    A Cholesky expression avoids forming an explicit matrix inverse.
    """
    if (not isinstance(block,list) or len(block) != 2
            or any(not isinstance(row,list) or len(row) != 2 for row in block)):
        return None,'missing_or_malformed_centre_covariance'
    if any(type(value) not in (int,float) or not math.isfinite(value) for row in block for value in row):
        return None,'invalid_centre_covariance_numbers'
    a,b,c,d = block[0][0],block[0][1],block[1][0],block[1][1]
    if not math.isclose(b,c,rel_tol=1e-9,abs_tol=1e-12) or a <= 0 or d <= 0:
        return None,'centre_covariance_not_positive_definite'
    l11 = math.sqrt(a)
    l21 = b/l11
    rest = d-l21*l21
    if not math.isfinite(rest) or rest <= 0:
        return None,'centre_covariance_not_positive_definite'
    z1 = delta[0]/l11
    z2 = (delta[1]-l21*z1)/math.sqrt(rest)
    value = z1*z1+z2*z2
    return (value,None) if math.isfinite(value) else (None,'quadratic_overflow')


def _quadratic(baseline,delta):
    """FR : Prédiction locale Gauss–Newton, jamais Hessienne exacte ou intervalle.
    EN: Local Gauss–Newton prediction, never an exact Hessian or interval.
    Use baseline N-9 degrees of freedom and the marginal centre covariance block.
    """
    prerequisites = {}
    count,rank = baseline.get('full_parameter_count'),baseline.get('full_jacobian_rank')
    prerequisites['rank'] = ('met' if type(count) is int and count == 9 and type(rank) is int and rank == 9
                              else 'unknown' if count is None or rank is None else 'not_met')
    condition = baseline.get('normalised_jacobian_condition')
    prerequisites['condition'] = ('unknown' if condition is None else 'met' if type(condition) in (int,float)
        and math.isfinite(condition) and 1 <= condition <= 1e8 else 'not_met')
    success = baseline.get('nonlinear_success')
    prerequisites['convergence'] = 'met' if success is True else 'unknown' if success is None else 'not_met'
    flags = []
    bounds_state = 'met'
    for name,size in (('linear_active_bounds',4),('nonlinear_active_bounds',5)):
        values = baseline.get(name)
        if values is None:
            if bounds_state == 'met':
                bounds_state = 'unknown'
        elif (not isinstance(values,list) or len(values) != size or any(type(v) not in (int,float)
              or not math.isfinite(v) or v not in (-1,0,1) for v in values)):
            bounds_state = 'not_met'
        else:
            flags.extend(values)
    if any(flags):
        bounds_state = 'not_met'
    prerequisites['bounds'] = bounds_state
    dof,Q0 = baseline.get('degrees_of_freedom'),baseline.get('weighted_rss')
    counts = baseline.get('valid_pixel_count_by_parity')
    count_values = list(counts.values()) if isinstance(counts,dict) and len(counts) == 1 else []
    valid_scale = (type(dof) is int and dof > 0 and type(Q0) in (int,float) and math.isfinite(Q0) and Q0 >= 0
                   and len(count_values) == 1 and type(count_values[0]) is int and count_values[0]-9 == dof)
    prerequisites['historical_scale'] = 'met' if valid_scale else 'unknown'
    form,reason = _covariance_form(baseline.get('formal_centre_covariance_pixels2'),delta)
    prerequisites['centre_covariance'] = 'met' if reason is None else 'unknown'
    inflation = max(1.,Q0/dof) if valid_scale else None
    available = all(value == 'met' for value in prerequisites.values())
    prediction = inflation*form if available else None
    if prediction is not None and not math.isfinite(prediction):
        available,reason,prediction = False,'quadratic_overflow',None
    return dict(available=available,reason=None if available else reason or 'baseline_prerequisites_not_met',
        I=inflation,historical_degrees_of_freedom=dof,
        predicted_delta_Q=prediction,prerequisites=prerequisites,
        exact_nonlinear_hessian=False,new_covariance_computed=False)


def _cell_quadratic(baseline,delta,guide):
    value = _quadratic(baseline,delta)
    offsets = [baseline['centre_native_pixels'][i]+delta[i]-guide[i] for i in range(2)]
    if any(abs(offset) > 6 for offset in offsets):
        value.update(available=False,reason='centre_outside_original_bounds',predicted_delta_Q=None,
                     regular_interpretation=False)
    else:
        value['regular_interpretation'] = value['available'] and not any(abs(offset) == 6 for offset in offsets)
        if any(abs(offset) == 6 for offset in offsets):
            value['caution'] = 'fixed_centre_on_original_bound'
    return value


def _validate_baseline(case):
    _h14()._validate_case(case)
    for name in ('weighted_rss','degrees_of_freedom'):
        value = _finite(case.get(name),name,positive=name == 'degrees_of_freedom',integer=name == 'degrees_of_freedom')
        if name == 'weighted_rss' and value < 0:
            raise ValueError('Q négatif. / Negative weighted RSS.')
    centre,shape,coefficients = case.get('centre_native_pixels'),case.get('shape'),case.get('coefficients')
    if not isinstance(centre,list) or len(centre) != 2 or not isinstance(shape,dict) or set(shape) != {'sigma_x','sigma_y','rho'}:
        raise ValueError('Centre ou forme absent. / Missing centre or shape.')
    for value in centre:
        _finite(value,'baseline centre')
    sx,sy,rho = (_finite(shape[key],key) for key in ('sigma_x','sigma_y','rho'))
    if not .5 <= sx <= 4 or not .5 <= sy <= 4 or not -.8 <= rho <= .8:
        raise ValueError('Forme historique hors bornes. / Historical shape outside bounds.')
    if not isinstance(coefficients,list) or len(coefficients) != 4:
        raise ValueError('Quatre coefficients requis. / Four coefficients required.')
    for value in coefficients:
        _finite(value,'baseline coefficient')
    if coefficients[0] < 0:
        raise ValueError('Réponse négative. / Negative response.')


def _selected_arrays(engine,context,baseline,group):
    """FR : Rayon et plan de fond restent attachés au guide historique.
    EN: Radius and background plane stay attached to the historical guide.
    """
    _validate_baseline(baseline)
    np = engine.np
    values,xx,yy,parity,invalid,guide,backgrounds = context
    selected = ((xx-guide[0])**2+(yy-guide[1])**2 <= 12**2) & ~invalid & (parity == group)
    count = int(np.count_nonzero(selected))
    recorded = baseline.get('valid_pixel_count_by_parity')
    if (not isinstance(recorded,dict) or set(recorded) != {str(group)}
            or type(recorded[str(group)]) is not int or recorded[str(group)] != count
            or count < 25 or count-9 != baseline['degrees_of_freedom']):
        raise ValueError('Échantillons ou nu historiques différents. / Historical samples or N-9 differ.')
    background = backgrounds[group]
    noise = _finite(background.get('noise_proxy_adu'),'noise proxy',positive=True)
    median = _finite(background.get('median_adu'),'background median')
    return xx[selected],yy[selected],values[selected],guide,noise,median,count


def _design(engine,x,y,guide,light):
    return engine.np.column_stack([light,engine.np.ones(len(x)),x-guide[0],y-guide[1]])


def _baseline_reconstruction(engine,context,baseline, *, group):
    """FR : Évaluer les coefficients conservés ; aucun ajustement supplémentaire.
    EN: Evaluate saved coefficients without an additional fit.
    """
    x,y,data,guide,noise,median,count = _selected_arrays(engine,context,baseline,group)
    light = engine.prf.evaluate_prf(x,y,flux=1.,x_0=baseline['centre_native_pixels'][0],
        y_0=baseline['centre_native_pixels'][1],**baseline['shape'])
    residual = (_design(engine,x,y,guide,light) @ engine.np.asarray(baseline['coefficients'])+median-data)/noise
    value = float(residual @ residual)
    _finite(value,'reconstructed objective')
    return value


def _fit_profile_cell(engine,context,baseline,delta, *, group):
    """FR : Fixer le centre ; libérer trois formes et quatre nuisances linéaires.
    EN: Fix the centre; free three shape and four linear nuisance parameters.
    Reinitialise from the original baseline every time, never a neighbouring cell.
    """
    if (not isinstance(delta,(list,tuple)) or len(delta) != 2
            or any(type(v) not in (int,float) or not math.isfinite(v) or v not in GRID for v in delta)):
        raise ValueError('Cellule non prévue. / Unregistered profile cell.')
    np = engine.np
    _validate_baseline(baseline)
    centre = [baseline['centre_native_pixels'][i]+delta[i] for i in range(2)]
    guide = context[5]
    shape = baseline['shape']
    initial = [math.log(shape['sigma_x']),math.log(shape['sigma_y']),float(shape['rho'])]
    row = dict(delta_pixels=list(delta),held_centre_native_pixels=centre,status='not_executable',reason=None,
        initial_nuisance=initial,baseline_coefficients=copy.deepcopy(baseline['coefficients']),
        Q_fixed_nuisance=None,Q_initial_projection=None,Q_final=None,delta_Q=None,
        final_coefficients=None,final_shape=None,nonlinear_success=None,nonlinear_active_bounds=None,
        linear_active_bounds=None,nonlinear_nfev=None,residual_calls=0,valid_pixel_count=None,
        historical_degrees_of_freedom=baseline['degrees_of_freedom'],nuisance_parameter_count=7,
        fixed_centre_parameter_count=2,centre_on_original_bound=any(abs(centre[i]-guide[i]) == 6 for i in range(2)),
        quadratic=_cell_quadratic(baseline,delta,guide),global_nuisance_minimum_verified=False)
    if any(abs(centre[i]-guide[i]) > 6 for i in range(2)):
        row['reason'] = 'centre_outside_original_bounds'
        return row
    x,y,data,guide,noise,median,count = _selected_arrays(engine,context,baseline,group)
    row['valid_pixel_count'] = count
    latest = {}
    def model_shape(theta):
        return dict(sigma_x=math.exp(theta[0]),sigma_y=math.exp(theta[1]),rho=float(theta[2]))
    def light_at(theta):
        return engine.prf.evaluate_prf(x,y,flux=1.,x_0=centre[0],y_0=centre[1],**model_shape(theta))
    def residual(theta):
        if row['residual_calls'] >= 4000:
            raise ValueError('residual_call_budget_exceeded')
        row['residual_calls'] += 1
        light = light_at(theta)
        design = _design(engine,x,y,guide,light)
        weighted = design/noise
        norms = np.linalg.norm(weighted,axis=0)
        if np.any(norms <= 0) or not np.isfinite(norms).all():
            raise ValueError('zero_linear_column')
        lower = np.r_[0.,np.full(3,-np.inf)]
        solution = engine.lsq_linear(weighted/norms,(data-median)/noise,bounds=(lower,np.inf),
            method='bvls',lsq_solver='exact',tol=1e-10,max_iter=100)
        if not solution.success:
            raise ValueError('inner_linear_nonconvergence')
        coefficients = solution.x/norms
        resid = (design @ coefficients+median-data)/noise
        value = float(resid @ resid)
        if row['Q_initial_projection'] is None:
            row['Q_initial_projection'] = value
        latest.update(coefficients=coefficients,linear_active=np.asarray(solution.active_mask).tolist())
        return resid
    try:
        fixed = (_design(engine,x,y,guide,light_at(initial)) @ np.asarray(baseline['coefficients'])+median-data)/noise
        row['Q_fixed_nuisance'] = float(fixed @ fixed)
        residual(np.asarray(initial))
        if row['Q_initial_projection'] > row['Q_fixed_nuisance'] and not _gate(
                row['Q_initial_projection'],row['Q_fixed_nuisance']):
            raise ValueError('initial_linear_projection_increased_objective')
        fit = engine.least_squares(residual,np.asarray(initial),
            bounds=(np.asarray([math.log(.5),math.log(.5),-.8]),np.asarray([math.log(4.),math.log(4.),.8])),
            method='trf',jac='3-point',diff_step=1e-4,x_scale='jac',loss='linear',
            ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
        final_residual = residual(fit.x)
        final = float(final_residual @ final_residual)
        for value in (row['Q_fixed_nuisance'],row['Q_initial_projection'],final):
            _finite(value,'profile objective')
        row.update(status='computed',Q_final=final,delta_Q=final-baseline['weighted_rss'],
            final_coefficients=latest['coefficients'].tolist(),final_shape=model_shape(fit.x),
            nonlinear_success=bool(fit.success),nonlinear_active_bounds=np.asarray(fit.active_mask).tolist(),
            linear_active_bounds=latest['linear_active'],nonlinear_nfev=int(fit.nfev))
        if not fit.success:
            row.update(status='failed',reason='outer_nonconvergence')
        elif final > row['Q_initial_projection'] and not _gate(final,row['Q_initial_projection']):
            row.update(status='failed',reason='objective_increased_from_initial_projection')
    except (ValueError,RuntimeError,FloatingPointError,OverflowError) as exc:
        row.update(status='failed',reason=type(exc).__name__+': '+str(exc))
    return row


def _selection(bank,predictions,profile):
    """FR : Vérifier les lots H14 complets avant de sélectionner leurs zéros.
    EN: Validate complete H14 batches before selecting their zero results.
    Only JSON and source bytes are accessed here; truth and pixels are not opened.
    """
    h14,parent = _h14(),_h14()._parent()
    if not isinstance(predictions,(list,tuple)) or len(predictions) != 2:
        raise ValueError('Deux lots H14 requis. / Two H14 batches required.')
    bank_path = parent._safe_local(bank)
    document,manifest_path,manifest_sha = h14._manifest(bank_path,profile['h14_profile'])
    pins = [(manifest_path,manifest_sha)]
    batches = []
    for condition,directory in zip((0,7),predictions):
        batch,batch_pins = h14._prediction(document,manifest_sha,directory,condition,profile['h14_profile'])
        batches.append(batch)
        pins.extend(batch_pins)
    selected = []
    for image_index,image_id in enumerate(IMAGE_IDS):
        descriptors = [row for row in document['images'] if row['image_id'] == image_id]
        if len(descriptors) != 1:
            raise ValueError('Image H14 ambiguë. / Ambiguous H14 image.')
        baselines = []
        for group_id in h14.GROUP_IDS:
            found = [row['result'] for batch in batches for row in batch['rows']
                     if row['image_id'] == image_id and row['group_id'] == group_id and row['start_id'] == 0]
            if len(found) != 1:
                raise ValueError('Baseline H14 ambiguë. / Ambiguous H14 baseline.')
            _validate_baseline(found[0])
            baselines.append(dict(group_id=group_id,result=copy.deepcopy(found[0])))
        selected.append(dict(image_index=image_index,descriptor=copy.deepcopy(descriptors[0]),baselines=baselines))
    return selected,pins


def _check_pins(pins):
    parent = _h14()._parent()
    for pin in pins:
        path = _local(pin['path'],json_only=True)
        if parent._sha(path) != pin['sha256']:
            raise ValueError('Métadonnée épinglée modifiée. / Pinned metadata changed.')


def prepare(bank, *, predictions,output):
    """FR : Préparer le plan uniquement depuis les JSON H14 scellés.
    EN: Prepare the plan only from sealed H14 JSON; never read pixels or truth.
    """
    h14,parent = _h14(),_h14()._parent()
    before = _profile()
    images,pins = _selection(bank,predictions,before)
    out = parent._new(output)
    result = dict(schema='gar-stellar-centre-information-plan-1',source_profile=before,
        bank_path=_relative_path(bank),prediction_dirs=[_relative_path(path) for path in predictions],
        metadata_pins=[dict(path=_relative_path(path),sha256=digest) for path,digest in pins],
        images=images,grid_offsets=list(GRID),nonzero_order=[list(delta) for delta in NONZERO],
        group_order=list(h14.GROUP_IDS),known_public_design=True,blind_study=False,
        pixels_read=False,truth_opened=False,truth_hashed=False,
        counts=dict(images=4,problems=16,zero_cells=16,nonzero_cells=384,total_cells=400))
    try:
        def integrity():
            if _profile() != before:
                raise ValueError('Sources modifiées. / Sources changed.')
            _check_pins(result['metadata_pins'])
        h14._save_completed(out,'plan.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'plan.json',result,exc)
        h14._write_failure(out,exc)
        raise


def _load_plan(plan_path,expected_plan_sha):
    h14,parent = _h14(),_h14()._parent()
    if not isinstance(expected_plan_sha,str) or not parent.SHA256.fullmatch(expected_plan_sha):
        raise ValueError('Empreinte de plan complète requise. / Complete plan hash required.')
    path = parent._safe_local(plan_path)
    if path.suffix.lower() != '.json':
        raise ValueError('Plan JSON requis. / JSON plan required.')
    if parent._sha(path) != expected_plan_sha.lower():
        raise ValueError('Plan modifié. / Plan hash differs.')
    plan = parent._load(path)
    before = _profile()
    if (plan.get('schema') != 'gar-stellar-centre-information-plan-1'
            or plan.get('complete') is not True or plan.get('products_valid') is not True
            or type(plan.get('exit_code')) is not int or plan['exit_code'] != 0
            or plan.get('source_profile') != before or plan.get('grid_offsets') != list(GRID)
            or plan.get('nonzero_order') != [list(delta) for delta in NONZERO]
            or plan.get('group_order') != list(h14.GROUP_IDS)
            or plan.get('truth_opened') is not False or plan.get('truth_hashed') is not False
            or plan.get('pixels_read') is not False or plan.get('known_public_design') is not True
            or plan.get('blind_study') is not False
            or plan.get('counts') != dict(images=4,problems=16,zero_cells=16,nonzero_cells=384,total_cells=400)):
        raise ValueError('Plan H2 invalide. / Invalid H2 plan.')
    bank = _local(plan['bank_path'])
    directories = plan.get('prediction_dirs')
    if not isinstance(directories,list) or len(directories) != 2:
        raise ValueError('Deux références de lots requises. / Two batch references required.')
    images,pins = _selection(bank,[_local(value) for value in directories],before)
    expected_pins = [dict(path=_relative_path(item),sha256=digest) for item,digest in pins]
    if plan.get('images') != images or plan.get('metadata_pins') != expected_pins:
        raise ValueError('Sélection ou baseline modifiée. / Selection or baseline changed.')
    return plan,path,before


def _integrity(plan,path,expected_sha,before, *, descriptors=()):
    parent = _h14()._parent()
    if _profile() != before or parent._sha(path) != expected_sha.lower():
        raise ValueError('Source ou plan modifié. / Source or plan changed.')
    _check_pins(plan['metadata_pins'])
    for descriptor in descriptors:
        bank = _local(plan['bank_path'])
        location = parent._safe_local(bank/descriptor['path'])
        if parent._sha(location) != descriptor['sha256']:
            raise ValueError('NPY sélectionné modifié. / Selected NPY changed.')


def _budget(started):
    if time.monotonic()-started > 600:
        raise RuntimeError('Budget de 600 s dépassé. / 600-second phase budget exceeded.')


def _cell_id(image_index,group_id,delta):
    return str(image_index)+'/'+group_id+'/'+str(GRID.index(delta[0]))+'/'+str(GRID.index(delta[1]))


def _entries(plan, *, zero_only,image_index=None):
    entries = []
    for image in plan['images']:
        if image_index is not None and image['image_index'] != image_index:
            continue
        for group_index,baseline in enumerate(image['baselines']):
            for delta in (((0.,0.),) if zero_only else NONZERO):
                entries.append(dict(cell_id=_cell_id(image['image_index'],baseline['group_id'],delta),
                    image_index=image['image_index'],image_id=image['descriptor']['image_id'],
                    group_id=baseline['group_id'],group_index=group_index,delta_pixels=list(delta)))
    return entries


def _write_seal(out,stem,result,expected_sha, *, image_index=None):
    parent = _h14()._parent()
    seal = dict(schema='gar-centre-information-'+stem+'-seal-1',complete=True,
        plan_sha256=expected_sha.lower(),product_sha256=parent._sha(out/(stem+'.json')),
        cell_ids=[row['cell_id'] for row in result['cells']],image_index=image_index)
    parent._write(out/(stem+'-seal.json'),seal,json_document=True)
    return seal


def _read_product(directory,stem,plan,expected_sha,before, *, image_index=None):
    parent = _h14()._parent()
    directory = parent._safe_local(directory)
    if (directory/'failure.json').exists():
        raise ValueError('Phase ayant échoué. / Phase has a failure record.')
    path,seal_path = directory/(stem+'.json'),directory/(stem+'-seal.json')
    seal = parent._load(seal_path)
    digest = parent._sha(path)
    expected = _entries(plan,zero_only=stem == 'zero',image_index=image_index)
    if (seal.get('schema') != 'gar-centre-information-'+stem+'-seal-1' or seal.get('complete') is not True
            or seal.get('plan_sha256') != expected_sha.lower() or seal.get('product_sha256') != digest
            or seal.get('cell_ids') != [row['cell_id'] for row in expected]
            or seal.get('image_index') != image_index):
        raise ValueError('Sceau de phase invalide. / Invalid phase seal.')
    product = parent._load(path)
    if (product.get('schema') != 'gar-stellar-centre-information-'+stem+'-1'
            or product.get('complete') is not True or product.get('products_valid') is not True
            or type(product.get('exit_code')) is not int or product['exit_code'] != 0
            or product.get('source_profile_before') != before or product.get('source_profile_after') != before
            or product.get('plan_sha256') != expected_sha.lower()
            or product.get('truth_opened') is not False or product.get('truth_hashed') is not False
            or product.get('sources_unchanged') is not True or product.get('inputs_unchanged') is not True
            or product.get('zero_gate_passed') is not True
            or product.get('new_covariance_computed') is not False
            or product.get('best_cell_selected') is not False or product.get('warm_starts_used') is not False
            or product.get('historical_decisions_changed') is not False
            or type(product.get('free_centre_fits')) is not int or product['free_centre_fits'] != 0
            or (product.get('image_index') is not None if image_index is None else
                type(product.get('image_index')) is not int or product['image_index'] != image_index)
            or not isinstance(product.get('cells'),list) or len(product['cells']) != len(expected)):
        raise ValueError('Produit de phase invalide. / Invalid phase product.')
    for row,entry in zip(product['cells'],expected):
        if any(row.get(key) != value for key,value in entry.items()):
            raise ValueError('Registre des cellules différent. / Cell ledger differs.')
        cell = row.get('result')
        if not isinstance(cell,dict) or cell.get('delta_pixels') != entry['delta_pixels']:
            raise ValueError('Résultat de cellule absent. / Cell result missing.')
        if cell.get('status') not in ('computed','not_executable'):
            raise ValueError('Cellule défaillante dans produit complet. / Failed cell in completed product.')
        image = plan['images'][entry['image_index']]
        baseline = image['baselines'][entry['group_index']]['result']
        guide = [image['descriptor']['guide'][name] for name in ('x','y')]
        expected_centre = [baseline['centre_native_pixels'][i]+entry['delta_pixels'][i] for i in range(2)]
        expected_initial = [math.log(baseline['shape']['sigma_x']),math.log(baseline['shape']['sigma_y']),
                            float(baseline['shape']['rho'])]
        outside = any(abs(expected_centre[i]-guide[i]) > 6 for i in range(2))
        on_bound = any(abs(expected_centre[i]-guide[i]) == 6 for i in range(2))
        if (not _h14()._equivalent(cell.get('held_centre_native_pixels'),expected_centre)
                or not _h14()._equivalent(cell.get('initial_nuisance'),expected_initial)
                or cell.get('baseline_coefficients') != baseline['coefficients']
                or type(cell.get('nuisance_parameter_count')) is not int or cell['nuisance_parameter_count'] != 7
                or type(cell.get('fixed_centre_parameter_count')) is not int or cell['fixed_centre_parameter_count'] != 2
                or type(cell.get('historical_degrees_of_freedom')) is not int
                or cell['historical_degrees_of_freedom'] != baseline['degrees_of_freedom']
                or cell.get('centre_on_original_bound') is not on_bound
                or not _h14()._equivalent(cell.get('quadratic'),_cell_quadratic(baseline,entry['delta_pixels'],guide))):
            raise ValueError('Contrat de cellule altéré. / Altered fixed-centre cell contract.')
        if (cell['status'] == 'not_executable') != outside:
            raise ValueError('État de borne incohérent. / Inconsistent centre-bound state.')
        reconstructed = _finite(row.get('baseline_reconstructed_Q'),'reconstructed Q')
        if row.get('baseline_reconstruction_passed') is not True or not _gate(reconstructed,baseline['weighted_rss']):
            raise ValueError('Reconstruction déclarée erronée. / Incorrect declared reconstruction gate.')
        if stem == 'zero' and (cell['status'] != 'computed' or row.get('baseline_reconstruction_passed') is not True
                                or row.get('zero_reproduction_passed') is not True):
            raise ValueError('Porte zéro refusée. / Zero gate failed.')
        if cell['status'] == 'computed':
            for key in ('Q_fixed_nuisance','Q_initial_projection','Q_final','delta_Q'):
                _finite(cell.get(key),key)
                if key != 'delta_Q' and cell[key] < 0:
                    raise ValueError('Objectif négatif. / Negative objective.')
            if (cell.get('nonlinear_success') is not True
                    or type(cell.get('valid_pixel_count')) is not int
                    or cell['valid_pixel_count'] != baseline['degrees_of_freedom']+9
                    or not _h14()._equivalent(cell['delta_Q'],cell['Q_final']-baseline['weighted_rss'])):
                raise ValueError('Résultat calculé incohérent. / Inconsistent computed result.')
            for name,size in (('linear_active_bounds',4),('nonlinear_active_bounds',3)):
                flags = cell.get(name)
                if (not isinstance(flags,list) or len(flags) != size
                        or any(type(v) not in (int,float) or not math.isfinite(v) or v not in (-1,0,1) for v in flags)):
                    raise ValueError('Bornes de nuisance mal formées. / Malformed nuisance bounds.')
            coefficients,shape = cell.get('final_coefficients'),cell.get('final_shape')
            if (not isinstance(coefficients,list) or len(coefficients) != 4
                    or not isinstance(shape,dict) or set(shape) != {'sigma_x','sigma_y','rho'}):
                raise ValueError('Nuisances finales absentes. / Final nuisances missing.')
            for value in coefficients:
                _finite(value,'final coefficient')
            for key,value in shape.items():
                _finite(value,'final '+key)
            if (coefficients[0] < 0 or not .5 <= shape['sigma_x'] <= 4 or not .5 <= shape['sigma_y'] <= 4
                    or not -.8 <= shape['rho'] <= .8):
                raise ValueError('Nuisances finales hors bornes. / Final nuisances outside bounds.')
            if stem == 'zero' and not _gate(cell['Q_final'],baseline['weighted_rss']):
                raise ValueError('Faux zéro scellé. / Incorrect resealed zero objective.')
            initial,final = cell['Q_initial_projection'],cell['Q_final']
            if final > initial and not _gate(final,initial):
                raise ValueError('Objectif augmenté. / Objective increased.')
            if initial > cell['Q_fixed_nuisance'] and not _gate(initial,cell['Q_fixed_nuisance']):
                raise ValueError('Projection linéaire augmentée. / Linear projection increased objective.')
    states = {state:sum(row['result']['status'] == state for row in product['cells'])
              for state in ('computed','not_executable','failed')}
    if product.get('counts') != dict(cells=len(expected),states=states):
        raise ValueError('Comptes de phase différents. / Phase counts differ.')
    return product,[(path,digest),(seal_path,parent._sha(seal_path))]


def _run(plan_path, *, expected_plan_sha,output,zero_path=None,image_index=None):
    h14,parent = _h14(),_h14()._parent()
    plan,path,before = _load_plan(plan_path,expected_plan_sha)
    zero_only = image_index is None
    stem = 'zero' if zero_only else 'profile'
    zero_pins = []
    if not zero_only:
        if type(image_index) is not int or image_index not in range(4):
            raise ValueError('Indice image 0..3 requis. / Integer image index 0..3 required.')
        if zero_path is None:
            raise ValueError('Porte zéro scellée requise. / Sealed zero gate required.')
        _,zero_pins = _read_product(zero_path,'zero',plan,expected_plan_sha,before)
    engine = h14._engines()
    application = h14._parent_snapshot(engine)
    entries = _entries(plan,zero_only=zero_only,image_index=image_index)
    out = parent._new(output)
    rows,descriptors = [],[]
    result,seal = None,None
    started = time.monotonic()
    try:
        progress = parent._safe_local(out/'progress.jsonl')
        with progress.open('x',encoding='utf-8',newline='\n') as stream:
            for image in plan['images']:
                if image_index is not None and image['image_index'] != image_index:
                    continue
                _budget(started)
                descriptor = image['descriptor']
                descriptors.append(descriptor)
                pixels = h14._read_image(_local(plan['bank_path']),descriptor)
                image_before = hashlib.sha256(pixels.tobytes()).hexdigest()
                context = h14._context(engine,pixels,descriptor['guide'])
                snapshot = h14._snapshot(context)
                for group,baseline in enumerate(image['baselines']):
                    case = baseline['result']
                    reconstruction = _baseline_reconstruction(engine,context,case,group=group)
                    reconstruction_passed = _gate(reconstruction,case['weighted_rss'])
                    for delta in (((0.,0.),) if zero_only else NONZERO):
                        _budget(started)
                        entry = dict(cell_id=_cell_id(image['image_index'],baseline['group_id'],delta),
                            image_index=image['image_index'],image_id=descriptor['image_id'],
                            group_id=baseline['group_id'],group_index=group,delta_pixels=list(delta))
                        cell = _fit_profile_cell(engine,context,case,delta,group=group) if reconstruction_passed else dict(
                            delta_pixels=list(delta),status='failed',reason='baseline_reconstruction_failed',Q_final=None)
                        row = dict(**entry,result=cell,baseline_reconstructed_Q=reconstruction,
                            baseline_reconstruction_passed=reconstruction_passed,
                            zero_reproduction_passed=bool(zero_only and cell.get('status') == 'computed'
                                                        and _gate(cell['Q_final'],case['weighted_rss'])))
                        rows.append(row)
                        stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n')
                        stream.flush()
                        h14._check_parent(engine,application)
                        if h14._snapshot(context) != snapshot:
                            raise ValueError('Pixels ou fond modifiés. / Pixels or background changed.')
                        if not reconstruction_passed or cell['status'] == 'failed':
                            raise ValueError('Calcul de cellule refusé / Cell calculation failed: '+str(cell.get('reason')))
                        if zero_only and not row['zero_reproduction_passed']:
                            raise ValueError('Zéro non reproduit, même amélioré. / Zero not reproduced, including improvement.')
                if hashlib.sha256(pixels.tobytes()).hexdigest() != image_before:
                    raise ValueError('Image mémoire modifiée. / In-memory image changed.')
        if len(rows) != (16 if zero_only else 96):
            raise ValueError('Registre de phase incomplet. / Incomplete phase ledger.')
        result = dict(schema='gar-stellar-centre-information-'+stem+'-1',source_profile_before=before,
            source_profile_after=before,plan_sha256=expected_plan_sha.lower(),image_index=image_index,
            zero_gate_passed=True,cells=rows,counts=dict(cells=len(rows),
                states={state:sum(row['result']['status'] == state for row in rows)
                        for state in ('computed','not_executable','failed')}),
            numerical_environment=h14._numeric_environment(),truth_opened=False,truth_hashed=False,
            zero_product_pins=[dict(path=_relative_path(item),sha256=digest) for item,digest in zero_pins],
            sources_unchanged=True,inputs_unchanged=True,free_centre_fits=0,best_cell_selected=False,
            warm_starts_used=False,new_covariance_computed=False,historical_decisions_changed=False)
        def integrity():
            h14._check_parent(engine,application)
            _integrity(plan,path,expected_plan_sha,before,descriptors=descriptors)
            if any(parent._sha(item) != digest for item,digest in zero_pins):
                raise ValueError('Porte zéro modifiée. / Zero gate changed.')
        h14._save_completed(out,stem+'.json',result,integrity)
        seal = _write_seal(out,stem,result,expected_plan_sha,image_index=image_index)
        integrity()
        if parent._sha(out/(stem+'.json')) != seal['product_sha256']:
            raise ValueError('Produit modifié après sceau. / Product changed after seal.')
        return result
    except Exception as exc:
        h14._invalidate_created(out,stem+'.json',result,exc)
        h14._invalidate_created(out,stem+'-seal.json',seal,exc)
        completed = {row['cell_id'] for row in rows}
        pending = [dict(**entry,reason='phase_interrupted: '+type(exc).__name__)
                   for entry in entries if entry['cell_id'] not in completed]
        blocked = ([dict(**entry,reason='zero_gate_not_passed') for entry in _entries(plan,zero_only=False)]
                   if zero_only else [])
        h14._write_failure(out,exc,completed_cells=len(rows),unprocessed_cells=pending,
                           blocked_nonzero_cells=blocked)
        raise


def zero(plan_path, *, expected_plan_sha,output):
    """FR : Vérifier les seize origines, incluses dans les 400 cellules.
    EN: Check sixteen origins, included in the 400 planned cells.
    """
    return _run(plan_path,expected_plan_sha=expected_plan_sha,output=output)


def profile(plan_path, *, expected_plan_sha,zero_path,image_index,output):
    """FR : Profiler 96 cellules sans repartir d'un zéro réoptimisé.
    EN: Profile 96 cells without starting from a reoptimised zero solution.
    """
    return _run(plan_path,expected_plan_sha=expected_plan_sha,output=output,
                zero_path=zero_path,image_index=image_index)


def _algebra_controls():
    """FR : Vérifier deux profils analytiques sans photo ou optimiseur.
    EN: Check two analytic profiles without images or an optimiser.
    The coupled block is marginal diag(101,1), not the fixed-nuisance identity.
    """
    controls = []
    for coupled in (True,False):
        block = [[101. if coupled else 1.,0.],[0.,1.]]
        rows = []
        for x in GRID:
            for y in GRID:
                nuisance = x/1.01 if coupled else 0.
                objective = 1.+(x-nuisance)**2+y*y+.01*nuisance*nuisance if coupled else 1.+x*x+y*y+nuisance*nuisance
                expected = 1.+x*x/101.+y*y if coupled else 1.+x*x+y*y
                prediction,reason = _covariance_form(block,(x,y))
                rows.append(dict(delta_pixels=[x,y],profiled_nuisance=nuisance,Q=objective,
                    expected_Q=expected,predicted_delta_Q=prediction,
                    answers_match=reason is None and _gate(objective,expected) and _gate(objective-1.,prediction)))
        controls.append(dict(control_id='coupled' if coupled else 'uncoupled',centre_block=block,
            cells=rows,answers_match=all(row['answers_match'] for row in rows),
            numerical_fit_performed=False,physical_uncertainty_inferred=False))
    return controls


def _report(result):
    lines = ['# Information conditionnelle du centre / Conditional centre information','',
        'Banc fictif connu, non aveugle. / Known synthetic bank, not blind.',
        'Aucune image réelle ou vérité lue/hachée. / No real image or truth read/hashed.','',
        '| Objet / Item | Nombre / Count |','|---|---:|']
    for key in ('images','problems','zero_cells','nonzero_cells','cells','nuisance_fits','free_centre_fits'):
        lines.append('| '+key+' | '+str(result['counts'][key])+' |')
    for name,count in result['counts']['states'].items():
        lines.append('| '+name+' | '+str(count)+' |')
    lines += ['', 'Les seize zéros font partie des 400 cellules, sans nouveau centre libre.',
        'The sixteen zeros are included in the 400 cells, without a new free-centre fit.',
        '`Q_fixed_nuisance` conserve les quatre coefficients ; `Q_initial_projection` les résout à forme initiale.',
        '`Q_fixed_nuisance` retains four coefficients; `Q_initial_projection` solves them at the original shape.',
        'Chaque cellule repart de la forme historique, jamais d’une voisine ou d’un zéro réoptimisé.',
        'Each cell starts from historical shape, never a neighbour or a reoptimised zero.',
        '`delta_Q=Q_final-Q0` reste signé. / `delta_Q=Q_final-Q0` stays signed.',
        '`I=max(1,Q0/(N-9))` ; prédiction / prediction: `I × deltaᵀ Ccentre⁻¹ delta`.',
        'Gauss–Newton est local, pas le Hessien non linéaire exact ; aucune égalité globale à 1e-6 n’est exigée.',
        'Gauss–Newton is local, not the exact nonlinear Hessian; no global 1e-6 equality is required.',
        'Les blocs absents ou invalides donnent une prédiction inconnue, jamais zéro.',
        'Missing or invalid blocks give an unknown prediction, never zero.',
        'Bornes, convergence, champs absents et conditions de covariance restent explicites.',
        'Bounds, convergence, missing fields and covariance prerequisites remain explicit.',
        'Aucune nouvelle covariance, admission, probabilité ou précision instrumentale n’est obtenue.',
        'No new covariance, admission, probability or instrumental precision is obtained.',
        'Une solution locale des nuisances ne prouve pas le minimum global.',
        'A local nuisance solution does not establish a global minimum.',
        'Les coins c0/c7 changent phase, largeur et flux ensemble ; comparaisons intra-base seulement.',
        'Corners c0/c7 change phase, width and flux together; comparisons stay within each base.',
        'Un écart peut rester indécidable ; aucune cause physique ou qualification réelle n’est déduite.',
        'Disagreement can remain indecisive; no physical cause or real-data qualification is inferred.']
    return '\n'.join(lines)


def _svg(result):
    """FR : Tableaux de différences signées, avec description et valeurs lisibles.
    EN: Tables of signed differences with descriptions and readable numeric values.
    This is a model diagnostic, not a probability or error-ellipse figure.
    """
    width,height = 1600,1600
    description = '16 profils fictifs de 25 cellules ; valeurs delta_Q signées, inconnues notées ? / 16 synthetic profiles with 25 cells; signed delta_Q values, unknown shown as ?.'
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1600" viewBox="0 0 1600 1600" role="img" aria-labelledby="title desc">',
        '<title id="title">Profils conditionnels / Conditional profiles</title>',
        '<desc id="desc">'+html.escape(description)+'</desc>',
        '<rect width="1600" height="1600" fill="white"/>',
        '<g font-family="sans-serif" fill="#17212b">',
        '<text x="20" y="28" font-size="18">400 cellules conservées / 400 retained cells — Gauss–Newton local, aucune probabilité / no probability</text>']
    for index,problem in enumerate(result['problems']):
        left,top = 18+(index % 4)*396,60+(index//4)*380
        parts.append('<text x="'+str(left)+'" y="'+str(top)+'" font-size="16">'+html.escape(problem['image_id']+' / '+problem['group_id'])+'</text>')
        lookup = {tuple(row['delta_pixels']):row['result'] for row in problem['cells']}
        for column,x in enumerate(GRID):
            parts.append('<text x="'+str(left+54+column*65)+'" y="'+str(top+28)+'" font-size="12">'+str(x)+'</text>')
        for row_index,y in enumerate(GRID):
            parts.append('<text x="'+str(left)+'" y="'+str(top+68+row_index*52)+'" font-size="12">'+str(y)+'</text>')
            for column,x in enumerate(GRID):
                cell = lookup[(x,y)]
                value = cell.get('delta_Q')
                text = '?' if value is None else format(value,'.3g')
                px,py = left+44+column*65,top+42+row_index*52
                parts.append('<rect x="'+str(px)+'" y="'+str(py)+'" width="63" height="48" fill="#edf3f7" stroke="#708090"/>')
                parts.append('<text x="'+str(px+4)+'" y="'+str(py+27)+'" font-size="11">'+html.escape(text)+'</text>')
    return '\n'.join(parts+['</g></svg>'])


def compare(plan_path, *, expected_plan_sha,zero_path,profiles,output):
    """FR : Assembler les 400 cellules scellées, sans importer NumPy ou lire NPY.
    EN: Assemble 400 sealed cells without importing NumPy or reading NPY.
    Truth is never read or hashed, including during this final assembly.
    """
    h14,parent = _h14(),_h14()._parent()
    plan,path,before = _load_plan(plan_path,expected_plan_sha)
    zero_product,zero_pins = _read_product(zero_path,'zero',plan,expected_plan_sha,before)
    if (not isinstance(profiles,(list,tuple)) or len(profiles) != 4
            or len({str(parent._safe_local(item)) for item in profiles}) != 4):
        raise ValueError('Quatre profils distincts requis. / Four distinct profile batches required.')
    batches,pins = [],list(zero_pins)
    expected_zero_pins = [dict(path=_relative_path(item),sha256=digest) for item,digest in zero_pins]
    for image_index,directory in enumerate(profiles):
        product,product_pins = _read_product(directory,'profile',plan,expected_plan_sha,before,image_index=image_index)
        if product.get('zero_product_pins') != expected_zero_pins:
            raise ValueError('Autre porte zéro utilisée. / A different zero gate was used.')
        batches.append(product)
        pins.extend(product_pins)
    controls = _algebra_controls()
    if not all(control['answers_match'] for control in controls):
        raise ValueError('Témoin algébrique incorrect. / Incorrect algebraic control.')
    all_rows = zero_product['cells']+[row for batch in batches for row in batch['cells']]
    if len(all_rows) != 400 or len({row['cell_id'] for row in all_rows}) != 400:
        raise ValueError('400 cellules uniques requises. / 400 unique cells required.')
    problems = []
    for image in plan['images']:
        for baseline in image['baselines']:
            selected = [row for row in all_rows if row['image_index'] == image['image_index']
                        and row['group_id'] == baseline['group_id']]
            lookup = {tuple(row['delta_pixels']):row for row in selected}
            if set(lookup) != {(x,y) for x in GRID for y in GRID}:
                raise ValueError('Grille 5×5 incomplète. / Incomplete 5-by-5 grid.')
            ordered = [lookup[(x,y)] for x in GRID for y in GRID]
            # FR : Recalculer depuis la baseline épinglée, pas une prédiction reçue.
            # EN: Recompute from the pinned baseline rather than trust supplied predictions.
            guide = [image['descriptor']['guide'][name] for name in ('x','y')]
            for row in ordered:
                cell = row['result']
                cell['quadratic'] = _cell_quadratic(baseline['result'],row['delta_pixels'],guide)
                cell['delta_Q'] = (cell['Q_final']-baseline['result']['weighted_rss']
                                   if cell['status'] == 'computed' else None)
                predicted = cell['quadratic']['predicted_delta_Q']
                cell['profile_minus_quadratic'] = None if predicted is None or cell['delta_Q'] is None else cell['delta_Q']-predicted
            problems.append(dict(image_index=image['image_index'],image_id=image['descriptor']['image_id'],
                group_id=baseline['group_id'],baseline=copy.deepcopy(baseline['result']),cells=ordered))
    states = Counter(row['result']['status'] for row in all_rows)
    result = dict(schema='gar-stellar-centre-information-comparison-1',source_profile_before=before,
        source_profile_after=before,plan_sha256=expected_plan_sha.lower(),zero_gate_passed=True,
        counts=dict(images=4,problems=16,zero_cells=16,nonzero_cells=384,cells=400,
            nuisance_fits=states['computed'],free_centre_fits=0,
            states={name:states[name] for name in ('computed','not_executable','failed')},
            unknown_quadratic=sum(not row['result']['quadratic']['available'] for row in all_rows)),
        problems=problems,algebra_controls=controls,
        sealed_phase_pins=[dict(path=_relative_path(item),sha256=digest) for item,digest in pins],
        truth_opened=False,truth_hashed=False,
        native_modules_imported_by_compare=False,sources_unchanged=True,inputs_unchanged=True,
        best_cell_selected=False,warm_starts_used=False,new_covariance_computed=False,
        historical_decisions_changed=False,physical_cause_inferred=False,real_images_authorized=False,
        exact_nonlinear_hessian=False,global_nuisance_minimum_verified=False,
        interpretation='local conditional model diagnostics; no confidence interval or instrumental precision')
    out = parent._new(output)
    try:
        def integrity():
            _integrity(plan,path,expected_plan_sha,before)
            if any(parent._sha(item) != digest for item,digest in pins):
                raise ValueError('Produit scellé modifié. / Sealed product changed.')
        parent._write(out/'report.md',_report(result))
        parent._write(out/'surface.svg',_svg(result))
        h14._save_completed(out,'comparison.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'comparison.json',result,exc)
        h14._write_failure(out,exc)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command',required=True)
    child = commands.add_parser('prepare',help='Plan depuis JSON seuls / Plan from JSON only')
    child.add_argument('bank',type=Path)
    child.add_argument('--predictions',nargs=2,type=Path,required=True)
    child.add_argument('--output',type=Path,required=True)
    for command in ('zero','profile','compare'):
        child = commands.add_parser(command)
        child.add_argument('plan',type=Path)
        child.add_argument('--expected-plan-sha',required=True)
        child.add_argument('--output',type=Path,required=True)
        if command in ('profile','compare'):
            child.add_argument('--zero',type=Path,required=True)
        if command == 'profile':
            child.add_argument('--image-index',type=int,required=True)
        if command == 'compare':
            child.add_argument('--profiles',nargs=4,type=Path,required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'prepare':
            prepare(args.bank,predictions=args.predictions,output=args.output)
        elif args.command == 'zero':
            zero(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output)
        elif args.command == 'profile':
            profile(args.plan,expected_plan_sha=args.expected_plan_sha,zero_path=args.zero,image_index=args.image_index,output=args.output)
        else:
            compare(args.plan,expected_plan_sha=args.expected_plan_sha,zero_path=args.zero,profiles=args.profiles,output=args.output)
        return 0
    except (ValueError,OSError,TypeError,KeyError,RuntimeError,RecursionError,OverflowError) as exc:
        print('Profilage interrompu / Profiling stopped: '+str(exc),file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
