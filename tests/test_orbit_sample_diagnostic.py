# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier onze cas mathématiques inventés, sans propagation orbitale.

Les réponses simples sont écrites indépendamment du diagnostic. Aucun module
orbital, FITS ou catalogue n'est importé ou ouvert par ces tests.
EN: Check eleven invented mathematical cases without orbital propagation.
Simple answers are specified independently. Tests never import an orbital
recipe or open FITS, orbital-element or catalogue data.
"""
import ast
import builtins
import copy
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import socket
import stat
from types import SimpleNamespace

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT/'examples/diagnose_orbit_samples.py'
CASE_IDS = ['base', 'error0_before', 'error0_after', 'error3_before', 'error3_after',
            'error2_before', 'error2_after', 'altitude0_negative', 'y3_nan',
            'x2_nan', 'x2_duplicate_x3']


@pytest.fixture
def recipe(monkeypatch):
    """FR : Refuser les imports astronomiques et le réseau. EN: Forbid astronomy and network."""
    saved_import, saved_open = builtins.__import__, Path.open
    attempted = []
    def checked_import(name, *args, **kwargs):
        if any(part in ('sgp4', 'satellite_recipe', 'astropy', 'astroquery') for part in name.split('.')):
            attempted.append(name)
            raise AssertionError('Astronomy import forbidden / Import astronomique interdit')
        return saved_import(name, *args, **kwargs)
    def checked_open(path, *args, **kwargs):
        assert path.suffix.casefold() not in ('.fit', '.fits', '.fts', '.tle', '.npy')
        return saved_open(path, *args, **kwargs)
    def forbidden_network(*args, **kwargs):
        raise AssertionError('Network forbidden / Réseau interdit')
    monkeypatch.setattr(builtins, '__import__', checked_import)
    monkeypatch.setattr(Path, 'open', checked_open)
    monkeypatch.setattr(socket, 'create_connection', forbidden_network)
    monkeypatch.setattr(socket.socket, 'connect', forbidden_network)
    spec = importlib.util.spec_from_file_location('orbit_sample_mathematical_diagnostic', SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert not attempted
    yield module
    assert not attempted


def cases_by_id(recipe):
    """FR : Conserver l'ordre et les réponses fixées. EN: Preserve planned case identities."""
    return {case['case_id']: case for case in recipe.fixed_cases()}


def contributors_by_index(records, weight_key):
    """FR : Lire les poids sans les recalculer. EN: Read weights without reproducing formulas."""
    return {row['index']: row[weight_key] for row in records}


def stripped_function(path, name):
    """FR : Lire la syntaxe sans importer l'original. EN: Parse original code without importing it."""
    tree = ast.parse(path.read_text(encoding='utf-8'))
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    if node.body and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant):
        if isinstance(node.body[0].value.value, str):
            node.body.pop(0)
    return ast.dump(node, include_attributes=False)


def test_isolated_historical_function_has_identical_ast_without_importing_recipe(recipe):
    """FR : Comparer les instructions conservées. EN: Compare preserved instructions."""
    historical = ROOT/'examples/satellite_recipe/orbit.py'
    before = hashlib.sha256(historical.read_bytes()).hexdigest()
    expected = stripped_function(historical, 'compatible_intervals')
    assert stripped_function(SCRIPT, 'compatible_intervals') == expected
    fidelity = recipe.source_fidelity()
    assert fidelity['isolated_function_ast_equal']
    assert fidelity['function_ast_sha256'] == hashlib.sha256(expected.encode()).hexdigest()
    assert fidelity['original_sha256'] == before
    pipeline = ROOT/'examples/satellite_recipe/pipeline.py'
    assert fidelity['original_pipeline'] == 'examples/satellite_recipe/pipeline.py'
    assert fidelity['pipeline_sha256'] == hashlib.sha256(pipeline.read_bytes()).hexdigest()
    assert hashlib.sha256(historical.read_bytes()).hexdigest() == before


def test_fixed_cases_match_all_eleven_predeclared_arrays_without_tuning(recipe):
    """FR : Vérifier le plan, pas inventer des réponses après calcul. EN: Check the frozen plan."""
    cases = recipe.fixed_cases()
    assert [case['case_id'] for case in cases] == CASE_IDS
    base = cases[0]
    assert base['offsets'] == list(range(-4, 5))
    assert np.array_equal(np.asarray(base['xy'])[:, 0], [-.25, .05, .2, .35, .5, .65, .8, .95, 1.25])
    assert np.array_equal(np.asarray(base['xy'])[:, 1], [-.004, -.003, -.002, -.001, 0., .001, .002, .003, .004])
    assert base['errors'] == [0]*9 and base['altitude_degrees'] == [10.]*9
    assert all(case['exposure_seconds'] == 10. for case in cases)
    named = {case['case_id']:case for case in cases}
    for index in [0, 3, 2]:
        expected_errors = [1 if i == index else 0 for i in range(9)]
        for suffix in ['before', 'after']:
            case = named[f'error{index}_{suffix}']
            assert case['errors'] == expected_errors
            assert case['offsets'] == base['offsets']
            assert case['altitude_degrees'] == base['altitude_degrees']
    assert named['error0_after']['xy'][0][0] == -1.
    assert named['error3_after']['xy'][3][1] == -.1
    assert named['error2_after']['xy'][2] == [.21, -.2]
    assert named['altitude0_negative']['altitude_degrees'][0] == -5.
    assert np.isnan(named['y3_nan']['xy'][3][1])
    assert np.isnan(named['x2_nan']['xy'][2][0])
    assert named['x2_duplicate_x3']['xy'][2][0] == named['x2_duplicate_x3']['xy'][3][0]
    named['error0_before']['xy'][0][0] = -9.
    assert base['xy'][0][0] == -.25


def test_every_planned_case_remains_rankable_with_the_expected_selected_index(recipe):
    """FR : Les onze cas ont au moins trois points classables. EN: All planned cases remain rankable."""
    expected_counts = dict(zip(CASE_IDS, [7, 7, 7, 6, 6, 6, 6, 7, 6, 6, 7]))
    for case in recipe.fixed_cases():
        result = recipe.diagnose_case(case)
        assert result['ranking']['valid_count'] == expected_counts[case['case_id']]
        assert result['ranking']['j'] == 4
        assert result['derivative']['at_index'] == 4
        order = result['interpolation']['sorted_indices']
        assert sorted(order) == list(range(9))
        if case['case_id'] == 'base':
            assert order == list(range(9))
        if case['case_id'] in ['y3_nan', 'x2_nan']:
            assert order[-1] == (3 if case['case_id'] == 'y3_nan' else 2)


def test_base_masks_ranking_direction_and_units_have_independent_simple_answers(recipe):
    """FR : Sept points classés, j=4 et dérivée locale connue. EN: Seven ranked points and j=4."""
    result = recipe.diagnose_case(cases_by_id(recipe)['base'])
    masks = result['masks']
    assert masks['error_ok'] == masks['finite'] == masks['visible'] == [True]*9
    assert masks['on_segment'] == masks['valid'] == [False]+[True]*7+[False]
    assert result['ranking']['valid_count'] == 7 and result['ranking']['j'] == 4
    assert result['ranking']['median_cross_track_arcsec'] == pytest.approx(7.2)
    assert result['ranking']['minimum_cross_track_arcsec'] == 0.
    assert result['derivative']['at_index'] == 4
    assert result['derivative']['vector_degrees_per_second'] == pytest.approx([.15, .001])
    angle = math.degrees(math.atan2(.001, .15))
    assert result['ranking']['orientation_difference_degrees'] == pytest.approx(angle)
    assert result['derivative']['stencil_finite']
    assert not result['scientific_validity_assessed']


def test_base_gradient_uses_two_unfiltered_neighbours_and_zero_centre_weight(recipe):
    """FR : Le voisinage de dérivée n'est pas le masque de classement. EN: Keep masks distinct."""
    result = recipe.diagnose_case(cases_by_id(recipe)['base'])
    weights = contributors_by_index(result['derivative']['contributors'], 'weight_per_second')
    assert weights == {3: -.5, 5: .5}
    assert 4 not in weights
    assert sum(weights.values()) == 0.


def test_base_interpolation_legitimately_uses_samples_outside_the_segment(recipe):
    """FR : Un point extérieur peut encadrer l'entrée. EN: Outside samples can bracket entry."""
    result = recipe.diagnose_case(cases_by_id(recipe)['base'])
    entry, exit_ = result['interpolation']['crossings']
    assert entry['target'] == 0 and exit_['target'] == 1
    assert entry['value_seconds'] == pytest.approx(-19/6)
    assert exit_['value_seconds'] == pytest.approx(19/6)
    assert contributors_by_index(entry['contributors'], 'weight') == pytest.approx({0: 1/6, 1: 5/6})
    assert contributors_by_index(exit_['contributors'], 'weight') == pytest.approx({7: 5/6, 8: 1/6})
    for crossing in [entry, exit_]:
        assert crossing['weights_defined']
        assert sum(row['weight'] for row in crossing['contributors']) == pytest.approx(1.)
    first = entry['contributors'][0]
    assert first['error_ok'] and first['finite'] and first['visible']
    assert not first['on_segment'] and not first['valid']
    historical = result['interpolation']['historical_result']
    assert historical['beginning_timestamp_offset_interval'] == pytest.approx([-41/6, -19/6])
    assert historical['midpoint_timestamp_offset_interval'] == pytest.approx([-11/6, 11/6])
    assert historical['ending_timestamp_offset_interval'] == pytest.approx([19/6, 41/6])


def test_error_sample_zero_changes_interpolation_but_not_ranked_direction(recipe):
    """FR : Garder l'effet et sa portée exacte. EN: Preserve the effect and its exact scope."""
    cases = cases_by_id(recipe)
    before, after = [recipe.diagnose_case(cases[name]) for name in ['error0_before', 'error0_after']]
    assert before['ranking'] == after['ranking']
    assert before['derivative'] == after['derivative']
    assert not after['masks']['error_ok'][0] and not after['masks']['valid'][0]
    assert after['interpolation']['crossings'][0]['value_seconds'] == pytest.approx(-64/21)
    assert after['interpolation']['crossings'][1]['value_seconds'] == pytest.approx(19/6)
    assert before['interpolation']['historical_result'] != after['interpolation']['historical_result']
    support = after['interpolation']['crossings'][0]['contributors']
    assert contributors_by_index(support, 'weight') == pytest.approx({0: 1/21, 1: 20/21})
    assert not support[0]['error_ok']


def test_error_neighbour_three_changes_direction_but_not_crossing_times(recipe):
    """FR : Un voisin exclu du classement peut agir sur la dérivée. EN: Trace neighbour influence."""
    cases = cases_by_id(recipe)
    before, after = [recipe.diagnose_case(cases[name]) for name in ['error3_before', 'error3_after']]
    assert before['ranking']['j'] == after['ranking']['j'] == 4
    assert before['ranking']['median_cross_track_arcsec'] == after['ranking']['median_cross_track_arcsec']
    assert before['interpolation']['historical_result'] == after['interpolation']['historical_result']
    assert after['derivative']['vector_degrees_per_second'] == pytest.approx([.15, .0505])
    assert after['ranking']['orientation_difference_degrees'] == pytest.approx(math.degrees(math.atan2(.0505, .15)))
    neighbour = next(row for row in after['derivative']['contributors'] if row['index'] == 3)
    assert not neighbour['error_ok'] and neighbour['finite'] and neighbour['on_segment']
    assert not neighbour['valid'] and neighbour['weight_per_second'] == -.5


def test_error_two_perturbation_outside_both_supports_has_no_observed_effect(recipe):
    """FR : Conserver aussi le cas sans effet. EN: Preserve a no-effect case too."""
    cases = cases_by_id(recipe)
    before, after = [recipe.diagnose_case(cases[name]) for name in ['error2_before', 'error2_after']]
    assert before['ranking'] == after['ranking']
    assert before['derivative'] == after['derivative']
    assert before['interpolation']['historical_result'] == after['interpolation']['historical_result']
    supports = after['derivative']['contributors']+[row for crossing in after['interpolation']['crossings']
                                                   for row in crossing['contributors']]
    assert 2 not in [row['index'] for row in supports]
    assert after['ranking']['median_cross_track_arcsec'] == pytest.approx(5.4)


def test_visibility_is_distinct_from_error_finitude_and_segment_membership(recipe):
    """FR : L'altitude déclarée ne change pas les coordonnées. EN: Separate declared visibility."""
    cases = cases_by_id(recipe)
    base = recipe.diagnose_case(cases['base'])
    low = recipe.diagnose_case(cases['altitude0_negative'])
    assert low['masks']['error_ok'][0] and low['masks']['finite'][0]
    assert not low['masks']['visible'][0] and not low['masks']['on_segment'][0]
    assert low['ranking'] == base['ranking']
    assert low['derivative'] == base['derivative']
    assert low['interpolation']['historical_result'] == base['interpolation']['historical_result']
    assert not low['interpolation']['crossings'][0]['contributors'][0]['visible']


def test_y_nan_preserves_ieee_projection_and_exposes_nonfinite_direction(recipe):
    """FR : NaN multiplié par zéro reste NaN. EN: Preserve IEEE NaN projection."""
    result = recipe.diagnose_case(cases_by_id(recipe)['y3_nan'])
    assert not result['masks']['finite'][3] and not result['masks']['on_segment'][3]
    assert result['along'][3] is None and result['cross_track_arcsec'][3] is None
    assert result['ranking']['j'] == 4 and result['ranking']['orientation_difference_degrees'] is None
    assert result['derivative']['vector_degrees_per_second'][0] == pytest.approx(.15)
    assert result['derivative']['vector_degrees_per_second'][1] is None
    assert not result['derivative']['stencil_finite']
    assert any('orientation_difference_degrees' in path for path in result['nonfinite_paths'])
    assert not result['interpolation']['preconditions']['along_finite']
    assert all(not crossing['weights_defined'] and not crossing['contributors']
               for crossing in result['interpolation']['crossings'])
    assert result['interpolation']['historical_result'] is not None
    json.dumps(result, allow_nan=False)


def test_x_nan_outside_gradient_support_still_invalidates_interpolation_preconditions(recipe):
    """FR : Une sortie finie ne valide pas les entrées. EN: Finite output is not validation."""
    result = recipe.diagnose_case(cases_by_id(recipe)['x2_nan'])
    assert result['along'][2] is None and result['cross_track_arcsec'][2] is None
    assert not result['masks']['finite'][2]
    assert result['ranking']['j'] == 4
    assert result['derivative']['vector_degrees_per_second'] == pytest.approx([.15, .001])
    assert result['derivative']['stencil_finite']
    assert not result['interpolation']['preconditions']['along_finite']
    assert not result['interpolation']['preconditions']['strictly_increasing_after_sort']
    assert all(not crossing['weights_defined'] for crossing in result['interpolation']['crossings'])
    assert result['interpolation']['historical_result'] is not None
    json.dumps(result, allow_nan=False)


def test_duplicate_along_values_remain_visible_without_claiming_reliable_weights(recipe):
    """FR : Le doublon n'est pas corrigé silencieusement. EN: Do not silently fix duplicates."""
    result = recipe.diagnose_case(cases_by_id(recipe)['x2_duplicate_x3'])
    preconditions = result['interpolation']['preconditions']
    assert preconditions['along_finite']
    assert not preconditions['no_duplicate_along']
    assert not preconditions['strictly_increasing_after_sort']
    assert all(not crossing['weights_defined'] and not crossing['contributors']
               for crossing in result['interpolation']['crossings'])
    assert result['interpolation']['historical_result'] is not None
    assert result['nonfinite_paths'] == []


@pytest.mark.parametrize('exposure', [4., 5.])
def test_isolated_interval_formula_has_simple_independent_boundary_answers(recipe, exposure):
    """FR : Inclure la durée exactement égale au passage. EN: Include exact exposure boundary."""
    result = recipe.compatible_intervals(np.array([-2., 2.]), np.array([0., 1.]), exposure)
    assert result['predicted_field_entry_offset_seconds'] == -2.
    assert result['predicted_field_exit_offset_seconds'] == 2.
    assert result['beginning_timestamp_offset_interval'] == [2.-exposure, -2.]
    assert result['midpoint_timestamp_offset_interval'] == [2.-exposure/2, -2.+exposure/2]
    assert result['ending_timestamp_offset_interval'] == [2., -2.+exposure]


@pytest.mark.parametrize('along,exposure', [([.1, 1.], 10.), ([0., .9], 10.), ([0., 1.], 3.999)])
def test_isolated_formula_preserves_missing_brackets_and_too_short_exposure(recipe, along, exposure):
    """FR : Garder les refus historiques. EN: Preserve historical refusals."""
    assert recipe.compatible_intervals(np.array([-2., 2.]), np.array(along), exposure) is None


def test_exact_segment_endpoints_are_included_and_have_single_sample_weights(recipe):
    """FR : Les bornes zéro et un sont incluses. EN: Zero and one are inclusive boundaries."""
    case = cases_by_id(recipe)['base']
    case['xy'][0][0], case['xy'][-1][0] = 0., 1.
    result = recipe.diagnose_case(case)
    assert result['masks']['on_segment'] == result['masks']['valid'] == [True]*9
    first, last = result['interpolation']['crossings']
    assert contributors_by_index(first['contributors'], 'weight') == {0: 1.}
    assert contributors_by_index(last['contributors'], 'weight') == {8: 1.}
    assert first['value_seconds'] == -4. and last['value_seconds'] == 4.


@pytest.mark.parametrize('index,expected', [(0, {0: -1., 1: 1.}), (8, {7: -1., 8: 1.})])
def test_gradient_edge_support_is_one_sided_with_the_documented_default(recipe, index, expected):
    """FR : Les bords utilisent deux voisins unilatéraux. EN: Default edges are one-sided."""
    masks = {name:np.ones(9, dtype=bool) for name in ['error_ok', 'finite', 'visible', 'on_segment', 'valid']}
    support = recipe._gradient_support(np.arange(-4., 5.), index, masks)
    assert contributors_by_index(support, 'weight_per_second') == expected


def test_nonuniform_time_gradient_weights_reproduce_an_independent_linear_derivative(recipe):
    """FR : Contrôler les unités des poids. EN: Check derivative weight units."""
    offsets = np.array([-4., -3., -2., -1., 1., 2., 3., 4., 5.])
    masks = {name:np.ones(9, dtype=bool) for name in ['error_ok', 'finite', 'visible', 'on_segment', 'valid']}
    support = recipe._gradient_support(offsets, 4, masks)
    weights = contributors_by_index(support, 'weight_per_second')
    assert weights == pytest.approx({3: -1/6, 4: -1/2, 5: 2/3})
    assert sum(weights.values()) == pytest.approx(0.)
    # FR : La dérivée de 2*t - 1 vaut deux, sans réutiliser np.gradient.
    # EN: The derivative of 2*t - 1 is two, without calling np.gradient for the answer.
    assert sum(weight*(2*offsets[index]-1) for index, weight in weights.items()) == pytest.approx(2.)


@pytest.mark.parametrize('change', ['duplicate_time', 'nan_time', 'short_xy'])
def test_invalid_time_coordinates_or_shapes_raise_instead_of_fabricating_a_trace(recipe, change):
    """FR : Ne pas inventer un tableau manquant. EN: Do not fabricate missing arrays."""
    case = cases_by_id(recipe)['base']
    if change == 'duplicate_time':
        case['offsets'][2] = case['offsets'][1]
    elif change == 'nan_time':
        case['offsets'][2] = float('nan')
    else:
        case['xy'].pop()
    with pytest.raises(ValueError):
        recipe.diagnose_case(case)


def test_all_fixed_cases_are_json_safe_without_changing_the_input_arrays(recipe):
    """FR : Les null documentés ne réécrivent pas les entrées. EN: JSON null does not mutate input."""
    for case in recipe.fixed_cases():
        before = copy.deepcopy(case)
        result = recipe.diagnose_case(case)
        json.dumps(result, allow_nan=False)
        assert np.array_equal(np.asarray(case['xy']), np.asarray(before['xy']), equal_nan=True)
        assert case['errors'] == before['errors']
        assert case['offsets'] == before['offsets']


@pytest.fixture
def local_output(recipe, tmp_path, monkeypatch):
    """FR : Isoler les écritures, avec preuve AST déjà vérifiée. EN: Isolate output writes."""
    fidelity = recipe.source_fidelity()
    monkeypatch.setattr(recipe, 'ROOT', tmp_path)
    monkeypatch.setattr(recipe, 'source_fidelity', lambda: copy.deepcopy(fidelity))
    return tmp_path/'local'/'diagnostic'


def test_diagnostic_writes_exactly_eleven_cases_and_ninety_nine_sample_rows(recipe, local_output):
    """FR : Sauvegarder les cas sans calcul astronomique. EN: Save cases without astronomy."""
    result = recipe.diagnose(local_output)
    assert result['case_count'] == len(result['cases']) == 11
    assert [case['case_id'] for case in result['cases']] == CASE_IDS
    assert not result['astronomical_calculations_performed']
    assert not result['historical_sources_modified'] and not result['real_impact_assessed']
    encoded = (local_output/'diagnostic.json').read_text(encoding='utf-8')
    assert json.loads(encoded) == result
    json.dumps(result, allow_nan=False)
    with (local_output/'samples.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 99
    pairs = {(row['before'], row['after']):row for row in result['comparisons']}
    first = pairs['error0_before', 'error0_after']
    assert first['historical_interval_changed'] and not first['observed_direction_changed']
    third = pairs['error3_before', 'error3_after']
    assert not third['historical_interval_changed'] and third['observed_direction_changed']
    second = pairs['error2_before', 'error2_after']
    assert not second['historical_interval_changed'] and not second['observed_direction_changed']
    assert all(row['finite_outputs_are_not_validation'] for row in pairs.values())


def test_existing_output_is_preserved(recipe, local_output):
    """FR : Ne pas remplacer une preuve existante. EN: Preserve an existing report."""
    local_output.mkdir(parents=True)
    marker = local_output/'keep.txt'
    marker.write_text('preserve', encoding='utf-8')
    with pytest.raises(ValueError):
        recipe.diagnose(local_output)
    assert marker.read_text(encoding='utf-8') == 'preserve'


def test_output_outside_local_is_rejected(recipe, local_output, tmp_path):
    """FR : Garder les sorties sous local/. EN: Keep outputs beneath local/."""
    outside = tmp_path/'outside'
    with pytest.raises(ValueError):
        recipe.diagnose(outside)
    assert not outside.exists()


def test_ast_mismatch_prevents_output_instead_of_changing_the_historical_formula(recipe, local_output, monkeypatch):
    """FR : Refuser une copie divergente. EN: Reject a divergent historical copy."""
    monkeypatch.setattr(recipe, 'source_fidelity', lambda: dict(isolated_function_ast_equal=False))
    with pytest.raises(ValueError):
        recipe.diagnose(local_output)
    assert not local_output.exists()


@pytest.mark.parametrize('kind', ['symlink', 'junction'])
@pytest.mark.parametrize('where', ['local_root', 'parent', 'target'])
def test_link_or_reparse_component_is_refused_before_resolution_or_writing(recipe, local_output,
                                                                          monkeypatch, kind, where):
    """FR : Simuler les liens sans support externe. EN: Simulate reparse points without a device."""
    output = local_output.parent/'nested'/'diagnostic'
    linked = {'local_root': local_output.parent, 'parent': output.parent, 'target': output}[where]
    saved_lstat, saved_open = Path.lstat, Path.open
    metadata = SimpleNamespace(st_mode=stat.S_IFLNK if kind == 'symlink' else stat.S_IFDIR,
                               st_file_attributes=0 if kind == 'symlink' else stat.FILE_ATTRIBUTE_REPARSE_POINT)
    def simulated_lstat(path, *args, **kwargs):
        return metadata if path == linked else saved_lstat(path, *args, **kwargs)
    def forbidden_resolution(path, *args, **kwargs):
        raise AssertionError('Link checks must precede resolution / Vérifier avant résolution')
    def checked_open(path, *args, **kwargs):
        assert output not in path.parents
        return saved_open(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'lstat', simulated_lstat)
    monkeypatch.setattr(Path, 'resolve', forbidden_resolution)
    monkeypatch.setattr(Path, 'open', checked_open)
    with pytest.raises(ValueError, match='[Ll]inks|junction'):
        recipe.diagnose(output)


def test_external_output_is_rejected_lexically_before_any_probe(recipe, local_output, tmp_path, monkeypatch):
    """FR : La frontière du chemin précède le disque. EN: Check the lexical boundary first."""
    outside = tmp_path/'outside'
    saved_lstat = Path.lstat
    def checked_lstat(path, *args, **kwargs):
        assert path != outside
        return saved_lstat(path, *args, **kwargs)
    def forbidden_resolution(path, *args, **kwargs):
        raise AssertionError('No outside resolution / Aucune résolution extérieure')
    monkeypatch.setattr(Path, 'lstat', checked_lstat)
    monkeypatch.setattr(Path, 'resolve', forbidden_resolution)
    with pytest.raises(ValueError):
        recipe.diagnose(outside)


def test_cli_zero_means_the_synthetic_diagnostic_was_written_not_real_validation(recipe, local_output, capsys):
    """FR : Le code zéro garde ses limites. EN: Keep the limited meaning of exit zero."""
    assert recipe.main(['--output', str(local_output)]) == 0
    summary = json.loads(capsys.readouterr().out)
    assert summary['case_count'] == 11 and not summary['real_impact_assessed']


def test_cli_existing_output_returns_a_nonzero_refusal(recipe, local_output, capsys):
    """FR : Garder l'ancienne sortie intacte. EN: Preserve the old output on refusal."""
    local_output.mkdir(parents=True)
    marker = local_output/'keep.txt'
    marker.write_text('preserve', encoding='utf-8')
    assert recipe.main(['--output', str(local_output)]) != 0
    assert marker.read_text(encoding='utf-8') == 'preserve'
    assert 'stopped' in capsys.readouterr().out
