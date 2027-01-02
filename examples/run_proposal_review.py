# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Revue REG-12 sur copies et propositions locales figées.
EN: REG-12 review using frozen local copies and proposals. No detector,
registration fitter, catalogue or USB is invoked by this script.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.archive_survey import _load_images
from gar.archive_load_budget import assess_window_load
from gar.registration_replay import _exact
from gar.replay_contract import selected_identity
from gar.proposal_review import prepare, render

spec = importlib.util.spec_from_file_location('reg12_previous',Path(__file__).with_name('run_passage_search.py'))
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
io,save,LIMITS = previous.io,previous.save,previous.LIMITS
SOURCES = previous.SOURCES | {'src/gar/proposal_review.py','src/gar/archive_gallery.py',
    'src/gar/archive_gallery_integrity.py','src/gar/astrometry.py','examples/run_passage_search.py'}
KINDS = ('search_result','search','search_manifest','contract')


def run(manifest, expected, output):
    """FR : Sceller la sélection avant lecture, puis rendre huit poses par fiche.
    EN: Seal selection before reading pixels, then render eight epochs per card.
    Four bounded JSON inputs retain provenance. Review observations are a separate
    later record; generation never claims that someone inspected a card.
    """
    manifest,output = io.local(manifest,{'.json'}),io.local(output)
    if output.exists() or manifest.stat().st_size > 1024**2 or io.digest(manifest) != expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan = json.loads(manifest.read_bytes(),object_pairs_hook=io.unique_object)
    if (plan.get('schema') != 'gar-reg12-input-1' or plan.get('mission') != 'REG-12-bounded-visual-review'
            or set(plan.get('source_pins',{})) != SOURCES or plan.get('execution_limits') != LIMITS
            or plan.get('media_limit') != 12):
        raise ValueError('Mandat REG-12 scellé requis. / Sealed REG-12 mandate required.')
    watched,total = {manifest:expected},0

    def pins():
        for name,value in plan['source_pins'].items():
            if io.digest(ROOT/name) != value:
                raise ValueError('Source modifiée. / Source changed.')

    def read(kind):
        nonlocal total
        path = io.local(plan[kind+'_path'],{'.json'})
        with path.open('rb') as stream: raw = stream.read(io.MAX_JSON+1)
        total += len(raw)
        value = plan[kind+'_sha256']
        if len(raw)>io.MAX_JSON or total>io.MAX_JSON_TOTAL or hashlib.sha256(raw).hexdigest()!=value:
            raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
        watched[path] = value
        return json.loads(raw,object_pairs_hook=io.unique_object)

    pins()
    data = {k:read(k) for k in KINDS}
    result,search,old_manifest,contract = (data[k] for k in KINDS)
    old_pins = {k:plan['source_pins'][k] for k in previous.SOURCES}
    if (result.get('schema') != 'gar-bounded-passage-run-1' or result.get('status') != 'complete'
            or any(result.get(k) is not True for k in ('copies_unchanged','json_inputs_unchanged','search_complete'))
            or not _exact(result.get('search'),search) or search.get('schema') != 'gar-bounded-passage-search-1'
            or search.get('search_complete') is not True or result.get('search_sha256') != plan['search_sha256']
            or result.get('manifest_sha256') != plan['search_manifest_sha256']
            or old_manifest.get('schema') != 'gar-reg11-input-1'
            or old_manifest.get('mission') != 'REG-11-bounded-passage-search'
            or old_manifest.get('contract_sha256') != plan['contract_sha256']
            or io.local(old_manifest['contract_path'],{'.json'}) != io.local(plan['contract_path'],{'.json'})
            or result.get('source_pins') != old_pins or old_manifest.get('source_pins') != old_pins
            or old_manifest.get('profile_parameters') != previous.PROFILES
            or old_manifest.get('streak_parameters') != previous.STREAK_PARAMETERS
            or old_manifest.get('processing_parameters') != previous.PROCESSING_PARAMETERS
            or result.get('execution_limits') != LIMITS or old_manifest.get('execution_limits') != LIMITS
            or contract.get('schema') != 'gar-local-replay-contract-1' or contract.get('status') != 'sealed_not_executed'):
        raise ValueError('Chaîne REG-11 incohérente. / Inconsistent REG-11 chain.')
    selection = contract['selection']
    ids = selected_identity(selection)
    frames = contract['frames']
    if (result.get('selection') != selection or search.get('frame_ids') != ids
            or search.get('reference_frame_id') != ids[0] or len(frames)!=8
            or [f['frame_id'] for f in frames] != ids or set(search.get('models',{}))!=set(ids)
            or search.get('profile_parameters') != previous.PROFILES
            or search.get('streak_parameters') != previous.STREAK_PARAMETERS
            or search.get('processing_parameters') != previous.PROCESSING_PARAMETERS):
        raise ValueError('Fenêtre ou paramètres différents. / Changed window or parameters.')
    registry = prepare(search)
    hashes = [f['sha256'] for f in frames]
    if result.get('copy_hashes_before') != hashes or result.get('copy_hashes_after') != hashes:
        raise ValueError('Empreintes précédentes différentes. / Changed previous hashes.')
    paths,load_frames,descriptors = [],[],[]
    for f in frames:
        path = io.local(f['path'],{'.fit','.fits','.fts'})
        if f['hdu']!=0 or f['sha256']!=f['frame_id'][:64]:
            raise ValueError('Identité de copie différente. / Changed copy identity.')
        h = f['header']
        descriptor = dict(dimensions=[h['NAXIS2'],h['NAXIS1']],bitpix=h['BITPIX'],
                          compressed=False,bscale=h['BSCALE'],bzero=h['BZERO'])
        paths.append(path)
        descriptors.append(descriptor)
        load_frames.append(dict(local_copy=str(path),hdu_index=0,dimensions=descriptor['dimensions'],metadata={'BITPIX':h['BITPIX']}))
    budget = assess_window_load(descriptors)
    if budget['status']!='accepted':
        raise ValueError('Budget de chargement refusé. / Load budget refused.')
    output.mkdir(parents=True)
    registry_sha = save(output/'review.json',registry)
    state = dict(schema='gar-proposal-review-progress-1',phase='checking_copies',copies_verified=[],
                 decoded_frames=0,generated_cards=[])
    save(output/'progress.json',state)
    sizes = []
    for path,f in zip(paths,frames):
        if not path.is_file() or path.stat().st_size>io.MAX_COPY:
            raise ValueError('Copie absente ou trop grande. / Copy missing or too large.')
        value,size = io.copy_digest(path)
        if value!=f['sha256']:
            raise ValueError('Empreinte de copie différente. / Copy hash differs.')
        sizes.append(size)
        state['copies_verified'].append(f['frame_id'])
        save(output/'progress.json',state)
    if sum(sizes)>io.MAX_COPY_TOTAL:
        raise ValueError('Budget total des copies dépassé. / Total copy budget exceeded.')
    state['phase'] = 'loading_pixels'
    save(output/'progress.json',state)
    images = _load_images(load_frames)
    state.update(phase='rendering',decoded_frames=8)
    save(output/'progress.json',state)

    def progress(entries):
        state['generated_cards'] = entries
        save(output/'progress.json',state)

    try:
        gallery = render(images,search,registry,output/'gallery',progress)
    finally:
        del images
    after = [io.copy_digest(p)[0] for p in paths]
    for path,value in watched.items():
        if io.digest(path)!=value:
            raise ValueError('JSON modifié. / JSON changed.')
    pins()
    if io.digest(output/'review.json')!=registry_sha:
        raise ValueError('Sélection figée modifiée. / Frozen selection changed.')
    media_hashes = {p.name:io.digest(p) for p in (output/'gallery').iterdir() if p.suffix in ('.png','.gif')}
    final = dict(schema='gar-bounded-proposal-review-run-1',status='complete' if hashes==after else 'input_changed',
        selection=selection,registry=registry,registry_sha256=registry_sha,gallery=gallery,
        manifest_sha256=expected,source_pins=plan['source_pins'],copies_unchanged=hashes==after,
        copy_hashes_before=hashes,copy_hashes_after=after,json_inputs_unchanged=True,
        media_sha256=media_hashes,decoded_frames=8,load_budget=budget,execution_limits=LIMITS,
        all_selected_media_generated=gallery['generated_count']==len(registry['selected_proposal_ids']),
        detector_calls=0,registration_fit_calls=0,human_review_performed=False,
        clock_qualified=False,absolute_astrometry_qualified=False,COM01_executed=False,
        input_kind=contract.get('input_kind','private_local_copies'))
    save(output/'result.json',final)
    state.update(phase='complete',copies_unchanged=final['copies_unchanged'])
    save(output/'progress.json',state)
    return final


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--output',required=True)
    args = parser.parse_args()
    result = run(args.manifest,args.sha256,args.output)
    raise SystemExit(0 if result['copies_unchanged'] and result['all_selected_media_generated'] else 2)
