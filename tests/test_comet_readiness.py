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
