# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier des descriptions de pixels inventés, sans récupération physique.

Les valeurs attendues utilisent des listes de coordonnées et statistics.median,
indépendamment des masques vectorisés de la recette. Aucune image réelle, aucun
support externe, aucun détecteur ou ajustement nouveau n'est nécessaire.
EN: Check invented-pixel descriptions, not physical recovery. Expected values
use explicit coordinate lists and statistics.median independently from recipe
array masks. No real image, source medium, new detector or fit is required.
"""
import copy
import csv
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import socket
from statistics import median
import uuid

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT/'local/t1-s2c-verification')))
GIB = 1024**3


def _sha(path):
    """FR : Empreinte des octets. EN: Hash retained bytes without modification."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _save(path, value):
    """FR : JSON strict UTF-8. EN: Strict UTF-8 JSON, without nonfinite constants."""
    Path(path).write_text(json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2)+'\n',
                          encoding='utf-8', newline='\n')


@pytest.fixture
def recipe(monkeypatch):
    """FR : Interdire le réseau. EN: Disable networking before importing recipe."""
    def forbidden(*args, **kwargs):
        raise AssertionError('Aucun réseau / No network')
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    monkeypatch.syspath_prepend(str(ROOT/'examples'))
    spec = importlib.util.spec_from_file_location('_test_guided_star_diagnostics', ROOT/'examples/diagnose_guided_stars.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, 'resource_snapshot', lambda path: dict(
        disk_free_bytes=20*GIB, available_memory_bytes=12*GIB))
    return module


@pytest.fixture
def workspace():
    """FR : Garder les preuves, avec destination configurable sur D:.
    EN: Retain evidence; an environment variable can select the scoped D: cache.
    Test data remain invented even when exercising a private-kind schema.
    """
    base = PRIVATE/'fixtures'/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


def _support(position, kind):
    """FR : Énumérer la géométrie entière, avant toute découpe à l'image.
    EN: Enumerate the complete integer geometry before image clipping.
    Use only scalar arithmetic so expected counts do not copy array-mask code.
    """
    x, y = position['x'], position['y']
    if kind == 'window':
        cx, cy = math.floor(x+.5), math.floor(y+.5)
        return [(iy, ix) for iy in range(cy-24, cy+25) for ix in range(cx-24, cx+25)]
    coordinates = []
    radius = 8 if kind == 'core' else 24
    for iy in range(math.ceil(y-radius), math.floor(y+radius)+1):
        for ix in range(math.ceil(x-radius), math.floor(x+radius)+1):
            squared = (ix-x)**2+(iy-y)**2
            if squared <= radius**2 and (kind != 'background' or squared >= 16**2):
                coordinates.append((iy, ix))
    return coordinates


def _expected(image, coordinates, *, background=False, parity=None):
    """FR : Statistiques scalaires de référence. EN: Independent scalar reference statistics."""
    if parity is not None:
        coordinates = [(y,x) for y,x in coordinates if (y%2, x%2) == parity]
    present = [float(image[y,x]) for y,x in coordinates if 0 <= y < image.shape[0] and 0 <= x < image.shape[1]]
    finite = [v for v in present if math.isfinite(v)]
    usable = [v for v in finite if v < 65000]
    result = dict(theoretical_pixel_count=len(coordinates), present_pixel_count=len(present),
                  out_of_image_pixel_count=len(coordinates)-len(present), finite_pixel_count=len(finite),
                  nonfinite_pixel_count=len(present)-len(finite), saturated_pixel_count=sum(v >= 65000 for v in finite),
                  full_support=len(present) == len(coordinates))
    if background:
        level = median(usable) if usable else None
        result.update(usable_pixel_count=len(usable), median_adu=level,
                      mad_adu=median([abs(v-level) for v in usable]) if usable else None)
    else:
        result.update(min_adu=min(finite) if finite else None,
                      median_adu=median(finite) if finite else None, max_adu=max(finite) if finite else None)
    return result


def _compare_stats(observed, expected, *, values=True):
    for name, value in expected.items():
        if not values and name in ('min_adu', 'median_adu', 'max_adu'):
            continue
        assert name in observed, name
        if isinstance(value, float):
            assert observed[name] == pytest.approx(value), name
        else:
            assert observed[name] == value, name


@pytest.mark.parametrize('position', [dict(x=45.25, y=40.75), dict(x=2.25, y=1.75), dict(x=45., y=41.)])
def test_fractional_geometry_counts_and_values_have_independent_expectations(recipe, position):
    yy, xx = np.mgrid[:80, :90]
    image = (100.+10*yy+xx).astype(float)
    image[41,45] = 65000.; image[42,44] = np.nan; image[46,43] = np.inf
    image[60,45] = 65000.; image[20,45] = np.nan
    before = image.copy()
    result = recipe.describe_cutout(image, position, [])
    assert result['status'] == 'described'
    assert result['position'] == position
    assert result['measured_centroid_available'] is False
    _compare_stats(result['window'], _expected(image, _support(position, 'window')), values=False)
    central = _expected(image, _support(position, 'core'))
    background = _expected(image, _support(position, 'background'), background=True)
    _compare_stats(result['core'], central)
    _compare_stats(result['background'], background)
    expected_contrast = central['median_adu']-background['median_adu'] if central['median_adu'] is not None and background['median_adu'] is not None else None
    assert result['contrast_median_adu'] == pytest.approx(expected_contrast) if expected_contrast is not None else result['contrast_median_adu'] is None
    np.testing.assert_array_equal(image, before)


def test_window_rounds_half_ties_up_and_keeps_exclusive_bounds(recipe):
    image = np.arange(80*90).reshape(80,90)
    result = recipe.describe_cutout(image, dict(x=45.5, y=40.5), [])
    assert result['rounded_centre_xy'] == [46, 41]
    assert result['window']['theoretical_bounds_xyxy'] == [22, 17, 71, 66]
    assert result['window']['clipped_bounds_xyxy'] == [22, 17, 71, 66]
    assert result['window']['theoretical_pixel_count'] == 2401


def test_negative_half_tie_is_a_supplied_position_not_a_measured_zero(recipe):
    position = dict(x=-.5, y=10.5)
    image = np.arange(80*90).reshape(80,90)
    result = recipe.describe_cutout(image, position, [])
    assert result['rounded_centre_xy'] == [0, 11]
    assert result['position'] == position
    assert result['window']['theoretical_bounds_xyxy'] == [-24, -13, 25, 36]
    assert result['window']['clipped_bounds_xyxy'] == [0, 0, 25, 36]
    _compare_stats(result['core'], _expected(image, _support(position, 'core')))
    assert result['measured_centroid_available'] is False


def test_circular_boundaries_are_inclusive(recipe):
    image = np.full((81,81), 10.)
    image[40,48] = 65000.
    image[40,56] = 123.
    image[40,64] = 321.
    result = recipe.describe_cutout(image, dict(x=40., y=40.), [])
    assert result['core']['saturated_pixel_count'] == 1
    _compare_stats(result['core'], _expected(image, _support(dict(x=40., y=40.), 'core')))
    _compare_stats(result['background'], _expected(image, _support(dict(x=40., y=40.), 'background'), background=True))


def test_background_mad_is_raw_not_sigma_scaled(recipe):
    yy, xx = np.mgrid[:81, :81]
    image = (xx+2*yy).astype(float)
    position = dict(x=40.25, y=39.75)
    result = recipe.describe_cutout(image, position, [])
    expected = _expected(image, _support(position, 'background'), background=True)
    assert expected['mad_adu'] > 0
    assert result['background']['mad_adu'] == expected['mad_adu']
    assert result['background']['mad_adu'] != pytest.approx(1.4826*expected['mad_adu'])


def test_all_saturated_pixels_are_not_zero_background(recipe):
    result = recipe.describe_cutout(np.full((81,81), 65000.), dict(x=40., y=40.), [])
    assert result['core']['median_adu'] == 65000.
    assert result['core']['saturated_pixel_count'] == result['core']['present_pixel_count']
    assert result['background']['usable_pixel_count'] == 0
    assert result['background']['median_adu'] is None and result['background']['mad_adu'] is None
    assert result['contrast_median_adu'] is None


def test_nonfinite_pixels_remain_missing_values(recipe):
    result = recipe.describe_cutout(np.full((81,81), np.nan), dict(x=40., y=40.), [])
    assert result['core']['finite_pixel_count'] == 0
    assert result['core']['nonfinite_pixel_count'] > 0
    for name in ('min_adu', 'median_adu', 'max_adu'):
        assert result['core'][name] is None
    assert result['background']['usable_pixel_count'] == 0


def test_parities_use_global_native_indices_not_local_stamp_coordinates(recipe):
    yy, xx = np.mgrid[:80,:90]
    image = (100*yy+xx).astype(float)
    position = dict(x=40.25, y=41.75)
    result = recipe.describe_cutout(image, position, [])
    assert len(result['parities']) == 4
    for parity, observed in zip([(0,0),(0,1),(1,0),(1,1)], result['parities']):
        _compare_stats(observed['core'], _expected(image, _support(position,'core'), parity=parity))
        _compare_stats(observed['background'], _expected(image, _support(position,'background'), parity=parity, background=True))
    for kind in ('window','core','background'):
        assert sum(p[kind]['present_pixel_count'] for p in result['parities']) == result[kind]['present_pixel_count']


def test_absent_choice_does_not_fabricate_a_centre_or_catalogue_match(recipe):
    result = recipe.describe_cutout(np.ones((80,90)), None, [[10.,10.]])
    assert result['status'] == 'position_absent'
    assert result['position'] is None
    assert result['window'] is None and result['core'] is None and result['background'] is None
    assert result['parities'] == [] and result['catalogue'] is None
    assert result['measured_centroid_available'] is False


def test_fully_outside_choice_has_no_measured_zero_statistics(recipe):
    result = recipe.describe_cutout(np.ones((80,90)), dict(x=139., y=40.), [])
    assert result['status'] == 'outside_image'
    assert result['window']['present_pixel_count'] == 0
    assert result['window']['clipped_bounds_xyxy'][0] == 90
    assert result['window']['clipped_bounds_xyxy'][2] == 90
    assert result['core']['finite_pixel_count'] == 0
    assert result['core']['median_adu'] is None
    assert result['background']['median_adu'] is None


def test_catalogue_distances_keep_original_index_order_without_association(recipe):
    position = dict(x=40., y=41.)
    points = [[43.,45.], [34.,49.], [40.,41.], [70.,41.]]
    result = recipe.describe_cutout(np.ones((80,90)), position, points)
    assert result['catalogue']['distances_pixels'] == pytest.approx([5.,10.,0.,30.])
    assert result['catalogue']['nearest_distance_pixels'] == 0.
    assert result['catalogue']['indices_in_window'] == [0,1,2]
    assert result['catalogue']['association_performed'] is False


@pytest.mark.parametrize('position', [dict(x=True,y=10), dict(x=10,y=np.nan), dict(x=10000,y=10), dict(x=10,y=10,extra=True)])
def test_invalid_positions_are_refused(recipe, position):
    with pytest.raises(ValueError):
        recipe.describe_cutout(np.ones((80,90)), position, [])


@pytest.mark.parametrize('points', [[[1.,np.nan]], [[1.,2.,3.]], [1.,2.]])
def test_invalid_catalogues_are_not_interpreted_as_detected_objects(recipe, points):
    with pytest.raises(ValueError):
        recipe.describe_cutout(np.ones((80,90)), dict(x=40.,y=40.), points)


def _inputs(recipe, base):
    """FR : Utiliser seulement la démonstration fictive, puis lire son plan.
    EN: Use the synthetic demonstration only, then read its sealed plan.
    Fixture creation is separate from the one-decode diagnostic being tested.
    """
    recipe.make_demo(base/'local/demo', base=base)
    path = base/'local/demo/plan.json'
    return path, json.loads(path.read_text(encoding='utf-8'))


def _no_detector_or_fit(recipe, monkeypatch):
    """FR : Un diagnostic ne doit pas changer ses descriptions en ajustements.
    EN: A diagnostic must not silently turn pixel descriptions into fits.
    """
    def forbidden(*args, **kwargs):
        raise AssertionError('No new detection, centroid or stellar fit')
    monkeypatch.setattr(recipe.S2B, 'detect', forbidden)
    monkeypatch.setattr(recipe.S2B.maths, 'fit_profile', forbidden)
    monkeypatch.setattr(recipe.S2B.maths, 'fit_guided_registration', forbidden)
    monkeypatch.setattr(recipe.S2B.maths, 'rigid_fit', forbidden)


def test_diagnosis_describes_every_label_with_exactly_one_decode_per_image(recipe, workspace, monkeypatch):
    path, plan = _inputs(recipe, workspace)
    original = recipe._read_image
    decoded = []
    def counted(path):
        decoded.append(str(path))
        return original(path)
    monkeypatch.setattr(recipe, '_read_image', counted)
    _no_detector_or_fit(recipe, monkeypatch)
    result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
    assert result['diagnostic_complete'] is True and result['all_inputs_unchanged'] is True
    assert result['spot_count'] == 8*len(plan['labels'])
    assert len(result['frames']) == 8
    assert len(decoded) == len(set(decoded)) == 8
    assert result['all_generated_products_invalidated'] is False
    for frame in result['frames']:
        assert [c['label'] for c in frame['choices']] == plan['labels']
        assert all(c['diagnostic']['measured_centroid_available'] is False for c in frame['choices'])


def test_missing_positions_keep_none_and_reason_in_a_complete_diagnostic(recipe, workspace):
    path, plan = _inputs(recipe, workspace)
    for epoch in plan['epochs']:
        epoch['choices'][0]['position'] = None
        epoch['choices'][0]['reason'] = 'No visible source in this invented frame.'
    _save(path, plan)
    result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
    assert result['diagnostic_complete'] is True
    assert result['spot_count'] == 8*len(plan['labels'])
    for frame in result['frames']:
        choice = frame['choices'][0]
        assert choice['position'] is None and choice['reason']
        assert choice['diagnostic']['status'] == 'position_absent'
        assert choice['diagnostic']['core'] is None
        assert choice['diagnostic']['background'] is None


@pytest.mark.parametrize('kind', ['missing_epoch','duplicate_epoch','missing_label','duplicate_label',
    'absent_without_reason','unknown_key','wrong_preparation_hash','boolean_coordinate'])
def test_bad_choices_are_refused_before_any_pixel_decode(recipe, workspace, monkeypatch, kind):
    path, plan = _inputs(recipe, workspace)
    if kind == 'missing_epoch': plan['epochs'].pop()
    elif kind == 'duplicate_epoch': plan['epochs'][-1]['epoch'] = 0
    elif kind == 'missing_label': plan['labels'][1] = 'OTHER'
    elif kind == 'duplicate_label': plan['labels'][1] = plan['labels'][0]
    elif kind == 'absent_without_reason':
        plan['epochs'][0]['choices'][0].update(position=None, reason='')
    elif kind == 'unknown_key': plan['unexpected'] = True
    elif kind == 'wrong_preparation_hash': plan['preparation']['sha256'] = '0'*64
    elif kind == 'boolean_coordinate': plan['epochs'][0]['choices'][0]['position'] = dict(x=True,y=20.)
    _save(path, plan)
    def forbidden(*args, **kwargs):
        raise AssertionError('Pixel decode preceded complete choice validation')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.diagnose_session(path, workspace/'local/result', base=workspace)


def test_json_duplicates_and_nonfinite_constants_are_rejected(recipe, workspace):
    for index, raw in enumerate(['{"input_kind":"synthetic","input_kind":"private_local_copy"}', '{"value":NaN}']):
        path = workspace/f'local/invalid-{index}.json'
        path.write_text(raw, encoding='utf-8')
        with pytest.raises(ValueError):
            recipe.diagnose_session(path, workspace/f'local/result-{index}', base=workspace)


def test_existing_output_is_preserved(recipe, workspace):
    path, _ = _inputs(recipe, workspace)
    out = workspace/'local/preserved'; out.mkdir()
    (out/'evidence.bin').write_bytes(b'keep original evidence')
    with pytest.raises(ValueError):
        recipe.diagnose_session(path, out, base=workspace)
    assert (out/'evidence.bin').read_bytes() == b'keep original evidence'


def test_external_output_is_refused_without_creating_it(recipe, workspace):
    path, _ = _inputs(recipe, workspace)
    with pytest.raises(ValueError):
        recipe.diagnose_session(path, workspace/'outside-local', base=workspace)
    assert not (workspace/'outside-local').exists()


@pytest.mark.parametrize('resource', [dict(disk_free_bytes=None, available_memory_bytes=12*GIB),
    dict(disk_free_bytes=3*GIB, available_memory_bytes=12*GIB),
    dict(disk_free_bytes=20*GIB, available_memory_bytes=None)])
def test_unknown_or_insufficient_resources_leave_no_decoded_pixels(recipe, workspace, monkeypatch, resource):
    path, _ = _inputs(recipe, workspace)
    monkeypatch.setattr(recipe, 'resource_snapshot', lambda path: resource)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded without known sufficient resources')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
    assert result['diagnostic_complete'] is False and result['status'] == 'partial'
    assert len(result['frames']) == 8
    assert all(not row['pixels_decoded'] for row in result['frames'])


def test_one_decode_failure_keeps_eight_frame_slots_and_partial_status(recipe, workspace, monkeypatch):
    path, plan = _inputs(recipe, workspace)
    original = recipe._read_image
    calls = 0
    def one_failure(path):
        nonlocal calls
        calls += 1
        if calls == 4:
            raise OSError('Injected fictional decode failure')
        return original(path)
    monkeypatch.setattr(recipe, '_read_image', one_failure)
    result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
    assert calls == 8
    assert result['status'] == 'partial' and result['diagnostic_complete'] is False
    assert len(result['frames']) == 8 and len(result['frames'][3]['choices']) == len(plan['labels'])
    assert result['frames'][3]['error']
    assert result['all_inputs_unchanged'] is True


def test_late_csv_write_mutation_invalidates_all_products(recipe, workspace, monkeypatch):
    path, plan = _inputs(recipe, workspace)
    prepared = json.loads((workspace/plan['preparation']['path']).read_text(encoding='utf-8'))
    target = workspace/prepared['frames'][0]['local_copy']
    original = recipe._spots_csv
    changed = False
    def mutating_csv(*args, **kwargs):
        nonlocal changed
        result = original(*args, **kwargs)
        if not changed:
            with target.open('ab') as stream:
                stream.write(b'changed during final output writing')
            changed = True
        return result
    monkeypatch.setattr(recipe, '_spots_csv', mutating_csv)
    result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
    assert result['status'] == 'partial' and result['diagnostic_complete'] is False
    assert result['all_inputs_unchanged'] is False
    assert result['all_generated_products_invalidated'] is True
    assert 'ne pas interpréter' in result['product_interpretation_warning']
    assert 'do not interpret' in result['product_interpretation_warning']


def test_last_copy_hash_is_verified_before_the_first_decode(recipe, workspace, monkeypatch):
    path, plan = _inputs(recipe, workspace)
    prepared = json.loads((workspace/plan['preparation']['path']).read_text(encoding='utf-8'))
    target = workspace/prepared['frames'][-1]['local_copy']
    with target.open('ab') as stream:
        stream.write(b'changed before diagnosis')
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded before checking all eight hashes')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.diagnose_session(path, workspace/'local/result', base=workspace)


def test_changed_initial_preparation_plan_is_refused_before_pixels(recipe, workspace, monkeypatch):
    path, plan = _inputs(recipe, workspace)
    prepared = json.loads((workspace/plan['preparation']['path']).read_text(encoding='utf-8'))
    original_plan = workspace/prepared['preparation_plan']['path']
    with original_plan.open('ab') as stream:
        stream.write(b'\n')
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded before checking original plan pin')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.diagnose_session(path, workspace/'local/result', base=workspace)


def test_late_source_hash_change_invalidates_products_without_editing_code(recipe, workspace, monkeypatch):
    """FR : Simuler un code changé après les médias, sans toucher aux sources.
    EN: Simulate a late code change through snapshots, without editing code.
    """
    path, _ = _inputs(recipe, workspace)
    original = recipe._source_profile
    calls = 0
    changed_name = 'examples/diagnose_guided_stars.py'
    def changing_profile():
        nonlocal calls
        calls += 1
        snapshot = copy.deepcopy(original())
        if calls > 1:
            snapshot['sources'][changed_name] = '0'*64
        return snapshot
    monkeypatch.setattr(recipe, '_source_profile', changing_profile)
    result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
    assert calls == 2
    assert result['data_inputs_unchanged'] is True
    assert result['source_integrity'][changed_name] == 'changed'
    assert result['all_sources_unchanged'] is False
    assert result['all_inputs_unchanged'] is False
    assert result['all_generated_products_invalidated'] is True
    assert result['diagnostic_complete'] is False and result['status'] == 'partial'
    assert 'source_integrity_failed' in result['errors']
    assert result['product_interpretation_warning']


def test_contact_sheet_write_error_remains_partial_with_all_frame_slots(recipe, workspace, monkeypatch):
    """FR : Un média manquant empêche un succès global.
    EN: A missing output medium prevents a complete overall status.
    """
    path, plan = _inputs(recipe, workspace)
    def unavailable(*args, **kwargs):
        raise OSError('Injected fictional contact-sheet write failure')
    monkeypatch.setattr(recipe, '_contact', unavailable)
    result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
    assert result['status'] == 'partial' and result['diagnostic_complete'] is False
    assert result['all_inputs_unchanged'] is True
    assert len(result['frames']) == 8 and result['spot_count'] == 8*len(plan['labels'])
    assert all(frame['pixels_decoded'] for frame in result['frames'])
    assert any('output_write_error' in value for value in result['errors'])


@pytest.mark.parametrize('change', ['old_environment', 'wrong_source', 'false_completion'])
def test_historical_provenance_preserves_versions_but_requires_source_hashes(recipe, workspace, monkeypatch, change):
    """FR : Une ancienne version n'est pas une source altérée.
    EN: Earlier environment provenance is distinct from changed source bytes.
    """
    path, plan = _inputs(recipe, workspace)
    prep_path = workspace/plan['preparation']['path']
    prepared = json.loads(prep_path.read_text(encoding='utf-8'))
    if change == 'old_environment':
        prepared['source_profile']['gar_version'] = '0.0.0-historical-provenance'
    elif change == 'wrong_source':
        name = next(iter(prepared['source_profile']['sources']))
        prepared['source_profile']['sources'][name] = '0'*64
    else:
        prepared['preparation_complete'] = 'false'
    _save(prep_path, prepared)
    plan['preparation']['sha256'] = _sha(prep_path)
    _save(path, plan)
    if change == 'old_environment':
        result = recipe.diagnose_session(path, workspace/'local/result', base=workspace)
        assert result['diagnostic_complete'] is True
        assert result['prepared_source_profile']['gar_version'] == '0.0.0-historical-provenance'
        assert result['previous_environment_reproduced'] is False
    else:
        def forbidden(*args, **kwargs):
            raise AssertionError('Pixel decode preceded valid historical evidence')
        monkeypatch.setattr(recipe, '_read_image', forbidden)
        with pytest.raises(ValueError):
            recipe.diagnose_session(path, workspace/'local/result', base=workspace)


def test_missing_sample_reasons_distinguish_nonfinite_and_saturated_background(recipe):
    """FR : Une statistique absente expose sa cause, sans zéro de remplacement.
    EN: Missing statistics disclose their cause, without fabricated zeros.
    """
    position = dict(x=40., y=40.)
    nonfinite = recipe.describe_cutout(np.full((90,90), np.nan), position, [])
    saturated = recipe.describe_cutout(np.full((90,90), 65000.), position, [])
    assert nonfinite['core']['statistics_unavailable_reason'] == 'no_finite_pixels'
    assert saturated['core']['statistics_unavailable_reason'] is None
    assert saturated['background']['statistics_unavailable_reason'] == 'no_finite_unsaturated_pixels'
    assert saturated['contrast_unavailable_reason'] == 'core_or_background_statistics_unavailable'
    assert recipe.describe_cutout(np.ones((90,90)), None, [])['contrast_unavailable_reason'] == 'position_not_supplied'


def test_linked_plan_is_refused_before_loading_pixels(recipe, workspace, monkeypatch):
    """FR : Refuser un lien réel lorsque le système autorise sa création.
    EN: Reject an actual link when the operating system permits creating it.
    Missing link privileges are reported as a skip, not a passed guard test.
    """
    path, _ = _inputs(recipe, workspace)
    linked = workspace/'local/linked-plan.json'
    try:
        linked.symlink_to(path)
    except OSError as exc:
        pytest.skip('Actual symlink creation unavailable: '+str(exc))
    def forbidden(*args, **kwargs):
        raise AssertionError('A linked plan reached the pixel reader')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.diagnose_session(linked, workspace/'local/result', base=workspace)
