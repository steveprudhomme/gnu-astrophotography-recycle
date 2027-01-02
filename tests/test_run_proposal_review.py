# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Chaîne fictive et refus avant lecture des images.
EN: Fictional provenance chain and pre-pixel refusals.
"""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

from astropy.io import fits
from astropy.io.fits.hdu.image import _ImageBaseHDU
import pytest

spec = importlib.util.spec_from_file_location('review_runner_fixture',Path(__file__).parents[1]/'examples/proposal_review_demo.py')
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)
runner=demo.runner


def prepare(tmp_path,monkeypatch):
    """FR : Seules les épingles de source sont fictives.
    EN: Only source pin files are fictional. Actual loader and display functions
    run on the generated synthetic FITS, with declared supplied positions.
    """
    monkeypatch.setattr(runner,'ROOT',tmp_path)
    monkeypatch.setattr(runner.io,'ROOT',tmp_path)
    pins={}
    for name in runner.SOURCES:
        p=tmp_path/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text('# declared pin fixture\n')
        pins[name]=runner.io.digest(p)
    return demo.fixture(tmp_path/'local/demo',pins),tmp_path/'local/review'


def test_actual_eight_decodes_no_detector_fit_and_selection_frozen_before_pixels(tmp_path,monkeypatch):
    manifest,out=prepare(tmp_path,monkeypatch)
    original=_ImageBaseHDU._get_scaled_image_data
    calls=[]
    def counted(hdu,*args,**kwargs):
        assert (out/'review.json').exists()
        assert not json.loads((out/'review.json').read_text())['human_review_performed']
        calls.append(id(hdu))
        return original(hdu,*args,**kwargs)
    with (patch.object(_ImageBaseHDU,'_get_scaled_image_data',counted),
          patch.object(fits,'open',wraps=fits.open) as opens,
          patch('gar.archive_detection.detect_features',side_effect=AssertionError('No detector')),
          patch('gar.archive_detection.associate_tracks',side_effect=AssertionError('No association')),
          patch('gar.archive_detection.detect_streaks',side_effect=AssertionError('No streak detector')),
          patch('gar.archive_processing.fit_registration',side_effect=AssertionError('No fit')),
          patch('gar.registration.detect',side_effect=AssertionError('No stellar detector'))):
        result=runner.run(manifest,runner.io.digest(manifest),out)
    assert len(calls)==8 and opens.call_count==16
    assert result['copies_unchanged'] and result['copy_hashes_before']==result['copy_hashes_after']
    assert result['gallery']['generated_count']==3 and result['decoded_frames']==8
    assert runner.io.digest(out/'review.json')==result['registry_sha256']
    assert len(result['media_sha256'])==6 and not result['human_review_performed']
    assert json.loads((out/'progress.json').read_text())['phase']=='complete'


@pytest.mark.parametrize('case',['manifest','mission','cap','source','outside','result_hash','search_hash',
    'old_manifest_hash','contract_hash','order','centroid','copy','output'])
def test_bad_inputs_refuse_before_pixels(tmp_path,monkeypatch,case):
    manifest,out=prepare(tmp_path,monkeypatch)
    plan=json.loads(manifest.read_text())
    if case=='mission': plan['mission']='not-authorized'
    if case=='cap': plan['media_limit']=13
    if case=='source': (tmp_path/'src/gar/proposal_review.py').write_text('changed')
    if case=='outside': plan['contract_path']=str(tmp_path/'external.json')
    if case=='output': out.mkdir()
    if case.endswith('_hash'):
        name={'result_hash':'search_result','search_hash':'search','old_manifest_hash':'search_manifest','contract_hash':'contract'}[case]
        plan[name+'_sha256']='0'*64
    if case in ('order','centroid'):
        p=Path(plan['search_path'])
        search=json.loads(p.read_text())
        if case=='order': search['frame_ids'].reverse()
        else: search['candidates'][0]['points'][0]['x']+=1
        runner.save(p,search)
        plan['search_sha256']=runner.io.digest(p)
        p=Path(plan['search_result_path'])
        result=json.loads(p.read_text())
        result.update(search=search,search_sha256=plan['search_sha256'])
        runner.save(p,result)
        plan['search_result_sha256']=runner.io.digest(p)
    if case=='copy':
        contract=json.loads(Path(plan['contract_path']).read_text())
        with Path(contract['frames'][0]['path']).open('ab') as f: f.write(b'changed')
    runner.save(manifest,plan)
    monkeypatch.setattr(runner,'_load_images',lambda *a:pytest.fail('Must refuse before pixels'))
    with pytest.raises((ValueError,FileNotFoundError)):
        runner.run(manifest,'0'*64 if case=='manifest' else runner.io.digest(manifest),out)


def test_interrupted_render_keeps_frozen_registry_and_progress(tmp_path,monkeypatch):
    manifest,out=prepare(tmp_path,monkeypatch)
    def fail(images,search,registry,output,progress):
        progress([{'proposal_id':registry['selected_proposal_ids'][0],'status':'interruption_fixture'}])
        raise MemoryError('declared resource interruption')
    monkeypatch.setattr(runner,'render',fail)
    with pytest.raises(MemoryError):runner.run(manifest,runner.io.digest(manifest),out)
    assert (out/'review.json').is_file() and not (out/'result.json').exists()
    assert json.loads((out/'progress.json').read_text())['generated_cards'][0]['status']=='interruption_fixture'
