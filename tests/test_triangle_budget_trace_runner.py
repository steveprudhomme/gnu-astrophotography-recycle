# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Refus du lecteur avant trace. EN: Reader refusals before tracing."""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch
import pytest

spec=importlib.util.spec_from_file_location('trace_runner',Path(__file__).parents[1]/'examples/run_triangle_budget_trace.py')
runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)


@pytest.mark.parametrize('case',['manifest','existing_output','catalogues_hash','previous_hash','provenance_hash','outside','provenance','schema','count','source_pins'])
def test_reader_refuses_before_trace(tmp_path,monkeypatch,case):
    monkeypatch.setattr(runner,'ROOT',tmp_path);local=tmp_path/'local';local.mkdir();output=local/'out'
    pins={}
    for name in ['src/gar/triangle_budget_trace.py','src/gar/catalogue_pairing_all.py','src/gar/catalogue_pairing.py','src/gar/controlled_registration.py','src/gar/registration.py']:
        f=tmp_path/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('# fixture\n');pins[name]=runner.digest(f)
    old_pins={k:v for k,v in pins.items() if 'triangle_budget_trace' not in k}
    catalogues=local/'catalogues.json';catalogues.write_text(json.dumps(dict(schema='unknown' if case=='schema' else 'gar-reg02-results-1',complete=True,epochs=[])))
    provenance=local/'provenance.json';provenance.write_text(json.dumps(dict(catalogues_sha256=runner.digest(catalogues),source_pins=old_pins)))
    previous=local/'previous.json';previous.write_text(json.dumps(dict(profile='all_compatible_v1',manifest_sha256='bad' if case=='provenance' else runner.digest(provenance),source_pins=old_pins)))
    plan=dict(source_pins=pins)
    for k,f in [('catalogues',catalogues),('previous',previous),('provenance',provenance)]:plan[k+'_path']=str(f);plan[k+'_sha256']=runner.digest(f)
    if case.endswith('_hash'):plan[case[:-5]+'_sha256']='0'*64
    if case=='outside':plan['catalogues_path']=str(tmp_path/'outside.json')
    if case=='source_pins':plan['source_pins']={}
    manifest=local/'plan.json';manifest.write_text(json.dumps(plan));sha=runner.digest(manifest)
    if case=='manifest':sha='0'*64
    if case=='existing_output':output.mkdir()
    with patch.object(runner,'trace_catalogues',side_effect=AssertionError('no trace')):
        with pytest.raises(ValueError):runner.run(manifest,sha,output)
