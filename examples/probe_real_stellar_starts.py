# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Examiner deux primaires préchoisis, sans nouvelle admission.
EN: Probe two preselected primaries without a new admission.

One native local frame, ten verified H14 clones, two direct D7 controls.
Historical full cases are reproduction gates, not tuning targets. No other
profile, sensitivity, registration, true-centre estimate, archive traversal
or other-frame access.
The synthetic demo has a distinct two-case fitted receipt, never a fake D10.
"""
import argparse
import ast
from collections import Counter
import copy
import hashlib
import html
import importlib.metadata
import importlib.util
import json
import math
from pathlib import Path, PureWindowsPath
import re
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
H14_PATH = 'examples/probe_stellar_start_points.py'
H14_SHA = 'fba65a85d7f59454a797abe41654e0ed7771c1744090851cb0d44403487926e7'
S1_PATH = 'examples/inspect_natural_session.py'
S1_SHA = '78516c1de7325296a8f9ae3e5a8d82d3b77ec76c60e9dc379a69417606e388bf'
CURRENT_VERSION = '0.17.0a19'
FUNCTIONAL_GAR = ('src/gar/astrometry.py', 'src/gar/contracts.py',
                  'src/gar/archive_processing.py', 'src/gar/registration.py')
EXTRA_PINS = {
    'src/gar/workset.py': '26800eeff73003da2272e4d680b7b7b7af0ede9f01c26f22a6c9685aa67592d2',
    'src/gar/astrometry_reports.py': '707bcaf1867275adbe5c4b6e1a6bd4e877313d23e0bc0b49d42a0cd7a9025731',
    'src/gar/registration_reports.py': '918f2a14020cf9e538200e3d56d22eb2aa364b6d9ee7ddbad05163c63395bbba'}
GAR_FILES = ('src/gar/__init__.py', *FUNCTIONAL_GAR, *EXTRA_PINS)
PLAN_KEYS = {'schema', 'input_kind', 'execution_authorized', 'history', 'frame', 'problems',
             'historical_python_version', 'scope', 'known_exploratory_selection'}
RECEIPT_SCHEMA = 'gar-real-start-synthetic-receipt-1'
_H14 = None
_S1 = None


def _h14():
    """FR : Exécuter seulement les octets H14 vérifiés, sans importer D10.
    EN: Execute only verified H14 bytes without importing D10.
    """
    global _H14
    if _H14 is None:
        path = ROOT / H14_PATH
        for ancestor in (path, *path.parents):
            if ancestor.is_symlink() or getattr(ancestor, 'is_junction', lambda: False)():
                raise ValueError('Source liée refusée. / Linked source refused.')
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != H14_SHA:
            raise ValueError('Source H14 différente. / Frozen H14 source differs.')
        spec = importlib.util.spec_from_file_location('_gar_real_probe_h14', path)
        module = importlib.util.module_from_spec(spec)
        exec(compile(raw, str(path), 'exec'), module.__dict__)
        _H14 = module
    return _H14


def _library(name, expected_version):
    parent = _h14()._parent()
    distribution = importlib.metadata.distribution(name)
    if distribution.version != expected_version:
        raise ValueError('Version différente / Dependency version differs: ' + name)
    digest, count = hashlib.sha256(), 0
    for entry in sorted(distribution.files or (), key=str):
        if Path(entry).suffix.lower() in ('.py', '.pyd', '.so', '.dll'):
            digest.update(str(entry).encode('utf-8')+b'\0')
            digest.update(parent._sha(distribution.locate_file(entry)).encode('ascii')+b'\n')
            count += 1
    if not count:
        raise ValueError('Code de bibliothèque absent. / Library code missing.')
    return dict(version=distribution.version, code_files=count, code_sha256=digest.hexdigest())


def _version_proof(raw, current_version, historical_version, expected_sha):
    """FR : Expliquer un seul littéral en mémoire, sans écrire ni exécuter.
    EN: Explain one version literal in memory without writing or executing it.
    Every other byte must recover the pinned historical hash exactly.
    """
    if (not isinstance(raw, bytes) or any(not isinstance(v, str) or not re.fullmatch(r'\d+\.\d+\.\d+a\d+', v)
            for v in (current_version, historical_version))):
        raise ValueError('Version déclarée invalide. / Invalid declared version.')
    current = ('__version__ = "'+current_version+'"').encode('ascii')
    previous = ('__version__ = "'+historical_version+'"').encode('ascii')
    tree = ast.parse(raw)
    assignments = [node for node in tree.body if isinstance(node, ast.Assign)
                   and any(isinstance(target, ast.Name) and target.id == '__version__' for target in node.targets)]
    if (len(assignments) != 1 or not isinstance(assignments[0].value, ast.Constant)
            or assignments[0].value.value != current_version or raw.count(current) != 1):
        raise ValueError('Littéral de version ambigu. / Ambiguous version literal.')
    normalised = raw.replace(current, previous, 1)
    digest = hashlib.sha256(normalised).hexdigest()
    if digest != expected_sha:
        raise ValueError('Autre différence de code. / Difference beyond version metadata.')
    return dict(current_version=current_version, historical_version=historical_version,
        current_sha256=hashlib.sha256(raw).hexdigest(), historical_sha256=expected_sha,
        normalised_sha256=digest, only_version_literal_explains_change=True,
        normalised_bytes_written=False, normalised_bytes_executed=False)


def _profile():
    """FR : Profil actuel distinct, sans requalifier un ancien reçu.
    EN: Distinct current profile without requalifying any historical receipt.
    Native code is hashed through metadata, not imported by this function.
    """
    h14 = _h14()
    parent = h14._parent()
    base = h14._profile()
    if parent._sha(ROOT / H14_PATH) != H14_SHA or parent._sha(ROOT / S1_PATH) != S1_SHA:
        raise ValueError('Parent ou lecteur différent. / Parent or reader differs.')
    sources = {name: parent._sha(ROOT / name) for name in GAR_FILES}
    for name, expected in EXTRA_PINS.items():
        if sources[name] != expected:
            raise ValueError('Import transitif différent / Transitive import differs: '+name)
    raw = (ROOT / 'src/gar/__init__.py').read_bytes()
    _version_proof(raw, CURRENT_VERSION, CURRENT_VERSION, sources['src/gar/__init__.py'])
    return dict(schema='gar-real-start-current-profile-1', h14_profile=base,
        reader_sha256=S1_SHA, h14_sha256=H14_SHA, gar_sources=sources,
        pillow=_library('Pillow', '13.0.0'), current_python_package_version=CURRENT_VERSION,
        tool_sha256=parent._sha(Path(__file__)),
        extra_imports_without_historical_pins=list(EXTRA_PINS))


def _check_module_paths(modules=None):
    """FR : Refuser un paquet gar chargé depuis une autre copie.
    EN: Refuse gar modules loaded from a different checkout.
    Checking source files on disk alone does not identify executed modules.
    """
    modules = sys.modules if modules is None else modules
    parent = _h14()._parent()
    paths = {}
    for relative in GAR_FILES:
        suffix = Path(relative).relative_to('src').with_suffix('')
        name = '.'.join(suffix.parts)
        if name.endswith('.__init__'):
            name = name[:-9]
        module = modules.get(name)
        location = getattr(module, '__file__', None)
        expected = (ROOT / relative).absolute()
        if not isinstance(location, str) or Path(location).absolute() != expected:
            raise ValueError('Module hors copie attendue / Module from unexpected checkout: '+name)
        parent._check_links(expected)
        paths[name] = str(expected)
    return paths


def _load_s1():
    """FR : Charger S1 intact ; aucune porte D10 n'est appelée ou remplacée.
    EN: Load intact S1; no D10 gate is called, replaced or bypassed.
    Only its native read primitives and resource helpers are used by this tool.
    """
    global _S1
    parent = _h14()._parent()
    if _S1 is None:
        path = ROOT / S1_PATH
        parent._check_links(path)
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != S1_SHA:
            raise ValueError('Lecteur S1 différent. / Frozen S1 reader differs.')
        spec = importlib.util.spec_from_file_location('_gar_real_probe_s1', path)
        module = importlib.util.module_from_spec(spec)
        exec(compile(raw, str(path), 'exec'), module.__dict__)
        _S1 = module
    _check_module_paths()
    if Path(_S1.__file__).absolute() != (ROOT / S1_PATH).absolute():
        raise ValueError('Chemin effectif S1 différent. / Effective S1 path differs.')
    return _S1


def _relative(value, suffixes):
    """FR : Frontière lexicale seule ; ne pas sonder un FITS avant les portes.
    EN: Lexical boundary only; do not probe a FITS before prerequisite gates.
    """
    if not isinstance(value, str) or not value or '\\' in value:
        raise ValueError('Chemin local POSIX requis. / Relative local POSIX path required.')
    raw, windows = Path(value), PureWindowsPath(value)
    if (raw.is_absolute() or windows.is_absolute() or windows.drive or '..' in raw.parts
            or not raw.parts or raw.parts[0] != 'local' or raw.suffix.lower() not in suffixes):
        raise ValueError('Chemin local de type prévu requis. / Expected local file type required.')
    return _h14()._parent().BENCHMARK_BASE / raw


def _validate_plan(plan):
    if (not isinstance(plan, dict) or set(plan) != PLAN_KEYS or plan.get('schema') != 'gar-real-start-probe-plan-1'
            or plan.get('input_kind') not in ('synthetic', 'private_local_copy')
            or plan.get('execution_authorized') is not True or plan.get('known_exploratory_selection') is not True
            or not isinstance(plan.get('scope'), str) or not plan['scope']
            or not isinstance(plan.get('historical_python_version'), str)):
        raise ValueError('Plan limité invalide. / Invalid limited plan.')
    history, frame, problems = plan.get('history'), plan.get('frame'), plan.get('problems')
    if (not isinstance(history, dict) or set(history) != {'path', 'sha256'}
            or not isinstance(history['sha256'], str) or not _h14()._parent().SHA256.fullmatch(history['sha256'])
            or not isinstance(frame, dict) or set(frame) != {'epoch', 'local_copy', 'sha256', 'shape_native'}
            or type(frame['epoch']) is not int or frame['epoch'] != 0
            or not isinstance(frame['sha256'], str) or not _h14()._parent().SHA256.fullmatch(frame['sha256'])
            or not isinstance(frame['shape_native'], list) or len(frame['shape_native']) != 2
            or any(type(n) is not int or n < 64 or n % 2 for n in frame['shape_native'])
            or not isinstance(problems, list) or len(problems) != 2):
        raise ValueError('Sélection incomplète. / Incomplete selection.')
    _relative(history['path'], ('.json',))
    _relative(frame['local_copy'], ('.fit', '.fits'))
    for index, problem in enumerate(problems):
        if (not isinstance(problem, dict) or set(problem) != {'problem_id','epoch','label','group_id','case_id'}
                or problem.get('problem_id') != ('A','B')[index] or type(problem.get('epoch')) is not int
                or problem['epoch'] != 0 or problem.get('case_id') != 'primary'
                or not isinstance(problem.get('label'), str) or not problem['label']
                or problem.get('group_id') not in _h14().GROUP_IDS):
            raise ValueError('Problème primaire invalide. / Invalid primary problem.')
    if problems[0]['label'] != problems[1]['label'] or problems[0]['group_id'] == problems[1]['group_id']:
        raise ValueError('Même guide et deux groupes requis. / Same guide and two distinct groups required.')
    return plan


def _historical_context(plan, history):
    """FR : Extraire les seuls guides et primaires épinglés, sans suivre un chemin.
    EN: Extract only pinned guides and primaries without following a path.
    Real history uses the full D11 ledger validation; synthetic history is distinct.
    """
    h14 = _h14()
    if plan['input_kind'] == 'private_local_copy':
        h14._parent()._validate(history)
        if history.get('schema') != h14._parent().MEASUREMENT_SCHEMA or history.get('input_kind') != 'private_local_copy':
            raise ValueError('Historique réel D10 requis. / Real D10 history required.')
        frame = history['frames'][0]
        cases = []
        for problem in plan['problems']:
            profile = frame['profiles'].get(problem['label'])
            if profile is None:
                raise ValueError('Label historique absent. / Missing historical label.')
            group = profile['groups'][h14.GROUP_IDS.index(problem['group_id'])]
            case = group['cases'][0]
            if case['case_id'] != 'primary' or case['status'] != 'refused':
                raise ValueError('Primaire refusé historique requis. / Historical refused primary required.')
            if profile.get('guide') != frame['guides'][problem['label']]:
                raise ValueError('Guide historique incohérent. / Inconsistent historical guide.')
            cases.append(copy.deepcopy(case))
    else:
        if (history.get('schema') != RECEIPT_SCHEMA or history.get('input_kind') != 'synthetic'
                or any(history.get(flag) is not True for flag in ('complete','execution_complete','products_valid',
                                                                'sources_unchanged','inputs_unchanged'))
                or type(history.get('exit_code')) is not int or history['exit_code'] != 0
                or not isinstance(history.get('cases'), list) or len(history['cases']) != 2
                or history.get('historical_python_version') != plan['historical_python_version']):
            raise ValueError('Reçu fictif de deux fits requis. / Fitted two-case synthetic receipt required.')
        frame = history.get('frame')
        cases = []
        for item, problem in zip(history['cases'], plan['problems']):
            if not isinstance(item, dict) or any(item.get(key) != value for key, value in problem.items()):
                raise ValueError('Cas fictif différent. / Synthetic case differs.')
            h14._validate_case(item.get('result'))
            cases.append(copy.deepcopy(item['result']))
    for case in cases:
        h14._validate_case(case)
        centre, objective = case.get('centre_native_pixels'), case.get('weighted_rss')
        if (not isinstance(centre, list) or len(centre) != 2
                or any(type(value) not in (int,float) or not math.isfinite(value) for value in centre)
                or type(objective) not in (int,float) or not math.isfinite(objective) or objective < 0
                or type(case.get('nonlinear_success')) is not bool):
            raise ValueError('Cas historique calculé incomplet. / Incomplete calculated historical case.')
    if (not isinstance(frame, dict) or any(frame.get(key) != value for key, value in plan['frame'].items())
            or not isinstance(frame.get('guides'), dict) or not isinstance(frame.get('reader_descriptor'), dict)
            or frame['reader_descriptor'].get('dimensions') != frame['shape_native']
            or frame['reader_descriptor'].get('synthetic') is not (plan['input_kind'] == 'synthetic')):
        raise ValueError('Copie historique ou descripteur différent. / Historical copy or descriptor differs.')
    label = plan['problems'][0]['label']
    guide = frame['guides'].get(label)
    if (not isinstance(guide, dict) or set(guide) != {'x','y'}
            or any(type(value) not in (int, float) or not math.isfinite(value) for value in guide.values())
            or not 0 <= guide['x'] < frame['shape_native'][1] or not 0 <= guide['y'] < frame['shape_native'][0]):
        raise ValueError('Guide natif historique invalide. / Invalid historical native guide.')
    return dict(frame=copy.deepcopy(frame), guide=copy.deepcopy(guide), shape_native=copy.deepcopy(frame['shape_native']),
                reader_descriptor=copy.deepcopy(frame['reader_descriptor']), source_cases=cases)


def _check_provenance(history, plan, profile):
    """FR : Comparaison historique distincte des portes de la nouvelle exécution.
    EN: Historical comparison is separate from this execution's own gates.
    No old reader or D9 receipt becomes a current qualification.
    """
    if plan['input_kind'] == 'private_local_copy':
        source = history['source_profile']
        saved = source.get('s1_dependencies')
        if (not isinstance(saved, dict) or source.get('reader_sha256') != S1_SHA
                or source.get('pipeline_profile', {}).get('libraries') != profile['h14_profile']['libraries']):
            raise ValueError('Filiation fonctionnelle historique différente. / Historical functional provenance differs.')
        pillow = saved.get('Pillow')
    else:
        source = history.get('source_profile')
        if not isinstance(source, dict):
            raise ValueError('Filiation fictive absente. / Synthetic provenance missing.')
        saved = source.get('gar_sources')
        pillow = source.get('pillow')
        if source != profile:
            raise ValueError('Environnement du reçu fictif différent. / Synthetic receipt environment differs.')
    if not isinstance(saved, dict) or any(saved.get(name) != profile['gar_sources'][name] for name in FUNCTIONAL_GAR):
        raise ValueError('Source gar fonctionnelle différente. / Functional gar source differs.')
    if pillow != profile['pillow']:
        raise ValueError('Code Pillow historique différent. / Historical Pillow code differs.')
    version = _version_proof((ROOT / 'src/gar/__init__.py').read_bytes(), CURRENT_VERSION,
                             plan['historical_python_version'], saved.get('src/gar/__init__.py'))
    return dict(functional_gar_matches=True, pillow_matches=True, reader_matches=True,
        package_metadata=version, extra_imports_pinned_now=list(EXTRA_PINS),
        extra_import_historical_hashes_available=plan['input_kind'] == 'synthetic', old_receipts_requalified=False,
        historical_reader_receipt_requalified=False, historical_D9_receipt_requalified=False,
        D10_gates_invoked=False, D10_gates_bypassed=False)


def _budget(reader, shape, started):
    """FR : Garder les contrôles S1 plus stricts et la limite de 600 secondes.
    EN: Retain stricter S1 resource checks and the 600-second phase limit.
    An external guard must still measure the real process peak and elapsed time.
    """
    if time.monotonic()-started > 600:
        raise RuntimeError('Budget de 600 s dépassé. / 600-second phase budget exceeded.')
    snapshot = reader.resource_snapshot(_h14()._parent().BENCHMARK_BASE)
    reader._resource_check(snapshot, reader.estimate_loading(shape))
    return snapshot


def _context(engine, image, guide, problems):
    """FR : Un cutout natif, deux fonds seulement, aucune origine réinitialisée.
    EN: One native cutout and only two backgrounds, without resetting the origin.
    """
    guide_array = engine._position(guide)
    values, xx, yy, parity, invalid, complete = engine._cutout(image, guide_array)
    if not complete:
        raise ValueError('Fenêtre native incomplète. / Incomplete native window.')
    backgrounds = [engine._background(values, xx, yy, parity, invalid, guide_array,
                    _h14().GROUP_IDS.index(problem['group_id'])) for problem in problems]
    for array in (image, values, xx, yy, parity, invalid, guide_array):
        array.setflags(write=False)
    return values, xx, yy, parity, invalid, guide_array, backgrounds


def _report(result):
    lines = ['# Départs limités / Limited starts', '',
        'Essai ciblé, exploratoire et non aveugle. / Targeted exploratory trial, not blind.',
        'Aucune vérité absolue réelle disponible. / No absolute real truth is available.', '',
        '| Objet / Item | Nombre / Count |', '|---|---:|']
    for name, count in result['counts'].items():
        if isinstance(count, int):
            lines.append('| '+name+' | '+str(count)+' |')
    for name, count in result['counts']['pair_categories'].items():
        lines.append('| '+name+' | '+str(count)+' |')
    lines += ['', 'Les deux portes zéro/direct/historique sont satisfaites. / Both zero/direct/history gates are met.',
        'Règle ingénierie / Engineering rule: `1e-10` relatif / relative; structures et entiers exacts / exact structures and integers.',
        'Paires H1 : centre `1e-3` pixel ; objectif `weighted_rss`, `1e-6` relatif, égalité incluse.',
        'H1 pairs: centre `1e-3` pixel; `weighted_rss` objective, `1e-6` relative, equality included.',
        'Convergence, bornes, covariance, refus et champs absents restent distincts dans les résultats complets.',
        'Convergence, bounds, covariance, refusals and missing fields stay separate in full results.',
        'Aucun meilleur départ, centre moyen, réadmission, masque alternatif ou recalage.',
        'No best start, mean centre, readmission, alternative mask or registration.',
        'Aucun ancien reçu n’est requalifié ; les portes D10 ne sont ni appelées ni contournées.',
        'No old receipt is requalified; D10 gates are neither called nor bypassed.',
        'Un accord ne démontre ni H2, cause physique, précision, identité ou mouvement.',
        'Agreement establishes neither H2, physical cause, precision, identity nor motion.',
        'Les résultats réels détaillés sont privés ; l’atelier fictif n’est pas un taux de réussite réel.',
        'Detailed real results stay private; the synthetic workshop is not a real success rate.']
    return '\n'.join(lines)


def _svg(result):
    rows = list(result['counts']['pair_categories'].items())
    height = 110+38*len(rows)
    description = '; '.join(name+': '+str(count) for name, count in rows)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="'+str(height)+'" viewBox="0 0 980 '+str(height)+'" role="img" aria-labelledby="title desc">',
        '<title id="title">Départs limités / Limited starts</title>',
        '<desc id="desc">'+html.escape(description)+'. Aucun meilleur départ / No best start.</desc>',
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="sans-serif" font-size="17" fill="#17212b">',
        '<text x="24" y="34">20 paires conservées / 20 retained pairs; deux primaires / two primaries</text>']
    for index, (name, count) in enumerate(rows):
        parts.append('<text x="24" y="'+str(78+38*index)+'">'+html.escape(name)+': '+str(count)+'</text>')
    return '\n'.join(parts+['</g></svg>'])


def demo(output):
    """FR : Créer un FITS fictif et deux vrais fits de reçu, sans faux D10.
    EN: Create one synthetic FITS and two actual receipt fits, never a fake D10.
    This workshop is outside the 72-image reserved H14 bank.
    """
    h14 = _h14()
    parent = h14._parent()
    before = _profile()
    reader, engine = _load_s1(), h14._engines()
    application = h14._parent_snapshot(engine)
    started = time.monotonic()
    out = parent._new(output)
    receipt = None
    try:
        from astropy.io import fits
        shape, guide = [96, 98], dict(x=48, y=48)
        _budget(reader, shape, started)
        image = h14._render_image(shape=tuple(shape), phase=(48.2,48.4), sigma=2.1, flux=200000.,
            offsets=((-0.1,0.2),(0.2,-0.1),(0.15,0.05),(-0.2,-0.15)), noise_sigma=0., seed=None)
        path = parent._safe_local(out / 'demo.fit')
        hdu = fits.PrimaryHDU(data=image)
        hdu.header['GARSYNTH'] = True
        hdu.writeto(path, overwrite=False)
        image = None
        fit_sha = parent._sha(path)
        header = reader._read_header(path)
        if header['dimensions'] != shape or header['synthetic'] is not True:
            raise ValueError('Prélecture fictive différente. / Synthetic preflight differs.')
        _budget(reader, shape, started)
        image, descriptor = reader._read_image(path)
        if descriptor != header or list(image.shape) != shape:
            raise ValueError('Décodage fictif différent. / Synthetic decode differs.')
        problems = [dict(problem_id=label, epoch=0, label='F1', group_id=group, case_id='primary')
                    for label, group in zip(('A','B'), ('parity_00','parity_11'))]
        context = _context(engine, image, guide, problems)
        snapshot = h14._snapshot(context)
        values, xx, yy, parity, invalid, guide_array, backgrounds = context
        cases = []
        for index, problem in enumerate(problems):
            _budget(reader, shape, started)
            result = engine._fit_case(values, xx, yy, parity, invalid, guide_array, backgrounds[index],
                group=h14.GROUP_IDS.index(problem['group_id']), name='primary', radius=12, constant=False)
            h14._validate_case(result)
            if result.get('centre_native_pixels') is None or result.get('weighted_rss') is None:
                raise ValueError('Fit fictif non calculé. / Synthetic fit not computed.')
            cases.append(dict(**problem, result=result))
            h14._check_parent(engine, application)
            if h14._snapshot(context) != snapshot:
                raise ValueError('Entrée fictive modifiée. / Synthetic fit input changed.')
        frame = dict(epoch=0, local_copy=path.relative_to(parent.BENCHMARK_BASE).as_posix(),
                     sha256=fit_sha, shape_native=shape, guides={'F1': guide}, reader_descriptor=descriptor)
        receipt = dict(schema=RECEIPT_SCHEMA, input_kind='synthetic', execution_complete=True,
            source_profile=before, source_profile_after=before, historical_python_version=CURRENT_VERSION,
            frame=frame, cases=cases, sources_unchanged=True, inputs_unchanged=True,
            counts=dict(direct_parent_fits=2, native_pixel_decodes=1), no_fake_D10_ledger=True)
        def integrity():
            h14._check_parent(engine, application)
            _check_module_paths()
            if _profile() != before or parent._sha(path) != fit_sha:
                raise ValueError('Intégrité fictive modifiée. / Synthetic receipt integrity changed.')
        h14._save_completed(out, 'synthetic-receipt.json', receipt, integrity)
        receipt_path = out / 'synthetic-receipt.json'
        receipt_sha = parent._sha(receipt_path)
        plan = dict(schema='gar-real-start-probe-plan-1', input_kind='synthetic', execution_authorized=True,
            history=dict(path=receipt_path.relative_to(parent.BENCHMARK_BASE).as_posix(), sha256=receipt_sha),
            frame={key: copy.deepcopy(frame[key]) for key in ('epoch','local_copy','sha256','shape_native')},
            problems=problems, historical_python_version=CURRENT_VERSION,
            scope='two synthetic primary cases only; no registration', known_exploratory_selection=True)
        _validate_plan(plan)
        parent._write(out / 'plan.json', plan, json_document=True)
        integrity()
        if parent._sha(receipt_path) != receipt_sha:
            raise ValueError('Reçu modifié après plan. / Receipt changed after plan write.')
        return plan
    except Exception as exc:
        h14._invalidate_created(out, 'synthetic-receipt.json', receipt, exc)
        h14._write_failure(out, exc)
        raise


def probe(plan_path, *, expected_plan_sha, output):
    """FR : Vérifier le plan/historique avant tout accès à la copie FITS.
    EN: Validate plan/history before any access to the FITS copy.
    Zero/direct/history equality gates precede nonzero starts and interpretation.
    """
    h14 = _h14()
    parent = h14._parent()
    if not isinstance(expected_plan_sha, str) or not parent.SHA256.fullmatch(expected_plan_sha):
        raise ValueError('Empreinte du plan requise. / Complete plan hash required.')
    path = parent._safe_local(plan_path)
    if path.suffix.lower() != '.json':
        raise ValueError('Plan JSON requis. / JSON plan required.')
    if parent._sha(path) != expected_plan_sha.lower():
        raise ValueError('Plan modifié. / Plan hash differs.')
    plan = _validate_plan(parent._load(path))
    history_path = parent._safe_local(_relative(plan['history']['path'], ('.json',)))
    if parent._sha(history_path) != plan['history']['sha256'].lower():
        raise ValueError('Historique modifié. / Historical report hash differs.')
    history = parent._load(history_path)
    selection = _historical_context(plan, history)
    before = _profile()
    provenance = _check_provenance(history, plan, before)
    # FR : Première opération sur le chemin FITS après toutes les portes JSON.
    # EN: First FITS-path operation occurs only after all JSON prerequisite gates.
    reader, engine = _load_s1(), h14._engines()
    module_paths = _check_module_paths()
    application = h14._parent_snapshot(engine)
    started = time.monotonic()
    shape = selection['shape_native']
    resource_before = _budget(reader, shape, started)
    copy_path = parent._safe_local(_relative(plan['frame']['local_copy'], ('.fit','.fits')))
    if parent._sha(copy_path) != plan['frame']['sha256'].lower():
        raise ValueError('Copie locale modifiée. / Local copy hash differs.')
    header = reader._read_header(copy_path)
    if header != selection['reader_descriptor'] or header.get('dimensions') != shape:
        raise ValueError('Prélecture historique différente. / Historical header preflight differs.')
    _budget(reader, shape, started)
    out = parent._new(output)
    rows, controls, problem_results = [], [], []
    result = None
    decoded = False
    decode_attempted = False
    try:
        decode_attempted = True
        image, descriptor = reader._read_image(copy_path)
        decoded = True
        if descriptor != header or list(image.shape) != shape:
            raise ValueError('Descripteur ou forme changé. / Descriptor or native shape changed after preflight.')
        image_before = hashlib.sha256(image.tobytes()).hexdigest()
        context = _context(engine, image, selection['guide'], plan['problems'])
        snapshot = h14._snapshot(context)
        values, xx, yy, parity, invalid, guide, backgrounds = context
        clones, proofs = [], []
        for offset in h14.STARTS:
            function, proof = h14._clone_fit_case(engine, offset)
            clones.append(function)
            proofs.append(proof)
        progress_path = parent._safe_local(out / 'progress.jsonl')
        with progress_path.open('x', encoding='utf-8', newline='\n') as stream:
            for problem_index, problem in enumerate(plan['problems']):
                group = h14.GROUP_IDS.index(problem['group_id'])
                historical = selection['source_cases'][problem_index]
                endpoints, problem_rows = [], []
                for start_id, function in enumerate(clones):
                    _budget(reader, shape, started)
                    case = function(values, xx, yy, parity, invalid, guide, backgrounds[problem_index],
                                    group=group, name='primary', radius=12, constant=False)
                    h14._validate_case(case)
                    row = dict(problem_id=problem['problem_id'], group_id=problem['group_id'],
                        start_id=start_id, start_offset_pixels=list(h14.STARTS[start_id]), result=case)
                    rows.append(row)
                    problem_rows.append(row)
                    endpoints.append(case)
                    stream.write(json.dumps(dict(kind='clone', **row), ensure_ascii=False, allow_nan=False)+'\n')
                    stream.flush()
                    if h14._snapshot(context) != snapshot:
                        raise ValueError('Entrée du clone modifiée. / Clone input changed.')
                    h14._check_parent(engine, application)
                    if start_id == 0:
                        _budget(reader, shape, started)
                        direct = engine._fit_case(values, xx, yy, parity, invalid, guide, backgrounds[problem_index],
                                                   group=group, name='primary', radius=12, constant=False)
                        control = dict(problem_id=problem['problem_id'], result=direct,
                            historical_result=copy.deepcopy(historical),
                            matches_zero_clone=h14._equivalent(direct, case),
                            matches_historical=h14._equivalent(direct, historical),
                            zero_matches_historical=h14._equivalent(case, historical))
                        controls.append(control)
                        stream.write(json.dumps(dict(kind='direct_control', **control), ensure_ascii=False, allow_nan=False)+'\n')
                        stream.flush()
                        if not all(control[key] for key in ('matches_zero_clone','matches_historical','zero_matches_historical')):
                            raise ValueError('Porte zéro/direct/historique différente. / Zero/direct/history gate differs.')
                        if h14._snapshot(context) != snapshot:
                            raise ValueError('Entrée directe modifiée. / Direct-control input changed.')
                        h14._check_parent(engine, application)
                problem_results.append(dict(problem_id=problem['problem_id'], group_id=problem['group_id'],
                    rows=problem_rows, direct_control=controls[-1], pairs=h14._compare_endpoints(endpoints)))
        if hashlib.sha256(image.tobytes()).hexdigest() != image_before:
            raise ValueError('Plan natif modifié. / Native plane changed.')
        pair_counts = Counter(pair['category'] for problem in problem_results for pair in problem['pairs'])
        counts = dict(clone_fits=len(rows), direct_parent_controls=len(controls), problems=len(problem_results),
            pairs=sum(pair_counts.values()), native_pixel_decodes=int(decoded),
            native_pixel_decode_attempts=int(decode_attempted),
            pair_categories={name: pair_counts[name] for name in h14.PAIR_CATEGORIES},
            recorded_statuses={name: sum(row['result']['status'] == name for row in rows) for name in ('accepted','refused')},
            pairs_with_active_bounds=sum(pair['active_bounds_present'] for p in problem_results for pair in p['pairs']),
            pairs_with_limited_interpretation=sum(pair['interpretation_limited'] for p in problem_results for pair in p['pairs']))
        if [counts[key] for key in ('clone_fits','direct_parent_controls','problems','pairs','native_pixel_decodes')] != [10,2,2,20,1]:
            raise ValueError('Registre limité incomplet. / Incomplete limited ledger.')
        resource_after = _budget(reader, shape, started)
        result = dict(schema='gar-real-stellar-start-probe-1', input_kind=plan['input_kind'],
            source_profile_before=before, source_profile_after=before, historical_provenance=provenance,
            effective_module_paths=module_paths, reader_descriptor=descriptor,
            plan_sha256=expected_plan_sha.lower(), history_sha256=plan['history']['sha256'],
            frame_sha256=plan['frame']['sha256'], counts=counts, problems=problem_results, clone_proofs=proofs,
            reproduction=dict(all_zero_direct_historical_match=True),
            sources_unchanged=True, inputs_unchanged=True, parent_application_unchanged=True,
            best_start_selected=False, mean_centre_computed=False, historical_decisions_changed=False,
            old_receipts_requalified=False, D10_gates_invoked=False, D10_gates_bypassed=False,
            known_exploratory_selection=True, blind_study=False, absolute_truth_available=False,
            transform_computed=False, physical_cause_inferred=False, instrumental_precision_qualified=False,
            numeric_environment=h14._numeric_environment(), resource_before=resource_before,resource_after=resource_after)
        def integrity():
            h14._check_parent(engine, application)
            _check_module_paths()
            if (_profile() != before or parent._sha(path) != expected_plan_sha.lower()
                    or parent._sha(history_path) != plan['history']['sha256'].lower()
                    or parent._sha(copy_path) != plan['frame']['sha256'].lower()):
                raise ValueError('Source ou entrée modifiée. / Source or input changed.')
        parent._write(out / 'report.md', _report(result))
        parent._write(out / 'starts.svg', _svg(result))
        h14._save_completed(out, 'probe.json', result, integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out, 'probe.json', result, exc)
        completed = {(row['problem_id'],row['start_id']) for row in rows}
        completed_direct = {row['problem_id'] for row in controls}
        pending = [dict(problem_id=problem['problem_id'],start_id=start_id,
                        reason='probe_interrupted: '+type(exc).__name__)
                   for problem in plan['problems'] for start_id in range(5)
                   if (problem['problem_id'],start_id) not in completed]
        pending_direct = [dict(problem_id=problem['problem_id'],reason='probe_interrupted: '+type(exc).__name__)
                          for problem in plan['problems'] if problem['problem_id'] not in completed_direct]
        h14._write_failure(out, exc, completed_clone_fits=len(rows),completed_direct_controls=len(controls),
            native_pixel_decodes=int(decoded),native_pixel_decode_attempts=int(decode_attempted),
            unprocessed_cases=pending,unprocessed_direct_controls=pending_direct)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    child = commands.add_parser('demo', help='Atelier FITS fictif / Synthetic FITS workshop')
    child.add_argument('output', type=Path)
    child = commands.add_parser('probe', help='Deux primaires épinglés / Two pinned primaries')
    child.add_argument('plan', type=Path)
    child.add_argument('--expected-plan-sha', required=True)
    child.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'demo':
            demo(args.output)
        else:
            probe(args.plan, expected_plan_sha=args.expected_plan_sha, output=args.output)
        return 0
    except (ValueError, OSError, TypeError, KeyError, RecursionError, OverflowError, RuntimeError) as exc:
        print('Essai limité interrompu / Limited probe stopped: '+str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
