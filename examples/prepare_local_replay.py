# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Vérifier huit copies locales et sceller un contrat sans le lancer.
EN: Verify eight local copies and seal a contract without running it. Only
selected FITS headers are opened; pixel arrays and external sources are unused.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import warnings

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from astropy.io import fits
from gar.archive_survey import _plain_hdus, _storage_descriptor
from gar.contracts import json_value
from gar.replay_contract import KEYS, DEFAULTS, resolve_copies, check_header, assemble_contract
from gar.window_readiness import assess_window
from gar.workset import no_links

MAX_JSON = 8 * 1024**2
MAX_JSON_TOTAL = 32 * 1024**2
MAX_COPY = 32 * 1024**2
MAX_COPY_TOTAL = 256 * 1024**2
OLD_SOURCES = {'src/gar/window_readiness.py', 'src/gar/registration.py',
    'src/gar/catalogue_pairing.py', 'src/gar/controlled_registration.py',
    'src/gar/local_star_selection.py', 'src/gar/workset.py', 'src/gar/archive_processing.py'}
SOURCES = OLD_SOURCES | {'src/gar/replay_contract.py', 'src/gar/contracts.py', 'src/gar/archive_survey.py'}
KINDS = ('readiness', 'readiness_manifest', 'checkpoint', 'window')


def digest(path):
    """FR : Empreinte en flux des sources et JSON. EN: Streaming source and JSON hash."""
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def local(value, suffixes=None):
    """FR : Refuser les chemins externes avant toute inspection.
    EN: Reject foreign paths before any filesystem inspection. Check parents
    for links from the root before touching a child path.
    """
    p = Path(value)
    if not p.is_absolute():
        p = ROOT / p
    p = Path(os.path.abspath(p))
    if (not p.is_relative_to(ROOT / 'local') or suffixes is not None and p.suffix.lower() not in suffixes
            or not no_links(p)):
        raise ValueError('Chemin local sans lien requis. / Local path without links required.')
    return p


def unique_object(items):
    """FR : Refuser les clés répétées. EN: Reject duplicate keys."""
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('Clé JSON répétée. / Duplicate JSON key.')
        result[key] = value
    return result


def copy_digest(path):
    """FR : Limiter aussi la lecture si le fichier grandit entre deux contrôles.
    EN: Bound reads if a file grows between checks. Hash raw bytes, never
    decode image values. The scientific cap is unaffected by this I/O guard.
    """
    result = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        while block := stream.read(1024**2):
            size += len(block)
            if size > MAX_COPY:
                raise ValueError('Copie trop grande. / Copy too large.')
            result.update(block)
    return result.hexdigest(), size


def header_snapshot(path):
    """FR : Une ouverture FITS, sans accéder à `.data`.
    EN: One FITS open without accessing `.data`. Reuse historical structural
    validation, then check the padded byte extent without decoding its values.
    """
    with warnings.catch_warnings(record=True) as notes:
        warnings.simplefilter('always')
        with _plain_hdus(path, decode=False) as hdus:
            hdu = hdus[0]
            if type(hdu) is not fits.PrimaryHDU:
                raise ValueError('HDU primaire standard requis. / Standard primary HDU required.')
            _storage_descriptor(hdu)
            header = hdu.header
            keywords = [card.keyword for card in header.cards]
            if any(keywords.count(key) > 1 for key in KEYS):
                raise ValueError('Carte pertinente répétée. / Repeated relevant card.')
            values = {key: json_value(header.get(key, DEFAULTS.get(key))) for key in KEYS}
            bitpix = values['BITPIX']
            if type(bitpix) is not int or bitpix not in (8, 16, 32, 64, -32, -64):
                raise ValueError('BITPIX standard requis. / Standard BITPIX required.')
            payload = values['NAXIS1'] * values['NAXIS2'] * abs(bitpix) // 8
            required_size = hdu.fileinfo()['datLoc'] + ((payload + 2879) // 2880) * 2880
            if path.stat().st_size < required_size:
                raise ValueError('Données tronquées. / Truncated data.')
    return values, required_size, [str(note.message) for note in notes]


def run(manifest, expected, output):
    """FR : Préserver ordre et empreintes, sans solution de remplacement.
    EN: Preserve order and hashes without fallback. On copy or header failure,
    retain a blocked report and omit the contract; never choose a new window.
    """
    manifest, output = local(manifest, {'.json'}), local(output)
    if output.exists() or manifest.stat().st_size > 1024**2 or digest(manifest) != expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan = json.loads(manifest.read_bytes(), object_pairs_hook=unique_object)
    if (plan.get('schema') != 'gar-reg09-input-1' or set(plan.get('source_pins', {})) != SOURCES
            or not isinstance(plan.get('worksets'), list) or len(plan['worksets']) != 2):
        raise ValueError('Contrat source REG-09 requis. / REG-09 source contract required.')
    watched, total = {manifest: expected}, 0

    def source_pins():
        for name, value in plan['source_pins'].items():
            if digest(ROOT / name) != value:
                raise ValueError('Source modifiée. / Source changed.')

    def read(path, value):
        nonlocal total
        p = local(path, {'.json'})
        with p.open('rb') as stream:
            raw = stream.read(MAX_JSON + 1)
        total += len(raw)
        if len(raw) > MAX_JSON or total > MAX_JSON_TOTAL or hashlib.sha256(raw).hexdigest() != value:
            raise ValueError('JSON différent ou trop grand. / Changed or oversized JSON.')
        watched[p] = value
        return json.loads(raw, object_pairs_hook=unique_object)

    source_pins()
    data = {kind: read(plan[kind + '_path'], plan[kind + '_sha256']) for kind in KINDS}
    prior, previous_plan = data['readiness'], data['readiness_manifest']
    selection = prior.get('proposed_selection')
    old_pins = {k: plan['source_pins'][k] for k in OLD_SOURCES}
    if (prior.get('schema') != 'gar-window-readiness-1' or prior.get('status') != 'preparatory_selection'
            or prior.get('manifest_sha256') != plan['readiness_manifest_sha256']
            or prior.get('source_pins') != old_pins or previous_plan.get('source_pins') != old_pins
            or previous_plan.get('schema') != 'gar-reg08-input-1'
            or selection != plan['selection']):
        raise ValueError('Sélection ou provenance différente. / Changed selection or provenance.')
    contexts = [c for c in previous_plan['contexts'] if c['context'] == selection['context']]
    if len(contexts) != 1:
        raise ValueError('Contexte unique requis. / Unique context required.')
    context = contexts[0]
    references = [w for w in context['windows'] if w['window_id'] == selection['window_id']]
    cp = local(plan['checkpoint_path'], {'.json'})
    if (len(references) != 1 or local(context['checkpoint_path'], {'.json'}) != cp
            or context['checkpoint_sha256'] != plan['checkpoint_sha256']
            or local(references[0]['path'], {'.json'}) != local(plan['window_path'], {'.json'})
            or references[0]['sha256'] != plan['window_sha256']):
        raise ValueError('Fenêtre scellée différente. / Sealed window differs.')
    record = data['checkpoint']['completed_windows'][selection['window_id']]
    if (data['checkpoint'].get('survey_version') != '1.0' or record['sha256'] != plan['window_sha256']
            or local(cp.parent / record['path'], {'.json'}) != local(plan['window_path'], {'.json'})):
        raise ValueError('Lien checkpoint incohérent. / Inconsistent checkpoint link.')
    window = data['window']
    if (any(window.get(k) != selection[k] for k in ('window_id', 'session_id', 'frame_ids'))
            or not assess_window(window, selection['context'])['eligible_for_preparation']):
        raise ValueError('Preuves enregistrées incohérentes. / Inconsistent saved evidence.')
    worksets = [dict(path=str(local(w['path'], {'.json'})), document=read(w['path'], w['sha256']))
                for w in plan['worksets']]
    resolved = resolve_copies(selection, worksets)
    fields = ('frame_id', 'path', 'sha256', 'hdu', 'workset_path', 'workset_file_index')
    if plan['frames'] != [{key: f[key] for key in fields} for f in resolved]:
        raise ValueError('Copies différentes du manifeste. / Copies differ from manifest.')
    # FR : Vérifier toutes les frontières avant d'ouvrir la première copie.
    # EN: Check all path boundaries before opening the first copy.
    paths = [local(f['path'], {'.fit', '.fits', '.fts'}) for f in resolved]
    sizes = [p.stat().st_size if p.is_file() else 0 for p in paths]
    if sum(sizes) > MAX_COPY_TOTAL:
        raise ValueError('Budget total des copies dépassé. / Total copy budget exceeded.')
    frames = []
    for f, path, size in zip(resolved, paths, sizes):
        row = dict(frame_id=f['frame_id'], path=str(path), sha256=f['sha256'], hdu=0,
            workset_path=f['workset_path'], aliases=f['aliases'], reasons=[], header_opened=False)
        try:
            if not path.is_file() or not 0 < size <= MAX_COPY:
                raise ValueError('Copie absente ou trop grande. / Copy missing or too large.')
            before, actual_size = copy_digest(path)
            row.update(sha256_before=before, size_bytes=actual_size)
            if before != f['sha256']:
                raise ValueError('Empreinte de copie différente. / Copy hash differs.')
            row['header_opened'] = True
            values, minimum_size, notes = header_snapshot(path)
            row.update(header=values, minimum_fits_size=minimum_size, warnings=notes)
            row['reasons'].extend(check_header(values, f['cached_header']))
            if notes:
                row['reasons'].append('fits_warnings')
        except (OSError, ValueError, TypeError, KeyError) as error:
            row['reasons'].append(str(error))
        frames.append(row)
    for row, path in zip(frames, paths):
        try:
            after, _ = copy_digest(path)
            row['sha256_after'] = after
            if after != row['sha256']:
                row['reasons'].append('copy_hash_differs_after')
        except (OSError, ValueError) as error:
            row['reasons'].append(str(error))
    result, contract = assemble_contract(selection, frames, plan['source_pins'])
    for p, value in watched.items():
        if digest(p) != value:
            raise ValueError('JSON modifié. / JSON changed.')
    source_pins()
    result.update(manifest_sha256=expected, source_pins=plan['source_pins'],
                  input_kind=plan.get('input_kind', 'private_local_copies'), json_inputs_unchanged=True,
                  copies_unchanged=all(r.get('sha256_before') == r['sha256'] == r.get('sha256_after') for r in frames),
                  fits_header_opens=sum(r['header_opened'] for r in frames),
                  external_source_paths_accessed=False, USB_access=False)
    output.mkdir(parents=True)
    if contract is not None:
        contract.update(preparation_manifest_sha256=expected, input_kind=result['input_kind'])
        raw = (json.dumps(contract, indent=2, allow_nan=False) + '\n').encode('utf-8')
        (output / 'contract.json').write_bytes(raw)
        result['contract_sha256'] = hashlib.sha256(raw).hexdigest()
    (output / 'result.json').write_text(json.dumps(result, indent=2, allow_nan=False) + '\n', 'utf-8')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    result = run(args.manifest, args.sha256, args.output)
    raise SystemExit(0 if result['status'] == 'ready_for_future_replay' else 2)
