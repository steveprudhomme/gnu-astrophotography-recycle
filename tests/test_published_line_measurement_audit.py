# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier l'audit borné avec des FITS exclusivement fictifs.

Les deux JSON publics et les sources Python sont lisibles. Toute ouverture
d'un FITS public est interdite, même pour calculer son empreinte. Les fixtures
gardent une provenance fictive malgré les identifiants publics de sélection.
EN: Check the bounded audit using exclusively synthetic FITS files.
Public JSON metadata and Python sources may be read. Opening any public FITS,
even for hashing, is forbidden. Fixture provenance always remains synthetic.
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
from types import SimpleNamespace
import uuid
import warnings

import numpy as np
import pytest
from astropy.io import fits
from astropy.stats import sigma_clipped_stats
from scipy import ndimage, optimize


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "examples/audit_published_line_measurements.py"
SOURCE = ROOT / "examples/satellite_recipe/imaging.py"
FACTORY = ROOT / "examples/diagnose_line_measurement.py"
MANIFEST = ROOT / "examples/data/seestar-series34/manifest.json"
SELECTION = ROOT / "examples/data/seestar-series34/review-selection.json"
SYNTHETIC_ROOT = ROOT / "local/l2-synthetic-tests"
FRAME_IDS = ["S03-03", "S03-08", "S04-01", "S04-04"]
PINS = {
    "manifest": "53e3f1666433b7d17a841509af03755d4531f6f00141a80e3f32ba5d88445629",
    "selection": "a71f5da7dc810068dce00c20393f1a8d21f190acac7b2759dbb422e37a61fdff",
    "factory": "4b29aa77afca6772e28917e2d85b3a4cb7fc70d10acd9017939709171d8fe937",
    "imaging": "81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9",
}


def _sha(path):
    """FR : Hacher seulement les chemins autorisés par la garde. EN: Hash only guarded paths."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _new_private_workspace():
    """FR : Boîte privée fictive neuve, sans nettoyer l'ancien. EN: New private synthetic box."""
    path = SYNTHETIC_ROOT / uuid.uuid4().hex
    path.mkdir(parents=True)
    return path


def _synthetic_image():
    """FR : Bruit et ligne inventés en pixels natifs. EN: Invented noise and line in native pixels."""
    rng = np.random.default_rng(2026120202)
    yy, xx = np.indices((128, 128))
    return rng.normal(0, 1, (128, 128)) + 8 * np.exp(-0.5 * ((yy - 48 - 0.1 * xx) / 1.1) ** 2)


def _direct_line_fit():
    """FR : Compiler la fonction seule, sans importer la recette. EN: Compile only the function."""
    tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "line_fit")
    namespace = {"np": np, "ndimage": ndimage, "optimize": optimize,
                 "sigma_clipped_stats": sigma_clipped_stats}
    exec(compile(ast.Module(body=[node], type_ignores=[]), str(SOURCE), "exec"), namespace)
    return namespace["line_fit"]


@pytest.fixture(scope="module", autouse=True)
def guards():
    """FR : Aucune ouverture de FITS réel ni réseau. EN: No opening real FITS or networking."""
    original_import, original_builtin, original_io, original_os = builtins.__import__, builtins.open, io.open, os.open
    scientific_suffixes = {".fit", ".fits", ".fts", ".tle", ".npy"}
    attempted = []

    def check_path(file):
        if isinstance(file, (str, bytes, os.PathLike)):
            path = Path(os.fsdecode(file))
            absolute = Path(os.path.abspath(path))
            if path.suffix.casefold() in scientific_suffixes and SYNTHETIC_ROOT not in absolute.parents:
                attempted.append(str(path))
                raise AssertionError("Real scientific file forbidden / Fichier scientifique réel interdit")

    def guarded_builtin(file, *args, **kwargs):
        check_path(file)
        return original_builtin(file, *args, **kwargs)

    def guarded_io(file, *args, **kwargs):
        check_path(file)
        return original_io(file, *args, **kwargs)

    def guarded_os(file, *args, **kwargs):
        check_path(file)
        return original_os(file, *args, **kwargs)

    def guarded_import(name, *args, **kwargs):
        if any(part in {"satellite_recipe", "sgp4", "astroquery"} for part in name.split(".")):
            attempted.append(name)
            raise AssertionError("Complete recipe forbidden / Recette complète interdite")
        return original_import(name, *args, **kwargs)

    def no_network(*args, **kwargs):
        attempted.append("network")
        raise AssertionError("Network forbidden / Réseau interdit")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(builtins, "open", guarded_builtin)
        patch.setattr(io, "open", guarded_io)
        patch.setattr(os, "open", guarded_os)
        patch.setattr(builtins, "__import__", guarded_import)
        patch.setattr(socket, "create_connection", no_network)
        patch.setattr(socket.socket, "connect", no_network)
        yield
    assert not attempted


@pytest.fixture
def recipe():
    """FR : Charger le nouvel audit uniquement. EN: Load only the new audit helper."""
    spec = importlib.util.spec_from_file_location("published_line_audit_synthetic_tests", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def workspace():
    """FR : Ne créer que des fichiers fictifs privés. EN: Create private synthetic files only."""
    return _new_private_workspace()


@pytest.fixture
def fixture_profile(workspace):
    """FR : Quatre noms de sélection, aucune observation réelle. EN: Four IDs, no real observations."""
    image = _synthetic_image()
    frames = []
    for index, frame_id in enumerate(FRAME_IDS):
        path = workspace / f"synthetic-{index + 1}.fits"
        header = fits.Header({"GARSYNTH": True, "OBJECT": "L2-SYNTHETIC-FIXTURE"})
        fits.writeto(path, image + index, header=header)
        frames.append({"frame_id": frame_id, "file": path.relative_to(ROOT).as_posix(),
                       "sha256": _sha(path), "bytes": path.stat().st_size,
                       "initial_native_endpoints": [[0, 48], [127, 60.7]],
                       "visual_status": "synthetic_test_line"})
    return {"input_kind": "synthetic_fixture", "frame_ids": FRAME_IDS.copy(), "frames": frames,
            "expected_shape": [128, 128], "metadata": {"fixture": True},
            "factory": {"source": "examples/diagnose_line_measurement.py", "sha256": PINS["factory"]},
            "scientific_status": "not_assessed", "identities_confirmed": False}


def test_public_profile_reads_only_pinned_metadata_and_keeps_all_four_full_initial_points(recipe):
    """FR : Les points légèrement hors cadre restent exacts. EN: Preserve slightly off-frame points."""
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    selection = json.loads(SELECTION.read_text(encoding="utf-8"))["selection"]
    assert _sha(MANIFEST) == PINS["manifest"] and _sha(SELECTION) == PINS["selection"]
    assert _sha(FACTORY) == PINS["factory"] and _sha(SOURCE) == PINS["imaging"]
    profile = recipe.source_profile()
    assert profile["input_kind"] == "public_real_frames"
    assert profile["frame_ids"] == [row["frame_id"] for row in profile["frames"]] == FRAME_IDS
    assert profile["expected_shape"] == [1920, 1080]
    assert profile["metadata"]["manifest"]["sha256"] == PINS["manifest"]
    assert profile["metadata"]["selection"]["sha256"] == PINS["selection"]
    assert profile["factory"]["sha256"] == PINS["factory"]
    frames = {row["frame_id"]: row for row in manifest["frames"]}
    for actual, chosen in zip(profile["frames"], selection):
        assert actual["initial_native_endpoints"] == chosen["initial_native_endpoints"]
        assert actual["file"] == "examples/data/seestar-series34/" + chosen["frame_id"] + ".fit"
        assert actual["sha256"] == frames[chosen["frame_id"]]["sha256"]
        assert actual["bytes"] == frames[chosen["frame_id"]]["bytes"]
        assert actual["visual_status"] == chosen["visual_status"]
    assert profile["frames"][0]["initial_native_endpoints"][0][0] < 0
    assert profile["frames"][3]["initial_native_endpoints"][1][0] > 1079
    assert profile["scientific_status"] == "not_assessed" and not profile["identities_confirmed"]
    assert sum(row["bytes"] for row in profile["frames"]) == 16_611_840


def test_traced_synthetic_measurement_matches_uninstrumented_historical_function(recipe):
    """FR : Même calcul sur tableau inventé, aucune étiquette réelle. EN: Same synthetic calculation."""
    image = _synthetic_image()
    initial = [[0, 48], [127, 60.7]]
    with warnings.catch_warnings(record=True) as expected_warnings:
        warnings.simplefilter("always")
        expected = _direct_line_fit()(image.copy(), copy.deepcopy(initial))
    actual = recipe.trace_measurement(image, initial, input_kind="synthetic_fixture")
    assert actual["historical_result"] == expected
    assert actual["execution"]["returned"] and actual["execution"]["exception"] is None
    assert actual["execution"]["warnings"] == [
        {"category": row.category.__name__, "message": str(row.message)} for row in expected_warnings
    ]
    assert actual["optimizer"]["powell_call_count"] == 1
    assert actual["input_kind"] == "synthetic_fixture"
    assert actual["scientific_status"] == "not_assessed" and not actual["identities_confirmed"]
    json.dumps(actual, allow_nan=False)


def test_factory_extraction_never_uses_l1_synthetic_diagnostic_entry_points(recipe, monkeypatch):
    """FR : Seule la fabrique L1 est compilée. EN: Compile the L1 factory, never its synthetic cases."""
    original_compile = builtins.compile
    compiled_names = []

    def checked_compile(source, filename, *args, **kwargs):
        if isinstance(source, ast.Module) and "diagnose_line_measurement.py" in str(filename):
            names = [node.name for node in source.body if isinstance(node, ast.FunctionDef)]
            compiled_names.append(names)
            assert names == ["_source_function", "_isolated_line_fit"]
            assert not any(isinstance(node, (ast.Import, ast.ImportFrom)) for node in source.body)
        return original_compile(source, filename, *args, **kwargs)

    monkeypatch.setattr(builtins, "compile", checked_compile)
    recipe.source_profile()
    assert compiled_names
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    calls = {node.func.id if isinstance(node.func, ast.Name) else node.func.attr
             for node in ast.walk(tree) if isinstance(node, ast.Call)
             and isinstance(node.func, (ast.Name, ast.Attribute))}
    assert not calls.intersection({"fixed_cases", "diagnose_case", "diagnose"})


@pytest.mark.parametrize("relative", [
    "examples/data/seestar-series34/manifest.json",
    "examples/data/seestar-series34/review-selection.json",
    "examples/diagnose_line_measurement.py",
    "examples/satellite_recipe/imaging.py",
])
def test_changed_public_metadata_or_factory_is_refused_without_opening_fits(recipe, workspace, monkeypatch, relative):
    """FR : Copies de JSON/code publics, jamais de pixels. EN: Public JSON/code copies, never pixels."""
    checkout = workspace / "synthetic-checkout"
    names = ["examples/data/seestar-series34/manifest.json",
             "examples/data/seestar-series34/review-selection.json",
             "examples/diagnose_line_measurement.py", "examples/satellite_recipe/imaging.py"]
    for name in names:
        target = checkout / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((ROOT / name).read_bytes())
    changed = checkout / relative
    changed.write_bytes(changed.read_bytes() + b"\n ")
    monkeypatch.setattr(recipe, "ROOT", checkout)

    def no_fits(*args, **kwargs):
        raise AssertionError("Metadata validation must not open FITS / Métadonnées sans FITS")

    monkeypatch.setattr(recipe.fits, "open", no_fits)
    with pytest.raises(ValueError):
        recipe.source_profile()


def test_audit_of_four_synthetic_files_preserves_provenance_sources_and_strict_outputs(recipe, fixture_profile, workspace):
    """FR : Un identifiant public ne transforme pas une fixture en réel. EN: IDs do not make fixtures real."""
    profile = copy.deepcopy(fixture_profile)
    before = {row["file"]: _sha(ROOT / row["file"]) for row in profile["frames"]}
    frozen_code = {_sha(FACTORY), _sha(SOURCE)}
    output = workspace / "synthetic-audit"
    report = recipe.audit(output, _fixture_profile=profile)
    assert profile == fixture_profile
    assert report["input_kind"] == report["source_profile"]["input_kind"] == "synthetic_fixture"
    assert report["frame_ids"] == [row["frame_id"] for row in report["records"]] == FRAME_IDS
    assert report["scientific_status"] == "not_assessed" and not report["identities_confirmed"]
    assert report["all_inputs_unchanged"]
    assert report["historical_function"]["original_sha256"] == PINS["imaging"]
    assert report["historical_function"]["isolated_function_ast_equal"]
    policy = report["loading_policy"]
    assert policy["estimated_bytes_per_frame"] == 1_048_576
    assert policy["maximum_load_bytes"] == 268_435_456
    assert policy["simultaneous_frames"] == 1 and not policy["process_peak_measured"]
    for record, frame in zip(report["records"], profile["frames"]):
        assert record["measurement"]["input_kind"] == "synthetic_fixture"
        assert record["measurement"]["scientific_status"] == "not_assessed"
        assert not record["measurement"]["identities_confirmed"]
        assert record["input_integrity"]["before_sha256"] == record["input_integrity"]["after_sha256"] == before[frame["file"]]
        assert _sha(ROOT / frame["file"]) == before[frame["file"]]
    assert {_sha(FACTORY), _sha(SOURCE)} == frozen_code
    assert json.loads((output / "audit.json").read_text(encoding="utf-8")) == report
    json.dumps(report, allow_nan=False)
    with (output / "summary.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert [row["frame_id"] for row in rows] == FRAME_IDS
    assert all(row["input_kind"] == "synthetic_fixture" for row in rows)


def test_slightly_off_frame_initial_points_reach_measurement_unchanged(recipe, fixture_profile, workspace, monkeypatch):
    """FR : Les points initiaux ne sont pas des détections bornées. EN: Initial points need not be in-frame."""
    profile = copy.deepcopy(fixture_profile)
    points = [[-0.25, 47.975], [127.1560646686949, 60.71560646686949]]
    profile["frames"][0]["initial_native_endpoints"] = copy.deepcopy(points)
    original_trace = recipe.trace_measurement
    received = []

    def capture(image, initial, *, input_kind):
        received.append(copy.deepcopy(initial))
        return original_trace(image, initial, input_kind=input_kind)

    monkeypatch.setattr(recipe, "trace_measurement", capture)
    report = recipe.audit(workspace / "synthetic-off-frame-initial", _fixture_profile=profile)
    assert received[0] == points
    assert report["source_profile"]["frames"][0]["initial_native_endpoints"] == points
    assert report["input_kind"] == "synthetic_fixture"
    assert report["records"][0]["measurement"]["execution"]["returned"]


@pytest.mark.parametrize("storage", ["float64", "uint16_bzero"])
def test_readonly_decoding_equals_installed_fits_getdata_on_synthetic_files(recipe, fixture_profile, workspace, monkeypatch, storage):
    """FR : Comparer le décodage installé, y compris BZERO. EN: Compare installed decoding, including BZERO."""
    profile = copy.deepcopy(fixture_profile)
    path = workspace / f"synthetic-decoding-{storage}.fits"
    yy, xx = np.indices((128, 128))
    values = (_synthetic_image() if storage == "float64" else ((yy * 503 + xx * 257) % 65536).astype(np.uint16))
    fits.writeto(path, values, header=fits.Header({"GARSYNTH": True, "OBJECT": "SYNTHETIC-DECODE"}))
    expected = fits.getdata(path, memmap=False)
    if storage == "uint16_bzero":
        assert fits.getheader(path)["BZERO"] == 32768
        assert expected.dtype == np.dtype("uint16")
    profile["frames"][0].update(file=path.relative_to(ROOT).as_posix(), sha256=_sha(path), bytes=path.stat().st_size)
    raw_before = path.read_bytes()
    original_open, original_trace = recipe.fits.open, recipe.trace_measurement
    openings, decoded = [], []

    def observed_open(file, *args, **kwargs):
        openings.append((Path(file), kwargs.copy()))
        assert kwargs.get("mode") == "readonly" and kwargs.get("memmap") is False
        return original_open(file, *args, **kwargs)

    def observed_measurement(image, initial, *, input_kind):
        decoded.append(np.asarray(image).copy())
        assert input_kind == "synthetic_fixture"
        return original_trace(image, initial, input_kind=input_kind)

    monkeypatch.setattr(recipe.fits, "open", observed_open)
    monkeypatch.setattr(recipe, "trace_measurement", observed_measurement)
    recipe.audit(workspace / f"synthetic-decoded-{storage}", _fixture_profile=profile)
    assert len(openings) == 8 and len(decoded) == 4
    np.testing.assert_array_equal(decoded[0], expected)
    assert decoded[0].dtype == expected.dtype
    assert path.read_bytes() == raw_before


def _no_pixels(monkeypatch):
    """FR : La propriété data ne peut pas être consultée. EN: Prevent even consulting pixel data."""
    def forbidden(self):
        raise AssertionError("Pixels must not be accessed / Aucun accès aux pixels")
    monkeypatch.setattr(fits.PrimaryHDU, "data", property(forbidden))


@pytest.mark.parametrize("change", ["last_hash", "last_size", "wrong_provenance", "wrong_order", "duplicate_id", "extra_selection", "budget"])
def test_preconditions_refuse_entire_batch_before_any_fits_open(recipe, fixture_profile, workspace, monkeypatch, change):
    """FR : Même la dernière entrée doit être vérifiée avant pixels. EN: Check even the last entry first."""
    profile = copy.deepcopy(fixture_profile)
    if change == "last_hash":
        profile["frames"][-1]["sha256"] = "0" * 64
    elif change == "last_size":
        profile["frames"][-1]["bytes"] += 1
    elif change == "wrong_provenance":
        profile["input_kind"] = "public_real_frames"
    elif change == "wrong_order":
        profile["frames"].reverse()
    elif change == "duplicate_id":
        profile["frames"][-1]["frame_id"] = FRAME_IDS[0]
    elif change == "extra_selection":
        profile["frames"].append(copy.deepcopy(profile["frames"][0]))
    else:
        profile["expected_shape"] = [8192, 8192]

    def forbidden_open(*args, **kwargs):
        raise AssertionError("All preconditions before FITS / Préconditions avant FITS")

    monkeypatch.setattr(recipe.fits, "open", forbidden_open)
    output = workspace / f"synthetic-refused-{change}"
    with pytest.raises(ValueError):
        recipe.audit(output, _fixture_profile=profile)
    assert not output.exists()


@pytest.mark.parametrize("format_case", ["cube", "empty_primary_with_extension"])
def test_last_invalid_format_is_refused_before_first_pixel(recipe, fixture_profile, workspace, monkeypatch, format_case):
    """FR : Aucun repli sur une extension d'image. EN: Never fall back to an image extension."""
    profile = copy.deepcopy(fixture_profile)
    path = workspace / f"synthetic-invalid-{format_case}.fits"
    if format_case == "cube":
        fits.writeto(path, np.zeros((2, 128, 128)), header=fits.Header({"GARSYNTH": True}))
    else:
        fits.HDUList([fits.PrimaryHDU(), fits.ImageHDU(np.zeros((128, 128)))]).writeto(path)
    profile["frames"][-1].update(file=path.relative_to(ROOT).as_posix(), sha256=_sha(path), bytes=path.stat().st_size)
    _no_pixels(monkeypatch)
    output = workspace / f"synthetic-format-refused-{format_case}"
    with pytest.raises(ValueError):
        recipe.audit(output, _fixture_profile=profile)
    assert not output.exists()


def test_optimizer_exception_is_preserved_with_unknown_measurement_fields(recipe, monkeypatch):
    """FR : Panne simulée du backend, pas preuve sur Powell. EN: Stubbed backend error, not Powell evidence."""
    def unavailable(*args, **kwargs):
        raise RuntimeError("synthetic test backend unavailable")

    monkeypatch.setattr(recipe.optimize, "minimize", unavailable)
    result = recipe.trace_measurement(_synthetic_image(), [[0, 48], [127, 60.7]], input_kind="synthetic_fixture")
    assert not result["execution"]["returned"]
    assert result["execution"]["exception"] == {"type": "RuntimeError", "message": "synthetic test backend unavailable"}
    assert result["historical_result"] is None
    assert result["result_finiteness"]["all_numeric_finite"] is None
    assert result["result_finiteness"]["native_endpoints_finite"] is None
    assert result["historical_serialization"]["success"] is None
    assert result["optimizer"]["calls"][0]["result"] is None
    json.dumps(result, allow_nan=False)


def test_absent_optimizer_status_is_unknown_even_if_coordinates_are_finite(recipe, monkeypatch):
    """FR : Retour de test incomplet, sans inventer de statut. EN: Incomplete test reply keeps unknown status."""
    def incomplete_reply(function, x0, **kwargs):
        return SimpleNamespace(x=np.asarray(x0).copy(), message="synthetic reply without convergence status")

    monkeypatch.setattr(recipe.optimize, "minimize", incomplete_reply)
    result = recipe.trace_measurement(_synthetic_image(), [[0, 48], [127, 60.7]], input_kind="synthetic_fixture")
    assert result["execution"]["returned"]
    assert result["result_finiteness"]["native_endpoints_finite"]
    answer = result["optimizer"]["calls"][0]["result"]
    assert answer["status"] is None and answer["success"] is None
    assert result["scientific_status"] == "not_assessed" and not result["identities_confirmed"]
    json.dumps(result, allow_nan=False)


def _forbid_writes(monkeypatch):
    """FR : Le refus doit précéder toute tentative d'écriture. EN: Reject before any write attempt."""
    original_builtin, original_io, original_os = builtins.open, io.open, os.open

    def no_write(*args, **kwargs):
        raise AssertionError("Writing forbidden on refusal / Écriture interdite après refus")

    def checked_builtin(file, mode="r", *args, **kwargs):
        assert not any(flag in mode for flag in "wax+")
        return original_builtin(file, mode, *args, **kwargs)

    def checked_io(file, mode="r", *args, **kwargs):
        assert not any(flag in mode for flag in "wax+")
        return original_io(file, mode, *args, **kwargs)

    def checked_os(file, flags, *args, **kwargs):
        assert not flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)
        return original_os(file, flags, *args, **kwargs)

    monkeypatch.setattr(Path, "mkdir", no_write)
    monkeypatch.setattr(Path, "write_text", no_write)
    monkeypatch.setattr(Path, "write_bytes", no_write)
    monkeypatch.setattr(builtins, "open", checked_builtin)
    monkeypatch.setattr(io, "open", checked_io)
    monkeypatch.setattr(os, "open", checked_os)


def test_existing_output_remains_unchanged_without_any_write_attempt(recipe, fixture_profile, workspace, monkeypatch):
    """FR : Garder une preuve existante intacte. EN: Preserve an existing record intact."""
    output = workspace / "synthetic-existing"
    output.mkdir()
    marker = output / "synthetic-marker.txt"
    marker.write_bytes(b"preserved fictional result")
    _forbid_writes(monkeypatch)
    with pytest.raises(ValueError):
        recipe.audit(output, _fixture_profile=fixture_profile)
    assert marker.read_bytes() == b"preserved fictional result"
    assert list(output.iterdir()) == [marker]


@pytest.mark.parametrize("where", ["root", "local_root", "outside_local", "parent_escape"])
def test_output_outside_private_dedicated_folder_is_rejected_without_writing(recipe, fixture_profile, monkeypatch, where):
    """FR : Aucun produit public ou partagé écrit. EN: Write no public or shared output."""
    destination = {"root": ROOT, "local_root": ROOT / "local",
                   "outside_local": ROOT / f"synthetic-refused-{uuid.uuid4().hex}",
                   "parent_escape": ROOT / "local" / ".." / f"synthetic-refused-{uuid.uuid4().hex}"}[where]
    _forbid_writes(monkeypatch)
    with pytest.raises(ValueError):
        recipe.audit(destination, _fixture_profile=fixture_profile)


@pytest.mark.parametrize("kind", ["symlink", "junction"])
@pytest.mark.parametrize("component", ["output_parent", "output", "input_parent", "input"])
def test_link_or_junction_is_refused_without_pixels_or_writes(recipe, fixture_profile, workspace, monkeypatch, kind, component):
    """FR : Simuler les métadonnées sans créer de lien. EN: Simulate metadata without creating links."""
    output = workspace / "synthetic-new-parent" / "audit"
    source = ROOT / fixture_profile["frames"][-1]["file"]
    linked = {"output_parent": output.parent, "output": output,
              "input_parent": source.parent, "input": source}[component]
    original_lstat = Path.lstat
    metadata = SimpleNamespace(st_mode=stat.S_IFLNK if kind == "symlink" else stat.S_IFDIR,
                               st_file_attributes=0 if kind == "symlink" else stat.FILE_ATTRIBUTE_REPARSE_POINT)

    def fake_lstat(path, *args, **kwargs):
        return metadata if path == linked else original_lstat(path, *args, **kwargs)

    def no_fits(*args, **kwargs):
        raise AssertionError("Reject links before FITS / Refuser les liens avant FITS")

    monkeypatch.setattr(Path, "lstat", fake_lstat)
    monkeypatch.setattr(recipe.fits, "open", no_fits)
    _forbid_writes(monkeypatch)
    with pytest.raises(ValueError):
        recipe.audit(output, _fixture_profile=fixture_profile)


def test_synthetic_profile_cannot_point_to_a_source_outside_local(recipe, fixture_profile, workspace, monkeypatch):
    """FR : Rejeter le chemin avant tout sondage de fichier. EN: Reject the path before probing files."""
    profile = copy.deepcopy(fixture_profile)
    profile["frames"][-1]["file"] = "synthetic-nonlocal-file.fits"
    outside = ROOT / "synthetic-nonlocal-file.fits"
    original_lstat = Path.lstat

    def checked_lstat(path, *args, **kwargs):
        assert path != outside
        return original_lstat(path, *args, **kwargs)

    monkeypatch.setattr(Path, "lstat", checked_lstat)
    _forbid_writes(monkeypatch)
    with pytest.raises(ValueError):
        recipe.audit(workspace / "synthetic-nonlocal-refused", _fixture_profile=profile)
