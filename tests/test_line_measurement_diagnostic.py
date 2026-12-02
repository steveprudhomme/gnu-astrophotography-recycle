# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifications internes sur quatre tableaux fictifs fixés avant le code.

Seule ``line_fit`` est compilée depuis son AST : le module historique et ses
autres recettes ne sont jamais importés. Les sorties sont observées, sans
imposer un résultat scientifique ou une erreur aux cas zéro et NaN.
EN: Internal checks on four synthetic arrays fixed before implementation.
Only ``line_fit`` is compiled from its AST; the original module and other
recipes are never imported. Zero/NaN outcomes are observed, not prescribed.
"""

import ast
import builtins
import copy
import csv
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import stat
from types import CodeType, SimpleNamespace
import uuid
import warnings

import numpy as np
import pytest
from astropy.stats import sigma_clipped_stats
from scipy import ndimage, optimize


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "examples/satellite_recipe/imaging.py"
SCRIPT = ROOT / "examples/diagnose_line_measurement.py"
EXPECTED_SOURCE_SHA256 = "81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9"
CASE_IDS = ["nominal", "constant_zero", "single_nan", "controlled_unsuccessful"]
CONTROLLED_MESSAGE = "controlled synthetic optimizer response; no Powell run"


def _source_node():
    """FR : Lire une fonction, sans importer le module. EN: Read one function without import."""
    tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
    return next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "line_fit")


def _direct_line_fit():
    """FR : Appel de référence avec vraies bibliothèques. EN: Independent uninstrumented call."""
    namespace = {
        "np": np,
        "ndimage": ndimage,
        "optimize": optimize,
        "sigma_clipped_stats": sigma_clipped_stats,
    }
    module = ast.Module(body=[_source_node()], type_ignores=[])
    exec(compile(module, str(SOURCE), "exec"), namespace)
    return namespace["line_fit"]


def _code_instructions(code):
    """FR : Omettre seulement les noms de fichier/positions. EN: Ignore source-location metadata."""
    constants = tuple(_code_instructions(value) if isinstance(value, CodeType) else value
                      for value in code.co_consts)
    return (code.co_code, code.co_names, code.co_varnames, code.co_freevars, code.co_cellvars, constants)


def _independent_nominal():
    """FR : Formule du plan, pixels natifs à origine zéro. EN: Planned zero-based native pixels."""
    rng = np.random.default_rng(2026120201)
    yy, xx = np.indices((128, 128))
    return rng.normal(0, 1, (128, 128)) + 8 * np.exp(-0.5 * ((yy - (48 + 0.1 * xx)) / 1.1) ** 2)


def _call_without_spies(case):
    """FR : Garder retour, exception et avertissements. EN: Preserve the actual library outcome."""
    with warnings.catch_warnings(record=True) as observed:
        warnings.simplefilter("always")
        try:
            result = _direct_line_fit()(case["image"].copy(), copy.deepcopy(case["initial"]))
        except Exception as error:  # FR/EN: Capture the observation, without choosing its category.
            return None, error, observed
    return result, None, observed


@pytest.fixture(scope="module")
def recipe():
    """FR : Interdire recette complète, réseau et données. EN: Forbid full recipes and data access."""
    original_bytes = SOURCE.read_bytes()
    attempted = []
    original_import, original_path_open = builtins.__import__, Path.open

    def checked_import(name, *args, **kwargs):
        if any(part in {"satellite_recipe", "sgp4", "astroquery"} for part in name.split(".")):
            attempted.append(("import", name))
            raise AssertionError("Full astronomical recipe forbidden / Recette complète interdite")
        return original_import(name, *args, **kwargs)

    def checked_open(path, *args, **kwargs):
        if path.suffix.casefold() in {".fits", ".fit", ".fts", ".tle", ".npy"}:
            attempted.append(("data", str(path)))
            raise AssertionError("Scientific file forbidden / Fichier scientifique interdit")
        return original_path_open(path, *args, **kwargs)

    def forbidden_network(*args, **kwargs):
        attempted.append(("network", None))
        raise AssertionError("Network forbidden / Réseau interdit")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(builtins, "__import__", checked_import)
        patch.setattr(Path, "open", checked_open)
        patch.setattr(socket, "create_connection", forbidden_network)
        patch.setattr(socket.socket, "connect", forbidden_network)
        spec = importlib.util.spec_from_file_location("line_measurement_internal_tests", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield module
    assert not attempted
    assert SOURCE.read_bytes() == original_bytes


@pytest.fixture(scope="module")
def observations(recipe):
    """FR : Exécuter les quatre cas sans sélection. EN: Run every fixed case once, without selection."""
    return {case["case_id"]: recipe.diagnose_case(case) for case in recipe.fixed_cases()}


@pytest.fixture
def output():
    """FR : Destination privée neuve, aucun nettoyage historique. EN: New private output per test."""
    return ROOT / "local" / "line-diagnostic-tests" / uuid.uuid4().hex / "diagnostic"


def test_historical_source_hash_ast_and_executable_instructions_match(recipe):
    """FR : Vérifier la fidélité hors des déclarations seules. EN: Check more than reported fidelity."""
    source_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    assert source_hash == EXPECTED_SOURCE_SHA256
    expected_ast = ast.dump(_source_node(), include_attributes=False)
    fidelity = recipe.source_fidelity()
    assert fidelity["original_sha256"] == fidelity["expected_sha256"] == source_hash
    assert fidelity["source_hash_matches"] and fidelity["isolated_function_ast_equal"]
    assert fidelity["function_ast_sha256"] == hashlib.sha256(expected_ast.encode()).hexdigest()
    extracted = recipe._isolated_line_fit()
    assert _code_instructions(extracted.__code__) == _code_instructions(_direct_line_fit().__code__)


def test_four_cases_follow_the_exact_predeclared_formula_order_and_modes(recipe):
    """FR : Pas de choix après résultat ni tableau partagé. EN: No post-result choice or shared arrays."""
    cases = recipe.fixed_cases()
    assert [case["case_id"] for case in cases] == CASE_IDS
    nominal = _independent_nominal()
    expected_nan = nominal.copy()
    expected_nan[64, 64] = np.nan
    expected_images = [nominal, np.zeros((128, 128)), expected_nan, nominal]
    for case, expected in zip(cases, expected_images):
        image = case["image"]
        assert image.shape == (128, 128) and image.dtype == np.dtype("float64")
        np.testing.assert_array_equal(image, expected)
        np.testing.assert_array_equal(case["initial"], [[0, 48], [127, 60.7]])
        assert case["optimizer_mode"] == ("controlled_unsuccessful" if case["case_id"] == CASE_IDS[-1]
                                          else "real_powell")
    for i, first in enumerate(cases):
        for second in cases[i + 1:]:
            assert not np.shares_memory(first["image"], second["image"])
    cases[0]["image"][0, 0] = -999
    np.testing.assert_array_equal(recipe.fixed_cases()[0]["image"], nominal)


def test_traced_nominal_matches_the_same_function_without_spies(recipe, observations):
    """FR : Comparaison numérique sans modifier les appels. EN: Compare against genuine library calls."""
    case = recipe.fixed_cases()[0]
    result, exception, observed_warnings = _call_without_spies(case)
    assert exception is None
    measured = observations["nominal"]
    assert measured["execution"]["returned"] and measured["execution"]["exception"] is None
    assert measured["historical_result"] == result
    assert measured["execution"]["warnings"] == [
        {"category": item.category.__name__, "message": str(item.message)} for item in observed_warnings
    ]
    assert measured["optimizer"]["powell_call_count"] == 1
    assert not measured["optimizer"]["controlled_simulation"]
    assert measured["statistic"]["call_count"] == 1
    assert measured["statistic"]["calls"][0]["noise_finite"]
    assert measured["statistic"]["calls"][0]["noise_positive"]
    assert measured["result_finiteness"]["all_numeric_finite"]


def test_controlled_finite_x_is_not_reported_as_powell_success(observations):
    """FR : Un statut imposé ne prouve pas un échec de Powell. EN: A stub is not a Powell failure."""
    controlled = observations["controlled_unsuccessful"]
    optimizer = controlled["optimizer"]
    assert optimizer["controlled_simulation"] and optimizer["powell_call_count"] == 0
    assert optimizer["call_count"] == 1
    call = optimizer["calls"][0]
    assert call["simulation"] and not call["powell_called"]
    answer = call["result"]
    assert answer["success"] is False and answer["status"] == -99
    assert answer["message"] == CONTROLLED_MESSAGE
    np.testing.assert_array_equal(answer["x"], call["x0"])
    assert np.isfinite(answer["x"]).all()
    assert controlled["execution"]["returned"]
    assert controlled["result_finiteness"]["all_numeric_finite"]
    assert controlled["historical_serialization"]["success"]


@pytest.mark.parametrize("case_id", ["constant_zero", "single_nan"])
def test_zero_and_nan_observations_are_strict_json_without_prescribed_library_outcome(recipe, observations, case_id):
    """FR : Observer sans imposer exception ou convergence. EN: Do not predetermine library outcomes."""
    case = next(case for case in recipe.fixed_cases() if case["case_id"] == case_id)
    before = case["image"].copy()
    observation = observations[case_id]
    encoded = json.dumps(observation, allow_nan=False)
    assert json.loads(encoded) == observation
    assert observation["case_id"] == case_id and observation["synthetic_only"]
    assert isinstance(observation["execution"]["warnings"], list)
    for warning in observation["execution"]["warnings"]:
        assert warning["category"] and isinstance(warning["message"], str)
    if observation["execution"]["returned"]:
        assert observation["execution"]["exception"] is None
        assert observation["historical_result"] is not None
        assert observation["historical_serialization"]["attempted"]
    else:
        assert observation["execution"]["exception"]["type"]
        assert isinstance(observation["execution"]["exception"]["message"], str)
        assert observation["historical_result"] is None
    for nonfinite in observation["nonfinite_values"]:
        assert nonfinite["path"] and nonfinite["kind"] in {"nan", "positive_infinity", "negative_infinity"}
    np.testing.assert_array_equal(case["image"], before)


def test_case_analysis_preserves_every_input_image_and_initial_points(recipe):
    """FR : Aucun correctif discret des images ou coordonnées. EN: No silent repair of inputs."""
    for case in recipe.fixed_cases():
        image, initial = case["image"].copy(), copy.deepcopy(case["initial"])
        recipe.diagnose_case(case)
        np.testing.assert_array_equal(case["image"], image)
        np.testing.assert_array_equal(case["initial"], initial)


def test_complete_report_preserves_all_four_cases_and_strict_json_csv(recipe, output):
    """FR : Les cas négatifs restent dans les produits. EN: Negative cases remain in outputs."""
    before = SOURCE.read_bytes()
    report = recipe.diagnose(output)
    assert report["case_count"] == 4
    assert [case["case_id"] for case in report["cases"]] == CASE_IDS
    assert not report["real_impact_assessed"] and not report["historical_sources_modified"]
    assert json.loads((output / "diagnostic.json").read_text(encoding="utf-8")) == report
    json.dumps(report, allow_nan=False)
    with (output / "summary.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert [row["case_id"] for row in rows] == CASE_IDS
    assert SOURCE.read_bytes() == before


@pytest.mark.parametrize("case_id", ["constant_zero", "single_nan"])
def test_degenerate_observation_matches_uninstrumented_calculation_without_forcing_category(recipe, observations, case_id):
    """FR : Les bibliothèques décident du résultat, pas le test. EN: Let libraries determine outcome."""
    case = next(case for case in recipe.fixed_cases() if case["case_id"] == case_id)
    raw, failure, caught = _call_without_spies(case)
    actual = observations[case_id]
    assert actual["execution"]["warnings"] == [
        {"category": item.category.__name__, "message": str(item.message)} for item in caught
    ]
    if failure is not None:
        assert not actual["execution"]["returned"]
        assert actual["execution"]["exception"] == {"type": type(failure).__name__, "message": str(failure)}
        assert not actual["historical_serialization"]["attempted"]
        return
    assert actual["execution"]["returned"]
    # FR : Le parseur standard reconnaît les non-finis du retour brut, sans les
    # rendre valides. Les chemins et le verdict de finitude doivent rester visibles.
    # EN: The standard decoder maps raw nonfinites to null for comparison only;
    # the report must still expose their paths and the original finiteness verdict.
    expected_display = json.loads(json.dumps(raw), parse_constant=lambda token: None)
    assert actual["historical_result"] == expected_display
    try:
        json.dumps(raw, allow_nan=False)
    except (ValueError, TypeError, OverflowError) as error:
        assert actual["historical_serialization"]["success"] is False
        assert actual["historical_serialization"]["error"]["type"] == type(error).__name__
        assert actual["result_finiteness"]["all_numeric_finite"] is False
        assert actual["result_finiteness"]["nonfinite_paths"]
        assert any(item["path"].startswith("$.historical_result.")
                   for item in actual["nonfinite_values"])
    else:
        assert actual["historical_serialization"]["success"] is True
        assert actual["result_finiteness"]["all_numeric_finite"] is True
    endpoints = np.asarray(raw["native_endpoints"], dtype=float)
    assert actual["result_finiteness"]["native_endpoints_finite"] == bool(np.isfinite(endpoints).all())


def test_reported_real_optimizer_call_matches_actual_library_invocation(recipe, monkeypatch):
    """FR : Comparer le carnet à l'appel réel, pas à son compteur. EN: Check the actual invocation."""
    minimize = optimize.minimize
    observed = []

    def forward(*args, **kwargs):
        result = minimize(*args, **kwargs)
        observed.append((copy.deepcopy(args[1]), copy.deepcopy(kwargs), result))
        return result

    monkeypatch.setattr(recipe.optimize, "minimize", forward)
    result = recipe.diagnose_case(recipe.fixed_cases()[0])
    assert len(observed) == 1
    x0, arguments, actual = observed[0]
    recorded = result["optimizer"]["calls"][0]
    assert recorded["x0"] == x0
    assert recorded["method"] == arguments["method"] == "Powell"
    assert recorded["bounds"] == [list(pair) for pair in arguments["bounds"]]
    assert recorded["options"] == arguments["options"]
    assert recorded["result"]["success"] == bool(actual.success)
    assert recorded["result"]["status"] == actual.status
    np.testing.assert_array_equal(recorded["result"]["x"], actual.x)


def test_controlled_response_never_calls_real_powell(recipe, monkeypatch):
    """FR : Prouver la séparation de la simulation. EN: Verify the simulation does not call Powell."""
    attempted = []

    def forbidden(*args, **kwargs):
        attempted.append(True)
        raise AssertionError("Controlled case must not run Powell / Cas contrôlé sans Powell")

    monkeypatch.setattr(recipe.optimize, "minimize", forbidden)
    result = recipe.diagnose_case(recipe.fixed_cases()[-1])
    assert not attempted
    assert result["execution"]["returned"] and result["execution"]["exception"] is None
    assert result["optimizer"]["calls"][0]["result"]["status"] == -99


def test_changed_source_is_refused_before_ast_parsing_or_compilation(recipe, output, monkeypatch):
    """FR : Ne jamais compiler une origine divergente. EN: Never compile a changed source."""
    source_root = output.parent / "changed-source"
    changed = source_root / "examples/satellite_recipe/imaging.py"
    changed.parent.mkdir(parents=True)
    changed.write_bytes(SOURCE.read_bytes() + b"\n# synthetic changed copy\n")
    monkeypatch.setattr(recipe, "ROOT", source_root)

    def forbidden_parse(*args, **kwargs):
        raise AssertionError("Hash check must precede AST parsing / Empreinte avant AST")

    monkeypatch.setattr(recipe.ast, "parse", forbidden_parse)
    with pytest.raises(ValueError, match="hash"):
        recipe._isolated_line_fit()


def _forbid_writes(monkeypatch):
    """FR : Un refus ne doit même pas tenter d'écrire. EN: A refusal must not even attempt a write."""
    saved_builtin_open, saved_io_open, saved_os_open = builtins.open, io.open, os.open

    def no_mutation(*args, **kwargs):
        raise AssertionError("No output mutation on refusal / Aucune écriture après refus")

    def checked_builtin(file, mode="r", *args, **kwargs):
        assert not any(flag in mode for flag in "wax+")
        return saved_builtin_open(file, mode, *args, **kwargs)

    def checked_io(file, mode="r", *args, **kwargs):
        assert not any(flag in mode for flag in "wax+")
        return saved_io_open(file, mode, *args, **kwargs)

    def checked_os(path, flags, *args, **kwargs):
        assert not flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)
        return saved_os_open(path, flags, *args, **kwargs)

    monkeypatch.setattr(Path, "mkdir", no_mutation)
    monkeypatch.setattr(Path, "write_text", no_mutation)
    monkeypatch.setattr(Path, "write_bytes", no_mutation)
    monkeypatch.setattr(builtins, "open", checked_builtin)
    monkeypatch.setattr(io, "open", checked_io)
    monkeypatch.setattr(os, "open", checked_os)


def test_existing_output_is_rejected_without_writing(recipe, output, monkeypatch):
    """FR : Garder les anciens résultats. EN: Preserve earlier results."""
    output.mkdir(parents=True)
    marker = output / "keep.txt"
    marker.write_bytes(b"unchanged synthetic marker")
    _forbid_writes(monkeypatch)
    with pytest.raises(ValueError):
        recipe.diagnose(output)
    assert marker.read_bytes() == b"unchanged synthetic marker"
    assert list(output.iterdir()) == [marker]


@pytest.mark.parametrize("where", ["checkout", "local_root", "outside_local", "parent_escape"])
def test_nonlocal_or_shared_root_output_is_rejected_without_writing(recipe, output, monkeypatch, where):
    """FR : Refuser les destinations communes ou hors local/. EN: Reject shared or nonlocal outputs."""
    destination = {
        "checkout": ROOT,
        "local_root": ROOT / "local",
        "outside_local": ROOT / f"forbidden-{uuid.uuid4().hex}",
        "parent_escape": ROOT / "local" / ".." / f"forbidden-{uuid.uuid4().hex}",
    }[where]
    _forbid_writes(monkeypatch)
    with pytest.raises(ValueError):
        recipe.diagnose(destination)


@pytest.mark.parametrize("kind", ["symlink", "junction"])
@pytest.mark.parametrize("where", ["local_root", "parent", "target"])
def test_link_or_junction_component_is_rejected_without_writing(recipe, output, monkeypatch, kind, where):
    """FR : Métadonnées de liens fictifs, aucun support. EN: Simulated link metadata, no device."""
    component = {"local_root": ROOT / "local", "parent": output.parent, "target": output}[where]
    saved_lstat = Path.lstat
    metadata = SimpleNamespace(
        st_mode=stat.S_IFLNK if kind == "symlink" else stat.S_IFDIR,
        st_file_attributes=0 if kind == "symlink" else stat.FILE_ATTRIBUTE_REPARSE_POINT,
    )

    def simulated_lstat(path, *args, **kwargs):
        return metadata if path == component else saved_lstat(path, *args, **kwargs)

    monkeypatch.setattr(Path, "lstat", simulated_lstat)
    _forbid_writes(monkeypatch)
    with pytest.raises(ValueError):
        recipe.diagnose(output)
