# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Deux profils H2 locaux, sans nouvelle admission.
EN: Two local H2 profiles without new admission.
Two bilateral zeros precede 48 cells; original references stay unchanged.
"""
import argparse
import copy
import hashlib
import importlib.metadata
import importlib.util
import json
import math
from pathlib import Path
import sys
import time
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parents[1]
CURRENT_VERSION='0.17.0a25'
S15_PATH='examples/probe_real_stellar_starts.py'
S15_SHA='d60c06782f2475cbd8d89abd8b0f4bd6f46f6c2c6c128050210736c45ca2252c'
S20_PATH='examples/profile_stellar_rho_information.py'
S20_SHA='ba3d5bf45d052b9ff31e49a1525db82c8d1625b5606c0b5805174ad5e525ee0a'
_MODULES={}

def _module(name,path,digest):
    """FR : Vérifier avant chargement. EN: Verify before loading."""
    if name not in _MODULES:
        target=ROOT/path
        for item in (target,*target.parents):
            if item.is_symlink() or getattr(item,'is_junction',lambda:False)():raise ValueError('Source liée. / Linked source.')
        raw=target.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=digest:raise ValueError('Source différente / Changed source: '+path)
        spec=importlib.util.spec_from_file_location(name,target);module=importlib.util.module_from_spec(spec)
        exec(compile(raw,str(target),'exec'),module.__dict__);_MODULES[name]=module
    return _MODULES[name]
def _s15():return _module('_gar_real_rho_s15',S15_PATH,S15_SHA)
def _s20():return _module('_gar_real_rho_s20',S20_PATH,S20_SHA)
def _s19():return _s20()._s19()
def _s16():return _s20()._s16()
def _h14():return _s16()._h14()
def _parent():return _h14()._parent()
def _same(a,b):return _s19()._s18()._s17()._equivalent_strict(a,b)
def _pin(path,digest=None):return _s19()._s18()._s17()._json_pin(path,digest)
def _relative(path):return _s16()._relative_path(path)
def _local(value):return _s16()._local(value,json_only=True)
def _flags():return dict(historical_decisions_changed=False,new_covariance_computed=False,old_receipts_requalified=False,
    D10_gates_invoked=False,D10_gates_bypassed=False,physical_cause_inferred=False,global_nuisance_minimum_verified=False,
    instrumental_precision_qualified=False,best_cell_selected=False,warm_starts_used=False,USB_access_authorized=False,catalogue_access_authorized=False)

def _current_profile():
    """FR : Profil actuel sans porte S15 figée. EN: Current profile without the frozen S15 gate."""
    s15=_s15();parent=_parent();sources={n:parent._sha(ROOT/n) for n in s15.GAR_FILES}
    if parent._sha(ROOT/S15_PATH)!=S15_SHA or parent._sha(ROOT/S20_PATH)!=S20_SHA:raise ValueError('Source épinglée modifiée. / Pinned source changed.')
    for name,digest in s15.EXTRA_PINS.items():
        if sources[name]!=digest:raise ValueError('Import supplémentaire différent. / Additional import differs.')
    s15._version_proof((ROOT/'src/gar/__init__.py').read_bytes(),CURRENT_VERSION,CURRENT_VERSION,sources['src/gar/__init__.py'])
    return dict(schema='gar-real-rho-current-profile-1',tool_sha256=parent._sha(Path(__file__)),s15_sha256=S15_SHA,
        s20_sha256=S20_SHA,s20_profile=_s20()._profile(),reader_sha256=s15.S1_SHA,gar_sources=sources,
        pillow=s15._library('Pillow','13.0.0'),current_python_package_version=CURRENT_VERSION)

def _check_loaded_paths():
    """FR : Contrôler aussi les modules Pillow exécutés. EN: Check executed Pillow modules too."""
    paths=_s15()._check_module_paths();distribution=importlib.metadata.distribution('Pillow')
    for name,module in list(sys.modules.items()):
        if name!='PIL' and not name.startswith('PIL.'):continue
        location=getattr(module,'__file__',None)
        if not isinstance(location,str):raise ValueError('Chemin Pillow absent. / Missing Pillow path.')
        path=Path(location)
        if path.name=='__init__.py':relative=name.replace('.','/')+'/__init__.py'
        else:
            if not path.name.startswith(name.split('.')[-1]+'.'):raise ValueError('Nom de module Pillow différent. / Pillow module filename differs.')
            relative='/'.join(name.split('.')[:-1])+'/'+path.name
        expected=Path(distribution.locate_file(relative)).absolute()
        if path.absolute()!=expected:raise ValueError('Pillow chargé ailleurs. / Pillow loaded elsewhere.')
        _parent()._check_links(expected);paths[name]=str(expected)
    return paths

def _check_provenance(history,manifest,profile):
    """FR : Expliquer uniquement la version en mémoire. EN: Explain version metadata in memory only."""
    s15=_s15()
    if manifest['input_kind']=='private_local_copy':
        source=history['source_profile'];saved=source.get('s1_dependencies',{})
        if source.get('reader_sha256')!=s15.S1_SHA or source.get('pipeline_profile',{}).get('libraries')!=_h14()._profile()['libraries']:
            raise ValueError('Filiation du lecteur différente. / Reader lineage differs.')
        pillow=saved.get('Pillow')
    else:
        saved=history.get('source_profile',{}).get('gar_sources',{});pillow=history.get('source_profile',{}).get('pillow')
        if history.get('source_profile')!=profile:raise ValueError('Reçu fictif différent. / Synthetic receipt differs.')
    if any(saved.get(n)!=profile['gar_sources'][n] for n in s15.FUNCTIONAL_GAR) or pillow!=profile['pillow']:
        raise ValueError('Code fonctionnel ou Pillow différent. / Functional code or Pillow differs.')
    proof=s15._version_proof((ROOT/'src/gar/__init__.py').read_bytes(),CURRENT_VERSION,manifest['historical_python_version'],saved.get('src/gar/__init__.py'))
    return dict(functional_gar_matches=True,pillow_matches=True,package_metadata=proof,extra_imports_pinned_now=list(s15.EXTRA_PINS),
        extra_import_historical_hashes_available=manifest['input_kind']=='synthetic',**_flags())

def _selection(manifest,history):
    """FR : Deux fonds dans l'ordre 00 puis 01. EN: Two backgrounds ordered 00 then 01."""
    _s15()._validate_plan(manifest)
    if [p['group_id'] for p in manifest['problems']]!=['parity_00','parity_01']:raise ValueError('Ordre 00 puis 01 requis. / Order 00 then 01 required.')
    if manifest['input_kind']=='private_local_copy':return _s15()._historical_context(manifest,history)
    if (history.get('schema')!='gar-real-rho-synthetic-receipt-1' or not history.get('complete') or not history.get('products_valid')
        or history.get('exit_code')!=0 or history.get('no_fake_D10_ledger') is not True
        or not isinstance(history.get('cases'),list) or len(history['cases'])!=2):raise ValueError('Reçu fictif calculé requis. / Computed synthetic receipt required.')
    cases=[]
    for item,problem in zip(history.get('cases',[]),manifest['problems']):
        if any(item.get(k)!=v for k,v in problem.items()):raise ValueError('Cas fictif substitué. / Synthetic case substituted.')
        _h14()._validate_case(item['result']);cases.append(copy.deepcopy(item['result']))
    frame=history.get('frame',{})
    if len(cases)!=2 or any(frame.get(k)!=v for k,v in manifest['frame'].items()):raise ValueError('Cadre fictif différent. / Synthetic frame differs.')
    return dict(frame=copy.deepcopy(frame),guide=frame['guides'][manifest['problems'][0]['label']],source_cases=cases,
        shape_native=frame['shape_native'],reader_descriptor=frame['reader_descriptor'])

def _check_s20(plan_path,plan_sha,summary_path,summary_sha):
    """FR : Filiation fictive sans pixels. EN: Synthetic lineage without pixels."""
    s20=_s20();plan,_,profile=s20._load_plan(plan_path,plan_sha);summary,path,digest=_pin(summary_path,summary_sha)
    if (summary.get('schema')!='gar-stellar-rho-information-summary-1' or not summary.get('complete') or not summary.get('products_valid')
        or summary.get('exit_code')!=0 or summary.get('plan_sha256')!=plan_sha.lower() or summary.get('source_profile_before')!=profile
        or summary.get('source_profile_after')!=profile):raise ValueError('Preuve S20 incomplète. / Incomplete S20 evidence.')
    pins=summary.get('sealed_phase_pins',[])
    if len(pins)!=10:raise ValueError('Cinq phases scellées requises. / Five sealed phases required.')
    rows={};zeros=None
    for index in range(5):
        stem='zero' if index==0 else 'profile';directory=_local(pins[2*index]['path']).parent
        product,actual=s20._read_product(directory,stem,plan,plan_sha,profile,image_index=None if index==0 else index-1)
        if actual!=pins[2*index:2*index+2]:raise ValueError('Sceau S20 différent. / S20 seal differs.')
        if index==0:zeros=actual
        elif product.get('zero_product_pins')!=zeros:raise ValueError('Autre zéro S20. / Different S20 zero.')
        rows.update({c['cell_id']:c['result'] for c in product['cells']})
    actual={c['cell_id']:c['result'] for q in summary.get('problems',[]) for c in q['cells']}
    if len(rows)!=400 or actual!=rows:raise ValueError('400 résultats S20 requis. / 400 S20 results required.')
    return plan['source_json_pins']+pins+[dict(path=_relative(Path(plan_path)),sha256=plan_sha.lower()),dict(path=_relative(path),sha256=digest)]

def _bundle(manifest_path,manifest_sha,s15_path,s15_sha,s20_plan,s20_plan_sha,s20_summary,s20_summary_sha):
    manifest,mp,md=_pin(manifest_path,manifest_sha);_s15()._validate_plan(manifest)
    history,hp,hd=_pin(_local(manifest['history']['path']),manifest['history']['sha256'])
    selection=_selection(manifest,history);profile=_current_profile();provenance=_check_provenance(history,manifest,profile)
    report,rp,rd=_pin(s15_path,s15_sha)
    if manifest['input_kind']=='synthetic':
        if report!=history:raise ValueError('Reçu fictif substitué. / Synthetic receipt substituted.')
    else:
        if (report.get('schema')!='gar-real-stellar-start-probe-1' or not report.get('complete') or not report.get('products_valid')
            or report.get('exit_code')!=0 or report.get('plan_sha256')!=md or report.get('history_sha256')!=hd
            or report.get('frame_sha256')!=manifest['frame']['sha256'] or report.get('reproduction',{}).get('all_zero_direct_historical_match') is not True):raise ValueError('Preuve S15 différente. / S15 evidence differs.')
        saved=report['source_profile_before']
        if saved!=report.get('source_profile_after') or saved.get('tool_sha256')!=S15_SHA or saved.get('pillow')!=profile['pillow'] or any(saved['gar_sources'].get(k)!=profile['gar_sources'][k] for k in _s15().FUNCTIONAL_GAR):raise ValueError('Source S15 différente. / S15 source differs.')
        _s15()._version_proof((ROOT/'src/gar/__init__.py').read_bytes(),CURRENT_VERSION,'0.17.0a19',saved['gar_sources']['src/gar/__init__.py'])
        if len(report.get('problems',[]))!=2:raise ValueError('Deux preuves S15 requises. / Two S15 proofs required.')
        for item,problem,base in zip(report['problems'],manifest['problems'],selection['source_cases']):
            control=item.get('direct_control',{})
            if item.get('problem_id')!=problem['problem_id'] or item.get('group_id')!=problem['group_id'] or not _h14()._equivalent(control.get('historical_result'),base) or not _h14()._equivalent(control.get('result'),base):raise ValueError('Contrôle S15 différent. / S15 control differs.')
    pins=_check_s20(s20_plan,s20_plan_sha,s20_summary,s20_summary_sha)
    pins+=[dict(path=_relative(q),sha256=d) for q,d in ((mp,md),(hp,hd),(rp,rd))]
    return dict(manifest=manifest,selection=selection,historical_provenance=provenance,source_json_pins=_s20()._pins_unique(pins),references=dict(
        manifest=dict(path=_relative(mp),sha256=md),s15=dict(path=_relative(rp),sha256=rd),s20_plan=dict(path=_relative(Path(s20_plan)),sha256=s20_plan_sha.lower()),s20_summary=dict(path=_relative(Path(s20_summary)),sha256=s20_summary_sha.lower())))

def _integrity(plan,before):
    if _current_profile()!=before:raise ValueError('Source modifiée. / Source changed.')
    _s19()._s18()._s17()._check_json_pins(plan['source_json_pins'])

def prepare(manifest_path,*,expected_manifest_sha,s15_path,expected_s15_sha,s20_plan,expected_s20_plan_sha,s20_summary,expected_s20_summary_sha,output):
    """FR : JSON seulement avant les portes. EN: JSON only before prerequisite gates."""
    before=_current_profile();bundle=_bundle(manifest_path,expected_manifest_sha,s15_path,expected_s15_sha,s20_plan,expected_s20_plan_sha,s20_summary,expected_s20_summary_sha)
    result=dict(schema='gar-real-stellar-rho-plan-1',input_kind=bundle['manifest']['input_kind'],source_profile=before,**bundle,pixels_read=False,**_flags())
    out=_parent()._new(output);_publish(out,'plan.json',result,lambda:_integrity(result,before));return result

def _publish(out,name,result,integrity):
    """FR : Invalider aussi après une écriture tardive. EN: Invalidate even after a late write."""
    try:_h14()._save_completed(out,name,result,integrity)
    except Exception as exc:
        _h14()._invalidate_created(out,name,result,exc);_h14()._write_failure(out,exc);raise

def _load_plan(path,digest):
    plan,path,actual=_pin(path,digest);before=_current_profile()
    if plan.get('schema')!='gar-real-stellar-rho-plan-1' or not plan.get('complete') or not plan.get('products_valid') or plan.get('exit_code')!=0 or plan.get('source_profile')!=before or plan.get('pixels_read') is not False or any(plan.get(k) is not v for k,v in _flags().items()):raise ValueError('Plan rho invalide. / Invalid rho plan.')
    if plan.get('input_kind') not in ('synthetic','private_local_copy') or plan['input_kind']!=plan.get('manifest',{}).get('input_kind'):
        raise ValueError('Type de données contradictoire. / Contradictory data kind.')
    if plan.get('references') is not None:
        r=plan['references'];bundle=_bundle(_local(r['manifest']['path']),r['manifest']['sha256'],_local(r['s15']['path']),r['s15']['sha256'],_local(r['s20_plan']['path']),r['s20_plan']['sha256'],_local(r['s20_summary']['path']),r['s20_summary']['sha256'])
        if any(not _same(plan.get(k),v) for k,v in bundle.items()):raise ValueError('Sélection substituée. / Selection substituted.')
    else:raise ValueError('Filiation absente. / Missing lineage.')
    _integrity(plan,before);return plan,path,before

def _entries(plan,zero_only):
    return [dict(cell_id=p['problem_id']+'/'+str(ix)+'/'+str(iy),problem_id=p['problem_id'],group_id=p['group_id'],group_index=i,delta_pixels=[x,y])
        for i,p in enumerate(plan['manifest']['problems']) for ix,x in enumerate(_s16().GRID) for iy,y in enumerate(_s16().GRID) if ((x,y)==(0.,0.))==zero_only]

def _fit_cell(engine,context,baseline,delta,group):
    """FR : Résidu S16 et adaptateur S19 exacts. EN: Exact S16 residual and S19 adapter."""
    refs=[];records=[];proxy=SimpleNamespace(**engine.__dict__)
    proxy.least_squares=_s19()._adapter(engine.least_squares,mode='rho_absolute',retained=refs,records=records)
    try:result=_s16()._fit_profile_cell(proxy,context,baseline,delta,group=group)
    except Exception as exc:raise _CellIncident(type(exc).__name__+': '+str(exc),records) from exc
    if len(refs)>1 or len(records)>1:raise ValueError('Un TRF maximum. / At most one TRF.')
    initial=[math.log(baseline['shape']['sigma_x']),math.log(baseline['shape']['sigma_y']),float(baseline['shape']['rho'])]
    # FR : Contrat initial, jamais un faux résultat historique S16.
    # EN: Initial-value contract, never a fabricated historical S16 result.
    _s19()._validate_adapter_records(records,result,dict(original_result=dict(initial_nuisance=initial)),'rho_absolute')
    return dict(result=result,adapter_records=records,diagnostic=_s19()._extract_new_diagnostics(refs[0] if refs else None,result,baseline))

def _zero_checks(row,baseline):return _s20()._zero_checks(row,baseline)

class _CellIncident(Exception):
    """FR : Garder les observations partielles, sans les compléter.
    EN: Keep partial observations without filling missing values.
    """
    def __init__(self,message,records):
        super().__init__(message);self.records=records

def _validate_row(row,entry,plan,zero_only):
    """FR : Contrôler les champs reçus sans modèle. EN: Check received fields without a model."""
    if any(not _same(row.get(k),v) for k,v in entry.items()):raise ValueError('Cellule substituée. / Cell substituted.')
    base=plan['selection']['source_cases'][entry['group_index']];r=row.get('result');d=row.get('diagnostic')
    if not isinstance(r,dict) or r.get('status') not in ('computed','failed','not_executable') or not isinstance(d,dict):raise ValueError('Cellule absente. / Missing cell.')
    initial=[math.log(base['shape']['sigma_x']),math.log(base['shape']['sigma_y']),float(base['shape']['rho'])]
    centre=[base['centre_native_pixels'][i]+entry['delta_pixels'][i] for i in range(2)]
    if not _same(r.get('initial_nuisance'),initial) or not _same(r.get('held_centre_native_pixels'),centre):raise ValueError('Centre ou départ changé. / Centre or start changed.')
    guide=[plan['selection']['guide'][k] for k in ('x','y')]
    fixed=dict(delta_pixels=entry['delta_pixels'],baseline_coefficients=base['coefficients'],historical_degrees_of_freedom=base['degrees_of_freedom'],
        nuisance_parameter_count=7,fixed_centre_parameter_count=2,global_nuisance_minimum_verified=False,
        centre_on_original_bound=any(abs(centre[i]-guide[i])==6 for i in range(2)),quadratic=_s16()._cell_quadratic(base,entry['delta_pixels'],guide))
    if any(not _same(r.get(k),v) for k,v in fixed.items()) or (r['status']=='not_executable')!=any(abs(centre[i]-guide[i])>6 for i in range(2)):
        raise ValueError('Contrat des paramètres différent. / Parameter contract differs.')
    if type(r.get('residual_calls')) is not int or not 0<=r['residual_calls']<=4000:raise ValueError('Compteur invalide. / Invalid counter.')
    for key in ('Q_fixed_nuisance','Q_initial_projection','Q_final'):
        value=r.get(key)
        if value is not None and (type(value) not in (int,float) or not math.isfinite(value) or value<0):raise ValueError('Coût invalide. / Invalid cost.')
    if r['status']=='computed' and (r.get('Q_final') is None or r.get('nonlinear_success') is not True):raise ValueError('Succès sans coût. / Success without cost.')
    if r.get('Q_final') is not None:
        if (type(r.get('nonlinear_success')) is not bool or type(r.get('valid_pixel_count')) is not int
            or r['valid_pixel_count']!=base['degrees_of_freedom']+9 or not _same(r.get('delta_Q'),r['Q_final']-base['weighted_rss'])):
            raise ValueError('Dimension ou coût final incohérent. / Inconsistent final dimension or cost.')
        shape=r.get('final_shape');coeff=r.get('final_coefficients')
        if (not _s19()._vector(coeff,4) or coeff[0]<0 or not isinstance(shape,dict) or set(shape)!={'sigma_x','sigma_y','rho'}
            or any(type(v) not in (int,float) or not math.isfinite(v) for v in shape.values())
            or not .5<=shape['sigma_x']<=4 or not .5<=shape['sigma_y']<=4 or not -.8<=shape['rho']<=.8):raise ValueError('Nuisances invalides. / Invalid nuisance values.')
        for key,size in (('linear_active_bounds',4),('nonlinear_active_bounds',3)):
            if not _s19()._vector(r.get(key),size) or any(v not in (-1,0,1) for v in r[key]):raise ValueError('Bornes invalides. / Invalid bounds.')
    _s19()._validate_adapter_records(row['adapter_records'],r,dict(original_result=dict(initial_nuisance=initial)),'rho_absolute')
    if d.get('complete') is True:
        if not _same(_s19()._validate_new_diagnostics(d['fields'],r,base),d['checks']):raise ValueError('Diagnostic incohérent. / Inconsistent diagnostic.')
    elif d.get('complete') is not False or not isinstance(d.get('missing_fields'),list) or not isinstance(d.get('errors'),list):raise ValueError('Absence non déclarée. / Undeclared absence.')
    if d.get('status') not in ('complete','partial','unavailable','invalid') or type(d.get('complete')) is not bool:raise ValueError('État diagnostic invalide. / Invalid diagnostic state.')
    if d['complete'] and (d['status']!='complete' or d.get('missing_fields')!=[] or d.get('errors')!=[]):raise ValueError('Diagnostic contradictoire. / Contradictory diagnostic.')
    fields=d.get('fields',{})
    if r.get('Q_final') is not None and type(fields.get('njev')) is int:
        if len(row['adapter_records'])!=1 or len(row['adapter_records'][0]['jacobians'])!=fields['njev']:raise ValueError('Compte Jacobien différent. / Jacobian count differs.')
    if row.get('baseline_reconstruction_passed') is not True or not _s16()._gate(row['baseline_reconstructed_Q'],base['weighted_rss']):raise ValueError('Baseline non reproduite. / Baseline not reproduced.')
    if zero_only:
        checks=_zero_checks(row,base)
        if any(not _same(row.get(k),v) for k,v in checks.items()) or not checks['zero_reproduction_passed']:raise ValueError('Porte zéro refusée. / Zero gate refused.')

def _read_product(directory,stem,plan,plan_sha,before):
    directory=_parent()._safe_local(directory)
    if (directory/'failure.json').exists():raise ValueError('Phase échouée. / Failed phase.')
    seal,_,_=_pin(directory/(stem+'-seal.json'));product,path,digest=_pin(directory/(stem+'.json'),seal.get('product_sha256'))
    entries=_entries(plan,stem=='zero')
    if (seal.get('schema')!='gar-real-stellar-rho-'+stem+'-seal-1' or seal.get('plan_sha256')!=plan_sha.lower()
        or not seal.get('complete') or not seal.get('products_valid') or seal.get('exit_code')!=0
        or product.get('schema')!='gar-real-stellar-rho-'+stem+'-1' or not product.get('complete') or not product.get('products_valid')
        or product.get('exit_code')!=0 or product.get('source_profile_before')!=before or product.get('source_profile_after')!=before
        or product.get('plan_sha256')!=plan_sha.lower() or product.get('zero_gate_passed') is not True
        or len(product.get('cells',[]))!=len(entries)):raise ValueError('Produit scellé incomplet. / Incomplete sealed product.')
    for row,entry in zip(product['cells'],entries):_validate_row(row,entry,plan,stem=='zero')
    counts=dict(cells=len(entries),native_pixel_decodes=1,native_pixel_decode_attempts=1,
        residual_calls=sum(r['result']['residual_calls'] for r in product['cells']),complete_diagnostics=sum(r['diagnostic']['complete'] for r in product['cells']))
    if not _same(product.get('counts'),counts) or any(product.get(k) is not v for k,v in _flags().items()):raise ValueError('Comptes ou portée différents. / Counts or scope differ.')
    if product.get('sources_unchanged') is not True or product.get('inputs_unchanged') is not True:raise ValueError('Intégrité non déclarée. / Undeclared integrity.')
    return product,[dict(path=_relative(path),sha256=digest),dict(path=_relative(directory/(stem+'-seal.json')),sha256=_parent()._sha(directory/(stem+'-seal.json')))]

def _run(plan_path,*,expected_plan_sha,output,zero_path=None):
    """FR : Un seul décodage par phase. EN: At most one pixel decode per phase."""
    plan,path,before=_load_plan(plan_path,expected_plan_sha);zero_only=zero_path is None;stem='zero' if zero_only else 'profile';zero_pins=[]
    if not zero_only:_,zero_pins=_read_product(zero_path,'zero',plan,expected_plan_sha,before)
    reader=_s15()._load_s1();_check_loaded_paths();engine=_h14()._engines();application=_h14()._parent_snapshot(engine)
    objects={k:getattr(engine,k) for k in ('least_squares','lsq_linear','np','prf')};started=time.monotonic();sel=plan['selection'];shape=sel['shape_native']
    _s15()._budget(reader,shape,started)
    copy_path=_parent()._safe_local(_s15()._relative(plan['manifest']['frame']['local_copy'],('.fit','.fits')))
    fit_sha=plan['manifest']['frame']['sha256']
    if _parent()._sha(copy_path)!=fit_sha:raise ValueError('Copie différente. / Copy differs.')
    header=reader._read_header(copy_path)
    if header!=sel['reader_descriptor'] or header['dimensions']!=shape:raise ValueError('En-tête différent. / Header differs.')
    out=_parent()._new(output);rows=[];result=None;seal=None;decoded=0;decode_attempts=0;entries=_entries(plan,zero_only)
    context=None;image=None;snapshot=None;image_sha=None
    def integrity():
        _integrity(plan,before);_check_loaded_paths();_h14()._check_parent(engine,application)
        if (_parent()._sha(path)!=expected_plan_sha.lower() or _parent()._sha(copy_path)!=fit_sha
            or any(getattr(engine,k) is not v for k,v in objects.items())):raise ValueError('Source ou copie changée. / Source or copy changed.')
        if context is not None and (_h14()._snapshot(context)!=snapshot or hashlib.sha256(image.tobytes()).hexdigest()!=image_sha):raise ValueError('Mémoire changée. / Memory changed.')
        _s19()._s18()._s17()._check_json_pins(zero_pins)
    try:
        decode_attempts=1
        image,descriptor=reader._read_image(copy_path);decoded=1
        if descriptor!=header or list(image.shape)!=shape:raise ValueError('Décodage différent. / Decode differs.')
        context=_s15()._context(engine,image,sel['guide'],plan['manifest']['problems']);snapshot=_h14()._snapshot(context);image_sha=hashlib.sha256(image.tobytes()).hexdigest();reconstructed={}
        with (out/'progress.jsonl').open('x',encoding='utf-8',newline='\n') as stream:
            for entry in entries:
                _s15()._budget(reader,shape,started);group=entry['group_index'];base=sel['source_cases'][group]
                if group not in reconstructed:reconstructed[group]=_s16()._baseline_reconstruction(engine,context,base,group=group)
                q=reconstructed[group];row=dict(**entry,baseline_reconstructed_Q=q,baseline_reconstruction_passed=_s16()._gate(q,base['weighted_rss']),zero_reproduction_passed=None)
                try:
                    if not row['baseline_reconstruction_passed']:raise ValueError('Reconstruction non reproduite. / Reconstruction not reproduced.')
                    row.update(_fit_cell(engine,context,base,entry['delta_pixels'],group))
                except Exception as exc:
                    row.update(result=None,diagnostic=None,status='interrupted',reason=type(exc).__name__+': '+str(exc),adapter_records=exc.records if isinstance(exc,_CellIncident) else []);rows.append(row);stream.write(json.dumps(row,allow_nan=False)+'\n');stream.flush();raise
                if zero_only:row.update(_zero_checks(row,base))
                rows.append(row);stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n');stream.flush()
                _h14()._check_parent(engine,application)
                if any(getattr(engine,k) is not v for k,v in objects.items()) or _h14()._snapshot(context)!=snapshot:raise ValueError('Parent ou contexte changé. / Parent or context changed.')
                if zero_only and not row['zero_reproduction_passed']:raise ValueError('Zéro non reproduit, baisse incluse. / Zero not reproduced, including decrease.')
                _validate_row(row,entry,plan,zero_only)
        result=dict(schema='gar-real-stellar-rho-'+stem+'-1',source_profile_before=before,source_profile_after=before,plan_sha256=expected_plan_sha.lower(),input_kind=plan['input_kind'],cells=rows,zero_gate_passed=True,zero_product_pins=zero_pins,
            counts=dict(cells=len(rows),native_pixel_decodes=decoded,native_pixel_decode_attempts=decode_attempts,residual_calls=sum(r['result']['residual_calls'] for r in rows),complete_diagnostics=sum(r['diagnostic']['complete'] for r in rows)),sources_unchanged=True,inputs_unchanged=True,effective_module_paths=_check_loaded_paths(),**_flags())
        _h14()._save_completed(out,stem+'.json',result,integrity)
        seal=dict(schema='gar-real-stellar-rho-'+stem+'-seal-1',plan_sha256=expected_plan_sha.lower(),product_sha256=_parent()._sha(out/(stem+'.json')))
        def seal_integrity():
            integrity()
            if _parent()._sha(out/(stem+'.json'))!=seal['product_sha256']:raise ValueError('Produit changé après écriture. / Product changed after writing.')
        _h14()._save_completed(out,stem+'-seal.json',seal,seal_integrity);return result
    except Exception as exc:
        _h14()._invalidate_created(out,stem+'.json',result,exc);_h14()._invalidate_created(out,stem+'-seal.json',seal,exc)
        done={r['cell_id'] for r in rows}
        integrity_verified=False;integrity_error=None
        try:
            integrity();integrity_verified=decoded==1 and context is not None
        except Exception as error:integrity_error=type(error).__name__+': '+str(error)
        _h14()._write_failure(out,exc,source_profile=before,plan_sha256=expected_plan_sha.lower(),cells=rows,native_pixel_decodes=decoded,native_pixel_decode_attempts=decode_attempts,
            integrity_verified=integrity_verified,integrity_check_error=integrity_error,
            incident_before_complete_cell=not rows or any(r.get('result') is None for r in rows),
            unprocessed_cells=[dict(**e,reason='phase_interrupted') for e in entries if e['cell_id'] not in done],
            blocked_nonzero_cells=[dict(**e,reason='zero_gate_not_passed') for e in _entries(plan,False)] if zero_only else [])
        raise

def zero(plan_path,*,expected_plan_sha,output):return _run(plan_path,expected_plan_sha=expected_plan_sha,output=output)
def profile(plan_path,*,expected_plan_sha,zero_path,output):return _run(plan_path,expected_plan_sha=expected_plan_sha,output=output,zero_path=zero_path)

def summarize(plan_path,*,expected_plan_sha,zero_path,profile_path=None,output):
    """FR : Garder aussi une frontière de blocage. EN: Retain a blocked boundary as well."""
    plan,path,before=_load_plan(plan_path,expected_plan_sha);out=_parent()._new(output);pairs=[];pins=[];boundary=False;boundary_integrity_verified=None;boundary_incident=False
    directory=_parent()._safe_local(zero_path)
    if (directory/'failure.json').exists():
        failure,fp,fd=_pin(directory/'failure.json')
        if failure.get('source_profile')!=before or failure.get('plan_sha256')!=expected_plan_sha.lower() or failure.get('exit_code')!=2:raise ValueError('Frontière non attribuable. / Boundary lacks provenance.')
        if type(failure.get('integrity_verified')) is not bool:raise ValueError('Intégrité de frontière non déclarée. / Undeclared boundary integrity.')
        boundary_integrity_verified=failure['integrity_verified']
        if type(failure.get('incident_before_complete_cell')) is not bool:raise ValueError('Incident non déclaré. / Undeclared incident.')
        boundary_incident=failure['incident_before_complete_cell']
        if profile_path is not None and _parent()._safe_local(profile_path).exists():raise ValueError('Profil après porte échouée. / Profile after failed gate.')
        rows=failure.get('cells',[]);pending=failure.get('unprocessed_cells',[]);blocked=failure.get('blocked_nonzero_cells',[])
        expected=_entries(plan,True)+_entries(plan,False)
        if {r['cell_id'] for r in rows+pending+blocked}!={r['cell_id'] for r in expected} or len(rows+pending+blocked)!=50:raise ValueError('Cinquante états requis. / Fifty states required.')
        ze=_entries(plan,True);be=_entries(plan,False)
        if len(rows)>2 or len(pending)!=2-len(rows) or len(blocked)!=48:raise ValueError('Frontière mal répartie. / Incorrect boundary partition.')
        for row,entry in zip(rows,ze):
            if any(not _same(row.get(k),v) for k,v in entry.items()):raise ValueError('Zéro de frontière substitué. / Boundary zero substituted.')
            if isinstance(row.get('result'),dict):
                _validate_row(row,entry,plan,False);checks=_zero_checks(row,plan['selection']['source_cases'][entry['group_index']])
                if any(not _same(row.get(k),v) for k,v in checks.items()):raise ValueError('Coût de frontière incohérent. / Inconsistent boundary cost.')
            elif row.get('status')!='interrupted' or not isinstance(row.get('reason'),str) or not row['reason'] or row.get('diagnostic') is not None:raise ValueError('Incident non expliqué. / Unexplained incident.')
        for group,entries in ((pending,ze[len(rows):]),(blocked,be)):
            for row,entry in zip(group,entries):
                if any(not _same(row.get(k),v) for k,v in entry.items()) or not isinstance(row.get('reason'),str) or not row['reason']:raise ValueError('Non-traité substitué. / Unprocessed cell substituted.')
        pairs=[dict(**r,execution_state=r['result']['status'] if isinstance(r.get('result'),dict) else 'interrupted') for r in rows]
        pairs += [dict(**r,execution_state='pending_zero') for r in pending]+[dict(**r,execution_state='blocked_zero_gate') for r in blocked]
        boundary=True;pins=[dict(path=_relative(fp),sha256=fd)]
    else:
        zeros,zpins=_read_product(zero_path,'zero',plan,expected_plan_sha,before)
        if profile_path is None:raise ValueError('Profil complet requis. / Complete profile required.')
        prof,ppins=_read_product(profile_path,'profile',plan,expected_plan_sha,before)
        if prof.get('zero_product_pins')!=zpins:raise ValueError('Autre porte zéro. / Different zero gate.')
        rows=zeros['cells']+prof['cells'];pins=zpins+ppins
        for row in rows:
            base=plan['selection']['source_cases'][row['group_index']];r=row['result'];guide=[plan['selection']['guide'][k] for k in ('x','y')]
            quadratic=_s16()._cell_quadratic(base,row['delta_pixels'],guide);delta=None if r['Q_final'] is None else r['Q_final']-base['weighted_rss']
            pairs.append(dict(row,historical_Q0=base['weighted_rss'],observed_delta_Q=delta,historical_quadratic=quadratic,
                profile_minus_quadratic=None if delta is None or not quadratic['available'] or r['status']!='computed' else delta-quadratic['predicted_delta_Q']))
    result=dict(schema='gar-real-stellar-rho-summary-1',source_profile_before=before,source_profile_after=before,plan_sha256=expected_plan_sha.lower(),input_kind=plan['input_kind'],cells=pairs,
        execution_complete=not boundary,boundary_preserved=boundary,boundary_integrity_verified=boundary_integrity_verified,
        scientific_interpretation='unknown_integrity' if boundary and not boundary_integrity_verified else 'unknown_incident' if boundary_incident else 'conditional_recipe_only',
        counts=dict(requested_cells=50,recorded_states=len(pairs)),sealed_phase_pins=pins,numerical_packages_imported_by_summarize=False,**_flags())
    def integrity():
        _integrity(plan,before)
        if _parent()._sha(path)!=expected_plan_sha.lower():raise ValueError('Plan changé. / Plan changed.')
        _s19()._s18()._s17()._check_json_pins(pins)
    try:
        _parent()._write(out/'report.md','# Profil rho / Rho profile\n\n'+('Frontière conservée ; aucune suite calculée. / Boundary retained; no following cells computed.' if boundary else 'Cinquante cellules conservées ; aucun minimum global ou résultat instrumental certifié. / Fifty retained cells; no certified global minimum or instrumental result.'))
        if not boundary:
            display=dict(problems=[dict(image_id=p['problem_id'],group_id=p['group_id'],cells=[dict(delta_pixels=c['delta_pixels'],result=dict(delta_Q=c['observed_delta_Q'] if c['result']['status']=='computed' else None)) for c in pairs if c['group_index']==i]) for i,p in enumerate(plan['manifest']['problems'])])
            # FR : Adapter seulement le titre numérique, sans modifier S16.
            # EN: Adapt only the numeric display title, without changing S16.
            svg=_s16()._svg(display).replace('400 cellules','50 cellules').replace('400 retained','50 retained').replace('16 profils fictifs','2 profils').replace('16 synthetic profiles','2 profiles')
            _parent()._write(out/'surface.svg',svg)
        if boundary:
            # FR : Écrire directement le code 2, jamais un succès provisoire.
            # EN: Write exit code 2 directly, never a temporary success.
            integrity();result.update(complete=True,products_valid=True,exit_code=2,completion_scope='through_final_integrity_check_only')
            _parent()._write(out/'summary.json',result,json_document=True);integrity()
        else:_h14()._save_completed(out,'summary.json',result,integrity)
    except Exception as exc:
        _h14()._invalidate_created(out,'summary.json',result,exc);_h14()._write_failure(out,exc);raise
    return result

def demo(output):
    """FR : Deux baselines calculées, aucune cellule de profil.
    EN: Two computed baselines, without any profile cell.
    """
    before=_current_profile();out=_parent()._new(output);receipt=None;manifest=None
    try:
        reader=_s15()._load_s1();_check_loaded_paths();engine=_h14()._engines();application=_h14()._parent_snapshot(engine)
        from astropy.io import fits
        shape=[96,98];guide=dict(x=48,y=48);started=time.monotonic();_s15()._budget(reader,shape,started)
        image=_h14()._render_image(shape=tuple(shape),phase=(48.3,48.6),sigma=2.2,flux=170000.,offsets=((.15,-.05),(-.1,.25),(.1,-.2),(-.15,.1)),noise_sigma=0.,seed=None)
        copy_path=out/'demo.fit';hdu=fits.PrimaryHDU(data=image);hdu.header['GARSYNTH']=True;hdu.writeto(copy_path,overwrite=False);image=None
        image,descriptor=reader._read_image(copy_path)
        if descriptor.get('synthetic') is not True or descriptor.get('dimensions')!=shape:raise ValueError('Descripteur fictif différent. / Synthetic descriptor differs.')
        problems=[dict(problem_id=label,epoch=0,label='F1',group_id=group,case_id='primary') for label,group in zip(('A','B'),('parity_00','parity_01'))]
        context=_s15()._context(engine,image,guide,problems);snapshot=_h14()._snapshot(context)
        values,xx,yy,parity,invalid,g,backgrounds=context;cases=[]
        for i,problem in enumerate(problems):
            _s15()._budget(reader,shape,started)
            result=engine._fit_case(values,xx,yy,parity,invalid,g,backgrounds[i],group=i,name='primary',radius=12,constant=False)
            _h14()._validate_case(result);_s16()._validate_baseline(result);cases.append(dict(**problem,result=result))
        fit_sha=_parent()._sha(copy_path)
        def integrity():
            if _current_profile()!=before or _parent()._sha(copy_path)!=fit_sha or _h14()._snapshot(context)!=snapshot:raise ValueError('Démo modifiée. / Demo changed.')
            _h14()._check_parent(engine,application);_check_loaded_paths()
        frame=dict(epoch=0,local_copy=_relative(copy_path),sha256=fit_sha,shape_native=shape,guides={'F1':guide},reader_descriptor=descriptor)
        receipt=dict(schema='gar-real-rho-synthetic-receipt-1',input_kind='synthetic',source_profile=before,frame=frame,cases=cases,no_fake_D10_ledger=True,
            counts=dict(direct_parent_fits=2,native_pixel_decodes=1))
        _publish(out,'synthetic-receipt.json',receipt,integrity)
        rp=out/'synthetic-receipt.json'
        manifest=dict(schema='gar-real-start-probe-plan-1',input_kind='synthetic',execution_authorized=True,known_exploratory_selection=True,historical_python_version=CURRENT_VERSION,
            history=dict(path=_relative(rp),sha256=_parent()._sha(rp)),frame={k:frame[k] for k in ('epoch','local_copy','sha256','shape_native')},problems=problems,
            scope='two generated baselines; no fabricated D10 measurement')
        _selection(manifest,receipt);_check_provenance(receipt,manifest,before)
        _parent()._write(out/'plan.json',manifest,json_document=True);integrity()
        return dict(exit_code=0,manifest=manifest,synthetic_receipt=receipt)
    except Exception as exc:
        _h14()._invalidate_created(out,'synthetic-receipt.json',receipt,exc);_h14()._invalidate_created(out,'plan.json',manifest,exc)
        if not (out/'failure.json').exists():_h14()._write_failure(out,exc)
        raise

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);commands=parser.add_subparsers(dest='command',required=True)
    child=commands.add_parser('prepare');child.add_argument('manifest',type=Path)
    for name in ('expected-manifest-sha','expected-s15-sha','expected-s20-plan-sha','expected-s20-summary-sha'):child.add_argument('--'+name,required=True)
    for name in ('s15','s20-plan','s20-summary'):child.add_argument('--'+name,type=Path,required=True)
    child.add_argument('--output',type=Path,required=True)
    child=commands.add_parser('demo');child.add_argument('--output',type=Path,required=True)
    for name in ('zero','profile','summarize'):
        child=commands.add_parser(name);child.add_argument('plan',type=Path);child.add_argument('--expected-plan-sha',required=True);child.add_argument('--output',type=Path,required=True)
        if name!='zero':child.add_argument('--zero',type=Path,required=True)
        if name=='summarize':child.add_argument('--profile',type=Path)
    args=parser.parse_args(argv)
    try:
        if args.command=='prepare':result=prepare(args.manifest,expected_manifest_sha=args.expected_manifest_sha,s15_path=args.s15,expected_s15_sha=args.expected_s15_sha,s20_plan=args.s20_plan,expected_s20_plan_sha=args.expected_s20_plan_sha,s20_summary=args.s20_summary,expected_s20_summary_sha=args.expected_s20_summary_sha,output=args.output)
        elif args.command=='demo':result=demo(args.output)
        elif args.command=='zero':result=zero(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output)
        elif args.command=='profile':result=profile(args.plan,expected_plan_sha=args.expected_plan_sha,zero_path=args.zero,output=args.output)
        else:result=summarize(args.plan,expected_plan_sha=args.expected_plan_sha,zero_path=args.zero,profile_path=args.profile,output=args.output)
        return result.get('exit_code',0)
    except Exception as exc:
        print('Profil rho interrompu / Rho profile interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
