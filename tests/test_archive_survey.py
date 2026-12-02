# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""Synthetic orchestration checks, not validation of a moving-object detector."""
from datetime import datetime, timedelta
import json
from pathlib import Path
import socket

from astropy.io import fits
import numpy as np
import pytest

from gar import archive_survey as survey
from gar.workset import digest


def _save(path, value):
    path.write_text(json.dumps(value), encoding='utf-8')


def make_inputs(base, count=19):
    """Give the pipeline explicit copies, metadata and an unavailable record."""
    inputs = base/'inputs'
    inputs.mkdir()
    copies = inputs/'copies'
    copies.mkdir()
    records, files = [], []
    for index in range(count):
        name = f'frame-{index:03}.fit'
        image = np.zeros((32, 40), dtype=np.int16)+100+index
        image[0, 0] = index
        date = (datetime(2025, 1, 1)+timedelta(seconds=index*20)).isoformat()
        header = fits.Header({'DATE-OBS': date, 'EXPTIME': 10, 'OBJECT': 'fictional',
                              'INSTRUME': 'synthetic', 'FILTER': 'clear'})
        path = copies/name
        fits.writeto(path, image, header)
        source = 'Z:\\unmounted\\archive\\session\\'+name
        files.append(dict(source=source, local_copy='copies/'+name, sha256_copy=digest(path)))
        records.append(dict(path='session/'+name, source_identifier=source, group='session', hdu=0,
            kind='individual_candidate', status='header_read', **dict(header)))
    records.append(dict(path='session/missing.fit', source_identifier='Z:/unmounted/archive/session/missing.fit', group='session', hdu=0,
                        kind='individual_candidate', status='header_read'))
    records.append(dict(path='session/stack.fit', group='session', hdu=0,
                        kind='stacked', status='header_read'))
    ip = inputs/'inventory.json'
    wp = inputs/'workset.json'
    _save(ip, records)
    _save(wp, dict(workset_schema_version='1.0', success=True, files=files))
    return ip, wp


def no_candidates(images, times, frame_ids, *, metadata):
    assert len(images) == len(frame_ids) == len(metadata)
    assert all(im.ndim == 2 for im in images)
    return dict(candidates=[], diagnostics=dict(time_available=times is not None))


def test_c5_declared_synthetic_origin_survives_resume(tmp_path):
    ip, wp = make_inputs(tmp_path, count=3)
    manifest = json.loads(wp.read_text())
    for item in manifest['files']:
        path = wp.parent/item['local_copy']
        fits.setval(path, 'GARSYNTH', value=True)
        item['sha256_copy'] = digest(path)
    _save(wp, manifest)
    output = tmp_path/'synthetic'
    result = run(ip, wp, output, tmp_path)
    assert result['input_kind'] == 'synthetic'
    assert all(f['metadata']['GARSYNTH'] is True for f in result['frames'])
    assert run(ip, wp, output, tmp_path, resume=True)['input_kind'] == 'synthetic'


def test_c5_missing_synthetic_flag_does_not_assert_real_observation(tmp_path):
    ip, wp = make_inputs(tmp_path, count=3)
    assert run(ip, wp, tmp_path/'unknown', tmp_path)['input_kind'] == 'unclassified_local_copies'


def moving_candidate(images, times, frame_ids, *, metadata):
    points = [dict(frame_id=fid, x=float(im[0, 0]+5), y=12.) for im, fid in zip(images, frame_ids)]
    return dict(candidates=[dict(kind='point', points=points)], diagnostics={})


def run(ip, wp, output, base, **kwargs):
    return survey.run_archive_survey(ip, [wp], output, base, detector=kwargs.pop('detector', no_candidates), **kwargs)


def test_accounts_for_every_inventory_record_and_all_window_tails(tmp_path):
    ip, wp = make_inputs(tmp_path)
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert result['status'] == 'complete' and result['inputs_unchanged']
    assert result['summary']['inventory_records'] == 21
    assert result['summary']['inventory_states'] == dict(analysed=19, unavailable=1, unsupported=1)
    assert result['summary']['analysed_unique_frames'] == 19
    assert all(frame['windows'] for frame in result['frames'])
    assert max(len(w['frame_ids']) for w in result['windows']) == 8
    assert result['windows'][-1]['frame_ids'][-1] == result['frames'][-1]['frame_id']
    assert result['summary']['all_inventory_records_accounted_for']
    assert not result['summary']['archive_fully_analysed']
    assert result['summary']['recovery_rate'] is None
    assert result['summary']['false_alert_rate'] is None


def test_matching_never_opens_external_inventory_source_or_network(tmp_path, monkeypatch):
    ip, wp = make_inputs(tmp_path, 4)
    opened = Path.open
    def guarded(path, *args, **kwargs):
        assert not str(path).startswith('Z:'), 'The inventory source must not be probed.'
        return opened(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', guarded)
    monkeypatch.setattr(socket, 'create_connection', lambda *a, **k: pytest.fail('No network allowed'))
    before = {str(p): digest(p) for p in (tmp_path/'inputs').rglob('*') if p.is_file()}
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert result['external_sources_accessed'] is False
    assert result['network_requested'] is False
    assert before == {name: digest(Path(name)) for name in before}


@pytest.mark.parametrize('where', ['workset', 'copy', 'inventory', 'output'])
def test_forbidden_paths_are_rejected_without_filesystem_probe(tmp_path, monkeypatch, where):
    ip, wp = make_inputs(tmp_path, 2)
    external = Path('Z:/forbidden/no-probe.json')
    if where == 'copy':
        data = survey._read(wp)
        data['files'][0]['local_copy'] = str(external)
        _save(wp, data)
    output = tmp_path/'output'
    if where == 'workset': wp = external
    if where == 'inventory': ip = external
    if where == 'output': output = external
    original = Path.is_file
    def guarded(path):
        assert not str(path).startswith('Z:'), 'External filesystem probe'
        return original(path)
    monkeypatch.setattr(Path, 'is_file', guarded)
    with pytest.raises(ValueError, match='local/'):
        run(ip, wp, output, tmp_path)


def test_missing_and_corrupt_copies_are_explicit_not_zero_detections(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    document = survey._read(wp)
    (wp.parent/document['files'][0]['local_copy']).write_bytes(b'broken synthetic copy')
    (wp.parent/document['files'][1]['local_copy']).unlink()
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert len(result['copy_issues']) == 2
    assert result['summary']['analysed_unique_frames'] == 1
    assert result['summary']['inventory_states']['unavailable'] == 3
    assert result['summary']['candidate_count'] == 0


def test_historical_hash_mismatch_is_not_overridden(tmp_path):
    ip, wp = make_inputs(tmp_path, 1)
    data = survey._read(ip)
    data[0]['sha256'] = 'a'*64
    _save(ip, data)
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert result['inventory_records'][0]['reason'] == 'historical_hash_mismatch'
    assert not result['frames']


def test_repeated_workset_and_duplicate_inventory_are_deduplicated(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    data = survey._read(ip)
    data.append(dict(data[0]))
    _save(ip, data)
    result = survey.run_archive_survey(ip, [wp, wp], tmp_path/'output', tmp_path, detector=no_candidates)
    assert len(result['frames']) == 3
    assert result['summary']['inventory_states']['analysed'] == 4
    assert result['inventory_records'][-1]['duplicate_of'] == 'R0000000'


def test_inconsistent_copies_of_one_source_are_refused(tmp_path):
    ip, wp = make_inputs(tmp_path, 2)
    data = survey._read(wp)
    data['files'].append(dict(data['files'][1], source=data['files'][0]['source']))
    _save(wp, data)
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert result['inventory_records'][0]['reason'] == 'ambiguous_local_copies'


def test_partial_profile_coverage_is_preserved(tmp_path):
    ip, wp = make_inputs(tmp_path, 5)
    def partial(images, times, frame_ids, *, metadata):
        return dict(status='partial', candidates=[], diagnostics=dict(point=dict(status='unavailable'), streak=dict(status='complete')))
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=partial)
    assert result['summary']['partial_unique_frames'] == 5
    assert result['summary']['analysed_unique_frames'] == 0
    assert result['windows'][0]['diagnostics']['point']['status'] == 'unavailable'
    assert result['summary']['profile_frame_states'] == dict(point=dict(unavailable=5), streak=dict(complete=5))
    assert all(frame['profile_states']['streak'] == 'complete' for frame in result['frames'])


def test_window_failure_does_not_silently_skip_later_frames(tmp_path):
    ip, wp = make_inputs(tmp_path, 12)
    calls = []
    def fail_first(images, times, frame_ids, *, metadata):
        calls.append(frame_ids)
        if len(calls) == 1:
            raise ValueError('fictitious refusal')
        return no_candidates(images, times, frame_ids, metadata=metadata)
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=fail_first)
    assert [w['status'] for w in result['windows']] == ['refused', 'analysed']
    assert result['summary']['inventory_states'] == dict(refused=4, partial=4, analysed=4, unavailable=1, unsupported=1)
    assert result['frames'][-1]['status'] == 'analysed'


def test_candidates_from_overlapping_windows_have_one_fiche(tmp_path):
    ip, wp = make_inputs(tmp_path, 19)
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=moving_candidate)
    assert result['summary']['candidate_count'] == 1
    candidate = result['candidates'][0]
    assert len(candidate['points']) == 19
    assert candidate['occurrence_count'] == len(result['windows'])
    assert candidate['review_status'] == 'to_review'
    assert candidate['identification']['status'] == 'unidentified'
    assert [point['time_seconds'] for point in candidate['points']] == [20*i for i in range(19)]


def test_window_references_are_not_mixed_when_candidates_are_merged(tmp_path):
    ip, wp = make_inputs(tmp_path, 19)
    def aligned(images, times, frame_ids, *, metadata):
        data = moving_candidate(images, times, frame_ids, metadata=metadata)
        for point in data['candidates'][0]['points']:
            point.update(aligned_x=point['x'], aligned_y=point['y'])
        data['frames_models'] = {fid:dict(rotation_matrix=[[1, 0], [0, 1]], translation_pixels=[0, 0],
                                        reference_frame_id=frame_ids[0]) for fid in frame_ids}
        return data
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=aligned)
    candidate = result['candidates'][0]
    assert len(candidate['points']) == 19
    assert candidate['reference_frame_id'] == result['windows'][0]['frame_ids'][0]
    assert len(candidate['models_by_frame']) == 8
    assert candidate['aligned_display_complete'] is False
    assert all('aligned_x' not in p for p in candidate['points'][8:])


def test_repeated_streak_endpoints_are_reconciled_in_either_order(tmp_path):
    ip, wp = make_inputs(tmp_path, 16)
    def streaks(images, times, frame_ids, *, metadata):
        candidates = []
        for i, fid in enumerate(frame_ids):
            points = [dict(frame_id=fid, x=5., y=10.), dict(frame_id=fid, x=30., y=22.)]
            if i % 2:points.reverse()
            candidates.append(dict(kind='streak', points=points))
        return dict(candidates=candidates, diagnostics={})
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=streaks)
    assert result['summary']['candidate_count'] == 16
    assert all(len(candidate['points']) == 2 for candidate in result['candidates'])
    assert result['summary']['candidate_occurrences'] > 16


def test_modified_copy_during_processing_is_not_certified_unchanged(tmp_path):
    ip, wp = make_inputs(tmp_path, 4)
    def modifies_synthetic_copy(images, times, frame_ids, *, metadata):
        Path(metadata[0]['local_copy']).write_bytes(b'synthetic tampering test')
        return dict(candidates=[], diagnostics={})
    out = tmp_path/'output'
    with pytest.raises(ValueError, match='entrée a changé'):
        run(ip, wp, out, tmp_path, detector=modifies_synthetic_copy)
    report = survey._read(out/'survey.json')
    assert report['status'] == 'interrupted' and report['inputs_unchanged'] is None


def test_unknown_timestamp_keeps_single_frame_search(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    document = survey._read(wp)
    path = wp.parent/document['files'][1]['local_copy']
    with fits.open(path, mode='update') as hdus:
        hdus[0].header['DATE-OBS'] = 'unqualified'
    document['files'][1]['sha256_copy'] = digest(path)
    _save(wp, document)
    result = run(ip, wp, tmp_path/'output', tmp_path)
    single = [w for w in result['windows'] if len(w['frame_ids']) == 1]
    assert len(single) == 1 and single[0]['diagnostics']['time_available'] is False
    assert result['summary']['analysed_unique_frames'] == 3


def test_site_variation_is_recorded_without_a_pixel_veto(tmp_path):
    ip, wp = make_inputs(tmp_path, 4)
    document = survey._read(wp)
    for index, entry in enumerate(document['files']):
        path = wp.parent/entry['local_copy']
        with fits.open(path, mode='update') as hdus:
            hdus[0].header['SITELAT'] = index*.001
        entry['sha256_copy'] = digest(path)
    _save(wp, document)
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert len(result['sessions']) == 1
    assert result['sessions'][0]['declared_site_variants'] == 4
    assert result['summary']['analysed_unique_frames'] == 4
    assert all(frame['clock_qualified'] is False for frame in result['frames'])


def test_interruption_can_resume_completed_windows_without_reanalysis(tmp_path):
    ip, wp = make_inputs(tmp_path, 16)
    calls = []
    def interrupted(images, times, frame_ids, *, metadata):
        calls.append(frame_ids)
        if len(calls) == 2:
            raise KeyboardInterrupt('synthetic interruption')
        return no_candidates(images, times, frame_ids, metadata=metadata)
    out = tmp_path/'output'
    with pytest.raises(KeyboardInterrupt):
        run(ip, wp, out, tmp_path, detector=interrupted)
    assert survey._read(out/'survey.json')['status'] == 'interrupted'
    checkpoint = survey._read(out/'checkpoint.json')
    assert len(checkpoint['completed_windows']) == 1
    result = run(ip, wp, out, tmp_path, detector=interrupted, resume=True)
    assert result['status'] == 'complete'
    assert calls.count(calls[0]) == 1
    assert result['summary']['analysed_unique_frames'] == 16


def test_resume_rejects_a_changed_checkpoint_result(tmp_path):
    ip, wp = make_inputs(tmp_path, 9)
    out = tmp_path/'output'
    run(ip, wp, out, tmp_path)
    window = sorted((out/'windows').glob('*.json'))[0]
    data = survey._read(window)
    data['status'] = 'refused'
    _save(window, data)
    with pytest.raises(ValueError, match='intermédiaire modifié'):
        run(ip, wp, out, tmp_path, resume=True)


@pytest.mark.parametrize('changed', ['inventory', 'workset', 'copy', 'parameters'])
def test_resume_refuses_changed_inputs_or_parameters(tmp_path, changed):
    ip, wp = make_inputs(tmp_path, 9)
    out = tmp_path/'output'
    run(ip, wp, out, tmp_path)
    kwargs = {}
    if changed == 'inventory':
        data = survey._read(ip)
        data[0]['OBJECT'] = 'different'
        _save(ip, data)
    elif changed == 'workset':
        data = survey._read(wp)
        data['extra'] = 'different'
        _save(wp, data)
    elif changed == 'copy':
        copy = next((wp.parent/'copies').glob('*.fit'))
        copy.write_bytes(b'different synthetic content')
    else:
        kwargs['overlap'] = 3
    with pytest.raises(ValueError, match='reprise refusée'):
        run(ip, wp, out, tmp_path, resume=True, **kwargs)


def test_structured_inventory_schema_is_supported(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    rows = survey._read(ip)
    files = []
    for row in rows[:3]:
        name = row['path'].split('/')[-1]
        copy = wp.parent/'copies'/name
        files.append(dict(path=name, status='ok', sha256=digest(copy),
            hdus=[dict(hdu_index=0, kind='image_2d_candidate', metadata=row)]))
    _save(ip, dict(schema_version='1.0', input_root='Z:\\unmounted\\archive\\session', files=files))
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert result['summary']['analysed_unique_frames'] == 3
    assert all(f['historical_hash_checked'] for f in result['frames'])


@pytest.mark.parametrize('window,overlap', [(0, 0), (65, 4), (8, 8), (8, -1), (True, 0)])
def test_invalid_window_policy_is_rejected(tmp_path, window, overlap):
    ip, wp = make_inputs(tmp_path, 1)
    with pytest.raises(ValueError):
        run(ip, wp, tmp_path/'output', tmp_path, window_size=window, overlap=overlap)


@pytest.mark.parametrize('change', ['unknown_frame', 'nonfinite', 'missing_points'])
def test_invalid_processor_candidate_becomes_explicit_window_refusal(tmp_path, change):
    ip, wp = make_inputs(tmp_path, 3)
    def invalid(images, times, frame_ids, *, metadata):
        data = moving_candidate(images, times, frame_ids, metadata=metadata)
        if change == 'unknown_frame':data['candidates'][0]['points'][0]['frame_id'] = 'unknown'
        elif change == 'nonfinite':data['candidates'][0]['points'][0]['x'] = float('nan')
        else:data['candidates'][0]['points'] = []
        return data
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=invalid)
    assert result['windows'][0]['status'] == 'refused'
    assert result['summary']['candidate_count'] == 0


def _structured_collision(ip, wp, *, same_bytes=False):
    """The inventory declares A; verified copies only declare unrelated B."""
    old = survey._read(ip)
    entries = survey._read(wp)['files']
    files = [dict(path='session/'+Path(entry['local_copy']).name, status='ok',
                  sha256=entry['sha256_copy'] if same_bytes else None,
                  hdus=[dict(hdu_index=0, kind='image_2d_candidate', metadata=old[i])])
             for i, entry in enumerate(entries)]
    _save(ip, dict(schema_version='1.0', input_root='Z:/archive-A', files=files))


@pytest.mark.parametrize('same_bytes', [False, True])
def test_c1_wrong_complete_provenance_is_not_analysed(tmp_path, same_bytes):
    ip, wp = make_inputs(tmp_path, 3)
    _structured_collision(ip, wp, same_bytes=same_bytes)
    def must_not_analyse(*args, **kwargs):
        pytest.fail('A copy of another declared origin must never reach analysis.')
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=must_not_analyse)
    assert not result['frames']
    assert result['summary']['analysed_unique_frames'] == 0
    assert not result['summary']['archive_fully_analysed']
    assert all(r['reason'] == 'complete_source_unavailable' for r in result['inventory_records'])


def test_c1_legacy_without_explicit_mapping_is_not_guessed(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    rows = survey._read(ip)
    for row in rows:
        row.pop('source_identifier', None)
    _save(ip, rows)
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert not result['frames']
    assert result['inventory_records'][0]['reason'] == 'source_mapping_required'


def _legacy_mapping(ip, wp):
    rows = survey._read(ip)
    for row in rows:
        row.pop('source_identifier', None)
    _save(ip, rows)
    return {'session/'+Path(entry['local_copy']).name: entry['source']
            for entry in survey._read(wp)['files']}


def test_c1_explicit_legacy_mapping_is_recorded_and_copy_hash_still_checked(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    mapping = _legacy_mapping(ip, wp)
    rows = survey._read(ip)
    rows[0]['sha256'] = 'a'*64
    _save(ip, rows)
    result = run(ip, wp, tmp_path/'output', tmp_path, source_map=mapping)
    assert result['inventory_records'][0]['reason'] == 'historical_hash_mismatch'
    assert result['summary']['analysed_unique_frames'] == 2
    assert all(f['copy_provenance']['match_kind'] == 'explicit_legacy_mapping' for f in result['frames'])
    assert result['parameters']['source_map'] == survey.normalize_source_map(mapping)


def test_c1_mapping_cannot_override_complete_source(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    _structured_collision(ip, wp)
    mapping = {'session/'+Path(e['local_copy']).name:e['source'] for e in survey._read(wp)['files']}
    result = run(ip, wp, tmp_path/'output', tmp_path, source_map=mapping)
    assert not result['frames']
    assert all(r['reason'] == 'source_mapping_conflicts_with_identifier' for r in result['inventory_records'])


def test_c1_changed_mapping_refuses_resume_even_when_copy_bytes_are_identical(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    mapping = _legacy_mapping(ip, wp)
    workset = survey._read(wp)
    alternatives = {key:value.replace('archive', 'archive-other') for key,value in mapping.items()}
    workset['files'] += [dict(e, source=e['source'].replace('archive', 'archive-other'))
                         for e in list(workset['files'])]
    _save(wp, workset)
    output = tmp_path/'output'
    first = run(ip, wp, output, tmp_path, source_map=mapping)
    same = run(ip, wp, output, tmp_path, source_map=mapping, resume=True)
    assert first['signature'] == same['signature']
    with pytest.raises(ValueError, match='reprise refusée'):
        run(ip, wp, output, tmp_path, source_map=alternatives, resume=True)


def test_c1_same_name_two_origins_only_declared_origin_is_read(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    workset = survey._read(wp)
    extras = []
    for entry in list(workset['files']):
        other = wp.parent/('other-'+Path(entry['local_copy']).name)
        fits.writeto(other, np.zeros((32,40),dtype=np.int16)+777,
                     fits.Header({'DATE-OBS':'2025-01-01T00:00:00','EXPTIME':10}))
        extras.append(dict(source=entry['source'].replace('archive','archive-B'),
                           local_copy=other.name, sha256_copy=digest(other)))
    workset['files'] += extras
    _save(wp, workset)
    def only_expected_pixels(images, times, frame_ids, *, metadata):
        assert all(im[0,1] != 777 for im in images)
        return no_candidates(images, times, frame_ids, metadata=metadata)
    result = run(ip, wp, tmp_path/'output', tmp_path, detector=only_expected_pixels)
    assert result['summary']['analysed_unique_frames'] == 3
    assert all(f['copy_provenance']['match_kind'] == 'exact_identifier' for f in result['frames'])


def test_c1_exact_relative_identifiers_need_no_mapping(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    _legacy_mapping(ip, wp)
    workset = survey._read(wp)
    for entry in workset['files']:
        entry['source'] = 'session/'+Path(entry['local_copy']).name
    _save(wp, workset)
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert result['summary']['analysed_unique_frames'] == 3
    assert all(f['copy_provenance']['match_kind'] == 'exact_relative_identifier' for f in result['frames'])


def test_c1_structured_inventory_without_root_can_use_explicit_mapping(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    mapping = _legacy_mapping(ip, wp)
    rows = survey._read(ip)
    files = [dict(path=r['path'],status='ok', hdus=[dict(hdu_index=0,kind='image_2d_candidate',metadata=r)])
             for r in rows[:3]]
    _save(ip,dict(schema_version='1.0',files=files))
    result = run(ip, wp, tmp_path/'output', tmp_path, source_map=mapping)
    assert result['summary']['analysed_unique_frames'] == 3


def test_c1_invalid_complete_identifier_does_not_turn_into_legacy(tmp_path):
    ip, wp = make_inputs(tmp_path, 3)
    rows=survey._read(ip)
    rows[0]['source_identifier']=None
    _save(ip, rows)
    result=run(ip, wp, tmp_path/'output', tmp_path)
    assert result['inventory_records'][0]['reason']=='invalid_source_identifier'
    assert result['summary']['analysed_unique_frames']==2


@pytest.mark.parametrize('path', ['Z:/archive-B/champ/pose.fit', 'Z:pose.fit', '/champ/pose.fit', '../archive-B/pose.fit'])
def test_c1_structured_path_cannot_replace_its_inventory_root(tmp_path, path):
    ip, wp = make_inputs(tmp_path, 1)
    _save(ip,dict(schema_version='1.0',input_root='Z:/archive-A',files=[
        dict(path=path,status='ok',hdus=[dict(hdu_index=0,kind='image_2d_candidate')])]))
    def no_header(*args, **kwargs):
        pytest.fail('Invalid inventory must be refused before any header is read.')
    with pytest.MonkeyPatch.context() as guard:
        guard.setattr(survey, '_header_metadata', no_header)
        with pytest.raises(ValueError):
            run(ip, wp, tmp_path/'output', tmp_path)
    assert not (tmp_path/'output').exists()


def test_c2_native_capacity_is_checked_before_any_pixel_load(tmp_path, monkeypatch):
    ip, wp = make_inputs(tmp_path, 9)
    def forbidden(*args, **kwargs):
        pytest.fail('Pixels reached before the native capacity check.')
    monkeypatch.setattr(survey, '_load_images', forbidden)
    with pytest.raises(ValueError, match='capacité'):
        survey.run_archive_survey(ip, [wp], tmp_path/'output', tmp_path,
                                  window_size=9, overlap=0)


def _header_only_input(tmp_path, width, height):
    ip, wp = make_inputs(tmp_path, 1)
    workset = survey._read(wp)
    copy = wp.parent/workset['files'][0]['local_copy']
    header = fits.getheader(copy)
    header['NAXIS1'], header['NAXIS2'] = width, height
    # No pixel storage or large array is created for this malicious descriptor.
    header.tofile(copy, overwrite=True)
    workset['files'][0]['sha256_copy'] = digest(copy)
    _save(wp, workset)
    return ip, wp


def test_c2_large_header_is_refused_before_pixel_load(tmp_path, monkeypatch):
    ip, wp = _header_only_input(tmp_path, 600_000, 64)
    monkeypatch.setattr(survey, '_load_images', lambda *a, **k: pytest.fail('Oversized pixels read'))
    result = run(ip, wp, tmp_path/'output', tmp_path)
    assert result['windows'][0]['status'] == 'refused'
    assert result['windows'][0]['load_preflight']['reason'] == 'frame_pixel_limit'
    assert result['summary']['analysed_unique_frames'] == 0


def test_c2_native_odd_geometry_is_refused_before_pixel_load(tmp_path, monkeypatch):
    ip, wp = _header_only_input(tmp_path, 65, 64)
    monkeypatch.setattr(survey, '_load_images', lambda *a, **k: pytest.fail('Invalid geometry loaded'))
    result = survey.run_archive_survey(ip, [wp], tmp_path/'output', tmp_path)
    assert result['windows'][0]['load_preflight']['reason'] == 'processor_geometry'
    assert result['summary']['analysed_unique_frames'] == 0


def test_c2_combined_budget_refuses_before_loader_and_keeps_coverage_reason(tmp_path, monkeypatch):
    ip, wp = make_inputs(tmp_path, 4)
    monkeypatch.setattr(survey, '_load_images', lambda *a, **k: pytest.fail('Budget checked too late'))
    result=run(ip,wp,tmp_path/'output',tmp_path,maximum_load_bytes=16*1024*1024)
    assert result['windows'][0]['load_preflight']['reason']=='loading_budget_exceeded'
    assert result['summary']['inventory_states']['refused']==4
    assert result['summary']['analysed_unique_frames']==0
    assert not result['summary']['archive_fully_analysed']
    assert result['inputs_unchanged']


def test_c2_lower_declared_callback_capacity_is_checked_without_reading_inputs(tmp_path):
    def small_callback(*a,**k):pytest.fail('No processing allowed')
    small_callback.archive_load_capabilities={'maximum_frames':2}
    with pytest.raises(ValueError,match='capacité'):
        survey.run_archive_survey(tmp_path/'missing-inventory',[],tmp_path/'out',tmp_path,
                                  window_size=3,overlap=0,detector=small_callback)
    assert not (tmp_path/'out').exists()


def test_c2_budget_is_part_of_resume_signature(tmp_path):
    ip,wp=make_inputs(tmp_path,4)
    output=tmp_path/'output'
    first=run(ip,wp,output,tmp_path)
    again=run(ip,wp,output,tmp_path,resume=True)
    assert first['signature']==again['signature']
    with pytest.raises(ValueError,match='reprise refusée'):
        run(ip,wp,output,tmp_path,resume=True,maximum_load_bytes=257*1024*1024)


def test_c2_capabilities_are_part_of_resume_signature(tmp_path):
    ip,wp=make_inputs(tmp_path,4)
    output=tmp_path/'output'
    def callback(images,times,frame_ids,*,metadata):
        return no_candidates(images,times,frame_ids,metadata=metadata)
    callback.archive_load_capabilities={'maximum_frames':8,'minimum_axis':1}
    run(ip,wp,output,tmp_path,detector=callback)
    callback.archive_load_capabilities={'maximum_frames':8,'minimum_axis':2}
    with pytest.raises(ValueError,match='reprise refusée'):
        run(ip,wp,output,tmp_path,detector=callback,resume=True)


def test_c2_all_headers_are_validated_before_first_pixel_access(tmp_path, monkeypatch):
    ip,wp=make_inputs(tmp_path,3)
    index,_,_=survey._copy_index([wp],tmp_path)
    frames=survey._prepare_records(survey._records(survey._read(ip)),index)
    frames[-1]['dimensions']=[32,42]
    def forbidden(*a,**k):pytest.fail('A pixel array was requested before all headers were checked')
    monkeypatch.setattr(fits.PrimaryHDU,'data',property(forbidden))
    with pytest.raises(ValueError,match='Dimensions'):
        survey._load_images(frames)


def test_c2_revalidation_rejects_changed_header_before_data(tmp_path, monkeypatch):
    ip,wp=make_inputs(tmp_path,1)
    index,_,_=survey._copy_index([wp],tmp_path)
    frames=survey._prepare_records(survey._records(survey._read(ip)),index)
    original=survey._storage_descriptor
    calls=[]
    def changed(hdu):
        result=original(hdu);calls.append(1)
        if len(calls)==2:result['dimensions']=[32,42]
        return result
    monkeypatch.setattr(survey,'_storage_descriptor',changed)
    monkeypatch.setattr(fits.PrimaryHDU,'data',property(lambda *a:pytest.fail('Changed pixels requested')))
    with pytest.raises(ValueError,match='En-tête modifié'):
        survey._load_images(frames)


def test_c2_scaled_pixels_stay_inside_the_preflight_type_allowance(tmp_path):
    ip,wp=make_inputs(tmp_path,1)
    workset=survey._read(wp)
    copy=wp.parent/workset['files'][0]['local_copy']
    with fits.open(copy,mode='update') as hdus:
        hdus[0].header['BSCALE']=2
        hdus[0].header['BZERO']=32768
    workset['files'][0]['sha256_copy']=digest(copy);_save(wp,workset)
    seen=[]
    def callback(images,times,frame_ids,*,metadata):
        seen.append(images[0].dtype.itemsize)
        return no_candidates(images,times,frame_ids,metadata=metadata)
    result=run(ip,wp,tmp_path/'out',tmp_path,detector=callback)
    assert seen and seen[0]<=8
    assert result['windows'][0]['load_preflight']['decoded_bytes']==32*40*8


def test_c2_gzip_wrapper_is_refused_before_the_fits_reader(tmp_path,monkeypatch):
    import gzip
    ip,wp=make_inputs(tmp_path,1)
    workset=survey._read(wp);copy=wp.parent/workset['files'][0]['local_copy']
    copy.write_bytes(gzip.compress(copy.read_bytes()))
    workset['files'][0]['sha256_copy']=digest(copy);_save(wp,workset)
    monkeypatch.setattr(fits,'open',lambda *a,**k:pytest.fail('Compressed wrapper reached FITS reader'))
    result=run(ip,wp,tmp_path/'out',tmp_path)
    assert not result['frames']
    assert result['inventory_records'][0]['reason']=='copy_not_usable'


def test_c2_tiled_compression_is_refused_without_pixel_decode(tmp_path,monkeypatch):
    copy=tmp_path/'compressed.fit'
    fits.HDUList([fits.PrimaryHDU(),fits.CompImageHDU(np.zeros((64,64),dtype=np.int16))]).writeto(copy)
    monkeypatch.setattr(fits.CompImageHDU,'data',property(lambda *a:pytest.fail('Compressed pixels decoded')))
    with pytest.raises(ValueError,match='non compressé'):
        survey._header_metadata(copy,1)


def test_c2_random_groups_header_is_refused_without_any_data_access(tmp_path,monkeypatch):
    copy=tmp_path/'groups.fit'
    header=fits.Header([('SIMPLE',True),('BITPIX',16),('NAXIS',2),('NAXIS1',64),
                        ('NAXIS2',64),('GROUPS',True),('PCOUNT',10),('GCOUNT',2**35)])
    header.tofile(copy)
    assert copy.stat().st_size==2880
    monkeypatch.setattr(fits.GroupsHDU,'data',property(lambda *a:pytest.fail('Group data accessed')))
    with pytest.raises(ValueError,match='standard'):
        survey._header_metadata(copy,0)
