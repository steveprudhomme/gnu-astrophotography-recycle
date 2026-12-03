# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier l'inspection de séance avec des entrées entièrement fictives.

Les étiquettes Z: sont inventées et ne doivent jamais être sondées. Les tests
lisent uniquement leurs propres copies, pas les manifestes privés d'observation.
Une reproduction du recalage historique reste une vérification logicielle interne.
EN: Check session inspection using entirely synthetic inputs.
Invented Z: labels must never be probed. Only this suite's private fixture copies
are read, never observational manifests. Historical-registration parity is an
internal software check, not independent scientific validation.
"""

import copy
import csv
from datetime import datetime, timedelta
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import socket
import stat
from types import SimpleNamespace
import uuid

import numpy as np
from astropy.io import fits
from PIL import Image
import pytest

from gar import archive_processing, registration


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "examples/inspect_natural_session.py"
PRIVATE = ROOT / "local/t1-synthetic-tests"
GIB = 1024**3
SOURCE_LABEL = "Z:/fictional"


def _sha(path):
    """FR : Empreinte des seuls fichiers fictifs permis. EN: Hash allowed fixture files only."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _save(path, value):
    """FR : JSON de fixture strict, sans NaN. EN: Strict fixture JSON, without NaN."""
    path.write_text(json.dumps(value, allow_nan=False, indent=2), encoding="utf-8")


@pytest.fixture
def workspace():
    """FR : Garder chaque essai privé, sans effacer l'ancien. EN: Preserve each private trial."""
    box = PRIVATE / uuid.uuid4().hex
    (box / "local").mkdir(parents=True)
    return box


@pytest.fixture
def recipe(monkeypatch):
    """FR : Importer uniquement le nouveau helper, réseau bloqué. EN: Import only the new helper."""
    def no_network(*args, **kwargs):
        raise AssertionError("No network / Aucun réseau")

    monkeypatch.setattr(socket, "create_connection", no_network)
    monkeypatch.setattr(socket.socket, "connect", no_network)
    spec = importlib.util.spec_from_file_location("synthetic_session_inspection", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "resource_snapshot", lambda path: {
        "disk_free_bytes": 20 * GIB, "available_memory_bytes": 12 * GIB})
    return module


def _invented_image(index, shape=(96, 128)):
    """FR : Bruit inventé et marqueur unique, aucun ciel réel. EN: Invent noise and a unique marker."""
    image = np.random.default_rng(8000 + index).normal(100, 2, shape)
    image[1, 1] = 1000 + index
    return np.clip(image, 0, 65535).astype(np.uint16)


def _inputs(workspace, *, count=17, seconds=150, shape=(96, 128), folder="session-a",
            start=datetime(2025, 1, 1), images=None):
    """FR : Construire liste plate et cartes workset depuis des FITS fictifs.
    Les secondes sont des temps déclarés, sans qualification UTC.
    EN: Build a flat inventory and workset cards from synthetic FITS.
    Seconds are declared times, with no UTC qualification.
    """
    inputs = workspace / "local" / folder
    copies = inputs / "copies"
    copies.mkdir(parents=True)
    records, files = [], []
    for index in range(count):
        name = f"synthetic-{index:03d}.fits"
        source = f"Z:\\fictional\\{folder}\\{name}"
        stamp = (start + timedelta(seconds=seconds * index)).isoformat()
        header = fits.Header({"OBJECT": "FICTIONAL TARGET", "INSTRUME": "Synthetic camera",
                              "FILTER": "SIMULATED", "EXPTIME": 10.0, "GAIN": 80,
                              "BAYERPAT": "GRBG", "XBINNING": 1, "YBINNING": 1,
                              "DATE-OBS": stamp, "GARSYNTH": True})
        image = _invented_image(index, shape) if images is None else images[index]
        path = copies / name
        fits.writeto(path, image, header)
        digest = _sha(path)
        # FR : L'en-tête JSON vient du fichier fictif réellement écrit, avec BZERO.
        # EN: JSON header cards come from the written fixture, including BZERO.
        with fits.open(path, mode="readonly", memmap=False) as hdus:
            saved_header = hdus[0].header.copy()
        metadata = {key: saved_header.get(key) for key in (
            "OBJECT", "INSTRUME", "FILTER", "EXPTIME", "GAIN", "BAYERPAT",
            "XBINNING", "YBINNING", "DATE-OBS", "GARSYNTH", "BITPIX", "BSCALE", "BZERO")}
        metadata.update(NAXIS=2, NAXIS1=image.shape[1], NAXIS2=image.shape[0])
        records.append(dict(path=folder + "/" + name, source_identifier=source, group=folder, hdu=0,
                            kind="individual_candidate", status="header_read",
                            size_bytes=path.stat().st_size, **metadata))
        files.append(dict(source=source, local_copy="copies/" + name,
                          sha256_before=digest, sha256_copy=digest, sha256_after=digest,
                          historical_hash_checked=False,
                          hdus=[dict(hdu_index=0, type="PrimaryHDU", cards=[
                              dict(keyword=card.keyword, value=card.value)
                              for card in saved_header.cards])]))
    inventory, workset = inputs / "inventory.json", inputs / "workset.json"
    _save(inventory, records)
    _save(workset, dict(workset_schema_version="1.0", success=True, files=files))
    return SimpleNamespace(base=workspace, inventory=inventory, workset=workset,
                           output=workspace / "local" / (folder + "-observation"),
                           records=records, files=files, copies=copies)


def _run(recipe, fixture):
    """FR : Appeler le nouveau helper dans la boîte fictive. EN: Run the helper in the fixture box."""
    return recipe.inspect_session(fixture.inventory, fixture.workset, fixture.output,
                                  base=fixture.base, source_root_label=SOURCE_LABEL)


def _no_pixels(recipe, monkeypatch):
    """FR : Toute ouverture de pixels fait échouer le refus. EN: Pixel access fails the refusal test."""
    def forbidden(*args, **kwargs):
        raise AssertionError("Pixels accessed before refusal / Pixels lus avant refus")
    monkeypatch.setattr(recipe, "_read_image", forbidden)


def _source_guard(monkeypatch):
    """FR : Une source fictive Z: n'est ni lue ni sondée. EN: Neither read nor probe fictional Z: sources."""
    for name in ("open", "stat", "lstat", "exists", "is_file", "resolve"):
        original = getattr(Path, name)
        def guarded(path, *args, _original=original, **kwargs):
            assert not str(path).upper().startswith("Z:"), "Source label was probed"
            return _original(path, *args, **kwargs)
        monkeypatch.setattr(Path, name, guarded)


def _select(recipe, fixture):
    """FR : Sélection pure sans pixels. EN: Select without reading pixels."""
    return recipe.select_session(fixture.records, {
        "workset_schema_version": "1.0", "success": True, "files": fixture.files},
        workset_path=fixture.workset, base=fixture.base, source_root_label=SOURCE_LABEL)


def _merge(left, right):
    """FR : Réunir deux jeux fictifs sans copie de pixels. EN: Merge fixture metadata without pixel copies."""
    combined_workset = left.base / "local" / ("synthetic-union-" + uuid.uuid4().hex + ".json")
    for fixture in (left, right):
        for item in fixture.files:
            absolute = fixture.workset.parent / item["local_copy"]
            item["local_copy"] = os.path.relpath(absolute, combined_workset.parent)
    left.workset = combined_workset
    left.records.extend(right.records)
    left.files.extend(right.files)
    _save(left.inventory, left.records)
    _save(left.workset, dict(workset_schema_version="1.0", success=True, files=left.files))
    return left


def test_quantiles_match_predeclared_epoch_positions(recipe):
    """FR : Huit époques fixées avant résultat. EN: Freeze eight epochs before any result."""
    assert recipe.quantile_indices(8) == list(range(8))
    assert recipe.quantile_indices(17) == [0, 2, 5, 7, 9, 11, 14, 16]
    assert recipe.quantile_indices(137) == [0, 19, 39, 58, 78, 97, 117, 136]
    with pytest.raises(ValueError):
        recipe.quantile_indices(7)


def test_complete_selection_is_sorted_and_never_probes_source_labels(recipe, workspace, monkeypatch):
    """FR : Conserver les dix-sept entrées malgré leur ordre inversé. EN: Retain all seventeen reversed records."""
    fixture = _inputs(workspace)
    fixture.records.reverse()
    fixture.files = fixture.files[::2] + fixture.files[1::2]
    _source_guard(monkeypatch)
    monkeypatch.setattr(recipe.fits, "open", lambda *a, **k: pytest.fail("Selection read FITS"))
    selected = _select(recipe, fixture)
    assert len(selected["frames"]) == 17
    assert [f["sha256"] for f in selected["frames"]] == [
        next(item["sha256_copy"] for item in fixture.files
             if item["source"].endswith(f"synthetic-{i:03d}.fits")) for i in range(17)]
    assert selected["epoch_indices"] == [0, 2, 5, 7, 9, 11, 14, 16]
    assert {f["source_identifier"] for f in selected["frames"]} == {
        item["source"].replace("\\", "/").casefold() for item in fixture.files}


def test_longest_session_wins_and_equal_duration_uses_sorted_key(recipe, workspace):
    """FR : La durée, puis une clé stable, choisissent la séance. EN: Duration, then a stable key, select the session."""
    short = _inputs(workspace, count=9, seconds=250, folder="short")
    long = _inputs(workspace, count=17, seconds=150, folder="long")
    fixture = _merge(short, long)
    assert len(_select(recipe, fixture)["frames"]) == 17
    left = _inputs(workspace, count=9, seconds=300, folder="alpha")
    right = _inputs(workspace, count=9, seconds=300, folder="zeta")
    fixture = _merge(right, left)
    chosen = _select(recipe, fixture)
    assert all("alpha" in f["source_identifier"] for f in chosen["frames"])
    fixture.records.reverse()
    fixture.files.reverse()
    assert [f["sha256"] for f in _select(recipe, fixture)["frames"]] == [
        f["sha256"] for f in chosen["frames"]]


@pytest.mark.parametrize("field", ["FILTER", "INSTRUME", "EXPTIME", "DATE-OBS", "NAXIS1"])
def test_inventory_and_workset_disagreement_is_rejected(recipe, workspace, field):
    """FR : Une contradiction n'est pas corrigée en silence. EN: Do not silently repair contradictory metadata."""
    fixture = _inputs(workspace, count=8, seconds=300)
    fixture.records[-1][field] = {"EXPTIME": 11.0, "NAXIS1": 130}.get(field, "CONTRADICTORY")
    with pytest.raises(ValueError):
        _select(recipe, fixture)


@pytest.mark.parametrize("mutation", ["missing_copy", "extra_copy", "duplicate_record", "duplicate_source",
                                    "duplicate_copy", "duplicate_hash", "duplicate_time"])
def test_completeness_and_identity_are_not_replaced_by_counts(recipe, workspace, mutation):
    """FR : Égalité exacte et unicité précèdent les pixels. EN: Exact equality and uniqueness precede pixels."""
    fixture = _inputs(workspace)
    if mutation == "missing_copy":
        fixture.files.pop()
    elif mutation == "extra_copy":
        extra = copy.deepcopy(fixture.files[-1])
        extra["source"] = "Z:\\fictional\\not_in_inventory.fits"
        fixture.files.append(extra)
    elif mutation == "duplicate_record":
        fixture.records.append(copy.deepcopy(fixture.records[-1]))
    elif mutation == "duplicate_source":
        fixture.files[-1]["source"] = fixture.files[0]["source"]
    elif mutation == "duplicate_copy":
        fixture.files[-1]["local_copy"] = fixture.files[0]["local_copy"]
    elif mutation == "duplicate_hash":
        for key in ("sha256_before", "sha256_copy", "sha256_after"):
            fixture.files[-1][key] = fixture.files[0][key]
    else:
        date = fixture.records[0]["DATE-OBS"]
        fixture.records[-1]["DATE-OBS"] = date
        for card in fixture.files[-1]["hdus"][0]["cards"]:
            if card["keyword"] == "DATE-OBS":
                card["value"] = date
    with pytest.raises(ValueError):
        _select(recipe, fixture)


def test_absolute_source_identity_cannot_be_overridden_by_matching_suffix(recipe, workspace):
    """FR : Le même nom final ne prouve pas la même source. EN: A shared suffix is not source identity."""
    fixture = _inputs(workspace, count=8, seconds=300)
    fixture.records[-1]["path"] = "session-a/synthetic-007.fits"
    fixture.records[-1]["source_identifier"] = "Z:\\another-root\\session-a\\synthetic-007.fits"
    with pytest.raises(ValueError):
        _select(recipe, fixture)


def test_relative_inventory_uses_one_exact_lexical_root(recipe, workspace, monkeypatch):
    """FR : Relier le chemin complet relatif, sans sondage de racine. EN: Match full relative paths without root probes."""
    fixture = _inputs(workspace, count=8, seconds=300)
    for record in fixture.records:
        record.pop("source_identifier")
    _source_guard(monkeypatch)
    assert len(_select(recipe, fixture)["frames"]) == 8
    fixture.files[-1]["source"] = fixture.files[-1]["source"].replace("fictional", "second-root")
    with pytest.raises(ValueError):
        _select(recipe, fixture)


def test_windows_source_identity_is_casefolded_without_filesystem_access(recipe, workspace, monkeypatch):
    """FR : La casse Windows n'invente pas une autre source. EN: Windows case does not invent another source."""
    fixture = _inputs(workspace, count=8, seconds=300)
    for item in fixture.files:
        item["source"] = item["source"].upper().replace("\\", "/")
    _source_guard(monkeypatch)
    selected = recipe.select_session(fixture.records, dict(
        workset_schema_version="1.0", success=True, files=fixture.files),
        workset_path=fixture.workset, base=fixture.base, source_root_label="z:/FICTIONAL")
    assert len(selected["frames"]) == 8


@pytest.mark.parametrize("where", ["inventory", "source", "label", "case_duplicate"])
def test_traversal_or_two_lexical_mappings_are_refused(recipe, workspace, monkeypatch, where):
    """FR : Ne pas normaliser une traversée pour accepter l'identité. EN: Do not normalize traversal into identity."""
    fixture = _inputs(workspace, count=8, seconds=300)
    label = SOURCE_LABEL
    if where == "inventory":
        fixture.records[-1]["path"] = "session-a/../session-a/synthetic-007.fits"
    elif where == "source":
        fixture.files[-1]["source"] = "Z:/fictional/extra/../session-a/synthetic-007.fits"
    elif where == "label":
        label = "Z:relative"
    else:
        fixture.files.append(copy.deepcopy(fixture.files[0]))
        fixture.files[-1]["source"] = fixture.files[-1]["source"].upper()
    _source_guard(monkeypatch)
    with pytest.raises(ValueError):
        recipe.select_session(fixture.records, dict(workset_schema_version="1.0", success=True,
                              files=fixture.files), workset_path=fixture.workset,
                              base=fixture.base, source_root_label=label)


def test_resource_formula_is_eight_float64_planes_per_frame(recipe):
    """FR : Budget préventif, pas pic mesuré. EN: Preventive budget, not measured process peak."""
    assert recipe.estimate_loading((1920, 1080)) == 8 * 1920 * 1080 * 8
    assert recipe.estimate_loading((4096, 4096)) > 256 * 1024**2


@pytest.mark.parametrize("resource", ["disk", "memory", "unknown_disk", "unknown_memory"])
def test_resource_refusal_precedes_pixel_access(recipe, workspace, monkeypatch, resource):
    """FR : Refuser une réserve insuffisante ou inconnue. EN: Reject insufficient or unknown reserves."""
    fixture = _inputs(workspace, count=8, seconds=300)
    snapshot = {"disk_free_bytes": 20 * GIB, "available_memory_bytes": 12 * GIB}
    estimate = 8 * 96 * 128 * 8
    snapshot.update({"disk": {"disk_free_bytes": 3 * GIB + 512 * 1024**2 - 1},
                     "memory": {"available_memory_bytes": estimate + GIB - 1},
                     "unknown_disk": {"disk_free_bytes": None},
                     "unknown_memory": {"available_memory_bytes": None}}[resource])
    monkeypatch.setattr(recipe, "resource_snapshot", lambda path: snapshot)
    _no_pixels(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"


@pytest.mark.parametrize("payload", [b'{"files":', b'{"success":true,"success":false}', b'{"value":NaN}'])
def test_corrupt_or_ambiguous_json_is_rejected_before_pixels(recipe, workspace, monkeypatch, payload):
    """FR : Ne pas accepter clé répétée ou NaN JSON. EN: Reject repeated keys and JSON NaN."""
    fixture = _inputs(workspace, count=8, seconds=300)
    fixture.workset.write_bytes(payload)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises((ValueError, json.JSONDecodeError)):
        _run(recipe, fixture)


@pytest.mark.parametrize("component", ["inventory", "workset", "copy", "output"])
def test_outside_local_is_rejected_before_its_filesystem_probe(recipe, workspace, monkeypatch, component):
    """FR : Vérifier la frontière avant sondage. EN: Check the lexical boundary before probing."""
    fixture = _inputs(workspace, count=8, seconds=300)
    outside = workspace / "outside-local" / "never-open.fits"
    if component == "copy":
        fixture.files[-1]["local_copy"] = str(outside)
        _save(fixture.workset, dict(workset_schema_version="1.0", success=True, files=fixture.files))
    else:
        setattr(fixture, component, outside)
    for name in ("open", "stat", "lstat", "exists", "is_file"):
        original = getattr(Path, name)
        def checked(path, *args, _original=original, **kwargs):
            assert path != outside, "Outside path was probed before rejection"
            return _original(path, *args, **kwargs)
        monkeypatch.setattr(Path, name, checked)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)


@pytest.mark.parametrize("kind", ["symlink", "junction"])
@pytest.mark.parametrize("component", ["input", "copy_parent", "output_parent"])
def test_links_and_windows_junction_metadata_are_rejected(recipe, workspace, monkeypatch, kind, component):
    """FR : Simuler le marqueur de lien sans privilège système. EN: Simulate link metadata without system privileges."""
    fixture = _inputs(workspace, count=8, seconds=300)
    fixture.output = workspace / "local" / "new-parent" / "output"
    linked = {"input": fixture.inventory, "copy_parent": fixture.copies,
              "output_parent": fixture.output.parent}[component]
    original = Path.lstat
    flags = SimpleNamespace(st_mode=stat.S_IFLNK if kind == "symlink" else stat.S_IFDIR,
                            st_file_attributes=0 if kind == "symlink" else stat.FILE_ATTRIBUTE_REPARSE_POINT)
    def marked(path, *args, **kwargs):
        return flags if path == linked else original(path, *args, **kwargs)
    monkeypatch.setattr(Path, "lstat", marked)
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)


def test_existing_output_is_preserved(recipe, workspace, monkeypatch):
    """FR : Ne jamais remplacer un essai déjà présent. EN: Never replace an existing trial."""
    fixture = _inputs(workspace, count=8, seconds=300)
    fixture.output.mkdir()
    marker = fixture.output / "synthetic-preserved.txt"
    marker.write_text("preserve / conserver", encoding="utf-8")
    _no_pixels(recipe, monkeypatch)
    with pytest.raises(ValueError):
        _run(recipe, fixture)
    assert list(fixture.output.iterdir()) == [marker]
    assert marker.read_text(encoding="utf-8") == "preserve / conserver"


def test_changed_copy_is_refused_before_pixels_even_if_it_is_not_a_selected_epoch(recipe, workspace, monkeypatch):
    """FR : Hacher toute la séance, pas seulement huit vues. EN: Hash the whole session, not only eight views."""
    fixture = _inputs(workspace)
    # FR : L'indice un est absent des huit quantiles de dix-sept poses.
    # EN: Index one is outside the eight quantiles of seventeen frames.
    (fixture.copies / "synthetic-001.fits").write_bytes(b"synthetic corruption")
    _no_pixels(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"


def test_unrepresented_other_target_is_not_selected_or_treated_as_observed(recipe, workspace):
    """FR : Une autre cible sans copies reste hors périmètre. EN: Another uncopied target stays out of scope."""
    fixture = _inputs(workspace)
    nonlocal_record = copy.deepcopy(fixture.records[0])
    nonlocal_record.update(path="other-target/no-local-copy.fits", group="other-target",
                           source_identifier="Z:\\fictional\\other-target\\no-local-copy.fits",
                           OBJECT="OTHER FICTIONAL TARGET")
    fixture.records.append(nonlocal_record)
    selected = _select(recipe, fixture)
    assert len(selected["frames"]) == 17
    assert all(f["metadata"]["OBJECT"] == "FICTIONAL TARGET" for f in selected["frames"])


def test_selected_long_session_hash_failure_never_falls_back_to_short_session(recipe, workspace, monkeypatch):
    """FR : Le choix précède les empreintes et reste figé. EN: Selection precedes hashes and stays frozen."""
    short = _inputs(workspace, count=9, seconds=250, folder="short")
    long = _inputs(workspace, count=17, seconds=150, folder="long")
    fixture = _merge(short, long)
    (long.copies / "synthetic-001.fits").write_bytes(b"synthetic long-session corruption")
    _no_pixels(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"


def test_missing_declared_time_is_not_replaced_by_a_plausible_filename(recipe, workspace):
    """FR : Le nom daté n'est pas DATE-OBS. EN: A dated filename is not DATE-OBS."""
    fixture = _inputs(workspace)
    for record, item in zip(fixture.records, fixture.files):
        record.pop("DATE-OBS")
        # FR : Garder des identités distinctes ; seule la date déclarée disparaît.
        # EN: Preserve distinct identities; only declared time disappears.
        name = item["source"].split("\\")[-1].replace("synthetic", "Light_20250101-000000")
        record["path"] = "session-a/" + name
        record["source_identifier"] = "Z:\\fictional\\session-a\\" + name
        item["source"] = record["source_identifier"]
        item["hdus"][0]["cards"] = [c for c in item["hdus"][0]["cards"] if c["keyword"] != "DATE-OBS"]
    with pytest.raises(ValueError):
        _select(recipe, fixture)


def test_uninventoried_copy_in_selected_session_breaks_inverse_completeness(recipe, workspace):
    """FR : Une copie supplémentaire de même séance rompt l'égalité inverse.
    EN: An extra copy in the selected session breaks reverse set equality.
    """
    fixture = _inputs(workspace, count=18)
    fixture.records.pop()
    with pytest.raises(ValueError):
        _select(recipe, fixture)


def test_configuration_missing_from_flat_inventory_cannot_hide_workset_variation(recipe, workspace):
    """FR : L'absence de GAIN dans la liste n'autorise pas deux gains de copie.
    EN: Missing flat-list GAIN does not permit two copy gains in one session.
    """
    fixture = _inputs(workspace)
    for record in fixture.records:
        record.pop("GAIN")
    for card in fixture.files[-1]["hdus"][0]["cards"]:
        if card["keyword"] == "GAIN":
            card["value"] = 81
    with pytest.raises(ValueError):
        _select(recipe, fixture)


def test_interruption_split_is_strictly_greater_than_1800_declared_seconds(recipe, workspace):
    """FR : Une interruption de 1800 s reste jointe ; 1801 s sépare.
    EN: A declared gap of 1800 s stays joined; 1801 s splits sessions.
    """
    fixture = _inputs(workspace, count=18, seconds=300)
    def set_gap(extra):
        for index, (record, item) in enumerate(zip(fixture.records, fixture.files)):
            stamp = (datetime(2025, 1, 1) + timedelta(seconds=300 * index + (extra if index >= 9 else 0))).isoformat()
            record["DATE-OBS"] = stamp
            for card in item["hdus"][0]["cards"]:
                if card["keyword"] == "DATE-OBS":
                    card["value"] = stamp
    set_gap(1500)
    assert len(_select(recipe, fixture)["frames"]) == 18
    set_gap(1501)
    chosen = _select(recipe, fixture)
    assert len(chosen["frames"]) == 9
    dates = [datetime.fromisoformat(frame["declared_time"]) for frame in chosen["frames"]]
    assert all((b - a).total_seconds() == 300 for a, b in zip(dates, dates[1:]))


def _fake_registration(recipe, monkeypatch, *, usable=True):
    """FR : Doubles explicites pour isoler orchestration et rendu.
    EN: Explicit doubles isolate orchestration and rendering, not accuracy.
    """
    points = np.array([[20., 20.], [80., 20.], [20., 70.], [80., 70.]])
    monkeypatch.setattr(recipe, "detect", lambda image: (points.copy(), {"synthetic_double": True}))
    monkeypatch.setattr(recipe, "fit_registration", lambda *args: {
        "model_usable": usable, "strict_criteria_passed": usable,
        "rotation_matrix": [[1., 0.], [0., 1.]], "translation_pixels": [0., 0.],
        "metrics": {}, "units": "native_pixels", "synthetic_double": True})


def _gif_palettes(path):
    """FR : Lire les tables de couleurs effectives du GIF produit.
    EN: Read effective colour tables from the produced GIF, including local tables.
    """
    data = path.read_bytes()
    assert data[:6] in (b"GIF87a", b"GIF89a")
    packed = data[10]
    position = 13
    global_palette = None
    if packed & 128:
        size = 3 * 2**((packed & 7) + 1)
        global_palette, position = data[position:position + size], position + size
    palettes = []
    while data[position] != 0x3B:
        marker = data[position]
        position += 1
        if marker == 0x21:
            position += 1  # FR : Étiquette d'extension. EN: Extension label.
        else:
            assert marker == 0x2C
            image_flags = data[position + 8]
            position += 9
            palette = global_palette
            if image_flags & 128:
                size = 3 * 2**((image_flags & 7) + 1)
                palette, position = data[position:position + size], position + size
            palettes.append(palette)
            position += 1  # FR : Taille minimale LZW. EN: Minimum LZW code size.
        while data[position]:
            position += 1 + data[position]
        position += 1
    return palettes


def test_observation_reads_only_eight_quantiles_readonly_and_preserves_all_inputs(recipe, workspace, monkeypatch):
    """FR : Relecture de toute l'intégrité, mais seulement huit décodages.
    EN: Check whole-session integrity while decoding only eight selected epochs.
    """
    fixture = _inputs(workspace)
    _source_guard(monkeypatch)
    before = {path: _sha(path) for path in [fixture.inventory, fixture.workset, *fixture.copies.iterdir()]}
    _fake_registration(recipe, monkeypatch)
    monkeypatch.setattr(archive_processing, "process_window", lambda *a, **k: pytest.fail("No candidate search"))
    opened, events, displayed_bounds = [], [], []
    original_open, original_header = recipe.fits.open, recipe._read_header
    original_image, original_view = recipe._read_image, recipe._view
    def readonly(path, *args, **kwargs):
        assert kwargs.get("mode") == "readonly"
        assert kwargs.get("memmap") is False
        assert fixture.copies in Path(path).parents
        opened.append(Path(path))
        return original_open(path, *args, **kwargs)
    def header(path):
        events.append(("header", Path(path).name))
        return original_header(path)
    def image(path):
        events.append(("image", Path(path).name))
        data, descriptor = original_image(path)
        index = int(Path(path).stem.split("-")[-1])
        np.testing.assert_array_equal(data, _invented_image(index).astype(float))
        return data, descriptor
    def view(data, low, high, size):
        displayed_bounds.append((low, high))
        return original_view(data, low, high, size)
    monkeypatch.setattr(recipe.fits, "open", readonly)
    monkeypatch.setattr(recipe, "_read_header", header)
    monkeypatch.setattr(recipe, "_read_image", image)
    monkeypatch.setattr(recipe, "_view", view)
    result = _run(recipe, fixture)
    assert result["status"] == "complete"
    assert result["input_kind"] == "synthetic_fixture"
    assert result["record_kind"] == "session_observation"
    assert "candidates" not in result
    for key in ("motion_measured", "automatic_search_run", "natural_positive_validated",
                "clock_qualified", "astrometry_qualified", "identities_confirmed", "source_paths_accessed"):
        assert result[key] is False
    assert result["coverage"]["complete_relative_to_inventory"] is True
    assert result["coverage"]["decoded_epochs"] == 8
    assert [name for kind, name in events if kind == "image"] == [
        f"synthetic-{i:03d}.fits" for i in [0, 2, 5, 7, 9, 11, 14, 16]]
    assert [kind for kind, name in events[:17]] == ["header"] * 17
    assert len(opened) == 25
    assert before == {path: _sha(path) for path in before}
    assert all(row["before_sha256"] == row["after_sha256"] == row["expected_sha256"]
               and row["integrity"] == "unchanged" for row in result["inputs"])
    first = _invented_image(0).astype(float)
    expected = np.percentile(first[np.isfinite(first) & (first < 65000)], [5, 99.7])
    np.testing.assert_allclose([result["contrast"]["low"], result["contrast"]["high"]], expected)
    assert len(set(displayed_bounds)) == 1
    assert result["contrast"]["per_image_adaptation"] is False
    with (fixture.output / "epochs.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 8
    assert [int(row["session_index"]) for row in rows] == result["epoch_indices"]
    assert set(result["media"]) == {"first.png", "contact-sheet.png", "comparison.gif"}
    with Image.open(fixture.output / "first.png") as image_file:
        assert max(image_file.size) <= 960
    with Image.open(fixture.output / "contact-sheet.png") as image_file:
        assert image_file.size == (960, 8 * 270)
    with Image.open(fixture.output / "comparison.gif") as animation:
        assert animation.n_frames == 8
        for index in range(8):
            animation.seek(index)
            assert animation.info["duration"] == 600
            assert animation.size == (960, 270)


def test_gif_uses_one_colour_palette_for_all_eight_frames(recipe, workspace, monkeypatch):
    """FR : Une palette commune évite un changement de couleurs par époque.
    EN: A shared palette prevents per-epoch colour remapping.
    """
    images = [_invented_image(0)] + [np.full((96, 128), 500 + i, dtype=np.uint16) for i in range(7)]
    fixture = _inputs(workspace, count=8, seconds=300, images=images)
    _fake_registration(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "complete"
    palettes = _gif_palettes(fixture.output / "comparison.gif")
    assert len(palettes) == 8
    assert palettes[0] is not None
    assert all(palette == palettes[0] for palette in palettes)


def test_refused_registration_is_not_an_identity_alignment_or_a_dropped_epoch(recipe, workspace, monkeypatch):
    """FR : Garder huit époques, dont sept recalages refusés explicites.
    EN: Keep eight epochs, including seven explicit rejected registrations.
    """
    fixture = _inputs(workspace, count=8, seconds=300)
    _fake_registration(recipe, monkeypatch, usable=False)
    monkeypatch.setattr(recipe, "affine_transform", lambda *a, **k: pytest.fail("Refused model was applied"))
    result = _run(recipe, fixture)
    assert result["status"] == "complete"
    reference = result["epochs"][0]
    assert reference["status"] == "reference_identity"
    assert reference["model"]["reference_identity"] is True
    assert reference["model"]["strict_criteria_passed"] is None
    assert [epoch["status"] for epoch in result["epochs"][1:]] == ["strict_model_refused"] * 7
    assert all(epoch["model"]["strict_criteria_passed"] is False for epoch in result["epochs"][1:])
    with Image.open(fixture.output / "contact-sheet.png") as sheet:
        unavailable = np.asarray(sheet.crop((490, 310, 950, 530)))
        assert np.unique(unavailable.reshape(-1, 3), axis=0).shape[0] == 1
    with Image.open(fixture.output / "comparison.gif") as animation:
        assert animation.n_frames == 8


def test_gif_write_failure_keeps_both_completed_pngs_in_partial_report(recipe, workspace, monkeypatch):
    """FR : Un GIF refusé ne fait pas disparaître les PNG déjà écrits du bilan.
    EN: A failed GIF must not hide already written PNG files from the report.
    """
    fixture = _inputs(workspace, count=8, seconds=300)
    _fake_registration(recipe, monkeypatch)
    original_save = Image.Image.save
    def fail_gif(image, path, *args, **kwargs):
        if Path(path).suffix.lower() == ".gif":
            raise OSError("synthetic GIF write failure")
        return original_save(image, path, *args, **kwargs)
    monkeypatch.setattr(Image.Image, "save", fail_gif)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["inspection_complete"] is False
    assert result["media"] == ["first.png", "contact-sheet.png"]
    assert (fixture.output / "first.png").is_file()
    assert (fixture.output / "contact-sheet.png").is_file()
    assert not (fixture.output / "comparison.gif").exists()
    assert any("synthetic GIF write failure" in error for error in result["errors"])


def test_non_epoch_cube_refuses_session_before_any_decoding(recipe, workspace, monkeypatch):
    """FR : Vérifier aussi le format d'une pose hors quantiles.
    EN: Validate even a non-epoch frame's primary storage format.
    """
    fixture = _inputs(workspace)
    path = fixture.copies / "synthetic-001.fits"
    fits.writeto(path, np.zeros((3, 96, 128), dtype=np.uint16), overwrite=True)
    digest = _sha(path)
    for key in ("sha256_before", "sha256_copy", "sha256_after"):
        fixture.files[1][key] = digest
    _save(fixture.workset, dict(workset_schema_version="1.0", success=True, files=fixture.files))
    _no_pixels(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["inputs"][1]["before_sha256"] == digest
    assert result["inputs"][1]["status"] == "refused"
    assert result["coverage"]["decoded_epochs"] == 0


def test_eight_plane_limit_refuses_before_allocating_large_images(recipe, workspace, monkeypatch):
    """FR : Des descripteurs fictifs permettent de tester la borne sans gros tableau.
    EN: Synthetic descriptors exercise the limit without allocating large arrays.
    """
    fixture = _inputs(workspace, count=8, seconds=300)
    for record, item in zip(fixture.records, fixture.files):
        record.update(NAXIS1=4096, NAXIS2=4096)
        for card in item["hdus"][0]["cards"]:
            if card["keyword"] in ("NAXIS1", "NAXIS2"):
                card["value"] = 4096
    _save(fixture.inventory, fixture.records)
    _save(fixture.workset, dict(workset_schema_version="1.0", success=True, files=fixture.files))
    def large_header(path):
        index = int(Path(path).stem.split("-")[-1])
        cards = {c["keyword"]: c["value"] for c in fixture.files[index]["hdus"][0]["cards"]}
        return dict(dimensions=[4096, 4096], bitpix=cards["BITPIX"], bscale=1, bzero=32768,
                    metadata={k: cards.get(k) for k in recipe.MATCH_KEYS}, synthetic=True)
    monkeypatch.setattr(recipe, "_read_header", large_header)
    _no_pixels(recipe, monkeypatch)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["budget"]["estimated_loading_bytes"] > 256 * 1024**2
    assert result["coverage"]["decoded_epochs"] == 0
    assert any("256" in error for error in result["errors"])


def test_resource_drop_is_rechecked_before_first_image_render(recipe, workspace, monkeypatch):
    """FR : Une réserve suffisante au début ne garantit pas le rendu suivant.
    EN: Initial headroom does not guarantee headroom before rendering.
    """
    fixture = _inputs(workspace, count=8, seconds=300)
    calls = []
    def resources(path):
        calls.append(path)
        return dict(disk_free_bytes=20 * GIB if len(calls) < 3 else 0,
                    available_memory_bytes=12 * GIB)
    monkeypatch.setattr(recipe, "resource_snapshot", resources)
    monkeypatch.setattr(Image.Image, "save", lambda *a, **k: pytest.fail("Rendered after resource refusal"))
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["media"] == []
    assert result["coverage"]["decoded_epochs"] == 1


def test_input_change_during_observation_is_retained_as_changed_integrity(recipe, workspace, monkeypatch):
    """FR : Simuler une modification externe sur un fichier fictif seulement.
    EN: Simulate concurrent change only on a synthetic fixture file.
    """
    fixture = _inputs(workspace)
    _fake_registration(recipe, monkeypatch)
    original_detect = recipe.detect
    changed = []
    def change_once(image):
        if not changed:
            path = fixture.copies / "synthetic-001.fits"
            with path.open("ab") as stream:
                stream.write(b"synthetic concurrent modification")
            changed.append(path)
        return original_detect(image)
    monkeypatch.setattr(recipe, "detect", change_once)
    result = _run(recipe, fixture)
    assert result["status"] == "partial"
    assert result["inspection_complete"] is False
    assert result["inputs"][1]["integrity"] == "changed"


def _stellar_images():
    """FR : Petit champ irrégulier inventé pour comparer les mêmes fonctions historiques.
    EN: Invent a small irregular field for parity with the same historical functions.
    """
    rng = np.random.default_rng(2026120309)
    points = np.array([(x, y) for y in np.linspace(24, 232, 7)
                       for x in np.linspace(24, 296, 9)]) + rng.uniform(-4, 4, (63, 2))
    peaks = rng.uniform(500, 3000, len(points))
    yy, xx = np.mgrid[:256, :320]
    images = []
    for index in range(8):
        image = np.random.default_rng(9000 + index).normal(100, 2, (256, 320))
        for (x, y), peak in zip(points, peaks):
            image += peak * np.exp(-((xx - x - .08 * index)**2 + (yy - y)**2) / (2 * 2.0**2))
        images.append(np.clip(image, 0, 65535).astype(np.uint16))
    return images


def test_delegated_registration_equals_unmodified_historical_functions(recipe, workspace):
    """FR : Comparer à un appel sans espion, pas à des réponses astronomiques archivées.
    EN: Compare unspied calls, never archived astronomical answers.
    """
    sources = [ROOT / "src/gar/registration.py", ROOT / "src/gar/archive_processing.py"]
    before = {path: _sha(path) for path in sources}
    images = _stellar_images()
    fixture = _inputs(workspace, count=8, seconds=300, images=images)
    reference = registration.detect(images[0])[0]
    expected = [archive_processing.fit_registration(registration.detect(image)[0], reference, image.shape)
                for image in images[1:]]
    assert recipe.detect is registration.detect
    assert recipe.fit_registration is archive_processing.fit_registration
    result = _run(recipe, fixture)
    assert result["status"] == "complete"
    assert result["epochs"][0]["model"]["strict_criteria_passed"] is None
    for epoch, model in zip(result["epochs"][1:], expected):
        assert epoch["model"] == model
        assert epoch["status"] == ("strict_model_accepted" if model["model_usable"] else "strict_model_refused")
    assert before == {path: _sha(path) for path in sources}


def test_demo_has_fixed_synthetic_scope_and_cli_uses_current_working_local(recipe, workspace, monkeypatch):
    """FR : Exercer le nouveau générateur, sans lancer l'ancienne commande de recette.
    EN: Exercise the new generator without running the old recipe command.
    """
    source = ROOT / "examples/make_registration_demo.py"
    before = _sha(source)
    output = workspace / "local" / "new-demo"
    demo = recipe.make_demo(output, base=workspace)
    assert demo["frame_count"] == 24
    assert demo["input_kind"] == "synthetic_fixture"
    assert demo["epoch_indices"] == [0, 3, 7, 10, 13, 16, 20, 23]
    inventory = json.loads((output / "inventory.json").read_text(encoding="utf-8"))
    workset = json.loads((output / "workset.json").read_text(encoding="utf-8"))
    assert len(inventory) == len(workset["files"]) == 24
    dates = [datetime.fromisoformat(row["DATE-OBS"]) for row in inventory]
    assert all((b - a).total_seconds() == 120 for a, b in zip(dates, dates[1:]))
    assert all((row["NAXIS2"], row["NAXIS1"]) == (512, 512) and row["GARSYNTH"] is True for row in inventory)
    assert workset["generator"]["moving_object_added"] is False
    assert workset["generator"]["source"] == "examples/make_registration_demo.py"
    assert workset["generator"]["sha256"] == before == _sha(source)
    _fake_registration(recipe, monkeypatch)
    monkeypatch.chdir(workspace)
    outside = workspace / "outside-local-observation"
    args = ["--inventory", str(output / "inventory.json"), "--workset", str(output / "workset.json"),
            "--source-root-label", demo["source_root_label"]]
    assert recipe.main(args + ["--output", str(outside)]) == 1
    assert not outside.exists()
    assert recipe.main(args + ["--output", str(workspace / "local" / "cli-observation")]) == 0
