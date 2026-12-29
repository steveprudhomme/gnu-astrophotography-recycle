# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Profil distinct sur les seules quatre grilles réduites S24.
EN: Separate profile for the four fixed S24 reduced grids only.
The historical S16 source, globals and domain are never modified.
"""
import ast
import copy
import hashlib
import importlib.util
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
S16_PATH='examples/profile_stellar_centre_information.py'
S16_SHA='610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37'
BASE_GRID=(-.5,-.25,0.,.25,.5)
FACTORS=(.5,.25,.125,.0625)
_HELPERS=('_validate_baseline','_cell_quadratic','_selected_arrays','_design','_gate','_finite')
_S16=None


def _raw_source(path):
    """FR : Refuser les liens avant de lire des octets.
    EN: Refuse links before reading bytes.
    """
    path=Path(path).absolute()
    for part in reversed((path,*path.parents)):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Source liée refusée. / Linked source refused.')
    return path.read_bytes()


def _s16():
    """FR : Charger les seuls octets S16 gelés, sans ancienne porte applicative.
    EN: Load only frozen S16 bytes without a historical application gate.
    """
    global _S16
    path=ROOT/S16_PATH;raw=_raw_source(path)
    if hashlib.sha256(raw).hexdigest()!=S16_SHA:raise ValueError('Source S16 différente. / S16 source differs.')
    if _S16 is None:
        spec=importlib.util.spec_from_file_location('_gar_distinct_small_domain_s16',path);module=importlib.util.module_from_spec(spec)
        exec(compile(raw,str(path),'exec'),module.__dict__);_S16=module
    if _S16.GRID!=BASE_GRID:raise ValueError('Domaine historique modifié. / Historical domain changed.')
    return _S16


def allowed_offsets(level):
    """FR : Donner 25 couples prédéclarés, en pixels natifs.
    EN: Return 25 preregistered pairs in native pixels.
    """
    if type(level) is not int or level not in (1,2,3,4):raise ValueError('Niveau 1 à 4 requis. / Level 1 to 4 required.')
    factor=FACTORS[level-1]
    return tuple((x*factor,y*factor) for x in BASE_GRID for y in BASE_GRID)


def validate_offset(delta,*,level,group):
    """FR : Refuser toute valeur hors contrat avant d'accéder au moteur.
    EN: Refuse any value outside the contract before accessing the engine.
    No tolerance widens the finite set of admitted pairs.
    """
    allowed=allowed_offsets(level)
    if (type(group) is not int or group not in (0,1) or not isinstance(delta,(list,tuple)) or len(delta)!=2
        or any(type(v) not in (int,float) for v in delta)):
        raise ValueError('Couple hors grille du niveau. / Pair outside the level grid.')
    try:valid=all(math.isfinite(v) for v in delta) and tuple(delta) in allowed
    except OverflowError:valid=False
    if not valid:raise ValueError('Couple hors grille du niveau. / Pair outside the level grid.')
    return tuple(delta)


def _numeric_body_proof():
    """FR : Comparer les AST numériques sans exécuter de calcul.
    EN: Compare numerical ASTs without executing a calculation.
    Only the domain contract and local helper bindings differ.
    """
    old_raw=_raw_source(ROOT/S16_PATH);new_raw=_raw_source(Path(__file__))
    if hashlib.sha256(old_raw).hexdigest()!=S16_SHA:raise ValueError('Source S16 différente. / S16 source differs.')
    def statements(raw,name):
        tree=ast.parse(raw);function=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name)
        index=next(i for i,n in enumerate(function.body) if isinstance(n,ast.Assign) and ast.unparse(n.value)=='engine.np')
        return ast.dump(ast.Module(body=function.body[index:],type_ignores=[]),include_attributes=False)
    original=statements(old_raw,'_fit_profile_cell');current=statements(new_raw,'fit_profile_cell')
    if original!=current:raise ValueError('Corps numérique différent. / Numerical body differs.')
    new_function=next(n for n in ast.parse(new_raw).body if isinstance(n,ast.FunctionDef) and n.name=='fit_profile_cell')
    aliases={n.targets[0].id:ast.unparse(n.value) for n in new_function.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in _HELPERS}
    if aliases!={name:'historical.'+name for name in _HELPERS}:raise ValueError('Alias historique différent. / Historical alias differs.')
    return dict(S16_sha256=S16_SHA,numerical_body_AST_sha256=hashlib.sha256(original.encode('utf-8')).hexdigest(),
        numerical_body_AST_identical=True,local_helper_names=list(_HELPERS),historical_globals_modified=False)


def fit_profile_cell(engine,context,baseline,delta,*,group,level):
    """FR : Employer un contrat distinct et le corps numérique historique exact.
    EN: Use a separate contract and the exact historical numerical body.
    Historical helper aliases below are local to this function only.
    """
    validate_offset(delta,level=level,group=group)
    historical=_s16()
    _validate_baseline=historical._validate_baseline
    _cell_quadratic=historical._cell_quadratic
    _selected_arrays=historical._selected_arrays
    _design=historical._design
    _gate=historical._gate
    _finite=historical._finite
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
