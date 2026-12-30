# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Retrouver les preuves originales et règles statiques, sans moteur.
EN: Recover original evidence and static rules without an engine.
Python snapshots are parsed as text and AST only, never imported or executed.
"""
import argparse
import ast
import copy
import hashlib
import json
import os
from pathlib import Path,PureWindowsPath
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(ROOT))).absolute()
SHA=re.compile(r'[0-9a-f]{64}\Z')
_PINS={}
ROLES=('reference','witness')


def _safe(path,suffix='.json'):
    path=Path(path)
    if path.suffix.lower() in ('.fit','.fits','.fts','.npy'):raise ValueError('Chemin d’image refusé. / Image path refused.')
    if '..' in path.parts or PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:':raise ValueError('Chemin hors périmètre. / Path outside scope.')
    if not path.is_absolute():path=BASE/path
    path=Path(os.path.abspath(path))
    if (PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:' or not path.is_relative_to(BASE/'local') or suffix is not None and path.suffix.lower()!=suffix):raise ValueError('Chemin local requis. / Local path required.')
    for part in reversed((path,*path.parents)):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Lien refusé. / Link refused.')
    return path


def _hash(path):
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def _pairs(items):
    result={}
    for key,value in items:
        if key in result:raise ValueError('Clé répétée. / Duplicate key.')
        result[key]=value
    return result


def _load(path,digest):
    path=_safe(path)
    if not isinstance(digest,str) or not SHA.fullmatch(digest):raise ValueError('SHA complet requis. / Complete SHA required.')
    # FR : Hacher en blocs évite de conserver aussi les octets du document.
    # EN: Block hashing avoids retaining the document bytes as well.
    actual=_hash(path)
    if actual!=digest or str(path) in _PINS and _PINS[str(path)]!=actual:raise ValueError('Empreinte différente. / Hash differs.')
    def checked_float(text):
        value=float(text)
        if value==float('inf') or value==float('-inf'):raise ValueError('Nombre non fini. / Nonfinite number.')
        return value
    # FR : Un document JSON reste entier en mémoire ; ce n’est pas un parseur en flux.
    # EN: One JSON document remains in memory; this is not a streaming parser.
    # FR : Le flux binaire garde la détection standard UTF-8, UTF-16 et UTF-32.
    # EN: A binary stream retains standard UTF-8, UTF-16 and UTF-32 detection.
    with path.open('rb') as stream:
        value=json.load(stream,object_pairs_hook=_pairs,parse_float=checked_float,parse_constant=lambda value:(_ for _ in ()).throw(ValueError('Nombre non fini. / Nonfinite number.')))
    if _hash(path)!=actual:raise ValueError('Preuve modifiée pendant lecture. / Evidence changed during reading.')
    if not isinstance(value,dict):raise ValueError('Objet JSON requis. / JSON object required.')
    _PINS[str(path)]=actual;return value,path,dict(path=path.relative_to(BASE).as_posix(),sha256=actual)


def _same(a,b):
    if type(a) is not type(b):return False
    if isinstance(a,dict):return a.keys()==b.keys() and all(_same(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(_same(x,y) for x,y in zip(a,b))
    return a==b


def _ptr(parent,token):return parent+'/'+str(token).replace('~','~0').replace('/','~1')
def _complete(d):return d.get('complete') is True and d.get('products_valid') is True and type(d.get('exit_code')) is int and d['exit_code']==0

def _execution(value,pin,pointer,scope):
    return dict(tier='execution_recorded',value=copy.deepcopy(value),source=dict(pin,pointer=pointer),scope=scope,reason='value_recorded_in_identified_original_case',scientific_validity_established=False)

def _missing(reason,sources,scope):return dict(tier='not_found_in_scope',value=None,sources=copy.deepcopy(sources),reason=reason,scope=scope,scientific_validity_established=False)


def _declared_sources(document):
    """FR : Lire uniquement les couples explicites de chemin Python et SHA.
    EN: Read only explicit Python-path and SHA pairs.
    No filename is inferred from an isolated hash.
    """
    found={}
    def admit(path,digest,pointer):
        if isinstance(path,str) and path.endswith('.py') and isinstance(digest,str) and SHA.fullmatch(digest):
            if '\\' in path or PureWindowsPath(path).drive or Path(path).is_absolute() or '..' in Path(path).parts:raise ValueError('Chemin source déclaré invalide. / Invalid declared source path.')
            found.setdefault((path,digest),[]).append(pointer)
    def walk(value,pointer):
        if isinstance(value,dict):
            if 'path' in value and 'sha256' in value:admit(value['path'],value['sha256'],pointer)
            for key,item in value.items():
                admit(key,item,_ptr(pointer,key));walk(item,_ptr(pointer,key))
        elif isinstance(value,list):
            for i,item in enumerate(value):walk(item,_ptr(pointer,i))
    # FR : La fermeture JSON peut porter ses cartes dans meta_snapshot.
    # EN: JSON closure maps can occur inside meta_snapshot as well.
    walk(document,'')
    return found


def _select_cases(report,manifest):
    """FR : Associer par identité exacte, jamais par proximité numérique.
    EN: Match exact identities, never numerical proximity.
    """
    epoch=manifest['frame']['epoch'];frames=report.get('frames');selected=[]
    if manifest['reference_label']==manifest['witness_label']:raise ValueError('Étiquettes de rôles confondues. / Role labels are not distinct.')
    if not isinstance(frames,list):raise ValueError('Liste des époques absente. / Missing frame list.')
    matching=[(i,f) for i,f in enumerate(frames) if isinstance(f,dict) and type(f.get('epoch')) is int and f['epoch']==epoch]
    if len(matching)>1:raise ValueError('Époque ambiguë. / Ambiguous epoch.')
    for role in ROLES:
        label=manifest[role+'_label']
        for group in ('parity_00','parity_01'):
            matches=[]
            for fi,frame in matching:
                profiles=frame.get('profiles',{});profile=profiles.get(label) if isinstance(profiles,dict) else None
                if not isinstance(profile,dict):continue
                # FR : La clé identifie la mesure ; profile_id décrit seulement la recette.
                # EN: The key identifies the measurement; profile_id describes only the recipe.
                if 'profile_id' in profile and (not isinstance(profile['profile_id'],str) or not profile['profile_id']):raise ValueError('Identifiant de recette invalide. / Invalid recipe identifier.')
                groups=profile.get('groups',[])
                if not isinstance(groups,list):raise ValueError('Groupes invalides. / Invalid groups.')
                group_rows=[(gi,g) for gi,g in enumerate(groups) if isinstance(g,dict) and g.get('group_id')==group]
                if len(group_rows)>1:raise ValueError('Groupe ambigu. / Ambiguous group.')
                for gi,g in group_rows:
                    cases=g.get('cases',[])
                    if not isinstance(cases,list):raise ValueError('Cas invalides. / Invalid cases.')
                    for ci,c in enumerate(cases):
                        if isinstance(c,dict) and c.get('case_id')=='primary':matches.append((c,'/frames/'+str(fi)+'/profiles/'+label.replace('~','~0').replace('/','~1')+'/groups/'+str(gi)+'/cases/'+str(ci)))
            if len(matches)>1:raise ValueError('Cas original ambigu. / Ambiguous original case.')
            selected.append(dict(role=role,label=label,epoch=epoch,group_id=group,case_id='primary',case=None if not matches else matches[0][0],pointer=None if not matches else matches[0][1]))
    return selected


def _case_evidence(case,pin,pointer):
    """FR : Distinguer décision du cas, diagnostic solveur et options enregistrées.
    EN: Separate case decisions, solver diagnostics and recorded options.
    Aliases are retained together; none is silently preferred.
    """
    categories={
        'decision_status':('status','accepted','refusal_reasons'),
        'solver_status':('nonlinear_status','optimizer_status','termination_status'),
        'solver_message':('nonlinear_message','optimizer_message','message','termination_message'),
        'solver_success':('nonlinear_success','success'),
        'solver_optimality':('nonlinear_optimality','optimality'),
        'recorded_options':('original_options','optimizer_options','solver_options','options'),
        'recorded_tolerances':('ftol','xtol','gtol'),
        'recorded_bounds':('bounds','nonlinear_bounds','linear_bounds'),
        'active_masks':('nonlinear_active_bounds','linear_active_bounds','active_mask'),
        'parameters':('centre_native_pixels','shape','coefficients','initial_nuisance','x'),
        'counts':('nonlinear_nfev','nfev','njev','residual_calls','full_parameter_count','degrees_of_freedom'),
        'uncertainty_records':('full_jacobian_rank','normalised_jacobian_condition','weighted_rss','weighted_rss_per_dof','conditional_covariance','formal_parameter_covariance','formal_centre_covariance_pixels2','centre_max_standard_error_pixels')}
    result={}
    for name,keys in categories.items():
        values=[]
        for key in keys:
            if key in case and case[key] is not None:values.append(_execution(case[key],pin,_ptr(pointer,key),'original_case_record_field:'+key))
        for container in ('optimizer_result','nonlinear_result','solver_result'):
            nested=case.get(container)
            if not isinstance(nested,dict):continue
            names={'solver_status':('status',),'solver_message':('message',),'solver_success':('success',),'solver_optimality':('optimality',),'parameters':('x',),'counts':('nfev','njev'),'active_masks':('active_mask',)}.get(name,())
            for key in names:
                if key in nested and nested[key] is not None:values.append(_execution(nested[key],pin,_ptr(_ptr(pointer,container),key),'explicit_original_solver_record_field'))
        if name in ('recorded_tolerances','recorded_bounds'):
            for container in categories['recorded_options']:
                options=case.get(container)
                if isinstance(options,dict):
                    for key in keys:
                        if key in options and options[key] is not None:values.append(_execution(options[key],pin,_ptr(_ptr(pointer,container),key),'explicit_original_recorded_option_not_code_default'))
        result[name]=values or [_missing('field_not_present_in_identified_original_case',[dict(pin,pointer=pointer)],'identified_original_case_only_not_all_archives')]
    return result


def _static_rules(raw,origin,snapshot_pin):
    """FR : Lire règles, constantes, défauts et appels par AST, sans exécution.
    EN: Read rules, constants, defaults and calls through AST without execution.
    Source text cannot prove that a runtime option was used.
    """
    text=raw.decode('utf-8-sig');tree=ast.parse(text);parents={child:parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    def scope(node):
        names=[];current=node
        while current in parents:
            current=parents[current]
            if isinstance(current,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):names.append(current.name)
        return '.'.join(reversed(names)) or 'module'
    def evidence(node,kind):return dict(tier='historical_code_rule',rule_kind=kind,text=ast.get_source_segment(text,node),source=dict(snapshot_pin,original_path=origin,line_start=node.lineno,line_end=node.end_lineno),scope=scope(node),reason='identified_historical_source_text_only_not_execution_proof',runtime_use_proven=False,scientific_validity_established=False)
    rules=[];relevant_functions=set()
    for node in ast.walk(tree):
        if isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value=='centre_uncertainty_exceeded':
            current=node
            while current in parents and not isinstance(current,ast.If):current=parents[current]
            if isinstance(current,ast.If):rules.append(evidence(current,'centre_uncertainty_exceeded_condition'));relevant_functions.add(scope(current))
            else:rules.append(evidence(node,'centre_uncertainty_exceeded_literal_without_condition'))
    # FR : Conserver tous les appels solveur explicites, sans en évaluer les arguments.
    # EN: Retain every explicit solver call without evaluating its arguments.
    solver_calls=[];defaults=[];assignments=[];conditions=[];rule_calls=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Call) and ((isinstance(node.func,ast.Name) and node.func.id in ('least_squares','lsq_linear')) or isinstance(node.func,ast.Attribute) and node.func.attr in ('least_squares','lsq_linear')):
            solver_calls.append(evidence(node,'explicit_solver_call_arguments'));relevant_functions.add(scope(node))
    for node in ast.walk(tree):
        if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
            qualified=(scope(node)+'.' if scope(node)!='module' else '')+node.name
            if qualified in relevant_functions:
                end=max(node.lineno,node.body[0].lineno-1) if node.body else node.lineno
                defaults.append(dict(tier='historical_code_rule',function=qualified,arguments=ast.unparse(node.args),source=dict(snapshot_pin,original_path=origin,line_start=node.lineno,line_end=end),scope='static_signature_only',reason='defaults_do_not_prove_runtime_values',runtime_use_proven=False,scientific_validity_established=False))
        if isinstance(node,(ast.Assign,ast.AnnAssign)) and (scope(node)=='module' or scope(node) in relevant_functions):assignments.append(evidence(node,'recorded_static_assignment_or_constant'))
        if isinstance(node,ast.If) and scope(node) in relevant_functions:conditions.append(evidence(node,'associated_static_condition'))
    names={name.rsplit('.',1)[-1] for name in relevant_functions}
    for node in ast.walk(tree):
        if isinstance(node,ast.Call):
            name=node.func.id if isinstance(node.func,ast.Name) else node.func.attr if isinstance(node.func,ast.Attribute) else None
            if name in names:
                call=evidence(node,'explicit_rule_function_call_arguments')
                call.update(static_name_match_only=True,call_target_binding_proven=False)
                rule_calls.append(call)
    return dict(centre_uncertainty_rules=rules,explicit_solver_calls=solver_calls,explicit_rule_calls=rule_calls,function_defaults=defaults,assignments=assignments,associated_conditions=conditions)


def _links(value,pointer=''):
    if isinstance(value,dict):
        if isinstance(value.get('path'),str) and value['path'].endswith('.json') and 'sha256' in value:
            if not isinstance(value['sha256'],str) or not SHA.fullmatch(value['sha256']):raise ValueError('SHA de lien invalide. / Invalid link SHA.')
            yield value['path'],value['sha256'],pointer
        for k,v in value.items():yield from _links(v,_ptr(pointer,k))
    elif isinstance(value,list):
        for i,v in enumerate(value):yield from _links(v,_ptr(pointer,i))


def _report(result):
    return '\n'.join(['# Preuves originales retrouvées / Recovered original evidence','',
        'Type déclaré / Declared kind : '+result['input_kind'],
        'Exercice synthétique, sans preuve d’exécution historique réelle. / Synthetic exercise without real historical-execution proof.' if result['input_kind']=='synthetic' else 'Copies privées existantes uniquement. / Existing private copies only.',
        'Quatre références sont suivies par identités exactes. / Four references are traced by exact identities.',
        'execution_recorded : valeur conservée dans le rapport original identifié.',
        'execution_recorded: value retained in the identified original report.',
        'historical_code_rule : texte ou AST d’une source historique identifiée.',
        'historical_code_rule: text or AST from an identified historical source.',
        'not_found_in_scope : non retrouvé dans les fichiers explicitement examinés.',
        'not_found_in_scope: not found in the explicitly examined files.','',
        'Un défaut ou argument d’appel dans le code ne prouve pas la valeur utilisée à l’exécution.',
        'A default or call argument in code does not prove the runtime value.',
        'Aucun seuil n’est reconstruit depuis les quatre références.',
        'No threshold is reconstructed from the four references.',
        'La décision du cas n’est pas un statut d’arrêt du solveur.',
        'A case decision is not a solver termination status.',
        'Les diagnostics de nuisances à centre fixé ne remplacent pas le fit original complet.',
        'Fixed-centre nuisance diagnostics do not replace the original full fit.',
        'Une lacune concerne le périmètre examiné, pas toutes les archives.',
        'A gap concerns the examined scope, not all archives.',
        'Aucun fit, gradient, covariance, seuil, modèle ou matrice recalculé.',
        'No fit, gradient, covariance, threshold, model or matrix recomputed.',
        'Aucun succès ou règle statique ne valide une covariance ou stationnarité.',
        'No success or static rule validates covariance or stationarity.'])+'\n'


def _write(path,value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        if isinstance(value,dict):json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        else:stream.write(value)


def analyze(protocol_path,*,expected_protocol_sha,source_index_path,expected_source_index_sha,output):
    """FR : Relier les copies déclarées, sans parcourir une archive ou lancer Git.
    EN: Link declared copies without traversing an archive or running Git.
    """
    _PINS.clear();source=Path(__file__).absolute();source_sha=_hash(source)
    protocol,pp,protocol_pin=_load(protocol_path,expected_protocol_sha);index,_,index_pin=_load(source_index_path,expected_source_index_sha)
    if protocol.get('schema')!='gar-small-displacement-protocol-1' or not _complete(protocol) or protocol.get('input_kind') not in ('synthetic','private_local_copy') or protocol.get('execution_authorized') is not False:raise ValueError('Protocole S24 invalide. / Invalid S24 protocol.')
    manifest=protocol.get('source_manifest',{});history=manifest.get('history')
    if not isinstance(history,dict) or set(history)!={'path','sha256'} or index.get('schema')!='gar-original-fit-source-index-1' or index.get('history')!=history:raise ValueError('Index ou historique substitué. / Substituted index or history.')
    report,hp,history_pin=_load(history['path'],history['sha256'])
    expected_schema={'synthetic':'gar-accepted-witness-synthetic-receipt-1','private_local_copy':'gar-stellar-parity-fits-measurement-1'}[protocol['input_kind']]
    if report.get('schema')!=expected_schema or not _complete(report) or report.get('input_kind')!=protocol['input_kind']:raise ValueError('Rapport original invalide. / Invalid original report.')
    if type(manifest.get('frame',{}).get('epoch')) is not int or any(not isinstance(manifest.get(role+'_label'),str) for role in ROLES):raise ValueError('Identités invalides. / Invalid identities.')
    selected=_select_cases(report,manifest);references=[]
    for match in selected:
        group=0 if match['group_id']=='parity_00' else 1;baseline=protocol['source_problem_context'][match['role']]['selection']['source_cases'][group]
        if match['case'] is None:evidence=_missing('matching_original_case_not_found',[history_pin],'declared_history_frames_only');verified=False
        else:
            if any(k not in match['case'] or not _same(v,match['case'][k]) for k,v in baseline.items()):raise ValueError('Extrait original incohérent. / Inconsistent original extract.')
            evidence=_case_evidence(match['case'],history_pin,match['pointer']);verified=True
        references.append(dict(identity={k:match[k] for k in ('role','label','epoch','group_id','case_id')},original_case_source=None if match['pointer'] is None else dict(history_pin,pointer=match['pointer']),extract_matches_original=verified,evidence=evidence))
    # FR : Les seuls liens JSON explicites sont suivis ; aucun chemin FITS inspecté.
    # EN: Follow only explicit JSON links; no FITS path is inspected.
    visited={(str(hp),history_pin['sha256']),(str(pp),protocol_pin['sha256'])};linked=[];declared=_declared_sources(report)
    declaration_sources={k:[dict(history_pin,pointer=pointer) for pointer in values] for k,values in declared.items()}
    for k,values in _declared_sources(protocol).items():
        declared.setdefault(k,[]).extend(values);declaration_sources.setdefault(k,[]).extend(dict(protocol_pin,pointer=pointer) for pointer in values)
    # FR : La pile conserve seulement les liens, jamais les corps JSON enfants.
    # EN: The stack retains links only, never child JSON bodies.
    # FR : Valider les liens dès extraction peut signaler une erreur plus tôt.
    # EN: Validating links at extraction can report an invalid link earlier.
    queue=[list(_links(protocol)),list(_links(report))];input_kind=protocol['input_kind']
    # FR : Les preuves copiées sont autonomes ; libérer aussi la dernière variable de boucle.
    # EN: Copied evidence is independent; release the last loop variable as well.
    del match,baseline,evidence,selected,report,protocol,manifest,history
    while queue:
        document_links=queue.pop()
        for path,digest,pointer in document_links:
            lexical=Path(path)
            if lexical.is_absolute() or PureWindowsPath(path).drive or '..' in lexical.parts or not lexical.parts or lexical.parts[0]!='local':
                linked.append(_missing('explicit_link_outside_local_JSON_scope',[dict(path=path,sha256=digest)],'explicit_link_not_opened'));continue
            target=_safe(path);key=(str(target),digest)
            if key in visited:continue
            try:child,cp,cpin=_load(path,digest)
            except FileNotFoundError:
                visited.add(key);linked.append(_missing('declared_JSON_file_not_found',[dict(path=path,sha256=digest)],'explicit_local_JSON_link_only'));continue
            visited.add(key);queue.append(list(_links(child)));linked.append(dict(tier='execution_recorded',source=cpin,scope='explicit_JSON_link_only_not_original_optimizer_proof',reason='declared_JSON_link_verified',scientific_validity_established=False))
            for k,values in _declared_sources(child).items():
                declared.setdefault(k,[]).extend(values);declaration_sources.setdefault(k,[]).extend(dict(cpin,pointer=p) for p in values)
            del child
    entries=index.get('sources');rules=[];source_records=[];seen=set()
    if not isinstance(entries,list):raise ValueError('Sources indexées absentes. / Missing indexed sources.')
    for entry in entries:
        if not isinstance(entry,dict) or set(entry)!={'original_path','sha256','snapshot_path','status','reason'}:raise ValueError('Entrée source invalide. / Invalid source entry.')
        key=(entry['original_path'],entry['sha256'])
        if key not in declared or key in seen:raise ValueError('Source non déclarée ou ambiguë. / Undeclared or ambiguous source.')
        seen.add(key)
        if entry['status']=='not_found_in_scope':
            if entry['snapshot_path'] is not None or not isinstance(entry['reason'],str) or not entry['reason']:raise ValueError('Absence source inexpliquée. / Unexplained missing source.')
            source_records.append(_missing(entry['reason'],[dict(path=key[0],sha256=key[1])],'only_indexed_historical_source_scope'));continue
        if entry['status']!='available' or not isinstance(entry['snapshot_path'],str):raise ValueError('Statut source invalide. / Invalid source status.')
        snapshot=_safe(entry['snapshot_path'],'.py');raw=snapshot.read_bytes();digest=hashlib.sha256(raw).hexdigest()
        if digest!=entry['sha256']:raise ValueError('Instantané source différent. / Source snapshot differs.')
        _PINS[str(snapshot)]=digest;pin=dict(path=snapshot.relative_to(BASE).as_posix(),sha256=digest)
        rules.append(dict(original_path=key[0],declared_sha256=key[1],declaration_pointers=declared[key],declaration_sources=declaration_sources[key],findings=_static_rules(raw,key[0],pin)))
        source_records.append(dict(tier='historical_code_rule',source=dict(pin,original_path=key[0]),scope='identified_snapshot_text_only',reason='exact_declared_historical_SHA_verified',runtime_use_proven=False,scientific_validity_established=False))
    for key in declared.keys()-seen:source_records.append(_missing('declared_source_not_in_explicit_snapshot_index',[dict(path=key[0],sha256=key[1])],'indexed_sources_only_no_current_source_substitution'))
    result=dict(schema='gar-original-fit-evidence-recovery-v4-1',input_kind=input_kind,source_sha256=source_sha,input_protocol_sha256=protocol_pin['sha256'],input_source_index_sha256=index_pin['sha256'],history_pin=history_pin,
        counts=dict(references=4,matched_cases=sum(r['extract_matches_original'] for r in references),source_entries=len(entries),available_source_snapshots=len(rules)),references=references,source_records=source_records,historical_rules=rules,explicit_JSON_links=linked,
        input_pins=[dict(path=Path(p).relative_to(BASE).as_posix(),sha256=d) for p,d in _PINS.items()],new_fits=0,new_pixel_decodes=0,new_models=0,new_gradients=0,new_covariances=0,
        thresholds_reconstructed=False,old_modules_executed=False,subprocesses_launched=False,historical_decisions_changed=False,stationarity_established=False,covariance_validated=False,physical_cause_inferred=False)
    out=_safe(output,None)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True)
    def integrity():
        if _hash(source)!=source_sha:raise ValueError('Lecteur modifié. / Reader changed.')
        for path,digest in _PINS.items():
            p=_safe(path,Path(path).suffix)
            if _hash(p)!=digest:raise ValueError('Preuve modifiée. / Evidence changed.')
    try:
        integrity();result.update(complete=True,products_valid=True,exit_code=0,completion_scope='through_final_integrity_check_only')
        _write(out/'recovery.json',result);integrity();_write(out/'report.md',_report(result));integrity()
    except Exception as exc:
        result.update(complete=False,products_valid=False,exit_code=2,error=type(exc).__name__+': '+str(exc))
        if (out/'recovery.json').exists():
            with (out/'recovery.json').open('w',encoding='utf-8') as stream:json.dump(result,stream,ensure_ascii=False,indent=2,allow_nan=False)
        if not (out/'failure.json').exists():_write(out/'failure.json',dict(complete=False,products_valid=False,exit_code=2,error=type(exc).__name__+': '+str(exc)))
        raise
    return result


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=('analyze',));p.add_argument('protocol',type=Path);p.add_argument('--expected-protocol-sha',required=True);p.add_argument('--source-index',type=Path,required=True);p.add_argument('--expected-source-index-sha',required=True);p.add_argument('--output',type=Path,required=True)
    try:
        a=p.parse_args(argv);analyze(a.protocol,expected_protocol_sha=a.expected_protocol_sha,source_index_path=a.source_index,expected_source_index_sha=a.expected_source_index_sha,output=a.output);return 0
    except Exception as exc:
        print('Recherche interrompue / Recovery interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
