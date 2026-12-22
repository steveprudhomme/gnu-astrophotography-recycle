# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Comparer une source refusée à un témoin accepté, sans réadmission.
EN: Compare a refused source with an accepted witness without readmission.
Only witness roles receive new fits on real data. Historical references are
read-only; synthetic roles never force accepted or refused status.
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
ROOT=Path(__file__).resolve().parents[1]
CURRENT_VERSION='0.17.0a26'
S21_PATH='examples/profile_real_stellar_rho.py'
S21_SHA='6f4397ee9c16903f9f8bd842b46692b9a5d35ea1acd5f93e3260c8d3878897b8'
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

def _s21():return _module('_gar_accepted_witness_s21',S21_PATH,S21_SHA)
def _s15():return _s21()._s15()
def _s20():return _s21()._s20()
def _s19():return _s21()._s19()
def _s16():return _s21()._s16()
def _h14():return _s21()._h14()
def _parent():return _s21()._parent()
def _same(a,b):return _s21()._same(a,b)
def _pin(path,digest=None):return _s21()._pin(path,digest)
def _relative(path):return _s21()._relative(path)
def _local(value):return _s21()._local(value)
def _flags():return dict(**_s21()._flags(),historical_statuses_preserved=True)
def _fit_cell(engine,context,baseline,delta,group):return _s21()._fit_cell(engine,context,baseline,delta,group)
def _zero_checks(row,baseline):return _s21()._zero_checks(row,baseline)
def _validate_row(row,entry,plan,zero_only):return _s21()._validate_row(row,entry,plan,zero_only)


def _current_profile():
    """FR : Profil actuel sans porte S15 figée. EN: Current profile without the frozen S15 gate."""
    s15=_s15();parent=_parent();
    if parent._sha(ROOT/S21_PATH)!=S21_SHA:raise ValueError('Source S21 différente. / S21 source differs.')
    sources={n:parent._sha(ROOT/n) for n in s15.GAR_FILES}
    if parent._sha(ROOT/S15_PATH)!=S15_SHA or parent._sha(ROOT/S20_PATH)!=S20_SHA:raise ValueError('Source épinglée modifiée. / Pinned source changed.')
    for name,digest in s15.EXTRA_PINS.items():
        if sources[name]!=digest:raise ValueError('Import supplémentaire différent. / Additional import differs.')
    s15._version_proof((ROOT/'src/gar/__init__.py').read_bytes(),CURRENT_VERSION,CURRENT_VERSION,sources['src/gar/__init__.py'])
    return dict(schema='gar-accepted-witness-current-profile-1',s21_sha256=S21_SHA,tool_sha256=parent._sha(Path(__file__)),s15_sha256=S15_SHA,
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

def _integrity(plan,before):
    if _current_profile()!=before:raise ValueError('Source modifiée. / Source changed.')
    _s19()._s18()._s17()._check_json_pins(plan['source_json_pins'])

def _publish(out,name,result,integrity):
    """FR : Invalider aussi après une écriture tardive. EN: Invalidate even after a late write."""
    try:_h14()._save_completed(out,name,result,integrity)
    except Exception as exc:
        _h14()._invalidate_created(out,name,result,exc);_h14()._write_failure(out,exc);raise

def _entries(plan,zero_only):
    return [dict(cell_id=p['problem_id']+'/'+str(ix)+'/'+str(iy),problem_id=p['problem_id'],group_id=p['group_id'],group_index=i,delta_pixels=[x,y])
        for i,p in enumerate(plan['manifest']['problems']) for ix,x in enumerate(_s16().GRID) for iy,y in enumerate(_s16().GRID) if ((x,y)==(0.,0.))==zero_only]

def _select_witness(history,epoch=0):
    """FR : Premier primaire admis dans la pose fixée, sans classement par coût.
    EN: First admitted primary in the fixed frame, without cost ranking.
    """
    frames=history.get('frames')
    if type(epoch) is not int or epoch<0 or not isinstance(frames,list) or epoch>=len(frames):raise ValueError('Époque invalide. / Invalid epoch.')
    frame=frames[epoch]
    if frame.get('epoch')!=epoch or type(frame.get('epoch')) is not int or not isinstance(frame.get('profiles'),dict):raise ValueError('Ordre des poses incohérent. / Inconsistent frame order.')
    examined=[]
    for label,profile in frame['profiles'].items():
        groups=profile.get('groups',[]);cases=[]
        for i in (0,1):
            group=groups[i] if isinstance(groups,list) and len(groups)>i else {}
            row=group.get('cases',[])
            cases.append(row[0] if isinstance(row,list) and row and isinstance(row[0],dict) else {})
        eligible=all(c.get('case_id')=='primary' and c.get('accepted') is True and c.get('status')=='accepted' for c in cases)
        examined.append(dict(label=label,eligible_both_groups=eligible))
        if eligible:
            guide=profile.get('guide');recorded=frame.get('guides',{}).get(label)
            if guide is None:guide=recorded
            if recorded is not None and guide!=recorded:raise ValueError('Guide incohérent. / Inconsistent guide.')
            if not isinstance(guide,dict) or set(guide)!={'x','y'}:raise ValueError('Guide absent. / Missing guide.')
            return copy.deepcopy(dict(label=label,guide=guide,source_cases=cases,examined_before_selection=examined))
    raise ValueError('Aucun témoin admis dans cette pose. / No admitted witness in this frame.')

def _validate_manifest(manifest):
    keys={'schema','input_kind','execution_authorized','history','frame','reference_label','witness_label','historical_python_version'}
    if (not isinstance(manifest,dict) or set(manifest)!=keys or manifest.get('schema')!='gar-accepted-witness-manifest-1'
        or manifest.get('input_kind') not in ('synthetic','private_local_copy') or manifest.get('execution_authorized') is not True):raise ValueError('Manifeste témoin invalide. / Invalid witness manifest.')
    frame=manifest['frame'];history=manifest['history']
    if not isinstance(frame,dict) or set(frame)!={'epoch','local_copy','sha256','shape_native'} or type(frame['epoch']) is not int or frame['epoch']!=0:
        raise ValueError('Même pose initiale requise. / Same initial frame required.')
    if not isinstance(history,dict) or set(history)!={'path','sha256'}:raise ValueError('Historique invalide. / Invalid history.')
    _local(history['path']);_s15()._relative(frame['local_copy'],('.fit','.fits'))
    for digest in (history['sha256'],frame['sha256']):
        if not isinstance(digest,str) or not _parent().SHA256.fullmatch(digest):raise ValueError('SHA invalide. / Invalid SHA.')
    if (not isinstance(frame['shape_native'],list) or len(frame['shape_native'])!=2
        or any(type(n) is not int or n<64 or n%2 for n in frame['shape_native'])):raise ValueError('Dimensions invalides. / Invalid dimensions.')
    if any(not isinstance(manifest[k],str) or not manifest[k] for k in ('reference_label','witness_label','historical_python_version')) or manifest['reference_label']==manifest['witness_label']:
        raise ValueError('Deux rôles distincts requis. / Two distinct roles required.')
    return manifest

def _role_data(manifest,frame,label,cases):
    guide=frame['guides'][label]
    if not isinstance(guide,dict) or set(guide)!={'x','y'} or any(type(v) not in (int,float) or not math.isfinite(v) for v in guide.values()):raise ValueError('Guide invalide. / Invalid guide.')
    if not 0<=guide['x']<frame['shape_native'][1] or not 0<=guide['y']<frame['shape_native'][0]:raise ValueError('Guide hors image. / Guide outside image.')
    if len(cases)!=2:raise ValueError('Deux baselines requises. / Two baselines required.')
    for case in cases:_h14()._validate_case(case);_s16()._validate_baseline(case)
    problems=[dict(problem_id=letter,epoch=frame['epoch'],label=label,group_id=group,case_id='primary') for letter,group in zip(('A','B'),('parity_00','parity_01'))]
    return dict(problems=problems,selection=dict(frame=copy.deepcopy(frame),guide=copy.deepcopy(guide),source_cases=copy.deepcopy(cases),shape_native=frame['shape_native'],reader_descriptor=frame['reader_descriptor']))

def _provenance(history,manifest,before):
    """FR : Prouver la version seule en mémoire, sans ancienne porte figée.
    EN: Prove version metadata in memory without a frozen historical gate.
    """
    if manifest['input_kind']=='synthetic':
        source=history.get('source_profile',{})
        if source!=before:raise ValueError('Reçu fictif courant différent. / Current synthetic receipt differs.')
        saved=source['gar_sources'];pillow=source['pillow']
    else:
        source=history['source_profile'];saved=source.get('s1_dependencies',{});pillow=saved.get('Pillow')
        if source.get('reader_sha256')!=_s15().S1_SHA or source.get('pipeline_profile',{}).get('libraries')!=_h14()._profile()['libraries']:
            raise ValueError('Filiation lecteur différente. / Reader lineage differs.')
    if any(saved.get(n)!=before['gar_sources'][n] for n in _s15().FUNCTIONAL_GAR) or pillow!=before['pillow']:raise ValueError('Source fonctionnelle différente. / Functional source differs.')
    proof=_s15()._version_proof((ROOT/'src/gar/__init__.py').read_bytes(),CURRENT_VERSION,manifest['historical_python_version'],saved.get('src/gar/__init__.py'))
    return dict(functional_sources_match=True,pillow_matches=True,package_metadata=proof,old_receipts_requalified=False,
        extra_imports_pinned_now=list(_s15().EXTRA_PINS),extra_import_historical_hashes_available=manifest['input_kind']=='synthetic')

def _read_reference_s21(plan_path,plan_sha,summary_path,summary_sha,before):
    """FR : Relire seulement les reçus refusés déjà calculés.
    EN: Read only already computed refused-case receipts.
    Neither S21's current-version gate nor its real selection is replaced.
    """
    plan,pp,pd=_pin(plan_path,plan_sha);summary,sp,sd=_pin(summary_path,summary_sha)
    saved=plan.get('source_profile',{})
    if (plan.get('schema')!='gar-real-stellar-rho-plan-1' or summary.get('schema')!='gar-real-stellar-rho-summary-1'
        or not all(d.get('complete') is True and d.get('products_valid') is True and type(d.get('exit_code')) is int and d['exit_code']==0 for d in (plan,summary))
        or plan.get('input_kind')!='private_local_copy' or summary.get('input_kind')!='private_local_copy' or summary.get('execution_complete') is not True
        or summary.get('plan_sha256')!=pd or summary.get('source_profile_before')!=saved or summary.get('source_profile_after')!=saved
        or saved.get('tool_sha256')!=S21_SHA or saved.get('current_python_package_version')!='0.17.0a25'):
        raise ValueError('Référence S21 incomplète. / Incomplete S21 reference.')
    for name in ('s15_sha256','s20_sha256','s20_profile','reader_sha256','pillow'):
        if saved.get(name)!=before[name]:raise ValueError('Dépendance S21 différente. / S21 dependency differs.')
    if any(saved.get('gar_sources',{}).get(n)!=before['gar_sources'][n] for n in (*_s15().FUNCTIONAL_GAR,*_s15().EXTRA_PINS)):
        raise ValueError('Code S21 fonctionnel différent. / Functional S21 code differs.')
    version=_s15()._version_proof((ROOT/'src/gar/__init__.py').read_bytes(),CURRENT_VERSION,'0.17.0a25',saved['gar_sources']['src/gar/__init__.py'])
    _s19()._s18()._s17()._check_json_pins(plan['source_json_pins'])
    pins=summary.get('sealed_phase_pins',[])
    if not isinstance(pins,list) or len(pins)!=4:raise ValueError('Deux phases S21 scellées requises. / Two sealed S21 phases required.')
    zeros,zpins=_s21()._read_product(_local(pins[0]['path']).parent,'zero',plan,pd,saved)
    profiles,ppins=_s21()._read_product(_local(pins[2]['path']).parent,'profile',plan,pd,saved)
    if pins!=zpins+ppins or profiles.get('zero_product_pins')!=zpins:raise ValueError('Sceaux S21 différents. / S21 seals differ.')
    raw=zeros['cells']+profiles['cells'];received=summary.get('cells',[])
    if len(received)!=50 or len({r['cell_id'] for r in received})!=50:raise ValueError('Cinquante références requises. / Fifty references required.')
    lookup={r['cell_id']:r for r in received}
    for row in raw:
        if row['cell_id'] not in lookup or any(not _same(lookup[row['cell_id']].get(k),v) for k,v in row.items()):raise ValueError('Ligne S21 substituée. / S21 row substituted.')
    for k,v in _s21()._flags().items():
        if plan.get(k) is not v or summary.get(k) is not v:raise ValueError('Portée S21 différente. / S21 scope differs.')
    refs=dict(plan=dict(path=_relative(pp),sha256=pd),summary=dict(path=_relative(sp),sha256=sd),zero_dir=_relative(_local(pins[0]['path']).parent),profile_dir=_relative(_local(pins[2]['path']).parent))
    return plan,summary,refs,_s20()._pins_unique(plan['source_json_pins']+pins+[refs['plan'],refs['summary']]),version

def _bundle(manifest_path,manifest_sha,s21_plan=None,s21_plan_sha=None,s21_summary=None,s21_summary_sha=None):
    manifest,mp,md=_pin(manifest_path,manifest_sha);_validate_manifest(manifest);before=_current_profile()
    history,hp,hd=_pin(_local(manifest['history']['path']),manifest['history']['sha256']);provenance=_provenance(history,manifest,before)
    references=None;pins=[dict(path=_relative(mp),sha256=md),dict(path=_relative(hp),sha256=hd)]
    if manifest['input_kind']=='private_local_copy':
        if any(v is None for v in (s21_plan,s21_plan_sha,s21_summary,s21_summary_sha)):raise ValueError('Quatre options S21 requises. / Four S21 options required.')
        _parent()._validate(history)
        oldplan,oldsummary,references,oldpins,oldversion=_read_reference_s21(s21_plan,s21_plan_sha,s21_summary,s21_summary_sha,before);pins+=oldpins
        original=oldplan['manifest']
        if manifest['history']!=original['history'] or manifest['frame']!=original['frame'] or manifest['reference_label']!=original['problems'][0]['label'] or manifest['historical_python_version']!=original['historical_python_version']:
            raise ValueError('Autre pose ou référence. / Different frame or reference.')
        frame=history['frames'][manifest['frame']['epoch']]
        if any(frame.get(k)!=v for k,v in manifest['frame'].items()):raise ValueError('Copie historique différente. / Historical copy differs.')
        chosen=_select_witness(history,epoch=manifest['frame']['epoch'])
        if chosen['label']!=manifest['witness_label']:raise ValueError('Témoin préchoisi différent. / Preselected witness differs.')
        refcases=[]
        for i in (0,1):refcases.append(frame['profiles'][manifest['reference_label']]['groups'][i]['cases'][0])
        if not _same(refcases,oldplan['selection']['source_cases']):raise ValueError('Baselines refusées substituées. / Refused baselines substituted.')
        roles=dict(reference=_role_data(manifest,frame,manifest['reference_label'],refcases),witness=_role_data(manifest,frame,chosen['label'],chosen['source_cases']))
        if not _same(roles['reference']['selection'],oldplan['selection']):raise ValueError('Contexte de référence S21 différent. / S21 reference context differs.')
        provenance['S21_metadata_version']=oldversion;selection_rule=chosen['examined_before_selection']
    else:
        if any(v is not None for v in (s21_plan,s21_plan_sha,s21_summary,s21_summary_sha)):raise ValueError('Aucun reçu réel dans la démo. / No real receipt in the demo.')
        if history.get('schema')!='gar-accepted-witness-synthetic-receipt-1' or history.get('no_fake_historical_receipt') is not True or not history.get('complete') or not history.get('products_valid') or history.get('exit_code')!=0:
            raise ValueError('Quatre baselines fictives calculées requises. / Four computed synthetic baselines required.')
        frame=history['frames'][0]
        if any(frame.get(k)!=v for k,v in manifest['frame'].items()):raise ValueError('Image fictive différente. / Synthetic image differs.')
        chosen=_select_witness(history,epoch=0)
        if chosen['label']!=manifest['witness_label']:raise ValueError('Témoin fictif non admis au premier rang. / Synthetic witness not first eligible.')
        roles={role:_role_data(manifest,frame,manifest[role+'_label'],[frame['profiles'][manifest[role+'_label']]['groups'][i]['cases'][0] for i in (0,1)]) for role in ('reference','witness')}
        selection_rule=chosen['examined_before_selection']
    return dict(manifest=manifest,roles=roles,historical_provenance=provenance,S21_reference=references,
        source_json_pins=_s20()._pins_unique(pins),selection_rule=selection_rule,
        references=dict(manifest=dict(path=_relative(mp),sha256=md),s21_plan=None if s21_plan is None else dict(path=_relative(Path(s21_plan)),sha256=s21_plan_sha.lower()),
        s21_summary=None if s21_summary is None else dict(path=_relative(Path(s21_summary)),sha256=s21_summary_sha.lower())))

def prepare(manifest_path,*,expected_manifest_sha,output,s21_plan=None,expected_s21_plan_sha=None,s21_summary=None,expected_s21_summary_sha=None):
    """FR : Déclarer les rôles depuis JSON seuls. EN: Declare roles from JSON only."""
    before=_current_profile();bundle=_bundle(manifest_path,expected_manifest_sha,s21_plan,expected_s21_plan_sha,s21_summary,expected_s21_summary_sha)
    result=dict(schema='gar-accepted-witness-plan-1',source_profile=before,input_kind=bundle['manifest']['input_kind'],**bundle,pixels_read=False,**_flags())
    out=_parent()._new(output);_publish(out,'plan.json',result,lambda:_integrity(result,before));return result

def _load_plan(path,digest):
    plan,path,actual=_pin(path,digest);before=_current_profile()
    if plan.get('schema')!='gar-accepted-witness-plan-1' or not plan.get('complete') or not plan.get('products_valid') or plan.get('exit_code')!=0 or plan.get('source_profile')!=before or plan.get('pixels_read') is not False or any(plan.get(k) is not v for k,v in _flags().items()):raise ValueError('Plan témoin invalide. / Invalid witness plan.')
    refs=plan['references'];a=refs['s21_plan'];b=refs['s21_summary']
    bundle=_bundle(_local(refs['manifest']['path']),refs['manifest']['sha256'],None if a is None else _local(a['path']),None if a is None else a['sha256'],None if b is None else _local(b['path']),None if b is None else b['sha256'])
    if any(not _same(plan.get(k),v) for k,v in bundle.items()) or plan['input_kind']!=plan['manifest']['input_kind']:raise ValueError('Rôles ou filiation substitués. / Roles or lineage substituted.')
    _integrity(plan,before);return plan,path,before

def _role_plan(plan,role):
    """FR : Vue interne de données, pas un faux plan S21.
    EN: Internal data view, never a fabricated S21 plan.
    """
    if role not in ('reference','witness'):raise ValueError('Rôle inconnu. / Unknown role.')
    view=copy.deepcopy(plan);view['role']=role;view['selection']=copy.deepcopy(plan['roles'][role]['selection'])
    view['manifest']=dict(plan['manifest'],problems=copy.deepcopy(plan['roles'][role]['problems']))
    return view

def _historical_reference(plan,path,plan_sha,before,zero_path,profile_path,output):
    """FR : Aucun nouveau fit ou décodage pour les refus conservés.
    EN: No new fit or decode for retained refused cases.
    """
    refs=plan['S21_reference']
    if refs is None:raise ValueError('Référence historique absente. / Missing historical reference.')
    if _relative(_parent()._safe_local(zero_path))!=refs['zero_dir'] or profile_path is not None and _relative(_parent()._safe_local(profile_path))!=refs['profile_dir']:
        raise ValueError('Autre dossier S21 passé en argument. / Different S21 directory supplied.')
    oldplan,oldsummary,actual,pins,version=_read_reference_s21(_local(refs['plan']['path']),refs['plan']['sha256'],_local(refs['summary']['path']),refs['summary']['sha256'],before)
    if actual!=refs:raise ValueError('Référence historique substituée. / Historical reference substituted.')
    result=dict(schema='gar-accepted-witness-summary-1',role='reference',input_kind=plan['input_kind'],source_profile_before=before,source_profile_after=before,
        plan_sha256=plan_sha.lower(),data_origin='historical_S21',count_scope='historical rows retained; no new fit or decode',historical_source_profile=oldplan['source_profile'],historical_plan_sha256=refs['plan']['sha256'],historical_summary_sha256=refs['summary']['sha256'],
        metadata_version_proof=version,cells=copy.deepcopy(oldsummary['cells']),execution_complete=True,boundary_preserved=False,
        phase_directories=dict(zero=refs['zero_dir'],profile=refs['profile_dir']),sealed_phase_pins=pins,
        counts=dict(requested_cells=50,recorded_states=50,new_nuisance_fits=0,new_real_fits=0,new_synthetic_fits=0,reused_reference_rows=50,new_native_pixel_decodes=0,new_native_pixel_decode_attempts=0,fixed_view_PRF_calls=0),**_flags())
    out=_parent()._new(output)
    def integrity():
        _integrity(plan,before);_s19()._s18()._s17()._check_json_pins(pins)
        if _parent()._sha(path)!=plan_sha.lower():raise ValueError('Plan changé. / Plan changed.')
    try:
        _parent()._write(out/'report.md','# Référence historique / Historical reference\n\nCinquante états conservés, aucun nouveau fit ou décodage. / Fifty retained states; no new fit or decode.')
        _publish(out,'summary.json',result,integrity);return result
    except Exception as exc:
        _h14()._invalidate_created(out,'summary.json',result,exc)
        if not (out/'failure.json').exists():_h14()._write_failure(out,exc)
        raise

def zero(plan_path,*,expected_plan_sha,role,output):return _run(plan_path,expected_plan_sha=expected_plan_sha,role=role,output=output)
def profile(plan_path,*,expected_plan_sha,role,zero_path,output):return _run(plan_path,expected_plan_sha=expected_plan_sha,role=role,zero_path=zero_path,output=output)

def compare(plan_path,*,expected_plan_sha,reference_path,witness_path,output):
    """FR : Réassembler uniquement des preuves JSON, sans comparer les coûts bruts entre sources.
    EN: Reassemble JSON evidence only, without comparing raw costs between sources.
    """
    plan,path,before=_load_plan(plan_path,expected_plan_sha);out=_parent()._new(output);received={};pins=[];valid=True;result=None
    try:
        for role,source in (('reference',reference_path),('witness',witness_path)):
            doc,p,d=_pin(source)
            if (doc.get('schema')!='gar-accepted-witness-summary-1' or doc.get('role')!=role or doc.get('plan_sha256')!=expected_plan_sha.lower()
                or doc.get('source_profile_before')!=before or doc.get('source_profile_after')!=before or not doc.get('complete') or not doc.get('products_valid')):
                raise ValueError('Résumé de rôle substitué. / Role summary substituted.')
            dirs=doc.get('phase_directories',{})
            check=summarize(plan_path,expected_plan_sha=expected_plan_sha,role=role,zero_path=_s16()._local(dirs['zero']),profile_path=None if dirs.get('profile') is None else _s16()._local(dirs['profile']),output=out/('checked-'+role))
            if not _same(doc,check):raise ValueError('Résumé non reproduit depuis les phases. / Summary not reproduced from phases.')
            received[role]=doc;pins.append(dict(path=_relative(p),sha256=d));valid=valid and doc['execution_complete']
        lookups={role:{r['cell_id']:r for r in doc['cells']} for role,doc in received.items()}
        pairs=[]
        for entry in _entries(_role_plan(plan,'reference'),True)+_entries(_role_plan(plan,'reference'),False):
            cid=entry['cell_id'];pair=dict(cell_id=cid,group_id=entry['group_id'],delta_pixels=entry['delta_pixels'])
            for role in ('reference','witness'):
                if cid not in lookups[role]:raise ValueError('Paire manquante. / Missing pair.')
                row=lookups[role][cid];baseline=plan['roles'][role]['selection']['source_cases'][entry['group_index']]
                case=row.get('result');available=isinstance(case,dict) and case.get('status')=='computed'
                pair[role]=dict(state='computed' if available else row.get('execution_state','unknown'),historical_baseline_status=baseline['status'],
                    historical_baseline_accepted=baseline['accepted'],historical_Q0=baseline['weighted_rss'],
                    delta_Q=None if not available else case['Q_final']-baseline['weighted_rss'],diagnostic=copy.deepcopy(row.get('diagnostic')),
                    linear_active_bounds=None if not isinstance(case,dict) else case.get('linear_active_bounds'),nonlinear_active_bounds=None if not isinstance(case,dict) else case.get('nonlinear_active_bounds'),
                    historical_quadratic=None if not available else case['quadratic'])
            pairs.append(pair)
        if len(pairs)!=50:raise ValueError('Cinquante paires requises. / Fifty pairs required.')
        result=dict(schema='gar-accepted-witness-comparison-1',input_kind=plan['input_kind'],source_profile_before=before,source_profile_after=before,plan_sha256=expected_plan_sha.lower(),
            execution_complete=valid,pairs=pairs,summary_pins=pins,absolute_costs_cross_subtracted=False,
            count_scope='originating role runs counted once; comparison and revalidation perform no fit or decode',comparison_native_fits=0,comparison_pixel_decodes=0,comparison_PRF_calls=0,
            counts={key:sum(doc['counts'][key] for doc in received.values()) for key in ('new_nuisance_fits','new_real_fits','new_synthetic_fits','reused_reference_rows','new_native_pixel_decodes','new_native_pixel_decode_attempts','fixed_view_PRF_calls')},**_flags())
        def integrity():
            _integrity(plan,before);_s19()._s18()._s17()._check_json_pins(pins)
            if _parent()._sha(path)!=expected_plan_sha.lower():raise ValueError('Plan changé. / Plan changed.')
        _parent()._write(out/'report.md','# Comparaison conditionnelle / Conditional comparison\n\nRôles, baselines et bruits propres conservés ; aucun classement des coûts bruts, nouvelle covariance ou admission. / Roles, baselines and individual noise remain preserved; no raw-cost ranking, new covariance or admission.')
        _parent()._write(out/'comparison.svg','<svg xmlns="http://www.w3.org/2000/svg" width="800" height="180" role="img"><title>Comparaison de rôles / Role comparison</title><desc>Fifty paired states, with individual baseline references; no absolute cost ranking.</desc><rect width="800" height="180" fill="white"/><text x="20" y="50" font-family="sans-serif" font-size="22">50 paires / pairs — références propres / individual references</text><text x="20" y="100" font-family="sans-serif" font-size="18">Aucune nouvelle admission / No new admission</text></svg>')
        if not valid:
            integrity();result.update(complete=True,products_valid=True,exit_code=2,completion_scope='through_final_integrity_check_only')
            _parent()._write(out/'comparison.json',result,json_document=True);integrity()
        else:_publish(out,'comparison.json',result,integrity)
        return result
    except Exception as exc:
        _h14()._invalidate_created(out,'comparison.json',result,exc)
        if not (out/'failure.json').exists():_h14()._write_failure(out,exc)
        raise

class _ViewIncident(Exception):
    """FR : Conserver les appels PRF fixes partiels. EN: Retain partial fixed PRF calls."""
    def __init__(self,message,calls,views):
        super().__init__(message);self.calls=calls;self.views=views

def _fixed_views(engine,image,plan,witness_context=None):
    """FR : Quatre PRF fixes, aucun ajustement ou décodage supplémentaire.
    EN: Four fixed PRFs, without another fit or pixel decode.
    Only valid selected native samples are displayed; missing pixels stay blank.
    """
    views=[];calls=0
    try:
        for role in ('reference','witness'):
            data=plan['roles'][role];selection=data['selection']
            context=witness_context if role=='witness' and witness_context is not None else _s15()._context(engine,image,selection['guide'],data['problems'])
            before=_h14()._snapshot(context)
            for group,baseline in enumerate(selection['source_cases']):
                x,y,pixels,guide,noise,median,count=_s16()._selected_arrays(engine,context,baseline,group)
                calls+=1
                light=engine.prf.evaluate_prf(x,y,flux=1.,x_0=baseline['centre_native_pixels'][0],y_0=baseline['centre_native_pixels'][1],**baseline['shape'])
                model=_s16()._design(engine,x,y,guide,light) @ engine.np.asarray(baseline['coefficients'])+median
                residual=model-pixels
                q=float((residual/noise) @ (residual/noise))
                if not _s16()._gate(q,baseline['weighted_rss']):raise ValueError('Vue fixe différente de Q0. / Fixed view differs from Q0.')
                views.append(dict(role=role,problem_id=data['problems'][group]['problem_id'],group_id=data['problems'][group]['group_id'],
                    guide_native_pixels=guide.tolist(),x_native_pixels=x.tolist(),y_native_pixels=y.tolist(),data_adu=pixels.tolist(),model_adu=model.tolist(),
                    residual_model_minus_data_adu=residual.tolist(),noise_proxy_adu=noise,median_adu=median,valid_samples=count,historical_Q0=baseline['weighted_rss'],reconstructed_Q=q))
            if _h14()._snapshot(context)!=before:raise ValueError('Pixels modifiés par les vues. / Pixels changed by views.')
        if len(views)!=4:raise ValueError('Quatre vues requises. / Four views required.')
        all_values=[value for v in views for key in ('data_adu','model_adu') for value in v[key]]
        residual_max=max(abs(value) for v in views for value in v['residual_model_minus_data_adu'])
        return dict(schema='gar-accepted-witness-fixed-views-1',input_kind=plan['input_kind'],views=views,fixed_PRF_calls=4,new_fits=0,new_decodes=0,
            scales=dict(data_and_model_adu=[min(all_values),max(all_values)],residual_adu=[-residual_max,residual_max]),
            display='one rectangle per valid native pixel; native rows increase downward; no interpolation or analysis changes')
    except Exception as exc:
        raise _ViewIncident(type(exc).__name__+': '+str(exc),calls,views) from exc

def demo(output):
    """FR : Deux zones, quatre baselines calculées, aucun statut imposé.
    EN: Two zones, four computed baselines, no forced status.
    """
    before=_current_profile();out=_parent()._new(output);receipt=None;manifest=None
    try:
        reader=_s15()._load_s1();_check_loaded_paths();engine=_h14()._engines();application=_h14()._parent_snapshot(engine)
        from astropy.io import fits
        shape=[192,196];started=time.monotonic();_s15()._budget(reader,shape,started)
        # FR : L'ordre est fixé avant les fits ; aucun reclassement des résultats.
        # EN: Order is fixed before fits; no result-based reordering.
        specs=[('zone_witness',dict(x=48,y=48),(48.3,48.6),1.6,240000.),('zone_reference',dict(x=144,y=140),(144.2,140.4),2.8,80000.)]
        image=None
        for label,guide,phase,sigma,flux in specs:
            one=_h14()._render_image(shape=tuple(shape),phase=phase,sigma=sigma,flux=flux,offsets=((.15,-.05),(-.1,.25),(.1,-.2),(-.15,.1)),noise_sigma=0.,seed=None)
            image=one if image is None else image+one-8000.
        copy_path=out/'demo.fit';hdu=fits.PrimaryHDU(data=image);hdu.header['GARSYNTH']=True;hdu.writeto(copy_path,overwrite=False);image=None
        image,descriptor=reader._read_image(copy_path)
        if descriptor.get('synthetic') is not True or descriptor.get('dimensions')!=shape:raise ValueError('Démo native différente. / Native demo differs.')
        profiles={};guides={};snapshots=[]
        for label,guide,phase,sigma,flux in specs:
            problems=[dict(problem_id=letter,epoch=0,label=label,group_id=group,case_id='primary') for letter,group in zip(('A','B'),('parity_00','parity_01'))]
            context=_s15()._context(engine,image,guide,problems);snapshot=_h14()._snapshot(context);values,xx,yy,parity,invalid,g,backgrounds=context;groups=[]
            for group in (0,1):
                _s15()._budget(reader,shape,started)
                case=engine._fit_case(values,xx,yy,parity,invalid,g,backgrounds[group],group=group,name='primary',radius=12,constant=False)
                _h14()._validate_case(case);_s16()._validate_baseline(case)
                groups.append(dict(group_id=('parity_00','parity_01')[group],background_proxy=copy.deepcopy(backgrounds[group]),cases=[case]))
            profiles[label]=dict(guide=guide,groups=groups);guides[label]=guide;snapshots.append((context,snapshot))
        fit_sha=_parent()._sha(copy_path);image_sha=hashlib.sha256(image.tobytes()).hexdigest()
        def integrity():
            if (_current_profile()!=before or _parent()._sha(copy_path)!=fit_sha or hashlib.sha256(image.tobytes()).hexdigest()!=image_sha
                or any(_h14()._snapshot(c)!=s for c,s in snapshots)):raise ValueError('Démo modifiée. / Demo changed.')
            _h14()._check_parent(engine,application);_check_loaded_paths()
        frame=dict(epoch=0,local_copy=_relative(copy_path),sha256=fit_sha,shape_native=shape,guides=guides,profiles=profiles,reader_descriptor=descriptor)
        receipt=dict(schema='gar-accepted-witness-synthetic-receipt-1',input_kind='synthetic',source_profile=before,frames=[frame],no_fake_historical_receipt=True,
            statuses_forced=False,counts=dict(direct_parent_fits=4,native_pixel_decodes=1))
        _publish(out,'synthetic-receipt.json',receipt,integrity)
        manifest=dict(schema='gar-accepted-witness-manifest-1',input_kind='synthetic',execution_authorized=True,
            history=dict(path=_relative(out/'synthetic-receipt.json'),sha256=_parent()._sha(out/'synthetic-receipt.json')),frame={k:frame[k] for k in ('epoch','local_copy','sha256','shape_native')},
            reference_label='zone_reference',witness_label='zone_witness',historical_python_version=CURRENT_VERSION)
        _validate_manifest(manifest);selected=_select_witness(receipt,epoch=0)
        if selected['label']!=manifest['witness_label']:raise ValueError('La démo ne produit pas le témoin déclaré. / Demo does not produce the declared witness.')
        _parent()._write(out/'plan.json',manifest,json_document=True);integrity();return dict(exit_code=0,manifest=manifest,synthetic_receipt=receipt)
    except Exception as exc:
        _h14()._invalidate_created(out,'synthetic-receipt.json',receipt,exc);_h14()._invalidate_created(out,'plan.json',manifest,exc)
        if not (out/'failure.json').exists():_h14()._write_failure(out,exc)
        raise

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);commands=parser.add_subparsers(dest='command',required=True)
    child=commands.add_parser('demo');child.add_argument('--output',type=Path,required=True)
    child=commands.add_parser('prepare');child.add_argument('manifest',type=Path);child.add_argument('--expected-manifest-sha',required=True);child.add_argument('--output',type=Path,required=True)
    for name in ('s21-plan','s21-summary'):child.add_argument('--'+name,type=Path)
    for name in ('expected-s21-plan-sha','expected-s21-summary-sha'):child.add_argument('--'+name)
    for name in ('zero','profile','summarize'):
        child=commands.add_parser(name);child.add_argument('plan',type=Path);child.add_argument('--expected-plan-sha',required=True);child.add_argument('--role',choices=('reference','witness'),required=True);child.add_argument('--output',type=Path,required=True)
        if name!='zero':child.add_argument('--zero',type=Path,required=True)
        if name=='summarize':child.add_argument('--profile',type=Path)
    child=commands.add_parser('compare');child.add_argument('plan',type=Path);child.add_argument('--expected-plan-sha',required=True);child.add_argument('--reference',type=Path,required=True);child.add_argument('--witness',type=Path,required=True);child.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(argv)
    try:
        if args.command=='demo':result=demo(args.output)
        elif args.command=='prepare':result=prepare(args.manifest,expected_manifest_sha=args.expected_manifest_sha,s21_plan=args.s21_plan,expected_s21_plan_sha=args.expected_s21_plan_sha,s21_summary=args.s21_summary,expected_s21_summary_sha=args.expected_s21_summary_sha,output=args.output)
        elif args.command=='compare':result=compare(args.plan,expected_plan_sha=args.expected_plan_sha,reference_path=args.reference,witness_path=args.witness,output=args.output)
        elif args.command=='zero':result=zero(args.plan,expected_plan_sha=args.expected_plan_sha,role=args.role,output=args.output)
        elif args.command=='profile':result=profile(args.plan,expected_plan_sha=args.expected_plan_sha,role=args.role,zero_path=args.zero,output=args.output)
        else:result=summarize(args.plan,expected_plan_sha=args.expected_plan_sha,role=args.role,zero_path=args.zero,profile_path=args.profile,output=args.output)
        return result.get('exit_code',0)
    except Exception as exc:
        print('Comparaison témoin interrompue / Witness comparison interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2


def _views_svg(views):
    """FR : Rendre uniquement les valeurs conservées. EN: Render retained values only."""
    import html
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1440" viewBox="0 0 1200 1440" role="img" aria-labelledby="title desc">',
        '<title id="title">Baselines natives / Native baselines</title><desc id="desc">Données, modèle fixe, résidu modèle moins données ; pixels valides seulement. / Data, fixed model, model minus data; valid native pixels only. Common deterministic ADU scales.</desc>',
        '<rect width="1200" height="1440" fill="white"/><g font-family="sans-serif" fill="#17212b">']
    keys=('data_adu','model_adu','residual_model_minus_data_adu')
    for row,view in enumerate(views['views']):
        parts.append('<text x="18" y="'+str(28+row*355)+'" font-size="18">'+html.escape(view['role']+' / '+view['problem_id']+' / '+view['group_id'])+'</text>')
        minx=min(view['x_native_pixels']);miny=min(view['y_native_pixels']);maxx=max(view['x_native_pixels']);maxy=max(view['y_native_pixels']);step=280/max(maxx-minx+1,maxy-miny+1)
        for col,key in enumerate(keys):
            lo,hi=views['scales']['residual_adu' if col==2 else 'data_and_model_adu'];span=hi-lo if hi>lo else 1.
            left=20+col*395;top=50+row*355
            parts.append('<text x="'+str(left)+'" y="'+str(top)+'" font-size="13">'+html.escape(key+' ['+format(lo,'.6g')+', '+format(hi,'.6g')+'] ADU')+'</text>')
            for x,y,value in zip(view['x_native_pixels'],view['y_native_pixels'],view[key]):
                shade=max(0,min(255,int(255*(value-lo)/span)))
                parts.append('<rect x="'+str(left+(x-minx)*step)+'" y="'+str(top+14+(y-miny)*step)+'" width="'+str(step)+'" height="'+str(step)+'" fill="rgb('+','.join([str(shade)]*3)+')"/>')
    return '\n'.join(parts+['</g></svg>'])


def _read_product(directory,stem,plan,plan_sha,before):
    directory=_parent()._safe_local(directory)
    if (directory/'failure.json').exists():raise ValueError('Phase échouée. / Failed phase.')
    seal,_,_=_pin(directory/(stem+'-seal.json'));product,path,digest=_pin(directory/(stem+'.json'),seal.get('product_sha256'))
    entries=_entries(plan,stem=='zero')
    if (seal.get('schema')!='gar-accepted-witness-'+stem+'-seal-1' or seal.get('plan_sha256')!=plan_sha.lower()
        or not seal.get('complete') or not seal.get('products_valid') or seal.get('exit_code')!=0
        or product.get('schema')!='gar-accepted-witness-'+stem+'-1' or not product.get('complete') or not product.get('products_valid')
        or product.get('exit_code')!=0 or product.get('source_profile_before')!=before or product.get('source_profile_after')!=before
        or product.get('role')!=plan['role'] or seal.get('role')!=plan['role'] or product.get('plan_sha256')!=plan_sha.lower() or product.get('zero_gate_passed') is not True
        or len(product.get('cells',[]))!=len(entries)):raise ValueError('Produit scellé incomplet. / Incomplete sealed product.')
    for row,entry in zip(product['cells'],entries):_validate_row(row,entry,plan,stem=='zero')
    view_pins=product.get('fixed_view_pins',[])
    wanted=stem=='zero' and plan['role']=='witness'
    if product.get('fixed_view_PRF_calls')!=(4 if wanted else 0) or seal.get('fixed_view_pins')!=view_pins or len(view_pins)!=(2 if wanted else 0):
        raise ValueError('Compteur ou sceau des vues différent. / View count or seal differs.')
    for pin,name in zip(view_pins,('fixed-views.json','fixed-views.svg')):
        if pin.get('path')!=_relative(directory/name) or _parent()._sha(directory/name)!=pin.get('sha256'):raise ValueError('Vue fixe substituée. / Fixed view substituted.')
    if wanted:
        data,_,_=_pin(directory/'fixed-views.json',view_pins[0]['sha256'])
        if data.get('schema')!='gar-accepted-witness-fixed-views-1' or data.get('input_kind')!=plan['input_kind'] or len(data.get('views',[]))!=4 or data.get('fixed_PRF_calls')!=4 or data.get('new_fits')!=0 or data.get('new_decodes')!=0:
            raise ValueError('Vues fixes incomplètes. / Incomplete fixed views.')
    counts=dict(cells=len(entries),native_pixel_decodes=1,native_pixel_decode_attempts=1,
        residual_calls=sum(r['result']['residual_calls'] for r in product['cells']),complete_diagnostics=sum(r['diagnostic']['complete'] for r in product['cells']))
    if not _same(product.get('counts'),counts) or any(product.get(k) is not v for k,v in _flags().items()):raise ValueError('Comptes ou portée différents. / Counts or scope differ.')
    if product.get('sources_unchanged') is not True or product.get('inputs_unchanged') is not True:raise ValueError('Intégrité non déclarée. / Undeclared integrity.')
    return product,[dict(path=_relative(path),sha256=digest),dict(path=_relative(directory/(stem+'-seal.json')),sha256=_parent()._sha(directory/(stem+'-seal.json')))]

def _run(plan_path,*,expected_plan_sha,output,role,zero_path=None):
    """FR : Un seul décodage par phase. EN: At most one pixel decode per phase."""
    full_plan,path,before=_load_plan(plan_path,expected_plan_sha)
    if full_plan['input_kind']=='private_local_copy' and role=='reference':raise ValueError('Référence historique sans nouveaux fits. / Historical reference permits no new fits.')
    plan=_role_plan(full_plan,role);zero_only=zero_path is None;stem='zero' if zero_only else 'profile';zero_pins=[]
    if not zero_only:_,zero_pins=_read_product(zero_path,'zero',plan,expected_plan_sha,before)
    reader=_s15()._load_s1();_check_loaded_paths();engine=_h14()._engines();application=_h14()._parent_snapshot(engine)
    objects={k:getattr(engine,k) for k in ('least_squares','lsq_linear','np','prf')};started=time.monotonic();sel=plan['selection'];shape=sel['shape_native']
    _s15()._budget(reader,shape,started)
    copy_path=_parent()._safe_local(_s15()._relative(plan['manifest']['frame']['local_copy'],('.fit','.fits')))
    fit_sha=plan['manifest']['frame']['sha256']
    if _parent()._sha(copy_path)!=fit_sha:raise ValueError('Copie différente. / Copy differs.')
    header=reader._read_header(copy_path)
    if header!=sel['reader_descriptor'] or header['dimensions']!=shape:raise ValueError('En-tête différent. / Header differs.')
    out=_parent()._new(output);views=None;view_pins=[];rows=[];result=None;seal=None;decoded=0;decode_attempts=0;entries=_entries(plan,zero_only)
    context=None;image=None;snapshot=None;image_sha=None
    def integrity():
        _integrity(plan,before);_check_loaded_paths();_h14()._check_parent(engine,application)
        if (_parent()._sha(path)!=expected_plan_sha.lower() or _parent()._sha(copy_path)!=fit_sha
            or any(getattr(engine,k) is not v for k,v in objects.items())):raise ValueError('Source ou copie changée. / Source or copy changed.')
        if context is not None and (_h14()._snapshot(context)!=snapshot or hashlib.sha256(image.tobytes()).hexdigest()!=image_sha):raise ValueError('Mémoire changée. / Memory changed.')
        _s19()._s18()._s17()._check_json_pins(zero_pins)
        for pin in view_pins:
            if _parent()._sha(_s16()._local(pin['path']))!=pin['sha256']:raise ValueError('Vue fixe modifiée. / Fixed view changed.')
    try:
        decode_attempts=1
        image,descriptor=reader._read_image(copy_path);decoded=1
        if descriptor!=header or list(image.shape)!=shape:raise ValueError('Décodage différent. / Decode differs.')
        context=_s15()._context(engine,image,sel['guide'],plan['manifest']['problems']);snapshot=_h14()._snapshot(context);image_sha=hashlib.sha256(image.tobytes()).hexdigest();reconstructed={}
        if zero_only and role=='witness':
            views=_fixed_views(engine,image,full_plan,witness_context=context)
            _parent()._write(out/'fixed-views.json',views,json_document=True)
            _parent()._write(out/'fixed-views.svg',_views_svg(views))
            view_pins=[dict(path=_relative(out/name),sha256=_parent()._sha(out/name)) for name in ('fixed-views.json','fixed-views.svg')]
        with (out/'progress.jsonl').open('x',encoding='utf-8',newline='\n') as stream:
            for entry in entries:
                _s15()._budget(reader,shape,started);group=entry['group_index'];base=sel['source_cases'][group]
                if group not in reconstructed:reconstructed[group]=_s16()._baseline_reconstruction(engine,context,base,group=group)
                q=reconstructed[group];row=dict(**entry,baseline_reconstructed_Q=q,baseline_reconstruction_passed=_s16()._gate(q,base['weighted_rss']),zero_reproduction_passed=None)
                try:
                    if not row['baseline_reconstruction_passed']:raise ValueError('Reconstruction non reproduite. / Reconstruction not reproduced.')
                    row.update(_fit_cell(engine,context,base,entry['delta_pixels'],group))
                except Exception as exc:
                    row.update(result=None,diagnostic=None,status='interrupted',reason=type(exc).__name__+': '+str(exc),adapter_records=exc.records if isinstance(exc,_s21()._CellIncident) else []);rows.append(row);stream.write(json.dumps(row,allow_nan=False)+'\n');stream.flush();raise
                if zero_only:row.update(_zero_checks(row,base))
                rows.append(row);stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n');stream.flush()
                _h14()._check_parent(engine,application)
                if any(getattr(engine,k) is not v for k,v in objects.items()) or _h14()._snapshot(context)!=snapshot:raise ValueError('Parent ou contexte changé. / Parent or context changed.')
                if zero_only and not row['zero_reproduction_passed']:raise ValueError('Zéro non reproduit, baisse incluse. / Zero not reproduced, including decrease.')
                _validate_row(row,entry,plan,zero_only)
        result=dict(schema='gar-accepted-witness-'+stem+'-1',role=role,fixed_view_pins=view_pins,fixed_view_PRF_calls=0 if views is None else views['fixed_PRF_calls'],source_profile_before=before,source_profile_after=before,plan_sha256=expected_plan_sha.lower(),input_kind=plan['input_kind'],cells=rows,zero_gate_passed=True,zero_product_pins=zero_pins,
            counts=dict(cells=len(rows),native_pixel_decodes=decoded,native_pixel_decode_attempts=decode_attempts,residual_calls=sum(r['result']['residual_calls'] for r in rows),complete_diagnostics=sum(r['diagnostic']['complete'] for r in rows)),sources_unchanged=True,inputs_unchanged=True,effective_module_paths=_check_loaded_paths(),**_flags())
        _h14()._save_completed(out,stem+'.json',result,integrity)
        seal=dict(schema='gar-accepted-witness-'+stem+'-seal-1',role=role,fixed_view_pins=view_pins,plan_sha256=expected_plan_sha.lower(),product_sha256=_parent()._sha(out/(stem+'.json')))
        def seal_integrity():
            integrity()
            if _parent()._sha(out/(stem+'.json'))!=seal['product_sha256']:raise ValueError('Produit changé après écriture. / Product changed after writing.')
        _h14()._save_completed(out,stem+'-seal.json',seal,seal_integrity);return result
    except Exception as exc:
        if isinstance(exc,_ViewIncident):views=dict(fixed_PRF_calls=exc.calls,views=exc.views,complete=False)
        _h14()._invalidate_created(out,stem+'.json',result,exc);_h14()._invalidate_created(out,stem+'-seal.json',seal,exc)
        done={r['cell_id'] for r in rows}
        integrity_verified=False;integrity_error=None
        try:
            integrity();integrity_verified=decoded==1 and context is not None
        except Exception as error:integrity_error=type(error).__name__+': '+str(error)
        _h14()._write_failure(out,exc,source_profile=before,role=role,plan_sha256=expected_plan_sha.lower(),cells=rows,partial_fixed_views=None if views is None else views.get('views'),fixed_view_pins=view_pins,fixed_view_PRF_calls=0 if views is None else views['fixed_PRF_calls'],native_pixel_decodes=decoded,native_pixel_decode_attempts=decode_attempts,
            integrity_verified=integrity_verified,integrity_check_error=integrity_error,
            incident_before_complete_cell=not rows or any(r.get('result') is None for r in rows),
            unprocessed_cells=[dict(**e,reason='phase_interrupted') for e in entries if e['cell_id'] not in done],
            blocked_nonzero_cells=[dict(**e,reason='zero_gate_not_passed') for e in _entries(plan,False)] if zero_only else [])
        raise


def summarize(plan_path,*,expected_plan_sha,zero_path,profile_path=None,output,role):
    """FR : Garder aussi une frontière de blocage. EN: Retain a blocked boundary as well."""
    full_plan,path,before=_load_plan(plan_path,expected_plan_sha)
    if full_plan['input_kind']=='private_local_copy' and role=='reference':return _historical_reference(full_plan,path,expected_plan_sha,before,zero_path,profile_path,output)
    plan=_role_plan(full_plan,role);out=_parent()._new(output);pairs=[];pins=[];boundary=False;boundary_integrity_verified=None;boundary_incident=False
    directory=_parent()._safe_local(zero_path)
    if (directory/'failure.json').exists():
        failure,fp,fd=_pin(directory/'failure.json')
        if failure.get('role')!=role or failure.get('source_profile')!=before or failure.get('plan_sha256')!=expected_plan_sha.lower() or failure.get('exit_code')!=2:raise ValueError('Frontière non attribuable. / Boundary lacks provenance.')
        if type(failure.get('integrity_verified')) is not bool:raise ValueError('Intégrité de frontière non déclarée. / Undeclared boundary integrity.')
        boundary_integrity_verified=failure['integrity_verified']
        if type(failure.get('incident_before_complete_cell')) is not bool:raise ValueError('Incident non déclaré. / Undeclared incident.')
        boundary_incident=failure['incident_before_complete_cell']
        view_calls=failure.get('fixed_view_PRF_calls');decodes=failure.get('native_pixel_decodes');attempts=failure.get('native_pixel_decode_attempts')
        if (type(view_calls) is not int or not 0<=view_calls<=4 or role=='reference' and view_calls!=0
            or type(decodes) is not int or type(attempts) is not int or not 0<=decodes<=attempts<=1
            or boundary_integrity_verified and (decodes!=1 or attempts!=1)):
            raise ValueError('Compteurs de frontière incohérents. / Inconsistent boundary counters.')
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
    result=dict(schema='gar-accepted-witness-summary-1',role=role,data_origin='new_role_fit',count_scope='originating role phases; summarization performs no fit or decode',phase_directories=dict(zero=_relative(Path(zero_path)),profile=None if profile_path is None else _relative(Path(profile_path))),source_profile_before=before,source_profile_after=before,plan_sha256=expected_plan_sha.lower(),input_kind=plan['input_kind'],cells=pairs,
        execution_complete=not boundary,boundary_preserved=boundary,boundary_integrity_verified=boundary_integrity_verified,
        scientific_interpretation='unknown_integrity' if boundary and not boundary_integrity_verified else 'unknown_incident' if boundary_incident else 'conditional_recipe_only',
        counts=dict(requested_cells=50,recorded_states=len(pairs),new_nuisance_fits=sum(bool(r.get('adapter_records')) for r in pairs),new_real_fits=sum(bool(r.get('adapter_records')) for r in pairs) if plan['input_kind']=='private_local_copy' else 0,new_synthetic_fits=sum(bool(r.get('adapter_records')) for r in pairs) if plan['input_kind']=='synthetic' else 0,reused_reference_rows=0,new_native_pixel_decodes=failure.get('native_pixel_decodes',0) if boundary else 2,new_native_pixel_decode_attempts=failure.get('native_pixel_decode_attempts',0) if boundary else 2,fixed_view_PRF_calls=failure.get('fixed_view_PRF_calls',0) if boundary else zeros.get('fixed_view_PRF_calls',0)),sealed_phase_pins=pins,numerical_packages_imported_by_summarize=False,**_flags())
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

if __name__=='__main__':raise SystemExit(main())
