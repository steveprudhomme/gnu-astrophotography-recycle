# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Exécuter un protocole local avec une autorisation distincte et bornée.
EN: Execute a local protocol with separate bounded authorization.
S24 remains a preparation, not an authorization. This separate S27 scope binds one local copy and one protocol; no historical gate is replaced.
"""
import argparse
import copy
import hashlib
import importlib.metadata
import importlib.util
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import sys
import time
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(ROOT))).absolute()
CURRENT_VERSION='0.17.0a31'
ROLES=('reference','witness')
S24_PATH='examples/prepare_small_displacement_trial.py'
S24_SHA='df0a8d605b139ae2dd16d9dde016bb97807571622d359436d4ac7bb37f3e49d1'
S24_CRLF_SHA='946d26ed385bbedbf45fd964b1cb35730fe9b913e370ba98ced48b32aae9fd15'
S21_PATH='examples/profile_real_stellar_rho.py'
S21_SHA='6f4397ee9c16903f9f8bd842b46692b9a5d35ea1acd5f93e3260c8d3878897b8'
PRIMITIVE_PATH='examples/small_displacement_profile.py'
PRIMITIVE_SHA='b3f7e275c6b929a79dbb4f072e128cca613e605075a59650304e27255b53f6cf'
SHA=re.compile(r'[0-9a-fA-F]{64}\Z')
_READ_PINS={}
_MODULES={}

def _safe(path,*,json_only=True):
    """FR : Refuser liens et autres supports avant ouverture.
    EN: Refuse links and other drives before opening a path.
    """
    path=Path(path)
    if '..' in path.parts or (PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:'):
        raise ValueError('Chemin hors périmètre. / Path outside scope.')
    if not path.is_absolute():path=BASE/path
    path=Path(os.path.abspath(path))
    if PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:':
        raise ValueError('Copie locale C: requise. / Local C: copy required.')
    if not path.is_relative_to(BASE/'local') or json_only and path.suffix.lower()!='.json':raise ValueError('JSON local requis. / Local JSON required.')
    for part in reversed((path,*path.parents)):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Lien refusé. / Link refused.')
    return path

def _hash(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def _source_hash(path):
    """FR : Vérifier les parents avant de lire les octets du source.
    EN: Check parents before reading source bytes.
    """
    path=Path(path).absolute()
    for part in reversed((path,*path.parents)):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Source liée refusée. / Linked source refused.')
    return _hash(path)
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


def _module(name,relative,digest,alternate=None):
    """FR : Exécuter seulement les octets bruts dont l'empreinte est admise.
    EN: Execute only raw bytes with an admitted hash.
    LF comparison is proof only; normalized bytes are never executed or written.
    """
    path=ROOT/relative;actual=_source_hash(path);raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=actual:raise ValueError('Source changée pendant lecture. / Source changed while reading.')
    if actual!=digest and (actual!=alternate or hashlib.sha256(raw.replace(b'\r\n',b'\n')).hexdigest()!=digest):
        raise ValueError('Source épinglée différente. / Pinned source differs.')
    if name in _MODULES:
        module,old=_MODULES[name]
        if old!=actual:raise ValueError('Source chargée modifiée. / Loaded source changed.')
        return module
    spec=importlib.util.spec_from_file_location(name,path);module=importlib.util.module_from_spec(spec)
    exec(compile(raw,str(path),'exec'),module.__dict__);_MODULES[name]=(module,actual);return module


def _s24():return _module('_gar_real_small_trial_metadata',S24_PATH,S24_SHA,S24_CRLF_SHA)
def _s21():return _module('_gar_real_small_trial_primitives',S21_PATH,S21_SHA)
def _primitive():return _module('_gar_distinct_small_profile',PRIMITIVE_PATH,PRIMITIVE_SHA)
def _version_proof(raw,saved_sha):return _s21()._s15()._version_proof(raw,CURRENT_VERSION,'0.17.0a26',saved_sha)


def _scope(input_kind):
    if input_kind not in ('synthetic','private_local_copy'):raise ValueError('Type invalide. / Invalid kind.')
    return dict(fictional_execution_authorized=input_kind=='synthetic',real_execution_authorized=input_kind=='private_local_copy',S24_execution_authorized=False,
        historical_decisions_changed=False,new_covariance_computed=False,old_receipts_requalified=False,
        D10_gates_invoked=False,D10_gates_bypassed=False,physical_cause_inferred=False,global_nuisance_minimum_verified=False,
        instrumental_precision_qualified=False,best_cell_selected=False,warm_starts_used=False,USB_access_authorized=False,
        catalogue_access_authorized=False,locality_threshold_fitted=False,correlation_fitted=False)


def _load_authorization(path,digest,protocol,protocol_sha):
    """FR : Lier le mandat au protocole et à la copie, sans inspecter de FITS.
    EN: Bind the mandate to its protocol and copy without inspecting a FITS.
    """
    authorization,ap,ad=_load_verified(path,digest)
    keys={'schema','input_kind','protocol_sha256','frame','scope','execution_authorized','maximum_new_fits','maximum_native_decodes','protocol_execution_authorized'}
    frame=authorization.get('frame');declared=protocol.get('source_manifest',{}).get('frame',{})
    if (set(authorization)!=keys or authorization.get('schema')!='gar-real-small-displacement-authorization-1'
        or authorization.get('input_kind')!=protocol['input_kind'] or authorization.get('protocol_sha256')!=protocol_sha
        or authorization.get('scope')!='S27_fixed_400_cell_trial' or authorization.get('execution_authorized') is not True
        or authorization.get('protocol_execution_authorized') is not False or protocol.get('execution_authorized') is not False
        or type(authorization.get('maximum_new_fits')) is not int or authorization['maximum_new_fits']!=400
        or type(authorization.get('maximum_native_decodes')) is not int or authorization['maximum_native_decodes']!=16
        or not isinstance(frame,dict) or set(frame)!={'local_copy','sha256'}):
        raise ValueError('Mandat distinct absent ou différent. / Missing or different separate mandate.')
    name=frame.get('local_copy');sha=frame.get('sha256')
    if (not isinstance(name,str) or '\\' in name or PureWindowsPath(name).drive or Path(name).is_absolute()
        or '..' in Path(name).parts or not Path(name).parts or Path(name).parts[0]!='local' or Path(name).suffix.lower() not in ('.fit','.fits')
        or not isinstance(sha,str) or not SHA.fullmatch(sha) or name!=declared.get('local_copy') or sha!=declared.get('sha256')):
        raise ValueError('Copie autorisée différente. / Authorized copy differs.')
    return authorization,dict(path=ap.relative_to(BASE).as_posix(),sha256=ad)


def _load_protocol(path,digest,authorization_path,expected_authorization_sha):
    """FR : Vérifier le mandat avant toute image ou import numérique.
    EN: Verify the mandate before any image or numerical import.
    Only JSON is read before authorization is accepted.
    """
    path=_safe(path);raw=path.read_bytes()
    document=json.loads(raw,object_pairs_hook=_pairs,parse_constant=lambda value:_fail('Nombre JSON non fini. / Nonfinite JSON number.'))
    if not isinstance(document,dict) or document.get('input_kind') not in ('synthetic','private_local_copy'):
        raise ValueError('Type de protocole invalide. / Invalid protocol kind.')
    if not isinstance(digest,str) or not SHA.fullmatch(digest) or hashlib.sha256(raw).hexdigest()!=digest.lower():
        raise ValueError('Empreinte de protocole différente. / Protocol hash differs.')
    _READ_PINS.clear();_READ_PINS[str(path)]=digest.lower()
    authorization,authorization_pin=_load_authorization(authorization_path,expected_authorization_sha,document,digest.lower())
    s24=_s24();s24._READ_PINS.clear()
    if (document.get('schema')!='gar-small-displacement-protocol-1' or not _complete(document)
        or document.get('source_sha256')!=S24_SHA or document.get('S23_source_sha256')!=s24.S23_SOURCE_SHA):
        raise ValueError('Protocole S24 incomplet ou substitué. / Incomplete or substituted S24 protocol.')
    pins=document.get('input_JSON_pins')
    if not isinstance(pins,list):raise ValueError('Fermeture JSON requise. / JSON closure required.')
    candidates=[p for p in pins if isinstance(p,dict) and p.get('sha256')==document.get('input_analysis_sha256')]
    if len(candidates)!=1:raise ValueError('Analyse source ambiguë. / Ambiguous source analysis.')
    analysis,_,_=s24._load_verified(candidates[0]['path'],document['input_analysis_sha256'])
    if analysis.get('input_kind')!=document['input_kind']:raise ValueError('Type de filiation différent. / Lineage kind differs.')
    bundle=s24._validate_analysis(analysis)
    if (not _same(document.get('source_problem_context'),bundle['plan']['roles']) or not _same(document.get('source_manifest'),bundle['plan']['manifest'])
        or not _same(document.get('proposals'),s24._proposals(bundle['states'])) or not _same(document.get('factors'),list(s24.FACTORS))
        or document.get('counts')!=dict(proposals=400,zero=16,nonzero=384,unique_positions=292,repeated_positions=108)):
        raise ValueError('Propositions ou contextes substitués. / Substituted proposals or contexts.')
    declared={}
    for pin in pins:
        if not isinstance(pin,dict) or set(pin)!={'path','sha256'}:raise ValueError('Référence invalide. / Invalid reference.')
        p=_safe(pin['path'])
        if str(p) in declared:raise ValueError('Référence répétée. / Duplicate reference.')
        declared[str(p)]=pin['sha256']
    if declared!=s24._READ_PINS:raise ValueError('Fermeture JSON différente. / JSON closure differs.')
    _READ_PINS.update(declared)
    for key in ('new_fits','new_pixel_decodes','new_PRF_calls','new_gradient_calls'):
        if type(document.get(key)) is not int or document[key]!=0:raise ValueError('Compteur S24 différent. / S24 counter differs.')
    for key in ('execution_authorized','new_covariance_computed','historical_decisions_changed','locality_threshold_fitted','correlation_fitted','best_position_selected','physical_cause_inferred','instrumental_precision_qualified'):
        if document.get(key) is not False:raise ValueError('Portée S24 différente. / S24 scope differs.')
    expected_contract=dict(execution_authorized=False,separate_mandate_and_executor_required=True,maximum_new_fits=400,maximum_native_decodes=16,
        phases_per_level_and_role=['two_bilateral_zeros','48_nonzero_cells_after_both_pass'],zero_reference=1e-6,zero_equality_included=True,
        stop_on_increase_or_decrease_outside_reference=True,start_each_cell_from_original_historical_nuisance=True,
        residual='S16 unchanged',rho_adapter='S19 unchanged',solver='TRF/BVLS unchanged',parameters='historical tolerances, bounds and budgets unchanged',
        no_retuning_no_alternate_witness_no_scientific_retry=True)
    if not _same(document.get('future_contract'),expected_contract):raise ValueError('Contrat futur substitué. / Substituted future contract.')
    return document,path,dict(analysis=analysis,bundle=bundle,json_pins=copy.deepcopy(_READ_PINS),authorization=authorization,authorization_pin=authorization_pin)


def _current_profile(protocol,metadata):
    """FR : Vérifier le code actuel et expliquer seulement la version 26 vers 31.
    EN: Verify current code and explain only the version change from 26 to 31.
    No normalized byte is written or executed; historical gates are not called.
    """
    s21=_s21();s15=s21._s15();saved=metadata['analysis']['S22_source_profile'];parent=s21._parent()
    sources={name:_source_hash(ROOT/name) for name in s15.GAR_FILES}
    for name in s15.FUNCTIONAL_GAR:
        if sources[name]!=saved['gar_sources'].get(name):raise ValueError('Code fonctionnel différent. / Functional code differs.')
    for name,digest in s15.EXTRA_PINS.items():
        if sources[name]!=digest or sources[name]!=saved['gar_sources'].get(name):raise ValueError('Import fonctionnel différent. / Functional import differs.')
    version=_version_proof((ROOT/'src/gar/__init__.py').read_bytes(),saved['gar_sources']['src/gar/__init__.py'])
    pillow=s15._library('Pillow','13.0.0');s20=s21._s20()._profile()
    if pillow!=saved.get('pillow') or s20!=saved.get('s20_profile') or s15.S1_SHA!=saved.get('reader_sha256'):
        raise ValueError('Dépendances différentes. / Dependencies differ.')
    proof=_primitive()._numeric_body_proof()
    return dict(schema='gar-real-small-displacement-source-profile-1',tool_sha256=_source_hash(Path(__file__)),
        primitive_sha256=_source_hash(ROOT/PRIMITIVE_PATH),primitive_numerical_body_proof=proof,authorization_pin=copy.deepcopy(metadata['authorization_pin']),
        s24_raw_sha256=_source_hash(ROOT/S24_PATH),s24_canonical_sha256=S24_SHA,s24_EOL_comparison_proof_only=True,
        s21_sha256=_source_hash(ROOT/S21_PATH),S20_profile=s20,reader_sha256=s15.S1_SHA,gar_sources=sources,pillow=pillow,
        package_version=CURRENT_VERSION,version_metadata_proof=version,normalized_bytes_written=False,normalized_bytes_executed=False)


def _check_loaded_paths():return _s21()._check_loaded_paths()


def _role_plan(protocol,role):
    """FR : Vue interne pour une primitive ; aucun ancien plan applicatif fabriqué.
    EN: Internal primitive view; no historical application plan is fabricated.
    """
    if role not in ROLES:raise ValueError('Rôle inconnu. / Unknown role.')
    data=protocol['source_problem_context'][role]
    return dict(selection=copy.deepcopy(data['selection']),manifest=dict(protocol['source_manifest'],problems=copy.deepcopy(data['problems'])))


def _entries(protocol,level,role,zero_only):
    if type(level) is not int or level not in (1,2,3,4) or role not in ROLES or type(zero_only) is not bool:raise ValueError('Phase invalide. / Invalid phase.')
    result=[]
    for p in protocol['proposals']:
        if p['level_index']+1!=level or p['role']!=role or p['is_zero'] is not zero_only:continue
        group=0 if p['group_id']=='parity_00' else 1
        result.append(dict(cell_id=p['proposal_id'],proposal_id=p['proposal_id'],source_cell_id=p['source_cell_id'],level=level,role=role,
            problem_id=('A','B')[group],group_id=p['group_id'],group_index=group,delta_pixels=copy.deepcopy(p['delta_pixels']),factor=p['factor'],
            first_proposal_id=p['first_proposal_id'],repeated_position=p['repeated_position']))
    if len(result)!=(2 if zero_only else 48):raise ValueError('Phase incomplète. / Incomplete phase.')
    return result


def _phase_order():return [(level,role,stem) for level in (1,2,3,4) for role in ROLES for stem in ('zero','profile')]
def _phase_dir(runs,level,role,stem):return _safe(Path(runs)/('level-'+str(level))/role/stem,json_only=False)


def _phase_location(output,level,role,stem):
    out=_safe(output,json_only=False)
    if out.name!=stem or out.parent.name!=role or out.parent.parent.name!='level-'+str(level):
        raise ValueError('Dossier de phase différent. / Phase directory differs.')
    return out,out.parents[2]


def _counts(rows,decode_attempts,decoded,fits_attempted):
    known=sum(r['result'].get('residual_calls',0) for r in rows if isinstance(r.get('result'),dict))
    unknown=fits_attempted>sum(isinstance(r.get('result'),dict) for r in rows)
    return dict(cells=len(rows),native_pixel_decodes=decoded,native_pixel_decode_attempts=decode_attempts,new_fits_attempted=fits_attempted,
        residual_calls=None if unknown else known,known_residual_calls=known,interrupted_fit_residual_calls_unknown=unknown,
        retained_adapter_records=sum(len(r.get('adapter_records',[])) for r in rows),
        retained_jacobian_records=sum(len(record.get('jacobians',[])) for r in rows for record in r.get('adapter_records',[])),
        complete_diagnostics=sum(isinstance(r.get('diagnostic'),dict) and r['diagnostic'].get('complete') is True for r in rows))


def _validate_row(row,entry,protocol,zero_only):
    _s21()._validate_row(row,entry,_role_plan(protocol,entry['role']),zero_only)


def _zero_checks(row,baseline):return _s21()._zero_checks(row,baseline)


class _CellIncident(Exception):
    """FR : Garder les enregistrements partiels, sans les compléter.
    EN: Retain partial records without filling missing values.
    """
    def __init__(self,message,records):
        super().__init__(message);self.records=records


def _fit_cell(engine,context,baseline,delta,group,level):
    """FR : Employer la nouvelle primitive et l'adaptateur rho S19 exact.
    EN: Use the new primitive and the exact S19 rho adapter.
    The original S21 application and S16 domain are never called or changed.
    """
    primitive=_primitive();primitive.validate_offset(delta,level=level,group=group)
    s19=_s21()._s19();refs=[];records=[];proxy=SimpleNamespace(**engine.__dict__)
    proxy.least_squares=s19._adapter(engine.least_squares,mode='rho_absolute',retained=refs,records=records)
    try:
        result=primitive.fit_profile_cell(proxy,context,baseline,delta,group=group,level=level)
        if len(refs)>1 or len(records)>1:raise ValueError('Un TRF maximum. / At most one TRF.')
        initial=[math.log(baseline['shape']['sigma_x']),math.log(baseline['shape']['sigma_y']),float(baseline['shape']['rho'])]
        s19._validate_adapter_records(records,result,dict(original_result=dict(initial_nuisance=initial)),'rho_absolute')
        return dict(result=result,adapter_records=records,diagnostic=s19._extract_new_diagnostics(refs[0] if refs else None,result,baseline))
    except Exception as exc:
        # FR : Garder les traces même si leur validation finale échoue.
        # EN: Keep records even when their final validation fails.
        raise _CellIncident(type(exc).__name__+': '+str(exc),records) from exc


def _read_product(directory,stem,protocol,protocol_sha,level,role,before):
    directory=_safe(directory,json_only=False)
    if (directory/'failure.json').exists():raise ValueError('Phase échouée. / Failed phase.')
    seal,sp,sd=_load_verified(directory/(stem+'-seal.json'));product,pp,pd=_load_verified(directory/(stem+'.json'),seal.get('product_sha256'))
    for document,schema in ((product,'gar-real-small-displacement-'+stem+'-1'),(seal,'gar-real-small-displacement-'+stem+'-seal-1')):
        if (document.get('schema')!=schema or not _complete(document) or document.get('protocol_sha256')!=protocol_sha.lower()
            or type(document.get('level')) is not int or document['level']!=level or document.get('role')!=role or document.get('input_kind')!=protocol['input_kind'] or document.get('authorization_pin')!=before['authorization_pin']):
            raise ValueError('Produit de phase substitué. / Substituted phase product.')
    if (product.get('source_profile_before')!=before or product.get('source_profile_after')!=before or seal.get('source_profile')!=before
        or product.get('zero_gate_passed') is not True or product.get('sources_unchanged') is not True or product.get('inputs_unchanged') is not True
        or any(product.get(k) is not v for k,v in _scope(protocol['input_kind']).items()) or any(seal.get(k) is not v for k,v in _scope(protocol['input_kind']).items())):
        raise ValueError('Portée ou sources différentes. / Scope or sources differ.')
    entries=_entries(protocol,level,role,stem=='zero');rows=product.get('cells')
    if not isinstance(rows,list) or len(rows)!=len(entries):raise ValueError('Cellules manquantes. / Missing cells.')
    for row,entry in zip(rows,entries):_validate_row(row,entry,protocol,stem=='zero')
    if not _same(product.get('counts'),_counts(rows,1,1,len(rows))):raise ValueError('Compteurs incohérents. / Inconsistent counts.')
    if seal.get('zero_product_pins')!=product.get('zero_product_pins'):raise ValueError('Porte zéro substituée. / Substituted zero gate.')
    if stem=='zero' and product.get('zero_product_pins')!=[]:raise ValueError('Zéro avec parent substitué. / Zero with substituted parent.')
    return product,[dict(path=pp.relative_to(BASE).as_posix(),sha256=pd),dict(path=sp.relative_to(BASE).as_posix(),sha256=sd)]


def _check_order(runs,level,role,stem,protocol,protocol_sha,before):
    order=_phase_order();position=order.index((level,role,stem));all_pins=[];zero_pins=[]
    for index,(lev,which,name) in enumerate(order):
        path=_phase_dir(runs,lev,which,name)
        if index>=position:
            if path.exists():raise ValueError('Phase déjà créée ou hors ordre. / Existing or out-of-order phase.')
            continue
        product,pins=_read_product(path,name,protocol,protocol_sha,lev,which,before)
        if product.get('previous_phase_pins')!=all_pins:raise ValueError('Ordre historique différent. / Prior phase order differs.')
        all_pins+=pins
        if name=='profile':
            zp=_phase_dir(runs,lev,which,'zero');_,expected=_read_product(zp,'zero',protocol,protocol_sha,lev,which,before)
            if product.get('zero_product_pins')!=expected:raise ValueError('Autre porte zéro. / Different zero gate.')
        if (lev,which,name)==(level,role,'zero'):zero_pins=pins
    return all_pins,zero_pins


def _write(path,value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        if isinstance(value,dict):json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        else:stream.write(value)


def _invalidate(out,stem,result,exc):
    if result is not None and (out/(stem+'.json')).exists():
        result.update(complete=False,products_valid=False,exit_code=2,integrity_error=type(exc).__name__+': '+str(exc))
        with (out/(stem+'.json')).open('w',encoding='utf-8',newline='\n') as stream:json.dump(result,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')


def _save(out,stem,result,integrity,*,exit_code=0):
    integrity();result.update(complete=True,products_valid=True,exit_code=exit_code,completion_scope='through_final_integrity_check_only')
    _write(out/(stem+'.json'),result);integrity()


def _input_integrity(source,source_sha):
    if _source_hash(source)!=source_sha:raise ValueError('Exécuteur modifié. / Executor changed.')
    for path,digest in _READ_PINS.items():
        if _hash(_safe(path))!=digest:raise ValueError('Entrée modifiée. / Input changed.')

def _run(protocol_path,*,expected_protocol_sha,authorization_path,expected_authorization_sha,level,role,output,zero_path=None):
    """FR : Une phase autorisée, avec départs originaux et un seul décodage.
    EN: One authorized phase with original starts and a single decode.
    """
    protocol,path,metadata=_load_protocol(protocol_path,expected_protocol_sha,authorization_path,expected_authorization_sha);stem='zero' if zero_path is None else 'profile'
    entries=_entries(protocol,level,role,stem=='zero');before=_current_profile(protocol,metadata)
    out,runs=_phase_location(output,level,role,stem);previous_pins,zero_pins=_check_order(runs,level,role,stem,protocol,expected_protocol_sha,before)
    if stem=='profile' and _safe(zero_path,json_only=False)!=_phase_dir(runs,level,role,'zero'):
        raise ValueError('Chemin zéro différent. / Zero path differs.')
    out.mkdir(parents=True);source=Path(__file__).absolute();source_sha=_source_hash(source)
    rows=[];result=None;seal=None;decode_attempts=0;decoded=0;fits_attempted=0;context=None;image=None
    engine=None;application=None;objects=None;snapshot=None;image_sha=None;copy_path=None;fit_sha=None;paths={}
    plan=_role_plan(protocol,role);sel=plan['selection'];s21=_s21();s15=s21._s15();s16=s21._s16();h14=s21._h14()
    def integrity():
        _input_integrity(source,source_sha)
        if _current_profile(protocol,metadata)!=before:raise ValueError('Sources modifiées. / Sources changed.')
        if copy_path is not None and _hash(copy_path)!=fit_sha:raise ValueError('Copie sélectionnée modifiée. / Selected copy changed.')
        if engine is not None:
            _check_loaded_paths();h14._check_parent(engine,application)
            if any(getattr(engine,k) is not v for k,v in objects.items()):raise ValueError('Moteur modifié. / Engine changed.')
        if context is not None and (h14._snapshot(context)!=snapshot or hashlib.sha256(image.tobytes()).hexdigest()!=image_sha):
            raise ValueError('Contexte ou pixels modifiés. / Context or pixels changed.')
    try:
        # FR : Toutes les métadonnées et l'ordre sont contrôlés avant ce chargement.
        # EN: All metadata and phase order are checked before this import.
        reader=s15._load_s1();paths=_check_loaded_paths();engine=h14._engines();application=h14._parent_snapshot(engine)
        objects={k:getattr(engine,k) for k in ('least_squares','lsq_linear','np','prf')};started=time.monotonic();shape=sel['shape_native']
        s15._budget(reader,shape,started)
        # FR : Le chemin FITS n'est même pas inspecté avant la validation du mandat distinct.
        # EN: The FITS path is not even inspected before the separate mandate is checked.
        declared=Path(protocol['source_manifest']['frame']['local_copy'])
        copy_path=_safe(BASE/declared,json_only=False);fit_sha=protocol['source_manifest']['frame']['sha256']
        if copy_path.suffix.lower() not in ('.fit','.fits') or _hash(copy_path)!=fit_sha:raise ValueError('Copie sélectionnée différente. / Selected copy differs.')
        header=reader._read_header(copy_path)
        if header!=sel['reader_descriptor'] or header['dimensions']!=shape or header.get('synthetic') is not (protocol['input_kind']=='synthetic'):
            raise ValueError('Descripteur sélectionné différent. / Selected descriptor differs.')
        decode_attempts=1
        image,descriptor=reader._read_image(copy_path);decoded=1
        if descriptor!=header or list(image.shape)!=shape:raise ValueError('Décodage différent. / Decode differs.')
        context=s15._context(engine,image,sel['guide'],plan['manifest']['problems']);snapshot=h14._snapshot(context);image_sha=hashlib.sha256(image.tobytes()).hexdigest();reconstructed={}
        with (out/'progress.jsonl').open('x',encoding='utf-8',newline='\n') as stream:
            for entry in entries:
                s15._budget(reader,shape,started);group=entry['group_index'];base=sel['source_cases'][group]
                row=dict(entry,baseline_reconstructed_Q=None,baseline_reconstruction_passed=False,zero_reproduction_passed=None)
                try:
                    if group not in reconstructed:reconstructed[group]=s16._baseline_reconstruction(engine,context,base,group=group)
                    row['baseline_reconstructed_Q']=reconstructed[group];row['baseline_reconstruction_passed']=s16._gate(reconstructed[group],base['weighted_rss'])
                    if not row['baseline_reconstruction_passed']:raise ValueError('Q0 non reconstruit. / Q0 not reconstructed.')
                    fits_attempted+=1
                    row.update(_fit_cell(engine,context,base,entry['delta_pixels'],group,level))
                except Exception as exc:
                    records=getattr(exc,'records',[])
                    row.update(result=None,diagnostic=None,status='interrupted',reason=type(exc).__name__+': '+str(exc),adapter_records=copy.deepcopy(records))
                    rows.append(row);stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n');stream.flush();raise
                if stem=='zero':row.update(_zero_checks(row,base))
                rows.append(row);stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n');stream.flush()
                h14._check_parent(engine,application)
                if any(getattr(engine,k) is not v for k,v in objects.items()) or h14._snapshot(context)!=snapshot:
                    raise ValueError('Moteur ou contexte modifié. / Engine or context changed.')
                if stem=='zero' and row['zero_reproduction_passed'] is not True:
                    raise ValueError('Porte bilatérale refusée. / Bilateral gate refused.')
                _validate_row(row,entry,protocol,stem=='zero')
                if row['result']['status']!='computed':raise ValueError('Ajustement incomplet. / Incomplete fit.')
        result=dict(schema='gar-real-small-displacement-'+stem+'-1',input_kind=protocol['input_kind'],protocol_sha256=expected_protocol_sha.lower(),
            level=level,role=role,authorization_pin=copy.deepcopy(before['authorization_pin']),cells=rows,zero_gate_passed=True,zero_product_pins=zero_pins,previous_phase_pins=previous_pins,
            source_profile_before=before,source_profile_after=before,sources_unchanged=True,inputs_unchanged=True,effective_module_paths=paths,
            counts=_counts(rows,decode_attempts,decoded,fits_attempted),**_scope(protocol['input_kind']))
        _save(out,stem,result,integrity)
        seal=dict(schema='gar-real-small-displacement-'+stem+'-seal-1',input_kind=protocol['input_kind'],protocol_sha256=expected_protocol_sha.lower(),level=level,role=role,
            source_profile=before,authorization_pin=copy.deepcopy(before['authorization_pin']),zero_product_pins=zero_pins,product_sha256=_hash(out/(stem+'.json')),**_scope(protocol['input_kind']))
        def seal_integrity():
            integrity()
            if _hash(out/(stem+'.json'))!=seal['product_sha256']:raise ValueError('Produit modifié. / Product changed.')
        _save(out,stem+'-seal',seal,seal_integrity);return result
    except Exception as exc:
        _invalidate(out,stem,result,exc);_invalidate(out,stem+'-seal',seal,exc)
        verified=False;integrity_error=None
        try:integrity();verified=decoded==1 and context is not None
        except Exception as error:integrity_error=type(error).__name__+': '+str(error)
        failure=dict(schema='gar-real-small-displacement-failure-1',complete=False,products_valid=False,exit_code=2,input_kind=protocol['input_kind'],
            protocol_sha256=expected_protocol_sha.lower(),level=level,role=role,phase=stem,source_profile=before,authorization_pin=copy.deepcopy(before['authorization_pin']),
            cells=rows,counts=_counts(rows,decode_attempts,decoded,fits_attempted),integrity_verified=verified,integrity_check_error=integrity_error,
            reason=type(exc).__name__+': '+str(exc),previous_phase_pins=previous_pins,zero_product_pins=zero_pins,
            unprocessed_cells=[dict(e,reason='phase_interrupted') for e in entries[len(rows):]],**_scope(protocol['input_kind']))
        if not (out/'failure.json').exists():_write(out/'failure.json',failure)
        raise


def zero(protocol_path,*,expected_protocol_sha,authorization_path,expected_authorization_sha,level,role,output):
    return _run(protocol_path,expected_protocol_sha=expected_protocol_sha,authorization_path=authorization_path,expected_authorization_sha=expected_authorization_sha,level=level,role=role,output=output)


def profile(protocol_path,*,expected_protocol_sha,authorization_path,expected_authorization_sha,level,role,zero_path,output):
    return _run(protocol_path,expected_protocol_sha=expected_protocol_sha,authorization_path=authorization_path,expected_authorization_sha=expected_authorization_sha,level=level,role=role,zero_path=zero_path,output=output)


def _failure_rows(directory,stem,protocol,protocol_sha,level,role,before):
    failure,path,digest=_load_verified(directory/'failure.json')
    if (failure.get('schema')!='gar-real-small-displacement-failure-1' or failure.get('protocol_sha256')!=protocol_sha.lower()
        or failure.get('phase')!=stem or type(failure.get('level')) is not int or failure['level']!=level or failure.get('role')!=role or failure.get('input_kind')!=protocol['input_kind']
        or failure.get('complete') is not False or failure.get('products_valid') is not False or failure.get('exit_code')!=2
        or failure.get('source_profile')!=before or failure.get('authorization_pin')!=before['authorization_pin'] or any(failure.get(k) is not v for k,v in _scope(protocol['input_kind']).items())
        or not isinstance(failure.get('reason'),str) or not failure['reason']):raise ValueError('Frontière substituée. / Substituted boundary.')
    entries=_entries(protocol,level,role,stem=='zero');rows=failure.get('cells');pending=failure.get('unprocessed_cells')
    if not isinstance(rows,list) or len(rows)>len(entries) or not isinstance(pending,list) or len(rows)+len(pending)!=len(entries):
        raise ValueError('Frontière incomplète. / Incomplete boundary.')
    for row,entry in zip(rows,entries):
        if any(not _same(row.get(k),v) for k,v in entry.items()):raise ValueError('Cellule de frontière substituée. / Substituted boundary cell.')
        if isinstance(row.get('result'),dict):
            _validate_row(row,entry,protocol,False)
            if stem=='zero':
                checks=_zero_checks(row,_role_plan(protocol,role)['selection']['source_cases'][entry['group_index']])
                if any(not _same(row.get(k),v) for k,v in checks.items()):raise ValueError('Coût zéro incohérent. / Inconsistent zero cost.')
        elif row.get('status')!='interrupted' or not isinstance(row.get('reason'),str) or not row['reason'] or row.get('diagnostic') is not None or not isinstance(row.get('adapter_records'),list):
            raise ValueError('Incident incomplet. / Incomplete incident.')
    for row,entry in zip(pending,entries[len(rows):]):
        if any(not _same(row.get(k),v) for k,v in entry.items()) or row.get('reason')!='phase_interrupted':raise ValueError('État non traité substitué. / Substituted unprocessed state.')
    counts=failure.get('counts',{});attempts=counts.get('native_pixel_decode_attempts');decoded=counts.get('native_pixel_decodes');fits=counts.get('new_fits_attempted')
    if (type(attempts) is not int or attempts not in (0,1) or type(decoded) is not int or decoded not in (0,1) or decoded>attempts
        or type(fits) is not int or not 0<=fits<=len(rows) or rows and decoded!=1
        or not _same(counts,_counts(rows,attempts,decoded,fits))):raise ValueError('Compteurs de frontière incohérents. / Inconsistent boundary counts.')
    completed=sum(isinstance(r.get('result'),dict) for r in rows)
    if fits<completed or type(failure.get('integrity_verified')) is not bool or failure['integrity_verified'] and (decoded!=1 or failure.get('integrity_check_error') is not None):
        raise ValueError('Intégrité ou appels de frontière incohérents. / Inconsistent boundary integrity or calls.')
    return failure,[dict(path=path.relative_to(BASE).as_posix(),sha256=digest)]


def _report(result):
    lines=['# Essai limité à petits pas / Limited small-step trial','',
        'Le reçu distinct lie ce parcours à une seule copie. / The separate receipt binds this workflow to one copy.',
        'Le protocole S24 reste inchangé et sans autorisation. / The S24 protocol remains unchanged and without authorization.',
        'Type déclaré / Declared kind : '+result['input_kind'],
        'Les autres copies ne sont pas autorisées. / Other copies are not authorized.','',
        '| État / State | Nombre / Count |','|---|---:|']
    for state,count in result['counts']['states'].items():lines.append('| '+state+' | '+str(count)+' |')
    lines+=['',
        'Les répétitions restent identifiées ; elles ne sont pas indépendantes.',
        'Repetitions remain identified; they are not independent.',
        'Les absences gardent une raison ; elles ne deviennent pas des coûts nuls.',
        'Missing values retain a reason; they never become zero costs.',
        'Les départs, fonds, poids, centres, bornes et décisions historiques sont conservés.',
        'Historical starts, backgrounds, weights, centres, bounds and decisions are preserved.',
        'Aucun minimum global, domaine quadratique ou résultat instrumental n’est certifié.',
        'No global minimum, quadratic domain or instrumental result is certified.',
        'Cet essai ne crée aucun candidat astronomique. / This trial creates no astronomical candidate.']
    return '\n'.join(lines)+'\n'


def summarize(protocol_path,*,expected_protocol_sha,authorization_path,expected_authorization_sha,runs,output):
    """FR : Lire les reçus seulement et conserver les 400 états, même incomplets.
    EN: Read receipts only and retain all 400 states, including incomplete ones.
    No image reader, numerical engine or numerical package is loaded here.
    """
    protocol,path,metadata=_load_protocol(protocol_path,expected_protocol_sha,authorization_path,expected_authorization_sha);before=_current_profile(protocol,metadata)
    runs=_safe(runs,json_only=False);out=_safe(output,json_only=False)
    if out.exists() or out.is_relative_to(runs):raise ValueError('Dossier de synthèse neuf et séparé requis. / Fresh separate summary directory required.')
    source=Path(__file__).absolute();source_sha=_source_hash(source);ledger={};phase_pins=[];phase_counts=[];stopped=False;boundary=None;zero_products={};boundary_integrity=None
    for level,role,stem in _phase_order():
        directory=_phase_dir(runs,level,role,stem);entries=_entries(protocol,level,role,stem=='zero')
        if stopped:
            if directory.exists():raise ValueError('Phase après arrêt. / Phase after stop.')
            for entry in entries:ledger[entry['cell_id']]=dict(entry,execution_state='blocked',reason='prior_phase_not_completed',result=None,diagnostic=None,adapter_records=[])
            continue
        if not directory.exists():
            stopped=True;boundary='phase_not_started'
            for entry in entries:ledger[entry['cell_id']]=dict(entry,execution_state='unprocessed',reason='phase_not_started',result=None,diagnostic=None,adapter_records=[])
            continue
        if (directory/'failure.json').exists():
            failure,pins=_failure_rows(directory,stem,protocol,expected_protocol_sha,level,role,before)
            if failure.get('previous_phase_pins')!=phase_pins:raise ValueError('Ordre de frontière différent. / Boundary order differs.')
            phase_pins+=pins;phase_counts.append(failure['counts']);boundary_integrity=failure['integrity_verified']
            stopped=True;boundary='phase_failure';observed=failure['cells']
            for row in observed:
                result=row.get('result');computed=isinstance(result,dict) and result.get('status')=='computed'
                ledger[row['cell_id']]=dict(row,execution_state='computed' if computed else 'interrupted',reason=failure['reason'] if computed else row.get('reason') or failure['reason'])
            for row in failure['unprocessed_cells']:ledger[row['cell_id']]=dict(row,execution_state='unprocessed',result=None,diagnostic=None,adapter_records=[])
            if stem=='profile' and failure.get('zero_product_pins')!=zero_products.get((level,role)):
                raise ValueError('Frontière liée à un autre zéro. / Boundary linked to another zero.')
            continue
        product,pins=_read_product(directory,stem,protocol,expected_protocol_sha,level,role,before)
        if product.get('previous_phase_pins')!=phase_pins:raise ValueError('Ordre de reçu différent. / Receipt order differs.')
        phase_pins+=pins;phase_counts.append(product['counts'])
        if stem=='zero':zero_products[(level,role)]=pins
        elif product.get('zero_product_pins')!=zero_products.get((level,role)):raise ValueError('Profil lié à un autre zéro. / Profile linked to another zero.')
        for row in product['cells']:ledger[row['cell_id']]=dict(row,execution_state='computed',reason=None)
    rows=[]
    for proposal in protocol['proposals']:
        row=ledger[proposal['proposal_id']];base=_role_plan(protocol,proposal['role'])['selection']['source_cases'][0 if proposal['group_id']=='parity_00' else 1]
        result=row.get('result');q=None if not isinstance(result,dict) else result.get('Q_final')
        rows.append(dict(row,historical_Q0=base['weighted_rss'],observed_delta_Q=None if q is None else q-base['weighted_rss'],
            observed_relative_cost_change=None if q is None else (q-base['weighted_rss'])/max(1.,abs(base['weighted_rss']))))
    if len(rows)!=400 or len({r['cell_id'] for r in rows})!=400:raise ValueError('Quatre cents états requis. / Four hundred states required.')
    states={state:sum(r['execution_state']==state for r in rows) for state in ('computed','blocked','interrupted','unprocessed')}
    counts=dict(requested_cells=400,recorded_states=400,states=states,
        new_fits_attempted=sum(c['new_fits_attempted'] for c in phase_counts),native_pixel_decodes=sum(c['native_pixel_decodes'] for c in phase_counts),
        native_pixel_decode_attempts=sum(c['native_pixel_decode_attempts'] for c in phase_counts),
        residual_calls=None if any(c['interrupted_fit_residual_calls_unknown'] for c in phase_counts) else sum(c['known_residual_calls'] for c in phase_counts),
        known_residual_calls=sum(c['known_residual_calls'] for c in phase_counts),
        interrupted_fit_residual_calls_unknown=any(c['interrupted_fit_residual_calls_unknown'] for c in phase_counts),
        retained_adapter_records=sum(c['retained_adapter_records'] for c in phase_counts),retained_jacobian_records=sum(c['retained_jacobian_records'] for c in phase_counts),
        complete_diagnostics=sum(c['complete_diagnostics'] for c in phase_counts))
    if counts['new_fits_attempted']>400 or counts['native_pixel_decodes']>16 or counts['native_pixel_decode_attempts']>16:raise ValueError('Budget dépassé. / Budget exceeded.')
    result=dict(schema='gar-real-small-displacement-summary-1',input_kind=protocol['input_kind'],protocol_sha256=expected_protocol_sha.lower(),
        source_profile_before=before,source_profile_after=before,authorization_pin=copy.deepcopy(before['authorization_pin']),cells=rows,counts=counts,execution_complete=not stopped,
        boundary_reason=boundary,boundary_integrity_verified=boundary_integrity,
        scientific_interpretation='unknown_integrity' if boundary_integrity is False else 'not_executed' if boundary=='phase_not_started' else 'conditional_recipe_only',
        sealed_phase_pins=phase_pins,numerical_packages_imported_by_summarize=False,**_scope(protocol['input_kind']))
    out.mkdir(parents=True)
    def integrity():
        _input_integrity(source,source_sha)
        if _current_profile(protocol,metadata)!=before:raise ValueError('Source modifiée. / Source changed.')
    try:
        _save(out,'summary',result,integrity,exit_code=2 if stopped else 0);_write(out/'report.md',_report(result));integrity()
    except Exception as exc:
        _invalidate(out,'summary',result,exc)
        if not (out/'failure.json').exists():_write(out/'failure.json',dict(complete=False,products_valid=False,exit_code=2,reason=type(exc).__name__+': '+str(exc)))
        raise
    return result


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);commands=parser.add_subparsers(dest='command',required=True)
    for name in ('zero','profile','summarize'):
        child=commands.add_parser(name);child.add_argument('protocol',type=Path);child.add_argument('--expected-protocol-sha',required=True);child.add_argument('--authorization',type=Path,required=True);child.add_argument('--expected-authorization-sha',required=True);child.add_argument('--output',type=Path,required=True)
        if name=='summarize':child.add_argument('--runs',type=Path,required=True)
        else:
            child.add_argument('--level',type=int,choices=(1,2,3,4),required=True);child.add_argument('--role',choices=ROLES,required=True)
            if name=='profile':child.add_argument('--zero',type=Path,required=True)
    try:
        args=parser.parse_args(argv)
        if args.command=='summarize':result=summarize(args.protocol,expected_protocol_sha=args.expected_protocol_sha,authorization_path=args.authorization,expected_authorization_sha=args.expected_authorization_sha,runs=args.runs,output=args.output)
        elif args.command=='zero':result=zero(args.protocol,expected_protocol_sha=args.expected_protocol_sha,authorization_path=args.authorization,expected_authorization_sha=args.expected_authorization_sha,level=args.level,role=args.role,output=args.output)
        else:result=profile(args.protocol,expected_protocol_sha=args.expected_protocol_sha,authorization_path=args.authorization,expected_authorization_sha=args.expected_authorization_sha,level=args.level,role=args.role,zero_path=args.zero,output=args.output)
        return result['exit_code']
    except Exception as exc:
        print('Essai interrompu / Trial interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
