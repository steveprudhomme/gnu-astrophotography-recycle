# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Refus avant pixels du lecteur scellé. EN: Sealed-reader refusals before pixels."""
import hashlib
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch
import pytest

spec=importlib.util.spec_from_file_location('local_runner',Path(__file__).parents[1]/'examples/run_local_star_selection.py')
runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)


@pytest.mark.parametrize('case',['changed_manifest','existing_output','wrong_count','outside_path','wrong_copy_hash'])
def test_refusals_never_open_fits(tmp_path,monkeypatch,case):
    """FR : Chaque refus précède les pixels. EN: Every refusal precedes pixel access."""
    monkeypatch.setattr(runner,'ROOT',tmp_path)
    local=tmp_path/'local';local.mkdir();output=local/'result'
    pins={}
    for name in ['src/gar/local_star_selection.py','src/gar/registration.py']:
        f=tmp_path/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('# fixture\n')
        pins[name]=runner.digest(f)
    frames=[]
    for i in range(8):
        f=local/f'{i}.fit';f.write_bytes(b'not FITS: must not be opened')
        frames.append(dict(epoch=i,path=str(f),sha256=runner.digest(f),shape=[128,128]))
    if case=='wrong_count':frames.pop()
    if case=='outside_path':frames[0]['path']=str(tmp_path/'outside.fit')
    if case=='wrong_copy_hash':frames[0]['sha256']='0'*64
    manifest=local/'plan.json';manifest.write_text(json.dumps(dict(schema='gar-reg02-input-1',frames=frames,source_pins=pins)))
    expected=runner.digest(manifest)
    if case=='changed_manifest':expected='0'*64
    if case=='existing_output':output.mkdir()
    with patch.object(runner.fits,'open',side_effect=AssertionError('pixel access prohibited')):
        with pytest.raises(ValueError):runner.run(manifest,expected,output)
