# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Qualifier une primitive PRF sur 32 cas fictifs ouverts, sans ajustement.
EN: Qualify PRF evaluation on 32 open synthetic cases, without fitting.
Failures are retained with their original limits. A numerical pass neither
qualifies a physical Seestar model nor detects, identifies or measures a star.
"""
import time
_IMPORT_STARTED = time.perf_counter()
import argparse
import copy
import csv
import hashlib
import importlib.util
import inspect
import json
import math
import os
from pathlib import Path
import platform
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


S1_PATH = ROOT/'examples/inspect_natural_session.py'
S1_SHA256 = '78516c1de7325296a8f9ae3e5a8d82d3b77ec76c60e9dc379a69417606e388bf'
if hashlib.sha256(S1_PATH.read_bytes()).hexdigest() != S1_SHA256:
    raise ValueError('Garde historique différente. / Frozen historical guard differs.')
S1 = _load('_gar_prf_frozen_s1', S1_PATH)
prf = _load('_gar_prf_adapter', ROOT/'examples/pixel_integrated_prf.py')
reference = _load('_gar_prf_independent_reference', ROOT/'examples/reference_pixel_integrals.py')
resource_snapshot = S1.resource_snapshot
_resource_check = S1._resource_check
reference_integrals = reference.reference_integrals
reference_derivatives = reference.reference_derivatives

SHAPES = ((.5,.5,0.), (4.,4.,0.), (.5,4.,.8), (4.,.5,-.8),
          (1.1,2.3,.35), (2.3,1.1,-.35), (1.5,1.5,1e-10), (1.5,1.5,-1e-10))
PHASES = ((0.,0.), (.13,.71), (.49,.51), (.83,.27))
STEPS = (1e-4, 5e-5)
LIMITS = dict(reference_convergence=5e-11, integrated_value=5e-10,
    derivative=5e-7, finite_grid_flux=5e-10, minimum_value=-5e-13,
    masked_grid=5e-12, timed_evaluations_seconds=120.)
REFERENCE_WORKING_BYTES = 32*1024**2
# FR : Bloc GL (temporaires inclus) + réserve des grilles/modèles/dérivées.
# EN: Include the blocked GL workspace and an allowance for all other arrays.
# Cases run sequentially; no 32-case stack of 64x64 quadrature grids is built.
OTHER_ARRAY_ALLOWANCE_BYTES = 64*1024**2
ESTIMATED_ARRAY_BYTES = REFERENCE_WORKING_BYTES+OTHER_ARRAY_ALLOWANCE_BYTES
PARAMETERS = dict(shapes=[list(v) for v in SHAPES], phases=[list(v) for v in PHASES],
    flux=1., comparison_grid_side=15, flux_grid_side=81, timing_grid_side=49,
    derivative_parameters=list(prf.DERIVATIVE_PARAMETERS), derivative_steps=list(STEPS),
    reference_orders=[32,64], limits=LIMITS,
    reference_working_bytes=REFERENCE_WORKING_BYTES,
    other_array_allowance_bytes=OTHER_ARRAY_ALLOWANCE_BYTES,
    estimated_array_bytes=ESTIMATED_ARRAY_BYTES,
    observed_stars=0, fitted_centres=0, open_cases=True)
_IMPORT_SECONDS = time.perf_counter()-_IMPORT_STARTED


def open_cases():
    """FR : Croiser huit covariances et quatre phases, sans sélection ultérieure.
    EN: Enumerate the predeclared Cartesian product without choosing survivors.
    """
    return [dict(case_id=f'shape-{i:02d}-phase-{j:02d}', flux=1., x_0=x, y_0=y,
                 sigma_x=sx, sigma_y=sy, rho=rho)
            for i,(sx,sy,rho) in enumerate(SHAPES) for j,(x,y) in enumerate(PHASES)]


def _grid(side):
    axis = np.arange(-(side//2), side//2+1, dtype=float)
    return np.meshgrid(axis, axis)


def _params(case):
    return {key:case[key] for key in ('flux','x_0','y_0','sigma_x','sigma_y','rho')}


def _maxabs(array):
    values = np.asarray(array, dtype=float)
    if values.size == 0 or not np.isfinite(values).all():
        raise ValueError('Comparaison vide ou non finie. / Empty or nonfinite comparison.')
    return float(np.max(np.abs(values)))


def _numeric_cases():
    """FR : Publier chaque comparaison et lier sa réussite à la convergence.
    EN: Preserve every result, including failures. Reference disagreement blocks
    the affected value/derivative comparison; it is never a successful oracle.
    """
    xx, yy = _grid(15); fx, fy = _grid(81)
    cases, derivatives = [], []
    for case in open_cases():
        row = dict(case, computation_complete=False, error=None)
        try:
            params = _params(case)
            lower = reference_integrals(xx,yy,order=32,max_working_bytes=REFERENCE_WORKING_BYTES,**params)
            upper = reference_integrals(xx,yy,order=64,max_working_bytes=REFERENCE_WORKING_BYTES,**params)
            value = prf.evaluate_prf(xx,yy,**params)
            total_grid = prf.evaluate_prf(fx,fy,**params)
            convergence = _maxabs(upper-lower)
            error = _maxabs(value-upper)
            total = float(np.sum(total_grid, dtype=np.float64))
            minimum = float(np.min(total_grid))
            reference_passed = convergence <= LIMITS['reference_convergence']
            row.update(reference_convergence_max_abs=convergence,
                reference_converged=reference_passed, integrated_value_max_abs_error=error,
                integrated_value_passed=bool(reference_passed and error<=LIMITS['integrated_value']),
                finite_grid_sum=total, finite_grid_flux_abs_error=abs(total-1.),
                finite_grid_flux_passed=bool(abs(total-1.)<=LIMITS['finite_grid_flux']),
                finite_grid_minimum=minimum,
                numerical_positivity_passed=bool(minimum>=LIMITS['minimum_value']))
            derivative_passes = []
            step_values = []
            for step in STEPS:
                low_d = reference_derivatives(xx,yy,order=32,step=step,
                    max_working_bytes=REFERENCE_WORKING_BYTES,**params)
                high_d = reference_derivatives(xx,yy,order=64,step=step,
                    max_working_bytes=REFERENCE_WORKING_BYTES,**params)
                actual_d = prf.centered_derivatives(xx,yy,step=step,**params)
                step_values.append(actual_d)
                for name in prf.DERIVATIVE_PARAMETERS:
                    reference_error = _maxabs(high_d[name]-low_d[name])
                    difference = _maxabs(actual_d[name]-high_d[name])
                    converged = reference_error <= LIMITS['reference_convergence']
                    passed = bool(reference_passed and converged and difference<=LIMITS['derivative'])
                    derivatives.append(dict(case_id=case['case_id'], parameter=name, step=step,
                        reference_convergence_max_abs=reference_error,
                        reference_converged=converged,
                        derivative_max_abs_error=difference, derivative_passed=passed))
                    derivative_passes.append(passed)
            row.update(derivatives_passed=all(derivative_passes),
                derivative_step_max_abs_difference=max(_maxabs(step_values[0][name]-step_values[1][name])
                    for name in prf.DERIVATIVE_PARAMETERS), computation_complete=True)
            row['numerical_passed'] = all(row[name] for name in
                ('reference_converged','integrated_value_passed','finite_grid_flux_passed',
                 'numerical_positivity_passed','derivatives_passed'))
        except (ValueError, OSError, RuntimeError, FloatingPointError, MemoryError, OverflowError) as exc:
            row.update(numerical_passed=False, error=f'{type(exc).__name__}: {exc}')
        cases.append(row)
    return cases, derivatives


def geometric_masks(xx, yy):
    """FR : Neuf masques fixes, parités natives globales ; aucun signal consulté.
    EN: Nine geometry-only masks, unrelated to image values or fitted centres.
    """
    radius2 = xx*xx+yy*yy
    disk12 = radius2 <= 12**2
    result = [(f'disk-{r}',radius2<=r*r) for r in (10,12,14)]
    result.extend((f'parity-{iy}{ix}', disk12 & (yy.astype(int)%2==iy) & (xx.astype(int)%2==ix))
                  for iy,ix in ((0,0),(0,1),(1,0),(1,1)))
    result.extend((f'disk-12-without-core-{r}',disk12 & (radius2>r*r)) for r in (2,3))
    return result


def _benchmark():
    """FR : Chronométrer 2160 évaluations, pas 40 ajustements.
    EN: Time full-grid and masked evaluation, including loop/comparison overhead.
    No optimizer, background, Bayer amplitude or convergence work is timed here.
    """
    xx, yy = _grid(49); masks = geometric_masks(xx,yy)
    cases = open_cases(); repetitions = []; maximum = 0.
    for repeat in range(3):
        count = 0; started = time.perf_counter(); local_maximum = 0.
        for index in range(40):
            params = _params(cases[index%len(cases)])
            # FR : Quarante origines entières distinctes, toutes de parité paire.
            # EN: Forty distinct even integer origins preserve native parities.
            origin_x, origin_y = 100*(index%8), 100*(index//8)
            gx, gy = xx+origin_x, yy+origin_y
            params['x_0'] += origin_x; params['y_0'] += origin_y
            for _, mask in masks:
                full = prf.evaluate_prf(gx,gy,**params); count += 1
                masked = prf.evaluate_prf(gx[mask],gy[mask],**params); count += 1
                local_maximum = max(local_maximum,_maxabs(masked-full[mask]))
        elapsed = time.perf_counter()-started
        repetitions.append(dict(repetition=repeat, evaluation_count=count,
            duration_seconds=elapsed, masked_grid_max_abs_error=local_maximum))
        maximum = max(maximum,local_maximum)
    durations = [row['duration_seconds'] for row in repetitions]
    count = sum(row['evaluation_count'] for row in repetitions)
    return dict(complete=count==2160, repetitions=repetitions, evaluation_count=count,
        durations_seconds=durations, total_duration_seconds=sum(durations),
        masked_grid_max_abs_error=maximum,
        masked_grid_passed=maximum<=LIMITS['masked_grid'],
        timing_passed=sum(durations)<=LIMITS['timed_evaluations_seconds'],
        geometry=[dict(mask_id=name,pixel_count=int(mask.sum())) for name,mask in masks],
        loop_and_comparison_overhead_included=True, fitted_centres=0)


def source_profile():
    """FR : Empreintes des sources utilisées et versions, sans chemin privé.
    EN: Record imported calculation/guard sources and installed model bytes.
    Re-reading this profile after products detects late source modification.
    """
    profile = S1.source_profile()
    for name,module in [('examples/pixel_integrated_prf.py',prf),
                        ('examples/reference_pixel_integrals.py',reference)]:
        path = Path(module.__file__).resolve()
        if path != (ROOT/name).resolve():
            raise ValueError('Source importée étrangère. / Imported source belongs to another checkout.')
        profile['sources'][name] = hashlib.sha256(path.read_bytes()).hexdigest()
    profile['sources']['examples/qualify_pixel_integrated_prf.py'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    model_path = Path(inspect.getsourcefile(prf.GaussianPRF))
    profile['sources']['installed:photutils.psf.GaussianPRF'] = hashlib.sha256(model_path.read_bytes()).hexdigest()
    profile['python_version'] = platform.python_version()
    profile['hardware_declared'] = dict(system=platform.system(),machine=platform.machine(),
        processor=platform.processor(),logical_cpu_count=os.cpu_count())
    return profile


def _csv(path, rows, fields):
    with path.open('x',encoding='utf-8',newline='') as stream:
        writer = csv.DictWriter(stream,fieldnames=fields,extrasaction='ignore')
        writer.writeheader(); writer.writerows(rows)


def _figure(path, cases):
    """FR : Figure calculée, avec erreurs et limites ; aucune capture inventée.
    EN: Plot actual synthetic value errors, including every failed case.
    """
    image = Image.new('RGB',(1080,720),'white'); draw = ImageDraw.Draw(image)
    draw.text((20,15),'32 cas fictifs ouverts / 32 open synthetic cases',fill='black')
    draw.text((20,38),'Erreur absolue par flux unitaire / absolute error per unit flux',fill='black')
    draw.text((20,60),'PRF numerique seulement / numerical PRF only - no stellar fit',fill='black')
    left,right,top,bottom = 95,1040,110,610
    def ordinate(error):
        return bottom-(min(-6.,max(-16.,math.log10(max(error,1e-16))))+16)/10*(bottom-top)
    for exponent in range(-16,-5,2):
        y=ordinate(10.**exponent); draw.line((left,y,right,y),fill='#dddddd')
        draw.text((20,y-5),f'1e{exponent}',fill='black')
    limit_y=ordinate(LIMITS['integrated_value'])
    draw.line((left,limit_y,right,limit_y),fill='#9c4200',width=2)
    draw.text((left+5,limit_y-17),'limite / limit 5e-10',fill='#9c4200')
    for index,row in enumerate(cases):
        x=left+(index+.5)*(right-left)/32
        error=row.get('integrated_value_max_abs_error')
        if error is None:
            draw.text((x-3,top),'X',fill='#b00020')
        else:
            y=ordinate(error); colour='#006b59' if row.get('numerical_passed') else '#b00020'
            if row.get('numerical_passed'):
                draw.ellipse((x-4,y-4,x+4,y+4),fill=colour)
            else:
                # FR : La forme transmet aussi l'état, sans dépendre de la couleur.
                # EN: Shape also conveys status independently of colour.
                draw.line((x-4,y-4,x+4,y+4),fill=colour,width=2)
                draw.line((x-4,y+4,x+4,y-4),fill=colour,width=2)
        if index%4==0:draw.text((x-5,bottom+12),str(index),fill='black')
    draw.text((95,655),'Cercle : tous criteres admis. Croix : au moins un refus. Voir JSON/CSV.',fill='black')
    draw.text((95,677),'Circle: all case criteria passed. Cross: one or more failed. See JSON/CSV.',fill='black')
    image.save(path,format='PNG')


def qualify_prf(output, *, base=None):
    """FR : Sortie neuve, calcul ouvert, puis intégrité avant JSON canonique.
    EN: Run qualification into a new local folder. Numerical/timing failures
    retain valid failed evidence; source changes invalidate every derived product.
    """
    started = time.perf_counter()
    base = Path.cwd() if base is None else Path(base)
    output = S1._safe(output,base)
    if output.exists():
        raise ValueError('Sortie existante ; choisir un autre dossier. / Output exists; choose another folder.')
    prf.check_version()
    # FR : Sceller aussi l'objet, pas seulement les empreintes comparées ensuite.
    # EN: Preserve the initial provenance even if a provider reuses mutable dicts.
    initial = copy.deepcopy(source_profile())
    initial_sources = dict(initial['sources'])
    snapshot = resource_snapshot(base)
    _resource_check(snapshot,ESTIMATED_ARRAY_BYTES)
    output.mkdir(parents=True,exist_ok=False)
    report = dict(pixel_integrated_prf_qualification_schema_version='1.0',
        record_kind='open_synthetic_prf_qualification', input_kind='synthetic',
        parameters=PARAMETERS, source_profile=initial,
        module_import_seconds=_IMPORT_SECONDS, initial_resources=snapshot,
        cases=[], derivatives=[], benchmark=None, products=[], errors=[],
        execution_complete=False, numerical_passed=False,timing_passed=False,qualification_passed=False,
        source_integrity={},all_sources_unchanged=False,all_generated_products_invalidated=False,
        product_interpretation_warning=None, fits_files_opened=0, stellar_fit_run=False,
        measured_centroid_available=False,stellar_registration_run=False,
        identities_confirmed=False,motion_validated=False,physical_model_validated=False,
        reserved_benchmark=False,source_paths_accessed=False)
    try:
        report['cases'],report['derivatives'] = _numeric_cases()
        _resource_check(resource_snapshot(base),ESTIMATED_ARRAY_BYTES)
        report['benchmark'] = _benchmark()
        _resource_check(resource_snapshot(base),ESTIMATED_ARRAY_BYTES)
    except (ValueError,OSError,RuntimeError,FloatingPointError,MemoryError,OverflowError) as exc:
        report['errors'].append(f'calculation_error: {type(exc).__name__}: {exc}')
    products = [
        ('cases.csv',report['cases'],['case_id','flux','x_0','y_0','sigma_x','sigma_y','rho',
            'computation_complete','reference_convergence_max_abs','reference_converged',
            'integrated_value_max_abs_error','integrated_value_passed','finite_grid_sum',
            'finite_grid_flux_abs_error','finite_grid_flux_passed','finite_grid_minimum',
            'numerical_positivity_passed','derivative_step_max_abs_difference','derivatives_passed',
            'numerical_passed','error']),
        ('derivatives.csv',report['derivatives'],['case_id','parameter','step',
            'reference_convergence_max_abs','reference_converged','derivative_max_abs_error','derivative_passed']),
        ('benchmark.csv',(report['benchmark'] or {}).get('repetitions',[]),
            ['repetition','evaluation_count','duration_seconds','masked_grid_max_abs_error'])]
    for name,rows,fields in products:
        try:
            _csv(output/name,rows,fields); report['products'].append(name)
        except (ValueError,OSError,MemoryError) as exc:
            report['errors'].append(f'product_error:{name}: {type(exc).__name__}: {exc}')
    try:
        _figure(output/'qualification.png',report['cases']); report['products'].append('qualification.png')
    except (ValueError,OSError,MemoryError) as exc:
        report['errors'].append(f'product_error:qualification.png: {type(exc).__name__}: {exc}')
    # FR : Après tous les produits, avant le bilan canonique ; aucun écrêtage.
    # EN: Final source recheck follows CSV/media generation, not merely arithmetic.
    try:
        final_sources=source_profile()['sources']; original=initial_sources
        report['source_integrity']={name:'unchanged' if original.get(name)==final_sources.get(name) else 'changed'
            for name in sorted(set(original)|set(final_sources))}
        unchanged=bool(report['source_integrity']) and all(v=='unchanged' for v in report['source_integrity'].values())
    except (ValueError,OSError,RuntimeError) as exc:
        report['source_integrity']={'source_profile':'unreadable'}; unchanged=False
        report['errors'].append(f'source_recheck_error: {exc}')
    report['all_sources_unchanged']=unchanged
    report['all_generated_products_invalidated']=not unchanged
    if not unchanged:
        report['errors'].append('source_integrity_failed')
        report['product_interpretation_warning']='Produits invalides après modification de source. / Products invalid after source modification.'
    benchmark=report['benchmark'] or {}
    report['execution_complete']=bool(len(report['cases'])==32 and len(report['derivatives'])==320
        and all(row.get('computation_complete') is True for row in report['cases'])
        and benchmark.get('complete') is True and len(report['products'])==4 and not report['errors'])
    report['numerical_passed']=bool(len(report['cases'])==32 and len(report['derivatives'])==320
        and all(row.get('numerical_passed') is True for row in report['cases'])
        and all(row.get('derivative_passed') is True for row in report['derivatives'])
        and benchmark.get('masked_grid_passed') is True)
    report['timing_passed']=benchmark.get('timing_passed') is True
    report['qualification_passed']=bool(report['execution_complete'] and report['numerical_passed']
        and report['timing_passed'] and unchanged)
    report['status']='complete' if report['execution_complete'] else 'partial'
    report['duration_seconds']=time.perf_counter()-started
    report['exit_code']=0 if report['qualification_passed'] else 2
    with (output/'qualification.json').open('x',encoding='utf-8') as stream:
        json.dump(report,stream,ensure_ascii=False,indent=2,allow_nan=False)
    return report


def main(argv=None):
    parser=argparse.ArgumentParser(description='Qualifier la PRF sur cas fictifs. / Qualify PRF on synthetic cases.')
    parser.add_argument('--output',required=True,help='Dossier local neuf. / New folder beneath local/.')
    args=parser.parse_args(argv)
    try:
        report=qualify_prf(args.output)
        print(json.dumps({key:report[key] for key in ('status','execution_complete','numerical_passed',
            'timing_passed','qualification_passed','all_sources_unchanged','exit_code')},ensure_ascii=False))
        return report['exit_code']
    except (ValueError,OSError,RuntimeError,MemoryError,OverflowError) as exc:
        print('Qualification refusée ou interrompue. / Qualification refused or interrupted: '+str(exc),file=sys.stderr)
        return 1


if __name__=='__main__':
    raise SystemExit(main())
