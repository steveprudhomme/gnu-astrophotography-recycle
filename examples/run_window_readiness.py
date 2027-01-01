# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Inventaire JSON borné, sans suivre un chemin d'observation.
EN: Bounded JSON inventory without following observation paths. Use the
external resource guard. Oversized and absent reports remain explicitly unread.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.window_readiness import catalogue_index, assess_window, summarize_windows
from gar.workset import no_links

MAX_REPORT = 8 * 1024**2
MAX_TOTAL = 64 * 1024**2
MAX_WINDOWS = 512
SOURCES = {'src/gar/window_readiness.py', 'src/gar/registration.py',
           'src/gar/catalogue_pairing.py', 'src/gar/controlled_registration.py',
           'src/gar/local_star_selection.py', 'src/gar/workset.py',
           'src/gar/archive_processing.py'}


def digest(path):
    """FR : Empreinte en flux. EN: Streaming hash without decoding images."""
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def safe(value):
    """FR : Refuser hors du dossier local avant toute inspection de fichier.
    EN: Reject outside local before any filesystem inspection. Parent links
    are checked from the root before resolving any child path.
    """
    path = Path(value)
    if not path.is_absolute():
        path = ROOT / path
    path = Path(os.path.abspath(path))
    if path.suffix.lower() != '.json' or not path.is_relative_to(ROOT / 'local') or not no_links(path):
        raise ValueError('JSON local sans lien requis. / Local JSON without links required.')
    return path


def unique_object(items):
    """FR : Refuser une clé répétée. EN: Reject duplicate JSON keys."""
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('Clé répétée. / Duplicate key.')
        result[key] = value
    return result


def run(manifest, expected, output):
    """FR : Lire un rapport à la fois et conserver toutes les exclusions.
    EN: Read one report at a time and retain all exclusions. Selection uses
    saved model evidence only, not catalogue density or moving-object scores.
    """
    manifest = safe(manifest)
    output = Path(output)
    if not output.is_absolute():
        output = ROOT / output
    output = Path(os.path.abspath(output))
    if not output.is_relative_to(ROOT / 'local') or not no_links(output) or output.exists():
        raise ValueError('Sortie locale neuve requise. / New local output required.')
    if manifest.stat().st_size > 1024**2 or digest(manifest) != expected:
        raise ValueError('Manifeste refusé. / Manifest refused.')
    plan = json.loads(manifest.read_bytes(), object_pairs_hook=unique_object)
    if (plan.get('schema') != 'gar-reg08-input-1' or set(plan.get('source_pins', {})) != SOURCES
            or not isinstance(plan.get('contexts'), list) or not 1 <= len(plan['contexts']) <= 8):
        raise ValueError('Contrat REG-08 requis. / REG-08 contract required.')
    snapshots, total = {manifest: expected}, 0

    def pins():
        for name, value in plan['source_pins'].items():
            if digest(ROOT / name) != value:
                raise ValueError('Source modifiée. / Source changed.')

    def read(path, expected_sha):
        nonlocal total
        path = safe(path)
        size = path.stat().st_size
        if size > MAX_REPORT or total + size > MAX_TOTAL:
            raise ValueError('Budget JSON dépassé. / JSON budget exceeded.')
        raw = path.read_bytes()
        if len(raw) > MAX_REPORT or total + len(raw) > MAX_TOTAL or hashlib.sha256(raw).hexdigest() != expected_sha:
            raise ValueError('Rapport différent ou trop grand. / Changed or oversized report.')
        total += len(raw)
        snapshots[path] = expected_sha
        return json.loads(raw, object_pairs_hook=unique_object)

    pins()
    catalogues = read(plan['catalogues_path'], plan['catalogues_sha256'])
    provenance = read(plan['catalogue_manifest_path'], plan['catalogue_manifest_sha256'])
    original_pins = {k: plan['source_pins'][k] for k in (
        'src/gar/local_star_selection.py', 'src/gar/registration.py')}
    if provenance.get('source_pins') != original_pins:
        raise ValueError('Source du catalogue incohérente. / Inconsistent catalogue source.')
    cat_index = catalogue_index(catalogues, provenance, plan['catalogue_manifest_sha256'])
    del catalogues, provenance
    entries, contexts = [], set()
    for context in plan['contexts']:
        label = context['context']
        if not isinstance(label, str) or not label or label in contexts:
            raise ValueError('Contexte unique requis. / Unique context required.')
        contexts.add(label)
        checkpoint_path = safe(context['checkpoint_path'])
        checkpoint = read(checkpoint_path, context['checkpoint_sha256'])
        if checkpoint.get('survey_version') != '1.0' or not isinstance(checkpoint.get('completed_windows'), dict):
            raise ValueError('Checkpoint attendu. / Expected checkpoint required.')
        windows = context['windows']
        if (not isinstance(windows, list) or len(windows) != len(checkpoint['completed_windows'])
                or {e['window_id'] for e in windows} != set(checkpoint['completed_windows'])
                or len({e['window_id'] for e in windows}) != len(windows)):
            raise ValueError('Inventaire incomplet. / Incomplete inventory.')
        for entry in windows:
            wid = entry['window_id']
            saved = checkpoint['completed_windows'][wid]
            path = safe(entry['path'])
            linked = safe(checkpoint_path.parent / saved['path'])
            if (path != linked or entry['sha256'] != saved['sha256']
                    or not path.is_relative_to(checkpoint_path.parent / 'windows')):
                raise ValueError('Lien de fenêtre incohérent. / Inconsistent window link.')
            entries.append((label, wid, path, entry['sha256']))
    if len(entries) > MAX_WINDOWS:
        raise ValueError('Trop de rapports. / Too many reports.')
    results = []
    for context, wid, path, expected_sha in sorted(entries):
        item = dict(context=context, window_id=wid, report_path=str(path), report_sha256=expected_sha,
                    eligible_for_preparation=False, file_read=False, digest_verified=False)
        if not path.is_file():
            results.append(dict(item, status='not_read_missing_report'))
            continue
        size = path.stat().st_size
        if size > MAX_REPORT or total + size > MAX_TOTAL:
            results.append(dict(item, status='not_read_size_limit' if size > MAX_REPORT else 'not_read_total_budget',
                                size_bytes=size))
            continue
        window = read(path, expected_sha)
        if not isinstance(window, dict) or window.get('window_id') != wid:
            raise ValueError('Identité de rapport différente. / Report identity differs.')
        try:
            assessed = assess_window(window, context, cat_index)
        except ValueError as error:
            assessed = dict(status='malformed_window', reason=str(error), eligible_for_preparation=False)
        results.append(dict(item, **{k: v for k, v in assessed.items() if k not in item},
                            eligible_for_preparation=assessed['eligible_for_preparation'],
                            file_read=True, digest_verified=True))
        del window
    result = summarize_windows(results)
    pins()
    for path, value in snapshots.items():
        if digest(path) != value:
            raise ValueError('Entrée modifiée. / Input changed.')
    result.update(input_kind='private_local_json', manifest_sha256=expected,
                  source_pins=plan['source_pins'], read_inputs_unchanged=True,
                  read_json_bytes=total, complete_relative_to_checkpoint_entries=True,
                  unread_reports=sum(not r['file_read'] for r in results),
                  unread_contents_verified=False, no_observation_path_followed=True)
    output.mkdir(parents=True)
    (output / 'result.json').write_text(json.dumps(result, indent=2, allow_nan=False) + '\n', 'utf-8')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    run(args.manifest, args.sha256, args.output)
