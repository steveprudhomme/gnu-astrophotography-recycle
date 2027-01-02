# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Préconditions fictives. EN: Fictional prerequisite checks."""
import importlib.util
from pathlib import Path
from copy import deepcopy
import pytest
from gar.comet_readiness import assess
spec=importlib.util.spec_from_file_location('comet_demo',Path(__file__).parents[1]/'examples/comet_readiness_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


def test_admitted_does_not_claim_recovery():
    ids,m=demo.fixture();before=deepcopy(m);r=assess(ids,m)
    assert r['eligible_for_separate_trial'] and not r['recovery_trial_executed'] and r['comet_missed'] is None
    assert not r['reference_is_independent_control'] and m==before


@pytest.mark.parametrize('key,value',[('matches',0),('matches',9),('median_pixels',None),('median_pixels',.8),('p95_pixels',2.),('grid_cells_occupied',5),('quadrants_occupied',3)])
def test_failed_or_unknown_gate_blocks_without_claiming_miss(key,value):
    ids,m=demo.fixture();m[ids[1]]['metrics']['control'][key]=value;r=assess(ids,m)
    assert not r['eligible_for_separate_trial'] and r['comet_missed'] is None
    if value is None:assert r['frames'][1]['evidence']['gates']['median_max_pixels']['status']=='unknown'


def test_reference_cannot_replace_control_and_identity_binding():
    ids,m=demo.fixture();m[ids[1]]['reference_identity']=True
    assert not assess(ids,m)['eligible_for_separate_trial']
    ids[-1]=ids[0]
    with pytest.raises(ValueError):assess(ids,m)


@pytest.mark.parametrize('change',['none','manifest','copy','outside','binding','pin'])
def test_runner_hash_provenance_without_decoding(tmp_path,monkeypatch,change):
    """FR : Octets fictifs non FITS : tout décodage échouerait.
    EN: Fictional non-FITS bytes: any image decoding would fail. The test checks
    provenance and raw-copy hashing, never astronomical recovery.
    """
    import json,hashlib
    spec=importlib.util.spec_from_file_location('comet_runner',Path(__file__).parents[1]/'examples/run_comet_readiness.py')
    runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
    monkeypatch.setattr(runner,'ROOT',tmp_path);monkeypatch.setattr(runner.io,'ROOT',tmp_path)
    base=tmp_path/'local';base.mkdir()
    digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    def save(name,value):
        p=base/name;p.write_text(json.dumps(value));return p
    _,models=demo.fixture();frames=[];ids=[]
    for i in range(8):
        p=base/f'{i}.fit';p.write_bytes(f'synthetic non-image bytes {i}'.encode())
        value=digest(p);ids.append(value+':0');frames.append(dict(frame_id=ids[-1],sha256=value,path=str(p)))
    models={ids[i]:dict(m,reference_frame_id=ids[0]) for i,m in enumerate(models.values())}
    pins={}
    for name in ['src/gar/comet_readiness.py','src/gar/window_readiness.py','src/gar/registration.py']:
        p=tmp_path/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('fictional source pin');pins[name]=digest(p)
    pp=save('plan.json',dict(frames=frames,source_pins=[]))
    tp=save('trial.json',dict(plan_sha256=digest(pp),frames_models=models,frame_receipts=[dict(frame_id=f['frame_id'],sha256_before=f['sha256'],sha256_after=f['sha256']) for f in frames]))
    bp=save('blind.json',dict(engine_result=dict(frames_models=models)))
    op=save('obstruction.json',dict(trial_sha256=digest(tp),strict_criteria=runner.CRITERIA))
    plan=dict(mission='REG-14-comet-readiness',source_pins=pins)
    for k,p in [('plan',pp),('trial',tp),('blind',bp),('obstruction',op)]:plan[k+'_path']=str(p);plan[k+'_sha256']=digest(p)
    if change=='copy':Path(frames[0]['path']).write_bytes(b'changed')
    if change=='outside':plan['trial_path']=str(tmp_path/'foreign.json')
    if change=='binding':
        op.write_text(json.dumps(dict(trial_sha256='0'*64,strict_criteria=runner.CRITERIA)));plan['obstruction_sha256']=digest(op)
    if change=='pin':plan['source_pins'].pop('src/gar/comet_readiness.py')
    manifest=save('manifest.json',plan);out=base/'out'
    if change=='none':
        result=runner.run(manifest,digest(manifest),out)
        assert result['eligible_for_separate_trial'] and result['copies_unchanged'] and not result['pixels_decoded']
    else:
        with pytest.raises((ValueError,FileNotFoundError)):
            runner.run(manifest,'0'*64 if change=='manifest' else digest(manifest),out)
