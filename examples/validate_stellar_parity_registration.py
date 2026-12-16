# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Réservé interne de coordonnées, séparé de la chaîne de pixels.
EN: Internal reserved coordinate contract, separate from the pixel pipeline.

Only prepare generates the published reserved recipe, after source freezing.
Development IO tests use separately declared coordinates and explicit doubles.
Prediction seals all 128 group states before comparison opens separate answers.
No star fit, image, global transform, real-image receipt or registration covariance.
"""
import argparse
import copy
from collections import Counter
import hashlib
import importlib.metadata
import importlib.util
import json
import math
import os
from pathlib import Path
import random
import stat
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_BASE = Path(os.environ.get('GAR_BENCHMARK_BASE', str(
    next((p.parent for p in ROOT.parents if p.name == 'local'), ROOT)))).absolute()
MODEL_PATH = 'examples/register_stellar_parities.py'
MODEL_SHA256 = 'dbea9018f7572e6fd32a1ddd03bcabbfa7627a1791571e250c43712baacb4c7d'
PROFILE_ID = 'stellar_parity_registration_v1'
GROUP_IDS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
TRAINING = ['F1', 'F2', 'F3']
CONTROLS = ['C1', 'C2']
LABELS = TRAINING + CONTROLS
PARENT_PINS = {
 'examples/guided_stellar_prf_by_parity.py': '7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4',
 'examples/validate_stellar_prf_by_parity_open.py': '16c6558a7651cee473ef02dce4dd7c669ca32bf5e977dda22c8b465a815ad3da',
 'src/gar/registration.py': '23828292730f324a4a06ba5b247187fd21aa1eeb01bd8e4dfda90c46d3d709da',
 'examples/guided_stellar_prf_wide_start.py': '694d795eb646ea90b1ab5a873423e590d2cb5c977fd4ffb5a3413dfdfb2ff1a6'}
TIME_LIMIT_SECONDS = 600
CRITERIA = dict(A_nonreference_groups_expected=28, A_nonreference_epochs_expected=7,
 A_maximum_true_probe_error_pixels=.5, B_E3_group_01_refused=True,
 C_group_10_unavailable_epochs=8, D_group_11_unavailable_epochs=8,
 E0_not_independent=True, A_C1_extrapolated=False, A_C2_extrapolated=True)


def _sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024**2), b''):
            h.update(block)
    return h.hexdigest()


def _safe_local(path):
    """FR : Refuser traversée, lien et point de réanalyse avant toute lecture.
    EN: Refuse traversal, links and reparse points before artifact access.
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


def _save(path, value):
    path = _safe_local(path)
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)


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


def _exact(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return set(a) == set(b) and all(_exact(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(_exact(x, y) for x, y in zip(a, b))
    return a == b


def _new(output):
    out = _safe_local(output)
    if out.exists():
        raise ValueError('Sortie déjà présente. / Output already exists.')
    out.mkdir(parents=True, exist_ok=False)
    return out


def _pin(base, pin):
    if not isinstance(pin, dict) or set(pin) != {'path', 'sha256'}:
        raise ValueError('Empreinte invalide. / Invalid evidence pin.')
    relative = Path(pin['path'])
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Chemin relatif requis. / Relative path required.')
    path = _safe_local(base / relative)
    if _sha(path) != pin['sha256']:
        raise ValueError('Artefact modifié. / Changed artifact: ' + relative.as_posix())
    return path


def _profile():
    """FR : Provenance des sources et de NumPy, sans importer de calculateur.
    EN: Hash source and NumPy code files without importing a numerical module.
    """
    for name, expected in {MODEL_PATH: MODEL_SHA256, **PARENT_PINS}.items():
        if _sha(ROOT/name) != expected:
            raise ValueError('Source figée différente. / Frozen source differs: '+name)
    sources = {name: _sha(ROOT/name) for name in [MODEL_PATH, *PARENT_PINS,
        'examples/validate_stellar_parity_registration.py']}
    distribution = importlib.metadata.distribution('numpy')
    digest, count = hashlib.sha256(), 0
    for entry in sorted(distribution.files or (), key=str):
        if Path(entry).suffix.lower() not in ('.py', '.pyd', '.so', '.dll'):
            continue
        digest.update(str(entry).encode('utf-8')+b'\0')
        digest.update(_sha(distribution.locate_file(entry)).encode('ascii')+b'\n')
        count += 1
    if not count:
        raise ValueError('NumPy sans code. / NumPy code files missing.')
    return dict(sources=sources, libraries={'numpy': dict(version=distribution.version,
        code_files=count, code_sha256=digest.hexdigest())}, python=sys.version)


def _ids():
    return [f'{scenario}-E{epoch}' for scenario in 'ABCD' for epoch in range(8)]


def build_specification():
    """FR : Décrire la recette publiée, sans générer une coordonnée bruitée.
    EN: Describe the published recipe without generating noisy coordinates.
    Development tests replace this metadata with their own explicit fixtures.
    """
    return dict(schema='gar-parity-registration-specification-1', seed=2026121610,
        scenes=list('ABCD'), epochs=8, group_ids=list(GROUP_IDS),
        training_labels=list(TRAINING), control_labels=list(CONTROLS), noise_sigma_pixels=.03,
        anchors={'F1':[60.2,60.4], 'F2':[330.5,65.6], 'F3':[190.7,335.8],
                 'C1':[120.2,160.3], 'C2':[336.4,300.9]},
        offsets={'F1':[[-.6,.3],[.8,-.4],[.2,.7],[-.4,-.6]],
                 'F2':[[.4,-.2],[-.7,.5],[.6,.1],[-.2,-.8]],
                 'F3':[[-.3,-.5],[.5,.6],[-.8,.2],[.7,-.1]],
                 'C1':[[.2,.4],[-.6,-.3],[.3,-.7],[-.5,.8]],
                 'C2':[[-.7,.1],[.4,-.6],[-.1,.5],[.8,.3]]},
        angles_degrees=[0,.18,-.27,.39,-.44,.31,-.56,.47],
        translations=[[0,0],[1.3,-1.8],[-2.4,2.7],[3.2,1.1],[-2.9,-2.1],
                      [2.4,3.6],[-3.6,1.7],[4.1,-2.8]],
        group_angle_degrees=.12, group_translation=[-.7,.6],
        B_fault=dict(group='parity_01',epoch=3,label='C2',offset=[6,-4]),
        C_fault=dict(group='parity_10',label='F2',reference_accepted=False),
        D_fault=dict(group='parity_11',training=[[70,180],[190,180],[310,180]]),
        criteria=dict(CRITERIA), coordinate_only=True, parameters_known_to_generator=True)


def _apply(rotation, translation, point):
    return [sum(rotation[i][j]*point[j] for j in range(2))+translation[i] for i in range(2)]


def _expected(scenario, epoch, group_id):
    if (scenario == 'C' and group_id == 'parity_10') or (scenario == 'D' and group_id == 'parity_11'):
        return 'unavailable'
    if scenario == 'B' and epoch == 3 and group_id == 'parity_01':
        return 'refused'
    return 'accepted'


def generate_reserved(specification):
    """FR : Fabriquer le réservé seulement lors de prepare, après gel publié.
    EN: Fabricate reserved coordinates only in prepare after published freezing.
    Never call this function in development tests, including IO tests.
    """
    if not _exact(specification, build_specification()):
        raise ValueError('Recette différente. / Specification differs.')
    entries, answers = [], []
    for scene_index, scenario in enumerate('ABCD'):
        true_reference, reference = {}, {}
        for q, group_id in enumerate(GROUP_IDS):
            true_reference[group_id], reference[group_id] = {}, {}
            for i, label in enumerate(LABELS):
                point = [specification['anchors'][label][j]+specification['offsets'][label][q][j] for j in range(2)]
                if scenario == 'D' and q == 3 and i < 3:
                    point = list(specification['D_fault']['training'][i])
                true_reference[group_id][label] = point
                rng = random.Random(specification['seed']+1000*scene_index+100*q+i)
                measured = [point[0]+rng.gauss(0,.03), point[1]+rng.gauss(0,.03)]
                reference[group_id][label] = dict(accepted=not(scenario == 'C' and q == 2 and label == 'F2'),
                                                  centre_native_pixels=measured)
        for epoch in range(8):
            current, truth_groups = {}, {}
            for q, group_id in enumerate(GROUP_IDS):
                angle = math.radians(specification['angles_degrees'][epoch]+.12*q*epoch/7)
                cosine, sine = math.cos(angle), math.sin(angle)
                rotation = [[cosine,-sine],[sine,cosine]]
                translation = [specification['translations'][epoch][j]+[-.7,.6][j]*q*epoch/7 for j in range(2)]
                inverse = [[cosine,sine],[-sine,cosine]]
                inverse_translation = [-v for v in _apply(inverse,[0.,0.],translation)]
                current[group_id], true_current = {}, {}
                for i, label in enumerate(LABELS):
                    point = _apply(rotation,translation,true_reference[group_id][label])
                    true_current[label] = point
                    rng = random.Random(specification['seed']+1000*scene_index+100*q+10*epoch+i)
                    measured = [point[0]+rng.gauss(0,.03), point[1]+rng.gauss(0,.03)]
                    if scenario == 'B' and q == 1 and epoch == 3 and label == 'C2':
                        measured = [measured[0]+6,measured[1]-4]
                    current[group_id][label] = dict(accepted=True,centre_native_pixels=measured)
                if epoch == 0:
                    current[group_id] = copy.deepcopy(reference[group_id])
                truth_groups[group_id] = dict(reference_true=copy.deepcopy(true_reference[group_id]),
                    current_true=true_current, inverse_R=inverse, inverse_T=inverse_translation,
                    expected_status=_expected(scenario,epoch,group_id))
            case_id = f'{scenario}-E{epoch}'
            entries.append(dict(case_id=case_id,scenario=scenario,epoch=epoch,is_reference=epoch == 0,
                                current=current,reference=copy.deepcopy(reference)))
            answers.append(dict(case_id=case_id,groups=truth_groups,
                expected_epoch_accepted=all(g['expected_status'] == 'accepted' for g in truth_groups.values())))
    return entries, dict(schema='gar-parity-registration-truth-1',cases=answers)


def _validate_case(document, case_id):
    scenario, epoch = case_id[0], int(case_id[-1])
    if (not isinstance(document, dict) or set(document) != {'case_id','scenario','epoch','is_reference','current','reference'}
            or document['case_id'] != case_id or document['scenario'] != scenario
            or type(document['epoch']) is not int or document['epoch'] != epoch
            or type(document['is_reference']) is not bool or document['is_reference'] != (epoch == 0)
            or not isinstance(document['current'],dict) or not isinstance(document['reference'],dict)):
        raise ValueError('Entrée de coordonnées invalide. / Invalid coordinate entry.')


def _validate_manifest(manifest, base):
    """FR : Contrôler la liste complète, sans ouvrir les réponses réservées.
    EN: Check the entire input ledger without opening reserved answers.
    """
    if (manifest.get('schema') != 'gar-parity-registration-manifest-1' or manifest.get('complete') is not True
            or not _exact(manifest.get('criteria'),CRITERIA)
            or manifest.get('training_labels') != TRAINING or manifest.get('control_labels') != CONTROLS
            or not isinstance(manifest.get('cases'),list) or [r.get('case_id') for r in manifest['cases']] != _ids()):
        raise ValueError('Manifeste incomplet/différent. / Incomplete or different manifest.')
    if any(not isinstance(manifest.get(key),dict) or manifest[key].get('path') != key+'.json'
           for key in ('specification','truth')):
        raise ValueError('Chemins de preuves différents. / Evidence paths differ.')
    if not _exact(_load(_pin(base,manifest['specification'])),build_specification()):
        raise ValueError('Spécification différente. / Specification differs.')
    references = {}
    for row in manifest['cases']:
        if set(row) != {'case_id','path','sha256'} or row['path'] != 'cases/'+row['case_id']+'.json':
            raise ValueError('Chemin de cas différent. / Case path differs.')
        document = _load(_pin(base,dict(path=row['path'],sha256=row['sha256'])))
        _validate_case(document,row['case_id'])
        scenario = document['scenario']
        if scenario in references and not _exact(references[scenario],document['reference']):
            raise ValueError('Référence changée entre époques. / Reference differs between epochs.')
        references[scenario] = document['reference']


def prepare(output):
    """FR : Préparer les coordonnées après publication, jamais pendant les tests.
    EN: Prepare coordinates after publication, never during development tests.
    """
    before = _profile()
    out = _new(output)
    specification = build_specification()
    _save(out/'specification.json',specification)
    rows = []
    try:
        entries, answers = generate_reserved(specification)
        (out/'cases').mkdir()
        for document in entries:
            relative = 'cases/'+document['case_id']+'.json'
            _save(out/relative,document)
            rows.append(dict(case_id=document['case_id'],path=relative,sha256=_sha(out/relative)))
        _save(out/'truth.json',answers)
        if not _exact(before,_profile()):
            raise ValueError('Sources modifiées pendant préparation. / Sources changed during preparation.')
        manifest = dict(schema='gar-parity-registration-manifest-1',complete=True,exit_code=0,
            criteria=dict(CRITERIA),training_labels=list(TRAINING),control_labels=list(CONTROLS),
            source_profile=before,cases=rows,specification=dict(path='specification.json',sha256=_sha(out/'specification.json')),
            truth=dict(path='truth.json',sha256=_sha(out/'truth.json')))
        _validate_manifest(manifest,out)
        _save(out/'manifest.json',manifest)
        return manifest
    except Exception as exc:
        _save(out/'failure.json',dict(complete=False,exit_code=2,stage='prepare',
            completed_case_ids=[r['case_id'] for r in rows],error=type(exc).__name__+': '+str(exc)))
        raise


def _engine():
    if _sha(ROOT/MODEL_PATH) != MODEL_SHA256:
        raise ValueError('Recalage modifié. / Registration source changed.')
    spec = importlib.util.spec_from_file_location('_gar_parity_registration_frozen',ROOT/MODEL_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _finite_vector(value, size):
    return isinstance(value,list) and len(value) == size and all(type(v) in (int,float) and math.isfinite(v) for v in value)


def _validate_result(result):
    flags = ('global_transform_defined','formal_registration_covariance_available','intergroup_covariance_available',
             'pixel_pipeline_qualified','real_images_authorized','identities_confirmed','motion_validated')
    if (not isinstance(result,dict) or result.get('profile_id') != PROFILE_ID
            or type(result.get('accepted')) is not bool or any(result.get(k) is not False for k in flags)
            or any(k in result for k in ('R','T')) or not isinstance(result.get('groups'),list)
            or [g.get('group_id') for g in result['groups']] != list(GROUP_IDS)):
        raise ValueError('Contrat de recalage incomplet. / Incomplete registration contract.')
    for group in result['groups']:
        accepted, status = group.get('accepted'), group.get('status')
        if (type(accepted) is not bool or status not in ('accepted','refused','unavailable')
                or accepted != (status == 'accepted') or not isinstance(group.get('refusal_reasons'),list)
                or bool(group['refusal_reasons']) == accepted
                or any(group.get(k) is not False for k in flags[1:])):
            raise ValueError('État de groupe incohérent. / Inconsistent group state.')
        rotation,translation = group.get('R'),group.get('T')
        if status == 'unavailable':
            if rotation is not None or translation is not None or group.get('controls') != []:
                raise ValueError('Transformation indisponible exposée. / Unavailable transform exposed.')
        else:
            if (not isinstance(rotation,list) or len(rotation) != 2
                    or not all(_finite_vector(line,2) for line in rotation) or not _finite_vector(translation,2)
                    or not isinstance(group.get('controls'),list)
                    or [v.get('label') for v in group['controls']] != CONTROLS):
                raise ValueError('Transformation/contrôles incomplets. / Incomplete transform or controls.')
            for control in group['controls']:
                if (not _finite_vector(control.get('residual_vector_pixels'),2)
                        or type(control.get('residual_pixels')) not in (int,float)
                        or not math.isfinite(control['residual_pixels']) or control['residual_pixels'] < 0
                        or type(control.get('extrapolated')) is not bool
                        or not _finite_vector(control.get('reference_triangle_barycentric'),3)
                        or type(control.get('independent_test')) is not bool):
                    raise ValueError('Contrôle invalide. / Invalid control.')
        if type(group.get('independent_control_test_performed')) is not bool or type(group.get('reference_identity_by_definition')) is not bool:
            raise ValueError('Statut E0 incomplet. / Incomplete E0 status.')
    if result.get('status') != ('accepted' if result['accepted'] else 'refused') or result['accepted'] != all(g['accepted'] for g in result['groups']):
        raise ValueError('Bilan incohérent. / Inconsistent epoch verdict.')


def predict(manifest_path, output):
    path = _safe_local(manifest_path)
    manifest_sha,manifest = _sha(path),_load(path)
    _validate_manifest(manifest,path.parent)
    before = _profile()
    if not _exact(before,manifest['source_profile']):
        raise ValueError('Profil de source différent. / Source profile differs.')
    engine = _engine()
    out = _new(output)
    results,errors = [],[]
    started = time.monotonic()
    try:
        for row in manifest['cases']:
            if time.monotonic()-started > TIME_LIMIT_SECONDS:
                raise RuntimeError('Budget dépassé. / Time budget exceeded.')
            case = _load(_pin(path.parent,dict(path=row['path'],sha256=row['sha256'])))
            registered = engine.register_epoch(case['current'],case['reference'],training_labels=TRAINING,
                                               control_labels=CONTROLS,is_reference=case['is_reference'])
            _validate_result(registered)
            results.append(dict(case_id=row['case_id'],registration=registered))
            _save(out/f'progress-{len(results):02d}.json',dict(complete=False,results=results))
    except Exception as exc:
        errors.append(type(exc).__name__+': '+str(exc))
    try:
        after = _profile()
        _validate_manifest(manifest,path.parent)
        inputs_unchanged,sources_unchanged = _sha(path) == manifest_sha,_exact(before,after)
    except Exception as exc:
        after = None
        inputs_unchanged = sources_unchanged = False
        errors.append(type(exc).__name__+': '+str(exc))
    complete = len(results) == 32 and not errors and inputs_unchanged and sources_unchanged
    report = dict(schema='gar-parity-registration-predictions-1',complete=complete,exit_code=0 if complete else 2,
        results=results,errors=errors,manifest_sha256=manifest_sha,source_profile_before=before,
        source_profile_after=after,parameters=engine.PARAMETERS,inputs_unchanged=inputs_unchanged,
        sources_unchanged=sources_unchanged,elapsed_seconds=time.monotonic()-started,
        pixel_pipeline_qualified=False,real_images_authorized=False)
    _save(out/'predictions.json',report)
    _save(out/'prediction-seal.json',dict(predictions_sha256=_sha(out/'predictions.json'),
        case_ids=[r['case_id'] for r in results],manifest_sha256=manifest_sha,complete=complete))
    return report


def _validate_truth(truth):
    if (truth.get('schema') != 'gar-parity-registration-truth-1' or not isinstance(truth.get('cases'),list)
            or [row.get('case_id') for row in truth['cases']] != _ids()):
        raise ValueError('Réponses incomplètes. / Incomplete answers.')
    for row in truth['cases']:
        scenario,epoch = row['case_id'][0],int(row['case_id'][-1])
        if set(row.get('groups',{})) != set(GROUP_IDS):
            raise ValueError('Groupes de réponse incomplets. / Incomplete answer groups.')
        for group_id,group in row['groups'].items():
            for side in ('reference_true','current_true'):
                points = group.get(side)
                if not isinstance(points,dict) or set(points) != set(LABELS) or not all(_finite_vector(v,2) for v in points.values()):
                    raise ValueError('Positions vraies invalides. / Invalid true positions.')
            if (group.get('expected_status') != _expected(scenario,epoch,group_id)
                    or not isinstance(group.get('inverse_R'),list) or len(group['inverse_R']) != 2
                    or not all(_finite_vector(v,2) for v in group['inverse_R'])
                    or not _finite_vector(group.get('inverse_T'),2)):
                raise ValueError('État/inverse de réponse invalide. / Invalid answer state or inverse.')
        expected = all(g['expected_status'] == 'accepted' for g in row['groups'].values())
        if type(row.get('expected_epoch_accepted')) is not bool or row['expected_epoch_accepted'] != expected:
            raise ValueError('Bilan attendu incohérent. / Inconsistent expected epoch verdict.')


def compare(manifest_path, prediction_path, output):
    """FR : Évaluer les coordonnées après vérification du journal scellé.
    EN: Assess coordinates after verifying the complete sealed prediction ledger.
    A complete failed target report returns 2; it never qualifies the pixel chain.
    """
    manifest_path,prediction_path = _safe_local(manifest_path),_safe_local(prediction_path)
    seal_path = _safe_local(prediction_path.parent/'prediction-seal.json')
    manifest_sha,seal_sha = _sha(manifest_path),_sha(seal_path)
    seal = _load(seal_path)
    if (seal.get('complete') is not True or seal.get('case_ids') != _ids()
            or seal.get('predictions_sha256') != _sha(prediction_path)
            or seal.get('manifest_sha256') != manifest_sha):
        raise ValueError('Sceau incomplet/modifié. / Incomplete or changed prediction seal.')
    predictions = _load(prediction_path)
    if (predictions.get('complete') is not True or predictions.get('exit_code') != 0
            or predictions.get('inputs_unchanged') is not True or predictions.get('sources_unchanged') is not True
            or predictions.get('manifest_sha256') != manifest_sha
            or [r.get('case_id') for r in predictions.get('results',[])] != _ids()):
        raise ValueError('Prédictions incomplètes. / Incomplete predictions.')
    for row in predictions['results']:
        _validate_result(row['registration'])
    manifest = _load(manifest_path)
    _validate_manifest(manifest,manifest_path.parent)
    current = _profile()
    if not all(_exact(current,candidate) for candidate in (manifest['source_profile'],
            predictions['source_profile_before'],predictions['source_profile_after'])):
        raise ValueError('Source différente avant comparaison. / Source differs before comparison.')
    # FR : Le journal complet est scellé ; seulement maintenant ouvrir truth.
    # EN: The complete ledger is sealed; only now open the separate answer file.
    truth = _load(_pin(manifest_path.parent,manifest['truth']))
    _validate_truth(truth)
    out = _new(output)
    rows,states,scenario_summaries = [],Counter(),{}
    a_errors,expected_states_match,e0_valid,extrapolation_valid = [],True,True,True
    reference_identities = 0
    for answer,prediction in zip(truth['cases'],predictions['results']):
        case_id = prediction['case_id']
        scenario,epoch = case_id[0],int(case_id[-1])
        registration = prediction['registration']
        groups = []
        expected_states_match &= registration['accepted'] == answer['expected_epoch_accepted']
        for group in registration['groups']:
            true_group = answer['groups'][group['group_id']]
            states[group['status']] += 1
            expected_states_match &= group['status'] == true_group['expected_status']
            probe_errors = None
            if group['R'] is not None:
                probe_errors = {label: math.dist(_apply(group['R'],group['T'],true_group['current_true'][label]),
                                                 true_group['reference_true'][label]) for label in LABELS}
                if scenario == 'A' and epoch > 0:
                    a_errors.extend(probe_errors.values())
            if epoch == 0 and group['accepted']:
                reference_identities += 1
                e0_valid &= (group['R'] == [[1.,0.],[0.,1.]] and group['T'] == [0.,0.]
                    and group['reference_identity_by_definition'] is True
                    and group['independent_control_test_performed'] is False
                    and all(v['independent_test'] is False for v in group['controls']))
            if scenario == 'A':
                extrapolation_valid &= ([v['extrapolated'] for v in group['controls']] == [False,True])
            groups.append(dict(group, true_probe_errors_pixels=probe_errors))
        rows.append(dict(case_id=case_id,scenario=scenario,epoch=epoch,accepted=registration['accepted'],groups=groups))
        summary = scenario_summaries.setdefault(scenario,dict(epochs=0,accepted_epochs=0,accepted_groups=0,
                                                              refused_groups=0,unavailable_groups=0))
        summary['epochs'] += 1
        summary['accepted_epochs'] += int(registration['accepted'])
        summary['accepted_groups'] += sum(g['accepted'] for g in groups)
        summary['refused_groups'] += sum(g['status'] == 'refused' for g in groups)
        summary['unavailable_groups'] += sum(g['status'] == 'unavailable' for g in groups)
    by_id = {r['case_id']:r for r in rows}
    a_nonreference = [by_id[f'A-E{k}'] for k in range(1,8)]
    a_groups = sum(g['accepted'] for r in a_nonreference for g in r['groups'])
    a_epochs = sum(r['accepted'] for r in a_nonreference)
    b = by_id['B-E3']
    b_bad = b['groups'][1]
    b_ok = (b_bad['accepted'] is False and b_bad['status'] == 'refused'
            and 'control_residual_exceeded' in b_bad['refusal_reasons']
            and all(g['accepted'] for i,g in enumerate(b['groups']) if i != 1) and b['accepted'] is False)
    blocked = {}
    for scenario,index,reason in [('C',2,'reference_stellar_profiles_not_accepted'),
                                   ('D',3,'insufficient_reference_training_triangle_height')]:
        blocked[scenario] = all(by_id[f'{scenario}-E{k}']['groups'][index]['status'] == 'unavailable'
            and by_id[f'{scenario}-E{k}']['groups'][index]['R'] is None
            and by_id[f'{scenario}-E{k}']['groups'][index]['T'] is None
            and reason in by_id[f'{scenario}-E{k}']['groups'][index]['refusal_reasons']
            and all(g['accepted'] for i,g in enumerate(by_id[f'{scenario}-E{k}']['groups']) if i != index)
            and not by_id[f'{scenario}-E{k}']['accepted'] for k in range(8))
    maximum = max(a_errors,default=None)
    checks = dict(A_groups=a_groups == 28,A_epochs=a_epochs == 7,
        A_true_probe_error=len(a_errors) == 140 and maximum is not None and maximum <= .5,
        B_control_refused_others_preserved=b_ok,C_reference_blocked=blocked['C'],D_geometry_blocked=blocked['D'],
        E0_identity_not_independent=bool(e0_valid) and reference_identities == 14,A_extrapolation_flags=bool(extrapolation_valid),
        all_expected_states_match=bool(expected_states_match))
    passed = all(checks.values())
    report = dict(schema='gar-parity-registration-comparison-1',complete=True,exit_code=0 if passed else 2,
        coordinate_targets_passed=passed,target_checks=checks,criteria=dict(CRITERIA),case_count=32,
        group_state_count=128,state_counts=dict(states),scenario_summaries=scenario_summaries,
        A_nonreference_accepted_groups=a_groups,A_nonreference_accepted_epochs=a_epochs,
        A_true_probe_count=len(a_errors),A_maximum_true_probe_error_pixels=maximum,results=rows,
        E0_valid_reference_identities=reference_identities,
        source_profile=current,manifest_sha256=manifest_sha,predictions_sha256=_sha(prediction_path),
        prediction_seal_sha256=seal_sha,pixel_pipeline_qualified=False,real_images_authorized=False,
        global_transform_defined=False,formal_registration_covariance_available=False,
        intergroup_covariance_available=False,identities_confirmed=False,motion_validated=False,
        coordinate_contract_only=True,external_scientific_certification=False)
    final_profile = _profile()
    _validate_manifest(manifest,manifest_path.parent)
    _pin(manifest_path.parent,manifest['truth'])
    if (_sha(manifest_path) != manifest_sha or _sha(prediction_path) != seal['predictions_sha256']
            or _sha(seal_path) != seal_sha or not _exact(current,final_profile)):
        raise ValueError('Intégrité finale refusée. / Final integrity check failed.')
    _save(out/'comparison.json',report)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command',required=True)
    command = commands.add_parser('prepare')
    command.add_argument('output')
    for name in ('predict','compare'):
        command = commands.add_parser(name)
        command.add_argument('manifest')
        command.add_argument('--output',required=True)
        if name == 'compare':
            command.add_argument('--predictions',required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'prepare':
            result = prepare(args.output)
        elif args.command == 'predict':
            result = predict(args.manifest,args.output)
        else:
            result = compare(args.manifest,args.predictions,args.output)
        print(json.dumps(dict(command=args.command,exit_code=result['exit_code']),ensure_ascii=False))
        return result['exit_code']
    except Exception as exc:
        print(type(exc).__name__+': '+str(exc),file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
