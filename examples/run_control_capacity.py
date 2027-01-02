# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Audit REG-16 des JSON scellés, sans suivre les chemins FITS.
EN: REG-16 sealed JSON audit, without following FITS paths.
"""
import argparse,hashlib,importlib.util,json
from pathlib import Path
from gar.control_capacity import audit
from gar.registration_replay import _exact

ROOT=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('reg16_previous',Path(__file__).with_name('run_close_comet_window.py'))
previous=importlib.util.module_from_spec(s);s.loader.exec_module(previous)
io,save=previous.io,previous.save
SOURCES=previous.SOURCES|{'src/gar/control_capacity.py'}


def run(manifest,expected,output):
    """FR : Borner les JSON et vérifier leur provenance avant l'audit.
    EN: Bound JSON reads and check provenance before audit. Image paths remain
    unused labels; input/source hashes are checked again after the calculation.
    """
    manifest,output=io.local(manifest,{'.json'}),io.local(output)
    if output.exists() or manifest.stat().st_size>1024**2 or io.digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan=json.loads(manifest.read_bytes(),object_pairs_hook=io.unique_object)
    if plan.get('mission')!='REG-16-control-capacity' or set(plan.get('source_pins',{}))!=SOURCES:
        raise ValueError('Mandat REG-16 requis. / REG-16 mandate required.')
    watched={manifest:expected};data={};total=0
    def pins():
        for n,v in plan['source_pins'].items():
            if io.digest(ROOT/n)!=v:raise ValueError('Source modifiée. / Source changed.')
    pins()
    for k in ('result','replay','previous_manifest'):
        p=io.local(plan[k+'_path'],{'.json'})
        with p.open('rb') as stream:raw=stream.read(io.MAX_JSON+1)
        total+=len(raw)
        if len(raw)>io.MAX_JSON or total>io.MAX_JSON_TOTAL or hashlib.sha256(raw).hexdigest()!=plan[k+'_sha256']:
            raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
        watched[p]=plan[k+'_sha256'];data[k]=json.loads(raw,object_pairs_hook=io.unique_object)
    r,b,old=(data[k] for k in ('result','replay','previous_manifest'))
    if (r.get('schema')!='gar-close-comet-run-1' or not _exact(r.get('replay'),b)
            or r.get('replay_sha256')!=plan['replay_sha256'] or r.get('manifest_sha256')!=plan['previous_manifest_sha256']
            or r.get('copies_unchanged')is not True or old.get('mission')!='REG-15-close-comet-window'
            or old.get('source_pins')!={n:plan['source_pins'][n] for n in previous.SOURCES}
            or r.get('selection')!=old.get('selection')
            or b.get('frame_ids')!=[f['frame_id'] for f in r['selection']['frames']]):
        raise ValueError('Preuves non liées. / Unbound evidence.')
    result=audit(b)
    for p,v in watched.items():
        if io.digest(p)!=v:raise ValueError('JSON modifié. / JSON changed.')
    pins();result.update(manifest_sha256=expected,json_inputs_unchanged=True,pixels_decoded=False)
    output.mkdir(parents=True);save(output/'result.json',result)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest',required=True);p.add_argument('--sha256',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();r=run(a.manifest,a.sha256,a.output)
    raise SystemExit(0 if r['status']=='audit_complete' and r['all_recorded_capacity_bounds_allow_counts'] else 2)
