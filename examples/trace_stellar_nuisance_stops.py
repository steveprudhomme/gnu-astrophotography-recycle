# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tracer vingt arrêts sans changer les calculs de nuisances S16.
EN: Trace twenty stops without changing S16 nuisance calculations.

The relay retains OptimizeResult references without reading stop fields until
all twenty full dictionaries match original S16 phase results. No new residual,
model, gradient, Jacobian, initialisation, covariance or optimisation alternative.
Prepare/summarize use standard libraries; only trace reads three fictional NPY.
"""
import argparse
from collections import Counter
import copy
import hashlib
import html
import importlib.util
import json
import math
from pathlib import Path
import sys
import time
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
S16_PATH = 'examples/profile_stellar_centre_information.py'
S16_SHA = '610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37'
CELL_IDS = (
    '0/parity_00/0/0','1/parity_00/3/3','1/parity_01/0/4','1/parity_01/1/2',
    '1/parity_01/1/3','1/parity_10/0/0','1/parity_10/2/3','1/parity_10/3/2',
    '1/parity_10/3/4','1/parity_10/4/3','1/parity_11/1/4','1/parity_11/2/1',
    '1/parity_11/3/0','3/parity_00/3/3','3/parity_01/1/1','3/parity_01/3/0',
    '3/parity_01/3/1','3/parity_11/3/0','3/parity_11/4/1','3/parity_11/4/3')
STOP_FIELDS = ('status','message','optimality','njev','jac','grad','x','fun','cost','nfev','active_mask','success')
TOLERANCE = 1e-10
_S16 = None


def _s16():
    """FR : Charger uniquement les octets S16 figés, sans moteur anticipé.
    EN: Load only frozen S16 bytes without an early numerical-engine import.
    """
    global _S16
    if _S16 is None:
        path = ROOT/S16_PATH
        for ancestor in (path,*path.parents):
            if ancestor.is_symlink() or getattr(ancestor,'is_junction',lambda:False)():
                raise ValueError('Source liée refusée. / Linked source refused.')
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != S16_SHA:
            raise ValueError('Source S16 différente. / Frozen S16 source differs.')
        spec = importlib.util.spec_from_file_location('_gar_stop_trace_s16',path)
        module = importlib.util.module_from_spec(spec)
        exec(compile(raw,str(path),'exec'),module.__dict__)
        _S16 = module
    return _S16


def _profile():
    s16 = _s16()
    parent = s16._h14()._parent()
    if parent._sha(ROOT/S16_PATH) != S16_SHA:
        raise ValueError('S16 modifié. / S16 changed.')
    return dict(schema='gar-nuisance-stop-source-profile-1',s16_sha256=S16_SHA,
                s16_profile=s16._profile(),tool_sha256=parent._sha(Path(__file__)))


def _equivalent_strict(a,b):
    """FR : Types et structures exacts ; flottants finis selon le repère fixé.
    EN: Exact types and structure; finite floats use the fixed engineering marker.
    No missing field, integer counter or reason can be silently projected away.
    """
    if type(a) is not type(b):
        return False
    if type(a) is float:
        return math.isfinite(a) and math.isfinite(b) and abs(a-b)/max(1.,abs(a),abs(b)) <= TOLERANCE
    if isinstance(a,dict):
        return set(a) == set(b) and all(_equivalent_strict(a[key],b[key]) for key in a)
    if isinstance(a,list):
        return len(a) == len(b) and all(_equivalent_strict(x,y) for x,y in zip(a,b))
    return type(a) in (str,int,bool,type(None)) and a == b


def _relay(original,retained):
    """FR : Transmettre exactement et garder la référence, sans lire les champs.
    EN: Forward exactly and retain the reference without reading any fields.
    The original exception and every residual/Jacobian call remain unchanged.
    """
    def forwarded(*args,**kwargs):
        result = original(*args,**kwargs)
        retained.append(result)
        return result
    return forwarded


class _ReplayError(ValueError):
    """FR : Échec conservant les cas et les non-traités, sans trace prématurée.
    EN: Preserve cases and pending entries without premature diagnostic release.
    """
    def __init__(self,message, *, rows,pending,diagnostics=None,equivalence_gate_passed=False):
        super().__init__(message)
        self.rows = rows
        self.pending = pending
        self.diagnostics = [] if diagnostics is None else diagnostics
        self.equivalence_gate_passed = equivalence_gate_passed
        self.diagnostics_released = equivalence_gate_passed and bool(self.diagnostics)


def _serial(value):
    """FR : Transcrire les tableaux déjà calculés, sans évaluation du modèle.
    EN: Transcribe already-computed arrays without evaluating the model.
    Called only after the global equivalence gate.
    """
    if type(value) in (str,int,bool,type(None)):
        return value
    if type(value) is float:
        if not math.isfinite(value):
            raise ValueError('Diagnostic non fini. / Nonfinite diagnostic.')
        return value
    if isinstance(value,(list,tuple)):
        return [_serial(item) for item in value]
    if hasattr(value,'tolist'):
        return _serial(value.tolist())
    raise ValueError('Type de diagnostic non pris en charge. / Unsupported diagnostic type.')


def _finite(value,name, *, nonnegative=False,integer=False):
    if (type(value) not in ((int,) if integer else (int,float)) or not math.isfinite(value)
            or (nonnegative and value < 0)):
        raise ValueError('Diagnostic numérique invalide / Invalid diagnostic number: '+name)
    return value


def _validate_diagnostics(data,result,baseline):
    """FR : Coûts, dimensions et compteurs seulement ; aucun gradient recalculé.
    EN: Check costs, dimensions and counters only; do not recompute a gradient.
    """
    if not isinstance(data,dict) or set(data) != set(STOP_FIELDS):
        raise ValueError('Champs d’arrêt incomplets. / Incomplete solver-stop fields.')
    if (type(data['status']) is not int or data['status'] not in (1,2,3,4)
            or not isinstance(data['message'],str) or not data['message']
            or type(data['success']) is not bool or data['success'] is not result.get('nonlinear_success')):
        raise ValueError('État d’arrêt incohérent. / Inconsistent solver-stop state.')
    for name in ('optimality','cost'):
        _finite(data[name],name,nonnegative=True)
    for name in ('nfev','njev'):
        _finite(data[name],name,nonnegative=True,integer=True)
    if data['nfev'] != result.get('nonlinear_nfev') or not 1 <= data['nfev'] <= 300 or data['njev'] > data['nfev']:
        raise ValueError('Compteurs solveur différents. / Solver counters differ.')
    count = result.get('valid_pixel_count')
    if type(count) is not int or count-9 != baseline.get('degrees_of_freedom'):
        raise ValueError('Dimension historique différente. / Historical sample dimension differs.')
    for name,size in (('x',3),('grad',3),('active_mask',3),('fun',count)):
        if not isinstance(data[name],list) or len(data[name]) != size:
            raise ValueError('Dimension de diagnostic invalide / Invalid diagnostic dimension: '+name)
        for value in data[name]:
            _finite(value,name)
    if (not isinstance(data['jac'],list) or len(data['jac']) != count
            or any(not isinstance(row,list) or len(row) != 3 for row in data['jac'])):
        raise ValueError('Jacobien de nuisance mal formé. / Malformed nuisance Jacobian.')
    for row in data['jac']:
        for value in row:
            _finite(value,'jac')
    if any(value not in (-1,0,1) for value in data['active_mask']) or not _equivalent_strict(
            data['active_mask'],result.get('nonlinear_active_bounds')):
        raise ValueError('Bornes différentes. / Active bounds differ.')
    expected_shape = dict(sigma_x=math.exp(data['x'][0]),sigma_y=math.exp(data['x'][1]),rho=float(data['x'][2]))
    if not _equivalent_strict(expected_shape,result.get('final_shape')):
        raise ValueError('Vecteur final différent de la forme. / Final vector and shape differ.')
    twice_cost = 2.*data['cost']
    sum_squares = math.fsum(value*value for value in data['fun'])
    if (not _equivalent_strict(float(twice_cost),result.get('Q_final'))
            or not _equivalent_strict(float(sum_squares),result.get('Q_final'))):
        raise ValueError('Coût ou résidu incohérent. / Inconsistent cost or residual.')
    expected_calls = 2+data['nfev']+6*data['njev']
    if type(result.get('residual_calls')) is not int or result['residual_calls'] != expected_calls:
        raise ValueError('Appels résiduels différents. / Residual-call accounting differs.')
    return dict(costs_match=True,dimensions_match=True,counters_match=True,
                residual_call_formula='2+nfev+6*njev',gradient_recomputed=False,
                model_evaluations_added=0)


def _extract_diagnostics(opt,result,baseline):
    """FR : Lire les champs après vingt équivalences, jamais auparavant.
    EN: Read diagnostic fields after twenty equivalences, never before them.
    Missing/None/nonfinite required values are explicit technical failures.
    """
    data = {}
    missing = object()
    for name in STOP_FIELDS:
        value = getattr(opt,name,missing)
        if value is missing or value is None:
            raise ValueError('Champ d’arrêt absent / Missing solver-stop field: '+name)
        data[name] = _serial(value)
    checks = _validate_diagnostics(data,result,baseline)
    return dict(complete=True,status='complete',fields=data,checks=checks)


def _run_replays(engine,cases,context_for, *, emit=None,after_each=None):
    """FR : Porte globale avant toute extraction ; relais sur namespace copié.
    EN: Global gate before extraction; relay only in a copied engine namespace.
    Context creation adds no model evaluation; S16 retains its own final call.
    """
    if not isinstance(cases,list) or len(cases) != 20:
        raise ValueError('Vingt cas requis. / Twenty replay cases required.')
    retained,rows,diagnostics = [],[],[]
    copied = SimpleNamespace(**engine.__dict__)
    copied.least_squares = _relay(engine.least_squares,retained)
    gate = False
    try:
        for case in cases:
            context = context_for(case)
            count_before = len(retained)
            result = _s16()._fit_profile_cell(copied,context,case['baseline'],case['delta_pixels'],group=case['group_index'])
            matched = _equivalent_strict(result,case['original_result'])
            row = dict(cell_id=case['cell_id'],result=result,matched_original=matched)
            rows.append(row)
            if emit is not None:
                emit(row)
            if after_each is not None:
                after_each(case,context)
            if len(retained) != count_before+1 or not matched:
                raise ValueError('Résultat complet non reproduit. / Complete original result not reproduced.')
        if len(retained) != 20:
            raise ValueError('Vingt références solveur requises. / Twenty solver references required.')
        gate = True
        # FR : Aucun attribut diagnostique n'a été lu avant ce point.
        # EN: No diagnostic attribute has been read before this point.
        for case,row,opt in zip(cases,rows,retained):
            diagnostics.append(dict(cell_id=case['cell_id'],diagnostic=_extract_diagnostics(opt,row['result'],case['baseline'])))
        return dict(rows=rows,diagnostics=diagnostics,equivalence_gate_passed=True,diagnostics_released=True)
    except Exception as exc:
        completed={row['cell_id'] for row in rows}
        pending=[dict(cell_id=case['cell_id'],reason='replay_interrupted: '+type(exc).__name__)
                 for case in cases if case['cell_id'] not in completed]
        raise _ReplayError(type(exc).__name__+': '+str(exc),rows=rows,pending=pending,
            diagnostics=diagnostics,equivalence_gate_passed=gate) from exc


def _json_pin(path,expected=None):
    parent = _s16()._h14()._parent()
    path = Path(path)
    if path.suffix.lower() != '.json' or path.name.lower() == 'truth.json':
        raise ValueError('JSON explicitement nommé requis. / Explicitly named JSON required.')
    path = parent._safe_local(path)
    digest = parent._sha(path)
    if expected is not None and (not isinstance(expected,str) or not parent.SHA256.fullmatch(expected)
                                 or digest != expected.lower()):
        raise ValueError('Empreinte JSON différente. / JSON hash differs.')
    return parent._load(path),path,digest


def _bundle(s16_plan, *, expected_plan_sha,zero_path,profiles,comparison_path,expected_comparison_sha,profile):
    """FR : Vérifier plan, cinq phases et 400 cellules avant leur sélection.
    EN: Validate plan, five phases and 400 cells before selecting replay cases.
    Original raw phase results alone supply equivalence targets.
    """
    s16,h14 = _s16(),_s16()._h14()
    parent = h14._parent()
    if Path(s16_plan).suffix.lower() != '.json' or Path(s16_plan).name.lower() == 'truth.json':
        raise ValueError('Plan S16 JSON requis, hors vérité. / S16 JSON plan required, never truth.')
    plan,plan_path,old_profile = s16._load_plan(s16_plan,expected_plan_sha)
    if old_profile != profile['s16_profile']:
        raise ValueError('Filiation S16 différente. / S16 provenance differs.')
    zero,phase_pins = s16._read_product(zero_path,'zero',plan,expected_plan_sha,old_profile)
    if not isinstance(profiles,(list,tuple)) or len(profiles) != 4 or len({str(parent._safe_local(p)) for p in profiles}) != 4:
        raise ValueError('Quatre phases distinctes requises. / Four distinct phases required.')
    expected_zero_pins = [dict(path=s16._relative_path(item),sha256=digest) for item,digest in phase_pins]
    phases=[]
    source_by_id={row['cell_id']:row for row in zero['cells']}
    phase_path_by_id={}
    for index,directory in enumerate(profiles):
        phase,pins = s16._read_product(directory,'profile',plan,expected_plan_sha,old_profile,image_index=index)
        if phase.get('zero_product_pins') != expected_zero_pins:
            raise ValueError('Porte zéro de phase différente. / Phase zero gate differs.')
        phases.append(phase)
        phase_pins.extend(pins)
        for row in phase['cells']:
            if row['cell_id'] in source_by_id:
                raise ValueError('Cellule répétée. / Duplicate source cell.')
            source_by_id[row['cell_id']]=row
            phase_path_by_id[row['cell_id']]=pins[0]
    comparison,comparison_file,comparison_sha = _json_pin(comparison_path,expected_comparison_sha)
    for flag in ('complete','products_valid','sources_unchanged','inputs_unchanged','zero_gate_passed'):
        if comparison.get(flag) is not True:
            raise ValueError('Comparaison S16 incomplète / Incomplete S16 comparison: '+flag)
    for flag in ('truth_opened','truth_hashed','new_covariance_computed','best_cell_selected',
                 'warm_starts_used','historical_decisions_changed','physical_cause_inferred','real_images_authorized'):
        if comparison.get(flag) is not False:
            raise ValueError('Drapeau S16 invalide / Invalid S16 comparison flag: '+flag)
    if (comparison.get('schema') != 'gar-stellar-centre-information-comparison-1'
            or type(comparison.get('exit_code')) is not int or comparison['exit_code'] != 0
            or comparison.get('source_profile_before') != old_profile or comparison.get('source_profile_after') != old_profile
            or comparison.get('plan_sha256') != expected_plan_sha.lower()
            or comparison.get('sealed_phase_pins') != [dict(path=s16._relative_path(item),sha256=digest) for item,digest in phase_pins]
            or len(source_by_id) != 400 or not isinstance(comparison.get('problems'),list)
            or len(comparison['problems']) != 16):
        raise ValueError('Assemblage S16 ou filiation différent. / S16 assembly or provenance differs.')
    observed=set()
    for image_index,image in enumerate(plan['images']):
        for group_index,baseline in enumerate(image['baselines']):
            problem=comparison['problems'][4*image_index+group_index]
            if (problem.get('image_index') != image_index or problem.get('image_id') != image['descriptor']['image_id']
                    or problem.get('group_id') != baseline['group_id']
                    or not _equivalent_strict(problem.get('baseline'),baseline['result'])
                    or not isinstance(problem.get('cells'),list) or len(problem['cells']) != 25):
                raise ValueError('Problème S16 différent. / S16 problem differs.')
            for delta,row in zip(((x,y) for x in s16.GRID for y in s16.GRID),problem['cells']):
                cell_id=s16._cell_id(image_index,baseline['group_id'],delta)
                source=source_by_id.get(cell_id)
                if source is None or cell_id in observed:
                    raise ValueError('Registre S16 incomplet. / Incomplete S16 ledger.')
                expected=copy.deepcopy(source)
                raw=expected['result']
                predicted=raw['quadratic']['predicted_delta_Q']
                raw['profile_minus_quadratic']=None if predicted is None or raw['delta_Q'] is None else raw['delta_Q']-predicted
                if not _equivalent_strict(row,expected):
                    raise ValueError('Ligne enrichie différente de la phase. / Enriched comparison row differs from raw phase.')
                observed.add(cell_id)
    states=Counter(row['result']['status'] for row in source_by_id.values())
    expected_counts=dict(images=4,problems=16,zero_cells=16,nonzero_cells=384,cells=400,
        nuisance_fits=states['computed'],free_centre_fits=0,
        states={name:states[name] for name in ('computed','not_executable','failed')},
        unknown_quadratic=sum(not row['result']['quadratic']['available'] for row in source_by_id.values()))
    if (not _equivalent_strict(comparison.get('counts'),expected_counts)
            or not _equivalent_strict(comparison.get('algebra_controls'),s16._algebra_controls())):
        raise ValueError('Comptes ou témoins S16 différents. / S16 counts or controls differ.')
    cases=[]
    for index,cell_id in enumerate(CELL_IDS):
        row=source_by_id.get(cell_id)
        if row is None or row['result']['status'] != 'computed':
            raise ValueError('Cible de trace absente. / Missing trace target.')
        result=row['result']
        if index == 0:
            if not result['Q_final'] < result['Q_initial_projection']:
                raise ValueError('Témoin à gain différent. / Gain-control case differs.')
        else:
            shape=dict(sigma_x=math.exp(result['initial_nuisance'][0]),
                       sigma_y=math.exp(result['initial_nuisance'][1]),rho=result['initial_nuisance'][2])
            if result['Q_final'] != result['Q_initial_projection'] or result['final_shape'] != shape:
                raise ValueError('Cellule connue inchangée différente. / Known unchanged cell differs.')
        image=plan['images'][row['image_index']]
        baseline=image['baselines'][row['group_index']]['result']
        source_path,source_sha=phase_path_by_id[cell_id]
        cases.append(dict(cell_id=cell_id,role='gain_control' if index == 0 else 'unchanged_known',
            image_index=row['image_index'],image_id=row['image_id'],group_id=row['group_id'],
            group_index=row['group_index'],delta_pixels=copy.deepcopy(row['delta_pixels']),
            baseline=copy.deepcopy(baseline),original_result=copy.deepcopy(result),
            original_phase=dict(path=s16._relative_path(source_path),sha256=source_sha)))
    pins=[(plan_path,expected_plan_sha.lower()),*phase_pins,(comparison_file,comparison_sha)]
    source_pins=[dict(path=s16._relative_path(item),sha256=digest) for item,digest in pins]
    source_pins.extend(copy.deepcopy(plan['metadata_pins']))
    return dict(s16_plan=plan,cases=cases,images=[copy.deepcopy(plan['images'][i]) for i in (0,1,3)],
        source_json_pins=source_pins,source_references=dict(
            s16_plan=dict(path=s16._relative_path(plan_path),sha256=expected_plan_sha.lower()),
            zero_path=s16._relative_path(zero_path),profile_dirs=[s16._relative_path(p) for p in profiles],
            comparison=dict(path=s16._relative_path(comparison_file),sha256=comparison_sha)))


def _check_json_pins(pins):
    s16,parent=_s16(),_s16()._h14()._parent()
    for pin in pins:
        if Path(pin['path']).name.lower() == 'truth.json':
            raise ValueError('Vérité interdite. / Truth access forbidden.')
        path=s16._local(pin['path'],json_only=True)
        if parent._sha(path) != pin['sha256']:
            raise ValueError('JSON de provenance modifié. / Provenance JSON changed.')


def prepare(s16_plan, *, expected_plan_sha,zero_path,profiles,comparison_path,expected_comparison_sha,output):
    """FR : Préparer vingt références depuis les seuls JSON validés.
    EN: Prepare twenty references from validated JSON only, never pixels or truth.
    """
    s16,h14=_s16(),_s16()._h14()
    parent=h14._parent()
    before=_profile()
    bundle=_bundle(s16_plan,expected_plan_sha=expected_plan_sha,zero_path=zero_path,profiles=profiles,
                   comparison_path=comparison_path,expected_comparison_sha=expected_comparison_sha,profile=before)
    out=parent._new(output)
    result=dict(schema='gar-stellar-nuisance-stop-plan-1',source_profile=before,
        source_references=bundle['source_references'],source_json_pins=bundle['source_json_pins'],
        bank_path=bundle['s16_plan']['bank_path'],images=bundle['images'],cases=bundle['cases'],
        cell_ids=list(CELL_IDS),known_exploratory_selection=True,blind_study=False,
        pixels_read=False,truth_opened=False,truth_hashed=False,
        counts=dict(cells=20,unchanged_known=19,gain_control=1,images=3,free_centre_fits=0))
    try:
        def integrity():
            if _profile() != before:
                raise ValueError('Sources modifiées. / Sources changed.')
            _check_json_pins(result['source_json_pins'])
        h14._save_completed(out,'plan.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'plan.json',result,exc)
        h14._write_failure(out,exc)
        raise


def _load_plan(plan_path,expected_plan_sha):
    s16,parent=_s16(),_s16()._h14()._parent()
    plan,path,digest=_json_pin(plan_path,expected_plan_sha)
    before=_profile()
    if (plan.get('schema') != 'gar-stellar-nuisance-stop-plan-1'
            or plan.get('complete') is not True or plan.get('products_valid') is not True
            or type(plan.get('exit_code')) is not int or plan['exit_code'] != 0
            or plan.get('source_profile') != before or plan.get('cell_ids') != list(CELL_IDS)
            or plan.get('truth_opened') is not False or plan.get('truth_hashed') is not False
            or plan.get('pixels_read') is not False or plan.get('known_exploratory_selection') is not True
            or plan.get('blind_study') is not False
            or plan.get('counts') != dict(cells=20,unchanged_known=19,gain_control=1,images=3,free_centre_fits=0)):
        raise ValueError('Plan de trace invalide. / Invalid trace plan.')
    references=plan['source_references']
    bundle=_bundle(s16._local(references['s16_plan']['path'],json_only=True),
        expected_plan_sha=references['s16_plan']['sha256'],zero_path=s16._local(references['zero_path']),
        profiles=[s16._local(p) for p in references['profile_dirs']],
        comparison_path=s16._local(references['comparison']['path'],json_only=True),
        expected_comparison_sha=references['comparison']['sha256'],profile=before)
    for key in ('cases','images','source_json_pins','source_references'):
        if not _equivalent_strict(plan.get(key),bundle[key]):
            raise ValueError('Références ou résultats modifiés. / References or original results changed.')
    if plan['bank_path'] != bundle['s16_plan']['bank_path']:
        raise ValueError('Banc différent. / Different bank.')
    return plan,path,before


def trace(plan_path, *, expected_plan_sha,output):
    """FR : Rejouer vingt cellules inchangées, puis seulement ouvrir les arrêts.
    EN: Replay twenty unchanged cells, then and only then inspect stop fields.
    No baseline reconstruction/model call is added outside the original S16 cell.
    """
    s16,h14=_s16(),_s16()._h14()
    parent=h14._parent()
    plan,path,before=_load_plan(plan_path,expected_plan_sha)
    engine=h14._engines()
    application=h14._parent_snapshot(engine)
    engine_objects={name:getattr(engine,name) for name in ('least_squares','lsq_linear','np','prf')}
    out=parent._new(output)
    cache={}
    result=None
    replay=None
    started=time.monotonic()
    try:
        def context_for(case):
            s16._budget(started)
            index=case['image_index']
            if index not in cache:
                images=[image for image in plan['images'] if image['image_index'] == index]
                if len(images) != 1:
                    raise ValueError('Image de trace ambiguë. / Ambiguous trace image.')
                image=images[0]
                pixels=h14._read_image(s16._local(plan['bank_path']),image['descriptor'])
                context=h14._context(engine,pixels,image['descriptor']['guide'])
                cache[index]=dict(context=context,snapshot=h14._snapshot(context),pixels=pixels,
                    pixel_sha256=hashlib.sha256(pixels.tobytes()).hexdigest(),descriptor=image['descriptor'])
            return cache[index]['context']
        def after_each(case,context):
            h14._check_parent(engine,application)
            if any(getattr(engine,name) is not item for name,item in engine_objects.items()):
                raise ValueError('Global du moteur modifié. / Engine global changed.')
            if h14._snapshot(context) != cache[case['image_index']]['snapshot']:
                raise ValueError('Contexte de trace modifié. / Trace context changed.')
            s16._budget(started)
        progress=parent._safe_local(out/'progress.jsonl')
        with progress.open('x',encoding='utf-8',newline='\n') as stream:
            def emit(row):
                # FR : Les lignes ne contiennent aucun champ d'arrêt prématuré.
                # EN: Progress rows contain no premature solver-stop fields.
                stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n')
                stream.flush()
            replay=_run_replays(engine,plan['cases'],context_for,emit=emit,after_each=after_each)
        if len(cache) != 3:
            raise ValueError('Trois images fictives requises. / Three fictional images required.')
        cases=[]
        for reference,row,diagnostic in zip(plan['cases'],replay['rows'],replay['diagnostics']):
            cases.append(dict(**copy.deepcopy(reference),replay_result=row['result'],
                matched_original=row['matched_original'],diagnostic=diagnostic['diagnostic']))
        result=dict(schema='gar-stellar-nuisance-stop-trace-1',source_profile_before=before,source_profile_after=before,
            plan_sha256=expected_plan_sha.lower(),source_references=copy.deepcopy(plan['source_references']),
            source_json_pins=copy.deepcopy(plan['source_json_pins']),cell_ids=list(CELL_IDS),cases=cases,
            counts=dict(cells=20,matched=20,diagnostics=20,nuisance_fits=20,images=3,free_centre_fits=0,
                        extra_model_evaluations=0,extra_residual_evaluations=0,extra_jacobian_evaluations=0,
                        extra_gradient_evaluations=0),
            equivalence_gate_passed=True,diagnostics_released=True,diagnostics_complete=True,
            relay_forwarded_unchanged=True,parent_application_unchanged=True,
            sources_unchanged=True,inputs_unchanged=True,truth_opened=False,truth_hashed=False,
            best_cell_selected=False,historical_decisions_changed=False,new_covariance_computed=False,
            real_images_authorized=False,old_receipts_requalified=False,blind_study=False,
            physical_cause_inferred=False,global_minimum_verified=False,
            numerical_environment=h14._numeric_environment())
        def integrity():
            h14._check_parent(engine,application)
            if any(getattr(engine,name) is not item for name,item in engine_objects.items()):
                raise ValueError('Global du moteur modifié. / Engine global changed.')
            if _profile() != before or parent._sha(path) != expected_plan_sha.lower():
                raise ValueError('Source ou plan de trace modifié. / Source or trace plan changed.')
            _check_json_pins(plan['source_json_pins'])
            for item in cache.values():
                if (h14._snapshot(item['context']) != item['snapshot']
                        or hashlib.sha256(item['pixels'].tobytes()).hexdigest() != item['pixel_sha256']):
                    raise ValueError('Tableau de trace modifié. / Trace array changed.')
                location=parent._safe_local(s16._local(plan['bank_path'])/item['descriptor']['path'])
                if parent._sha(location) != item['descriptor']['sha256']:
                    raise ValueError('NPY choisi modifié. / Selected NPY changed.')
        h14._save_completed(out,'trace.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'trace.json',result,exc)
        if isinstance(exc,_ReplayError):
            details=dict(completed_replays=len(exc.rows),matched=sum(row['matched_original'] for row in exc.rows),
                unprocessed_cells=exc.pending,equivalence_gate_passed=exc.equivalence_gate_passed,
                diagnostics_released=exc.diagnostics_released,diagnostics_complete=False,
                partial_diagnostics=exc.diagnostics)
        else:
            completed=[] if replay is None else replay['rows']
            details=dict(completed_replays=len(completed),unprocessed_cells=[dict(cell_id=case['cell_id'],
                reason='trace_interrupted: '+type(exc).__name__) for case in plan['cases']
                if case['cell_id'] not in {row['cell_id'] for row in completed}],
                equivalence_gate_passed=replay is not None,diagnostics_released=replay is not None,
                diagnostics_complete=False)
        h14._write_failure(out,exc,**details)
        raise


def _validate_trace(document,current_profile):
    if (not isinstance(document,dict) or document.get('schema') != 'gar-stellar-nuisance-stop-trace-1'
            or any(document.get(flag) is not True for flag in ('complete','products_valid','equivalence_gate_passed',
                'diagnostics_released','diagnostics_complete','sources_unchanged','inputs_unchanged',
                'relay_forwarded_unchanged','parent_application_unchanged'))
            or type(document.get('exit_code')) is not int or document['exit_code'] != 0
            or document.get('source_profile_before') != current_profile
            or document.get('source_profile_after') != current_profile
            or document.get('cell_ids') != list(CELL_IDS)
            or not isinstance(document.get('cases'),list) or len(document['cases']) != 20):
        raise ValueError('Trace incomplète ou différente. / Incomplete or changed trace.')
    for flag in ('truth_opened','truth_hashed','best_cell_selected','historical_decisions_changed',
                 'new_covariance_computed','real_images_authorized','old_receipts_requalified','blind_study',
                 'physical_cause_inferred','global_minimum_verified'):
        if document.get(flag) is not False:
            raise ValueError('Drapeau de trace invalide / Invalid trace flag: '+flag)
    counts=dict(cells=20,matched=20,diagnostics=20,nuisance_fits=20,images=3,free_centre_fits=0,
        extra_model_evaluations=0,extra_residual_evaluations=0,extra_jacobian_evaluations=0,extra_gradient_evaluations=0)
    if not _equivalent_strict(document.get('counts'),counts):
        raise ValueError('Comptes de trace différents. / Trace counts differ.')
    for index,(case,cell_id) in enumerate(zip(document['cases'],CELL_IDS)):
        if (case.get('cell_id') != cell_id or case.get('matched_original') is not True
                or case.get('role') != ('gain_control' if index == 0 else 'unchanged_known')
                or not _equivalent_strict(case.get('original_result'),case.get('replay_result'))):
            raise ValueError('Porte complète non conservée. / Full-result gate not preserved.')
        diagnostic=case.get('diagnostic')
        if (not isinstance(diagnostic,dict) or diagnostic.get('complete') is not True
                or diagnostic.get('status') != 'complete'):
            raise ValueError('Diagnostic incomplet. / Incomplete diagnostic.')
        checks=_validate_diagnostics(diagnostic.get('fields'),case['replay_result'],case['baseline'])
        if not _equivalent_strict(diagnostic.get('checks'),checks):
            raise ValueError('Contrôles de diagnostic différents. / Diagnostic checks differ.')
    return document


def _report(result):
    lines=['# Arrêts des nuisances / Nuisance solver stops','',
        'Vingt résultats complets reproduits avant lecture des arrêts. / Twenty complete results reproduced before stop inspection.',
        'Dix-neuf cas connus et un témoin à gain : sélection exploratoire, non aveugle.',
        'Nineteen known cases and one gain control: exploratory selection, not blind.','',
        '| Cellule / Cell | Rôle / Role | Status | Optimality | nfev / njev | Message |',
        '|---|---|---:|---:|---|---|']
    for case in result['cases']:
        data=case['diagnostic']['fields']
        message=data['message'].replace('|','&#124;').replace('\n',' ')
        lines.append('| '+case['cell_id']+' | '+case['role']+' | '+str(data['status'])+' | '+format(data['optimality'],'.8g')+
            ' | '+str(data['nfev'])+' / '+str(data['njev'])+' | '+message+' |')
    lines += ['', 'Les messages décrivent un critère numérique, pas un minimum global ou une cause physique.',
        'Messages describe a numerical stopping criterion, not a global minimum or physical cause.',
        'Jacobien et gradient concernent trois nuisances après projection de quatre coefficients.',
        'Jacobian and gradient concern three nuisances after projection of four coefficients.',
        'Aucun appel supplémentaire de modèle, résidu, gradient ou Jacobien ; aucune optimisation alternative.',
        'No additional model, residual, gradient or Jacobian call; no alternative optimisation.',
        'Le vecteur TRF historique exact n’était pas conservé : une forme exponentiée identique ne prouve pas ses bits.',
        'The exact historical TRF vector was not retained: an identical exponentiated shape does not establish its bits.',
        'Aucune covariance de centre, réadmission, probabilité, précision instrumentale ou validation réelle.',
        'No centre covariance, readmission, probability, instrumental precision or real-data validation.',
        'Tous les vingt cas restent dans summary.json ; aucun meilleur point n’est choisi.',
        'All twenty cases remain in summary.json; no best point is selected.']
    return '\n'.join(lines)


def _svg(result):
    rows=list(result['counts']['solver_statuses'].items())
    description='; '.join('status '+str(key)+': '+str(value) for key,value in rows)
    height=160+44*len(rows)
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="'+str(height)+'" viewBox="0 0 900 '+str(height)+'" role="img" aria-labelledby="title desc">',
        '<title id="title">Arrêts des nuisances / Nuisance stops</title>',
        '<desc id="desc">'+html.escape(description)+'. Vingt équivalences avant lecture / Twenty equivalences before inspection.</desc>',
        '<rect width="900" height="'+str(height)+'" fill="white"/>',
        '<g font-family="sans-serif" font-size="18" fill="#17212b">',
        '<text x="24" y="36">20 rejeux identiques / 20 matching replays</text>']
    for index,(status,count) in enumerate(rows):
        y=84+44*index
        parts.append('<text x="24" y="'+str(y)+'">status '+html.escape(str(status))+': '+str(count)+'</text>')
    parts += ['<text x="24" y="'+str(height-35)+'">Critère numérique seulement / Numerical criterion only; aucun meilleur point / no best point</text>',
              '</g></svg>']
    return '\n'.join(parts)


def summarize(trace_path, *, expected_trace_sha,output):
    """FR : Synthèse du seul reçu final, sans suivre ses chemins ou pixels.
    EN: Summarise only the final receipt without following embedded paths or pixels.
    This command imports no numerical engine and recomputes no model or gradient.
    """
    h14=_s16()._h14()
    parent=h14._parent()
    before=_profile()
    document,path,digest=_json_pin(trace_path,expected_trace_sha)
    _validate_trace(document,before)
    statuses=Counter(case['diagnostic']['fields']['status'] for case in document['cases'])
    result=dict(schema='gar-stellar-nuisance-stop-summary-1',source_profile_before=before,source_profile_after=before,
        trace_sha256=digest,counts=dict(**document['counts'],solver_statuses={str(k):statuses[k] for k in sorted(statuses)}),
        cases=copy.deepcopy(document['cases']),equivalence_gate_passed=True,diagnostics_released=True,
        diagnostics_complete=True,truth_opened=False,truth_hashed=False,native_modules_imported_by_summarize=False,
        sources_unchanged=True,inputs_unchanged=True,best_cell_selected=False,historical_decisions_changed=False,
        new_covariance_computed=False,physical_cause_inferred=False,real_images_authorized=False,
        global_minimum_verified=False,old_receipts_requalified=False)
    out=parent._new(output)
    try:
        def integrity():
            if _profile() != before or parent._sha(path) != digest:
                raise ValueError('Source ou trace modifiée. / Source or trace changed.')
        parent._write(out/'report.md',_report(result))
        parent._write(out/'stops.svg',_svg(result))
        h14._save_completed(out,'summary.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'summary.json',result,exc)
        h14._write_failure(out,exc)
        raise


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='command',required=True)
    child=commands.add_parser('prepare',help='Préparer depuis JSON seuls / Prepare from JSON only')
    child.add_argument('s16_plan',type=Path)
    child.add_argument('--expected-plan-sha',required=True)
    child.add_argument('--zero',type=Path,required=True)
    child.add_argument('--profiles',nargs=4,type=Path,required=True)
    child.add_argument('--comparison',type=Path,required=True)
    child.add_argument('--expected-comparison-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    child=commands.add_parser('trace')
    child.add_argument('plan',type=Path)
    child.add_argument('--expected-plan-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    child=commands.add_parser('summarize')
    child.add_argument('trace',type=Path)
    child.add_argument('--expected-trace-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(argv)
    try:
        if args.command == 'prepare':
            prepare(args.s16_plan,expected_plan_sha=args.expected_plan_sha,zero_path=args.zero,profiles=args.profiles,
                comparison_path=args.comparison,expected_comparison_sha=args.expected_comparison_sha,output=args.output)
        elif args.command == 'trace':
            trace(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output)
        else:
            summarize(args.trace,expected_trace_sha=args.expected_trace_sha,output=args.output)
        return 0
    except (ValueError,OSError,TypeError,KeyError,RuntimeError,RecursionError,OverflowError) as exc:
        print('Trace interrompue / Stop trace interrupted: '+str(exc),file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
