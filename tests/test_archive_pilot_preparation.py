# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Préparation fictive sans détection. EN: Synthetic preparation, no search."""
import importlib.util
import json
from pathlib import Path

from astropy.io import fits
import numpy as np
import pytest

from gar.workset import digest

SCRIPT = Path(__file__).resolve().parents[1]/'examples/prepare_archive_pilot.py'
SPEC = importlib.util.spec_from_file_location('pilot_preparation_recipe', SCRIPT)
recipe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(recipe)


def save(path, value):
    path.write_text(json.dumps(value), encoding='utf-8')


@pytest.fixture
def selection(tmp_path):
    base = tmp_path/'local'
    base.mkdir()
    files, frames = [], []
    wp = base/'workset.json'
    for i in range(18):
        path = base/f'fiction-{i:02}.fit'
        fits.writeto(path, np.full((64,64), i, dtype='int16'),
                     fits.Header({'DATE-OBS':f'2025-01-01T00:{i//6:02}:{(i%6)*10:02}',
                                  'EXPTIME':5, 'GARSYNTH':True, 'OBJECT':'fiction'}))
        files.append(dict(source=f'Z:/never-open-source/fiction-{i:02}.fit',
                          local_copy=path.name, sha256_copy=digest(path)))
        frames.append(dict(frame_id=f'old-{i}', local_copy=str(path), sha256=digest(path),
                           workset_path=str(wp), workset_file_index=i, hdu_index=0))
    # FR : Cette entrée non choisie ne doit jamais être ouverte.
    # EN: This unselected entry must never be opened or probed.
    files.append(dict(source='Z:/unselected.fit', local_copy=str(tmp_path/'outside.fit'), sha256_copy='0'*64))
    save(wp, dict(workset_schema_version='1.0', success=True, files=files))
    report = base/'historical.json'
    ids = [f['frame_id'] for f in frames]
    save(report, dict(frames=frames, sessions=[dict(frame_ids=ids)], input_sha256={str(wp):digest(wp)}))
    chosen = base/'selection.json'
    save(chosen, dict(survey_path=str(report), survey_sha256=digest(report), session_ordinal=1, frame_ids=ids))
    return base, chosen, report, wp


def resources(base):
    return dict(disk_free_bytes=10*recipe.GIB, available_physical_bytes=4*recipe.GIB,
                process_peak_measured=False)


def test_exact_selection_no_source_probe_or_pixel_decode(selection, monkeypatch):
    base, chosen, report, wp = selection
    before = {p:digest(p) for p in base.glob('*.fit')}
    original_open, original_stat = Path.open, Path.stat
    def checked_open(path, *args, **kwargs):
        assert 'never-open-source' not in str(path) and path.name != 'outside.fit'
        return original_open(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', checked_open)
    def checked_stat(path, *args, **kwargs):
        assert 'never-open-source' not in str(path) and path.name != 'outside.fit'
        return original_stat(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'stat', checked_stat)
    def no_data(self):
        raise AssertionError('Pixel decoding forbidden / Décodage interdit')
    monkeypatch.setattr(fits.PrimaryHDU, 'data', property(no_data))
    result = recipe.prepare(chosen, base/'prepared', base, resources=resources)
    assert result['ready_for_separate_pilot_plan'] and result['inputs_unchanged']
    assert result['selected_count'] == result['verified_count'] == 18
    assert result['session_count'] == 1 and len(result['windows']) == 4
    assert not result['pixel_arrays_decoded'] and not result['detector_run']
    assert not result['source_paths_accessed'] and not result['network_queries']
    assert all(not f['historical_hash_checked'] for f in result['frames'])
    assert all(digest(p) == h for p,h in before.items())
    assert not list((base/'prepared').rglob('*.fit'))


def test_changed_historical_report_refuses_before_output(selection):
    base, chosen, report, wp = selection
    report.write_text(report.read_text()+' ')
    with pytest.raises(ValueError, match='Rapport'):
        recipe.prepare(chosen, base/'bad', base, resources=resources)
    assert not (base/'bad').exists()


@pytest.mark.parametrize('change', ['order','duplicate','unknown','omit'])
def test_frozen_selection_cannot_silently_change(selection, change):
    base, chosen, report, wp = selection
    config = json.loads(chosen.read_text())
    ids = config['frame_ids']
    if change == 'order': ids.reverse()
    elif change == 'duplicate': ids[1] = ids[0]
    elif change == 'unknown': ids[0] = 'missing'
    else: ids.pop()
    save(chosen, config)
    with pytest.raises(ValueError):
        recipe.prepare(chosen, base/'bad', base, resources=resources)
    assert not (base/'bad').exists()


def test_changed_copy_keeps_its_refusal_and_other_choices(selection):
    base, chosen, report, wp = selection
    (base/'fiction-00.fit').write_bytes(b'changed')
    result = recipe.prepare(chosen, base/'prepared', base, resources=resources)
    assert not result['ready_for_separate_pilot_plan']
    assert len(result['decisions']) == 18 and result['verified_count'] == 17
    assert result['decisions'][0]['status'] == 'refused'
    assert 'Empreinte' in result['decisions'][0]['reason']


@pytest.mark.parametrize('kind', ['disk','memory','unknown_memory'])
def test_insufficient_or_unknown_resource_refuses_passage(selection, kind):
    base, chosen, report, wp = selection
    def constrained(base):
        r = resources(base)
        r[{'disk':'disk_free_bytes','memory':'available_physical_bytes',
           'unknown_memory':'available_physical_bytes'}[kind]] = None if kind == 'unknown_memory' else 1
        return r
    result = recipe.prepare(chosen, base/'prepared', base, resources=constrained)
    assert not result['ready_for_separate_pilot_plan'] and result['inputs_unchanged']
    assert result['verified_count'] == 18


def test_input_change_during_preparation_is_not_announced_unchanged(selection):
    base, chosen, report, wp = selection
    def mutate(base):
        with (base/'fiction-00.fit').open('ab') as stream:
            stream.write(b'changed')
        return resources(base)
    result = recipe.prepare(chosen, base/'prepared', base, resources=mutate)
    assert not result['inputs_unchanged'] and not result['ready_for_separate_pilot_plan']


def test_existing_output_is_preserved(selection):
    base, chosen, report, wp = selection
    out = base/'already-there'
    out.mkdir()
    marker = out/'keep.txt'
    marker.write_text('preserve')
    with pytest.raises(ValueError):
        recipe.prepare(chosen, out, base, resources=resources)
    assert marker.read_text() == 'preserve'


def test_window_header_error_retains_a_refusal_report(selection, monkeypatch):
    base, chosen, report, wp = selection
    def changed_headers(*args, **kwargs):
        raise ValueError('Header changed / En-tête modifié')
    monkeypatch.setattr(recipe, '_preflight_load', changed_headers)
    result = recipe.prepare(chosen, base/'prepared', base, resources=resources)
    assert not result['ready_for_separate_pilot_plan']
    assert len(result['windows']) == 4
    assert all(c['load_preflight']['reason'] == 'header_preflight_error' for c in result['windows'])
    assert (base/'prepared/preparation.json').exists()


def test_disappearing_copy_retains_integrity_failure_report(selection):
    base, chosen, report, wp = selection
    def remove(base):
        (base/'fiction-00.fit').unlink()
        return resources(base)
    result = recipe.prepare(chosen, base/'prepared', base, resources=remove)
    assert not result['ready_for_separate_pilot_plan'] and not result['inputs_unchanged']
    assert any(c['status'] == 'unreadable' for c in result['input_integrity'])
    assert (base/'prepared/preparation.json').exists()
