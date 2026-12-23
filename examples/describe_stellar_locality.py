# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Décrire les échelles S22 depuis les JSON, sans nouveau modèle.
EN: Describe S22 scales from JSON without a new model.
No historical driver, image reader or numerical package is imported.
"""
import argparse
import copy
import hashlib
import html
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(ROOT))).absolute()
GRID=(-.5,-.25,0.,.25,.5)
RADII_SQUARED=(0.,.0625,.125,.25,.3125,.5)
ROLES=('reference','witness')
PREREQUISITES=('rank','condition','convergence','bounds','historical_scale','centre_covariance')
SHA=re.compile(r'[0-9a-fA-F]{64}\Z')
_READ_PINS={}

def _safe(path,*,json_only=True):
    """FR : Refuser liens et autres supports avant ouverture.
    EN: Refuse links and other drives before opening a path.
    """
    path=Path(path)
    if '..' in path.parts or (PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:'):
        raise ValueError('Chemin hors périmètre. / Path outside scope.')
    if not path.is_absolute():path=BASE/path
    path=Path(os.path.abspath(path))
    if not path.is_relative_to(BASE/'local') or json_only and path.suffix.lower()!='.json':raise ValueError('JSON local requis. / Local JSON required.')
    for part in reversed((path,*path.parents)):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Lien refusé. / Link refused.')
    return path

def _hash(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def _fail(message):raise ValueError(message)
def _pairs(items):
    result={}
    for key,value in items:
        if key in result:raise ValueError('Clé JSON répétée. / Duplicate JSON key.')
        result[key]=value
    return result
def _load_verified(path,digest=None):
    path=_safe(path)
    if digest is not None and (not isinstance(digest,str) or not SHA.fullmatch(digest)):raise ValueError('SHA complet requis. / Complete SHA required.')
    raw=path.read_bytes();actual=hashlib.sha256(raw).hexdigest()
    if digest is not None and actual!=digest.lower():raise ValueError('Empreinte différente. / Hash differs.')
    if str(path) in _READ_PINS and _READ_PINS[str(path)]!=actual:raise ValueError('JSON changé pendant lecture. / JSON changed during reading.')
    _READ_PINS[str(path)]=actual
    result=json.loads(raw,object_pairs_hook=_pairs,parse_constant=lambda value:_fail('Nombre JSON non fini. / Nonfinite JSON number.'))
    if not isinstance(result,dict):raise ValueError('Objet JSON requis. / JSON object required.')
    return result,path,actual

def _same(a,b):
    if type(a) is not type(b):return False
    if isinstance(a,dict):return a.keys()==b.keys() and all(_same(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(_same(x,y) for x,y in zip(a,b))
    return a==b
def _finite(value):
    if type(value) not in (int,float):return False
    try:return math.isfinite(value)
    except OverflowError:return False
def _near(a,b):return _finite(a) and _finite(b) and abs(a-b)<=1e-10*max(1.,abs(a),abs(b))
def _complete(document):
    return document.get('complete') is True and document.get('products_valid') is True and type(document.get('exit_code')) is int and document['exit_code']==0

def _check_pin_list(pins):
    if not isinstance(pins,list):raise ValueError('Liste de références requise. / Reference list required.')
    for pin in pins:
        if not isinstance(pin,dict) or set(pin)!={'path','sha256'}:raise ValueError('Référence invalide. / Invalid reference.')
        _load_verified(pin['path'],pin['sha256'])

def _expected():
    # FR : Même grille entière ; aucun sous-ensemble favorable.
    # EN: The same whole grid; no favourable subset.
    return {letter+'/'+str(ix)+'/'+str(iy):dict(cell_id=letter+'/'+str(ix)+'/'+str(iy),problem_id=letter,group_index=g,
        group_id=('parity_00','parity_01')[g],delta_pixels=[x,y]) for g,letter in enumerate(('A','B')) for ix,x in enumerate(GRID) for iy,y in enumerate(GRID)}

def _validate_bundle(plan,comparison,plan_sha):
    """FR : Relier chaque paire à ses lignes sources exactes.
    EN: Link each pair to its exact source rows.
    Different historical summary keys are validated through received row fields.
    """
    profile=plan.get('source_profile')
    if (plan.get('schema')!='gar-accepted-witness-plan-1' or comparison.get('schema')!='gar-accepted-witness-comparison-1'
        or not _complete(plan) or not _complete(comparison) or comparison.get('execution_complete') is not True
        or not isinstance(profile,dict) or not _same(profile,comparison.get('source_profile_before')) or not _same(profile,comparison.get('source_profile_after'))
        or comparison.get('plan_sha256')!=plan_sha.lower() or plan.get('input_kind') not in ('synthetic','private_local_copy')
        or comparison.get('input_kind')!=plan['input_kind']):raise ValueError('Filiation S22 invalide. / Invalid S22 lineage.')
    for doc in (plan,comparison):
        for field in ('historical_decisions_changed','new_covariance_computed','old_receipts_requalified','physical_cause_inferred','global_nuisance_minimum_verified','instrumental_precision_qualified','best_cell_selected'):
            if doc.get(field) is not False:raise ValueError('Portée scientifique différente. / Scientific scope differs.')
    if comparison.get('absolute_costs_cross_subtracted') is not False:raise ValueError('Coûts propres requis. / Individual costs required.')
    manifest=plan.get('manifest',{});frame=manifest.get('frame');shared_frame=None
    if manifest.get('input_kind')!=plan['input_kind'] or not isinstance(frame,dict):raise ValueError('Cadre de manifeste absent. / Missing manifest frame.')
    if type(frame.get('epoch')) is not int or frame['epoch']!=0 or not isinstance(frame.get('sha256'),str) or not SHA.fullmatch(frame['sha256']):raise ValueError('Référence de pose invalide. / Invalid frame reference.')
    declared=frame.get('local_copy')
    if (not isinstance(declared,str) or '\\' in declared or PureWindowsPath(declared).drive or '..' in Path(declared).parts
        or Path(declared).is_absolute() or not Path(declared).parts or Path(declared).parts[0]!='local' or Path(declared).suffix.lower() not in ('.fit','.fits')):
        raise ValueError('Référence de copie invalide. / Invalid copy reference.')
    # FR : Comparer les références déclarées, sans ouvrir ou statuer le FITS.
    # EN: Compare declared references without opening or statting the FITS.
    for role in ROLES:
        data=plan.get('roles',{}).get(role,{ });selection=data.get('selection',{});f=selection.get('frame');shape=selection.get('shape_native');reader=selection.get('reader_descriptor')
        if (not isinstance(f,dict) or not isinstance(shape,list) or len(shape)!=2 or any(type(n) is not int or n<=0 for n in shape)
            or shape!=frame.get('shape_native') or shape!=f.get('shape_native') or not isinstance(reader,dict) or reader!=f.get('reader_descriptor')
            or reader.get('dimensions')!=shape or reader.get('synthetic') is not (plan['input_kind']=='synthetic')
            or any(not _same(f.get(k),v) for k,v in frame.items())):raise ValueError('Cadres ou lecteurs incohérents. / Inconsistent frames or readers.')
        if shared_frame is None:shared_frame=f
        elif not _same(shared_frame,f):raise ValueError('Deux copies différentes. / Different copies.')
        problems=data.get('problems')
        if not isinstance(problems,list) or len(problems)!=2 or not isinstance(manifest.get(role+'_label'),str):raise ValueError('Deux problèmes étiquetés requis. / Two labelled problems required.')
        for i,problem in enumerate(problems):
            expected_problem=dict(problem_id=('A','B')[i],epoch=0,label=manifest[role+'_label'],group_id=('parity_00','parity_01')[i],case_id='primary')
            if not isinstance(problem,dict) or not _same(problem,expected_problem):raise ValueError('Identité de problème substituée. / Problem identity substituted.')
    expected=_expected();pairs=comparison.get('pairs')
    if not isinstance(pairs,list) or len(pairs)!=50:raise ValueError('Cinquante paires requises. / Fifty pairs required.')
    lookup={}
    for pair in pairs:
        if not isinstance(pair,dict) or pair.get('cell_id') not in expected or pair['cell_id'] in lookup:raise ValueError('Paire répétée ou substituée. / Duplicate or substituted pair.')
        entry=expected[pair['cell_id']]
        if any(not _same(pair.get(k),entry[k]) for k in ('group_id','delta_pixels')):raise ValueError('Grille différente. / Grid differs.')
        lookup[pair['cell_id']]=pair
    pins=comparison.get('summary_pins')
    if not isinstance(pins,list) or len(pins)!=2 or len({p.get('path') for p in pins if isinstance(p,dict)})!=2:raise ValueError('Deux résumés distincts requis. / Two distinct summaries required.')
    summaries={};summary_rows={}
    for pin in pins:
        doc,_,_=_load_verified(pin['path'],pin['sha256']);role=doc.get('role')
        if (role not in ROLES or role in summaries or doc.get('schema')!='gar-accepted-witness-summary-1' or not _complete(doc)
            or doc.get('execution_complete') is not True or doc.get('plan_sha256')!=plan_sha.lower() or doc.get('input_kind')!=plan['input_kind']
            or not _same(doc.get('source_profile_before'),profile) or not _same(doc.get('source_profile_after'),profile)):
            raise ValueError('Résumé substitué ou incomplet. / Substituted or incomplete summary.')
        rows=doc.get('cells')
        if not isinstance(rows,list) or len(rows)!=50:raise ValueError('Cinquante états par rôle requis. / Fifty states per role required.')
        rowmap={}
        data=plan['roles'][role]
        if len(data['selection']['source_cases'])!=2 or [p['group_id'] for p in data['problems']]!=['parity_00','parity_01']:
            raise ValueError('Deux groupes ordonnés requis. / Two ordered groups required.')
        for row in rows:
            if not isinstance(row,dict) or row.get('cell_id') not in expected or row['cell_id'] in rowmap:raise ValueError('État répété ou substitué. / Duplicate or substituted state.')
            entry=expected[row['cell_id']]
            if any(not _same(row.get(k),v) for k,v in entry.items()):raise ValueError('Identité de cellule différente. / Cell identity differs.')
            baseline=data['selection']['source_cases'][entry['group_index']];pair=lookup[row['cell_id']].get(role)
            if not isinstance(pair,dict) or pair.get('historical_baseline_status')!=baseline.get('status') or pair.get('historical_baseline_accepted') is not baseline.get('accepted') or not _same(pair.get('historical_Q0'),baseline.get('weighted_rss')):
                raise ValueError('Baseline substituée. / Baseline substituted.')
            result=row.get('result');diagnostic=row.get('diagnostic')
            if not isinstance(result,dict) or result.get('status') not in ('computed','failed','not_executable') or diagnostic is not None and not isinstance(diagnostic,dict):raise ValueError('Résultat absent. / Missing result.')
            if not _same(diagnostic,pair.get('diagnostic')) or not _same(result.get('linear_active_bounds'),pair.get('linear_active_bounds')) or not _same(result.get('nonlinear_active_bounds'),pair.get('nonlinear_active_bounds')):
                raise ValueError('Diagnostic ou bornes substitués. / Diagnostic or bounds substituted.')
            if result['status']=='computed':
                q=result.get('Q_final');q0=baseline.get('weighted_rss')
                if not _finite(q) or q<0 or not _finite(q0) or q0<0 or result.get('nonlinear_success') is not True or pair.get('state')!='computed' or not _near(pair.get('delta_Q'),q-q0):
                    raise ValueError('Coût calculé incohérent. / Inconsistent computed cost.')
                quadratic=result.get('quadratic')
                if not _same(quadratic,pair.get('historical_quadratic')) or ('historical_quadratic' in row and not _same(quadratic,row['historical_quadratic'])):
                    raise ValueError('Référence GN substituée. / GN reference substituted.')
                if 'observed_delta_Q' in row and not _near(row['observed_delta_Q'],q-q0):raise ValueError('Différence de coût incohérente. / Inconsistent cost change.')
            elif pair.get('state')=='computed' or pair.get('delta_Q') is not None or pair.get('historical_quadratic') is not None:
                raise ValueError('Échec promu en calcul. / Failure promoted to computation.')
            rowmap[row['cell_id']]=row
        _check_pin_list(doc.get('sealed_phase_pins',[]));summaries[role]=doc;summary_rows[role]=rowmap
    if set(summaries)!=set(ROLES):raise ValueError('Deux rôles requis. / Two roles required.')
    _check_pin_list(plan.get('source_json_pins',[]))
    return dict(pairs=lookup,rows=summary_rows,summaries=summaries,expected=expected)

def _describe_state(role,entry,baseline,pair_role,summary_row):
    """FR : Décrire trois échelles, sans créer de covariance.
    EN: Describe three scales without creating covariance.
    Missing or invalid scales remain explicitly unknown.
    """
    dx,dy=entry['delta_pixels'];radius2=dx*dx+dy*dy;unknown={};shape=baseline.get('shape')
    shape=shape if isinstance(shape,dict) else {};axes=[]
    for key,value in zip(('sigma_x','sigma_y'),(dx,dy)):
        width=shape.get(key)
        if _finite(width) and width>0 and math.isfinite(value/width):axes.append(value/width)
        else:axes.append(None);unknown[key]='missing_or_invalid_baseline_width'
    width_norm=None if any(x is None for x in axes) else math.hypot(*axes)
    if width_norm is not None and not math.isfinite(width_norm):width_norm=None
    if width_norm is None:unknown['width_relative_distance']='one_or_more_axis_widths_unknown'
    state=pair_role.get('state');q0=baseline.get('weighted_rss');observed=pair_role.get('delta_Q')
    relative=observed/max(1.,abs(q0)) if state=='computed' and _finite(observed) and _finite(q0) and q0>=0 else None
    if relative is None:unknown['own_relative_cost_change']='cost_missing_or_state_not_computed'
    gn=pair_role.get('historical_quadratic');gn=gn if isinstance(gn,dict) else {};prereq=gn.get('prerequisites');prereq=prereq if isinstance(prereq,dict) else {}
    reason=None
    if state!='computed':reason='state_not_computed'
    elif gn.get('available') is not True:reason=gn.get('reason') or 'historical_GN_unavailable'
    elif gn.get('regular_interpretation') is not True:reason='historical_regular_interpretation_unavailable'
    elif any(prereq.get(k)!='met' for k in PREREQUISITES):reason='historical_prerequisite_missing_or_not_met'
    inflation=gn.get('I');pred=gn.get('predicted_delta_Q')
    if reason is None and (not _finite(inflation) or inflation<=0):reason='stored_inflation_missing_or_invalid'
    if reason is None and (not _finite(pred) or pred<0):reason='stored_prediction_missing_or_invalid'
    # FR : Deux racines évitent un débordement intermédiaire du quotient.
    # EN: Two square roots avoid intermediate quotient overflow.
    formal=None if reason is not None else math.sqrt(pred)/math.sqrt(inflation)
    if formal is not None and not math.isfinite(formal):formal=None;reason='formal_distance_nonfinite'
    if reason is not None:unknown['formal_distance']=reason
    ratio=None
    if radius2==0:unknown['observed_over_predicted_ratio']='centre_has_no_ratio'
    elif reason is not None:unknown['observed_over_predicted_ratio']=reason
    elif pred<=0:unknown['observed_over_predicted_ratio']='prediction_not_strictly_positive'
    elif not _finite(observed):unknown['observed_over_predicted_ratio']='observed_cost_change_missing'
    else:
        ratio=observed/pred
        if not math.isfinite(ratio):ratio=None;unknown['observed_over_predicted_ratio']='ratio_nonfinite'
    if pair_role.get('diagnostic') is None:unknown['diagnostic']='not_recorded'
    return dict(role=role,cell_id=entry['cell_id'],group_id=entry['group_id'],delta_pixels=[dx,dy],state=state,
        historical_baseline_status=baseline.get('status'),historical_baseline_accepted=baseline.get('accepted'),
        native_radius_squared_pixels2=radius2,native_distance_pixels=math.hypot(dx,dy),axis_displacement_widths=axes,width_relative_distance=width_norm,
        formal_distance=formal,stored_GN=copy.deepcopy(gn),own_delta_Q=observed,own_Q0=q0,own_relative_cost_change=relative,
        observed_over_predicted_ratio=ratio,unknown_reasons=unknown,diagnostic=copy.deepcopy(pair_role.get('diagnostic')),
        linear_active_bounds=copy.deepcopy(pair_role.get('linear_active_bounds')),nonlinear_active_bounds=copy.deepcopy(pair_role.get('nonlinear_active_bounds')))

def _bins(states):
    """FR : Six rayons prédéclarés, sans nouveau seuil. EN: Six preregistered radii, without a new threshold."""
    result=[]
    for role in ROLES:
        for group in ('parity_00','parity_01'):
            for radius in RADII_SQUARED:
                subset=[s for s in states if s['role']==role and s['group_id']==group and s['native_radius_squared_pixels2']==radius]
                record=dict(role=role,group_id=group,native_radius_squared_pixels2=radius,states=len(subset),cell_ids=[s['cell_id'] for s in subset],metrics={})
                for metric in ('native_distance_pixels','width_relative_distance','formal_distance','own_relative_cost_change','observed_over_predicted_ratio'):
                    values=[s[metric] for s in subset if s[metric] is not None]
                    record['metrics'][metric]=dict(known=len(values),unknown=len(subset)-len(values),minimum=min(values) if values else None,maximum=max(values) if values else None)
                result.append(record)
    return result

def _report(result):
    lines=['# Échelles des déplacements / Displacement scales','',
        '50 paires, 100 états conservés. / 50 pairs, 100 retained states.',
        'Aucun nouveau fit, pixel, gradient ou covariance. / No new fit, pixel, gradient or covariance.','',
        'La distance native vaut hypot(dx,dy), en pixels. / Native distance is hypot(dx,dy), in pixels.',
        'Chaque axe est divisé par sa largeur de baseline. / Each axis is divided by its baseline width.',
        'La norme des axes ne corrige pas rho. / The axis norm does not correct rho.',
        'La distance formelle vaut sqrt(GN/I), depuis les valeurs enregistrées seulement.',
        'Formal distance is sqrt(GN/I), using recorded values only.',
        'Ce nombre n’est ni une probabilité ni une incertitude instrumentale validée.',
        'This number is neither a probability nor a validated instrumental uncertainty.',
        'Le coût relatif propre vaut deltaQ/max(1,abs(Q0)). / Individual relative cost is deltaQ/max(1,abs(Q0)).',
        'Au centre, le rapport observé/prédit reste inconnu. / At the centre, observed/predicted ratio stays unknown.',
        'Les inconnues ne deviennent pas des zéros. / Unknown values never become zeros.','',
        '| Rôle / Role | Groupe / Group | Rayon carré / Squared radius (px²) | États / States | Distance formelle / Formal distance | Rapport / Ratio |',
        '|---|---|---:|---:|---|---|']
    def limits(metric):
        if metric['known']==0:return 'inconnu / unknown'
        return format(metric['minimum'],'.7g')+' … '+format(metric['maximum'],'.7g')+' ('+str(metric['unknown'])+' inconnus / unknown)'
    for b in result['bins']:
        lines.append('| '+b['role']+' | '+b['group_id']+' | '+str(b['native_radius_squared_pixels2'])+' | '+str(b['states'])+' | '+limits(b['metrics']['formal_distance'])+' | '+limits(b['metrics']['observed_over_predicted_ratio'])+' |')
    lines+=['','Les six classes sont fixées par la grille entière. / The entire grid fixes the six classes.',
        'Aucun seuil de localité, corrélation, meilleure position ou admission n’est ajusté.',
        'No locality threshold, correlation, best position or admission is fitted.',
        'Les fonds, bruits et références restent propres à chaque problème.',
        'Background, noise and references remain specific to each problem.',
        'Cette description ne démontre aucune cause des refus. / This description establishes no cause of refusals.',
        'Les arrêts et bornes restent enregistrés, sans nouveau minimum global certifié.',
        'Stopping conditions and bounds remain recorded, without a certified global minimum.']
    return '\n'.join(lines)+'\n'

def _svg(result):
    """FR : Nuages descriptifs sans régression. EN: Descriptive scatter plots without regression."""
    colors={('reference','parity_00'):'#005a9c',('reference','parity_01'):'#276843',('witness','parity_00'):'#9b3b00',('witness','parity_01'):'#6c318a'}
    shapes={key:kind for key,kind in zip(colors,('circle','square','diamond','triangle'))}
    names=dict(circle='cercle / circle',square='carré / square',diamond='losange / diamond',triangle='triangle')
    def marker(x,y,key,label):
        color=colors[key];kind=shapes[key];size=3.5
        if kind=='circle':element='<circle cx="'+str(x)+'" cy="'+str(y)+'" r="'+str(size)+'"'
        elif kind=='square':element='<rect x="'+str(x-size)+'" y="'+str(y-size)+'" width="7" height="7"'
        else:
            points=[(x,y-size),(x+size,y+size),(x-size,y+size)] if kind=='triangle' else [(x,y-size),(x+size,y),(x,y+size),(x-size,y)]
            element='<polygon points="'+' '.join(str(a)+','+str(b) for a,b in points)+'"'
        return element+' fill="'+color+'" stroke="#17212b" stroke-width="0.5" fill-opacity="0.75"><title>'+html.escape(label)+'</title></'+('circle' if kind=='circle' else 'rect' if kind=='square' else 'polygon')+'>'
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="640" viewBox="0 0 1200 640" role="img" aria-labelledby="title desc">',
        '<title id="title">Échelles des déplacements / Displacement scales</title>',
        '<desc id="desc">Deux nuages comparent la distance native aux distances relatives aux largeurs et formelles. Couleur et forme identifient chaque série. Les points coïncidents peuvent se masquer, sans décalage artificiel. Les inconnues restent décrites dans le JSON. / Two panels compare native distance with width-relative and formal distance. Color and shape identify each series. Coincident points may overlap without jitter. Unknown values remain described in JSON; no regression or fitted boundary.</desc>',
        '<rect width="1200" height="640" fill="white"/><g font-family="sans-serif" fill="#17212b">',
        '<text x="25" y="32" font-size="20">100 états / states — aucune régression / no regression</text>']
    for panel,metric in enumerate(('width_relative_distance','formal_distance')):
        left=75+panel*590;top=85;width=470;height=395
        valid=[s for s in result['states'] if s[metric] is not None];maximum=max([s[metric] for s in valid] or [1.]);maximum=maximum if maximum>0 else 1.
        xmax=math.sqrt(.5)
        parts+=['<text x="'+str(left)+'" y="65" font-size="16">'+html.escape(metric)+' (sans unité / dimensionless)</text>',
            '<path d="M '+str(left)+' '+str(top)+' V '+str(top+height)+' H '+str(left+width)+'" fill="none" stroke="#17212b"/>']
        for radius in RADII_SQUARED:
            x=left+math.sqrt(radius)/xmax*width
            parts.append('<text x="'+str(x-10)+'" y="'+str(top+height+21)+'" font-size="12">'+format(math.sqrt(radius),'.3g')+'</text>')
        for s in valid:
            x=left+s['native_distance_pixels']/xmax*width;y=top+height-(s[metric]/maximum)*height
            label=s['role']+'/'+s['group_id']+'/'+s['cell_id']+'; dx,dy='+str(s['delta_pixels'])+'; '+metric+'='+format(s[metric],'.9g')
            parts.append(marker(x,y,(s['role'],s['group_id']),label))
        parts+=['<text x="'+str(left)+'" y="'+str(top+height+46)+'" font-size="14">Distance native / Native distance (px)</text>',
            '<text x="'+str(left)+'" y="'+str(top+height+68)+'" font-size="13">y : 0 … '+format(maximum,'.7g')+' ; inconnus / unknown : '+str(100-len(valid))+'</text>']
    for i,(key,color) in enumerate(colors.items()):
        x=20+i*295;parts.append(marker(x,578,key,names[shapes[key]]))
        parts.append('<text x="'+str(x+12)+'" y="583" fill="#17212b" font-size="13">'+html.escape('/'.join(key)+'; '+names[shapes[key]])+'</text>')
    parts.append('<text x="25" y="625" font-size="14">Points coïncidents possibles / Points may overlap ; valeurs individuelles conservées / individual values retained</text>')
    return '\n'.join(parts+['</g></svg>'])

def _write(path,value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        if isinstance(value,dict):json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        else:stream.write(value)

def _publish(out,result,integrity):
    """FR : Invalider une sortie si son dernier contrôle échoue.
    EN: Invalidate output if its final check fails.
    """
    out=Path(out)
    try:
        integrity();result.update(complete=True,products_valid=True,exit_code=0,completion_scope='through_final_integrity_check_only')
        _write(out/'analysis.json',result);integrity()
        _write(out/'report.md',_report(result));integrity()
        _write(out/'scales.svg',_svg(result));integrity()
    except Exception as exc:
        result.update(complete=False,products_valid=False,exit_code=2,integrity_error=type(exc).__name__+': '+str(exc))
        if (out/'analysis.json').is_file():
            with (out/'analysis.json').open('w',encoding='utf-8',newline='\n') as stream:json.dump(result,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        if not (out/'failure.json').exists():_write(out/'failure.json',dict(complete=False,products_valid=False,exit_code=2,error=type(exc).__name__+': '+str(exc)))
        raise

def analyze(plan_path,*,expected_plan_sha,comparison_path,expected_comparison_sha,output):
    """FR : Lire les preuves, décrire chaque état, publier après contrôles.
    EN: Read evidence, describe every state, publish after checks.
    """
    _READ_PINS.clear();source=Path(__file__).absolute();source_sha=_hash(source)
    plan,pp,pd=_load_verified(plan_path,expected_plan_sha);comparison,cp,cd=_load_verified(comparison_path,expected_comparison_sha)
    bundle=_validate_bundle(plan,comparison,pd);states=[]
    for cid,entry in bundle['expected'].items():
        for role in ROLES:
            base=plan['roles'][role]['selection']['source_cases'][entry['group_index']]
            states.append(_describe_state(role,entry,base,bundle['pairs'][cid][role],bundle['rows'][role][cid]))
    if len(states)!=100:raise ValueError('Cent états requis. / One hundred states required.')
    out=_safe(output,json_only=False)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True)
    result=dict(schema='gar-stellar-locality-analysis-1',input_kind=plan['input_kind'],source_sha256=source_sha,
        S22_source_profile=copy.deepcopy(plan['source_profile']),input_plan_sha256=pd,input_comparison_sha256=cd,
        input_JSON_pins=[dict(path=Path(p).relative_to(BASE).as_posix(),sha256=h) for p,h in _READ_PINS.items()],
        counts=dict(pairs=50,states=100),states=states,bins=_bins(states),predeclared_native_radius_squared_pixels2=list(RADII_SQUARED),
        new_fits=0,new_pixel_decodes=0,new_PRF_calls=0,new_gradient_calls=0,new_covariance_computed=False,historical_decisions_changed=False,
        locality_threshold_fitted=False,correlation_fitted=False,best_position_selected=False,physical_cause_inferred=False,instrumental_precision_qualified=False)
    def integrity():
        if _hash(source)!=source_sha:raise ValueError('Pilote modifié. / Driver changed.')
        for path,digest in _READ_PINS.items():
            if _hash(_safe(path))!=digest:raise ValueError('Entrée modifiée. / Input changed.')
    _publish(out,result,integrity);return result

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);commands=parser.add_subparsers(dest='command',required=True)
    child=commands.add_parser('analyze');child.add_argument('plan',type=Path);child.add_argument('--expected-plan-sha',required=True)
    child.add_argument('--comparison',type=Path,required=True);child.add_argument('--expected-comparison-sha',required=True);child.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(argv)
    try:
        analyze(args.plan,expected_plan_sha=args.expected_plan_sha,comparison_path=args.comparison,expected_comparison_sha=args.expected_comparison_sha,output=args.output);return 0
    except Exception as exc:
        print('Description des échelles interrompue / Scale description interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
