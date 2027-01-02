# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Sélection et pipeline fictifs. EN: Fictional selection and pipeline."""
import importlib.util,json
from pathlib import Path
from copy import deepcopy
from unittest.mock import patch
from astropy.io.fits.hdu.image import _ImageBaseHDU
import pytest

spec=importlib.util.spec_from_file_location('close_demo',Path(__file__).parents[1]/'examples/close_comet_window_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)
runner=demo.runner


def fixture(tmp_path,monkeypatch):
    """FR : Épingles fictives, fonctions numériques réelles.
    EN: Fictional pin files, actual numerical functions.
    """
    monkeypatch.setattr(runner,'ROOT',tmp_path);monkeypatch.setattr(runner.io,'ROOT',tmp_path)
    pins={}
    for n in runner.SOURCES:
        p=tmp_path/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('# test pin');pins[n]=runner.io.digest(p)
    return demo.fixture(tmp_path/'local/fixture',pins)


def test_order_aliases_and_input_preservation(tmp_path,monkeypatch):
    mp=fixture(tmp_path,monkeypatch);p=json.loads(mp.read_text());w=json.loads(Path(p['workset_path']).read_text());before=deepcopy(w)
    result=runner.select(w)
    w['files'].reverse();w['files'].append(deepcopy(w['files'][0]))
    assert runner.select(w)==result
    assert runner.select(before)==result and result['seconds_declared']==list(range(0,88,11))


@pytest.mark.parametrize('case',['few','config','date','hash','duplicate_card','odd'])
def test_invalid_selected_window_blocks(tmp_path,monkeypatch,case):
    mp=fixture(tmp_path,monkeypatch);p=json.loads(mp.read_text());w=json.loads(Path(p['workset_path']).read_text())
    if case=='few':w['files'].pop()
    if case=='hash':w['files'][1]['sha256_before']='0'*64
    cards=w['files'][1]['hdus'][0]['cards']
    if case=='duplicate_card':cards.append(next(c for c in cards if c['keyword']=='NAXIS1').copy())
    for c in cards:
        if case=='config' and c['keyword']=='GAIN':c['value']=81
        if case=='date' and c['keyword']=='DATE-OBS':c['value']='unreadable'
        if case=='odd' and c['keyword']=='NAXIS1':c['value']=511
    with pytest.raises((ValueError,TypeError)):runner.select(w)


def test_actual_loader_and_replay_eight_decodes_once(tmp_path,monkeypatch):
    mp=fixture(tmp_path,monkeypatch);out=tmp_path/'local/run';original=_ImageBaseHDU._get_scaled_image_data;calls=[]
    def counted(hdu,*a,**kw):
        assert (out/'selection.json').exists();calls.append(id(hdu));return original(hdu,*a,**kw)
    with patch.object(_ImageBaseHDU,'_get_scaled_image_data',counted):r=runner.run(mp,runner.io.digest(mp),out)
    assert len(calls)==8 and r['decoded_frames']==8 and r['copies_unchanged']
    assert r['replay']['detector_calls']==8 and r['replay']['fit_calls']==7 and r['eligible_for_separate_recovery_trial']
    assert not r['comet_recovered'] and not r['recovery_trial_executed']
    assert runner.io.digest(out/'replay.json')==r['replay_sha256']


@pytest.mark.parametrize('case',['manifest','source','selection','copy','outside'])
def test_provenance_refuses_before_loading(tmp_path,monkeypatch,case):
    mp=fixture(tmp_path,monkeypatch);p=json.loads(mp.read_text());out=tmp_path/'local/out'
    if case=='source':(tmp_path/'src/gar/close_comet_window.py').write_text('changed')
    if case=='selection':p['selection']['frames'].reverse()
    if case=='copy':
        wp=Path(p['workset_path']);copy=wp.parent/p['selection']['frames'][0]['local_copy'];copy.write_bytes(b'changed')
    if case=='outside':p['workset_path']=str(tmp_path/'foreign.json')
    runner.save(mp,p)
    monkeypatch.setattr(runner,'_load_images',lambda *a:pytest.fail('Must refuse before pixels'))
    with pytest.raises((ValueError,FileNotFoundError)):runner.run(mp,'0'*64 if case=='manifest' else runner.io.digest(mp),out)
