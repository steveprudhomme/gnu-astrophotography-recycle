# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Raccord FITS natif pour huit poses et cinq guides fixés avant mesure.
EN: Native FITS bridge for eight frames and five guides fixed before measurement.

Reuse the pinned S1 reader and D7/D8 engines without changing their thresholds.
This limited trial establishes neither stellar identity, time qualification,
instrument precision nor motion. Real products remain under ignored local/.
"""
import argparse
import copy
from functools import lru_cache
import hashlib
import importlib.metadata
import importlib.util
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import stat
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_BASE = Path(os.environ.get('GAR_BENCHMARK_BASE', str(
    next((p.parent for p in ROOT.parents if p.name == 'local'), ROOT)))).absolute()
READER_PIN = '78516c1de7325296a8f9ae3e5a8d82d3b77ec76c60e9dc379a69417606e388bf'
LABELS = ['F1', 'F2', 'F3', 'C1', 'C2']
TRAINING, CONTROLS = LABELS[:3], LABELS[3:]
GROUP_IDS = ['parity_00', 'parity_01', 'parity_10', 'parity_11']
ALIASES = dict(F1='U3', F2='F2', F3='C2', C1='U1', C2='C1')
TIME_LIMIT_SECONDS = 600
SHA256 = re.compile(r'[0-9a-f]{64}\Z')
PLAN_KEYS = {'schema', 'input_kind', 'reference_epoch', 'training_labels',
             'control_labels', 'alias_map', 'execution_scope', 'execution_authorized',
             'frames', 'reader_report', 'qualification'}
FRAME_KEYS = {'epoch', 'record_id', 'local_copy', 'sha256', 'declared_time',
              'shape_native', 'guides'}


def _sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024**2), b''):
            digest.update(block)
    return digest.hexdigest()


def _module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@lru_cache(maxsize=1)
def _d9():
    # FR : Aucun appel au générateur ou aux réponses réservées.
    # EN: Import helpers only; never call the reserved renderer or answer reader.
    return _module('_gar_fits_pipeline', 'examples/validate_stellar_parity_pipeline.py')


@lru_cache(maxsize=1)
def _reader():
    if _sha(ROOT / 'examples/inspect_natural_session.py') != READER_PIN:
        raise ValueError('Lecteur S1 modifié. / Pinned S1 reader changed.')
    return _module('_gar_fits_native_reader', 'examples/inspect_natural_session.py')


def _engines():
    return _d9()._engines()


def _profile():
    """FR : Empreintes de code, sans pixels ni import du calculateur D7.
    EN: Hash source/dependency code without decoding pixels or importing D7.
    The receipt belongs to this driver as well as the unchanged pipeline.
    """
    reader_sha = _sha(ROOT / 'examples/inspect_natural_session.py')
    if reader_sha != READER_PIN:
        raise ValueError('Lecteur figé différent. / Frozen reader differs.')
    dependencies = {name: _sha(ROOT / name) for name in (
        'src/gar/__init__.py', 'src/gar/astrometry.py', 'src/gar/contracts.py',
        'src/gar/archive_processing.py', 'src/gar/registration.py')}
    distribution = importlib.metadata.distribution('Pillow')
    digest, count = hashlib.sha256(), 0
    for entry in sorted(distribution.files or (), key=str):
        if Path(entry).suffix.lower() in ('.py', '.pyd', '.so', '.dll'):
            digest.update(str(entry).encode('utf-8') + b'\0')
            digest.update(_sha(distribution.locate_file(entry)).encode('ascii') + b'\n')
            count += 1
    if not count:
        raise ValueError('Code Pillow absent. / Pillow code is missing.')
    dependencies['Pillow'] = dict(version=distribution.version, code_files=count,
                                  code_sha256=digest.hexdigest())
    return dict(pipeline_profile=_d9()._profile(), reader_sha256=reader_sha,
                driver_sha256=_sha(Path(__file__)), s1_dependencies=dependencies)


def _safe_local(path):
    """FR : Refuser sortie de local/, liens et points de réanalyse.
    EN: Reject escapes from local/, symlinks, junctions and reparse points.
    Native absolute command arguments are allowed only inside the fixed base.
    """
    path = Path(path).absolute()
    if '..' in path.parts:
        raise ValueError('Traversée refusée. / Parent traversal refused.')
    try:
        relative = path.relative_to(BENCHMARK_BASE)
    except ValueError as exc:
        raise ValueError('Hors base locale. / Outside benchmark base.') from exc
    if not relative.parts or relative.parts[0] != 'local':
        raise ValueError('Dossier local/ requis. / local/ directory required.')
    for candidate in (path, *path.parents):
        if candidate.is_symlink() or getattr(candidate, 'is_junction', lambda: False)():
            raise ValueError('Lien refusé. / Link or junction refused.')
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            continue
        if getattr(info, 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 1024):
            raise ValueError('Point de réanalyse refusé. / Reparse point refused.')
    return path


def _relative_path(value):
    if not isinstance(value, str) or not value or '\\' in value:
        raise ValueError('Chemin local POSIX requis. / Relative local POSIX path required.')
    relative, windows = Path(value), PureWindowsPath(value)
    if (relative.is_absolute() or windows.is_absolute() or windows.drive
            or '..' in relative.parts or not relative.parts or relative.parts[0] != 'local'):
        raise ValueError('Chemin relatif local/ requis. / Relative local/ path required.')
    return _safe_local(BENCHMARK_BASE / relative)


def _load(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Clé répétée. / Duplicate JSON key: ' + key)
            result[key] = value
        return result
    def constant(value):
        raise ValueError('JSON non fini. / Nonfinite JSON: ' + value)
    with _safe_local(path).open(encoding='utf-8') as stream:
        return json.load(stream, object_pairs_hook=pairs, parse_constant=constant)


def _save(path, document):
    with _safe_local(path).open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(document, stream, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write('\n')


def _new(output):
    path = _safe_local(output)
    if path.exists():
        raise ValueError('Sortie déjà présente. / Output already exists.')
    path.mkdir(parents=True, exist_ok=False)
    return path


def _pin(pin):
    if (not isinstance(pin, dict) or set(pin) != {'path', 'sha256'}
            or not isinstance(pin['sha256'], str) or not SHA256.fullmatch(pin['sha256'])):
        raise ValueError('Empreinte invalide. / Invalid evidence pin.')
    path = _relative_path(pin['path'])
    if not path.is_file() or _sha(path) != pin['sha256']:
        raise ValueError('Preuve modifiée. / Evidence changed: ' + pin['path'])
    return path


def _budget(started, reader, shape):
    if time.monotonic() - started > TIME_LIMIT_SECONDS:
        raise RuntimeError('Budget de 600 s dépassé. / 600-second phase budget exceeded.')
    snapshot = reader.resource_snapshot(BENCHMARK_BASE)
    reader._resource_check(snapshot, reader.estimate_loading(shape))
    return snapshot


def _write_fits(path, data, *, bscale=None, bzero=None, declared_time=None):
    """FR : Écrire seulement un nouveau fichier fabriqué, jamais une copie réelle.
    EN: Write only a new fabricated file, never overwrite a real local copy.
    Orientation cards intentionally exercise the absence of physical transforms.
    """
    from astropy.io import fits
    hdu = fits.PrimaryHDU(data)
    hdu.header['GARSYNTH'] = True
    hdu.header['BAYERPAT'] = 'RGGB'
    hdu.header['ROWORDER'] = 'BOTTOM-UP'
    if declared_time is not None:
        hdu.header['DATE-OBS'] = declared_time
    if bscale is not None:
        hdu.header['BSCALE'] = bscale
    if bzero is not None:
        hdu.header['BZERO'] = bzero
    hdu.writeto(_safe_local(path), overwrite=False)


def qualify_reader(output):
    """FR : Vérifier quatre motifs asymétriques, les axes, parités et échelles.
    EN: Check four asymmetric patterns, native axes/parities and scaling once.
    A positive report qualifies only this small software reading contract.
    """
    import numpy as np
    before, reader, started = _profile(), _reader(), time.monotonic()
    out = _new(output)
    resource_before = _budget(started, reader, [64, 80])
    (out / 'fixtures').mkdir()
    yy, xx = np.indices((64, 80))
    signed = (3 * xx + 181 * yy - 5000).astype(np.int16)
    recipes = [('signed', signed, 1, 0, 3 * xx + 181 * yy - 5000),
               ('scaled', signed, 2, 100, 2 * (3 * xx + 181 * yy - 5000) + 100),
               ('float', (3 * xx + 181 * yy + .125).astype(np.float32),
                None, None, 3 * xx + 181 * yy + .125),
               ('uint16', (3 * xx + 181 * yy + 32768).astype(np.uint16),
                None, None, 3 * xx + 181 * yy + 32768)]
    fixtures, errors = [], []
    for name, raw, scale, zero, expected in recipes:
        row = dict(name=name, passed=False)
        fixtures.append(row)
        try:
            _budget(started, reader, [64, 80])
            path = out / 'fixtures' / ('reader-' + name + '.fit')
            _write_fits(path, raw, bscale=scale, bzero=zero)
            before_sha = _sha(path)
            header = reader._read_header(path)
            image, descriptor = reader._read_image(path)
            parity_checks = {gid: bool(np.array_equal(image[q//2::2, q%2::2],
                              expected[q//2::2, q%2::2])) for q, gid in enumerate(GROUP_IDS)}
            passed = (list(image.shape) == [64, 80] and image.dtype == np.dtype('float64')
                      and descriptor == header and np.array_equal(image, expected)
                      and all(parity_checks.values()) and _sha(path) == before_sha)
            row.update(path=path.relative_to(BENCHMARK_BASE).as_posix(), sha256=before_sha,
                       header=header, descriptor=descriptor, parity_checks=parity_checks,
                       inputs_unchanged=_sha(path) == before_sha, passed=bool(passed))
            if not passed:
                errors.append('reader_contract_failed:' + name)
        except Exception as exc:
            row['reason'] = type(exc).__name__ + ': ' + str(exc)
            errors.append(row['reason'])
    after = _profile()
    unchanged = before == after
    complete = len(fixtures) == 4 and all('descriptor' in row for row in fixtures)
    passed = complete and not errors and unchanged and all(row['passed'] for row in fixtures)
    report = dict(schema='gar-stellar-parity-fits-reader-report-1', complete=complete,
                  reader_contract_passed=passed, exit_code=0 if passed else 2,
                  source_profile=before, source_profile_after=after, sources_unchanged=unchanged,
                  fixtures=fixtures, errors=errors, resource_before=resource_before,
                  elapsed_seconds=time.monotonic() - started,
                  native_axes='x=column; y=row; NumPy[NAXIS2,NAXIS1]',
                  transforms_applied=[], scaling='Astropy BSCALE/BZERO once, then float64 copy',
                  qualification_scope='only four fabricated native reading patterns',
                  synthetic_image_pipeline_qualified=False, real_scientific_qualification=False,
                  identities_confirmed=False, motion_validated=False)
    _save(out / 'reader-report.json', report)
    return report


def demo(output):
    """FR : Atelier ouvert neuf ; intégration erf indépendante du PRF de production.
    EN: New open workshop; erf integration independent of the production PRF.
    This published recipe is neither a reserve nor an instrument simulation.
    """
    import numpy as np
    from scipy.special import erf
    reader, started, before = _reader(), time.monotonic(), _profile()
    out = _new(output)
    _budget(started, reader, [288, 288])
    (out / 'arrays').mkdir()
    anchors = dict(F1=[50.3, 52.7], F2=[216.8, 64.5], F3=[128.6, 224.1],
                   C1=[105.2, 130.3], C2=[232.4, 200.9])
    offsets = [[-.2, .3], [.4, -.25], [.2, .45], [-.4, -.3]]
    angles = [0, .1, -.2, .2, -.15, .25, -.3, .05]
    translations = [[0, 0], [.5, -.7], [-1, 1.1], [1.5, .8], [-1.6, -.6],
                    [.9, 1.4], [-1.3, 1.6], [1.9, -1.2]]
    yy, xx = np.indices((288, 288))
    frames = []
    for k in range(8):
        _budget(started, reader, [288, 288])
        angle = math.radians(angles[k])
        rotation = np.array([[math.cos(angle), -math.sin(angle)],
                             [math.sin(angle), math.cos(angle)]])
        translation = np.array(translations[k])
        image = np.full((288, 288), 7000., dtype=np.float64)
        guides = {}
        for label in LABELS:
            anchor = np.array(anchors[label])
            guide = rotation @ anchor + translation
            guides[label] = dict(x=math.floor(guide[0] + .5), y=math.floor(guide[1] + .5))
            for q, offset in enumerate(offsets):
                centre = rotation @ (anchor + offset) + translation
                # FR : Intégrale sur le carré natif ; coefficient ADU par groupe.
                # EN: Integrate the native pixel square; ADU coefficient per group.
                dx = (erf((xx + .5 - centre[0]) / (math.sqrt(2) * 2.2))
                      - erf((xx - .5 - centre[0]) / (math.sqrt(2) * 2.2))) * .5
                dy = (erf((yy + .5 - centre[1]) / (math.sqrt(2) * 2.2))
                      - erf((yy - .5 - centre[1]) / (math.sqrt(2) * 2.2))) * .5
                mask = (yy % 2 == q // 2) & (xx % 2 == q % 2)
                image[mask] += 230000 * (dx * dy)[mask]
        image += np.random.Generator(np.random.PCG64(2026121611 + k)).normal(0, 150, image.shape)
        declared = f'2030-01-01T00:{k:02d}:00'
        path = out / 'arrays' / f'E{k}.fit'
        _write_fits(path, image, declared_time=declared)
        frames.append(dict(epoch=k, record_id='synthetic-E' + str(k),
                           local_copy=path.relative_to(BENCHMARK_BASE).as_posix(),
                           sha256=_sha(path), declared_time=declared, shape_native=[288, 288],
                           guides=guides))
    if before != _profile():
        raise ValueError('Sources modifiées. / Sources changed during demonstration generation.')
    plan = dict(schema='gar-stellar-parity-fits-plan-1', input_kind='synthetic',
                reference_epoch=0, training_labels=TRAINING, control_labels=CONTROLS,
                alias_map=ALIASES, execution_scope='limited_guided_local_fits_trial',
                execution_authorized=False, frames=frames, reader_report=None, qualification=None)
    _save(out / 'plan.json', plan)
    _save(out / 'generation.json', dict(source_profile=before, sources_unchanged=True,
          complete=True, synthetic_only=True, open_demonstration=True,
          elapsed_seconds=time.monotonic() - started, independent_reserve=False))
    return plan


def _validate_plan(plan, reader):
    """FR : Toute prélecture précède le premier décodage ; aucun guide remplacé.
    EN: Preflight every header before any pixel decode; never replace a guide.
    A guide near an edge is retained for the unchanged scientific refusal rule.
    """
    if not isinstance(plan, dict) or set(plan) != PLAN_KEYS:
        raise ValueError('Structure du plan invalide. / Invalid plan structure.')
    if (plan['schema'] != 'gar-stellar-parity-fits-plan-1'
            or plan['input_kind'] not in ('synthetic', 'private_local_copy')
            or type(plan['reference_epoch']) is not int or plan['reference_epoch'] != 0
            or plan['training_labels'] != TRAINING or plan['control_labels'] != CONTROLS
            or plan['alias_map'] != ALIASES
            or plan['execution_scope'] != 'limited_guided_local_fits_trial'
            or type(plan['execution_authorized']) is not bool
            or not isinstance(plan['frames'], list) or len(plan['frames']) != 8):
        raise ValueError('Contrat du plan invalide. / Invalid plan contract.')
    private = plan['input_kind'] == 'private_local_copy'
    if private and not plan['execution_authorized']:
        raise ValueError('Autorisation limitée absente. / Limited execution authorization missing.')
    if not private and (plan['reader_report'] is not None or plan['qualification'] is not None):
        raise ValueError('Les preuves du plan fictif doivent être nulles. / Synthetic plan pins must be null.')
    paths, headers, identities = [], [], []
    for epoch, row in enumerate(plan['frames']):
        if not isinstance(row, dict) or set(row) != FRAME_KEYS:
            raise ValueError('Structure de pose invalide. / Invalid frame structure.')
        if type(row['epoch']) is not int or row['epoch'] != epoch:
            raise ValueError('Huit époques ordonnées requises. / Eight ordered epochs required.')
        if (type(row['record_id']) not in (int, str) or row['record_id'] == ''
                or row['record_id'] in identities):
            raise ValueError('Identité répétée ou invalide. / Duplicate or invalid record identity.')
        identities.append(row['record_id'])
        if not isinstance(row['declared_time'], str) or not row['declared_time']:
            raise ValueError('Heure déclarée requise. / Declared time required.')
        reader.estimate_loading(row['shape_native'])
        if (not isinstance(row['guides'], dict) or set(row['guides']) != set(LABELS)):
            raise ValueError('Cinq guides requis. / Five guides required.')
        height, width = row['shape_native']
        for guide in row['guides'].values():
            if (not isinstance(guide, dict) or set(guide) != {'x', 'y'}
                    or any(type(guide[key]) not in (int, float) or not math.isfinite(guide[key])
                           for key in ('x', 'y'))
                    or not 0 <= guide['x'] < width or not 0 <= guide['y'] < height):
                raise ValueError('Guide natif invalide. / Invalid native guide.')
        path = _pin(dict(path=row['local_copy'], sha256=row['sha256']))
        if path in paths:
            raise ValueError('Copie répétée. / Repeated input copy.')
        header = reader._read_header(path)
        if (header['dimensions'] != row['shape_native']
                or header['metadata']['DATE-OBS'] != row['declared_time']
                or header['synthetic'] != (not private)):
            raise ValueError('Prélecture différente du plan. / Header preflight differs from plan.')
        paths.append(path)
        headers.append(header)
    return paths, headers


def _gates(plan, profile, reader_report_path, qualification_path):
    """FR : Le bilan D9 reste synthétique ; comparer ses seules sources courantes.
    EN: D9 remains a synthetic qualification; compare its current source profile.
    The explicit private plan is the separate, limited execution authorization.
    """
    private = plan['input_kind'] == 'private_local_copy'
    evidence = {}
    for key, argument in [('reader_report', reader_report_path), ('qualification', qualification_path)]:
        if private:
            path = _pin(plan[key])
            if argument is None or _safe_local(argument) != path:
                raise ValueError('Argument différent de la preuve scellée. / Argument differs from pinned evidence.')
        elif argument is not None:
            path = _safe_local(argument)
        else:
            continue
        evidence[key] = dict(path=path.relative_to(BENCHMARK_BASE).as_posix(), sha256=_sha(path))
        document = _load(path)
        if key == 'reader_report':
            if (document.get('schema') != 'gar-stellar-parity-fits-reader-report-1'
                    or document.get('complete') is not True
                    or document.get('reader_contract_passed') is not True
                    or document.get('exit_code') != 0 or document.get('sources_unchanged') is not True
                    or document.get('source_profile') != profile):
                raise ValueError('Rapport du lecteur refusé ou périmé. / Reader report failed or stale.')
            fixtures = document.get('fixtures')
            if not isinstance(fixtures, list) or len(fixtures) != 4:
                raise ValueError('Quatre preuves de lecture requises. / Four reader fixtures required.')
            for fixture in fixtures:
                if fixture.get('passed') is not True:
                    raise ValueError('Fixture refusée. / Reader fixture failed.')
                _pin(dict(path=fixture.get('path'), sha256=fixture.get('sha256')))
        else:
            if (document.get('schema') != 'gar-stellar-parity-pipeline-comparison-1'
                    or document.get('complete') is not True or document.get('exit_code') != 0
                    or document.get('synthetic_image_pipeline_targets_passed') is not True
                    or document.get('synthetic_image_pipeline_qualified') is not True
                    or document.get('source_profile') != profile['pipeline_profile']
                    or document.get('criteria') != _d9().CRITERIA):
                raise ValueError('Bilan D9 refusé ou périmé. / D9 comparison failed or stale.')
    if private and set(evidence) != {'reader_report', 'qualification'}:
        raise ValueError('Deux preuves requises. / Both evidence reports required.')
    return evidence


def _figures(image, frame, profiles, output, *, private):
    """FR : Vignettes brutes en mémoire ; aucun nouveau décodage ou rééchantillonnage.
    EN: Raw in-memory cutouts; no further FITS decoding or data resampling.
    Contrast is display-only. A missing group centre has no invented marker.
    """
    import numpy as np
    from PIL import Image, ImageDraw
    out = _safe_local(output / 'figures')
    out.mkdir(exist_ok=True)
    products = []
    colours = ['#ff4545', '#4fd760', '#58aaff', '#ffce40']
    for label in LABELS:
        guide = frame['guides'][label]
        x0, y0 = math.floor(guide['x'] + .5) - 24, math.floor(guide['y'] + .5) - 24
        cutout = np.full((49, 49), np.nan)
        left, right = max(0, x0), min(image.shape[1], x0 + 49)
        top, bottom = max(0, y0), min(image.shape[0], y0 + 49)
        cutout[top-y0:bottom-y0, left-x0:right-x0] = image[top:bottom, left:right]
        finite = cutout[np.isfinite(cutout)]
        low, high = np.percentile(finite, [2, 99.5]) if finite.size else (0., 1.)
        if high <= low:
            high = low + 1
        view = np.clip((np.nan_to_num(cutout, nan=low, posinf=high, neginf=low) - low)
                       * 255 / (high - low), 0, 255).astype(np.uint8)
        scale = 6
        panel = Image.new('RGB', (49 * scale, 49 * scale + 62), '#111111')
        panel.paste(Image.fromarray(view).resize((49 * scale, 49 * scale), Image.Resampling.NEAREST), (0, 62))
        draw = ImageDraw.Draw(panel)
        kind = 'PRIVATE REAL / REEL PRIVE' if private else 'SYNTHETIC / FICTIF'
        draw.text((5, 4), f'{kind}  E{frame["epoch"]} {label}', fill='white')
        draw.text((5, 19), 'Raw 49x49; display contrast only', fill='white')
        draw.text((5, 34), 'White guide; 00 red 01 green', fill='white')
        draw.text((5, 47), '10 blue 11 yellow; no common centre', fill='white')
        def position(point):
            return ((point[0] - x0 + .5) * scale, 62 + (point[1] - y0 + .5) * scale)
        gx, gy = position([guide['x'], guide['y']])
        draw.line((gx - 6, gy, gx + 6, gy), fill='white')
        draw.line((gx, gy - 6, gx, gy + 6), fill='white')
        for q, group in enumerate(profiles[label]['groups']):
            if group['centre_native_pixels'] is not None:
                cx, cy = position(group['centre_native_pixels'])
                draw.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), outline=colours[q], width=1)
        path = out / f'E{frame["epoch"]}-{label}.png'
        panel.save(path)
        products.append(dict(path=path.relative_to(BENCHMARK_BASE).as_posix(), sha256=_sha(path),
                             label=label, input_kind='private_real' if private else 'synthetic',
                             description='Raw native 49x49 cutout; guide and available independent group centres; display contrast only.'))
    return products


def _private_report(output, result):
    """FR : Bilan privé bilingue, y compris refus et produits invalides.
    EN: Bilingual private summary, including refusals and invalid products.
    """
    lines = ['# Essai FITS privé / Private FITS trial', '',
             'Données réelles privées. / Private real data.', '',
             f'Complet / Complete: {result["complete"]}; code: {result["exit_code"]}.',
             f'Produits valides / Products valid: {result["products_valid"]}.', '',
             'Heures déclarées seulement, UTC non qualifié. / Declared times only, UTC unqualified.',
             'Aucune identité, précision instrumentale ou mouvement validé. / No identity, instrument precision or motion validated.', '',
             '| E | État / State | Profils admis / Accepted profiles | Groupes recalés / Registered groups |',
             '|---|---|---|---|']
    for frame in result['frames']:
        accepted = sum(p['accepted'] for p in frame['profiles'].values())
        registered = frame['registration']
        groups = sum(g['accepted'] for g in registered['groups']) if registered else 0
        lines.append(f'| {frame["epoch"]} | {frame["status"]} | {accepted}/5 | {groups}/4 |')
        if frame['reason']:
            lines.extend(['', 'E' + str(frame['epoch']) + ': ' + frame['reason'], ''])
    lines.extend(['', 'E0 est construit, non indépendant. / E0 is constructed, not independent.', '',
                  'Chaque détail et motif de refus reste dans measurement.json. / Every detail and refusal reason remains in measurement.json.', ''])
    with _safe_local(output / 'report.md').open('x', encoding='utf-8', newline='\n') as stream:
        stream.write('\n'.join(lines))


def measure(plan_path, output, *, reader_report_path=None, qualification_path=None):
    """FR : Prélecture complète, un décodage par pose, cinq profils puis recalage.
    EN: Preflight all inputs, decode once per frame, fit five stars then register.
    Scientific refusals remain valid completed results. Technical failures stop
    subsequent frames, invalidate every product and never create fake profiles.
    """
    started = time.monotonic()
    path = _safe_local(plan_path)
    plan_sha, plan = _sha(path), _load(path)
    before, reader = _profile(), _reader()
    paths, headers = _validate_plan(plan, reader)
    evidence = _gates(plan, before, reader_report_path, qualification_path)
    resource_before = _budget(started, reader, plan['frames'][0]['shape_native'])
    engines = _engines()
    out = _new(output)
    private = plan['input_kind'] == 'private_local_copy'
    frames = [dict(**copy.deepcopy(row), status='not_processed', reason='not_started',
                   pixel_read_attempted=False, pixel_read_successful=False,
                   profiles={}, adapted=None, registration=None, figures=[])
              for row in plan['frames']]
    errors, reference = [], None
    for epoch, frame in enumerate(frames):
        try:
            _budget(started, reader, frame['shape_native'])
            frame['pixel_read_attempted'] = True
            image, descriptor = reader._read_image(paths[epoch])
            frame['pixel_read_successful'] = True
            if descriptor != headers[epoch]:
                raise ValueError('Descripteur modifié après prélecture. / Descriptor changed after preflight.')
            frame['reader_descriptor'] = descriptor
            for label in LABELS:
                _budget(started, reader, frame['shape_native'])
                profile = engines.stellar.fit_star(image, frame['guides'][label])
                engines.validate_stellar(profile)
                frame['profiles'][label] = profile
            frame['adapted'] = engines.registration.adapt_profiles(frame['profiles'])
            if epoch == 0:
                reference = copy.deepcopy(frame['adapted'])
            frame['registration'] = engines.registration.register_epoch(
                frame['adapted'], reference, training_labels=TRAINING,
                control_labels=CONTROLS, is_reference=epoch == 0)
            engines.validate_registration(frame['registration'])
            _budget(started, reader, frame['shape_native'])
            frame['figures'] = _figures(image, frame, frame['profiles'], out, private=private)
            image = None
            frame.update(status='processed', reason=None)
            _save(out / f'progress-{epoch:02d}.json', dict(complete=False, products_valid=False,
                  processed_frames=epoch+1, current_epoch=epoch, source_profile=before,
                  plan_sha256=plan_sha, frames=frames))
        except Exception as exc:
            reason = type(exc).__name__ + ': ' + str(exc)
            frame.update(status='technical_failure', reason=reason)
            errors.append(reason)
            for remaining in frames[epoch+1:]:
                remaining['reason'] = 'previous_technical_failure'
            break
    # FR : Refaire les empreintes, sans relire les pixels ni refaire un ajustement.
    # EN: Rehash sources, inputs and evidence without decoding or fitting again.
    after = None
    try:
        after = _profile()
        sources_unchanged = before == after
    except Exception as exc:
        sources_unchanged = False
        errors.append(type(exc).__name__ + ': ' + str(exc))
    try:
        inputs_unchanged = (_sha(path) == plan_sha and all(
            _sha(input_path) == row['sha256'] for input_path, row in zip(paths, plan['frames'])))
    except Exception as exc:
        inputs_unchanged = False
        errors.append(type(exc).__name__ + ': ' + str(exc))
    try:
        evidence_unchanged = all(_sha(_relative_path(pin['path'])) == pin['sha256']
                                 for pin in evidence.values())
        # Fixture bytes are evidence too; validate the pinned current receipt again.
        evidence_unchanged = evidence_unchanged and _gates(
            plan, before, reader_report_path, qualification_path) == evidence
    except Exception as exc:
        evidence_unchanged = False
        errors.append(type(exc).__name__ + ': ' + str(exc))
    if not (sources_unchanged and inputs_unchanged and evidence_unchanged):
        errors.append('integrity_changed: sources, inputs or evidence / sources, entrées ou preuves')
    try:
        resource_after = _budget(started, reader, plan['frames'][-1]['shape_native'])
    except Exception as exc:
        resource_after = None
        errors.append(type(exc).__name__ + ': ' + str(exc))
    complete = not errors and all(frame['status'] == 'processed' for frame in frames)
    result = dict(schema='gar-stellar-parity-fits-measurement-1', complete=complete,
                  execution_complete=complete, products_valid=complete, exit_code=0 if complete else 2,
                  input_kind=plan['input_kind'], alias_map=copy.deepcopy(ALIASES),
                  training_labels=TRAINING, control_labels=CONTROLS, reference_epoch=0,
                  plan=dict(path=path.relative_to(BENCHMARK_BASE).as_posix(), sha256=plan_sha),
                  execution_scope=plan['execution_scope'], execution_authorized=plan['execution_authorized'],
                  source_profile=before, source_profile_after=after, evidence=evidence,
                  inputs_unchanged=inputs_unchanged, sources_unchanged=sources_unchanged,
                  evidence_unchanged=evidence_unchanged, frames=frames, errors=errors,
                  resource_before=resource_before, resource_after=resource_after,
                  elapsed_seconds=time.monotonic()-started,
                  expected_counts=dict(frames=8, profiles=40, measurement_groups=160,
                                       variant_states=800, registration_groups=32),
                  actual_counts=dict(processed_frames=sum(f['status']=='processed' for f in frames),
                      profiles=sum(len(f['profiles']) for f in frames),
                      measurement_groups=sum(len(p['groups']) for f in frames for p in f['profiles'].values()),
                      variant_states=sum(len(g['cases']) for f in frames for p in f['profiles'].values() for g in p['groups']),
                      registration_groups=sum(len(f['registration']['groups']) for f in frames if f['registration'])),
                  common_centre_defined=False, global_transform_defined=False,
                  intergroup_covariance_available=False, reference_identity_independent=False,
                  time_qualification='declared DATE-OBS only; UTC and exposure representative instant unqualified',
                  physical_orientation_qualified=False, physical_colour_mapping=False,
                  real_scientific_qualification=False, identities_confirmed=False, motion_validated=False,
                  source_references=['T1-S2D-10 in ROADMAP.md', 'S1 pinned native reader',
                                     'D7 independent parity profiles', 'D8 group registration',
                                     'D9 synthetic qualification unchanged'])
    _save(out / 'measurement.json', result)
    if private:
        _private_report(out, result)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command in ('qualify-reader', 'demo'):
        child = commands.add_parser(command)
        child.add_argument('output', type=Path)
    child = commands.add_parser('measure')
    child.add_argument('plan', type=Path)
    child.add_argument('--reader-report', type=Path)
    child.add_argument('--qualification', type=Path)
    child.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'qualify-reader':
            return qualify_reader(args.output)['exit_code']
        if args.command == 'demo':
            demo(args.output)
            return 0
        return measure(args.plan, args.output, reader_report_path=args.reader_report,
                       qualification_path=args.qualification)['exit_code']
    except Exception as exc:
        print(type(exc).__name__ + ': ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
