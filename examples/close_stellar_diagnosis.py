# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Clore la cohérence comptable de quatre résultats déjà enregistrés.
EN: Close the accounting consistency of four previously recorded results.
No fit, Jacobian, inverse or covariance is computed; historical Python is text only.
"""
import argparse
import ast
import hashlib
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(ROOT))).absolute()
SHA=re.compile(r'[0-9a-f]{64}\Z')
REL_TOL=1e-10
ABS_TOL=1e-12
FIT_SHA='7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4'
PRF_SHA='10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a'
ORDER=('x_0','y_0','log_sigma_x','log_sigma_y','rho')


def _safe(path,suffix=None):
    """FR : Autoriser C:/local sans lien. EN: Permit C:/local without links."""
    path=Path(path)
    if path.suffix.lower() in ('.fit','.fits','.fts','.npy'):raise ValueError('Image refusée. / Image refused.')
    if '..' in path.parts or PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:':raise ValueError('Chemin refusé. / Path refused.')
    if not path.is_absolute():path=BASE/path
    path=Path(os.path.abspath(path))
    if not path.is_relative_to(BASE/'local') or suffix is not None and path.suffix!=suffix:raise ValueError('Chemin local requis. / Local path required.')
    for part in (path,*path.parents):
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


def _number(value):return type(value) in (int,float) and math.isfinite(value)


def _load(pin,pins):
    if not isinstance(pin,dict) or set(pin)!={'path','sha256'} or not isinstance(pin['sha256'],str) or not SHA.fullmatch(pin['sha256']):raise ValueError('Épingle invalide. / Invalid pin.')
    path=_safe(pin['path'],'.json');actual=_hash(path)
    if actual!=pin['sha256'] or str(path) in pins and pins[str(path)]!=actual:raise ValueError('Empreinte différente. / Hash differs.')
    def floating(text):
        value=float(text)
        if not math.isfinite(value):raise ValueError('Nombre non fini. / Nonfinite number.')
        return value
    with path.open('rb') as stream:body=json.load(stream,object_pairs_hook=_pairs,parse_float=floating,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nombre non fini. / Nonfinite number.')))
    if _hash(path)!=actual or not isinstance(body,dict):raise ValueError('Document modifié ou invalide. / Changed or invalid document.')
    pins[str(path)]=actual
    return body


def _pointer(document,pointer):
    value=document
    for token in pointer.split('/')[1:]:
        token=token.replace('~1','/').replace('~0','~')
        value=value[int(token)] if isinstance(value,list) else value[token]
    return value


def _same(a,b):
    if type(a) is not type(b):return False
    if isinstance(a,dict):return a.keys()==b.keys() and all(_same(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(_same(x,y) for x,y in zip(a,b))
    return a==b


def _static_sources(plan,pins):
    """FR : Vérifier ordre et règle par AST, sans import. EN: Check order/rule with AST, without import."""
    texts={};trees={};proof=[]
    for name in ('historical_fit_source','historical_prf_source'):
        pin=plan[name]
        if not isinstance(pin,dict) or set(pin)!={'path','sha256'} or not isinstance(pin['sha256'],str) or not SHA.fullmatch(pin['sha256']):raise ValueError('Source invalide. / Invalid source.')
        path=_safe(pin['path'],'.py');raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Source modifiée. / Source changed.')
        pins[str(path)]=pin['sha256'];texts[name]=raw.decode('utf-8-sig');trees[name]=ast.parse(texts[name])
    if plan['input_kind']=='private_local_copy' and (plan['historical_fit_source']['sha256']!=FIT_SHA or plan['historical_prf_source']['sha256']!=PRF_SHA):raise ValueError('Source historique substituée. / Substituted historical source.')
    assignments=[n for n in trees['historical_prf_source'].body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='DERIVATIVE_PARAMETERS' for t in n.targets)]
    if len(assignments)!=1 or ast.literal_eval(assignments[0].value)!=ORDER:raise ValueError('Ordre de paramètres différent. / Different parameter order.')
    rules=[]
    for node in ast.walk(trees['historical_fit_source']):
        if isinstance(node,ast.If) and isinstance(node.test,ast.Compare):
            t=node.test
            if isinstance(t.left,ast.Name) and t.left.id=='error' and len(t.ops)==1 and isinstance(t.ops[0],ast.Gt) and len(t.comparators)==1 and isinstance(t.comparators[0],ast.Constant) and t.comparators[0].value==.5:
                if any(isinstance(n,ast.Constant) and n.value=='centre_uncertainty_exceeded' for item in node.body for n in ast.walk(item)):rules.append(node)
    if len(rules)!=1:raise ValueError('Règle historique ambiguë ou absente. / Historical rule missing or ambiguous.')
    for name,node in [('historical_prf_source',assignments[0]),('historical_fit_source',rules[0])]:
        proof.append(dict(tier='historical_code_rule',source=dict(plan[name],line_start=node.lineno,line_end=node.end_lineno),text=ast.get_source_segment(texts[name],node),runtime_use_proven=False))
    for node in trees['historical_fit_source'].body:
        if isinstance(node,ast.FunctionDef) and node.name=='_full_covariance':proof.append(dict(tier='historical_code_rule',source=dict(plan['historical_fit_source'],line_start=node.lineno,line_end=node.end_lineno),text=ast.get_source_segment(texts['historical_fit_source'],node),runtime_use_proven=False))
    return proof


def _case_check(case):
    """FR : Lire le bloc enregistré ; retrouver seulement un scalaire.
    EN: Read the recorded block; recover only a scalar, never a covariance.
    eigvalsh historically uses the lower triangle; no symmetrization is applied.
    """
    full=case.get('formal_parameter_covariance');centre=case.get('formal_centre_covariance_pixels2');recorded=case.get('centre_max_standard_error_pixels')
    def matrix(value,n):return isinstance(value,list) and len(value)==n and all(isinstance(row,list) and len(row)==n and all(_number(x) for x in row) for row in value)
    full_ok=matrix(full,9);centre_ok=matrix(centre,2)
    close=lambda a,b:math.isclose(a,b,rel_tol=REL_TOL,abs_tol=ABS_TOL)
    checks=dict(full_matrix_9_by_9_finite=full_ok,centre_matrix_2_by_2_finite=centre_ok,
        full_matrix_symmetric=full_ok and all(close(full[i][j],full[j][i]) for i in range(9) for j in range(i)),
        centre_matrix_symmetric=centre_ok and close(centre[0][1],centre[1][0]),
        centre_block_exact=full_ok and centre_ok and all(_same(centre[i][j],full[i][j]) for i in range(2) for j in range(2)),
        recorded_error_finite_nonnegative=_number(recorded) and recorded>=0)
    calculated=None
    if centre_ok:
        a,b,d=centre[0][0],centre[1][0],centre[1][1]
        largest=(a+d+math.hypot(a-d,2*b))/2
        if math.isfinite(largest) and largest>0:calculated=math.sqrt(largest)
    checks['error_matches_lower_triangle']=calculated is not None and checks['recorded_error_finite_nonnegative'] and close(calculated,recorded)
    reasons=case.get('refusal_reasons');checks['refusal_reason_matches_recorded_error']=isinstance(reasons,list) and checks['recorded_error_finite_nonnegative'] and (('centre_uncertainty_exceeded' in reasons)==(recorded>.5))
    return dict(coherent=all(checks.values()),checks=checks,failed_checks=[k for k,v in checks.items() if not v],
        recorded_status=case.get('status'),recorded_accepted=case.get('accepted'),recorded_refusal_reasons=reasons,
        recorded_error_pixels=recorded,derived_scalar_error_pixels=calculated,scientific_validity_established=False,covariance_recomputed=False)


def _write(path,value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        if isinstance(value,dict):json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        else:stream.write(value)


def analyze(plan_path,*,expected_plan_sha,output):
    pins={};plan=_load(dict(path=str(plan_path),sha256=expected_plan_sha),pins)
    if plan.get('schema')!='gar-stellar-diagnosis-closure-plan-1' or plan.get('input_kind') not in ('synthetic','private_local_copy'):raise ValueError('Plan de clôture invalide. / Invalid closure plan.')
    static=_static_sources(plan,pins);recovery=_load(plan['recovery'],pins)
    if recovery.get('schema')!='gar-original-fit-evidence-recovery-v4-1' or not recovery.get('complete') or not recovery.get('products_valid') or recovery.get('exit_code')!=0 or recovery.get('input_kind')!=plan['input_kind'] or recovery.get('history_pin')!=plan['original_report']:raise ValueError('Preuve S35 invalide. / Invalid S35 evidence.')
    refs=recovery.get('references')
    if not isinstance(refs,list) or len(refs)!=4:raise ValueError('Quatre références requises. / Four references required.')
    original=_load(plan['original_report'],pins);results=[];identities=set();labels={};epochs=set()
    expected_schema='gar-accepted-witness-synthetic-receipt-1' if plan['input_kind']=='synthetic' else 'gar-stellar-parity-fits-measurement-1'
    if original.get('schema')!=expected_schema or original.get('input_kind')!=plan['input_kind'] or original.get('complete') is not True or original.get('products_valid') is not True or type(original.get('exit_code')) is not int or original['exit_code']!=0:raise ValueError('Rapport original invalide. / Invalid original report.')
    if plan['input_kind']=='synthetic' and original.get('no_fake_historical_receipt') is not True:raise ValueError('Reçu fictif non identifié. / Unmarked fictional receipt.')
    for ref in refs:
        identity=ref['identity'];role=identity['role'];group=identity['group_id'];key=(role,group)
        if role not in ('reference','witness') or group not in ('parity_00','parity_01') or key in identities or identity['case_id']!='primary' or type(identity.get('epoch')) is not int or not isinstance(identity.get('label'),str) or ref.get('extract_matches_original') is not True:raise ValueError('Identité ambiguë. / Ambiguous identity.')
        identities.add(key);epochs.add(identity['epoch'])
        if role in labels and labels[role]!=identity['label']:raise ValueError('Étiquette incohérente. / Inconsistent label.')
        labels[role]=identity['label'];pin=ref['original_case_source']
        if {k:pin[k] for k in ('path','sha256')}!=plan['original_report']:raise ValueError('Rapport substitué. / Substituted report.')
        frames=[(i,f) for i,f in enumerate(original['frames']) if type(f.get('epoch')) is int and f['epoch']==identity['epoch']]
        if len(frames)!=1:raise ValueError('Époque ambiguë. / Ambiguous epoch.')
        fi,frame=frames[0];profile=frame['profiles'][identity['label']]
        if 'profile_id' in profile and (not isinstance(profile['profile_id'],str) or not profile['profile_id']):raise ValueError('Recette invalide. / Invalid recipe.')
        groups=[(i,g) for i,g in enumerate(profile['groups']) if g['group_id']==group]
        if len(groups)!=1:raise ValueError('Groupe ambigu. / Ambiguous group.')
        gi,g=groups[0];cases=[(i,c) for i,c in enumerate(g['cases']) if c.get('case_id')=='primary']
        if len(cases)!=1:raise ValueError('Cas ambigu. / Ambiguous case.')
        ci,case=cases[0];label=identity['label'].replace('~','~0').replace('/','~1')
        if pin['pointer']!=f'/frames/{fi}/profiles/{label}/groups/{gi}/cases/{ci}':raise ValueError('Pointeur différent. / Pointer differs.')
        for entries in ref['evidence'].values():
            for entry in entries:
                if entry['tier']=='execution_recorded':
                    source=entry['source']
                    if {k:source[k] for k in ('path','sha256')}!=plan['original_report'] or not source['pointer'].startswith(pin['pointer']+'/') or not _same(entry['value'],_pointer(original,source['pointer'])):raise ValueError('Extrait différent. / Extract differs.')
        results.append(dict(identity=identity,original_case_source=pin,**_case_check(case)))
    if len(epochs)!=1 or labels['reference']==labels['witness']:raise ValueError('Rôles ou époques incohérents. / Inconsistent roles or epochs.')
    coherent=all(x['coherent'] for x in results)
    result=dict(schema='gar-stellar-diagnosis-closure-1',input_kind=plan['input_kind'],plan_sha256=expected_plan_sha,
        source_sha256=_hash(Path(__file__)),tolerances=dict(relative=REL_TOL,absolute=ABS_TOL),cases=results,coherent=coherent,
        parameter_order=list(ORDER)+['response','background_constant','background_x','background_y'],units=dict(centre='native_pixel',centre_covariance='native_pixel_squared',error='native_pixel'),
        formula='sqrt((a+d+hypot(a-d,2*b))/2), b=recorded_lower_triangle',historical_rule='error > .5',static_sources=static,
        established=['four_exact_original_cases_and_recorded_decisions','historical_rule_and_parameter_order'],consistent=['stored_centre_block_and_error'] if coherent else [],
        not_found=['runtime_solver_options_tolerances_bounds','solver_termination_status_message_optimality'],not_demonstrated=['covariance_validity','stationarity','physical_cause'],
        historical_decisions_changed=False,scientific_validity_established=False,new_fits=0,new_covariances=0,new_inverses=0,complete=True,products_valid=True,exit_code=0)
    out=_safe(output)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True)
    def integrity():
        for path,digest in pins.items():
            if _hash(_safe(path))!=digest:raise ValueError('Preuve modifiée. / Evidence changed.')
        if _hash(Path(__file__))!=result['source_sha256']:raise ValueError('Lecteur modifié. / Reader changed.')
    try:
        integrity();_write(out/'closure.json',result)
        _write(out/'report.md','# Clôture / Closure\n\n'+('Cohérence comptable vérifiée. / Accounting consistency checked.' if coherent else 'Écarts comptables conservés. / Accounting differences retained.')+'\n\nDécisions originales conservées. Une cohérence ne valide ni covariance ni optimum.\nOriginal decisions retained. Consistency validates neither covariance nor optimum.\n')
        integrity()
    except Exception as exc:
        result.update(complete=False,products_valid=False,exit_code=2,error=str(exc))
        with (out/'closure.json').open('w',encoding='utf-8') as stream:json.dump(result,stream,ensure_ascii=False,indent=2,allow_nan=False)
        raise
    return result


def make_demo(output):
    """FR : Fabriquer quatre cas fictifs et deux sources jamais exécutées.
    EN: Make four fictional cases and two sources that are never executed.
    """
    out=_safe(output)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True)
    fit=out/'historical-fit.py';fit.write_text("# SPDX-License-Identifier: GPL-3.0-or-later\n# Copyright (C) 2026 Steve Prud'Homme\ndef _full_covariance(jacobian, rss, dof):\n    return covariance\ndef _fit_case(error):\n    if error > .5:\n        reasons.append('centre_uncertainty_exceeded')\n",encoding='utf-8',newline='\n')
    prf=out/'historical-prf.py';prf.write_text("# SPDX-License-Identifier: GPL-3.0-or-later\n# Copyright (C) 2026 Steve Prud'Homme\nDERIVATIVE_PARAMETERS = ('x_0', 'y_0', 'log_sigma_x', 'log_sigma_y', 'rho')\n",encoding='utf-8',newline='\n')
    profiles={};refs=[]
    for role,label,variances in [('reference','F1',[1.,4.]),('witness','F2',[.01,.04])]:
        groups=[]
        for i,var in enumerate(variances):
            covariance=[[var if a==b and a<2 else 1. if a==b else 0. for b in range(9)] for a in range(9)]
            case=dict(case_id='primary',status='refused' if var>.25 else 'accepted',accepted=var<=.25,refusal_reasons=['centre_uncertainty_exceeded'] if var>.25 else [],formal_parameter_covariance=covariance,formal_centre_covariance_pixels2=[row[:2] for row in covariance[:2]],centre_max_standard_error_pixels=math.sqrt(var))
            groups.append(dict(group_id=f'parity_0{i}',cases=[case]))
        profiles[label]=dict(profile_id='fictional_shared_recipe',groups=groups)
    original=dict(schema='gar-accepted-witness-synthetic-receipt-1',input_kind='synthetic',complete=True,products_valid=True,exit_code=0,no_fake_historical_receipt=True,frames=[dict(epoch=0,profiles=profiles)])
    original_path=out/'original.json';_write(original_path,original)
    def pin(path):return dict(path=path.relative_to(BASE).as_posix(),sha256=_hash(path))
    hp=pin(original_path)
    for role,label in [('reference','F1'),('witness','F2')]:
        for i in range(2):
            pointer=f'/frames/0/profiles/{label}/groups/{i}/cases/0';case=profiles[label]['groups'][i]['cases'][0]
            refs.append(dict(identity=dict(role=role,label=label,epoch=0,group_id=f'parity_0{i}',case_id='primary'),original_case_source=dict(hp,pointer=pointer),extract_matches_original=True,evidence={'fields':[dict(tier='execution_recorded',value=v,source=dict(hp,pointer=pointer+'/'+k)) for k,v in case.items()]}))
    recovery=out/'recovery.json';_write(recovery,dict(schema='gar-original-fit-evidence-recovery-v4-1',input_kind='synthetic',history_pin=hp,references=refs,complete=True,products_valid=True,exit_code=0))
    plan=dict(schema='gar-stellar-diagnosis-closure-plan-1',input_kind='synthetic',original_report=hp,recovery=pin(recovery),historical_fit_source=pin(fit),historical_prf_source=pin(prf))
    _write(out/'plan.json',plan)
    return out/'plan.json'


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--make-demo',type=Path);parser.add_argument('--plan',type=Path);parser.add_argument('--expected-plan-sha');parser.add_argument('--output',type=Path)
    try:
        args=parser.parse_args(argv)
        if args.make_demo:
            if args.plan or args.expected_plan_sha or args.output:raise ValueError('Modes exclusifs. / Exclusive modes.')
            print(make_demo(args.make_demo));return 0
        if not args.plan or not args.expected_plan_sha or not args.output:raise ValueError('Plan, SHA et sortie requis. / Plan, SHA and output required.')
        analyze(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output);return 0
    except Exception as exc:
        print('Clôture interrompue / Closure interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
