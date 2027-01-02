# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Oracles fictifs, pas d'images. EN: Fictional oracles, no images."""
from copy import deepcopy
import importlib.util,json
from pathlib import Path
from unittest.mock import patch
import pytest
from gar.control_capacity import audit

BASE=Path(__file__).parents[1]
def load(name,file):
    """FR : Charger un exemple local. EN: Load a local example."""
    s=importlib.util.spec_from_file_location(name,BASE/'examples'/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
demo=load('capacity_demo','control_capacity_demo.py')


@pytest.mark.parametrize('n,expected',[(26,False),(36,False),(39,False),(40,True),(41,True)])
def test_capacity_boundary_does_not_admit_or_fit(n,expected):
    data=demo.fixture(n);before=deepcopy(data)
    with (patch('gar.registration.solve',side_effect=AssertionError('No solving')),
          patch('gar.registration.rigid_fit',side_effect=AssertionError('No fit')),
          patch('gar.registration.detect',side_effect=AssertionError('No detector'))):r=audit(data)
    assert r['status']=='audit_complete' and r['all_recorded_capacity_bounds_allow_counts'] is expected
    assert r['frames'][1]['reserved_control']==n//4 and data==before
    assert not r['recovery_trial_executed'] and r['capacity_is_necessary_not_sufficient']


def test_reference_reuse_between_groups_is_observed_not_assumed_disjoint():
    r=audit(demo.fixture(40,True))
    assert r['frames'][1]['reference_indices_shared_between_groups']==list(range(10))
    assert r['frames'][1]['reference_union_count']==30


@pytest.mark.parametrize('case',['missing_model','missing_centres','overlap','out_of_range','incomplete_partition','saved_count','quota'])
def test_inconsistent_or_unknown_evidence_not_passing(case):
    d=demo.fixture();row=d['frames'][1];m=row['model']
    if case=='missing_model':row.pop('model')
    if case=='missing_centres':row.pop('native_centres')
    if case=='overlap':m['control_indices'][0]=0
    if case=='out_of_range':m['control_indices'][0]=40
    if case=='incomplete_partition':m['control_indices'].pop()
    if case=='saved_count':m['metrics']['control']['matches']=None
    if case=='quota':m['training_indices'].append(m['control_indices'].pop())
    r=audit(d)
    assert r['status']=='audit_incomplete' and r['all_recorded_capacity_bounds_allow_counts'] is None


@pytest.mark.parametrize('change',['none','manifest','source','outside','binding'])
def test_json_runner_provenance(tmp_path,monkeypatch,change):
    runner=load('capacity_runner','run_control_capacity.py')
    monkeypatch.setattr(runner,'ROOT',tmp_path);monkeypatch.setattr(runner.io,'ROOT',tmp_path)
    base=tmp_path/'local';base.mkdir();pins={}
    for n in runner.SOURCES:
        p=tmp_path/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('# synthetic pin');pins[n]=runner.io.digest(p)
    def save(name,value):
        p=base/name;runner.save(p,value);return p
    replay=demo.fixture();rp=save('replay.json',replay)
    selection=dict(frames=[dict(frame_id=f) for f in replay['frame_ids']])
    old=save('old.json',dict(mission='REG-15-close-comet-window',source_pins={n:pins[n] for n in runner.previous.SOURCES},selection=selection))
    result=save('result.json',dict(schema='gar-close-comet-run-1',copies_unchanged=True,replay=replay,
        replay_sha256=runner.io.digest(rp),manifest_sha256=runner.io.digest(old),selection=selection))
    plan=dict(mission='REG-16-control-capacity',source_pins=pins)
    for k,p in [('result',result),('replay',rp),('previous_manifest',old)]:plan[k+'_path']=str(p);plan[k+'_sha256']=runner.io.digest(p)
    if change=='source':(tmp_path/'src/gar/control_capacity.py').write_text('changed')
    if change=='outside':plan['replay_path']=str(tmp_path/'foreign.json')
    if change=='binding':plan['replay_sha256']='0'*64
    mp=save('manifest.json',plan)
    if change=='none':
        r=runner.run(mp,runner.io.digest(mp),base/'out');assert r['json_inputs_unchanged'] and not r['pixels_decoded']
    else:
        with pytest.raises((ValueError,FileNotFoundError)):runner.run(mp,'0'*64 if change=='manifest' else runner.io.digest(mp),base/'out')
