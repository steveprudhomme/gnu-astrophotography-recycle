# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Refus du lecteur avant vote. EN: Reader refusals before voting."""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch
import pytest

spec=importlib.util.spec_from_file_location('all_runner',Path(__file__).parents[1]/'examples/run_catalogue_pairing_all.py')
runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)


@pytest.mark.parametrize('case',['manifest','existing_output','catalogues_hash','baseline_hash','outside','provenance','schema','count'])
def test_reader_refusals_precede_new_votes(tmp_path,monkeypatch,case):
    monkeypatch.setattr(runner,'ROOT',tmp_path);local=tmp_path/'local';local.mkdir();output=local/'out'
    pins={}
    for name in ['src/gar/catalogue_pairing_all.py','src/gar/catalogue_pairing.py','src/gar/controlled_registration.py','src/gar/registration.py']:
        f=tmp_path/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('# fixture\n');pins[name]=runner.digest(f)
    catalogues=local/'catalogues.json';data=dict(schema='gar-reg02-results-1',complete=True,epochs=[])
    if case=='schema':data['schema']='unknown'
    catalogues.write_text(json.dumps(data));catalogues_hash=runner.digest(catalogues)
    baseline=local/'baseline.json';baseline.write_text(json.dumps(dict(input_sha256=catalogues_hash if case!='provenance' else 'bad')))
    plan=dict(catalogues_path=str(catalogues),catalogues_sha256=catalogues_hash,
        baseline_path=str(baseline),baseline_sha256=runner.digest(baseline),source_pins=pins)
    if case=='catalogues_hash':plan['catalogues_sha256']='0'*64
    if case=='baseline_hash':plan['baseline_sha256']='0'*64
    if case=='outside':plan['catalogues_path']=str(tmp_path/'outside.json')
    manifest=local/'plan.json';manifest.write_text(json.dumps(plan));sha=runner.digest(manifest)
    if case=='manifest':sha='0'*64
    if case=='existing_output':output.mkdir()
    with patch.object(runner,'pair_catalogues_all',side_effect=AssertionError('no new votes')):
        with pytest.raises(ValueError):runner.run(manifest,sha,output)
