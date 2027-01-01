# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Refus avant analyse ou ajustement. EN: Reader refusal before analysis or fitting."""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch
import pytest

spec=importlib.util.spec_from_file_location('feas_runner',Path(__file__).parents[1]/'examples/run_vote_feasibility.py')
runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)


@pytest.mark.parametrize('case',['manifest','existing_output','catalogues_hash','previous_hash','trace_hash','provenance_hash','outside','provenance','count','source_pins'])
def test_reader_refuses_before_analysis(tmp_path,monkeypatch,case):
    monkeypatch.setattr(runner,'ROOT',tmp_path);local=tmp_path/'local';local.mkdir();out=local/'out'
    pins={}
    for name in ['src/gar/vote_feasibility.py','src/gar/triangle_budget_trace.py','src/gar/catalogue_pairing_all.py','src/gar/catalogue_pairing.py','src/gar/controlled_registration.py','src/gar/registration.py']:
        f=tmp_path/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('# fixture\n');pins[name]=runner.digest(f)
    p5={k:v for k,v in pins.items() if k!='src/gar/vote_feasibility.py'};p4={k:v for k,v in p5.items() if k!='src/gar/triangle_budget_trace.py'}
    files={k:local/(k+'.json') for k in ['catalogues','previous','trace','provenance']}
    files['catalogues'].write_text(json.dumps(dict(schema='gar-reg02-results-1',complete=True,epochs=[])))
    files['previous'].write_text(json.dumps(dict(source_pins=p4)))
    files['provenance'].write_text(json.dumps(dict(catalogues_sha256=runner.digest(files['catalogues']),previous_sha256=runner.digest(files['previous']),source_pins=p5)))
    files['trace'].write_text(json.dumps(dict(manifest_sha256='bad' if case=='provenance' else runner.digest(files['provenance']),source_pins=p5)))
    plan=dict(source_pins=pins)
    for k,f in files.items():plan[k+'_path']=str(f);plan[k+'_sha256']=runner.digest(f)
    if case.endswith('_hash'):plan[case[:-5]+'_sha256']='0'*64
    if case=='outside':plan['catalogues_path']=str(tmp_path/'outside.json')
    if case=='source_pins':plan['source_pins']={}
    manifest=local/'plan.json';manifest.write_text(json.dumps(plan));sha=runner.digest(manifest)
    if case=='manifest':sha='0'*64
    if case=='existing_output':out.mkdir()
    with patch.object(runner,'analyze_reports',side_effect=AssertionError('no analysis')):
        with pytest.raises(ValueError):runner.run(manifest,sha,out)
