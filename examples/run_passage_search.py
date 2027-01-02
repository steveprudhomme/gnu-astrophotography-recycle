# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Essai REG-11 limité aux huit copies et modèles scellés.
EN: REG-11 trial limited to eight sealed copies and frozen models. No USB,
external catalogue, registration refit or automatic retry is performed.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))
from gar.archive_detection import PROFILES, STREAK_PARAMETERS
from gar.archive_processing import PROCESSING_PARAMETERS
from gar.archive_survey import _load_images
from gar.archive_load_budget import assess_window_load
from gar.contracts import parse_declared_time
from gar.registration import PARAMETERS, CRITERIA
from gar.registration_replay import _exact
from gar.passage_search import search
from gar.replay_contract import selected_identity
from gar.window_readiness import model_evidence

spec = importlib.util.spec_from_file_location('reg11_retained_io', Path(__file__).with_name('run_registration_replay.py'))
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
io, save, LIMITS = previous.io, previous.save, previous.LIMITS
SOURCES = previous.SOURCES | {'src/gar/passage_search.py', 'src/gar/archive_detection.py',
    'src/gar/archive_time_coverage.py', 'src/gar/nearby_moving.py', 'examples/run_registration_replay.py'}
KINDS = ('registration_result', 'registration_replay', 'registration_manifest', 'contract')


def run(manifest, expected, output):
    """FR : Refuser une chaîne incohérente avant d'ouvrir les pixels.
    EN: Reject an inconsistent chain before opening pixels. All real paths
    must remain local and explicit. The previous contract does not authorize
    itself; this separate published REG-11 mandate authorizes the search.
    """
    manifest, output = io.local(manifest, {'.json'}), io.local(output)
    if output.exists() or manifest.stat().st_size > 1024**2 or io.digest(manifest) != expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan = json.loads(manifest.read_bytes(), object_pairs_hook=io.unique_object)
    if (plan.get('schema') != 'gar-reg11-input-1' or plan.get('mission') != 'REG-11-bounded-passage-search'
            or set(plan.get('source_pins', {})) != SOURCES
            or plan.get('profile_parameters') != PROFILES or plan.get('streak_parameters') != STREAK_PARAMETERS
            or plan.get('processing_parameters') != PROCESSING_PARAMETERS or plan.get('execution_limits') != LIMITS):
        raise ValueError('Mandat et paramètres REG-11 requis. / REG-11 mandate and parameters required.')
    watched, total = {manifest: expected}, 0

    def pins():
        for name, value in plan['source_pins'].items():
            if io.digest(ROOT/name) != value:
                raise ValueError('Source modifiée. / Source changed.')

    def read(kind):
        nonlocal total
        path = io.local(plan[kind+'_path'], {'.json'})
        with path.open('rb') as stream:
            raw = stream.read(io.MAX_JSON+1)
        total += len(raw)
        value = plan[kind+'_sha256']
        if len(raw) > io.MAX_JSON or total > io.MAX_JSON_TOTAL or hashlib.sha256(raw).hexdigest() != value:
            raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
        watched[path] = value
        return json.loads(raw, object_pairs_hook=io.unique_object)

    pins()
    data = {k: read(k) for k in KINDS}
    old, replay, old_manifest, contract = (data[k] for k in KINDS)
    old_pins = {k: plan['source_pins'][k] for k in previous.SOURCES}
    if (old.get('schema') != 'gar-bounded-registration-run-1' or old.get('status') != 'complete'
            or any(old.get(k) is not True for k in ('registration_passed', 'eligible_for_next_step', 'copies_unchanged',
                                                   'json_inputs_unchanged', 'old_contract_unchanged'))
            or replay.get('schema') != 'gar-registration-replay-1' or replay.get('registration_passed') is not True
            or replay.get('fit_calls') != 7 or replay.get('detector_calls') != 8
            or replay.get('status') != 'registration_complete' or not _exact(old.get('replay'), replay)
            or old.get('replay_sha256') != plan['registration_replay_sha256']
            or old.get('manifest_sha256') != plan['registration_manifest_sha256']
            or old_manifest.get('schema') != 'gar-reg10-input-1'
            or old_manifest.get('mission') != 'REG-10-registration-only'
            or old.get('source_pins') != old_pins or old_manifest.get('source_pins') != old_pins
            or old_manifest.get('contract_sha256') != plan['contract_sha256']
            or io.local(old_manifest['contract_path'], {'.json'}) != io.local(plan['contract_path'], {'.json'})
            or contract.get('schema') != 'gar-local-replay-contract-1' or contract.get('status') != 'sealed_not_executed'
            or contract.get('registration_parameters') != PARAMETERS or contract.get('criteria') != CRITERIA
            or contract.get('processing_parameters') != PROCESSING_PARAMETERS or contract.get('execution_limits') != LIMITS
            or contract.get('source_pins') != {k: old_pins[k] for k in io.SOURCES}):
        raise ValueError('Chaîne REG-10 incohérente. / Inconsistent REG-10 chain.')
    selection = contract['selection']
    ids = selected_identity(selection)
    rows, frames = replay['frames'], contract['frames']
    if (old.get('selection') != selection or replay.get('frame_ids') != ids
            or replay.get('reference_frame_id') != ids[0] or contract.get('reference_frame_id') != ids[0]
            or len(rows) != 8 or [r['frame_id'] for r in rows] != ids
            or rows[0].get('model_status') != 'reference_identity'
            or any(r.get('model_status') != 'accepted' for r in rows[1:])
            or len(frames) != 8 or [f['frame_id'] for f in frames] != ids):
        raise ValueError('Fenêtre ou référence différente. / Changed window or reference.')
    models = {r['frame_id']: r['model'] for r in rows}
    for i, fid in enumerate(ids):
        if not model_evidence(models[fid], fid, ids[0], i == 0)['eligible_for_preparation']:
            raise ValueError('Admission historique manquante. / Missing historical admission.')
    dates = [parse_declared_time(f['header']['DATE-OBS']) for f in frames]
    times = [(d-dates[0]).total_seconds() for d in dates]
    if (times != [f['seconds_declared'] for f in frames]
            or any(b <= a or b-a > 1800 for a, b in zip(times, times[1:]))):
        raise ValueError('Temps déclarés différents. / Changed declared times.')
    paths, load_frames, descriptors = [], [], []
    for f in frames:
        path = io.local(f['path'], {'.fit', '.fits', '.fts'})
        if f['hdu'] != 0 or f['sha256'] != f['frame_id'][:64]:
            raise ValueError('Identité de copie différente. / Changed copy identity.')
        h = f['header']
        descriptor = dict(dimensions=[h['NAXIS2'], h['NAXIS1']], bitpix=h['BITPIX'],
                          compressed=False, bscale=h['BSCALE'], bzero=h['BZERO'])
        paths.append(path)
        descriptors.append(descriptor)
        load_frames.append(dict(local_copy=str(path), hdu_index=0, dimensions=descriptor['dimensions'], metadata={'BITPIX': h['BITPIX']}))
    hashes = [f['sha256'] for f in frames]
    if old.get('copy_hashes_before') != hashes or old.get('copy_hashes_after') != hashes:
        raise ValueError('Empreintes REG-10 incohérentes. / Inconsistent REG-10 copy hashes.')
    budget = assess_window_load(descriptors)
    if budget['status'] != 'accepted':
        raise ValueError('Budget de chargement refusé. / Load budget refused.')
    output.mkdir(parents=True)
    state = dict(schema='gar-passage-search-progress-1', phase='checking_copies',
                 copies_verified=[], pixels_decoded=False, latest_search=None)
    save(output/'progress.json', state)
    sizes = []
    for path, f in zip(paths, frames):
        if not path.is_file() or path.stat().st_size > io.MAX_COPY:
            raise ValueError('Copie absente ou trop grande. / Copy missing or too large.')
        value, size = io.copy_digest(path)
        if value != f['sha256']:
            raise ValueError('Empreinte de copie différente. / Copy hash differs.')
        sizes.append(size)
        state['copies_verified'].append(f['frame_id'])
        save(output/'progress.json', state)
    if sum(sizes) > io.MAX_COPY_TOTAL:
        raise ValueError('Budget total des copies dépassé. / Total copy budget exceeded.')
    state.update(phase='loading_pixels', pixels_decoded=None)
    save(output/'progress.json', state)
    images = _load_images(load_frames)
    state.update(phase='searching', pixels_decoded=True, decoded_frames=8)
    save(output/'progress.json', state)

    def progress(value):
        state['latest_search'] = value
        save(output/'progress.json', state)

    try:
        searched = search(images, times, ids, models, progress)
    finally:
        del images
    frozen_sha = save(output/'search.json', searched)
    after = [io.copy_digest(p)[0] for p in paths]
    unchanged = hashes == after
    for path, value in watched.items():
        if io.digest(path) != value:
            raise ValueError('JSON modifié. / JSON changed.')
    pins()
    if io.digest(output/'search.json') != frozen_sha:
        raise ValueError('Résultat figé modifié. / Frozen result changed.')
    result = dict(schema='gar-bounded-passage-run-1', status='complete' if unchanged else 'input_changed',
        selection=selection, search=searched, search_sha256=frozen_sha, manifest_sha256=expected,
        source_pins=plan['source_pins'], copies_unchanged=unchanged, copy_hashes_before=hashes,
        copy_hashes_after=after, json_inputs_unchanged=True, load_budget=budget,
        execution_limits=LIMITS, decoded_frames=8, search_complete=searched['search_complete'],
        eligible_for_review=unchanged, clock_qualified=False, absolute_astrometry_qualified=False,
        historical_results_replaced=False, COM01_executed=False,
        execution_authority='REG-11_user_mandate_and_published_plan', input_kind=contract.get('input_kind', 'private_local_copies'))
    save(output/'result.json', result)
    state.update(phase='complete', search_complete=result['search_complete'], copies_unchanged=unchanged)
    save(output/'progress.json', state)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = run(args.manifest, args.sha256, args.output)
    raise SystemExit(0 if result['copies_unchanged'] and result['search_complete'] else 2)
