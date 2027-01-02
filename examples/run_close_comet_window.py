# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Un seul essai de recalage sur une sélection temporelle scellée.
EN: One registration trial on a sealed time-based selection. No moving-object
search, target hint, supplied transformation or fallback is executed.
"""
import argparse,hashlib,importlib.util,json
from pathlib import Path
from gar.close_comet_window import select
from gar.registration_replay import replay
from gar.archive_survey import _load_images

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reg15_previous',Path(__file__).with_name('run_registration_replay.py'))
previous=importlib.util.module_from_spec(spec);spec.loader.exec_module(previous)
io,save=previous.io,previous.save
SOURCES=previous.SOURCES|{'src/gar/close_comet_window.py'}


def run(manifest,expected,output):
    """FR : Reproduire la sélection avant pixels, conserver tous les refus.
    EN: Reproduce selection before pixels and retain all refusals. The unchanged
    loader performs header preflight; copy hashes bind cached metadata to bytes.
    """
    manifest,output=io.local(manifest,{'.json'}),io.local(output)
    if output.exists() or manifest.stat().st_size>1024**2 or io.digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan=json.loads(manifest.read_bytes(),object_pairs_hook=io.unique_object)
    if plan.get('mission')!='REG-15-close-comet-window' or set(plan.get('source_pins',{}))!=SOURCES:
        raise ValueError('Mandat REG-15 requis. / REG-15 mandate required.')
    def pins():
        for n,v in plan['source_pins'].items():
            if io.digest(ROOT/n)!=v:raise ValueError('Source modifiée. / Source changed.')
    pins()
    wp=io.local(plan['workset_path'],{'.json'})
    with wp.open('rb') as stream:raw=stream.read(io.MAX_JSON+1)
    if len(raw)>io.MAX_JSON or hashlib.sha256(raw).hexdigest()!=plan['workset_sha256']:
        raise ValueError('Workset différent ou trop grand. / Changed or oversized workset.')
    selection=select(json.loads(raw,object_pairs_hook=io.unique_object))
    if selection!=plan['selection']:raise ValueError('Sélection différente. / Changed selection.')
    paths=[io.local(wp.parent/f['local_copy'],{'.fit','.fits','.fts'}) for f in selection['frames']]
    before=[io.copy_digest(p) for p in paths]
    if sum(n for _,n in before)>io.MAX_COPY_TOTAL or [v for v,_ in before]!=[f['sha256'] for f in selection['frames']]:
        raise ValueError('Copies différentes. / Changed copies.')
    output.mkdir(parents=True)
    save(output/'selection.json',selection)
    frames=[dict(local_copy=str(p),hdu_index=0,dimensions=[f['header']['NAXIS2'],f['header']['NAXIS1']],
        metadata={'BITPIX':f['header']['BITPIX']}) for p,f in zip(paths,selection['frames'])]
    save(output/'progress.json',dict(phase='loading_pixels',decoded_frames=0))
    images=_load_images(frames)
    result=replay(images,[f['frame_id'] for f in selection['frames']],lambda value:save(output/'progress.json',value))
    del images
    frozen=save(output/'replay.json',result)
    after=[io.copy_digest(p)[0] for p in paths]
    pins()
    if io.digest(manifest)!=expected or io.digest(wp)!=plan['workset_sha256']:
        raise ValueError('Entrée modifiée. / Input changed.')
    final=dict(schema='gar-close-comet-run-1',selection=selection,replay=result,replay_sha256=frozen,
        manifest_sha256=expected,copies_unchanged=after==[v for v,_ in before],
        copy_hashes_before=[v for v,_ in before],copy_hashes_after=after,decoded_frames=8,
        eligible_for_separate_recovery_trial=result['registration_passed'],comet_recovered=False,
        recovery_trial_executed=False,clock_qualified=False,absolute_astrometry_qualified=False)
    save(output/'result.json',final)
    return final


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest',required=True);p.add_argument('--sha256',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();r=run(a.manifest,a.sha256,a.output)
    raise SystemExit(0 if r['copies_unchanged'] and r['eligible_for_separate_recovery_trial'] else 2)
