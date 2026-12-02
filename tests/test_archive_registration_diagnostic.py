# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Vérifier le diagnostic sur des rapports entièrement fictifs.

Les nombres testent les portes figées, sans mesure d'étoile ni image réelle.
EN: Check diagnostic decisions using fully synthetic reports.
These numbers exercise frozen gates, not measured stars or real images.
"""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import socket
import subprocess
import sys

import pytest


SCRIPT = Path(__file__).resolve().parents[1]/'examples/diagnose_archive_registration.py'
SPEC = importlib.util.spec_from_file_location('archive_registration_diagnostic_recipe', SCRIPT)
recipe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(recipe)


def passing_model():
    """FR : Définir les six bornes inclusives. EN: Use all six exact boundaries."""
    return dict(rotation_matrix=[[1., 0.], [0., 1.]], translation_pixels=[0., 0.],
                model_usable=True, strict_criteria_passed=True, units='native_pixels',
                metrics=dict(training=dict(matches=20), control=dict(matches=10,
                    median_pixels=.75, p95_pixels=1.5, grid_cells_occupied=6,
                    quadrants_occupied=4)))


def write_json(path, value):
    """FR : Écrire seulement les rapports fictifs. EN: Write synthetic reports only."""
    path.write_text(json.dumps(value, allow_nan=False), encoding='utf-8')


def sha256(path):
    """FR : Identifier les seuls rapports de test. EN: Hash test reports only."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


# FR : Ces valeurs sont écrites indépendamment des constantes du helper.
# EN: These expected values are specified independently of the helper constants.
GATES = {
    'min_training': ('training', 'matches', 20, 'ge'),
    'min_control': ('control', 'matches', 10, 'ge'),
    'median_max_pixels': ('control', 'median_pixels', .75, 'le'),
    'p95_max_pixels': ('control', 'p95_pixels', 1.5, 'le'),
    'min_grid_cells': ('control', 'grid_cells_occupied', 6, 'ge'),
    'required_quadrants': ('control', 'quadrants_occupied', 4, 'eq'),
}


def test_all_six_exact_boundaries_pass_without_scientific_qualification():
    """FR : L'égalité est admise aux six bornes. EN: Equality passes all six gates."""
    model = passing_model()
    before = copy.deepcopy(model)
    result = recipe.assess_model(model)
    assert result['model_state'] == 'assessed'
    assert set(result['gates']) == set(GATES)
    for name, (_, _, required, comparison) in GATES.items():
        gate = result['gates'][name]
        assert gate['status'] == 'pass'
        assert gate['observed'] == gate['required'] == required
        assert gate['comparison'] == comparison
    assert result['computed_strict_criteria_passed'] is True
    assert result['verdict_consistency'] == 'consistent'
    assert model == before
    json.dumps(result, allow_nan=False)


@pytest.mark.parametrize('name,failed', [
    ('min_training', 19), ('min_control', 9), ('median_max_pixels', .750001),
    ('p95_max_pixels', 1.500001), ('min_grid_cells', 5), ('required_quadrants', 3),
])
def test_each_gate_fails_on_its_disallowed_side_without_changing_others(name, failed):
    """FR : Isoler chaque refus numérique. EN: Isolate each numeric refusal."""
    model = passing_model()
    group, metric, _, _ = GATES[name]
    model['metrics'][group][metric] = failed
    model.update(strict_criteria_passed=False, model_usable=False)
    result = recipe.assess_model(model)
    assert result['gates'][name]['status'] == 'fail'
    assert all(g['status'] == 'pass' for key, g in result['gates'].items() if key != name)
    assert result['computed_strict_criteria_passed'] is False
    assert result['verdict_consistency'] == 'consistent'


@pytest.mark.parametrize('name', list(GATES))
def test_missing_metric_is_unknown_not_zero_or_a_proven_failed_gate(name):
    """FR : L'absence reste inconnue. EN: Missing evidence stays unknown."""
    model = passing_model()
    group, metric, _, _ = GATES[name]
    del model['metrics'][group][metric]
    result = recipe.assess_model(model)
    assert result['gates'][name]['status'] == 'unknown'
    assert result['gates'][name]['observed'] is None
    assert result['computed_strict_criteria_passed'] is None
    assert result['verdict_consistency'] == 'unknown'


@pytest.mark.parametrize('value', [float('nan'), float('inf'), -float('inf'), True, '0.25', -1.])
def test_invalid_residual_is_malformed_and_cannot_leak_nonfinite_json(value):
    """FR : Un résidu invalide ne devient pas zéro. EN: Invalid residuals stay invalid."""
    model = passing_model()
    model['metrics']['control']['median_pixels'] = value
    result = recipe.assess_model(model)
    assert result['gates']['median_max_pixels']['status'] == 'malformed'
    assert result['gates']['median_max_pixels']['observed'] is None
    assert result['computed_strict_criteria_passed'] is None
    json.dumps(result, allow_nan=False)


@pytest.mark.parametrize('metrics', [None, {}, {'training': {}}, {'control': {}}])
def test_absent_or_partial_metric_groups_do_not_invent_success(metrics):
    """FR : Conserver les preuves absentes. EN: Preserve absent evidence."""
    model = passing_model()
    if metrics is None:
        del model['metrics']
    else:
        model['metrics'] = metrics
    result = recipe.assess_model(model)
    assert result['computed_strict_criteria_passed'] is None
    assert all(g['observed'] is None for g in result['gates'].values())
    assert result['verdict_consistency'] == 'unknown'


def test_identity_reference_without_metrics_is_not_a_measured_control_success():
    """FR : La référence garde un statut distinct. EN: The reference has its own status."""
    result = recipe.assess_model(dict(reference_identity=True, model_usable=True,
        rotation_matrix=[[1., 0.], [0., 1.]], translation_pixels=[0., 0.], units='native_pixels'))
    assert result['model_state'] == 'reference_identity'
    assert result['computed_strict_criteria_passed'] is None
    assert result['verdict_consistency'] == 'not_applicable'
    assert not any(g['status'] == 'pass' for g in result['gates'].values())


@pytest.mark.parametrize('field', ['strict_criteria_passed', 'model_usable'])
def test_stored_negative_verdict_cannot_conceal_six_passing_gates(field):
    """FR : Signaler sans réécrire le verdict. EN: Report without rewriting a verdict."""
    model = passing_model()
    model[field] = False
    result = recipe.assess_model(model)
    assert result['computed_strict_criteria_passed'] is True
    assert result['verdict_consistency'] == 'inconsistent'
    assert result['reported_'+field] is False and model[field] is False


def test_stored_positive_verdict_cannot_conceal_a_failed_control_gate():
    """FR : Un booléen stocké n'efface pas un échec. EN: Flags cannot hide failure."""
    model = passing_model()
    model['metrics']['control']['matches'] = 9
    result = recipe.assess_model(model)
    assert result['computed_strict_criteria_passed'] is False
    assert result['verdict_consistency'] == 'inconsistent'
    assert result['reported_model_usable'] is True


@pytest.mark.parametrize('field', ['strict_criteria_passed', 'model_usable'])
def test_absent_recorded_flag_stays_missing_even_when_metrics_pass(field):
    """FR : Les indicateurs absents restent absents. EN: Missing flags stay missing."""
    model = passing_model()
    del model[field]
    result = recipe.assess_model(model)
    assert result['reported_'+field] is None
    assert result['recorded_flag_states'][field] == 'missing'


@pytest.mark.parametrize('value', [0, 1, 'true', None])
def test_recorded_flag_requires_a_real_boolean(value):
    """FR : Ne pas convertir un texte en booléen. EN: Do not coerce declared flags."""
    model = passing_model()
    model['strict_criteria_passed'] = value
    result = recipe.assess_model(model)
    assert result['reported_strict_criteria_passed'] is None
    assert result['recorded_flag_states']['strict_criteria_passed'] == 'malformed'


@pytest.mark.parametrize('model', [[], 'not-a-model', 1])
def test_non_object_model_remains_malformed(model):
    """FR : Refuser la forme incorrecte sans inventer un modèle. EN: Keep malformed input."""
    result = recipe.assess_model(model)
    assert result['model_state'] == 'malformed'
    assert result['computed_strict_criteria_passed'] is None
    json.dumps(result, allow_nan=False)


@pytest.mark.parametrize('name,value', [
    ('min_training', True), ('min_training', 20.), ('min_training', -1),
    ('min_control', False), ('min_control', 10.), ('min_control', -1),
    ('min_grid_cells', True), ('min_grid_cells', 6.), ('min_grid_cells', 10),
    ('required_quadrants', True), ('required_quadrants', 4.), ('required_quadrants', 5),
])
def test_counts_require_integers_and_respect_the_grid_domain(name, value):
    """FR : Une grille 3×3 a neuf cellules et quatre quadrants. EN: Respect grid bounds."""
    model = passing_model()
    group, metric, _, _ = GATES[name]
    model['metrics'][group][metric] = value
    result = recipe.assess_model(model)
    assert result['gates'][name]['status'] == 'malformed'
    assert result['gates'][name]['observed'] is None
    assert result['computed_strict_criteria_passed'] is None


def test_declared_exploratory_use_is_not_relabelled_as_strict_success():
    """FR : Le mode faible reste explicite. EN: Opt-in weak use stays explicit."""
    model = passing_model()
    model['metrics']['control']['matches'] = 9
    model.update(strict_criteria_passed=False, model_usable=True, exploratory_only=True)
    result = recipe.assess_model(model)
    assert result['computed_strict_criteria_passed'] is False
    assert result['reported_model_usable'] is True
    assert result['verdict_consistency'] != 'inconsistent'


def test_absent_model_and_explicitly_malformed_metrics_remain_distinct():
    """FR : Distinguer absence et forme erronée. EN: Separate absence from malformed data."""
    absent = recipe.assess_model(None)
    malformed = recipe.assess_model(dict(metrics=None))
    assert absent['model_state'] == 'unknown'
    assert malformed['model_state'] == 'malformed'
    assert absent['computed_strict_criteria_passed'] is None
    assert malformed['computed_strict_criteria_passed'] is None


def test_reference_marker_does_not_bypass_metrics_when_metrics_are_present():
    """FR : Une étiquette ne masque pas les métriques. EN: A label cannot hide metrics."""
    model = passing_model()
    model.update(reference_identity=True, model_usable=False, strict_criteria_passed=False)
    model['metrics']['control']['matches'] = 9
    result = recipe.assess_model(model)
    assert result['model_state'] != 'reference_identity'
    assert result['gates']['min_control']['status'] == 'fail'


@pytest.fixture
def survey_reports(tmp_path):
    """FR : Préparer trois modèles dans des JSON seuls. EN: Create JSON-only models.

    FR : Aucun FITS n'existe ; les chemins de source sont des pièges fictifs.
    EN: No FITS exists; source paths are fictional traps that must never be used.
    """
    base = tmp_path/'local'
    source = base/'frozen'
    windows = source/'windows'
    windows.mkdir(parents=True)
    frame_ids = ['reference', 'accepted', 'refused']
    refused = passing_model()
    refused['metrics']['control']['matches'] = 9
    refused.update(model_usable=False, strict_criteria_passed=False)
    models = dict(reference=dict(reference_identity=True, model_usable=True, units='native_pixels'),
                  accepted=passing_model(), refused=refused)
    window_path = windows/'Wsynthetic.json'
    window = dict(window_id='Wsynthetic', session_id='Ssynthetic', frame_ids=frame_ids,
                  frames_models=models, status='partial', candidates=[])
    write_json(window_path, window)
    survey_path = source/'survey.json'
    survey = dict(survey_version='1.0', program_version='0.17.0a2', status='complete',
        frames=[dict(frame_id=frame_id, local_copy='Z:/never-open-source/'+frame_id+'.fit',
                     inventory_path='Z:/never-open-source/'+frame_id+'.fit', sha256='0'*64)
                for frame_id in frame_ids],
        windows=[dict(window_id='Wsynthetic', session_id='Ssynthetic', frame_ids=frame_ids,
                      result_path=str(window_path), status='partial')],
        summary=dict(local_unique_frames=3, partial_unique_frames=3, candidate_count=0))
    write_json(survey_path, survey)
    return base, survey_path, window_path


@pytest.mark.parametrize('units', ['reduced_pixels', 'arcsec', None, 1])
def test_residual_units_must_be_native_pixels_before_numeric_comparison(units):
    """FR : Ne pas confondre pixels natifs et réduits. EN: Keep coordinate units distinct."""
    model = passing_model()
    model['units'] = units
    result = recipe.assess_model(model)
    for name in ['median_max_pixels', 'p95_max_pixels']:
        assert result['gates'][name]['status'] == 'malformed'
        assert result['gates'][name]['observed'] is None
    assert result['gates']['min_training']['status'] == 'pass'
    assert result['computed_strict_criteria_passed'] is None


def test_missing_residual_units_preserve_unknown_instead_of_assuming_native_pixels():
    """FR : Une unité manquante n'est pas devinée. EN: Do not infer missing units."""
    model = passing_model()
    del model['units']
    result = recipe.assess_model(model)
    assert all(result['gates'][name]['status'] == 'unknown'
               for name in ['median_max_pixels', 'p95_max_pixels'])
    assert result['computed_strict_criteria_passed'] is None


def test_json_only_diagnostic_preserves_inputs_and_separates_reference_from_failures(survey_reports):
    """FR : Une porte échouée n'empêche pas le diagnostic. EN: Failure can be explained."""
    base, source, window_path = survey_reports
    before = {path: sha256(path) for path in [source, window_path]}
    output = base/'diagnostic'
    result = recipe.diagnose_survey(source, output, local_root=base)
    coverage = result['coverage']
    assert coverage['window_count'] == coverage['windows_read'] == 1
    assert coverage['windows_unavailable'] == 0
    assert coverage['model_count'] == 3
    assert coverage['model_states']['reference_identity'] == 1
    assert coverage['computed_strict_pass'] == coverage['computed_strict_fail'] == 1
    assert coverage['computed_strict_unknown'] == 1
    assert coverage['inconsistent_models'] == 0
    assert all(sha256(path) == value for path, value in before.items())
    assert json.loads((output/'diagnostic.json').read_text(encoding='utf-8')) == result


def test_diagnostic_never_reads_pixels_sources_or_calls_scientific_functions(survey_reports, monkeypatch):
    """FR : Les sentinelles interdisent toute nouvelle analyse. EN: Forbid new analysis."""
    from astropy.io import fits
    from gar import archive_processing, registration

    base, source, window_path = survey_reports
    def forbidden(*args, **kwargs):
        raise AssertionError('No pixels, solver, detector or network / Aucune nouvelle analyse')
    monkeypatch.setattr(fits, 'open', forbidden)
    monkeypatch.setattr(registration, 'detect', forbidden)
    monkeypatch.setattr(registration, 'solve', forbidden)
    monkeypatch.setattr(archive_processing, 'fit_registration', forbidden)
    monkeypatch.setattr(archive_processing, 'process_window', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    saved_open, saved_stat = Path.open, Path.stat
    def checked_open(path, *args, **kwargs):
        assert path.suffix.casefold() not in ('.fit', '.fits', '.npy')
        assert 'never-open-source' not in str(path)
        return saved_open(path, *args, **kwargs)
    def checked_stat(path, *args, **kwargs):
        assert 'never-open-source' not in str(path)
        return saved_stat(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', checked_open)
    monkeypatch.setattr(Path, 'stat', checked_stat)
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    assert result['coverage']['windows_read'] == 1


@pytest.mark.parametrize('where', ['survey', 'output'])
def test_external_global_paths_refuse_before_probe_or_content_read(survey_reports, tmp_path, monkeypatch, where):
    """FR : Confiner avant de sonder l'extérieur. EN: Reject before probing outside."""
    base, source, window_path = survey_reports
    outside = tmp_path/'outside.json'
    saved_open, saved_stat = Path.open, Path.stat
    def checked_open(path, *args, **kwargs):
        assert path != outside
        return saved_open(path, *args, **kwargs)
    def checked_stat(path, *args, **kwargs):
        assert path != outside
        return saved_stat(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', checked_open)
    monkeypatch.setattr(Path, 'stat', checked_stat)
    with pytest.raises(ValueError):
        recipe.diagnose_survey(outside if where == 'survey' else source,
            outside if where == 'output' else base/'diagnostic', local_root=base)


def test_existing_output_is_never_overwritten(survey_reports):
    """FR : Garder les anciens rapports intacts. EN: Preserve existing reports."""
    base, source, window_path = survey_reports
    output = base/'existing'
    output.mkdir()
    marker = output/'keep.txt'
    marker.write_text('preserve', encoding='utf-8')
    with pytest.raises(ValueError):
        recipe.diagnose_survey(source, output, local_root=base)
    assert marker.read_text(encoding='utf-8') == 'preserve'


def test_corrupt_global_json_refuses_without_creating_a_diagnostic(survey_reports):
    """FR : Une entrée illisible n'est pas un diagnostic vide. EN: Corruption is explicit."""
    base, source, window_path = survey_reports
    source.write_text('{broken', encoding='utf-8')
    output = base/'diagnostic'
    with pytest.raises(ValueError):
        recipe.diagnose_survey(source, output, local_root=base)
    assert not output.exists()


def test_duplicate_global_json_identifier_is_not_silently_overwritten(survey_reports):
    """FR : Garder l'ambiguïté des clés répétées. EN: Reject repeated JSON keys."""
    base, source, window_path = survey_reports
    original = source.read_text(encoding='utf-8')
    changed = original.replace('"window_id": "Wsynthetic"',
        '"window_id": "contradictory", "window_id": "Wsynthetic"', 1)
    assert changed != original
    source.write_text(changed, encoding='utf-8')
    output = base/'diagnostic'
    with pytest.raises(ValueError):
        recipe.diagnose_survey(source, output, local_root=base)
    assert not output.exists()


@pytest.mark.parametrize('kind', ['symlink', 'junction'])
@pytest.mark.parametrize('where', ['survey', 'output_parent'])
def test_linked_input_or_output_parent_refuses_before_content_read(survey_reports, monkeypatch, kind, where):
    """FR : Simuler les liens sans privilège Windows. EN: Simulate links without privilege."""
    base, source, window_path = survey_reports
    output = base/'new-parent'/'diagnostic'
    linked = source if where == 'survey' else output.parent
    attribute = 'is_symlink' if kind == 'symlink' else 'is_junction'
    saved_flag, saved_open = getattr(Path, attribute), Path.open
    def detect_link(path):
        return path == linked or saved_flag(path)
    def checked_open(path, *args, **kwargs):
        if where == 'survey':
            assert path != source
        assert output not in path.parents
        return saved_open(path, *args, **kwargs)
    monkeypatch.setattr(Path, attribute, detect_link)
    monkeypatch.setattr(Path, 'open', checked_open)
    with pytest.raises(ValueError):
        recipe.diagnose_survey(source, output, local_root=base)
    assert not output.exists()


def test_cli_complete_diagnostic_returns_zero_even_with_a_failed_strict_model(survey_reports):
    """FR : Code zéro pour l'explication complète. EN: Zero means complete explanation."""
    base, source, window_path = survey_reports
    output = base/'cli-diagnostic'
    command = [sys.executable, '-I', str(SCRIPT), str(source), '--output', str(output),
               '--local-root', str(base)]
    completed = subprocess.run(command, capture_output=True, cwd=base.parent, timeout=30)
    assert completed.returncode == 0, completed.stderr.decode('utf-8', errors='replace')
    assert json.loads((output/'diagnostic.json').read_text(encoding='utf-8'))['coverage']['computed_strict_fail'] == 1


@pytest.mark.parametrize('change', ['missing', 'corrupt', 'window_id', 'session_id', 'frame_ids', 'duplicate_metric'])
def test_unreadable_or_contradictory_window_keeps_a_partial_report(survey_reports, change):
    """FR : Une fenêtre perdue reste comptée. EN: Keep missing window evidence explicit."""
    base, source, window_path = survey_reports
    if change == 'missing':
        window_path.unlink()
    elif change == 'corrupt':
        window_path.write_text('{broken', encoding='utf-8')
    elif change == 'duplicate_metric':
        original = window_path.read_text(encoding='utf-8')
        changed = original.replace('"matches": 10', '"matches": 0, "matches": 10', 1)
        assert changed != original
        window_path.write_text(changed, encoding='utf-8')
    else:
        document = json.loads(window_path.read_text(encoding='utf-8'))
        document[change] = ['contradictory'] if change == 'frame_ids' else 'contradictory'
        write_json(window_path, document)
    output = base/'diagnostic'
    result = recipe.diagnose_survey(source, output, local_root=base)
    assert result['status'] == 'partial' and not result['diagnostic_complete']
    assert result['coverage']['window_count'] == result['coverage']['windows_unavailable'] == 1
    assert result['coverage']['model_states']['unknown'] == 3
    assert not result['windows'][0]['result_read']
    assert result['windows'][0]['read_error']
    assert (output/'diagnostic.json').is_file()


def test_external_window_pointer_refuses_before_any_probe(survey_reports, tmp_path, monkeypatch):
    """FR : Ne pas suivre un rapport vers un support extérieur. EN: Confine report pointers."""
    base, source, window_path = survey_reports
    outside = tmp_path/'outside.json'
    document = json.loads(source.read_text(encoding='utf-8'))
    document['windows'][0]['result_path'] = str(outside)
    write_json(source, document)
    saved_open, saved_stat = Path.open, Path.stat
    def checked_open(path, *args, **kwargs):
        assert path != outside
        return saved_open(path, *args, **kwargs)
    def checked_stat(path, *args, **kwargs):
        assert path != outside
        return saved_stat(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', checked_open)
    monkeypatch.setattr(Path, 'stat', checked_stat)
    output = base/'diagnostic'
    with pytest.raises(ValueError):
        recipe.diagnose_survey(source, output, local_root=base)
    assert not output.exists()


@pytest.mark.parametrize('kind', ['symlink', 'junction'])
def test_linked_window_parent_refuses_before_reading_result(survey_reports, monkeypatch, kind):
    """FR : Aucun résultat lié n'est suivi. EN: Never follow a linked result parent."""
    base, source, window_path = survey_reports
    attribute = 'is_symlink' if kind == 'symlink' else 'is_junction'
    saved_flag, saved_open = getattr(Path, attribute), Path.open
    def detect_link(path):
        return path == window_path.parent or saved_flag(path)
    def checked_open(path, *args, **kwargs):
        assert path != window_path
        return saved_open(path, *args, **kwargs)
    monkeypatch.setattr(Path, attribute, detect_link)
    monkeypatch.setattr(Path, 'open', checked_open)
    output = base/'diagnostic'
    with pytest.raises(ValueError):
        recipe.diagnose_survey(source, output, local_root=base)
    assert not output.exists()


def test_unsupported_result_extension_is_refused_without_opening_pixels(survey_reports, monkeypatch):
    """FR : Exiger un résultat JSON, pas un FITS. EN: Require JSON, never an image."""
    base, source, window_path = survey_reports
    image_path = window_path.with_suffix('.fit')
    document = json.loads(source.read_text(encoding='utf-8'))
    document['windows'][0]['result_path'] = str(image_path)
    write_json(source, document)
    saved_open = Path.open
    def checked_open(path, *args, **kwargs):
        assert path != image_path
        return saved_open(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'open', checked_open)
    with pytest.raises(ValueError):
        recipe.diagnose_survey(source, base/'diagnostic', local_root=base)


def test_missing_window_model_does_not_fall_back_to_a_frame_cached_model(survey_reports):
    """FR : Le cache global ne remplace pas un modèle local. EN: Never substitute a cache."""
    base, source, window_path = survey_reports
    document = json.loads(window_path.read_text(encoding='utf-8'))
    del document['frames_models']['accepted']
    write_json(window_path, document)
    survey = json.loads(source.read_text(encoding='utf-8'))
    survey['frames'][1]['model'] = passing_model()
    write_json(source, survey)
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    models = {m['frame_id']:m for m in result['windows'][0]['models']}
    assert models['accepted']['model_state'] == 'unknown'
    assert not result['diagnostic_complete']


def test_overlapping_windows_keep_distinct_assessments_for_the_same_frame(survey_reports):
    """FR : Conserver les repères de chaque fenêtre. EN: Keep window-local evidence."""
    base, source, window_path = survey_reports
    first = json.loads(window_path.read_text(encoding='utf-8'))
    second = copy.deepcopy(first)
    second['window_id'] = 'Wsecond'
    second['frames_models']['accepted']['metrics']['control']['matches'] = 9
    second['frames_models']['accepted'].update(model_usable=False, strict_criteria_passed=False)
    second_path = window_path.with_name('Wsecond.json')
    write_json(second_path, second)
    survey = json.loads(source.read_text(encoding='utf-8'))
    survey['windows'].append(dict(survey['windows'][0], window_id='Wsecond', result_path=str(second_path)))
    write_json(source, survey)
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    findings = {w['window_id']: {m['frame_id']:m for m in w['models']} for w in result['windows']}
    assert findings['Wsynthetic']['accepted']['computed_strict_criteria_passed'] is True
    assert findings['Wsecond']['accepted']['computed_strict_criteria_passed'] is False
    assert result['coverage']['model_count'] == 6


def test_cli_missing_window_returns_two_and_retains_partial_diagnostic(survey_reports):
    """FR : Le code deux garde l'inconnu. EN: Exit two retains unknown evidence."""
    base, source, window_path = survey_reports
    window_path.unlink()
    output = base/'cli-diagnostic'
    command = [sys.executable, '-I', str(SCRIPT), str(source), '--output', str(output),
               '--local-root', str(base)]
    completed = subprocess.run(command, capture_output=True, cwd=base.parent, timeout=30)
    assert completed.returncode == 2, completed.stderr.decode('utf-8', errors='replace')
    assert not json.loads((output/'diagnostic.json').read_text(encoding='utf-8'))['diagnostic_complete']


def test_identity_marked_unusable_is_reported_as_a_flag_inconsistency():
    """FR : La référence ne peut cacher son propre refus. EN: Retain contradictory flags."""
    result = recipe.assess_model(dict(reference_identity=True, model_usable=False))
    assert result['model_state'] == 'reference_identity'
    assert result['computed_strict_criteria_passed'] is None
    assert result['verdict_consistency'] == 'inconsistent'


def test_identity_reference_in_a_nonfirst_frame_is_not_silently_accepted(survey_reports):
    """FR : Contrôler la place de la référence sans refaire sa matrice. EN: Check reference order."""
    base, source, window_path = survey_reports
    document = json.loads(window_path.read_text(encoding='utf-8'))
    document['frames_models']['reference'] = passing_model()
    document['frames_models']['accepted'] = dict(reference_identity=True, model_usable=True)
    write_json(window_path, document)
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    models = {m['frame_id']:m for m in result['windows'][0]['models']}
    assert models['accepted']['verdict_consistency'] == 'inconsistent'
    assert result['coverage']['inconsistent_models'] == 1
    assert not result['diagnostic_complete']


def test_missing_historical_source_hashes_are_explicit_without_inventing_equivalence(survey_reports):
    """FR : L'exercice sans historique reste limité. EN: Missing source history stays explicit."""
    base, source, window_path = survey_reports
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    provenance = result['historical_source_compatibility']
    assert provenance['status'] == 'unknown'
    assert not provenance['same_historical_criteria_verified']
    assert all(row['status'] == 'missing' for row in provenance['sources'].values())
    assert result['diagnostic_complete']


@pytest.mark.parametrize('mismatch', [None, 'registration.py', 'archive_processing.py'])
def test_historical_source_hashes_are_compared_for_both_required_modules(survey_reports, mismatch):
    """FR : Une empreinte différente rend le bilan partiel. EN: Compare saved source hashes."""
    base, source, window_path = survey_reports
    document = json.loads(source.read_text(encoding='utf-8'))
    modules = ['registration.py', 'archive_processing.py']
    hashes = {name:sha256(SCRIPT.parents[1]/'src'/'gar'/name) for name in modules}
    if mismatch is not None:
        hashes[mismatch] = '0'*64
    document['source_signature'] = dict(package_sources=hashes)
    write_json(source, document)
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    provenance = result['historical_source_compatibility']
    assert set(provenance['sources']) == set(modules)
    if mismatch is None:
        assert provenance['status'] == 'matched'
        assert provenance['same_historical_criteria_verified']
        assert result['diagnostic_complete']
    else:
        assert provenance['status'] == 'mismatch'
        assert provenance['sources'][mismatch]['status'] == 'mismatch'
        assert not provenance['same_historical_criteria_verified']
        assert not result['diagnostic_complete']


def test_malformed_historical_hash_does_not_claim_source_compatibility(survey_reports):
    """FR : Une mauvaise empreinte n'est pas une égalité. EN: Invalid hashes are not matches."""
    base, source, window_path = survey_reports
    document = json.loads(source.read_text(encoding='utf-8'))
    document['source_signature'] = dict(package_sources={'registration.py': 'not-a-hash'})
    write_json(source, document)
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    provenance = result['historical_source_compatibility']
    assert provenance['status'] == 'malformed'
    assert not provenance['same_historical_criteria_verified']
    assert not result['diagnostic_complete']


def test_identity_cannot_claim_a_strict_measured_success_without_metrics():
    """FR : Une identité n'est pas un contrôle mesuré. EN: Identity is not a measured check."""
    result = recipe.assess_model(dict(reference_identity=True, model_usable=True,
                                      strict_criteria_passed=True))
    assert result['model_state'] == 'reference_identity'
    assert result['computed_strict_criteria_passed'] is None
    assert result['verdict_consistency'] == 'inconsistent'


def test_report_changed_after_read_remains_an_integrity_failure(survey_reports, monkeypatch):
    """FR : Une modification externe reste visible. EN: Preserve concurrent input changes."""
    base, source, window_path = survey_reports
    saved_read = Path.read_bytes
    changed = False
    def mutate_after_read(path):
        nonlocal changed
        raw = saved_read(path)
        if path == window_path and not changed:
            changed = True
            with path.open('ab') as stream:
                stream.write(b' ')
        return raw
    monkeypatch.setattr(Path, 'read_bytes', mutate_after_read)
    result = recipe.diagnose_survey(source, base/'diagnostic', local_root=base)
    assert changed
    assert not result['inputs_unchanged'] and not result['diagnostic_complete']
    assert str(window_path) in result['changed_inputs']


def test_cli_corrupt_survey_returns_one_without_a_success_report(survey_reports):
    """FR : Le code un indique l'entrée refusée. EN: Exit one reports rejected input."""
    base, source, window_path = survey_reports
    source.write_text('{broken', encoding='utf-8')
    output = base/'cli-diagnostic'
    command = [sys.executable, '-I', str(SCRIPT), str(source), '--output', str(output),
               '--local-root', str(base)]
    completed = subprocess.run(command, capture_output=True, cwd=base.parent, timeout=30)
    assert completed.returncode == 1
    assert b'Traceback' not in completed.stderr
    assert not output.exists()
