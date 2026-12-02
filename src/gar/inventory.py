# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: read-only traversal and FITS header inventory.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
"""FR : Inventorier les archives choisies sans charger leurs tableaux de pixels.

Une empreinte SHA-256 décrit les octets d'un fichier ; son calcul les lit tous.
Les en-têtes sont examinés, sans modifier les sources ni valider leurs mesures.
Les incidents de parcours restent dans le bilan au lieu de disparaître.

EN: Inventory without loading pixel arrays or changing source files.
A SHA-256 hash describes file bytes; computing it reads all of those bytes.
Headers are inspected without changing sources or validating their measurements.
Traversal incidents remain in the report rather than being silently skipped.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import re
import warnings

from astropy.io import fits

from .contracts import KEYWORDS, json_value

FITS_NAME = re.compile(r"\.(fits?|fts)(\.(gz|fz))?$", re.I)


def is_link(path: Path) -> bool:
    """FR : Reconnaître un lien ou une jonction. EN: Detect a link or junction."""
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def check_paths(source: Path, output: Path) -> tuple[Path, Path]:
    """FR : Séparer source et sortie avant la lecture du contenu des fichiers.

    La source doit exister. La sortie doit être nouvelle, sans contenir la
    source ni être placée dedans. Une erreur de chemin empêche l'inventaire.
    EN: Reject collisions and existing outputs before reading input contents.
    The source must exist. The output must be new and cannot contain the source
    or lie inside it. Invalid paths prevent the inventory from starting.
    """
    if is_link(source) or is_link(output):
        raise ValueError("Les liens et jonctions ne sont pas acceptés comme racines.")
    source = source.resolve(strict=True)
    output = output.resolve()
    if not source.is_dir():
        raise ValueError("La source doit être un dossier.")
    if source == output or source in output.parents or output in source.parents:
        raise ValueError("Le dossier de sortie doit être distinct et extérieur à la source.")
    if output.exists():
        raise ValueError("La sortie existe déjà : choisir un nouveau dossier, sans écrasement.")
    return source, output


def discover(root: Path):
    """FR : Parcourir la racine choisie et nommer les fichiers FITS rencontrés.

    Les liens ne sont pas suivis. Les erreurs de dossier et de fichier sont
    consignées. Le tri rend l'ordre stable ; il ne prouve pas une complétude.
    EN: Return ordered FITS paths and explicit traversal incidents.
    Links are not followed. Directory and file errors are recorded. Sorting
    makes ordering stable; it does not prove the archive was fully readable.
    """
    paths, incidents = [], []
    stack = [root]
    # FR : La pile parcourt les dossiers sans appel récursif de cette fonction.
    # EN: A stack visits directories without recursively calling this function.
    while stack:
        folder = stack.pop()
        try:
            with os.scandir(folder) as entries:
                for entry in entries:
                    path = Path(entry.path)
                    try:
                        if is_link(path):
                            incidents.append({"path": path.relative_to(root).as_posix(),
                                              "status": "skipped_link"})
                        elif entry.is_dir(follow_symlinks=False):
                            stack.append(path)
                        elif entry.is_file(follow_symlinks=False) and FITS_NAME.search(entry.name):
                            paths.append(path)
                    except OSError as exc:
                        incidents.append({"path": path.relative_to(root).as_posix(),
                                          "status": "traversal_error", "error": str(exc)})
        except OSError as exc:
            incidents.append({"path": folder.relative_to(root).as_posix(),
                              "status": "traversal_error", "error": str(exc)})
    return sorted(paths), sorted(incidents, key=lambda i: (i["path"], i["status"]))


def sha256_stream(stream):
    """FR : Hacher par blocs d'un Mio. EN: Hash using one-MiB blocks.

    FR : Un Mio vaut 1 048 576 octets ; aucun tableau de pixels n'est construit.
    EN: One MiB is 1,048,576 bytes; no image array is constructed.
    """
    digest = hashlib.sha256()
    while block := stream.read(1024 * 1024):
        digest.update(block)
    return digest.hexdigest()


def describe_hdu(hdu, index, digest, filename):
    """FR : Décrire une unité FITS à partir de son propre en-tête.

    HDU désigne une unité d'en-tête et de données. Son indice commence à zéro.
    Les dimensions gardent l'ordre FITS : NAXIS1, puis NAXIS2, et ainsi de suite.
    EN: Describe one FITS header/data unit (HDU) using its own header.
    HDU indices start at zero. Dimensions retain FITS order: NAXIS1, NAXIS2, etc.
    """
    header = hdu.header
    naxis = header.get("NAXIS", 0)
    dimensions = [header.get(f"NAXIS{i}") for i in range(1, naxis + 1)]
    image = bool(hdu.is_image and naxis > 0)
    stack_count = header.get("STACKCNT")
    stacked = image and (filename.lower().startswith("stacked_") or
                         isinstance(stack_count, (int, float)) and stack_count > 1)
    # FR : Le nom et STACKCNT donnent un classement provisoire, pas une preuve.
    # Aucun mot-clé d'un autre HDU n'est ajouté à cet en-tête.
    # EN: Filename and STACKCNT provide a tentative classification, not proof.
    # Keywords from another HDU are not inherited into this header.
    kind = ("stacked_candidate" if stacked else "image_2d_candidate" if image and naxis == 2
            else "image_other" if image else "empty_primary" if index == 0 and naxis == 0
            else "table_or_other")
    metadata = {key: json_value(header.get(key)) for key in KEYWORDS}
    flags = []
    for key in ("DATE-OBS", "EXPTIME", "TIMESYS"):
        if metadata[key] is None:
            flags.append(f"missing_{key.lower()}")
    if image:
        flags.append("time_semantics_unverified")
    if image and naxis != 2 and metadata["BAYERPAT"] is not None:
        flags.append("bayer_keyword_on_non_2d_image")
    cards = [{"keyword": card.keyword, "value": json_value(card.value), "comment": card.comment}
             for card in header.cards if card.keyword in KEYWORDS]
    return {"hdu_index": index, "frame_id": f"{digest}:{index}", "type": type(hdu).__name__,
            "kind": kind, "dimensions_fits_order": dimensions, "metadata": metadata,
            "raw_cards": cards, "flags": flags,
            "wcs_axes_present": all(header.get(k) for k in ("CTYPE1", "CTYPE2")),
            "wcs_validated": False, "time_validated": False}


def inspect_file(path: Path, root: Path):
    """FR : Hacher et inspecter un fichier, en conservant les avertissements.

    La lecture binaire et la lecture FITS partagent le même flux ouvert en rb.
    Une erreur devient un enregistrement ; les autres fichiers restent traitables.
    EN: Hash and inspect one file while retaining warnings and errors.
    Hashing and FITS inspection share the same read-only binary stream.
    An error becomes a record so other files can still be examined.
    """
    record = {"path": path.relative_to(root).as_posix(), "status": "ok", "sha256": None,
              "size_bytes": None, "hdus": [], "warnings": [], "error": None,
              "duplicate_of": None}
    observed_stat = None
    try:
        if is_link(path):
            raise OSError("Le fichier est devenu un lien depuis le parcours.")
        with path.open("rb") as stream:
            observed_stat = os.fstat(stream.fileno())
            record["size_bytes"] = observed_stat.st_size
            record["sha256"] = sha256_stream(stream)
            stream.seek(0)
            gzip_wrapped = stream.read(2) == b"\x1f\x8b"
            stream.seek(0)
            with warnings.catch_warnings(record=True) as captured:
                warnings.simplefilter("always")
                try:
                    with fits.open(stream, mode="readonly", memmap=False,
                                   do_not_scale_image_data=True, lazy_load_hdus=False) as hdus:
                        # FR : Vérifier la structure et les en-têtes sans accéder à .data.
                        # EN: Inspect structure and headers without accessing .data.
                        for index, hdu in enumerate(hdus):
                            hdu.verify("exception")
                            item = describe_hdu(hdu, index, record["sha256"], path.name)
                            record["hdus"].append(item)
                            info = hdu.fileinfo()
                            # FR : Une taille déclarée excessive signale un FITS tronqué.
                            # Les offsets décompressés ne décrivent pas la taille gzip.
                            # EN: An oversized declared span signals truncated FITS.
                            # Decompressed offsets do not describe gzip file size.
                            if (not gzip_wrapped and info is not None and
                                    info["datLoc"] + info["datSpan"] > observed_stat.st_size):
                                raise ValueError("FITS tronqué : taille déclarée supérieure au fichier.")
                finally:
                    record["warnings"] = list(dict.fromkeys(str(w.message) for w in captured))
        if record["warnings"]:
            record["status"] = "warning"
    except Exception as exc:
        record["status"] = "error"
        record["error"] = f"{type(exc).__name__}: {exc}"
    if observed_stat is not None:
        try:
            current_stat = path.stat()
            # FR : Ces attributs signalent les variations observées pendant lecture.
            # Ils ne bloquent pas les modifications concurrentes par un autre outil.
            # EN: These attributes flag observed changes during reading.
            # They do not lock out concurrent edits by another tool.
            signature = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns)
            if signature(current_stat) != signature(observed_stat):
                record["status"] = "changed"
                record["error"] = "Le fichier a changé pendant l’inventaire ; empreinte non fiable."
        except OSError as exc:
            record["status"], record["error"] = "changed", str(exc)
    return record


def inventory(root: Path, progress=None):
    """FR : Rendre les fichiers et incidents pour une racine choisie par l'appelant.

    Les octets identiques donnent un doublon de fichier, pas une identité céleste.
    Le suivi de progression compte les fichiers, sans mesurer la qualité du ciel.
    EN: Return file records and incidents for the caller's selected root.
    Identical bytes indicate duplicate files, not identical celestial objects.
    Progress counts files; it does not measure observing quality.
    """
    paths, incidents = discover(root)
    files, seen = [], {}
    for index, path in enumerate(paths, 1):
        record = inspect_file(path, root)
        if record["sha256"] and record["status"] not in ("changed", "error"):
            record["duplicate_of"] = seen.get(record["sha256"])
            seen.setdefault(record["sha256"], record["path"])
        files.append(record)
        if progress is not None and (index % 100 == 0 or index == len(paths)):
            progress(index, len(paths))
    return files, incidents
