# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Contrôler la référence guidée avec des pixels entièrement fictifs.

Les preuves S1 privées de ces tests sont aussi inventées. Aucun manifeste réel,
support source ou catalogue n'est consulté. Géométrie préparée ne signifie ni
modèle ajusté, contrôle indépendant réussi ou mouvement mesuré.
EN: Check guided-reference preparation with entirely synthetic pixels.
Even private-kind S1 evidence is invented here. No real manifest, source medium
or catalogue is read. Prepared geometry means neither a fitted model, passed
independent control nor measured motion. Tests are internal software checks.
"""

import copy
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import socket
import stat
from types import SimpleNamespace
import uuid

import numpy as np
from astropy.io import fits
import pytest

from gar import registration
from gar import archive_processing


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "examples/assess_guided_reference.py"
PRIVATE = ROOT / "local/ts2a-synthetic-tests"
GIB = 1024**3


def _sha(path):
    """FR : Hacher seulement les fichiers autorisés. EN: Hash only permitted files."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _save(path, value):
    """FR : Écrire un JSON de fixture strict. EN: Write strict fixture JSON."""
    path.write_text(json.dumps(value, allow_nan=False, indent=2), encoding="utf-8")


@pytest.fixture
def workspace():
    """FR : Garder les preuves sans nettoyage Windows. EN: Preserve evidence without Windows cleanup."""
    base = PRIVATE / uuid.uuid4().hex
    (base / "local").mkdir(parents=True)
    return base


@pytest.fixture
def recipe(monkeypatch):
    """FR : Importer le nouveau helper, réseau bloqué. EN: Import the new helper with network blocked."""
    def no_network(*args, **kwargs):
        raise AssertionError("No network / Aucun réseau")
    monkeypatch.setattr(socket, "create_connection", no_network)
    monkeypatch.setattr(socket.socket, "connect", no_network)
    spec = importlib.util.spec_from_file_location("synthetic_guided_reference", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "resource_snapshot", lambda path: {
        "disk_free_bytes": 20 * GIB, "available_memory_bytes": 12 * GIB})
    return module


def _inputs(base, *, image=None, private=False, region=None):
    """FR : Une pose fictive et, au besoin, une preuve S1 fictive.
    Même input_kind privé dans ce test ne provient jamais d'une observation.
    EN: One invented frame and, when needed, invented S1 evidence.
    Even private-kind fixtures here never originate from an observation.
    """
    image = np.full((320, 320), 100, dtype=np.uint16) if image is None else image
    path = base / "local/synthetic-reference.fits"
    header = fits.Header({"OBJECT": "FICTIONAL TARGET", "INSTRUME": "Synthetic camera", "EXPTIME": 10.0})
    if not private:
        header["GARSYNTH"] = True
    fits.writeto(path, image, header)
    digest = _sha(path)
    plan = dict(reference_plan_schema_version="1.0",
                input_kind="private_local_copy" if private else "synthetic",
                frame=dict(local_copy="local/synthetic-reference.fits", sha256=digest, record_id=7),
                region=region or dict(x=160.0, y=160.0, exclusion_radius_pixels=30.0))
    evidence_path = base / "local/synthetic-s1-evidence.json"
    evidence = dict(observation_schema_version="1.0", record_kind="session_observation",
                    epochs=[dict(epoch=0, record_id=7, status="reference_identity", pixels_decoded=True)],
                    inputs=[dict(record_id=7, expected_sha256=digest, before_sha256=digest,
                                 after_sha256=digest, integrity="unchanged")])
    if private:
        _save(evidence_path, evidence)
        plan["s1_evidence"] = dict(path="local/synthetic-s1-evidence.json", sha256=_sha(evidence_path))
    plan_path = base / "local/synthetic-plan.json"
    _save(plan_path, plan)
    return SimpleNamespace(base=base, frame=path, plan=plan, plan_path=plan_path,
                           evidence=evidence, evidence_path=evidence_path,
                           output=base / "local/synthetic-assessment", image=image)


def _run(recipe, fixture):
    """FR : Appeler seulement la recette nouvelle. EN: Call only the new recipe."""
    return recipe.assess_reference(fixture.plan_path, fixture.output, base=fixture.base)


def _no_pixels(recipe, monkeypatch):
    """FR : Le refus doit précéder tout décodage. EN: Refusal must precede any decoding."""
    def forbidden(*args, **kwargs):
        raise AssertionError("Pixels accessed before refusal / Pixels lus avant refus")
    monkeypatch.setattr(recipe, "_read_image", forbidden)


def _source_guard(monkeypatch):
    """FR : Aucun sondage d'étiquette de support. EN: Never probe a source-medium label."""
    for method in ("open", "stat", "lstat", "exists", "is_file", "resolve"):
        original = getattr(Path, method)
        def guarded(path, *args, _original=original, **kwargs):
            assert not str(path).upper().startswith(("E:", "Z:")), "External source was probed"
            return _original(path, *args, **kwargs)
        monkeypatch.setattr(Path, method, guarded)


@pytest.mark.parametrize("payload", [b'{"region":', b'{"reference_plan_schema_version":"1.0","reference_plan_schema_version":"2.0"}',
                                      b'{"x":NaN}', b'{"x":Infinity}', b'{"x":1e999}'])
def test_strict_json_refuses_before_output_and_pixels(recipe, workspace, monkeypatch, payload):
    """FR : Ne pas écraser une clé ou accepter un non-fini JSON. EN: Reject duplicate keys and nonfinite JSON."""
    fixture = _inputs(workspace)
    fixture.plan_path.write_bytes(payload)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert not fixture.output.exists()


@pytest.mark.parametrize("mutation", ["frame_hash", "frame_record", "region_nan", "region_infinity", "negative_radius"])
def test_invalid_plan_or_frame_identity_fails_before_output(recipe, workspace, monkeypatch, mutation):
    """FR : Aucune donnée de remplacement pour une entrée invalide. EN: Do not invent replacements for invalid input."""
    fixture = _inputs(workspace)
    if mutation == "frame_hash":
        fixture.plan["frame"]["sha256"] = "0" * 64
    elif mutation == "frame_record":
        fixture.plan["frame"]["record_id"] = True
    elif mutation == "region_nan":
        fixture.plan["region"]["x"] = float("nan")
    elif mutation == "region_infinity":
        fixture.plan["region"]["x"] = float("inf")
    else:
        fixture.plan["region"]["exclusion_radius_pixels"] = -1
    # FR : Non-finis délibérés pour contrôler le lecteur, pas un JSON de résultat.
    # EN: Deliberate nonfinite input tests the reader, never a result JSON.
    fixture.plan_path.write_text(json.dumps(fixture.plan), encoding="utf-8")
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert not fixture.output.exists()


@pytest.mark.parametrize("mutation", ["missing", "hash", "wrong_record", "wrong_frame_hash", "duplicate_input", "wrong_epoch",
                                      "duplicate_epoch_zero", "not_reference", "not_decoded"])
def test_private_s1_evidence_is_required_and_exact_even_with_invented_data(recipe, workspace, monkeypatch, mutation):
    """FR : Une preuve S1 fictive contradictoire est refusée avant pixels.
    EN: Reject contradictory invented S1 evidence before pixels.
    """
    fixture = _inputs(workspace, private=True)
    if mutation == "missing":
        fixture.plan.pop("s1_evidence")
    elif mutation == "hash":
        fixture.plan["s1_evidence"]["sha256"] = "0" * 64
    else:
        if mutation == "wrong_record":
            fixture.evidence["epochs"][0]["record_id"] = 9
        elif mutation == "wrong_frame_hash":
            fixture.evidence["inputs"][0]["after_sha256"] = "0" * 64
        elif mutation == "duplicate_input":
            fixture.evidence["inputs"].append(copy.deepcopy(fixture.evidence["inputs"][0]))
        elif mutation == "wrong_epoch":
            fixture.evidence["epochs"][0]["epoch"] = 1
        elif mutation == "duplicate_epoch_zero":
            fixture.evidence["epochs"].append(copy.deepcopy(fixture.evidence["epochs"][0]))
        elif mutation == "not_reference":
            fixture.evidence["epochs"][0]["status"] = "strict_model_accepted"
        else:
            fixture.evidence["epochs"][0]["pixels_decoded"] = False
        _save(fixture.evidence_path, fixture.evidence)
        fixture.plan["s1_evidence"]["sha256"] = _sha(fixture.evidence_path)
    _save(fixture.plan_path, fixture.plan)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert not fixture.output.exists()


@pytest.mark.parametrize("component", ["plan", "frame", "evidence", "output"])
def test_escaped_or_source_paths_are_rejected_before_probe(recipe, workspace, monkeypatch, component):
    """FR : Borner les chemins avant tout accès au support. EN: Bound paths before any medium access."""
    fixture = _inputs(workspace, private=True)
    if component == "plan":
        fixture.plan_path = Path("E:/never-probe/synthetic-plan.json")
    elif component == "frame":
        fixture.plan["frame"]["local_copy"] = "E:/never-probe/synthetic.fits"
    elif component == "evidence":
        fixture.plan["s1_evidence"]["path"] = "E:/never-probe/evidence.json"
    else:
        fixture.output = Path("E:/never-probe/output")
    if component != "plan":
        _save(fixture.plan_path, fixture.plan)
    _source_guard(monkeypatch)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)


@pytest.mark.parametrize("kind", ["symlink", "junction"])
@pytest.mark.parametrize("component", ["plan", "frame", "evidence", "output_parent"])
def test_links_and_junctions_refuse_before_pixels(recipe, workspace, monkeypatch, kind, component):
    """FR : Tester les marqueurs de liens sans privilèges Windows. EN: Test link markers without Windows privileges."""
    fixture = _inputs(workspace, private=True)
    fixture.output = workspace / "local/new-parent/output"
    linked = {"plan": fixture.plan_path, "frame": fixture.frame,
              "evidence": fixture.evidence_path, "output_parent": fixture.output.parent}[component]
    original = Path.lstat
    flags = SimpleNamespace(st_mode=stat.S_IFLNK if kind == "symlink" else stat.S_IFDIR,
                            st_file_attributes=0 if kind == "symlink" else stat.FILE_ATTRIBUTE_REPARSE_POINT)
    def marked(path, *args, **kwargs):
        return flags if path == linked else original(path, *args, **kwargs)
    monkeypatch.setattr(Path, "lstat", marked)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)


@pytest.mark.parametrize("resource", ["disk", "memory", "unknown_disk", "unknown_memory"])
def test_insufficient_or_unknown_resources_keep_partial_without_pixels(recipe, workspace, monkeypatch, resource):
    """FR : Le bilan de réserve n'est pas une mesure ni un succès de préparation.
    EN: A resource refusal is neither a measurement nor successful preparation.
    """
    fixture = _inputs(workspace)
    snapshot = {"disk_free_bytes": 20 * GIB, "available_memory_bytes": 12 * GIB}
    snapshot.update({"disk": {"disk_free_bytes": 3 * GIB + 512 * 1024**2 - 1},
                     "memory": {"available_memory_bytes": 8 * 320 * 320 * 8 + GIB - 1},
                     "unknown_disk": {"disk_free_bytes": None},
                     "unknown_memory": {"available_memory_bytes": None}}[resource])
    monkeypatch.setattr(recipe, "resource_snapshot", lambda path: snapshot)
    _no_pixels(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["diagnostic_complete"] is False
    assert (fixture.output / "reference.json").is_file()


def test_existing_output_is_not_replaced(recipe, workspace, monkeypatch):
    """FR : Garder l'ancien essai intact. EN: Preserve an existing trial."""
    fixture = _inputs(workspace)
    fixture.output.mkdir()
    marker = fixture.output / "synthetic-preserved.txt"
    marker.write_text("preserve", encoding="utf-8")
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert marker.read_text(encoding="utf-8") == "preserve"
    assert list(fixture.output.iterdir()) == [marker]


def _role_points():
    """FR : Carré et deux points de bord, avec égalités géométriques connues.
    EN: Square and two edge points with known geometric ties.
    """
    return np.array([[20., 20.], [220., 20.], [20., 220.], [220., 220.],
                     [120., 20.], [20., 120.]])


def test_roles_use_maximum_area_then_disjoint_maximum_distance_with_index_ties(recipe):
    """FR : Trois futurs ajustements et deux contrôles fixes, sans modèle calculé.
    EN: Fix three future fit points and two controls without fitting a model.
    """
    region = dict(x=80., y=80., exclusion_radius_pixels=10.)
    result = recipe.select_roles(_role_points(), region)
    assert result["fit_indices"] == [0, 1, 2]
    assert result["control_indices"] == [3, 4]
    assert set(result["fit_indices"]).isdisjoint(result["control_indices"])
    assert result["triangle_area_pixels2"] == pytest.approx(20_000.)
    assert result["triangle_minimum_height_pixels"] == pytest.approx(200 / np.sqrt(2))
    assert result["control_distance_pixels"] == pytest.approx(np.sqrt(50_000))
    assert result["prepared_for_guided_stellar_fit"] is True
    assert result["region_center_inside_triangle"] is True
    assert result["exclusion_circle_inside_triangle"] is True
    assert "model" not in result and "residuals" not in result


def test_triangle_region_flags_do_not_reassign_roles_or_turn_into_fitted_checks(recipe):
    """FR : Conserver le triangle choisi même si la région déborde.
    EN: Preserve the chosen triangle even when the region extends outside it.
    """
    partial_circle = recipe.select_roles(_role_points(), dict(x=80., y=80., exclusion_radius_pixels=80.))
    assert partial_circle["region_center_inside_triangle"] is True
    assert partial_circle["exclusion_circle_inside_triangle"] is False
    outside = recipe.select_roles(_role_points(), dict(x=200., y=200., exclusion_radius_pixels=5.))
    assert outside["region_center_inside_triangle"] is False
    assert outside["exclusion_circle_inside_triangle"] is False
    for result in (partial_circle, outside):
        assert result["fit_indices"] == [0, 1, 2]
        assert result["control_indices"] == [3, 4]
        assert result["prepared_for_guided_stellar_fit"] is True


@pytest.mark.parametrize("points", [np.array([[10., 10.], [100., 10.], [10., 100.], [100., 100.]]),
                                   np.column_stack([np.arange(6.) * 30 + 20, np.full(6, 40.)]),
                                   np.array([[20., 20.], [220., 20.], [20., 39.], [60., 25.], [110., 24.]])])
def test_too_few_or_degenerate_references_are_not_prepared(recipe, points):
    """FR : Quatre points ou une hauteur trop faible restent refusés.
    EN: Four points or insufficient triangle height remain unprepared.
    """
    result = recipe.select_roles(points, dict(x=120., y=120., exclusion_radius_pixels=10.))
    assert result["prepared_for_guided_stellar_fit"] is False
    if len(points) >= 5 and result["triangle_minimum_height_pixels"] is not None:
        assert result["triangle_minimum_height_pixels"] < 20


def test_eighty_one_eligible_references_refuse_geometry_without_truncation(recipe, monkeypatch):
    """FR : Le plafond prépublié précède les combinaisons cubiques.
    EN: The preregistered cap precedes cubic triangle enumeration.
    """
    points = np.column_stack([np.arange(81.) * 2 + 20, np.arange(81.) % 7 * 15 + 20])
    if hasattr(recipe, "combinations"):
        monkeypatch.setattr(recipe, "combinations", lambda *a, **k: pytest.fail("Enumerated triangles above cap"))
    result = recipe.select_roles(points, dict(x=160., y=160., exclusion_radius_pixels=10.))
    assert result["reason"] == "resource_geometry_limit"
    assert result["eligible_count"] == 81
    assert result["fit_indices"] == [] and result["control_indices"] == []
    assert result["prepared_for_guided_stellar_fit"] is False


def test_triangle_minimum_height_twenty_is_inclusive(recipe):
    """FR : Le seuil fixé vaut vingt, sans le relever après contrôle.
    EN: The fixed height threshold includes twenty, without post-check tuning.
    """
    points = np.array([[20., 20.], [120., 20.], [70., 40.], [60., 25.], [80., 25.]])
    region = dict(x=70., y=27., exclusion_radius_pixels=1.)
    result = recipe.select_roles(points, region)
    assert result["triangle_minimum_height_pixels"] == 20
    assert result["prepared_for_guided_stellar_fit"] is True
    points[2, 1] = 39.999
    assert recipe.select_roles(points, region)["prepared_for_guided_stellar_fit"] is False


def _fixed_detections(recipe, monkeypatch, points=None):
    """FR : Doubler seulement la détection pour isoler les calculs suivants.
    EN: Double only detection to isolate downstream numerical calculations.
    """
    points = _role_points() if points is None else np.asarray(points, dtype=float)
    monkeypatch.setattr(recipe, "detect", lambda image: (points.copy(), {"synthetic_double": True}))


def test_aperture_statistics_and_closed_annulus_use_native_pixels(recipe, monkeypatch):
    """FR : Un pixel ajouté à un fond constant donne des comptes vérifiables.
    EN: One boosted pixel on a constant background gives independently checkable counts.
    """
    image = np.full((320, 320), 100., dtype=float)
    image[160, 160] = 300.
    _fixed_detections(recipe, monkeypatch)
    region = dict(x=160., y=160., exclusion_radius_pixels=30.)
    result = recipe.analyse_image(image, region)
    assert result["background"]["median_adu"] == 100
    assert [a["radius_pixels"] for a in result["apertures"]] == [8, 16, 24, 32, 48, 64]
    yy, xx = np.mgrid[:320, :320]
    for aperture in result["apertures"]:
        radius = aperture["radius_pixels"]
        mask = (xx - 160)**2 + (yy - 160)**2 <= radius**2
        count = int(mask.sum())
        assert aperture["full_support"] is True
        assert aperture["pixel_count"] == aperture["finite_count"] == count
        assert aperture["nonfinite_count"] == aperture["saturated_count"] == 0
        assert aperture["min_adu"] == aperture["median_adu"] == 100
        assert aperture["max_adu"] == 300
        assert aperture["mean_adu"] == pytest.approx(100 + 200 / count)
        assert aperture["std_adu"] == pytest.approx(200 * np.sqrt(count - 1) / count)
    # FR : Les deux frontières appartiennent à l'anneau fermé annoncé.
    # EN: Both boundaries belong to the declared closed annulus.
    annulus = (80**2 <= (xx - 160)**2 + (yy - 160)**2) & ((xx - 160)**2 + (yy - 160)**2 <= 120**2)
    assert result["background"]["pixel_count"] == int(annulus.sum())


def test_nonfinite_and_exact_saturation_remain_diagnostic_refusals(recipe, monkeypatch):
    """FR : 65000 ADU est saturé ; NaN ne devient pas zéro.
    EN: 65000 ADU is saturated; NaN must not become zero.
    """
    image = np.full((320, 320), 100., dtype=float)
    image[160, 160] = 65000.
    image[160, 161] = np.nan
    _fixed_detections(recipe, monkeypatch)
    result = recipe.analyse_image(image, dict(x=160., y=160., exclusion_radius_pixels=30.))
    for aperture in result["apertures"]:
        assert aperture["saturated_count"] == 1
        assert aperture["nonfinite_count"] == 1
        assert aperture["finite_count"] == aperture["pixel_count"] - 1
        assert aperture["max_adu"] == 65000
        assert aperture["refusal_reasons"]
    assert result["background"]["nonfinite_count"] == 0
    image[160, 240] = np.inf
    background = recipe.analyse_image(image, dict(x=160., y=160., exclusion_radius_pixels=30.))["background"]
    assert background["nonfinite_count"] == 1
    assert background["refusal_reasons"]


def test_border_apertures_and_background_keep_all_six_radii(recipe, monkeypatch):
    """FR : Le bord refuse une ouverture, sans la supprimer du tableau.
    EN: The image edge refuses an aperture without removing its table row.
    """
    _fixed_detections(recipe, monkeypatch)
    result = recipe.analyse_image(np.full((320, 320), 100.), dict(x=5., y=5., exclusion_radius_pixels=2.))
    assert len(result["apertures"]) == 6
    assert all(aperture["full_support"] is False and aperture["refusal_reasons"] for aperture in result["apertures"])
    assert result["background"]["full_support"] is False
    assert result["background"]["refusal_reasons"]


def test_star_exclusion_support_and_overlap_flag_do_not_add_an_unplanned_veto(recipe, monkeypatch):
    """FR : Centre exclu, support huit et chevauchement sont des notions distinctes.
    EN: Centre exclusion, eight-pixel support and overlap are distinct checks.
    """
    image = np.full((320, 320), 100., dtype=float)
    image[160, 208] = np.nan
    image[160, 258] = 65000.
    points = np.array([[160., 160.], [181., 160.], [200., 160.], [250., 160.], [4., 40.],
                       [40., 40.], [280., 40.], [40., 280.], [280., 280.], [160., 280.]])
    _fixed_detections(recipe, monkeypatch, points)
    result = recipe.analyse_image(image, dict(x=160., y=160., exclusion_radius_pixels=20.))
    stars = result["stars"]
    assert len(stars) == len(points)
    assert [star["detection_index"] for star in stars] == list(range(len(points)))
    assert stars[0]["eligible"] is False
    assert stars[1]["eligible"] is True
    assert stars[1]["support_overlaps_exclusion"] is True
    assert all(stars[index]["eligible"] is False for index in (2, 3, 4))
    assert stars[2]["support"]["nonfinite_count"] == 1
    assert stars[3]["support"]["saturated_count"] == 1
    assert stars[4]["support"]["full_support"] is False
    assert sum(star["eligible"] for star in stars) == 6
    assert result["geometry"]["fit_detection_indices"] == [5, 6, 7]
    assert result["geometry"]["control_detection_indices"] == [1, 8]
    assert [star["detection_index"] for star in stars if star["future_role"] == "fit"] == [5, 6, 7]
    assert [star["detection_index"] for star in stars if star["future_role"] == "control"] == [1, 8]


def test_analysis_retains_eighty_one_stars_when_geometry_budget_refuses(recipe, monkeypatch):
    """FR : Aucun catalogue tronqué pour franchir le plafond de géométrie.
    EN: Never truncate a catalogue to bypass the geometry budget.
    """
    points = np.array([(x, y) for y in np.linspace(50., 410., 9) for x in np.linspace(50., 410., 9)])
    _fixed_detections(recipe, monkeypatch, points)
    result = recipe.analyse_image(np.full((512, 512), 100.), dict(x=256., y=256., exclusion_radius_pixels=10.))
    assert len(result["stars"]) == 81
    assert all(star["eligible"] for star in result["stars"])
    assert result["geometry"]["eligible_count"] == 81
    assert result["geometry"]["reason"] == "resource_geometry_limit"
    assert result["geometry"]["prepared_for_guided_stellar_fit"] is False


def test_scaled_fits_is_decoded_once_readonly_and_keeps_input_integrity(recipe, workspace, monkeypatch):
    """FR : Comparer le décodage échelonné à Astropy sans lire d'image réelle.
    EN: Compare scaled decoding with Astropy using only an invented image.
    """
    image = np.full((320, 320), 100., dtype=float)
    image[160, 160] = 300.
    fixture = _inputs(workspace, image=image)
    hdu = fits.PrimaryHDU(image.copy(), header=fits.Header({"GARSYNTH": True}))
    hdu.scale("int16", bscale=2, bzero=1000)
    hdu.writeto(fixture.frame, overwrite=True)
    fixture.plan["frame"]["sha256"] = _sha(fixture.frame)
    _save(fixture.plan_path, fixture.plan)
    expected = fits.getdata(fixture.frame, memmap=False)
    np.testing.assert_array_equal(expected, image)
    before = {path: _sha(path) for path in (fixture.frame, fixture.plan_path)}
    _fixed_detections(recipe, monkeypatch)
    _source_guard(monkeypatch)
    opened, decoded = [], []
    original_open, original_image = recipe.fits.open, recipe._read_image
    def readonly(path, *args, **kwargs):
        assert Path(path) == fixture.frame
        assert kwargs.get("mode") == "readonly" and kwargs.get("memmap") is False
        opened.append(kwargs.get("do_not_scale_image_data"))
        return original_open(path, *args, **kwargs)
    def image_once(path):
        data, descriptor = original_image(path)
        decoded.append(Path(path))
        np.testing.assert_array_equal(data, expected)
        return data, descriptor
    monkeypatch.setattr(recipe.fits, "open", readonly)
    monkeypatch.setattr(recipe, "_read_image", image_once)
    monkeypatch.setattr(recipe.S1, "fit_registration", lambda *a, **k: pytest.fail("No stellar fit yet"))
    monkeypatch.setattr(archive_processing, "fit_registration", lambda *a, **k: pytest.fail("No stellar fit yet"))
    result = _run(recipe, fixture)
    assert result["status"] == "complete" and result["diagnostic_complete"] is True
    assert decoded == [fixture.frame]
    assert opened == [True, False]
    assert result["before_sha256"] == result["after_sha256"] == fixture.plan["frame"]["sha256"]
    assert result["all_inputs_unchanged"] is True
    assert before == {path: _sha(path) for path in before}
    assert result["record_kind"] == "guided_reference_diagnostic"
    assert result["region_centre_manually_supplied"] is True
    assert "candidates" not in result
    for key in ("motion_measured", "condensation_centroid_measured", "stellar_model_fitted",
                "independent_controls_validated", "automatic_search_run", "natural_positive_validated",
                "identities_confirmed", "clock_qualified", "astrometry_qualified", "source_paths_accessed"):
        assert result[key] is False
    assert result["analysis"]["apertures"][0]["max_adu"] == 300
    with (fixture.output / "apertures.csv").open(encoding="utf-8", newline="") as stream:
        assert [int(row["radius_pixels"]) for row in csv.DictReader(stream)] == [8, 16, 24, 32, 48, 64]
    with (fixture.output / "stars.csv").open(encoding="utf-8", newline="") as stream:
        assert len(list(csv.DictReader(stream))) == len(result["analysis"]["stars"])
    assert set(result["media"]) == {"reference.png", "apertures.png"}


def test_valid_private_evidence_remains_provenance_not_physical_identity(recipe, workspace, monkeypatch):
    """FR : Une preuve privée fictive lie les octets, pas une identité astronomique.
    EN: Invented private evidence binds bytes, not an astronomical identity.
    """
    fixture = _inputs(workspace, private=True)
    _fixed_detections(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "complete"
    assert result["s1_evidence"]["status"] == "matched"
    assert result["s1_evidence"]["first_epoch_record_id"] == 7
    assert result["s1_evidence"]["independent_identity_verified"] is False
    assert result["all_inputs_unchanged"] is True
    assert result["identities_confirmed"] is False


@pytest.mark.parametrize("wrong_kind", ["synthetic_without_marker", "private_with_synthetic_marker"])
def test_declared_origin_cannot_silently_override_header_marker(recipe, workspace, monkeypatch, wrong_kind):
    """FR : Ne pas transformer un marqueur fictif en observation privée.
    EN: Do not turn a synthetic marker into a private observation declaration.
    """
    fixture = _inputs(workspace, private=True)
    if wrong_kind == "synthetic_without_marker":
        fixture.plan["input_kind"] = "synthetic"
    else:
        fits.setval(fixture.frame, "GARSYNTH", value=True)
        digest = _sha(fixture.frame)
        fixture.plan["frame"]["sha256"] = digest
        for key in ("expected_sha256", "before_sha256", "after_sha256"):
            fixture.evidence["inputs"][0][key] = digest
        _save(fixture.evidence_path, fixture.evidence)
        fixture.plan["s1_evidence"]["sha256"] = _sha(fixture.evidence_path)
    _save(fixture.plan_path, fixture.plan)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert not fixture.output.exists()


@pytest.mark.parametrize("component,limit", [("plan", 1024**2), ("evidence", 4 * 1024**2)])
def test_metadata_read_budgets_refuse_before_pixels(recipe, workspace, monkeypatch, component, limit):
    """FR : Borner aussi les JSON de preuve, pas seulement les pixels.
    EN: Bound evidence JSON as well as pixel allocations.
    """
    fixture = _inputs(workspace, private=True)
    path = fixture.plan_path if component == "plan" else fixture.evidence_path
    with path.open("ab") as stream:
        stream.write(b" " * (limit + 1))
    if component == "evidence":
        fixture.plan["s1_evidence"]["sha256"] = _sha(path)
        _save(fixture.plan_path, fixture.plan)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert not fixture.output.exists()


def test_eight_plane_memory_cap_refuses_without_large_pixel_array(recipe, workspace, monkeypatch):
    """FR : Un descripteur fictif teste 256 Mio sans allocation correspondante.
    EN: A synthetic descriptor tests 256 MiB without allocating a large image.
    """
    fixture = _inputs(workspace)
    original_header = recipe._read_header
    def large_header(path):
        descriptor = original_header(path)
        descriptor["dimensions"] = [4096, 4096]
        return descriptor
    monkeypatch.setattr(recipe, "_read_header", large_header)
    _no_pixels(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["estimated_loading_bytes"] > 256 * 1024**2
    assert any("256" in error for error in result["errors"])


def test_primary_cube_is_rejected_before_output_and_pixels(recipe, workspace, monkeypatch):
    """FR : La garde S1 refuse un cube même si son empreinte est correcte.
    EN: S1 guards reject a cube even when its hash matches.
    """
    fixture = _inputs(workspace)
    fits.writeto(fixture.frame, np.zeros((3, 80, 80), dtype=np.uint16),
                 fits.Header({"GARSYNTH": True}), overwrite=True)
    fixture.plan["frame"]["sha256"] = _sha(fixture.frame)
    _save(fixture.plan_path, fixture.plan)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert not fixture.output.exists()


@pytest.mark.parametrize("mode,expected_code", [("diagnosed_refusal", 0), ("unexpected_interruption", 2), ("invalid_input", 1)])
def test_cli_codes_distinguish_complete_refusal_partial_and_invalid(recipe, workspace, monkeypatch, mode, expected_code):
    """FR : Zéro signifie diagnostic terminé, pas préparation réussie.
    EN: Zero means completed diagnosis, not successful preparation.
    """
    fixture = _inputs(workspace)
    if mode == "invalid_input":
        fixture.plan["frame"]["sha256"] = "0" * 64
        _save(fixture.plan_path, fixture.plan)
    def refusal(image):
        if mode == "unexpected_interruption":
            raise RuntimeError("synthetic unexpected interruption")
        raise ValueError("synthetic insufficient stars")
    monkeypatch.setattr(recipe, "detect", refusal)
    monkeypatch.chdir(workspace)
    code = recipe.main(["--plan", str(fixture.plan_path), "--output", str(fixture.output)])
    assert code == expected_code
    if mode == "invalid_input":
        assert not fixture.output.exists()
    else:
        result = json.loads((fixture.output / "reference.json").read_text(encoding="utf-8"))
        assert result["prepared_for_guided_stellar_fit"] is False
        assert result["diagnostic_complete"] is (mode == "diagnosed_refusal")


def test_detector_matches_unspied_historical_call_and_demo_remains_synthetic(recipe, workspace):
    """FR : Comparer au détecteur inchangé, sans réponses astronomiques archivées.
    EN: Compare with the unchanged detector, never archived astronomical answers.
    """
    source = ROOT / "src/gar/registration.py"
    before, criteria = _sha(source), copy.deepcopy(registration.CRITERIA)
    folder = workspace / "local/synthetic-demo"
    demo = recipe.make_demo(folder, base=workspace)
    assert demo["frame_count"] == 1 and demo["input_kind"] == "synthetic"
    assert demo["moving_object_added"] is False
    plan = json.loads((folder / "plan.json").read_text(encoding="utf-8"))
    path = workspace / plan["frame"]["local_copy"]
    image = fits.getdata(path, memmap=False)
    points, statistics = registration.detect(image)
    assert recipe.detect is registration.detect
    result = recipe.assess_reference(folder / "plan.json", workspace / "local/demo-assessment", base=workspace)
    assert result["status"] == "complete"
    np.testing.assert_array_equal([[star["x"], star["y"]] for star in result["analysis"]["stars"]], points)
    assert result["analysis"]["detection"]["statistics"] == statistics
    assert _sha(source) == before and registration.CRITERIA == criteria
    assert result["stellar_model_fitted"] is False
    assert result["independent_controls_validated"] is False


def test_late_frame_mutation_keeps_analysis_but_invalidates_preparation(recipe, workspace, monkeypatch):
    """FR : Une modification simulée de fixture ne déclenche aucun nouveau choix.
    EN: A simulated fixture mutation must not trigger any new selection.
    """
    fixture = _inputs(workspace)
    _fixed_detections(recipe, monkeypatch)
    original = recipe.detect
    def changed(image):
        with fixture.frame.open("ab") as stream:
            stream.write(b"synthetic concurrent change")
        return original(image)
    monkeypatch.setattr(recipe, "detect", changed)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["all_inputs_unchanged"] is False
    assert result["integrity"]["frame"] == "changed"
    assert result["analysis"]["geometry"]["prepared_for_guided_stellar_fit"] is True
    assert result["prepared_for_guided_stellar_fit"] is False


def test_second_view_write_failure_reports_the_already_written_first_view(recipe, workspace, monkeypatch):
    """FR : Conserver le premier média si le second ne peut pas être écrit.
    EN: Retain the first medium if writing the second fails.
    """
    from PIL import Image
    fixture = _inputs(workspace)
    _fixed_detections(recipe, monkeypatch)
    original = Image.Image.save
    def fail_second(image, path, *args, **kwargs):
        if Path(path).name == "apertures.png":
            raise OSError("synthetic second-view write failure")
        return original(image, path, *args, **kwargs)
    monkeypatch.setattr(Image.Image, "save", fail_second)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["media"] == ["reference.png"]
    assert (fixture.output / "reference.png").is_file()
    assert not (fixture.output / "apertures.png").exists()
    assert result["prepared_for_guided_stellar_fit"] is False


@pytest.mark.parametrize("points", [np.empty((0, 3)), np.empty((2, 0)), np.ones(3),
                                   np.array([[1., 2., np.nan]])])
def test_invalid_coordinate_matrix_is_not_reinterpreted_as_empty_catalogue(recipe, points):
    """FR : Une matrice vide mal formée n'est pas un catalogue valide vide.
    EN: A malformed empty matrix is not a valid empty catalogue.
    """
    with pytest.raises(ValueError):
        recipe.select_roles(points, dict(x=160., y=160., exclusion_radius_pixels=10.))


def test_empty_list_retains_an_explicit_insufficient_catalogue_result(recipe):
    """FR : Une liste vide valide conserve le refus de cinq repères.
    EN: A valid empty list retains the explicit five-point refusal.
    """
    result = recipe.select_roles([], dict(x=160., y=160., exclusion_radius_pixels=10.))
    assert result["eligible_count"] == 0
    assert result["prepared_for_guided_stellar_fit"] is False


@pytest.mark.parametrize("filename", ["stars.csv", "apertures.csv"])
def test_csv_write_failure_leaves_a_written_partial_diagnostic(recipe, workspace, monkeypatch, filename):
    """FR : Une erreur CSV après calcul ne laisse pas de bilan complet trompeur.
    EN: A post-calculation CSV error must not leave a misleading complete report.
    """
    fixture = _inputs(workspace)
    _fixed_detections(recipe, monkeypatch)
    original = Path.open
    def fail_csv(path, *args, **kwargs):
        mode = args[0] if args else kwargs.get("mode", "r")
        if Path(path).name == filename and "x" in mode:
            raise OSError("synthetic CSV write failure")
        return original(path, *args, **kwargs)
    monkeypatch.setattr(Path, "open", fail_csv)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["diagnostic_complete"] is False
    assert result["prepared_for_guided_stellar_fit"] is False
    assert any("synthetic CSV write failure" in error for error in result["errors"])
    saved = json.loads((fixture.output / "reference.json").read_text(encoding="utf-8"))
    assert saved["status"] == "partial" and saved["diagnostic_complete"] is False


def test_dot_traversal_is_refused_before_probing_the_escaped_path(recipe, workspace, monkeypatch):
    """FR : Un chemin relatif avec traversée ne devient pas une entrée acceptée.
    EN: A relative traversal must not become an accepted input.
    """
    fixture = _inputs(workspace)
    fixture.plan["frame"]["local_copy"] = "local/../escaped.fits"
    _save(fixture.plan_path, fixture.plan)
    escaped = workspace / "escaped.fits"
    for method in ("open", "stat", "lstat", "exists", "is_file"):
        original = getattr(Path, method)
        def checked(path, *args, _original=original, **kwargs):
            assert Path(path) != escaped, "Escaped path was probed"
            return _original(path, *args, **kwargs)
        monkeypatch.setattr(Path, method, checked)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)


def test_resource_loss_before_render_preserves_analysis_but_not_preparation(recipe, workspace, monkeypatch):
    """FR : Recontrôler la réserve après calcul, sans confondre géométrie et disponibilité.
    EN: Recheck resources after calculation, keeping geometry distinct from availability.
    """
    fixture = _inputs(workspace)
    _fixed_detections(recipe, monkeypatch)
    calls = []
    def resources(path):
        calls.append(path)
        return dict(disk_free_bytes=20 * GIB if len(calls) < 3 else 0,
                    available_memory_bytes=12 * GIB)
    monkeypatch.setattr(recipe, "resource_snapshot", resources)
    monkeypatch.setattr(recipe, "_render", lambda *a, **k: pytest.fail("Rendered after resource refusal"))
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["media"] == []
    assert result["analysis"]["geometry"]["prepared_for_guided_stellar_fit"] is True
    assert result["prepared_for_guided_stellar_fit"] is False
