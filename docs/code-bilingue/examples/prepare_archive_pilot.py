# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# COPIE DE LECTURE / READING COPY — original: examples/prepare_archive_pilot.py
# FR : Copie documentaire seulement ; ne pas importer ni exécuter.
# EN: Documentation-only copy; do not import or execute.
# FR : Le code garde le contexte du fichier original au commit db874af.
# EN: Code retains the original file context at commit db874af.
"""FR : Préparer une sélection locale figée, sans détection ou décodage de pixels.

Les vérifications d'empreinte lisent tous les octets. Seuls les en-têtes sont
interprétés comme FITS. Cette recette expérimentale n'est ni une API Python
stable ni une nouvelle commande gar. Ses rapports restent privés.
EN: Prepare a frozen local selection without detection or pixel decoding.
Hash checks stream all file bytes. Only image headers are interpreted.
This experimental recipe is not a stable Python API or a new gar command.
Its reports remain private.
"""
import argparse
import ctypes
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))

from gar.archive_gallery_integrity import normalized_hash
from gar.archive_load_budget import DEFAULT_MAXIMUM_LOAD_BYTES
from gar.archive_privacy import private_root
from gar.archive_processing import PROCESSING_PARAMETERS, process_window
from gar.archive_provenance import normalize_source
from gar.archive_survey import (_header_metadata, _prepare_records, _preflight_load,
                                _records, _sessions, _sources_signature, _times, _windows)
from gar.astrometry import local_path
from gar.workset import digest

# FR : Les valeurs sont en octets. Un Gio/GiB vaut 1 073 741 824 octets.
# Les réserves de disque et de RAM ne sont pas des allocations garanties.
# EN: Values use bytes. One GiB is 1,073,741,824 bytes.
# Disk and RAM reserves are policy checks, not guaranteed allocations.
GIB = 1024**3
POLICY = dict(window_size=8, overlap=4, maximum_load_bytes=DEFAULT_MAXIMUM_LOAD_BYTES,
              disk_reserve_bytes=3*GIB, output_provision_bytes=512*1024**2,
              memory_reserve_bytes=GIB, processor='process_window',
              exploratory_registration=False, shift_stack=False)


def resource_snapshot(base):
    """FR : Photographier les ressources disponibles. EN: Snapshot resources.

    This is not a peak-memory measurement or a reservation of system memory.
    Unknown available memory stays unknown rather than becoming zero or infinity.
    FR : Cet instantané n'est ni un pic mémoire ni une réservation de RAM.
    La mémoire disponible inconnue reste inconnue, sans devenir zéro ou infinie.
    """
    available = None
    if sys.platform == 'win32':
        class MemoryStatus(ctypes.Structure):
            """FR : Décrire les champs de l'API Windows. EN: Match Windows API fields.

            FR : Les compteurs de capacité sont des octets, pas des pixels.
            EN: Capacity counters use bytes, not image pixels.
            """
            _fields_ = [('length', ctypes.c_ulong), ('load', ctypes.c_ulong)]+[
                (name, ctypes.c_ulonglong) for name in ('total_physical', 'available_physical',
                'total_pagefile', 'available_pagefile', 'total_virtual', 'available_virtual', 'extended_virtual')]
        status = MemoryStatus()
        status.length = ctypes.sizeof(status)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            available = int(status.available_physical)
    return dict(disk_free_bytes=shutil.disk_usage(base).free,
                available_physical_bytes=available, process_peak_measured=False)


def _read(path):
    """FR : Lire un JSON local, avec BOM éventuel. EN: Read local JSON, allowing a BOM."""
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def _save(path, value):
    """FR : Écrire un bilan JSON sans NaN. EN: Write a JSON report without NaN.

    FR : Cette écriture ne constitue pas une sauvegarde atomique du lot entier.
    EN: This write does not make the complete preparation an atomic transaction.
    """
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')


def prepare(selection_path, output, base, *, resources=resource_snapshot):
    """FR : Vérifier chaque choix exact et conserver tous les refus.

    EN: Verify every exact selection and retain every refusal.
    Old report pointers choose manifest entries, never path suffixes. Source
    identifiers remain labels and are never resolved, probed, opened or copied.
    FR : Les pointeurs du rapport désignent des entrées exactes de manifeste.
    Aucun suffixe n'est deviné. Les identifiants source restent des étiquettes,
    jamais des chemins à résoudre, sonder, ouvrir ou copier pendant cette étape.
    """
    base = Path(base).resolve()
    selection_path, output = local_path(selection_path, base), local_path(output, base)
    if output.exists():
        raise ValueError('Choisir une nouvelle sortie privée de préparation.')
    selection_hash = digest(selection_path)
    selection = _read(selection_path)
    report_path = local_path(selection['survey_path'], base)
    report_hash = digest(report_path)
    if report_hash != normalized_hash(selection['survey_sha256']):
        raise ValueError('Rapport de sélection modifié.')
    historical = _read(report_path)
    ordinal, chosen = selection['session_ordinal'], selection['frame_ids']
    # FR : Le numéro de séance commence à un ; l'ordre de toutes ses poses est figé.
    # Le choix de la séance précède ce contrôle, sans sélection après résultats.
    # EN: Session ordinals start at one; the complete frame order is frozen.
    # The session is selected before these checks, not from search results.
    if type(ordinal) is not int or not 1 <= ordinal <= len(historical['sessions']):
        raise ValueError('Numéro de séance sélectionnée incorrect.')
    if (not isinstance(chosen, list) or not chosen or any(not isinstance(i, str) for i in chosen)
            or len(set(chosen)) != len(chosen)
            or chosen != historical['sessions'][ordinal-1]['frame_ids']):
        raise ValueError('La liste doit conserver toutes les poses de la séance choisie, dans leur ordre.')
    old_frames = {f['frame_id']:f for f in historical['frames']}
    if len(old_frames) != len(historical['frames']) or not set(chosen) <= old_frames.keys():
        raise ValueError('Identifiants de poses inconnus ou répétés.')
    output.mkdir(parents=True)
    watched = {str(selection_path):selection_hash, str(report_path):report_hash}
    manifests, entries, inventory, decisions, index = {}, [], [], [], {}
    # FR : Ne visiter que les entrées explicitement choisies ; aucun parcours.
    # EN: Visit only explicitly chosen entries, without scanning any device.
    for frame_id in chosen:
        old = old_frames[frame_id]
        decision = dict(selected_frame_id=frame_id, status='refused', reason=None)
        try:
            wp = local_path(old['workset_path'], base)
            if str(wp) not in manifests:
                actual = digest(wp)
                if actual != historical['input_sha256'].get(str(wp)):
                    raise ValueError('Manifeste de copies différent du rapport figé.')
                manifest = _read(wp)
                if manifest.get('workset_schema_version') != '1.0' or manifest.get('success') is not True:
                    raise ValueError('Manifeste de copies incomplet ou incompatible.')
                manifests[str(wp)] = manifest
                watched[str(wp)] = actual
            number = old['workset_file_index']
            # FR : Cet indice de manifeste commence à zéro. Il ne désigne pas
            # l'indice HDU, qui sera vérifié séparément dans le même fichier.
            # EN: This manifest entry index is zero-based. It is distinct
            # from the HDU index checked separately within the selected file.
            if type(number) is not int or number < 0:
                raise ValueError('Indice de copie incorrect.')
            entry = manifests[str(wp)]['files'][number]
            source = entry['source']
            source_key = normalize_source(source)
            cp = local_path(wp.parent/entry['local_copy'], base)
            if cp != local_path(old['local_copy'], base):
                raise ValueError('Chemin exact de copie contradictoire.')
            expected = normalized_hash(entry['sha256_copy'])
            if expected != normalized_hash(old['sha256']) or digest(cp) != expected:
                raise ValueError('Empreinte de copie différente de la sélection figée.')
            hdu = old['hdu_index']
            if type(hdu) is not int or hdu < 0:
                raise ValueError('Indice HDU entier positif ou nul requis.')
            meta, shape = _header_metadata(cp, hdu)
            # FR : L'en-tête donne dimensions et déclarations sans décoder .data.
            # Le hachage précédent a toutefois lu tous les octets du fichier.
            # EN: The header supplies dimensions/declarations without decoding .data.
            # The preceding hash check still read every file byte.
            watched[str(cp)] = expected
            position = len(entries)
            entries.append(dict(source=source, local_copy=str(cp), sha256_copy=expected))
            # FR : Ne pas transformer le hash de copie en preuve historique indépendante.
            # EN: A copy hash must not masquerade as independent historical evidence.
            inventory.append(dict(path=source, source_identifier=source, hdu=hdu,
                                  kind='individual_candidate', status='header_read'))
            index.setdefault(source_key, []).append(dict(local_copy=str(cp), sha256=expected,
                workset_path=str(output/'workset.json'), workset_file_index=position))
            decision.update(status='verified', reason='exact_manifest_entry_and_copy_hash',
                            dimensions=shape, source_identifier=source, local_copy=str(cp), metadata=meta)
        except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            # FR : Un refus individuel reste associé à son choix ; les autres
            # entrées peuvent encore être contrôlées et le lot restera non prêt.
            # EN: Keep each refusal attached to its selection; other entries
            # can still be checked, while overall readiness remains false.
            decision['reason'] = f'{type(exc).__name__}: {exc}'
        decisions.append(decision)
    rows = _records(inventory)
    frames = _prepare_records(rows, index)
    sessions = _sessions(frames)
    windows = _windows(sessions, POLICY['window_size'], POLICY['overlap'])
    # FR : Former les fenêtres depuis les copies retenues, sans appel au moteur.
    # La prélecture contrôle en-têtes, capacités et estimation de chargement.
    # EN: Form windows from retained copies without running the processor.
    # Preflight checks headers, processor capacities and estimated input loading.
    checks = []
    for window in windows:
        try:
            decision = _preflight_load(window['frames'], process_window.archive_load_capabilities,
                                       POLICY['maximum_load_bytes'])
        except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            decision = dict(status='refused', reason='header_preflight_error',
                            error=f'{type(exc).__name__}: {exc}', estimated_loading_bytes=None)
        checks.append(dict(window_id=window['window_id'], frame_ids=[f['frame_id'] for f in window['frames']],
                           times_available=_times(window['frames']) is not None, load_preflight=decision))
    snapshot = resources(base)
    # FR : Ce maximum porte sur les estimations disponibles. Le zéro de repli
    # n'est pas un pic RAM mesuré ; les fenêtres refusées bloquent aussi ready.
    # EN: This maximum uses available estimates. The fallback zero is not
    # a measured RAM peak; refused windows independently prevent readiness.
    largest = max((c['load_preflight']['estimated_loading_bytes'] or 0 for c in checks), default=0)
    disk_ok = (type(snapshot.get('disk_free_bytes')) is int and
               snapshot['disk_free_bytes'] >= POLICY['disk_reserve_bytes']+POLICY['output_provision_bytes'])
    available = snapshot.get('available_physical_bytes')
    memory_ok = type(available) is int and available >= largest+POLICY['memory_reserve_bytes']
    # FR : Une préparation prête n'est pas une analyse ni une qualification.
    # EN: Readiness is neither an analysis nor scientific qualification.
    ready = (all(d['status'] == 'verified' for d in decisions) and len(frames) == len(chosen)
             and all(r['status'] == 'pending' for r in rows) and bool(checks)
             and all(c['load_preflight']['status'] == 'accepted' and c['times_available'] for c in checks)
             and disk_ok and memory_ok)
    # FR : Vérifier ensemble toutes les poses, les temps et les ressources.
    # Un instantané favorable ne réserve ni le disque ni la mémoire à venir.
    # EN: Require every frame, usable times and sufficient resource snapshots.
    # A favourable snapshot reserves neither future disk space nor memory.
    # FR : Une disparition tardive reste un refus écrit, pas un bilan perdu.
    # EN: A late disappearance remains a written refusal, not a lost report.
    integrity = []
    # FR : Relire chaque entrée surveillée, même après une autre contradiction.
    # Les états changed et unreadable ne deviennent pas une absence de candidat.
    # EN: Recheck every watched input even after another mismatch.
    # Changed or unreadable inputs never become a zero-candidate result.
    for path,expected in watched.items():
        check = dict(path=path, expected_sha256=expected, actual_sha256=None, status='unreadable')
        try:
            actual = digest(Path(path))
            check.update(actual_sha256=actual, status='unchanged' if actual == expected else 'changed')
        except OSError as exc:
            check['error'] = f'{type(exc).__name__}: {exc}'
        integrity.append(check)
    unchanged = all(c['status'] == 'unchanged' for c in integrity)
    if not unchanged:
        ready = False
    result = dict(preparation_version='1.0', ready_for_separate_pilot_plan=bool(ready), policy=dict(POLICY),
        processing_parameters=dict(PROCESSING_PARAMETERS), selected_count=len(chosen), verified_count=len(frames),
        decisions=decisions, inventory_records=rows, frames=frames,
        session_count=len(sessions), windows=checks, resources=snapshot,
        disk_reserve_check=disk_ok, memory_snapshot_check=memory_ok,
        maximum_estimated_loading_bytes=largest, input_sha256=watched, inputs_unchanged=unchanged,
        input_integrity=integrity,
        source_signature=_sources_signature(process_window), recipe_sha256=digest(Path(__file__)),
        pixel_arrays_decoded=False, detector_run=False, network_queries=False,
        source_paths_accessed=False, clock_qualified=False, discovery_claim=False)
    _save(output/'inventory.json', inventory)
    # FR : Le manifeste décrit les copies retenues ; la préparation complète
    # se décide dans preparation.json, avec tous les refus et limites.
    # EN: The workset describes retained copies; preparation.json decides
    # overall readiness and preserves refusals and limitations.
    _save(output/'workset.json', dict(workset_schema_version='1.0', success=True, files=entries))
    _save(output/'preparation.json', result)
    return result


if __name__ == '__main__':
    # FR : Dans l'original seulement : 0 prêt pour un plan de pilote séparé,
    # 2 non prêt avec bilan, 1 erreur empêchant la préparation.
    # EN: In the original only: 0 ready for a separate pilot plan,
    # 2 not ready with a report, 1 an error preventing preparation.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('selection', type=Path, help='Sélection privée figée / Frozen private selection')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--local-root', type=Path, default=Path.cwd()/'local')
    args = parser.parse_args()
    try:
        root = private_root(args.local_root, Path.cwd()/'local')
        result = prepare(args.selection, args.output, root)
        print(json.dumps({k:result[k] for k in ('selected_count','verified_count','session_count',
            'ready_for_separate_pilot_plan','disk_reserve_check','memory_snapshot_check')}, ensure_ascii=False))
        raise SystemExit(0 if result['ready_for_separate_pilot_plan'] else 2)
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        print(f'Erreur / Error: {exc}', file=sys.stderr)
        raise SystemExit(1)
