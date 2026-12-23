# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier les échelles sur des registres JSON entièrement fictifs.
EN: Check scales using entirely fictional JSON ledgers.

No historical driver, observation receipt, image or numerical package is used.
"""
import builtins
import copy
import hashlib
import importlib.util
import io
import json
import math
import os
from pathlib import Path
import socket
import sys
import uuid

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'examples/describe_stellar_locality.py'
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d23-control/tests')))


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _save(path, value):
    Path(path).write_text(json.dumps(value, allow_nan=False) + '\n', encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    """FR : Bloquer images, observations et réseau. EN: Block images, observations and network."""
    base = PRIVATE / uuid.uuid4().hex / 'local'
    base.mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(base.parent))
    def denied(*args, **kwargs):
        raise AssertionError('No network, numerical package or historical driver in JSON tests')
    monkeypatch.setattr(socket.socket, 'connect', denied)
    monkeypatch.setattr(socket, 'create_connection', denied)
    monkeypatch.setattr(socket, 'getaddrinfo', denied)
    original_import = builtins.__import__
    def imported(name, *args, **kwargs):
        if name.split('.')[0] in ('numpy', 'scipy', 'PIL', 'astropy', 'gar'):
            denied()
        return original_import(name, *args, **kwargs)
    monkeypatch.setattr(builtins, '__import__', imported)
    def guard(original):
        def opened(path, *args, **kwargs):
            if not isinstance(path, int):
                target = Path(os.path.abspath(os.fsdecode(path)))
                assert target.suffix.lower() not in ('.fit', '.fits', '.fts', '.npy'), 'No image access'
                if target.suffix.lower() == '.json' and (ROOT / 'local').absolute() in target.parents:
                    assert base.absolute() in target.parents, 'No selected historical JSON'
                if target.parent == ROOT / 'examples' and target.suffix == '.py':
                    assert target == SCRIPT, 'No historical driver'
            return original(path, *args, **kwargs)
        return opened
    monkeypatch.setattr(builtins, 'open', guard(builtins.open))
    monkeypatch.setattr(io, 'open', guard(io.open))
    return base


@pytest.fixture
def module(workspace):
    """FR : Charger seulement le nouveau pilote. EN: Load only the new driver."""
    spec = importlib.util.spec_from_file_location('locality_' + uuid.uuid4().hex, SCRIPT)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def _baseline(role='reference'):
    """FR : Deux coûts propres distincts, sans observation. EN: Distinct own costs, no observation."""
    return dict(weighted_rss=10. if role == 'reference' else 1000.,
                status='refused' if role == 'reference' else 'accepted', accepted=role == 'witness',
                shape=dict(sigma_x=2., sigma_y=4.))


def _quadratic(delta):
    radius2 = sum(x*x for x in delta)
    return dict(available=True, reason=None, I=2., predicted_delta_Q=8.*radius2,
                prerequisites=dict(rank='met', condition='met', bounds='met', convergence='met',
                                   historical_scale='met', centre_covariance='met'), regular_interpretation=True)


def _state(delta=(.25, .5), role='reference'):
    """FR : Déclarer un état arithmétique fictif. EN: Declare a fictional arithmetic state."""
    base = _baseline(role)
    entry = dict(cell_id='A/3/4', problem_id='A', group_id='parity_00', group_index=0, delta_pixels=list(delta))
    quad = _quadratic(delta)
    pair = dict(state='computed', historical_baseline_status=base['status'], historical_baseline_accepted=base['accepted'],
                historical_Q0=base['weighted_rss'], delta_Q=4., diagnostic={'retained': True},
                linear_active_bounds=[0]*4, nonlinear_active_bounds=[0]*5, historical_quadratic=quad)
    row = dict(**entry, execution_state='computed', historical_Q0=base['weighted_rss'], observed_delta_Q=4.,
               diagnostic=copy.deepcopy(pair['diagnostic']), historical_quadratic=copy.deepcopy(quad),
               result=dict(status='computed', Q_final=base['weighted_rss']+4., nonlinear_success=True,
                           linear_active_bounds=[0]*4, nonlinear_active_bounds=[0]*5, quadratic=copy.deepcopy(quad)))
    return entry, base, pair, row


def test_scales_use_native_width_and_recorded_inflation(module):
    """FR : Vérifier trois unités indépendantes. EN: Verify three independent scales."""
    args = _state()
    result = module._describe_state('reference', *args)
    assert result['native_radius_squared_pixels2'] == .3125
    assert result['native_distance_pixels'] == pytest.approx(math.sqrt(.3125))
    assert result['axis_displacement_widths'] == [.125, .125]
    assert result['width_relative_distance'] == pytest.approx(math.sqrt(.03125))
    assert result['formal_distance'] == pytest.approx(math.sqrt(1.25))
    assert result['observed_over_predicted_ratio'] == pytest.approx(1.6)
    assert result['own_relative_cost_change'] == .4


def test_cost_normalisation_uses_each_own_Q0(module):
    values = [module._describe_state(role, *_state(role=role)) for role in ('reference', 'witness')]
    assert [v['own_relative_cost_change'] for v in values] == [.4, .004]


def test_centre_has_zero_distance_but_no_observed_prediction_ratio(module):
    result = module._describe_state('reference', *_state(delta=(0., 0.)))
    assert result['native_distance_pixels'] == 0.
    assert result['formal_distance'] == 0.
    assert result['observed_over_predicted_ratio'] is None
    assert result['unknown_reasons']


@pytest.mark.parametrize('width', [None, 0., -2., True, '2', float('inf')])
def test_invalid_width_stays_unknown(module, width):
    entry, base, pair, row = _state()
    base['shape']['sigma_x'] = width
    result = module._describe_state('reference', entry, base, pair, row)
    assert result['width_relative_distance'] is None
    assert result['unknown_reasons']


@pytest.mark.parametrize('change', ['missing', 'unavailable', 'prerequisite', 'irregular', 'inflation', 'negative_prediction'])
def test_formal_distance_never_invents_missing_or_disallowed_information(module, change):
    entry, base, pair, row = _state()
    q = pair['historical_quadratic']
    if change == 'missing':
        pair['historical_quadratic'] = None
    elif change == 'unavailable':
        q['available'] = False
    elif change == 'prerequisite':
        q['prerequisites']['rank'] = 'not_met'
    elif change == 'irregular':
        q['regular_interpretation'] = False
    elif change == 'inflation':
        q['I'] = None
    else:
        q['predicted_delta_Q'] = -1.
    result = module._describe_state('reference', entry, base, pair, row)
    assert result['formal_distance'] is None
    assert result['observed_over_predicted_ratio'] is None
    assert result['unknown_reasons']


def test_missing_result_keeps_position_but_unknown_cost(module):
    entry, base, pair, row = _state()
    pair.update(state='failed', delta_Q=None, historical_quadratic=None)
    row.update(result=None, execution_state='failed', observed_delta_Q=None, historical_quadratic=None)
    result = module._describe_state('reference', entry, base, pair, row)
    assert result['native_distance_pixels'] > 0
    assert result['own_relative_cost_change'] is None
    assert result['formal_distance'] is None


def test_missing_diagnostic_is_retained_without_zero_substitution(module):
    entry, base, pair, row = _state()
    pair['diagnostic'] = row['diagnostic'] = None
    pair['historical_quadratic'] = None
    row['historical_quadratic'] = None
    row['result']['quadratic'] = None
    result = module._describe_state('reference', entry, base, pair, row)
    assert result['diagnostic'] is None
    assert result['formal_distance'] is None


@pytest.mark.parametrize('pred', [None, 0., -1.])
def test_nonpositive_or_missing_prediction_never_creates_ratio(module, pred):
    entry, base, pair, row = _state()
    pair['historical_quadratic']['predicted_delta_Q'] = pred
    result = module._describe_state('reference', entry, base, pair, row)
    assert result['observed_over_predicted_ratio'] is None
    assert result['formal_distance'] == (0. if pred == 0. else None)


@pytest.mark.parametrize('kind',['width','formal','ratio'])
def test_extreme_arithmetic_is_unknown_instead_of_nonfinite(module, kind):
    entry,base,pair,row=_state()
    if kind=='width':base['shape']['sigma_x']=1e-320
    if kind=='formal':pair['historical_quadratic'].update(I=1e-320,predicted_delta_Q=1e308)
    if kind=='ratio':pair['historical_quadratic']['predicted_delta_Q']=1e-320;pair['delta_Q']=1e308
    result=module._describe_state('reference',entry,base,pair,row)
    key={'width':'width_relative_distance','formal':'formal_distance','ratio':'observed_over_predicted_ratio'}[kind]
    assert result[key] is None and result['unknown_reasons']
    json.dumps(result,allow_nan=False)


def _bundle(base):
    """FR : Créer 50 paires fictives, jamais une preuve historique.
    EN: Create 50 fictional pairs, never a historical receipt.
    """
    profile = {'declared_fixture': True}
    common = dict(complete=True, products_valid=True, exit_code=0, input_kind='synthetic')
    common.update({key:False for key in ('historical_decisions_changed','new_covariance_computed',
                  'old_receipts_requalified','physical_cause_inferred','global_nuisance_minimum_verified',
                  'instrumental_precision_qualified','best_cell_selected')})
    frame=dict(epoch=0,local_copy='local/never-opened.fit',sha256='1'*64,shape_native=[64,64],
               reader_descriptor=dict(dimensions=[64,64],synthetic=True))
    manifest=dict(input_kind='synthetic',frame={k:frame[k] for k in ('epoch','local_copy','sha256','shape_native')},
                  reference_label='reference-zone',witness_label='witness-zone')
    roles = {}
    for role in ('reference', 'witness'):
        roles[role] = dict(selection=dict(source_cases=[_baseline(role), _baseline(role)],frame=copy.deepcopy(frame),
                                         shape_native=[64,64],reader_descriptor=copy.deepcopy(frame['reader_descriptor'])),
                           problems=[dict(problem_id=letter, group_id=group,epoch=0,label=manifest[role+'_label'],case_id='primary') for letter, group in
                                     zip(('A','B'), ('parity_00','parity_01'))])
    plan = dict(**common, schema='gar-accepted-witness-plan-1', source_profile=profile,
                roles=roles, manifest=manifest, source_json_pins=[])
    pp = base/'plan.json'; _save(pp, plan); pd = _sha(pp)
    summaries = {role: dict(**common, schema='gar-accepted-witness-summary-1', role=role,
                           source_profile_before=profile, source_profile_after=profile,
                           plan_sha256=pd, execution_complete=True, cells=[]) for role in roles}
    pairs = []
    for g, group in enumerate(('parity_00','parity_01')):
        for ix, x in enumerate((-.5,-.25,0.,.25,.5)):
            for iy, y in enumerate((-.5,-.25,0.,.25,.5)):
                cid = f'{"AB"[g]}/{ix}/{iy}'
                p = dict(cell_id=cid, group_id=group, delta_pixels=[x,y])
                for role in roles:
                    entry, baseline, pr, row = _state((x,y), role)
                    entry.update(cell_id=cid, group_id=group, group_index=g, problem_id='AB'[g])
                    row.update(entry)
                    pairs_count = _quadratic([x,y])['predicted_delta_Q']
                    # FR : Variation déclarée par la fixture, pas un ajustement.
                    # EN: Variation declared by the fixture, not a fit.
                    pr['delta_Q'] = pairs_count
                    row['observed_delta_Q'] = pairs_count
                    row['result']['Q_final'] = baseline['weighted_rss'] + pairs_count
                    p[role] = pr
                    summaries[role]['cells'].append(row)
                pairs.append(p)
    pins=[]
    for role, summary in summaries.items():
        path=base/(role+'.json');_save(path,summary)
        pins.append(dict(path=str(path),sha256=_sha(path)))
    comparison=dict(**common,schema='gar-accepted-witness-comparison-1',source_profile_before=profile,
                    source_profile_after=profile,plan_sha256=pd,execution_complete=True,pairs=pairs,
                    summary_pins=pins,absolute_costs_cross_subtracted=False)
    cp=base/'comparison.json';_save(cp,comparison)
    return pp,cp,plan,comparison,summaries


def _analyze(module, pp, cp, output, **extra):
    return module.analyze(pp, expected_plan_sha=extra.get('plan_sha',_sha(pp)), comparison_path=cp,
                          expected_comparison_sha=extra.get('comparison_sha',_sha(cp)),output=output)


def test_complete_ledger_and_bilingual_outputs(module, workspace):
    pp,cp,*_=_bundle(workspace)
    result=_analyze(module,pp,cp,workspace/'out')
    assert result['complete'] and result['products_valid'] and result['exit_code']==0
    assert len(result['states'])==100 and len(result['bins'])==24
    assert result['counts']['pairs']==50 and result['counts']['states']==100
    for name in ('analysis.json','report.md','scales.svg'):
        assert (workspace/'out'/name).is_file()


def test_retained_json_pin_is_checked_before_description(module, workspace, monkeypatch):
    pp,cp,plan,*_=_bundle(workspace)
    pin=workspace/'declared-origin.json';_save(pin,{'fixture':True})
    plan['source_json_pins']=[dict(path=str(pin),sha256=_sha(pin))]
    _save(pp,plan)
    comparison=json.loads(cp.read_text(encoding='utf-8'))
    comparison['plan_sha256']=_sha(pp)
    for item in comparison['summary_pins']:
        path=Path(item['path']);doc=json.loads(path.read_text(encoding='utf-8'))
        doc['plan_sha256']=_sha(pp);_save(path,doc);item['sha256']=_sha(path)
    _save(cp,comparison);_save(pin,{'fixture':'changed'})
    def not_described(*args,**kwargs):
        raise AssertionError('Description must not precede provenance checks')
    monkeypatch.setattr(module,'_describe_state',not_described)
    with pytest.raises((ValueError,RuntimeError)):_analyze(module,pp,cp,workspace/'out')


@pytest.mark.parametrize('which',['plan','comparison'])
def test_explicit_input_hashes_are_required(module,workspace,which):
    pp,cp,*_=_bundle(workspace)
    with pytest.raises((ValueError,RuntimeError)):
        _analyze(module,pp,cp,workspace/'out',**{which+'_sha':'0'*64})


def test_failed_state_remains_among_all_hundred_states(module, workspace):
    pp,cp,plan,comparison,summaries=_bundle(workspace)
    row=summaries['witness']['cells'][0]
    row['result'].update(status='failed',Q_final=None,nonlinear_success=False,quadratic=None)
    row.update(execution_state='failed',observed_delta_Q=None,historical_quadratic=None)
    comparison['pairs'][0]['witness'].update(state='failed',delta_Q=None,historical_quadratic=None)
    wp=workspace/'witness.json';_save(wp,summaries['witness'])
    comparison['summary_pins'][1]['sha256']=_sha(wp);_save(cp,comparison)
    result=_analyze(module,pp,cp,workspace/'out')
    assert len(result['states'])==100
    failed=[s for s in result['states'] if s['role']=='witness' and s['cell_id']==row['cell_id']]
    assert len(failed)==1 and failed[0]['state']=='failed'
    assert failed[0]['formal_distance'] is None and failed[0]['own_relative_cost_change'] is None


@pytest.mark.parametrize('change',['missing_pair','duplicate_pair','wrong_group','wrong_role','wrong_profile',
                                     'wrong_delta','own_Q0','own_status','incomplete','summary_substitution',
                                     'frame_substitution','reader_substitution','problem_substitution'])
def test_provenance_substitutions_and_incomplete_ledgers_refused(module,workspace,change):
    pp,cp,plan,comparison,summaries=_bundle(workspace)
    if change=='missing_pair':comparison['pairs'].pop()
    elif change=='duplicate_pair':comparison['pairs'][-1]=copy.deepcopy(comparison['pairs'][0])
    elif change=='wrong_group':comparison['pairs'][0]['group_id']='parity_10'
    elif change=='wrong_role':comparison['pairs'][0]['witness']=copy.deepcopy(comparison['pairs'][0]['reference'])
    elif change=='wrong_profile':comparison['source_profile_after']={'substitution':True}
    elif change=='wrong_delta':comparison['pairs'][0]['delta_pixels']=[100.,0.]
    elif change=='own_Q0':comparison['pairs'][0]['witness']['historical_Q0']=10.
    elif change=='own_status':comparison['pairs'][0]['reference']['historical_baseline_accepted']=True
    elif change=='incomplete':comparison['execution_complete']=False
    elif change in ('frame_substitution','reader_substitution','problem_substitution'):
        if change=='frame_substitution':plan['roles']['witness']['selection']['frame']['sha256']='2'*64
        elif change=='reader_substitution':plan['roles']['witness']['selection']['reader_descriptor']['synthetic']=False
        else:plan['roles']['witness']['problems'][0]['label']='other-zone'
        _save(pp,plan);comparison['plan_sha256']=_sha(pp)
        for pin in comparison['summary_pins']:
            path=Path(pin['path']);doc=json.loads(path.read_text(encoding='utf-8'))
            doc['plan_sha256']=_sha(pp);_save(path,doc);pin['sha256']=_sha(path)
    else:
        summaries['witness']['cells'][0]['result']['Q_final']+=1.
        wp=workspace/'witness.json';_save(wp,summaries['witness'])
        comparison['summary_pins'][1]['sha256']=_sha(wp)
    _save(cp,comparison)
    with pytest.raises((ValueError,RuntimeError)):_analyze(module,pp,cp,workspace/'out')
    path=workspace/'out'/'analysis.json'
    if path.exists():
        assert json.loads(path.read_text(encoding='utf-8')).get('exit_code')==2


def test_late_input_integrity_invalidates_publication(module, workspace, monkeypatch):
    """FR : Une modification tardive ne doit laisser aucun succès.
    EN: A late change must not leave a successful product.
    """
    pp, cp, *_ = _bundle(workspace)
    original = module._publish
    def publish(out, result, integrity):
        checked = 0
        def changed_after_check():
            nonlocal checked
            integrity()
            checked += 1
            if checked == 1:
                cp.write_text(cp.read_text(encoding='utf-8') + ' ', encoding='utf-8')
        return original(out, result, changed_after_check)
    monkeypatch.setattr(module, '_publish', publish)
    with pytest.raises((ValueError, RuntimeError)):
        _analyze(module, pp, cp, workspace/'out')
    failure = json.loads((workspace/'out'/'analysis.json').read_text(encoding='utf-8'))
    assert failure['exit_code'] == 2
    assert not failure['complete'] and not failure['products_valid']


def test_cli_incomplete_ledger_returns_two(module, workspace):
    pp,cp,plan,comparison,*_=_bundle(workspace)
    comparison['execution_complete']=False;_save(cp,comparison)
    assert module.main(['analyze',str(pp),'--expected-plan-sha',_sha(pp),'--comparison',str(cp),
                        '--expected-comparison-sha',_sha(cp),'--output',str(workspace/'out')])==2
