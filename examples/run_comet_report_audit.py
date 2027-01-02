# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Lire les seuls JSON scellés. EN: Read sealed JSON only; observation paths stay labels."""
import argparse
import hashlib
import json
import os
from pathlib import Path

from gar.process_guard import ROOT,no_links,run_guarded

MAX_JSON=8*1024**2
MAX_TOTAL=32*1024**2


def local(value):
    p=Path(value).absolute()
    if '..' in p.parts or not p.is_relative_to(ROOT/'local') or not no_links(p) or p.suffix!='.json':
        raise ValueError('JSON local requis. / Local unlinked JSON required.')
    return p


def read(value,expected):
    """FR : Borner avant de décoder. EN: Bound before JSON decoding; never accept a FITS path."""
    p=local(value)
    with p.open('rb') as stream:raw=stream.read(MAX_JSON+1)
    if len(raw)>MAX_JSON or hashlib.sha256(raw).hexdigest()!=expected:
        raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
    return json.loads(raw),len(raw)


def load(manifest,expected):
    plan,_=read(manifest,expected)
    if plan.get('mission')!='REG-20-comet-report-audit':
        raise ValueError('Mandat REG-20 requis. / REG-20 mandate required.')
    selection,_=read(plan['selection_path'],plan['selection_sha256'])
    if selection.get('schema')!='gar-comet-report-audit-input-1':
        raise ValueError('Sélection scellée requise. / Sealed selection required.')
    for name,sha in plan['source_pins'].items():
        path=ROOT/name
        if '..' in path.parts or not no_links(path) or not path.is_relative_to(ROOT) or hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
            raise ValueError('Source différente. / Changed source.')
    total=0;items=[]
    for item in selection['sources']:
        actual_size=local(item['path']).stat().st_size
        if actual_size>MAX_JSON or total+actual_size>MAX_TOTAL or actual_size!=item['size']:
            raise ValueError('Budget JSON dépassé avant lecture. / JSON budget exceeded before reading.')
        data,size=read(item['path'],item['sha256']);total+=size
        if total>MAX_TOTAL or size!=item['size']:
            raise ValueError('Budget ou taille JSON différent. / JSON budget or size differs.')
        items.append((item,data))
    return plan,selection,items


def worker(args):
    from gar.comet_report_audit import audit
    plan,selection,items=load(args.manifest,args.sha256)
    by_role={};contexts=[]
    for item,data in items:
        by_role.setdefault(item['role'],[]).append(data)
        if item['role']=='archive_window':
            contexts.append(dict(context='archive:'+data['window_id'],window=data))
    index=by_role['checkpoint'][0]['completed_windows']
    for item,data in items:
        if item['role']=='archive_window' and index.get(data['window_id'],{}).get('sha256')!=item['sha256']:
            raise ValueError('Rapport hors index scellé. / Report outside sealed index.')
    spread=by_role['spread_plan'][0];trial=by_role['spread_trial'][0]
    plan_hash=next(item['sha256'] for item,_ in items if item['role']=='spread_plan')
    if trial.get('plan_sha256')!=plan_hash:
        raise ValueError('Essai et plan non liés. / Unbound saved trial and plan.')
    contexts.append(dict(context='historical:reg14-spread',window=dict(window_id='historical-reg14',
        session_id=spread['session_id'],frame_ids=[r['frame_id'] for r in spread['frames']],frames_models=trial['frames_models'])))
    replay=by_role['close_replay'][0];measured={}
    for row in replay['frames']:
        n=(row.get('statistics') or {}).get('selected')
        if n is not None:
            measured[row['frame_id']]=n if isinstance(row.get('native_centres'),list) and n==len(row['native_centres']) else -1
    contexts.append(dict(context='historical:reg15-close',measured_counts=measured,
        window=dict(window_id='historical-reg15',session_id='historical-close-context',frame_ids=replay['frame_ids'],
                    frames_models={r['frame_id']:r['model'] for r in replay['frames'] if isinstance(r.get('model'),dict)})))
    result=audit(by_role['workset'][0],contexts,selection['excluded'])
    load(args.manifest,args.sha256)
    result.update(selection_sha256=plan['selection_sha256'],json_inputs_unchanged=True)
    (Path(args.output)/'audit.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest',required=True)
    p.add_argument('--sha256',required=True);p.add_argument('--output',required=True)
    p.add_argument('--worker',action='store_true',help=argparse.SUPPRESS);a=p.parse_args()
    if a.worker:
        if not os.environ.get('_GAR_GUARDED_WORKER'):
            p.error('Processus surveillé requis. / Monitored worker required.')
        worker(a)
    else:
        result=run_guarded(Path(__file__).absolute(),['--manifest',str(local(a.manifest)),
            '--sha256',a.sha256,'--output',str(Path(a.output).absolute()),'--worker'],Path(a.output).absolute())
        print(json.dumps(dict(status=result['status'],reason=result['reason'],cleanup_verified=result['cleanup_verified'])))
        raise SystemExit(0 if result['status']=='complete' and result['cleanup_verified'] else 2)
