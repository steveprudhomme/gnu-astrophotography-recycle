# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Refus du lecteur avant appariement. EN: Reader refusal before pairing."""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch
import pytest

spec=importlib.util.spec_from_file_location('pair_runner',Path(__file__).parents[1]/'examples/run_catalogue_pairing.py')
runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)


@pytest.mark.parametrize('case',['manifest_hash','existing_output','source_hash','outside','bad_schema','wrong_count'])
def test_sealed_reader_refuses_before_pairing(tmp_path,monkeypatch,case):
    monkeypatch.setattr(runner,'ROOT',tmp_path)
    local=tmp_path/'local';local.mkdir();out=local/'output'
    pins={}
    for name in ['src/gar/catalogue_pairing.py','src/gar/registration.py','src/gar/controlled_registration.py']:
        f=tmp_path/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('# fixture\n');pins[name]=runner.digest(f)
    report=local/'source.json';data=dict(schema='gar-reg02-results-1',complete=True,epochs=[])
    if case=='bad_schema':data['schema']='unknown'
    report.write_text(json.dumps(data))
    plan=dict(input_path=str(report),input_sha256=runner.digest(report),source_pins=pins)
    if case=='source_hash':plan['input_sha256']='0'*64
    if case=='outside':plan['input_path']=str(tmp_path/'outside.json')
    manifest=local/'plan.json';manifest.write_text(json.dumps(plan));expected=runner.digest(manifest)
    if case=='manifest_hash':expected='0'*64
    if case=='existing_output':out.mkdir()
    with patch.object(runner,'pair_catalogues',side_effect=AssertionError('no pairing')):
        with pytest.raises(ValueError):runner.run(manifest,expected,out)
