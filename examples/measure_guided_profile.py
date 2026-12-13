# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Préparer puis mesurer huit profils guidés, sur copies locales seulement.

La préparation ne mesure aucun centre. Un second plan fige trois étoiles F,
deux contrôles C et une région avant tout ajustement. Les refus sont conservés.
EN: Prepare and then measure eight guided profiles using local copies only.
Preparation fits no centre. A second plan fixes three F stars, two C controls
and a region before fitting. Refusals remain visible; nothing confirms a nucleus,
identity, qualified clock, angular speed or a natural positive control.
"""
from datetime import datetime, timedelta
import argparse
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path, PureWindowsPath
import sys
import warnings

import numpy as np
from astropy.io import fits
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'examples'))
sys.path.insert(0, str(ROOT / 'src'))
import guided_profile_math as maths
from gar.registration import detect


S1_SOURCE = ROOT / 'examples/inspect_natural_session.py'
S1_SHA256 = '78516c1de7325296a8f9ae3e5a8d82d3b77ec76c60e9dc379a69417606e388bf'
if hashlib.sha256(S1_SOURCE.read_bytes()).hexdigest() != S1_SHA256:
    raise ValueError('Gardes S1 modifiées. / Pinned S1 guards changed.')
_spec = importlib.util.spec_from_file_location('_gar_s2b_frozen_s1_guards', S1_SOURCE)
S1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S1)
_read_header = S1._read_header
_read_image = S1._read_image
resource_snapshot = S1.resource_snapshot
_resource_check = S1._resource_check
estimate_loading = S1.estimate_loading
MAXIMUM_JSON_BYTES = 4 * 1024**2


def _read_json(path, limit=MAXIMUM_JSON_BYTES):
    """FR : JSON borné, doublons/non-finis refusés, sans expansion de chemin.
    EN: Read bounded JSON, rejecting duplicate keys, nonfinite data and deep trees.
    """
    if path.suffix.lower() != '.json':
        raise ValueError('Fichier JSON requis. / A JSON file is required.')
    with path.open('rb') as stream:
        raw = stream.read(limit+1)
    if len(raw) > limit:
        raise ValueError('JSON trop volumineux. / JSON exceeds the bounded input size.')
    try:
        value = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=S1._unique, parse_constant=S1._reject_constant)
        def finite(item):
            if isinstance(item, float) and not math.isfinite(item):
                raise ValueError('Nombre JSON non fini. / Nonfinite JSON number.')
            if isinstance(item, dict):
                for child in item.values():
                    finite(child)
            elif isinstance(item, list):
                for child in item:
                    finite(child)
        finite(value)
    except RecursionError as exc:
        raise ValueError('JSON trop profond. / JSON nesting is too deep.') from exc
    return value, hashlib.sha256(raw).hexdigest()


def _relative(name, base):
    """FR : Valider la frontière lexicale avant tout sondage d'une entrée.
    EN: Check lexical input boundaries before probing the filesystem.
    """
    if (not isinstance(name, str) or not name or '\0' in name or PureWindowsPath(name).drive
            or Path(name).is_absolute() or any(p in ('.', '..', '') for p in name.replace('\\', '/').split('/'))):
        raise ValueError('Chemin local relatif sans traversée requis. / A relative local path without traversal is required.')
    return S1._safe(Path(base)/name, base, regular=True)


def _pin(value, base):
    """FR : Référence de preuve exacte. EN: Resolve an exact evidence reference."""
    if (not isinstance(value, dict) or set(value) != {'path', 'sha256'}
            or not isinstance(value['sha256'], str) or not S1.SHA256.fullmatch(value['sha256'])):
        raise ValueError('Preuve avec chemin et SHA-256 requise. / Evidence needs a path and SHA-256.')
    path = _relative(value['path'], base)
    document, digest = _read_json(path)
    if digest != value['sha256']:
        raise ValueError('Empreinte de preuve différente. / Evidence hash differs.')
    return document, path, digest


def _save(path, value):
    """FR : Écrire une seule fois du JSON standard. EN: Write standard JSON once."""
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(S1._strict(value), stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write('\n')


def _flags():
    """FR : Qualifications physiques séparées du succès logiciel.
    EN: Keep physical qualifications separate from software completion.
    """
    return dict(physical_nucleus_measured=False, motion_validated=False,
        natural_positive_validated=False, identities_confirmed=False, clock_qualified=False,
        astrometry_qualified=False, automatic_search_run=False, source_paths_accessed=False,
        scientific_submission_certified=False, physical_uncertainty_complete=False)


def source_profile():
    """FR : Conserver le code réellement importé et les bibliothèques.
    EN: Record the actually imported code and libraries, refusing another checkout.
    Historical evidence may retain its own earlier application version.
    """
    profile = S1.source_profile()
    for name, path in [('examples/guided_profile_math.py', Path(maths.__file__)),
                       ('examples/measure_guided_profile.py', Path(__file__))]:
        if path.resolve() != (ROOT/name).resolve():
            raise ValueError('Code importé d’une autre copie. / Imported source belongs to another checkout.')
        profile['sources'][name] = S1._digest(path)
    return profile


def _frame_rows(frames, base):
    """FR : Huit identités distinctes, dates croissantes, aucun chemin externe.
    EN: Validate eight distinct identities and increasing dates before FITS bytes.
    """
    if not isinstance(frames, list) or len(frames) != 8:
        raise ValueError('Exactement huit époques requises. / Exactly eight epochs are required.')
    parsed, identities, dates = [], set(), []
    for epoch, frame in enumerate(frames):
        if (not isinstance(frame, dict) or set(frame) != {'epoch', 'record_id', 'local_copy', 'sha256', 'declared_time'}
                or type(frame.get('epoch')) is not int or frame['epoch'] != epoch
                or type(frame.get('record_id')) is not int or frame['record_id'] < 0
                or not isinstance(frame.get('sha256'), str) or not S1.SHA256.fullmatch(frame['sha256'])
                or not isinstance(frame.get('declared_time'), str)):
            raise ValueError('Métadonnées d’époque invalides. / Invalid epoch metadata: '+str(epoch))
        if frame['record_id'] in identities:
            raise ValueError('Identité répétée. / Repeated record identity.')
        identities.add(frame['record_id'])
        try:
            dates.append(datetime.fromisoformat(frame['declared_time'].replace('Z', '+00:00')))
        except ValueError as exc:
            raise ValueError('Date déclarée invalide. / Invalid declared date.') from exc
        parsed.append((dict(frame), _relative(frame['local_copy'], base)))
    try:
        if any(b <= a for a, b in zip(dates, dates[1:])):
            raise ValueError('Dates non croissantes. / Declared dates must increase.')
    except TypeError as exc:
        raise ValueError('Bases temporelles mélangées. / Mixed timezone-aware and naive dates.') from exc
    if len({str(p) for _, p in parsed}) != 8:
        raise ValueError('Copie répétée. / Repeated local copy.')
    return parsed


def _check_private_evidence(plan, frames, base):
    """FR : Relier les huit époques S1 et les rôles de la référence S2A.
    EN: Bind eight S1 epochs and S2A reference roles, never probing source labels.
    A ledger proves retained software provenance, not independent sky identity.
    """
    watched, roles = [], None
    required = plan['input_kind'] == 'private_local_copy'
    if required and not all(k in plan for k in ('s1_evidence', 's2a_evidence')):
        raise ValueError('Preuves S1 et S2A privées requises. / Private inputs require S1 and S2A evidence.')
    documents = {}
    for key in ('s1_evidence', 's2a_evidence'):
        if key in plan:
            document, path, digest = _pin(plan[key], base)
            documents[key] = document
            watched.append((path, digest, key))
    if 's1_evidence' in documents:
        evidence = documents['s1_evidence']
        if (not isinstance(evidence, dict) or evidence.get('record_kind') != 'session_observation'
                or evidence.get('observation_schema_version') != '1.0'
                or evidence.get('all_inputs_unchanged') is not True or evidence.get('inspection_complete') is not True):
            raise ValueError('Preuve S1 incomplète. / S1 evidence is incomplete.')
        epochs = evidence.get('epochs', [])
        if not isinstance(epochs, list) or len(epochs) != 8 or any(not isinstance(e, dict) for e in epochs):
            raise ValueError('S1 ne contient pas huit époques. / S1 must contain eight epochs.')
        ledger = evidence.get('inputs', [])
        if not isinstance(ledger, list) or any(not isinstance(r, dict) or type(r.get('record_id')) is not int for r in ledger):
            raise ValueError('Registre S1 invalide. / Invalid S1 input ledger.')
        for frame, _ in frames:
            epoch = epochs[frame['epoch']]
            entries = [r for r in ledger if r.get('record_id') == frame['record_id']]
            if (type(epoch.get('epoch')) is not int or type(epoch.get('record_id')) is not int
                    or epoch['epoch'] != frame['epoch'] or epoch['record_id'] != frame['record_id']
                    or epoch.get('declared_time') != frame['declared_time'] or epoch.get('pixels_decoded') is not True
                    or len(entries) != 1 or entries[0].get('integrity') != 'unchanged'
                    or any(entries[0].get(k) != frame['sha256'] for k in ('expected_sha256', 'before_sha256', 'after_sha256'))):
                raise ValueError('Époque absente de la preuve S1. / Epoch does not match S1: '+str(frame['epoch']))
    if 's2a_evidence' in documents:
        evidence = documents['s2a_evidence']; reference = frames[0][0]
        if (not isinstance(evidence, dict) or evidence.get('record_kind') != 'guided_reference_diagnostic'
                or evidence.get('reference_assessment_schema_version') != '1.0'
                or type(evidence.get('record_id')) is not int
                or evidence.get('record_id') != reference['record_id']
                or evidence.get('expected_sha256') != reference['sha256']
                or evidence.get('diagnostic_complete') is not True or evidence.get('all_inputs_unchanged') is not True):
            raise ValueError('Référence S2A différente. / S2A reference does not match.')
        analysis = evidence.get('analysis') or {}; geometry = analysis.get('geometry') or {}
        fit = geometry.get('fit_detection_indices'); controls = geometry.get('control_detection_indices')
        stars = analysis.get('stars') or []
        points = [[r['x'], r['y']] for r in stars]
        maths._indices(fit, controls, len(points))
        roles = dict(training_indices=fit, control_indices=controls, reference_points=points,
            evidence_sha256=plan['s2a_evidence']['sha256'])
    return watched, roles


def _preflight(frames, input_kind, base):
    """FR : Contrôler les huit empreintes/en-têtes avant le premier décodage.
    EN: Check all eight hashes and headers before the first pixel decode.
    """
    descriptors = []
    for frame, path in frames:
        if S1._digest(S1._safe(path, base, regular=True)) != frame['sha256']:
            raise ValueError('Empreinte FITS différente. / FITS hash differs at epoch '+str(frame['epoch']))
        descriptor = _read_header(path)
        if descriptor['synthetic'] != (input_kind == 'synthetic'):
            raise ValueError('Type fictif/réel incohérent. / Synthetic/real declaration disagrees with GARSYNTH.')
        if descriptor['metadata'].get('DATE-OBS') != frame['declared_time']:
            raise ValueError('DATE-OBS différente du plan. / DATE-OBS differs from the plan.')
        descriptors.append(descriptor)
    first = descriptors[0]
    for descriptor in descriptors[1:]:
        if descriptor['dimensions'] != first['dimensions'] or any(
                descriptor['metadata'].get(k) != first['metadata'].get(k) for k in S1.CONFIG_KEYS):
            raise ValueError('Configurations de pose incompatibles. / Frame configurations are incompatible.')
    return descriptors


def _integrity(watched, base):
    """FR : Relire les seuls octets autorisés. EN: Recheck authorised bytes only."""
    rows = {}
    for path, expected, label in watched:
        try:
            rows[label] = 'unchanged' if S1._digest(S1._safe(path, base, regular=True)) == expected else 'changed'
        except (OSError, ValueError):
            rows[label] = 'unreadable'
    return rows


def _view(image, points, *, choices=None, profile=None, title=''):
    """FR : Affichage seulement, contraste par pose sans changer les mesures.
    EN: Display only; per-frame contrast never changes measurements or FITS pixels.
    """
    finite = image[np.isfinite(image)]
    low, high = np.quantile(finite, [.005, .998]) if finite.size else (0., 1.)
    if high <= low:
        high = low+1
    display = np.clip((np.nan_to_num(image, nan=low)-low)/(high-low), 0, 1)
    gray = Image.fromarray(np.asarray(display*255, dtype=np.uint8)).convert('RGB')
    width = min(600, gray.width); height = max(1, round(gray.height*width/gray.width))
    gray = gray.resize((width, height))
    canvas = Image.new('RGB', (width, height+36), 'black'); canvas.paste(gray, (0, 36))
    draw = ImageDraw.Draw(canvas); draw.text((5, 5), title, fill='white')
    scale = width/image.shape[1]
    labels = {}
    if choices:
        labels.update({i:'F'+str(n+1) for n, i in enumerate(choices['training_indices'])})
        labels.update({i:'C'+str(n+1) for n, i in enumerate(choices['control_indices'])})
    for index, (x, y) in enumerate(points):
        x, y = x*scale, y*scale+36
        label = labels.get(index, 'D'+str(index)); color = '#8dff56' if label.startswith('F') else '#56efff' if label.startswith('C') else '#ffe667'
        draw.line((x-3, y, x+3, y), fill=color); draw.line((x, y-3, x, y+3), fill=color)
        draw.text((x+4, y+3), label, fill=color)
    if choices:
        region = choices['region']; x, y = region['x']*scale, region['y']*scale+36
        radius = region['search_radius_pixels']*scale
        draw.ellipse((x-radius, y-radius, x+radius, y+radius), outline='#ff7070', width=1)
    if profile and profile.get('centre_native_pixels'):
        x, y = np.asarray(profile['centre_native_pixels'])*scale; y += 36
        draw.ellipse((x-4, y-4, x+4, y+4), outline='white', width=2); draw.text((x+6, y-10), 'P', fill='white')
        if profile.get('seed_native_pixels'):
            x, y = np.asarray(profile['seed_native_pixels'])*scale; y += 36
            draw.text((x+5, y+5), 'S', fill='#ff9999')
    return canvas


def _media(views, output):
    """FR : Garder huit places ; l'animation ne valide aucun mouvement.
    EN: Retain eight slots; an animation never validates motion.
    """
    available = [v for v in views if v is not None]
    if not available:
        return []
    tile_width = 300; tile_height = max(round(v.height*tile_width/v.width) for v in available)
    sheet = Image.new('RGB', (4*tile_width, 2*tile_height), '#20242b')
    animation = []
    for i, view in enumerate(views):
        if view is None:
            tile = Image.new('RGB', (tile_width, tile_height), '#20242b')
            ImageDraw.Draw(tile).text((8, 8), f'Epoch {i}: unavailable / indisponible', fill='white')
        else:
            tile = view.resize((tile_width, round(view.height*tile_width/view.width)))
        sheet.paste(tile, ((i%4)*tile_width, (i//4)*tile_height))
        animation.append(tile.convert('P', palette=Image.Palette.ADAPTIVE))
    sheet.save(output/'contact-sheet.png')
    animation[0].save(output/'comparison.gif', save_all=True, append_images=animation[1:], duration=600, loop=0)
    return ['contact-sheet.png', 'comparison.gif']


def _csv(path, rows, fields):
    """FR : CSV UTF-8, listes explicites. EN: UTF-8 CSV with explicit list values."""
    with path.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore'); writer.writeheader()
        for row in rows:
            writer.writerow({k:json.dumps(v, ensure_ascii=False, allow_nan=False) if isinstance(v, (list, dict)) else v for k, v in row.items()})


def prepare_session(plan_path, output, *, base=None):
    """FR : Cataloguer huit copies sans centre de profil ni recalage.
    EN: Catalogue eight copies without profile centroids or registration fits.
    Expected detection refusals remain complete diagnostics with empty catalogues.
    """
    base = Path.cwd() if base is None else Path(base).absolute()
    plan_path = S1._safe(plan_path, base, regular=True); output = S1._safe(output, base)
    if output.exists():
        raise ValueError('Sortie existante. / Output already exists.')
    plan, plan_sha = _read_json(plan_path, 1024**2)
    if (not isinstance(plan, dict) or set(plan)-{'guided_preparation_plan_schema_version', 'input_kind', 'frames', 's1_evidence', 's2a_evidence'}
            or plan.get('guided_preparation_plan_schema_version') != '1.0'
            or plan.get('input_kind') not in ('synthetic', 'private_local_copy')):
        raise ValueError('Plan de préparation 1.0 requis. / Preparation plan 1.0 required.')
    frames = _frame_rows(plan.get('frames'), base)
    watched, roles = _check_private_evidence(plan, frames, base)
    descriptors = _preflight(frames, plan['input_kind'], base)
    watched = [(plan_path, plan_sha, 'preparation_plan'), *watched,
               *((path, frame['sha256'], 'frame_'+str(frame['epoch'])) for frame, path in frames)]
    report = dict(guided_preparation_schema_version='1.0', record_kind='guided_profile_preparation',
        status='partial', preparation_complete=False, input_kind=plan['input_kind'],
        source_profile=source_profile(), parameters=dict(maths.PARAMETERS), reference_roles=roles,
        frames=[], media=[], errors=[], plan_sha256=plan_sha, integrity={},
        profile_fit_run=False, stellar_registration_run=False, **_flags())
    report['preparation_plan'] = dict(path=plan_path.relative_to(base).as_posix(), sha256=plan_sha)
    report['evidence_references'] = {key:plan[key] for key in ('s1_evidence', 's2a_evidence') if key in plan}
    output.mkdir(parents=True, exist_ok=False)
    views = [None]*8; points_rows = []
    for epoch, ((frame, path), descriptor) in enumerate(zip(frames, descriptors)):
        row = dict(frame, pixels_decoded=False, detection_status='unavailable', points=[], detection=None, error=None, warnings=[])
        report['frames'].append(row)
        try:
            _resource_check(resource_snapshot(base), estimate_loading(descriptor['dimensions']))
            if S1._digest(S1._safe(path, base, regular=True)) != frame['sha256']:
                raise ValueError('Copie changée après prélecture. / Copy changed after preflight.')
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                image, current = _read_image(path)
                row['pixels_decoded'] = True
                if current != descriptor:
                    raise ValueError('En-tête changé. / Header changed after preflight.')
                try:
                    points, detection = detect(image)
                    row.update(points=points.tolist(), detection=detection, detection_status='detected')
                except ValueError as exc:
                    row.update(detection_status='refused', detection_refusal=str(exc))
                if epoch == 0 and roles is not None:
                    if not np.array_equal(np.asarray(row['points']), np.asarray(roles['reference_points'])):
                        raise ValueError('Catalogue de référence S2A non reproduit. / S2A reference catalogue was not reproduced.')
                view = _view(image, row['points'], title=f'Epoch {epoch} | D: detector / detecteur | native')
                view.save(output/f'frame-{epoch:02d}.png'); views[epoch] = view
                image = None
            row['warnings'] = [str(w.message) for w in caught]
            _resource_check(resource_snapshot(base), estimate_loading(descriptor['dimensions']))
            for i, (x, y) in enumerate(row['points']):
                points_rows.append(dict(epoch=epoch, detection_index=i, x=x, y=y))
        except (OSError, ValueError, RuntimeError, TypeError, IndexError) as exc:
            row['error'] = str(exc); report['errors'].append('epoch_'+str(epoch)+': '+str(exc))
        finally:
            image = None
    try:
        report['media'] = _media(views, output)
        _csv(output/'points.csv', points_rows, ['epoch', 'detection_index', 'x', 'y'])
    except (OSError, ValueError) as exc:
        report['errors'].append('output_write_error: '+str(exc))
    report['integrity'] = _integrity(watched, base)
    report['all_inputs_unchanged'] = all(v == 'unchanged' for v in report['integrity'].values())
    report['preparation_complete'] = bool(all(r['pixels_decoded'] and r['error'] is None for r in report['frames'])
        and not report['errors'] and report['all_inputs_unchanged'])
    report['status'] = 'complete' if report['preparation_complete'] else 'partial'
    # FR : Les médias restent des preuves, pas des mesures utilisables, si une
    # entrée a changé. EN: Retained media are evidence, not interpretable results,
    # when any input changed; this applies to every generated product.
    report['all_generated_products_invalidated'] = not report['all_inputs_unchanged']
    report['product_interpretation_warning'] = ('Intégrité refusée : ne pas interpréter les CSV, images ou GIF. / '
        'Input integrity failed: do not interpret any CSV, image or GIF.') if not report['all_inputs_unchanged'] else None
    _save(output/'preparation.json', report)
    return S1._strict(report)


def _prepared(value):
    """FR : Exiger une préparation complète, sans déduire une qualité scientifique.
    EN: Require complete preparation without inferring scientific quality.
    """
    if (not isinstance(value, dict) or value.get('guided_preparation_schema_version') != '1.0'
            or value.get('record_kind') != 'guided_profile_preparation'
            or value.get('input_kind') not in ('synthetic', 'private_local_copy')
            or value.get('preparation_complete') is not True or value.get('all_inputs_unchanged') is not True):
        raise ValueError('Préparation complète et intacte requise. / Complete unchanged preparation required.')
    if not isinstance(value.get('frames'), list) or len(value['frames']) != 8:
        raise ValueError('Huit catalogues préparés requis. / Eight prepared catalogues required.')
    return value


def _choices(value, prepared):
    """FR : Vérifier tous les rôles avant modèle et avant pixels.
    EN: Validate every role before any model and before pixels. No implicit skip
    exists: a frame with too few points cannot supply a valid measurement plan.
    """
    if not isinstance(value, list) or len(value) != 8:
        raise ValueError('Huit choix guidés requis. / Eight guided choices required.')
    choices = []
    for epoch, item in enumerate(value):
        if (not isinstance(item, dict) or set(item) != {'epoch', 'training_indices', 'control_indices', 'region'}
                or type(item.get('epoch')) is not int or item['epoch'] != epoch):
            raise ValueError('Choix guidé invalide. / Invalid guided choice at epoch '+str(epoch))
        points = maths._points(prepared['frames'][epoch]['points'])
        try:
            maths._indices(item['training_indices'], item['control_indices'], len(points))
            region = maths.validate_region(item['region'])
        except ValueError as exc:
            raise ValueError('epoch_'+str(epoch)+': '+str(exc)) from exc
        choices.append(dict(item, region=region))
    roles = prepared.get('reference_roles')
    if prepared['input_kind'] == 'private_local_copy':
        if roles is None or any(choices[0][key] != roles[key] for key in ('training_indices', 'control_indices')):
            raise ValueError('Rôles S2A de référence différents. / Reference roles differ from S2A.')
    return choices


def _guidance_document(value):
    """FR : Accepter seulement des graines fictives, pas un fichier de réponses.
    EN: Accept synthetic guide seeds only, never a truth/answer file.
    """
    if (not isinstance(value, dict) or set(value) != {'guided_demo_guidance_schema_version', 'input_kind', 'coordinate_unit', 'frames'}
            or value.get('guided_demo_guidance_schema_version') != '1.0' or value.get('input_kind') != 'synthetic'
            or value.get('coordinate_unit') != 'native_zero_based_pixels'
            or not isinstance(value.get('frames'), list) or len(value['frames']) != 8):
        raise ValueError('Guide fictif 1.0 en pixels natifs requis. / Synthetic guide 1.0 in native pixels required.')
    for epoch, row in enumerate(value['frames']):
        if (not isinstance(row, dict) or set(row) != {'epoch', 'training_seeds', 'control_seeds', 'region'}
                or type(row.get('epoch')) is not int or row['epoch'] != epoch):
            raise ValueError('Époque de guide invalide. / Invalid guide epoch.')
        for key, n in [('training_seeds', 3), ('control_seeds', 2)]:
            seeds = np.asarray(row[key])
            if (seeds.shape != (n, 2) or seeds.dtype.kind not in 'ifu' or not np.isfinite(seeds).all()
                    or np.any(seeds < 0)):
                raise ValueError('Graines finies requises. / Finite guide seeds required.')
        maths.validate_region(row['region'])
    return value


def make_measurement_plan(preparation_path, guidance_path, output, *, base=None):
    """FR : Aide fictive uniquement ; une correspondance unique à 20 pixels.
    EN: Synthetic helper only; require exactly one catalogue point within 20 pixels.
    No R/T, residual, fitted profile, response file or private input is consulted.
    """
    base = Path.cwd() if base is None else Path(base).absolute()
    preparation_path = S1._safe(preparation_path, base, regular=True)
    guidance_path = S1._safe(guidance_path, base, regular=True); output = S1._safe(output, base)
    if output.exists() or output.suffix.lower() != '.json':
        raise ValueError('Nouveau fichier JSON requis. / A new JSON file is required.')
    prepared, prep_sha = _read_json(preparation_path); _prepared(prepared)
    if prepared['input_kind'] != 'synthetic':
        raise ValueError('Aide réservée au fictif. / Helper is restricted to synthetic data.')
    guide, guide_sha = _read_json(guidance_path); _guidance_document(guide)
    choices = _associate_guidance(prepared, guide)
    plan = dict(guided_measurement_plan_schema_version='1.0', input_kind='synthetic',
        preparation=dict(path=preparation_path.relative_to(base).as_posix(), sha256=prep_sha), choices=choices,
        selection_provenance=dict(kind='synthetic_guidance', guidance=dict(path=guidance_path.relative_to(base).as_posix(), sha256=guide_sha),
            association_radius_pixels=20, models_used=False))
    _choices(choices, prepared)
    if S1._digest(preparation_path) != prep_sha or S1._digest(guidance_path) != guide_sha:
        raise ValueError('Entrée changée pendant la sélection. / Input changed during selection.')
    output.parent.mkdir(parents=True, exist_ok=True); _save(output, plan)
    return plan


def _associate_guidance(prepared, guide):
    """FR : Résoudre seulement les graines déclarées, sans calcul de modèle.
    EN: Resolve declared seeds only, without fitting or ranking a model.
    """
    choices = []
    for epoch, item in enumerate(guide['frames']):
        if prepared['frames'][epoch].get('epoch') != epoch:
            raise ValueError('Époques de préparation incohérentes. / Prepared epochs disagree.')
        points = maths._points(prepared['frames'][epoch]['points']); identifiers = []
        for seed in [*item['training_seeds'], *item['control_seeds']]:
            found = np.flatnonzero(np.linalg.norm(points-np.asarray(seed), axis=1) <= 20)
            if len(found) != 1:
                raise ValueError('Correspondance absente ou ambiguë à 20 pixels. / Missing or ambiguous match within 20 pixels at epoch '+str(epoch))
            identifiers.append(int(found[0]))
        if len(set(identifiers)) != 5:
            raise ValueError('Étoile réutilisée dans les rôles. / A star is reused across roles.')
        choices.append(dict(epoch=epoch, training_indices=identifiers[:3], control_indices=identifiers[3:], region=item['region']))
    return choices


def _measurement_plan(plan, base):
    """FR : Plan strict, préparation scellée et provenance facultative fictive.
    EN: Strict plan, sealed preparation and optional synthetic-only guide provenance.
    """
    if (not isinstance(plan, dict) or set(plan)-{'guided_measurement_plan_schema_version', 'input_kind', 'preparation', 'choices', 'selection_provenance'}
            or plan.get('guided_measurement_plan_schema_version') != '1.0'
            or plan.get('input_kind') not in ('synthetic', 'private_local_copy')):
        raise ValueError('Plan de mesure 1.0 requis. / Measurement plan 1.0 required.')
    prepared, path, digest = _pin(plan.get('preparation'), base); _prepared(prepared)
    if prepared['input_kind'] != plan['input_kind']:
        raise ValueError('Type de préparation différent. / Preparation input kind differs.')
    watched = [(path, digest, 'preparation')]
    if 'selection_provenance' in plan:
        origin = plan['selection_provenance']
        if (plan['input_kind'] != 'synthetic' or not isinstance(origin, dict)
                or set(origin) != {'kind', 'guidance', 'association_radius_pixels', 'models_used'}
                or origin.get('kind') != 'synthetic_guidance' or origin.get('association_radius_pixels') != 20
                or origin.get('models_used') is not False):
            raise ValueError('Provenance de guide invalide. / Invalid guide provenance.')
        guide, guide_path, guide_sha = _pin(origin['guidance'], base); _guidance_document(guide)
        if _associate_guidance(prepared, guide) != plan.get('choices'):
            raise ValueError('Choix différents du guide scellé. / Choices differ from the sealed guidance.')
        watched.append((guide_path, guide_sha, 'guidance'))
    return prepared, _choices(plan.get('choices'), prepared), watched


def _recheck_preparation(prepared, frames, base):
    """FR : Relier à nouveau plan, preuves et code avant la seconde lecture.
    EN: Rebind original plan, evidence and actually executed sources before the
    second reading. Earlier S1/S2A evidence keeps its historical version number.
    """
    original, path, digest = _pin(prepared.get('preparation_plan'), base)
    if (not isinstance(original, dict) or original.get('guided_preparation_plan_schema_version') != '1.0'
            or original.get('input_kind') != prepared['input_kind']):
        raise ValueError('Plan initial incohérent. / Original preparation plan disagrees.')
    original_frames = _frame_rows(original.get('frames'), base)
    if [r for r, _ in original_frames] != [r for r, _ in frames]:
        raise ValueError('Époques préparées différentes du plan. / Prepared epochs differ from the original plan.')
    references = {k:original[k] for k in ('s1_evidence', 's2a_evidence') if k in original}
    if prepared.get('evidence_references') != references:
        raise ValueError('Liens de preuves changés. / Evidence references changed.')
    watched, roles = _check_private_evidence(original, frames, base)
    if prepared.get('reference_roles') != roles:
        raise ValueError('Rôles de référence changés. / Reference roles changed.')
    if prepared.get('source_profile') != source_profile():
        raise ValueError('Sources ou bibliothèques changées entre phases. / Sources or libraries changed between phases.')
    return [(path, digest, 'original_preparation_plan'), *watched]


def _plot_displacements(summary, output):
    """FR : Schéma en pixels, non une carte céleste. EN: Pixel diagram, not a sky map."""
    canvas = Image.new('RGB', (800, 620), 'white'); draw = ImageDraw.Draw(canvas)
    draw.text((20, 15), 'Profil relatif / Relative profile | pixels | not a physical nucleus', fill='black')
    available = [r for r in summary['per_epoch'] if r['relative_xy_pixels'] is not None]
    if not available:
        draw.text((25, 80), 'No admissible relative centres / Aucun centre relatif admissible', fill='black')
    else:
        points = np.asarray([r['relative_xy_pixels'] for r in available]); low = points.min(axis=0)-1; high = points.max(axis=0)+1
        for row, point in zip(available, points):
            xy = (point-low)/(high-low)*[650, 450]+[75, 80]
            x, y = xy; draw.ellipse((x-4, y-4, x+4, y+4), fill='#144f85')
            draw.text((x+6, y+4), 'E'+str(row['epoch']), fill='black')
        draw.rectangle((75, 80, 725, 530), outline='black')
        draw.text((75, 550), 'dx: '+str(np.round([low[0], high[0]], 3).tolist())+' pixels', fill='black')
        draw.text((75, 570), 'dy: '+str(np.round([low[1], high[1]], 3).tolist())+' pixels; image y increases downward', fill='black')
    canvas.save(output/'displacement.png')


def _measurement_summary(report):
    """FR : Propager seulement les époques admises et l'intégrité contrôlée.
    EN: Propagate only admissible epochs and checked input integrity. Retain raw
    fit diagnostics even when a later failure suppresses offsets and the trend.
    """
    rows = []
    for row in report['frames']:
        registration = dict(row['registration'] or {})
        if row['error'] is not None or not report['all_inputs_unchanged']:
            registration['accepted'] = False
        rows.append(dict(epoch=row['epoch'], declared_time=row['declared_time'],
            profile=row['profile'], registration=registration))
    return maths.summarise_displacements(rows)


def measure_session(plan_path, output, *, base=None):
    """FR : Relire huit copies, appliquer les choix figés et conserver les refus.
    EN: Reread eight copies, apply frozen choices and retain all refusals. Expected
    fit/control refusals complete the diagnostic; decode/write/integrity failures
    remain partial and cannot authorise displacement or a trend.
    """
    base = Path.cwd() if base is None else Path(base).absolute()
    plan_path = S1._safe(plan_path, base, regular=True); output = S1._safe(output, base)
    if output.exists():
        raise ValueError('Sortie existante. / Output already exists.')
    plan, plan_sha = _read_json(plan_path, 1024**2)
    prepared, choices, watched = _measurement_plan(plan, base)
    frame_keys = {'epoch', 'record_id', 'local_copy', 'sha256', 'declared_time'}
    frames = _frame_rows([{k:r[k] for k in frame_keys} for r in prepared['frames']], base)
    watched.extend(_recheck_preparation(prepared, frames, base))
    descriptors = _preflight(frames, plan['input_kind'], base)
    watched = [(plan_path, plan_sha, 'measurement_plan'), *watched,
               *((p, f['sha256'], 'frame_'+str(f['epoch'])) for f, p in frames)]
    report = dict(guided_measurement_schema_version='1.0', record_kind='guided_profile_measurement',
        input_kind=plan['input_kind'], status='partial', measurement_complete=False,
        source_profile=source_profile(), parameters=dict(maths.PARAMETERS), frames=[], summary=None,
        errors=[], warnings=[], media=[], integrity={}, plan_sha256=plan_sha,
        relative_profile_displacement_available=False, reference_choices=choices[0],
        reference_covariance_shared_between_offsets=True, error_budget_complete=False, **_flags())
    reference_points = prepared['frames'][0]['points']; reference_choice = choices[0]
    output.mkdir(parents=True, exist_ok=False); views = [None]*8
    profile_rows, star_rows = [], []
    for epoch, ((frame, path), descriptor, choice) in enumerate(zip(frames, descriptors, choices)):
        row = dict(frame, choices=choice, pixels_decoded=False, profile=None, registration=None, error=None, warnings=[])
        report['frames'].append(row)
        try:
            _resource_check(resource_snapshot(base), estimate_loading(descriptor['dimensions']))
            if S1._digest(S1._safe(path, base, regular=True)) != frame['sha256']:
                raise ValueError('Copie changée après prélecture. / Copy changed after preflight.')
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always')
                image, current = _read_image(path); row['pixels_decoded'] = True
                if current != descriptor:
                    raise ValueError('En-tête changé. / Header changed after preflight.')
                if choice['region']['x'] >= image.shape[1] or choice['region']['y'] >= image.shape[0]:
                    raise ValueError('Région hors image. / Region outside image.')
                row['profile'] = maths.fit_profile(image, choice['region'])
                points = prepared['frames'][epoch]['points']
                row['registration'] = maths.fit_guided_registration(points, reference_points,
                    choice['training_indices'], reference_choice['training_indices'],
                    choice['control_indices'], reference_choice['control_indices'],
                    shape=image.shape, centre=row['profile']['centre_native_pixels'])
                row['registration']['reference_identity'] = epoch == 0
                view = _view(image, points, choices=choice, profile=row['profile'],
                    title=f'Epoch {epoch} | F: fit C: control P: profile | '+row['profile']['status'])
                view.save(output/f'frame-{epoch:02d}.png'); views[epoch] = view; image = None
            row['warnings'] = [str(w.message) for w in caught]
            _resource_check(resource_snapshot(base), estimate_loading(descriptor['dimensions']))
        except (OSError, ValueError, RuntimeError, TypeError, IndexError, KeyError, np.linalg.LinAlgError) as exc:
            row['error'] = str(exc); report['errors'].append('epoch_'+str(epoch)+': '+str(exc))
        finally:
            image = None
        for index, case in enumerate((row['profile'] or {}).get('cases', [])):
            profile_rows.append(dict(epoch=epoch, case=index, **case))
        for control in (row['registration'] or {}).get('controls', []):
            star_rows.append(dict(epoch=epoch, role='control', **control))
    report['integrity'] = _integrity(watched, base)
    report['all_inputs_unchanged'] = all(v == 'unchanged' for v in report['integrity'].values())
    # FR : Ne pas propager une mesure calculée avant une erreur d'intégrité.
    # EN: Never propagate a fit after an integrity or frame-processing failure.
    report['summary'] = _measurement_summary(report)
    report['relative_profile_displacement_available'] = report['summary']['relative_profile_displacement_available']
    displacement_fields = ['epoch', 'declared_seconds_from_reference',
        'status', 'relative_xy_pixels', 'mapped_profile_centre_pixels', 'formal_displacement_covariance_pixels2', 'extrapolated', 'refusal_reasons']
    try:
        report['media'] = _media(views, output)
        _plot_displacements(report['summary'], output); report['media'].append('displacement.png')
        _csv(output/'profiles.csv', profile_rows, ['epoch', 'case', 'radius_native_pixels', 'block_origin_yx',
            'background_mode', 'status', 'centre_native_pixels', 'formal_centre_covariance_pixels2',
            'amplitude_adu', 'sigma_native_pixels', 'reduced_quadratic_residual', 'refusal_reasons'])
        _csv(output/'stars.csv', star_rows, ['epoch', 'role', 'detection_index', 'reference_index', 'residual_xy_pixels', 'residual_pixels', 'passed'])
        _csv(output/'displacements.csv', report['summary']['per_epoch'], displacement_fields)
    except (OSError, ValueError, TypeError) as exc:
        report['errors'].append('output_write_error: '+str(exc))
    # FR : Une entrée modifiée pendant l'écriture des médias/CSV invalide aussi
    # le résumé final. Garder les produits antérieurs sous un nom explicite.
    # EN: A change during media/CSV writing also invalidates the final summary.
    # Preserve prior generated products with explicit failure names, not silence.
    final_integrity = _integrity(watched, base)
    prior_unchanged = report['all_inputs_unchanged']
    report['integrity'] = {key:(final_integrity[key] if final_integrity[key] != 'unchanged' else previous)
        for key, previous in report['integrity'].items()}
    report['all_inputs_unchanged'] = all(v == 'unchanged' for v in report['integrity'].values())
    if not report['all_inputs_unchanged']:
        report['errors'].append('input_integrity_failed')
        report['summary'] = _measurement_summary(report)
        report['relative_profile_displacement_available'] = False
        if prior_unchanged:
            try:
                for name in ('displacements.csv', 'displacement.png'):
                    path = S1._safe(output/name, base)
                    if path.exists():
                        S1._safe(path, base, regular=True)
                        previous = S1._safe(output/(path.stem+'.before-integrity-failure'+path.suffix), base)
                        if previous.exists():
                            raise ValueError('Produit d’invalidation déjà présent. / Invalidation product already exists.')
                        path.rename(previous)
                _csv(output/'displacements.csv', report['summary']['per_epoch'], displacement_fields)
                _plot_displacements(report['summary'], output)
            except (OSError, ValueError, TypeError) as exc:
                report['errors'].append('invalidation_output_error: '+str(exc))
    report['measurement_complete'] = bool(not report['errors'] and report['all_inputs_unchanged']
        and all(r['pixels_decoded'] and r['error'] is None for r in report['frames']))
    report['status'] = 'complete' if report['measurement_complete'] else 'partial'
    # FR : Invalider tous les produits, même ceux conservés avant le dernier
    # contrôle. EN: Invalidate every product, including evidence retained from
    # before the last input check; never interpret a preserved GIF as a result.
    report['all_generated_products_invalidated'] = not report['all_inputs_unchanged']
    report['product_interpretation_warning'] = ('Intégrité refusée : ne pas interpréter les CSV, images ou GIF. / '
        'Input integrity failed: do not interpret any CSV, image or GIF.') if not report['all_inputs_unchanged'] else None
    _save(output/'measurement.json', report)
    return S1._strict(report)


def make_demo(output, *, base=None):
    """FR : Huit images inventées et guidage préalable, réponses séparées.
    EN: Generate eight invented images and prior stellar guidance, with answers
    separate. Fitting code never reads truth.json; this is a development example.
    """
    base = Path.cwd() if base is None else Path(base).absolute(); output = S1._safe(output, base)
    if output.exists():
        raise ValueError('Démo existante. / Demo output already exists.')
    _resource_check(resource_snapshot(base), estimate_loading([512, 512]))
    output.mkdir(parents=True, exist_ok=False); (output/'copies').mkdir()
    points = np.array([[55., 68.], [432., 71.], [459., 432.], [65., 419.],
                       [256., 50.], [470., 250.], [250., 466.], [42., 257.]])
    amplitudes = np.array([12000., 11000., 10000., 9000., 8000., 7000., 6000., 5000.])
    training, controls = [0, 1, 6], [2, 3]
    yy, xx = np.indices((512, 512), dtype=float)
    bayer = np.array([[1.12, .88], [.91, 1.06]])
    response = bayer[np.indices((512, 512))[0]%2, np.indices((512, 512))[1]%2]
    frames, guidance, truth = [], [], []
    for epoch in range(8):
        fraction = epoch/7; angle = np.deg2rad(.2*fraction)
        rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        centre = np.array([256., 256.]); translation = centre-rotation@centre+fraction*np.array([2., -1.])
        current = (points-translation)@rotation
        target_reference = np.array([256.2, 255.8])+fraction*np.array([4., -2.])
        target = (target_reference-translation)@rotation
        light = np.zeros((512, 512), dtype=float)
        for p, amplitude in zip(current, amplitudes):
            light += amplitude*np.exp(-((xx-p[0])**2+(yy-p[1])**2)/(2*1.8**2))
        dx, dy = (xx-target[0])/7, (yy-target[1])/9
        light += 90000*np.exp(-.5*(dx*dx-2*.15*dx*dy+dy*dy)/(1-.15**2))
        rng = np.random.default_rng(2026121301+epoch)
        image = np.clip(1000+.05*xx-.03*yy+response*light+rng.normal(0, 8, xx.shape), 0, 65535).round().astype(np.uint16)
        declared_time = (datetime(2025, 1, 1)+timedelta(seconds=60*epoch)).isoformat()
        path = output/'copies'/f'frame-{epoch:02d}.fit'; hdu = fits.PrimaryHDU(image)
        for key, value in dict(OBJECT='Synthetic guided profile', INSTRUME='Fictional instrument',
                FILTER='SIMULATED', BAYERPAT='RGGB', EXPTIME=10., GAIN=80, GARSYNTH=True,
                IMAGETYP='Light', **{'DATE-OBS':declared_time}).items():
            hdu.header[key] = value
        hdu.writeto(path, overwrite=False)
        frames.append(dict(epoch=epoch, record_id=epoch, local_copy=path.relative_to(base).as_posix(), sha256=S1._digest(path), declared_time=declared_time))
        approximate = (np.round(current/5)*5).tolist()
        guidance.append(dict(epoch=epoch, training_seeds=[approximate[i] for i in training],
            control_seeds=[approximate[i] for i in controls], region=dict(x=256., y=256., search_radius_pixels=160)))
        truth.append(dict(epoch=epoch, target_native_pixels=target.tolist(), target_reference_pixels=target_reference.tolist(),
            rotation_matrix=rotation.tolist(), translation_pixels=translation.tolist()))
    plan = dict(guided_preparation_plan_schema_version='1.0', input_kind='synthetic', frames=frames)
    guide = dict(guided_demo_guidance_schema_version='1.0', input_kind='synthetic', coordinate_unit='native_zero_based_pixels', frames=guidance)
    _save(output/'prepare-plan.json', plan); _save(output/'demo-guidance.json', guide)
    _save(output/'truth.json', dict(input_kind='synthetic', record_kind='answers_not_estimator_input', frames=truth,
        reference_displacement_pixels=[4., -2.], slope_pixels_per_declared_second=[4/420, -2/420]))
    return dict(input_kind='synthetic', frames=8, prepare_plan=str(output/'prepare-plan.json'), guidance=str(output/'demo-guidance.json'), truth_read_by_estimator=False)


def main(argv=None):
    """FR : Codes 0 achevé, 2 partiel, 1 refus global ; aide sans analyse.
    EN: Return 0 complete, 2 partial, 1 global refusal; help never analyses data.
    """
    parser = argparse.ArgumentParser(description='Profils guidés sur copies locales. / Guided profiles on local copies.')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--make-demo', help='Créer huit images fictives. / Create eight invented images.')
    mode.add_argument('--prepare', help='Plan de préparation JSON. / JSON preparation plan.')
    mode.add_argument('--measure', help='Plan de mesure JSON scellé. / Sealed JSON measurement plan.')
    mode.add_argument('--make-measurement-plan', help='Préparation fictive pour aide au choix. / Synthetic preparation for guided choices.')
    parser.add_argument('--guidance', help='Graines fictives, jamais réponses. / Synthetic seeds, never answers.')
    parser.add_argument('--output', help='Destination locale neuve. / New local destination.')
    args = parser.parse_args(argv)
    try:
        if args.make_demo:
            if args.output or args.guidance:
                raise ValueError('--make-demo accepte seulement sa destination. / --make-demo accepts only its destination.')
            make_demo(args.make_demo); return 0
        if not args.output:
            raise ValueError('--output est requis. / --output is required.')
        if args.make_measurement_plan:
            if not args.guidance:
                raise ValueError('--guidance est requis. / --guidance is required.')
            make_measurement_plan(args.make_measurement_plan, args.guidance, args.output); return 0
        if args.guidance:
            raise ValueError('--guidance est réservé à l’aide fictive. / --guidance is only for the synthetic helper.')
        report = prepare_session(args.prepare, args.output) if args.prepare else measure_session(args.measure, args.output)
        print('Diagnostic achevé / Diagnostic complete.' if report['status'] == 'complete' else 'Diagnostic partiel : lire le rapport. / Partial diagnostic: read the report.')
        return 0 if report['status'] == 'complete' else 2
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        print('Entrée refusée / Input refused: '+str(exc), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
