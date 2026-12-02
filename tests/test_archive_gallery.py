# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""Review artifacts from invented pixels, never private observations."""
from copy import deepcopy
import json
from pathlib import Path

from astropy.io import fits
import numpy as np
from PIL import Image
import pytest

from gar.archive_gallery import write_archive_gallery, _sample
from gar.workset import digest


def test_gallery_budget_refuses_before_pixels_and_output(scene, monkeypatch):
    base, result = scene
    def no_pixels(self):
        raise AssertionError('FR : lecture interdite / EN: pixels must not be read')
    monkeypatch.setattr(fits.PrimaryHDU, 'data', property(no_pixels))
    with pytest.raises(ValueError, match='budget'):
        write_archive_gallery(result, base/'budget', base, maximum_load_bytes=1)
    assert not (base/'budget').exists()


def test_gallery_unsupported_3d_refuses_before_output(scene):
    base, result = scene
    frame = result['frames'][0]
    path = Path(frame['local_copy'])
    fits.writeto(path, np.zeros((3, 160, 160), dtype='uint8'), overwrite=True)
    frame['sha256'] = digest(path)
    with pytest.raises(ValueError, match='2D'):
        write_archive_gallery(result, base/'cube', base)
    assert not (base/'cube').exists()


def test_gallery_checks_all_headers_before_first_pixel(scene, monkeypatch):
    base, result = scene
    frame = result['frames'][-1]
    path = Path(frame['local_copy'])
    header = fits.Header({'SIMPLE': True, 'BITPIX': 16, 'NAXIS': 2,
                          'NAXIS1': 5000, 'NAXIS2': 5000})
    path.write_bytes(header.tostring().encode('ascii'))
    frame['sha256'] = digest(path)
    def no_pixels(self):
        raise AssertionError('No pixels before all preflights / Aucun pixel avant tous les contrôles')
    monkeypatch.setattr(fits.PrimaryHDU, 'data', property(no_pixels))
    with pytest.raises(ValueError, match='frame_pixel_limit'):
        write_archive_gallery(result, base/'oversize', base)
    assert not (base/'oversize').exists()


def test_gallery_budget_is_per_frame_not_sum_of_represented_frames(scene):
    base, result = scene
    # FR : Une pose + copie : 409 600 octets ; quatre poses ne sont pas cumulées.
    # EN: One frame plus transient copy: 409,600 bytes; four frames are not summed.
    budget = 16*1024*1024+409600
    report = write_archive_gallery(result, base/'sequential', base, maximum_load_bytes=budget)
    assert len(report['load_preflights']) == 4
    assert all(p['decision']['estimated_loading_bytes'] == budget for p in report['load_preflights'])


def test_gallery_compressed_wrapper_refuses_before_output(scene):
    base, result = scene
    path = base/'compressed.fit.gz'
    fits.writeto(path, np.zeros((160, 160), dtype='uint8'))
    result['frames'][0].update(local_copy=str(path), sha256=digest(path))
    with pytest.raises(ValueError, match='non compressé'):
        write_archive_gallery(result, base/'compressed-gallery', base)
    assert not (base/'compressed-gallery').exists()


def test_unclassified_gallery_does_not_claim_real_photographs(scene):
    base, result = scene
    result.pop('input_kind')
    write_archive_gallery(result, base/'unclassified', base, media_limit=0)
    text = (base/'unclassified/index.md').read_text(encoding='utf-8')
    assert 'TYPE NON QUALIFIÉ' in text and 'IMAGES RÉELLES' not in text


@pytest.fixture
def scene(tmp_path):
    base = tmp_path/'local'
    base.mkdir()
    frames, points = [], []
    yy, xx = np.mgrid[:160, :160]
    for k in range(4):
        path = base/f'fiction-{k}.fit'
        x, y = 55+3*k, 75+k
        image = 100+np.random.default_rng(k+4).normal(0, 2, xx.shape)
        image += 120*np.exp(-((xx-x)**2+(yy-y)**2)/8)
        fits.writeto(path, image.astype('float32'), fits.Header({'GARSYNTH': True}))
        frames.append(dict(frame_id=f'f{k}', local_copy=str(path), sha256=digest(path),
                           declared_time=f'2025-01-01T00:00:{k*10:02d}', session_id='fiction',
                           pixel_mode='mono', model=dict(rotation_matrix=[[1, 0], [0, 1]],
                                                        translation_pixels=[0., 0.])))
        points.append(dict(frame_id=f'f{k}', x=x, y=y, aligned_x=x, aligned_y=y, time_seconds=k*10.))
    candidate = dict(candidate_id='C1', kind='point', review_status='unreviewed_not_a_discovery',
                     reasons=['Déplacement à examiner'], points=points,
                     velocity_pixels_per_declared_second=[.3, .1],
                     models_by_frame={f['frame_id']: f['model'] for f in frames})
    return base, dict(input_kind='synthetic_demo', frames=frames, candidates=[candidate])


def test_gallery_retains_every_pose_in_gif_sheet_and_text_without_changing_pixels(scene):
    base, result = scene
    before = {f['local_copy']: digest(Path(f['local_copy'])) for f in result['frames']}
    report = write_archive_gallery(result, base/'gallery', base)
    assert report['candidate_count'] == 1 and report['input_hashes_unchanged']
    assert report['synthetic_only'] and report['resampling_display_only']
    entry = report['candidates'][0]
    assert entry['represented_frame_ids'] == ['f0', 'f1', 'f2', 'f3']
    assert entry['aligned_display_available']
    with Image.open(base/'gallery'/entry['gif']) as gif:
        assert gif.n_frames == 4
    with Image.open(base/'gallery'/entry['sheet']) as sheet:
        assert sheet.width == 3*416 and sheet.height == 2*268
    text = (base/'gallery'/entry['report']).read_text(encoding='utf-8')
    assert all(f['declared_time'] in text and f['sha256'] in text for f in result['frames'])
    assert all(digest(Path(p)) == sha for p, sha in before.items())
    assert 'non identifié' in text and 'aucune découverte' in text
    stored = json.loads((base/'gallery/gallery.json').read_text())
    assert stored['figures_sha256'][entry['gif']] == digest(base/'gallery'/entry['gif'])


def test_isolated_trace_is_static_and_missing_registration_is_explicit(scene):
    base, result = scene
    result['candidates'][0]['kind'] = 'streak'
    result['candidates'][0]['points'] = [result['candidates'][0]['points'][0]]
    result['candidates'][0].pop('models_by_frame')
    report = write_archive_gallery(result, base/'trace', base)
    entry = report['candidates'][0]
    assert entry['gif'] is None and not entry['aligned_display_available']
    assert not list((base/'trace').glob('*.gif'))
    assert (base/'trace'/entry['sheet']).exists()


def test_empty_gallery_does_not_claim_empty_sky(scene):
    base, result = scene
    result['candidates'] = []
    report = write_archive_gallery(result, base/'empty', base)
    assert report['candidate_count'] == 0
    text = (base/'empty/index.md').read_text(encoding='utf-8')
    assert 'domaine effectivement examiné' in text
    assert 'ne prouve pas' in text


def test_changed_copy_and_unknown_frame_refused_before_creating_output(scene):
    base, result = scene
    original = deepcopy(result)
    result['frames'][0]['sha256'] = '0'*64
    with pytest.raises(ValueError, match='Empreinte'):
        write_archive_gallery(result, base/'bad', base)
    assert not (base/'bad').exists()
    original['candidates'][0]['points'][0]['frame_id'] = 'missing'
    with pytest.raises(ValueError, match='inconnue'):
        write_archive_gallery(original, base/'bad', base)


def test_external_paths_refused_before_any_read(scene, monkeypatch):
    base, result = scene
    external = base.parent/'do-not-read.fit'
    result['frames'][0]['local_copy'] = str(external)
    original = Path.open
    def checked_open(path, *args, **kwargs):
        assert path != external
        return original(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', checked_open)
    with pytest.raises(ValueError, match='local'):
        write_archive_gallery(result, base/'external', base)
    with pytest.raises(ValueError, match='local'):
        write_archive_gallery(result, base.parent/'outside', base)


def test_html_escapes_labels_and_uses_safe_artifact_names(scene):
    base, result = scene
    result['candidates'][0]['candidate_id'] = '<script>alert(1)</script>/../../bad'
    result['candidates'][0]['reasons'] = ['<img src=x onerror=alert(1)>']
    write_archive_gallery(result, base/'escaped', base)
    html = (base/'escaped/index.html').read_text(encoding='utf-8')
    assert '<script>' not in html and '<img src=x' not in html
    assert '&lt;script&gt;' in html
    assert (base/'escaped/candidate-0001.md').exists()


def test_inverse_rigid_sampling_and_invalid_model():
    image = np.indices((100, 100))[1].astype(float)
    bounds = (np.array([30., 30.]), 10.)
    identity = dict(rotation_matrix=[[1, 0], [0, 1]], translation_pixels=[0, 0])
    translated = dict(rotation_matrix=[[1, 0], [0, 1]], translation_pixels=[2, 0])
    assert np.allclose(_sample(image, bounds, identity)-_sample(image, bounds, translated), 2.)
    invalid = dict(rotation_matrix=[[2, 0], [0, 1]], translation_pixels=[0, 0])
    with pytest.raises(ValueError, match='rigide'):
        _sample(image, bounds, invalid)


def test_existing_output_and_nonfinite_positions_refused(scene):
    base, result = scene
    target = base/'exists'
    target.mkdir()
    with pytest.raises(ValueError, match='nouveau'):
        write_archive_gallery(result, target, base)
    result['candidates'][0]['points'][0]['x'] = float('nan')
    with pytest.raises(ValueError, match='finies'):
        write_archive_gallery(result, base/'bad', base)


def test_zero_media_preserves_all_measures_without_reading_pixels_or_hashing_copies(scene, monkeypatch):
    base, result = scene
    def forbidden(*args, **kwargs):
        raise AssertionError('Une fiche différée ne lit pas ses pixels.')
    monkeypatch.setattr('gar.archive_gallery.fits.open', forbidden)
    monkeypatch.setattr('gar.archive_gallery.digest', forbidden)
    report = write_archive_gallery(result, base/'text-only', base, media_limit=0)
    assert report['candidate_count'] == 1 and report['rendered_candidate_count'] == 0
    assert report['deferred_candidate_count'] == 1 and report['verified_copy_count'] == 0
    entry = report['candidates'][0]
    assert entry['media_status'] == 'deferred' and entry['sheet'] is None
    text = (base/'text-only'/entry['report']).read_text(encoding='utf-8')
    assert 'gar archive-gallery' in text and 'C1' in text
    assert all(f['declared_time'] in text for f in result['frames'])


def test_default_budget_renders_twelve_and_keeps_thirteenth_record(scene):
    base, result = scene
    template = result['candidates'][0]
    result['candidates'] = [dict(deepcopy(template), candidate_id=f'C{k:02d}') for k in range(13)]
    report = write_archive_gallery(result, base/'budget', base)
    assert report['candidate_count'] == 13
    assert report['rendered_candidate_count'] == 12 and report['deferred_candidate_count'] == 1
    assert len(list((base/'budget').glob('candidate-*.md'))) == 13
    assert report['candidates'][-1]['media_status'] == 'deferred'
    assert report['selected_candidate_ids'] == [f'C{k:02d}' for k in range(12)]


def test_requested_candidate_and_all_media_are_explicit(scene):
    base, result = scene
    template = deepcopy(result['candidates'][0])
    template['candidate_id'] = 'C2'
    result['candidates'].append(template)
    chosen = write_archive_gallery(result, base/'chosen', base, candidate_ids=['C2'])
    assert chosen['candidate_count'] == 2 and chosen['selected_candidate_ids'] == ['C2']
    assert chosen['candidates'][0]['media_status'] == 'deferred'
    all_media = write_archive_gallery(result, base/'all', base, media_limit=None)
    assert all_media['rendered_candidate_count'] == 2 and not all_media['deferred_candidate_count']
    with pytest.raises(ValueError, match='inconnu'):
        write_archive_gallery(result, base/'unknown', base, candidate_ids=['missing'])


def test_c3_relative_paths_use_checked_absolute_uri(scene,monkeypatch):
    base,result=scene
    monkeypatch.chdir(base.parent)
    for frame in result['frames']:
        frame['local_copy']=str(Path(frame['local_copy']).relative_to(base.parent))
    report=write_archive_gallery(result,base/'relative',base)
    assert report['input_hashes_unchanged']
    text=(base/'relative'/report['candidates'][0]['report']).read_text(encoding='utf-8')
    for frame in result['frames']:
        assert (base.parent/frame['local_copy']).as_uri() in text


@pytest.mark.parametrize('media_limit',[0,None])
def test_c3_shared_copy_conflicting_hash_refused_before_output(scene,media_limit):
    base,result=scene
    alias=dict(result['frames'][0],frame_id='alias',sha256='0'*64)
    result['frames'].append(alias)
    alternative=deepcopy(result['candidates'][0]);alternative['candidate_id']='C2'
    alternative['points']=[dict(alternative['points'][0],frame_id='alias')]
    result['candidates'].append(alternative)
    with pytest.raises(ValueError,match='Empreinte'):
        write_archive_gallery(result,base/'conflict',base,media_limit=media_limit)
    assert not (base/'conflict').exists()


def test_c3_consistent_alias_is_allowed_and_counts_one_declared_copy(scene):
    base,result=scene
    result['frames'].append(dict(result['frames'][0],frame_id='alias'))
    second=deepcopy(result['candidates'][0]);second['candidate_id']='C2'
    second['points']=[dict(second['points'][0],frame_id='alias')]
    result['candidates'].append(second)
    report=write_archive_gallery(result,base/'consistent',base)
    assert report['verified_copy_count']==4 and report['declared_referenced_copy_count']==4
    assert report['rendered_candidate_count']==2


def test_c3_conflicting_deferred_alias_does_not_read_hashes_or_create_output(scene,monkeypatch):
    base,result=scene
    alias=dict(result['frames'][0],frame_id='alias',sha256='0'*64)
    result['frames'].append(alias)
    second=deepcopy(result['candidates'][0]);second['candidate_id']='C2'
    second['points']=[dict(second['points'][0],frame_id='alias')]
    result['candidates'].append(second)
    monkeypatch.setattr('gar.archive_gallery.digest',lambda *a:pytest.fail('Deferred file hash read'))
    monkeypatch.setattr('gar.archive_gallery.fits.open',lambda *a,**k:pytest.fail('Deferred pixels read'))
    with pytest.raises(ValueError,match='contradictoires'):
        write_archive_gallery(result,base/'deferred-conflict',base,media_limit=0)
    assert not (base/'deferred-conflict').exists()


def test_c3_invalid_declared_hash_refuses_before_output_even_without_media(scene):
    base,result=scene;result['frames'][0]['sha256']='unknown'
    with pytest.raises(ValueError,match='Empreinte'):
        write_archive_gallery(result,base/'invalid-hash',base,media_limit=0)
    assert not (base/'invalid-hash').exists()
