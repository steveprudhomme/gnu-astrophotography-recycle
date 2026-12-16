# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Gardes IO sur d'autres coordonnées déclarées, jamais le réservé.
EN: IO guards use other declared coordinates, never the reserved generator.
The explicit doubles below prove no registration accuracy or pixel recovery.
"""
import copy
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import random
import socket
from types import SimpleNamespace
import uuid

import pytest

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/parity-registration-test-evidence')))
GROUPS = ('parity_00','parity_01','parity_10','parity_11')
LABELS = ('F1','F2','F3','C1','C2')
POINTS = [[-40.,-25.],[130.,-20.],[15.,190.],[20.,40.],[195.,180.]]


def _save(path,document):
    Path(path).write_text(json.dumps(document,allow_nan=False,indent=2)+'\n',encoding='utf-8')


def _load(path):return json.loads(Path(path).read_text(encoding='utf-8'))


def _sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _double(current,reference,*,training_labels,control_labels,is_reference=False):
    """FR : États simulés explicites ; aucun SVD ou ajustement n'est exécuté.
    EN: Explicit simulated states; no SVD or fit is executed in this double.
    """
    groups = []
    for group_id in GROUPS:
        ref,cur = reference[group_id],current[group_id]
        false_reference = not all(v['accepted'] for v in ref.values())
        flat = len({ref[label]['centre_native_pixels'][1] for label in training_labels}) == 1
        blocked = false_reference or flat
        controls = []
        if not blocked:
            for label in control_labels:
                delta = [cur[label]['centre_native_pixels'][i]-ref[label]['centre_native_pixels'][i] for i in range(2)]
                controls.append(dict(label=label,residual_vector_pixels=delta,residual_pixels=math.hypot(*delta),
                    extrapolated=label == 'C2',reference_triangle_barycentric=[-.2,.7,.5] if label == 'C2' else [.3,.3,.4],
                    independent_test=not is_reference))
        bad_control = any(c['residual_pixels'] > 1.5 for c in controls)
        accepted = not blocked and not bad_control
        reasons = (['reference_stellar_profiles_not_accepted'] if false_reference else
                   ['insufficient_reference_training_triangle_height'] if flat else
                   ['control_residual_exceeded'] if bad_control else [])
        groups.append(dict(group_id=group_id,accepted=accepted,status='unavailable' if blocked else 'accepted' if accepted else 'refused',
            refusal_reasons=reasons,R=None if blocked else [[1.,0.],[0.,1.]],T=None if blocked else [0.,0.],
            training_rms_pixels=None if blocked else 0.,controls=controls,
            independent_control_test_performed=not blocked and not is_reference,
            reference_identity_by_definition=not blocked and is_reference,
            formal_registration_covariance_available=False,intergroup_covariance_available=False,
            identities_confirmed=False,motion_validated=False,pixel_pipeline_qualified=False,real_images_authorized=False))
    accepted = all(g['accepted'] for g in groups)
    return dict(profile_id='stellar_parity_registration_v1',groups=groups,accepted=accepted,
        status='accepted' if accepted else 'refused',refusal_reasons=[] if accepted else ['one_or_more_groups_refused_or_unavailable'],
        global_transform_defined=False,formal_registration_covariance_available=False,intergroup_covariance_available=False,
        pixel_pipeline_qualified=False,real_images_authorized=False,identities_confirmed=False,motion_validated=False)


@pytest.fixture
def workspace():
    base = PRIVATE/'fixtures'/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


@pytest.fixture
def driver(monkeypatch,workspace):
    def forbidden(*args,**kwargs):raise AssertionError('Forbidden network or reserved generation during development tests')
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(workspace))
    spec = importlib.util.spec_from_file_location('_test_parity_registration_validation',ROOT/'examples/validate_stellar_parity_registration.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    # FR : Le vrai générateur est interdit, même par un appel transitif.
    # EN: Forbid the real generator, including any indirect validation call.
    monkeypatch.setattr(module,'generate_reserved',forbidden)
    monkeypatch.setattr(module,'build_specification',lambda: dict(schema='explicit-io-double-only',
        seed=2026121699,coordinates_are_not_reserved=True))
    provenance = dict(sources={'io-double-only': 'a'*64},libraries={'io-double':dict(version='test')})
    monkeypatch.setattr(module,'_profile',lambda: copy.deepcopy(provenance))
    engine = SimpleNamespace(PARAMETERS=dict(profile_id='stellar_parity_registration_v1'),register_epoch=_double)
    monkeypatch.setattr(module,'_engine',lambda:engine)
    return module


@pytest.fixture
def prepared(driver,workspace):
    """FR : Écrire manuellement d'autres coordonnées ; aucun prepare réservé.
    EN: Hand-write different coordinates; never call reserved prepare.
    Only case IDs/expected state patterns follow the public contract.
    """
    out = workspace/'local/manual-io-inputs'
    (out/'cases').mkdir(parents=True)
    rows,answers = [],[]
    for scenario_index,scenario in enumerate('ABCD'):
        reference = {}
        for q,group_id in enumerate(GROUPS):
            reference[group_id] = {}
            rng = random.Random(2026121699+q)
            for i,label in enumerate(LABELS):
                point = [POINTS[i][0]+2*q+10000*scenario_index+rng.uniform(-.01,.01),POINTS[i][1]-3*q]
                if scenario == 'D' and q == 3 and i < 3:point[1] = 5.
                reference[group_id][label] = dict(accepted=not(scenario == 'C' and q == 2 and label == 'F2'),centre_native_pixels=point)
        for epoch in range(8):
            current = copy.deepcopy(reference)
            if scenario == 'B' and epoch == 3:
                current['parity_01']['C2']['centre_native_pixels'][0] += 8.
                current['parity_01']['C2']['centre_native_pixels'][1] -= 3.
            case_id = f'{scenario}-E{epoch}'
            document = dict(case_id=case_id,scenario=scenario,epoch=epoch,is_reference=epoch == 0,
                            current=current,reference=copy.deepcopy(reference))
            path = out/'cases'/f'{case_id}.json'
            _save(path,document)
            rows.append(dict(case_id=case_id,path='cases/'+case_id+'.json',sha256=_sha(path)))
            groups = {}
            for q,group_id in enumerate(GROUPS):
                status = 'unavailable' if (scenario == 'C' and q == 2) or (scenario == 'D' and q == 3) else 'refused' if scenario == 'B' and q == 1 and epoch == 3 else 'accepted'
                truth_points = {label:list(row['centre_native_pixels']) for label,row in reference[group_id].items()}
                groups[group_id] = dict(reference_true=truth_points,current_true=copy.deepcopy(truth_points),
                    inverse_R=[[1.,0.],[0.,1.]],inverse_T=[0.,0.],expected_status=status)
            answers.append(dict(case_id=case_id,groups=groups,expected_epoch_accepted=all(g['expected_status'] == 'accepted' for g in groups.values())))
    _save(out/'specification.json',driver.build_specification())
    _save(out/'truth.json',dict(schema='gar-parity-registration-truth-1',cases=answers))
    manifest = dict(schema='gar-parity-registration-manifest-1',complete=True,criteria=dict(driver.CRITERIA),
        training_labels=['F1','F2','F3'],control_labels=['C1','C2'],cases=rows,source_profile=driver._profile(),
        specification=dict(path='specification.json',sha256=_sha(out/'specification.json')),
        truth=dict(path='truth.json',sha256=_sha(out/'truth.json')),exit_code=0)
    _save(out/'manifest.json',manifest)
    return out/'manifest.json',manifest


@pytest.fixture
def predicted(driver,prepared,workspace):
    path,_ = prepared
    output = workspace/'local/predictions'
    result = driver.predict(path,output)
    assert result['complete'] is True and result['exit_code'] == 0
    return output/'predictions.json',result


def test_predict_seals_32_calls_and_128_states_without_answer_or_generator_access(driver,prepared,workspace,monkeypatch):
    path,manifest = prepared
    reader,calls = driver._load,[]
    def guarded(filename):
        assert Path(filename) != path.parent/'truth.json','Prediction opened separate answers'
        return reader(filename)
    monkeypatch.setattr(driver,'_load',guarded)
    def registered(*args,**kwargs):
        calls.append(kwargs)
        return _double(*args,**kwargs)
    driver._engine().register_epoch = registered
    output = workspace/'local/once'
    result = driver.predict(path,output)
    assert result['complete'] is True and result['exit_code'] == 0 and len(calls) == 32
    assert sum(len(r['registration']['groups']) for r in result['results']) == 128
    assert len(list(output.glob('progress-*.json'))) == 32
    assert sum(c['is_reference'] for c in calls) == 4
    seal = _load(output/'prediction-seal.json')
    assert seal['case_ids'] == [r['case_id'] for r in manifest['cases']]
    assert seal['predictions_sha256'] == _sha(output/'predictions.json') and seal['complete'] is True


def test_coordinate_targets_from_manual_doubles_never_qualify_pixels(driver,prepared,predicted,workspace):
    path,_ = prepared
    prediction,_ = predicted
    report = driver.compare(path,prediction,workspace/'local/comparison')
    assert report['complete'] is report['coordinate_targets_passed'] is True and report['exit_code'] == 0
    assert report['state_counts'] == dict(accepted=111,refused=1,unavailable=16)
    assert report['A_nonreference_accepted_groups'] == 28 and report['A_nonreference_accepted_epochs'] == 7
    assert report['A_true_probe_count'] == 140 and report['A_maximum_true_probe_error_pixels'] == 0.
    assert report['pixel_pipeline_qualified'] is report['real_images_authorized'] is report['global_transform_defined'] is False


def test_complete_wrong_coordinate_target_retains_report_and_returns_two(driver,prepared,workspace):
    path,_ = prepared
    def wrong(*args,**kwargs):
        result = _double(*args,**kwargs)
        if not kwargs['is_reference']:
            for group in result['groups']:
                if group['R'] is not None:group['T'] = [2.,0.]
        return result
    driver._engine().register_epoch = wrong
    output = workspace/'local/wrong-prediction'
    assert driver.predict(path,output)['complete'] is True
    report = driver.compare(path,output/'predictions.json',workspace/'local/failed-target')
    assert report['complete'] is True and report['coordinate_targets_passed'] is False and report['exit_code'] == 2
    assert report['target_checks']['A_true_probe_error'] is False
    assert _load(workspace/'local/failed-target/comparison.json') == report


@pytest.mark.parametrize('fault',['case','specification','source','short_ledger','role','reference_changed'])
def test_preflight_changes_stop_before_any_registration(driver,prepared,workspace,monkeypatch,fault):
    path,manifest = prepared
    if fault == 'source':monkeypatch.setattr(driver,'_profile',lambda:dict(sources={},libraries={}))
    elif fault == 'short_ledger':
        manifest['cases'].pop();_save(path,manifest)
    elif fault == 'role':
        manifest['control_labels'][0] = 'F1';_save(path,manifest)
    elif fault == 'reference_changed':
        row = manifest['cases'][1];case_path = path.parent/row['path'];document = _load(case_path)
        document['reference']['parity_00']['F1']['centre_native_pixels'][0] += 1
        _save(case_path,document);row['sha256'] = _sha(case_path);_save(path,manifest)
    else:
        target = path.parent/(manifest['cases'][0]['path'] if fault == 'case' else 'specification.json')
        with target.open('ab') as stream:stream.write(b'changed')
    def forbidden(*args,**kwargs):raise AssertionError('Changed evidence reached registration')
    driver._engine().register_epoch = forbidden
    output = workspace/'local/rejected'
    with pytest.raises(ValueError):driver.predict(path,output)
    assert not output.exists()


@pytest.mark.parametrize('fault',['exception','source','case','manifest','missing_state','global_transform'])
def test_partial_or_changed_prediction_preserves_failed_seal(driver,prepared,workspace,monkeypatch,fault):
    path,manifest = prepared
    calls = []
    def registered(*args,**kwargs):
        calls.append(1)
        if len(calls) == 3:
            if fault == 'exception':raise RuntimeError('Explicit IO interruption')
            if fault == 'source':monkeypatch.setattr(driver,'_profile',lambda:dict(sources={},libraries={}))
            elif fault in ('case','manifest'):
                target = path if fault == 'manifest' else path.parent/manifest['cases'][0]['path']
                with target.open('ab') as stream:stream.write(b' ')
            elif fault in ('missing_state','global_transform'):
                result = _double(*args,**kwargs)
                if fault == 'missing_state':result['groups'].pop()
                else:result['R'] = [[1.,0.],[0.,1.]]
                return result
        return _double(*args,**kwargs)
    driver._engine().register_epoch = registered
    output = workspace/'local/interrupted'
    report = driver.predict(path,output)
    assert report['complete'] is False and report['exit_code'] == 2
    assert len(report['results']) == (2 if fault in ('exception','missing_state','global_transform') else 32)
    seal = _load(output/'prediction-seal.json')
    assert seal['complete'] is False and seal['predictions_sha256'] == _sha(output/'predictions.json')


@pytest.mark.parametrize('fault',['predictions','seal','truth','short_results','source'])
def test_modified_or_resigned_incomplete_comparison_is_refused(driver,prepared,predicted,workspace,monkeypatch,fault):
    path,_ = prepared
    prediction,report = predicted
    seal_path = prediction.parent/'prediction-seal.json';seal = _load(seal_path)
    if fault == 'source':monkeypatch.setattr(driver,'_profile',lambda:dict(sources={},libraries={}))
    elif fault == 'seal':
        seal['case_ids'][0] = 'unlisted';_save(seal_path,seal)
    elif fault == 'short_results':
        report['results'].pop();_save(prediction,report);seal['predictions_sha256'] = _sha(prediction);_save(seal_path,seal)
    else:
        target = prediction if fault == 'predictions' else path.parent/'truth.json'
        with target.open('ab') as stream:stream.write(b' ')
    output = workspace/'local/refused-comparison'
    with pytest.raises(ValueError):driver.compare(path,prediction,output)
    assert not output.exists()


@pytest.mark.parametrize('artifact',['case','manifest','truth','seal'])
def test_final_boundary_detects_mutation_after_provenance_read(driver,prepared,predicted,workspace,monkeypatch,artifact):
    path,manifest = prepared
    prediction,_ = predicted
    previous,calls = driver._profile,[]
    def profile():
        calls.append(1)
        if len(calls) == 2:
            target = {'case':path.parent/manifest['cases'][0]['path'],'manifest':path,
                      'truth':path.parent/'truth.json','seal':prediction.parent/'prediction-seal.json'}[artifact]
            with target.open('ab') as stream:stream.write(b' ')
        return previous()
    monkeypatch.setattr(driver,'_profile',profile)
    output = workspace/'local/late-mutation'
    with pytest.raises(ValueError):driver.compare(path,prediction,output)
    assert not (output/'comparison.json').exists()


def test_no_output_is_overwritten_and_prepare_never_reaches_reserved_generator(driver,prepared,predicted,workspace):
    path,_ = prepared
    prediction,_ = predicted
    before = _sha(prediction)
    with pytest.raises(ValueError):driver.predict(path,prediction.parent)
    assert _sha(prediction) == before
    with pytest.raises(ValueError):driver.prepare(path.parent)
    output = workspace/'local/existing'
    output.mkdir();sentinel = output/'sentinel.txt';sentinel.write_text('keep',encoding='utf-8')
    with pytest.raises(ValueError):driver.compare(path,prediction,output)
    assert sentinel.read_text(encoding='utf-8') == 'keep'


@pytest.mark.parametrize('kind',['outside','not_local','traversal'])
def test_path_guard_refuses_unrelated_locations_without_generator_call(driver,workspace,kind):
    path = {'outside':workspace.parent/'elsewhere','not_local':workspace/'other','traversal':workspace/'local/../escape'}[kind]
    with pytest.raises(ValueError):driver._new(path)


@pytest.mark.parametrize('method',['is_symlink','is_junction'])
def test_simulated_link_predicate_refuses_output(driver,workspace,monkeypatch,method):
    """FR : Prédicats simulés, pas de vraie jonction Windows.
    EN: Simulated predicates, not an actual Windows junction integration test.
    """
    parent = workspace/'local/linked';original = getattr(Path,method,lambda path:False)
    monkeypatch.setattr(Path,method,lambda path:path == parent or original(path),raising=False)
    with pytest.raises(ValueError):driver._new(parent/'output')
    assert not parent.exists()


@pytest.mark.parametrize('raw',['{"case":1,"case":2}','{"case":NaN}'])
def test_duplicate_and_nonfinite_json_are_refused(driver,workspace,raw):
    path = workspace/'local/invalid.json';path.write_text(raw,encoding='utf-8')
    with pytest.raises(ValueError):driver._load(path)
