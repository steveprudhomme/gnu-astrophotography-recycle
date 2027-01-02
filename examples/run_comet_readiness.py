# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Vérifier les preuves et copies scellées, sans décoder les pixels.
EN: Check sealed evidence and copies without decoding image pixels.
"""
import argparse,hashlib,importlib.util,json
from pathlib import Path
from gar.comet_readiness import assess
from gar.registration import CRITERIA

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reg14_io',Path(__file__).with_name('prepare_local_replay.py'))
io=importlib.util.module_from_spec(spec);spec.loader.exec_module(io)
KINDS=('plan','blind','obstruction','trial')


def run(manifest,expected,output):
    """FR : Vérifier les liaisons avant copies ; garder les refus scientifiques.
    EN: Verify bindings before copies; retain scientific refusals. Hash copies
    before and after assessment; no astronomical model is adjusted or decoded.
    """
    manifest,output=io.local(manifest,{'.json'}),io.local(output)
    if output.exists() or manifest.stat().st_size>1024**2 or io.digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    spec=json.loads(manifest.read_bytes(),object_pairs_hook=io.unique_object)
    if spec.get('mission')!='REG-14-comet-readiness':raise ValueError('Mandat REG-14 requis. / REG-14 mandate required.')
    watched={manifest:expected};data={};total=0
    for k in KINDS:
        p=io.local(spec[k+'_path'],{'.json'})
        with p.open('rb') as f:raw=f.read(io.MAX_JSON+1)
        total+=len(raw)
        if len(raw)>io.MAX_JSON or total>io.MAX_JSON_TOTAL or hashlib.sha256(raw).hexdigest()!=spec[k+'_sha256']:
            raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
        watched[p]=spec[k+'_sha256'];data[k]=json.loads(raw,object_pairs_hook=io.unique_object)
    p,b,o,t=(data[k] for k in KINDS)
    pins=spec['source_pins']
    allowed={'src/gar/comet_readiness.py','src/gar/window_readiness.py','src/gar/registration.py',*(e['path'] for e in p['source_pins'])}
    if set(pins)!=allowed:raise ValueError('Épingles incomplètes. / Incomplete source pins.')
    for entry in p['source_pins']:
        if pins.get(entry['path'])!=entry['sha256']:raise ValueError('Source historique différente. / Changed historical source.')
    for n,v in pins.items():
        if n not in {'src/gar/comet_readiness.py','src/gar/window_readiness.py','src/gar/registration.py',*(e['path'] for e in p['source_pins'])} or io.digest(ROOT/n)!=v:
            raise ValueError('Source différente. / Changed source.')
    ids=[f['frame_id'] for f in p['frames']]
    result=assess(ids,t['frames_models'])
    if (t['plan_sha256']!=spec['plan_sha256'] or o['trial_sha256']!=spec['trial_sha256']
            or b['engine_result']['frames_models']!=t['frames_models'] or o['strict_criteria']!=CRITERIA
            or [r['frame_id'] for r in t['frame_receipts']]!=ids):
        raise ValueError('Preuves non liées. / Unbound evidence.')
    before=[];paths=[];sizes=[]
    for f,r in zip(p['frames'],t['frame_receipts']):
        if f['frame_id']!=f['sha256']+':0':raise ValueError('Identité différente. / Changed identity.')
        path=io.local(f['path'],{'.fit','.fits','.fts'})
        value,size=io.copy_digest(path)
        if value!=f['sha256'] or r['sha256_before']!=value or r['sha256_after']!=value:
            raise ValueError('Copie différente. / Changed copy.')
        paths.append(path);sizes.append(size);before.append(value)
    if sum(sizes)>io.MAX_COPY_TOTAL:raise ValueError('Budget copies dépassé. / Copy budget exceeded.')
    result=assess(ids,t['frames_models'])
    after=[io.copy_digest(path)[0] for path in paths]
    for path,value in watched.items():
        if io.digest(path)!=value:raise ValueError('JSON modifié. / JSON changed.')
    for name,value in pins.items():
        if io.digest(ROOT/name)!=value:raise ValueError('Source modifiée. / Source changed.')
    output.mkdir(parents=True)
    result.update(copies_unchanged=before==after,copy_hashes_before=before,copy_hashes_after=after,
                  manifest_sha256=expected,json_inputs_unchanged=True,pixels_decoded=False)
    (output/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest',required=True);p.add_argument('--sha256',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();r=run(a.manifest,a.sha256,a.output)
    raise SystemExit(0 if r['eligible_for_separate_trial'] and r['copies_unchanged'] else 2)
