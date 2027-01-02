# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Rendre un lot REG-13 fixé avant pixels, sans nouvelle recherche.
EN: Render one REG-13 batch fixed before pixels, without a new search.
One execution has the unchanged REG-12 limits; previous files are never replaced.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.archive_survey import _load_images
from gar.archive_load_budget import assess_window_load
from gar.replay_contract import selected_identity
from gar.review_batches import schedule,render_batch

spec=importlib.util.spec_from_file_location('reg13_previous',Path(__file__).with_name('run_proposal_review.py'))
previous=importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
io,save,LIMITS=previous.io,previous.save,previous.LIMITS
SOURCES=previous.SOURCES|{'src/gar/review_batches.py','examples/run_proposal_review.py'}
KINDS=('search','review_result','observations','contract')


def run(manifest,expected,batch_id,output):
    """FR : Contrôler l'historique et le lot avant tout décodage.
    EN: Check history and batch before decoding. The exact previous manifest
    text is embedded in the new sealed manifest, preserving hash provenance with
    four external JSON files and the unchanged combined byte budget.
    """
    manifest,output=io.local(manifest,{'.json'}),io.local(output)
    if output.exists() or manifest.stat().st_size>1024**2 or io.digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan=json.loads(manifest.read_bytes(),object_pairs_hook=io.unique_object)
    if (plan.get('schema')!='gar-reg13-input-1' or plan.get('mission')!='REG-13-deferred-review-batches'
            or set(plan.get('source_pins',{}))!=SOURCES or plan.get('execution_limits')!=LIMITS
            or plan.get('media_limit')!=12 or not isinstance(plan.get('previous_manifest_json'),str)):
        raise ValueError('Mandat REG-13 scellé requis. / Sealed REG-13 mandate required.')
    old_raw=plan['previous_manifest_json'].encode('utf-8')
    prior=json.loads(old_raw,object_pairs_hook=io.unique_object)
    watched,total={manifest:expected},len(old_raw)

    def pins():
        for name,value in plan['source_pins'].items():
            if io.digest(ROOT/name)!=value:
                raise ValueError('Source modifiée. / Source changed.')

    def read(kind):
        nonlocal total
        path=io.local(plan[kind+'_path'],{'.json'})
        with path.open('rb') as stream:raw=stream.read(io.MAX_JSON+1)
        total+=len(raw)
        value=plan[kind+'_sha256']
        if len(raw)>io.MAX_JSON or total>io.MAX_JSON_TOTAL or hashlib.sha256(raw).hexdigest()!=value:
            raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
        watched[path]=value
        return json.loads(raw,object_pairs_hook=io.unique_object)

    pins()
    data={k:read(k) for k in KINDS}
    search,review,observations,contract=(data[k] for k in KINDS)
    old_pins={k:plan['source_pins'][k] for k in previous.SOURCES}
    if (hashlib.sha256(old_raw).hexdigest()!=review.get('manifest_sha256')
            or prior.get('schema')!='gar-reg12-input-1' or prior.get('mission')!='REG-12-bounded-visual-review'
            or prior.get('source_pins')!=old_pins or review.get('source_pins')!=old_pins
            or prior.get('execution_limits')!=LIMITS or review.get('execution_limits')!=LIMITS
            or prior.get('media_limit')!=12 or prior.get('search_sha256')!=plan['search_sha256']
            or prior.get('contract_sha256')!=plan['contract_sha256']
            or io.local(prior['search_path'],{'.json'})!=io.local(plan['search_path'],{'.json'})
            or io.local(prior['contract_path'],{'.json'})!=io.local(plan['contract_path'],{'.json'})
            or review.get('copies_unchanged') is not True or review.get('json_inputs_unchanged') is not True
            or contract.get('schema')!='gar-local-replay-contract-1' or contract.get('status')!='sealed_not_executed'):
        raise ValueError('Chaîne REG-12 incohérente. / Inconsistent REG-12 chain.')
    selection=contract['selection']
    ids=selected_identity(selection)
    frames=contract['frames']
    if (review.get('selection')!=selection or search.get('frame_ids')!=ids
            or len(frames)!=8 or [f['frame_id'] for f in frames]!=ids):
        raise ValueError('Sélection différente. / Changed selection.')
    partition=schedule(search,review,observations)
    if partition!=plan.get('batch_plan'):
        raise ValueError('Partition figée différente. / Changed frozen partition.')
    matches=[b for b in partition['batches'] if b['batch_id']==batch_id]
    if len(matches)!=1:
        raise ValueError('Lot explicite inconnu. / Unknown explicit batch.')
    batch=matches[0]
    hashes=[f['sha256'] for f in frames]
    if review.get('copy_hashes_before')!=hashes or review.get('copy_hashes_after')!=hashes:
        raise ValueError('Empreintes précédentes différentes. / Changed previous hashes.')
    paths,load_frames,descriptors=[],[],[]
    for f in frames:
        path=io.local(f['path'],{'.fit','.fits','.fts'})
        if f['hdu']!=0 or f['sha256']!=f['frame_id'][:64]:
            raise ValueError('Identité de copie différente. / Changed copy identity.')
        h=f['header']
        descriptor=dict(dimensions=[h['NAXIS2'],h['NAXIS1']],bitpix=h['BITPIX'],compressed=False,bscale=h['BSCALE'],bzero=h['BZERO'])
        paths.append(path)
        descriptors.append(descriptor)
        load_frames.append(dict(local_copy=str(path),hdu_index=0,dimensions=descriptor['dimensions'],metadata={'BITPIX':h['BITPIX']}))
    budget=assess_window_load(descriptors)
    if budget['status']!='accepted':
        raise ValueError('Budget de chargement refusé. / Load budget refused.')
    output.mkdir(parents=True)
    partition_sha=save(output/'batch-plan.json',partition)
    state=dict(schema='gar-review-batch-progress-1',batch_id=batch_id,phase='checking_copies',copies_verified=[],decoded_frames=0,generated_cards=[])
    save(output/'progress.json',state)
    sizes=[]
    for path,f in zip(paths,frames):
        if not path.is_file() or path.stat().st_size>io.MAX_COPY:
            raise ValueError('Copie absente ou trop grande. / Copy missing or too large.')
        value,size=io.copy_digest(path)
        if value!=f['sha256']:
            raise ValueError('Empreinte de copie différente. / Copy hash differs.')
        sizes.append(size)
        state['copies_verified'].append(f['frame_id'])
        save(output/'progress.json',state)
    if sum(sizes)>io.MAX_COPY_TOTAL:
        raise ValueError('Budget total des copies dépassé. / Total copy budget exceeded.')
    state['phase']='loading_pixels'
    save(output/'progress.json',state)
    images=_load_images(load_frames)
    state.update(phase='rendering',decoded_frames=8)
    save(output/'progress.json',state)
    def progress(entries):
        state['generated_cards']=entries
        save(output/'progress.json',state)
    try:
        gallery=render_batch(images,search,batch,output/'gallery',progress)
    finally:
        del images
    after=[io.copy_digest(p)[0] for p in paths]
    for path,value in watched.items():
        if io.digest(path)!=value:raise ValueError('JSON modifié. / JSON changed.')
    pins()
    if io.digest(output/'batch-plan.json')!=partition_sha:
        raise ValueError('Partition figée modifiée. / Frozen partition changed.')
    media={p.name:io.digest(p) for p in (output/'gallery').iterdir() if p.suffix in ('.png','.gif')}
    result=dict(schema='gar-review-batch-run-1',status='complete' if hashes==after else 'input_changed',
        selection=selection,batch=batch,partition=partition,partition_sha256=partition_sha,gallery=gallery,
        manifest_sha256=expected,source_pins=plan['source_pins'],copies_unchanged=hashes==after,
        copy_hashes_before=hashes,copy_hashes_after=after,json_inputs_unchanged=True,media_sha256=media,
        decoded_frames=8,execution_limits=LIMITS,load_budget=budget,detector_calls=0,registration_fit_calls=0,
        all_selected_media_generated=gallery['gallery']['generated_count']==len(batch['proposal_ids']),
        coordinator_visual_review_performed=False,human_review_performed=False,
        clock_qualified=False,absolute_astrometry_qualified=False,COM01_executed=False,
        input_kind=contract.get('input_kind','private_local_copies'))
    save(output/'result.json',result)
    state.update(phase='complete',copies_unchanged=result['copies_unchanged'])
    save(output/'progress.json',state)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest',required=True)
    p.add_argument('--sha256',required=True)
    p.add_argument('--batch',required=True)
    p.add_argument('--output',required=True)
    a=p.parse_args()
    result=run(a.manifest,a.sha256,a.batch,a.output)
    raise SystemExit(0 if result['copies_unchanged'] and result['all_selected_media_generated'] else 2)
