# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: command-line orchestration and provenance.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
"""FR : Relier les arguments aux opérations et conserver leur provenance.

Les commandes lisent soit un inventaire, soit des copies explicites. Seule la
commande d'inventaire parcourt le dossier source demandé. Un code zéro décrit
le contrat de la commande ; il ne certifie pas une découverte ou l'horloge.

EN: Dispatch command arguments and retain operational provenance.
Commands consume manifests or explicit copies. Only inventory traverses the
requested source folder. Exit zero describes a command contract, not a
discovery, qualified instrument clock or complete scientific validation.
"""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import platform
import subprocess
import sys
import uuid

import astropy
import numpy

from . import __version__
from .contracts import SCHEMA_VERSION
from .inventory import check_paths, inventory
from .reports import summarize, write_reports
from .sessions import check_session_output, group_sessions, load_manifest
from .session_reports import write_session_reports
from .timing import audit_timing
from .timing_reports import write_timing_reports
from .wcs_audit import audit_wcs
from .wcs_reports import write_wcs_reports
from .workset import prepare_workset
import hashlib
import json


def _positive_integer(text):
    """FR : Entier strictement positif. EN: Strictly positive CLI integer."""
    try:
        value = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError('Un entier positif est requis.') from exc
    if value <= 0:
        raise argparse.ArgumentTypeError('Un entier positif est requis.')
    return value


def source_commit():
    """FR : Relever Git si les sources appartiennent à un dépôt accessible.

    Deux lectures bornées à cinq secondes donnent commit et état modifié.
    Une installation sans Git ou hors dépôt conserve des valeurs inconnues.
    EN: Read optional Git revision and dirty state with bounded subprocesses.
    Installed packages outside a checkout may report unknown provenance here;
    this metadata lookup performs no astronomical query.
    """
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"],
                                cwd=Path(__file__).resolve().parents[2],
                                capture_output=True, text=True, timeout=5, check=True)
        dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=normal"],
                               cwd=Path(__file__).resolve().parents[2], capture_output=True,
                               text=True, timeout=5, check=True)
        return {"commit": result.stdout.strip(), "working_tree_dirty": bool(dirty.stdout)}
    except (OSError, subprocess.SubprocessError):
        return {"commit": None, "working_tree_dirty": None}


def main(argv=None):
    """FR : Valider les arguments, appeler le module, puis rendre son état.

    Les messages restent ceux des contrats existants. Les horodatages de
    création du rapport viennent de l'ordinateur, sans qualifier DATE-OBS.
    EN: Parse arguments, dispatch a module and return its documented status.
    Report-creation timestamps describe this computer's run, not qualification
    of image acquisition times. argparse may itself exit for help or bad input.
    """
    parser = argparse.ArgumentParser(description="Inventaire, diagnostics et contrôles FITS locaux en lecture seule.")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    command = sub.add_parser("inventory", help="Hacher et relever les en-têtes FITS.")
    command.add_argument("source", type=Path, help="Dossier des archives originales.")
    command.add_argument("--output", required=True, type=Path, help="Nouveau dossier de rapports, hors des archives.")
    # FR : Les nouvelles commandes utilisent local/ du dossier courant.
    # EN: Archive commands anchor local/ to the current working directory.
    archive = sub.add_parser('archive-survey', help='Fouiller les copies locales et rendre compte de chaque fichier inventorié.')
    archive.add_argument('inventory', type=Path)
    archive.add_argument('--workset', type=Path, nargs='+', required=True, help='Manifestes des copies vérifiées.')
    archive.add_argument('--output', type=Path, required=True)
    archive.add_argument('--local-root', type=Path, default=Path.cwd()/'local',
                         help='Racine privée contenant toutes les entrées et sorties de cette fouille.')
    archive.add_argument('--resume', action='store_true', help='Reprendre seulement si entrées et code sont identiques.')
    archive.add_argument('--exploratory-registration', action='store_true', help='Autoriser un recalage faible distinct, jamais qualifié scientifiquement.')
    archive.add_argument('--shift-stack', action='store_true', help='Activer la recherche profonde sur sa grille bornée, avec alertes non calibrées.')
    archive.add_argument('--gallery', type=Path, help='Nouveau dossier de galerie privée, dans la racine locale.')
    archive.add_argument('--references', type=Path, help='Éphémérides locales explicites, sans requête réseau.')
    archive.add_argument('--source-map', type=Path, help='Table JSON locale ancien chemin:identifiant complet. / Local provenance map.')
    archive.add_argument('--maximum-load-mib', type=_positive_integer, default=256,
                         help='Budget estimé de chargement en Mio, défaut 256. / Estimated input loading budget in MiB.')
    gallery = sub.add_parser('archive-gallery', help='Créer les médias d’une fouille locale ou de candidats choisis.')
    gallery.add_argument('survey', type=Path)
    gallery.add_argument('--output', type=Path, required=True)
    gallery.add_argument('--candidate', nargs='+', help='Identifiants exacts des candidats à illustrer.')
    gallery.add_argument('--media-limit', type=int, default=12)
    gallery.add_argument('--local-root', type=Path, default=Path.cwd()/'local')
    gallery.add_argument('--maximum-load-mib', type=_positive_integer, default=256,
                         help='Budget estimé par pose en Mio, défaut 256. / Per-frame estimated loading budget in MiB.')
    sessions_command = sub.add_parser("sessions", help="Regrouper les poses d’un manifeste existant.")
    sessions_command.add_argument("manifest", type=Path, help="manifest.json issu de l’inventaire.")
    sessions_command.add_argument("--output", required=True, type=Path, help="Nouveau dossier de rapports privés.")
    sessions_command.add_argument("--gap-seconds", type=float, default=1800,
                                  help="Séparer après un intervalle strictement supérieur au seuil (défaut : 1800 s).")
    timing_command = sub.add_parser("timing", help="Diagnostiquer les heures sans qualifier l’horloge.")
    timing_command.add_argument("manifest", type=Path, help="Manifeste local d’inventaire.")
    timing_command.add_argument("--output", required=True, type=Path, help="Nouveau dossier local de rapports privés.")
    timing_command.add_argument("--gap-seconds", type=float, default=1800,
                               help="Signaler les interruptions au-delà de ce seuil (défaut : 1800 s).")
    wcs_command = sub.add_parser("wcs", help="Examiner les informations WCS d’un manifeste partiel.")
    wcs_command.add_argument("manifest", type=Path, help="Manifeste local d’inventaire.")
    wcs_command.add_argument("--output", required=True, type=Path, help="Nouveau dossier local de rapports privés.")
    wcs_command.add_argument("--max-condition", type=float, default=1e8,
                            help="Seuil de conditionnement numérique du bloc CD, pas de précision astrométrique.")
    workset_command=sub.add_parser('workset',help='Copier une sélection explicite et capturer les en-têtes complets.')
    workset_command.add_argument('selection',type=Path,help='Sélection JSON locale, chemins sources absolus.')
    workset_command.add_argument('--output',required=True,type=Path,help='Nouveau dossier dans local/ du projet.')
    astro=sub.add_parser('astrometry',help='Comparer une copie WCS à un catalogue local, hors ligne.')
    astro.add_argument('workset',type=Path);astro.add_argument('--file-index',type=int,required=True)
    astro.add_argument('--catalog',type=Path,required=True);astro.add_argument('--output',type=Path,required=True)
    registration = sub.add_parser('register', help='Recaler des copies locales avec étoiles de contrôle réservées.')
    registration.add_argument('workset', type=Path)
    registration.add_argument('--reference-index', type=int, required=True)
    registration.add_argument('--frame-indices', type=int, nargs='+', required=True)
    registration.add_argument('--output', type=Path, required=True)
    gaia_frames = sub.add_parser('gaia-frames', help='Comparer à Gaia les étoiles réservées de poses recalées, hors ligne.')
    gaia_frames.add_argument('workset', type=Path)
    gaia_frames.add_argument('--registration', type=Path, required=True)
    gaia_frames.add_argument('--catalog', type=Path, required=True)
    gaia_frames.add_argument('--output', type=Path, required=True)
    time_evidence = sub.add_parser('time-evidence', help='Préparer les preuves temporelles depuis les en-têtes des copies locales.')
    time_evidence.add_argument('workset', type=Path)
    time_evidence.add_argument('--output', type=Path, required=True)
    moving = sub.add_parser('moving-synthetic', help='Tester des trajectoires sur images et temps fictifs uniquement.')
    moving.add_argument('manifest', type=Path)
    moving.add_argument('--truth', type=Path, required=True)
    moving.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv)
    # FR : Les imports de traitement sont différés jusqu'à la commande choisie.
    # EN: Processing imports are deferred until their command is selected.
    if args.command == 'archive-gallery':
        from .archive_privacy import private_root
        from .astrometry import local_path
        from .archive_gallery import write_archive_gallery
        try:
            base = private_root(args.local_root, Path.cwd()/'local')
            survey_path = local_path(args.survey, base)
            result = json.loads(survey_path.read_text(encoding='utf-8'))
            report = write_archive_gallery(result, args.output, base,
                media_limit=args.media_limit, candidate_ids=args.candidate,
                maximum_load_bytes=args.maximum_load_mib*1024*1024)
            print(json.dumps(report, ensure_ascii=False))
            return 0
        except (ValueError, OSError, ImportError) as exc:
            print(f'Erreur : {exc}', file=sys.stderr)
            return 1
    if args.command == 'archive-survey':
        from .archive_survey import run_archive_survey
        from .archive_identification import assess_identifications, validate_references
        from .archive_provenance import parse_source_map_json
        from .workset import digest
        from .archive_privacy import private_root
        from .astrometry import local_path
        try:
            base = private_root(args.local_root, Path.cwd()/'local')
            # FR : Refuser les entrées auxiliaires avant de traiter les pixels.
            # EN: Reject invalid auxiliary inputs before expensive pixel work.
            source_map = parse_source_map_json(local_path(args.source_map, base).read_text(encoding='utf-8-sig')) if args.source_map else None
            reference_path = local_path(args.references, base) if args.references else None
            reference_hash = digest(reference_path) if reference_path else None
            references = json.loads(reference_path.read_text(encoding='utf-8-sig')) if reference_path else []
            validate_references(references)
            detector = None
            # FR : Choisir un processeur figé avant toute recherche, sans réglage après résultat.
            # EN: Select a frozen processor before search; never tune from its result.
            if args.shift_stack and args.exploratory_registration:
                from .archive_processing import process_window_exploratory_deep
                detector = process_window_exploratory_deep
            elif args.shift_stack:
                from .archive_processing import process_window_deep
                detector = process_window_deep
            elif args.exploratory_registration:
                from .archive_processing import process_window_exploratory
                detector = process_window_exploratory
            result = run_archive_survey(args.inventory, args.workset, args.output, base,
                resume=args.resume, detector=detector, source_map=source_map,
                maximum_load_bytes=args.maximum_load_mib*1024*1024)
            if reference_path and digest(reference_path) != reference_hash:
                raise ValueError('Le fichier de références a changé pendant la fouille.')
            assess_identifications(result, references)
            # FR : Cette empreinte concerne la comparaison ultérieure, pas une preuve d'identité.
            # EN: This hash records later reference comparison, not identification evidence by itself.
            result['identification_summary']['reference_file_sha256'] = reference_hash
            (args.output/'survey.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
            if args.gallery:
                from .archive_gallery import write_archive_gallery
                write_archive_gallery(result, args.gallery, base,
                    maximum_load_bytes=args.maximum_load_mib*1024*1024)
            print(json.dumps(result['summary'], ensure_ascii=False))
            print(f'Bilan local : {args.output.resolve()}')
            return 0 if result['summary']['archive_fully_analysed'] else 2
        except (ValueError, OSError, ImportError) as exc:
            print(f'Erreur : {exc}', file=sys.stderr)
            return 1
    if args.command == 'moving-synthetic':
        from .moving import run_moving_synthetic
        try:
            result = run_moving_synthetic(args.manifest, args.truth, args.output, Path(__file__).resolve().parents[2]/'local')
            import photutils, scipy
            result.update(program_version=__version__, source_revision=source_commit(),
                created_at_utc=datetime.now(timezone.utc).isoformat(), environment={'python':platform.python_version(),
                'astropy':astropy.__version__, 'numpy':numpy.__version__, 'photutils':photutils.__version__, 'scipy':scipy.__version__})
            (args.output/'moving.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
            print(json.dumps(result['summary'],ensure_ascii=False))
            return 0 if result['summary']['exploratory_criteria_passed'] else 2
        except (ValueError, OSError) as exc:
            print(f'Erreur : {exc}',file=sys.stderr); return 1
    if args.command == 'time-evidence':
        # FR : Préparer un dossier de preuves n'effectue aucune mesure d'horloge.
        # EN: Preparing an evidence folder performs no instrument-clock measurement.
        from .time_evidence import run_time_evidence
        try:
            result = run_time_evidence(args.workset, args.output, Path(__file__).resolve().parents[2]/'local')
            result.update(program_version=__version__, source_revision=source_commit(),
                          created_at_utc=datetime.now(timezone.utc).isoformat(),
                          environment={'python': platform.python_version(), 'astropy': astropy.__version__, 'numpy': numpy.__version__})
            (args.output/'time-evidence.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
            print(json.dumps(result['summary'], ensure_ascii=False))
            print('Dossier produit ; horloge non qualifiée, export temporel scientifique refusé.')
            return 2
        except (ValueError, OSError) as exc:
            print(f'Erreur : {exc}', file=sys.stderr)
            return 1
    if args.command == 'gaia-frames':
        from .gaia_frames import run_gaia_frames
        try:
            result = run_gaia_frames(args.workset, args.registration, args.catalog, args.output,
                                     Path(__file__).resolve().parents[2]/'local')
            import photutils, scipy
            result.update(program_version=__version__, source_revision=source_commit(),
                          created_at_utc=datetime.now(timezone.utc).isoformat(),
                          environment={'python': platform.python_version(), 'astropy': astropy.__version__,
                                       'numpy': numpy.__version__, 'photutils': photutils.__version__, 'scipy': scipy.__version__})
            (args.output/'gaia-frames.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
            for frame in result['frames']:
                print(json.dumps({'file_index': frame['file_index'], 'criteria_passed': frame['criteria_passed'],
                                  'control': frame.get('control', {}).get('metrics'), 'error': frame.get('error')}, ensure_ascii=False))
            return 0 if result['all_criteria_passed'] else 2
        except (ValueError, OSError) as exc:
            print(f'Erreur : {exc}', file=sys.stderr)
            return 1
    if args.command == 'register':
        from .registration import run_registration
        try:
            result = run_registration(args.workset, args.reference_index, args.frame_indices,
                                      args.output, Path(__file__).resolve().parents[2]/'local')
            import photutils, scipy
            result.update(program_version=__version__, source_revision=source_commit(),
                          created_at_utc=datetime.now(timezone.utc).isoformat(),
                          environment={'python':platform.python_version(), 'astropy':astropy.__version__,
                                       'numpy':numpy.__version__, 'photutils':photutils.__version__, 'scipy':scipy.__version__})
            (args.output/'registration.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
            for frame in result['frames']:
                print(json.dumps({'file_index':frame['file_index'], 'criteria_passed':frame['criteria_passed'],
                                  'metrics':frame.get('metrics'), 'error':frame.get('error')}, ensure_ascii=False))
            return 0 if result['all_criteria_passed'] else 2
        except (ValueError, OSError) as exc:
            print(f'Erreur : {exc}', file=sys.stderr)
            return 1
    if args.command == "sessions":
        return run_sessions(args)
    if args.command == "timing":
        return run_timing(args)
    if args.command == "wcs":
        return run_wcs(args)
    if args.command == 'workset':
        return run_workset(args)
    if args.command == 'astrometry':
        from .astrometry import run_comparison
        try:
            result=run_comparison(args.workset,args.file_index,args.catalog,args.output,Path(__file__).resolve().parents[2]/'local')
            import photutils,scipy
            result.update(program_version=__version__,source_revision=source_commit(),
                          created_at_utc=datetime.now(timezone.utc).isoformat(),
                          environment={'python':platform.python_version(),'astropy':astropy.__version__,
                                       'numpy':numpy.__version__,'photutils':photutils.__version__,'scipy':scipy.__version__})
            (args.output/'astrometry.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
            print(json.dumps(result['metrics'],ensure_ascii=False))
            return 0 if result['metrics']['empirical_criteria_passed'] else 2
        except (ValueError,OSError) as exc:
            print(f'Erreur : {exc}',file=sys.stderr);return 1
    # FR : Le dernier cas est inventory ; le parseur impose une commande connue.
    # EN: The remaining command is inventory; argparse already restricts choices.
    try:
        root, output = check_paths(args.source, args.output)
        started = datetime.now(timezone.utc).isoformat()
        files, incidents = inventory(root, progress=lambda done, total: print(
            f"Inventaire : {done}/{total}", file=sys.stderr, flush=True))
        document = {"schema_version": SCHEMA_VERSION, "run_id": str(uuid.uuid4()),
                    "started_at_utc": started, "finished_at_utc": datetime.now(timezone.utc).isoformat(),
                    "program_version": __version__, "source_revision": source_commit(),
                    "environment": {"python": platform.python_version(), "system": platform.system(),
                                    "astropy": astropy.__version__, "numpy": numpy.__version__},
                    "input_root": str(root), "read_mode": "readonly", "hash_algorithm": "SHA-256",
                    "pixels_loaded": False, "files": files, "traversal_incidents": incidents,
                    "summary": summarize(files, incidents)}
        write_reports(output, document)
    except (ValueError, OSError) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1
    summary = document["summary"]
    print(f"{summary['files']} fichiers, {summary['hdus']} HDU, {summary['duplicates']} doublon(s).")
    print(f"Rapports locaux : {output}")
    if (not files or incidents or any(file["status"] != "ok" for file in files)):
        return 2
    return 0


def run_sessions(args):
    """FR : Grouper depuis un manifeste existant, sans revisiter les archives.

    Les incidents et heures inconnues rendent le bilan partiel (code 2).
    EN: Group an existing manifest without traversing source archives again.
    Incidents, excluded records and unknown exposure/time information retain
    a partial status rather than silently becoming successful measurements.
    """
    try:
        manifest, digest = load_manifest(args.manifest)
        output = check_session_output(args.manifest, args.output, manifest)
        document = group_sessions(manifest, args.gap_seconds)
        document.update(run_id=str(uuid.uuid4()), created_at_utc=datetime.now(timezone.utc).isoformat(),
                        program_version=__version__, source_revision=source_commit(),
                        input_manifest_sha256=digest, input_manifest_path=str(args.manifest.resolve()),
                        input_inventory_run_id=manifest.get('run_id'),
                        input_inventory_revision=manifest.get('source_revision'))
        write_session_reports(output, document)
    except (ValueError, OSError) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1
    summary = document['summary']
    print(f"{summary['session_count']} séance(s) candidate(s), {summary['grouped_hdus']} HDU retenues, {summary['excluded_hdus']} exclues.")
    print(f"Rapports locaux : {output}")
    issues = (not document['sessions'] or summary['excluded_hdus'] or summary['file_incidents']
              or summary['inventory_traversal_incidents']
              or any(s['unknown_exposure_count'] or s['duplicate_timestamp_count'] for s in document['sessions']))
    return 2 if issues else 0


def run_timing(args):
    """FR : Examiner les heures déclarées et garder la qualification absente.

    EN: Audit declared times while explicitly withholding clock qualification.
    The intentional exit code 2 survives even a syntactically consistent header.
    FR : Le code 2 reste intentionnel même avec un en-tête cohérent.
    """
    try:
        manifest, digest = load_manifest(args.manifest)
        output = check_session_output(args.manifest, args.output, manifest)
        grouped = group_sessions(manifest, args.gap_seconds)
        document = audit_timing(manifest, grouped, args.gap_seconds)
        document.update(run_id=str(uuid.uuid4()), created_at_utc=datetime.now(timezone.utc).isoformat(),
                        program_version=__version__, source_revision=source_commit(),
                        input_manifest_sha256=digest, input_manifest_path=str(args.manifest.resolve()),
                        input_inventory_run_id=manifest.get('run_id'),
                        input_inventory_revision=manifest.get('source_revision'))
        write_timing_reports(output, document)
    except (ValueError, OSError) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1
    summary = document['summary']
    print(f"{summary['candidate_hdus']} HDU candidates, {summary['cadence_hdus']} retenues pour cadence, 0 heure scientifiquement qualifiée.")
    print(f"Rapports locaux : {output}")
    # FR : Un en-tête cohérent ne certifie jamais l'horloge dans cette version.
    # EN: Header consistency never becomes clock certification in this version.
    return 2


def run_wcs(args):
    """FR : Examiner la déclaration WCS, sans en valider la précision céleste.

    EN: Audit declared WCS metadata without certifying celestial accuracy.
    Finite, numerically conditioned matrices remain distinct from measured
    residuals and an absolute astrometric error budget.
    FR : Des matrices finies restent distinctes des résidus mesurés et du budget d'erreur absolue.
    """
    try:
        manifest,digest=load_manifest(args.manifest)
        output=check_session_output(args.manifest,args.output,manifest)
        document=audit_wcs(manifest,args.max_condition)
        document.update(run_id=str(uuid.uuid4()),created_at_utc=datetime.now(timezone.utc).isoformat(),
                        program_version=__version__,source_revision=source_commit(),
                        input_manifest_sha256=digest,input_manifest_path=str(args.manifest.resolve()),
                        input_inventory_run_id=manifest.get('run_id'),
                        input_inventory_revision=manifest.get('source_revision'))
        write_wcs_reports(output,document)
    except (ValueError,OSError) as exc:
        print(f"Erreur : {exc}",file=sys.stderr)
        return 1
    print(f"{document['summary']['input_hdus']} HDU examinées, 0 WCS scientifiquement validée.")
    print(f"Rapports locaux : {output}")
    return 2


def run_workset(args):
    """FR : Copier uniquement une sélection explicite et signer son descriptif.

    Le protocole vérifie les originaux sans les modifier. La CLI complète le
    bilan avec la version, l'environnement et l'empreinte du JSON de sélection.
    EN: Copy only an explicit selection and record selection provenance.
    The copying protocol checks originals without modifying them; this wrapper
    adds version, environment and the exact selection-JSON byte hash.
    """
    try:
        data=args.selection.read_bytes();selection=json.loads(data)
        report=prepare_workset(selection,args.output,Path(__file__).resolve().parents[2]/'local')
        output=args.output.resolve()
        report.update(program_version=__version__,source_revision=source_commit(),
                      environment={'python':platform.python_version(),'astropy':astropy.__version__,'numpy':numpy.__version__},
                      selection_sha256=hashlib.sha256(data).hexdigest(),
                      created_at_utc=datetime.now(timezone.utc).isoformat())
        (output/'workset.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
    except (ValueError,OSError) as exc:
        print(f'Erreur : {exc}',file=sys.stderr);return 1
    print(f"{len(report['files'])} copies vérifiées ; en-têtes complets dans {output}.")
    return 0
