# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Rejeu REG-10 autorisé, une seule fenêtre, sans recherche de mobiles.
EN: Authorized REG-10 replay, one window, without moving-object searches.
The immutable REG-09 contract does not authorize itself; this separate mission
records the user mandate and preserves all previous files and results.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.registration import PARAMETERS, CRITERIA
from gar.archive_processing import PROCESSING_PARAMETERS
from gar.archive_load_budget import assess_window_load
from gar.archive_survey import _load_images
from gar.replay_contract import selected_identity, check_header
from gar.registration_replay import replay, compare_saved

spec = importlib.util.spec_from_file_location('reg10_io', Path(__file__).with_name('prepare_local_replay.py'))
io = importlib.util.module_from_spec(spec)
spec.loader.exec_module(io)
SOURCES = io.SOURCES | {'src/gar/registration_replay.py', 'src/gar/archive_load_budget.py',
                       'examples/prepare_local_replay.py'}
KINDS = ('contract', 'preparation', 'preparation_manifest', 'historical')
LIMITS = dict(max_frames=8, max_seconds=600, process_memory_bytes=4*1024**3,
              minimum_free_ram_bytes=1024**3, minimum_free_disk_bytes=3*1024**3)


def save(path, value):
    """FR : Conserver un JSON entier à chaque étape.
    EN: Keep a complete JSON at each step. Atomic replacement affects only
    newly generated outputs, never an input copy or historical report.
    """
    raw = (json.dumps(value, indent=2, allow_nan=False) + '\n').encode('utf-8')
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_bytes(raw)
    temporary.replace(path)
    return hashlib.sha256(raw).hexdigest()


def run(manifest, expected, output):
    """FR : Vérifier avant pixels, figer avant comparaison et ne pas relancer.
    EN: Check before pixels, freeze before comparison and never retry. Cached
    transforms are not arguments to replay(). Progress survives interrupted runs.
    """
    manifest, output = io.local(manifest, {'.json'}), io.local(output)
    if output.exists() or manifest.stat().st_size > 1024**2 or io.digest(manifest) != expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan = json.loads(manifest.read_bytes(), object_pairs_hook=io.unique_object)
    if (plan.get('schema') != 'gar-reg10-input-1' or plan.get('mission') != 'REG-10-registration-only'
            or set(plan.get('source_pins', {})) != SOURCES):
        raise ValueError('Mandat REG-10 scellé requis. / Sealed REG-10 mandate required.')
    watched, total = {manifest: expected}, 0

    def pins():
        for name, value in plan['source_pins'].items():
            if io.digest(ROOT / name) != value:
                raise ValueError('Source modifiée. / Source changed.')

    def read(path, value):
        nonlocal total
        path = io.local(path, {'.json'})
        with path.open('rb') as stream:
            raw = stream.read(io.MAX_JSON + 1)
        total += len(raw)
        if len(raw) > io.MAX_JSON or total > io.MAX_JSON_TOTAL or hashlib.sha256(raw).hexdigest() != value:
            raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
        watched[path] = value
        return json.loads(raw, object_pairs_hook=io.unique_object)

    pins()
    data = {k: read(plan[k+'_path'], plan[k+'_sha256']) for k in KINDS}
    contract, prepared, previous, history = (data[k] for k in KINDS)
    old_pins = {k: plan['source_pins'][k] for k in io.SOURCES}
    if (contract.get('schema') != 'gar-local-replay-contract-1' or contract.get('status') != 'sealed_not_executed'
            or prepared.get('schema') != 'gar-local-replay-preparation-1'
            or prepared.get('status') != 'ready_for_future_replay'
            or previous.get('schema') != 'gar-reg09-input-1'
            or contract.get('preparation_manifest_sha256') != plan['preparation_manifest_sha256']
            or prepared.get('manifest_sha256') != plan['preparation_manifest_sha256']
            or prepared.get('contract_sha256') != plan['contract_sha256']
            or any(d.get('source_pins') != old_pins for d in (contract, prepared, previous))
            or previous.get('window_sha256') != plan['historical_sha256']
            or io.local(previous['window_path'], {'.json'}) != io.local(plan['historical_path'], {'.json'})):
        raise ValueError('Chaîne REG-09 incohérente. / Inconsistent REG-09 chain.')
    selection = contract['selection']
    ids = selected_identity(selection)
    if (prepared.get('selection') != selection or previous.get('selection') != selection
            or any(history.get(k) != selection[k] for k in ('window_id', 'session_id', 'frame_ids'))
            or contract.get('operations') != ['gar.registration.detect', 'gar.archive_processing.fit_registration']
            or contract.get('reference_frame_id') != ids[0]
            or contract.get('reference_policy') != 'fixed_first_selected_frame'
            or contract.get('registration_parameters') != PARAMETERS or contract.get('criteria') != CRITERIA
            or contract.get('processing_parameters') != PROCESSING_PARAMETERS
            or contract.get('execution_limits') != LIMITS
            or contract.get('image_processing_authorized_by_this_file') is not False
            or contract.get('COM01_authorized') is not False):
        raise ValueError('Sélection ou paramètres modifiés. / Changed selection or parameters.')
    frames = contract['frames']
    if (len(frames) != 8 or [f['frame_id'] for f in frames] != ids
            or len(prepared['frames']) != 8 or len(previous['frames']) != 8):
        raise ValueError('Huit copies ordonnées requises. / Eight ordered copies required.')
    paths, load_frames, descriptors = [], [], []
    for f, p, prior in zip(frames, prepared['frames'], previous['frames']):
        path = io.local(f['path'], {'.fit', '.fits', '.fts'})
        if (any(f[k] != prior[k] for k in ('frame_id', 'path', 'sha256', 'hdu'))
                or f['sha256'] != f['frame_id'][:64] or f['hdu'] != 0
                or p['frame_id'] != f['frame_id'] or p.get('reasons')
                or p.get('sha256_before') != f['sha256'] or p.get('sha256_after') != f['sha256']
                or f['header'] != p.get('header') or check_header(f['header'], f['header'])):
            raise ValueError('Copie différente du contrat. / Copy differs from contract.')
        h = f['header']
        paths.append(path)
        descriptor = dict(dimensions=[h['NAXIS2'], h['NAXIS1']], bitpix=h['BITPIX'],
                          compressed=False, bscale=h['BSCALE'], bzero=h['BZERO'])
        descriptors.append(descriptor)
        # FR : Les empreintes fixent BSCALE/BZERO même si les cartes étaient
        # absentes et remplacées par leurs défauts dans le contrat REG-09.
        # EN: Hashes fix BSCALE/BZERO even when absent cards were represented
        # by defaults in REG-09. The unchanged loader rereads actual scaling.
        load_frames.append(dict(local_copy=str(path), hdu_index=0, dimensions=descriptor['dimensions'],
                                metadata={'BITPIX': h['BITPIX']}))
    budget = assess_window_load(descriptors)
    if budget['status'] != 'accepted':
        raise ValueError('Budget de chargement refusé. / Load budget refused.')
    output.mkdir(parents=True)
    state = dict(schema='gar-registration-replay-progress-1', phase='checking_copies',
        frame_ids=ids, copies_verified=[], pixels_decoded=False, decoded_frames=None,
        latest_replay=None, COM01_executed=False, new_candidate_search=False)
    save(output/'progress.json', state)
    sizes = []
    for path, frame in zip(paths, frames):
        if not path.is_file() or path.stat().st_size > io.MAX_COPY:
            raise ValueError('Copie absente ou trop grande. / Copy missing or too large.')
        value, size = io.copy_digest(path)
        if value != frame['sha256']:
            raise ValueError('Empreinte de copie différente. / Copy hash differs.')
        sizes.append(size)
        state['copies_verified'].append(frame['frame_id'])
        save(output/'progress.json', state)
    if sum(sizes) > io.MAX_COPY_TOTAL:
        raise ValueError('Budget total des copies dépassé. / Total copy budget exceeded.')
    state.update(phase='loading_pixels', pixels_decoded=None)
    save(output/'progress.json', state)
    images = _load_images(load_frames)
    state.update(phase='replaying', pixels_decoded=True, decoded_frames=len(images))
    save(output/'progress.json', state)

    def progress(result):
        state['latest_replay'] = result
        save(output/'progress.json', state)

    try:
        frozen = replay(images, ids, progress)
    finally:
        del images
    # FR : L'ancien modèle est lu pour comparaison seulement après ce gel.
    # EN: The old model is used for comparison only after this freeze.
    frozen_sha = save(output/'replay.json', frozen)
    state.update(phase='comparing_frozen_results', replay_sha256=frozen_sha)
    save(output/'progress.json', state)
    comparison = compare_saved(frozen, history)
    after_hashes = [io.copy_digest(p)[0] for p in paths]
    copies_unchanged = all(value == f['sha256'] for value, f in zip(after_hashes, frames))
    for path, value in watched.items():
        if io.digest(path) != value:
            raise ValueError('JSON modifié. / JSON changed.')
    pins()
    if io.digest(output/'replay.json') != frozen_sha:
        raise ValueError('Résultat figé modifié. / Frozen result changed.')
    result = dict(schema='gar-bounded-registration-run-1', status='complete' if copies_unchanged else 'input_changed',
        selection=selection, replay=frozen, comparison=comparison, replay_sha256=frozen_sha,
        load_budget=budget, manifest_sha256=expected, source_pins=plan['source_pins'],
        old_contract_unchanged=True, json_inputs_unchanged=True, copies_unchanged=copies_unchanged,
        copy_hashes_before=[f['sha256'] for f in frames], copy_hashes_after=after_hashes,
        registration_passed=frozen['registration_passed'],
        eligible_for_next_step=frozen['registration_passed'] and copies_unchanged,
        execution_authority='REG-10_user_mandate_and_published_plan',
        pixels_decoded=True, decoded_frames=8, new_candidate_search=False, COM01_executed=False,
        clock_qualified=False, absolute_astrometry_qualified=False, historical_results_replaced=False,
        input_kind=contract.get('input_kind', 'private_local_copies'))
    save(output/'result.json', result)
    state.update(phase='complete', eligible_for_next_step=result['eligible_for_next_step'])
    save(output/'progress.json', state)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = run(args.manifest, args.sha256, args.output)
    raise SystemExit(0 if result['eligible_for_next_step'] else 2)
