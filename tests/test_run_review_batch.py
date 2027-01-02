# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Chargement et refus sur historique fictif déclaré.
EN: Loading and refusals on explicitly fictional declared history.
"""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

from astropy.io import fits
from astropy.io.fits.hdu.image import _ImageBaseHDU
import pytest

spec=importlib.util.spec_from_file_location('batch_runner_fixture',Path(__file__).parents[1]/'examples/review_batches_demo.py')
demo=importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)
runner=demo.runner


def prepare(tmp_path,monkeypatch):
    """FR : Épingles fictives, véritables fonctions d'affichage.
    EN: Fictional source pins, actual display implementations. Declared prior
    observations are explicitly fixture inputs, not a human-review claim.
    """
    monkeypatch.setattr(runner,'ROOT',tmp_path)
    monkeypatch.setattr(runner.io,'ROOT',tmp_path)
    pins={}
    for name in runner.SOURCES:
        p=tmp_path/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text('# source pin fixture\n')
        pins[name]=runner.io.digest(p)
    return demo.fixture(tmp_path/'local/demo',pins),tmp_path/'local/review'


def test_actual_eight_decodes_no_detection_fit_or_automatic_inspection(tmp_path,monkeypatch):
    manifest,out=prepare(tmp_path,monkeypatch)
    original=_ImageBaseHDU._get_scaled_image_data
    calls=[]
    def counted(hdu,*a,**kw):
        assert (out/'batch-plan.json').exists()
        calls.append(id(hdu))
        return original(hdu,*a,**kw)
    with (patch.object(_ImageBaseHDU,'_get_scaled_image_data',counted),patch.object(fits,'open',wraps=fits.open) as opens,
          patch('gar.archive_detection.detect_features',side_effect=AssertionError('No detector')),
          patch('gar.archive_detection.associate_tracks',side_effect=AssertionError('No association')),
          patch('gar.archive_processing.fit_registration',side_effect=AssertionError('No fit'))):
        result=runner.run(manifest,runner.io.digest(manifest),'B002',out)
    assert len(calls)==8 and opens.call_count==16
    assert result['copies_unchanged'] and result['copy_hashes_before']==result['copy_hashes_after']
    assert result['gallery']['gallery']['generated_count']==5 and len(result['gallery']['atlases'])==2
    assert not result['coordinator_visual_review_performed'] and not result['human_review_performed']
    assert json.loads((out/'progress.json').read_text())['phase']=='complete'


@pytest.mark.parametrize('case',['manifest','mission','cap','source','outside','search_hash','review_hash','observations_hash',
    'contract_hash','previous_manifest','partition','missing_observation','unknown_batch','copy','output'])
def test_refusals_happen_before_pixels(tmp_path,monkeypatch,case):
    manifest,out=prepare(tmp_path,monkeypatch)
    plan=json.loads(manifest.read_text())
    batch='B001'
    if case=='mission':plan['mission']='not-authorized'
    if case=='cap':plan['media_limit']=13
    if case=='source':(tmp_path/'src/gar/review_batches.py').write_text('changed')
    if case=='outside':plan['contract_path']=str(tmp_path/'foreign.json')
    if case=='output':out.mkdir()
    if case.endswith('_hash'):
        key={'search_hash':'search','review_hash':'review_result','observations_hash':'observations','contract_hash':'contract'}[case]
        plan[key+'_sha256']='0'*64
    if case=='previous_manifest':plan['previous_manifest_json']+=' '
    if case=='partition':plan['batch_plan']['batches'][0]['proposal_ids'].pop()
    if case=='unknown_batch':batch='B999'
    if case=='missing_observation':
        p=Path(plan['observations_path'])
        observations=json.loads(p.read_text())
        observations['observations'].pop()
        runner.save(p,observations)
        plan['observations_sha256']=runner.io.digest(p)
    if case=='copy':
        contract=json.loads(Path(plan['contract_path']).read_text())
        with Path(contract['frames'][0]['path']).open('ab') as f:f.write(b'changed')
    runner.save(manifest,plan)
    monkeypatch.setattr(runner,'_load_images',lambda *a:pytest.fail('Must refuse before pixels'))
    with pytest.raises((ValueError,FileNotFoundError)):
        runner.run(manifest,'0'*64 if case=='manifest' else runner.io.digest(manifest),batch,out)


def test_interruption_retains_partition_and_progress_without_final_success(tmp_path,monkeypatch):
    manifest,out=prepare(tmp_path,monkeypatch)
    def fail(images,search,batch,output,progress):
        progress([{'status':'declared_interruption'}])
        raise MemoryError('declared resource interruption')
    monkeypatch.setattr(runner,'render_batch',fail)
    with pytest.raises(MemoryError):runner.run(manifest,runner.io.digest(manifest),'B001',out)
    assert (out/'batch-plan.json').is_file() and not (out/'result.json').exists()
    assert json.loads((out/'progress.json').read_text())['generated_cards'][0]['status']=='declared_interruption'


def test_exact_embedded_manifest_preserves_crlf_bytes(tmp_path,monkeypatch):
    """FR : Conserver les fins de ligne dans l'enveloppe de provenance.
    EN: Preserve provenance line endings. A text-mode staging read must not
    normalize the previous manifest before embedding its authenticated bytes.
    """
    import hashlib
    manifest,out=prepare(tmp_path,monkeypatch)
    plan=json.loads(manifest.read_text())
    raw=plan['previous_manifest_json'].replace('\n','\r\n')
    plan['previous_manifest_json']=raw
    p=Path(plan['review_result_path'])
    old=json.loads(p.read_text())
    old['manifest_sha256']=hashlib.sha256(raw.encode('utf-8')).hexdigest()
    runner.save(p,old)
    plan['review_result_sha256']=runner.io.digest(p)
    runner.save(manifest,plan)
    result=runner.run(manifest,runner.io.digest(manifest),'B002',out)
    assert result['copies_unchanged'] and result['all_selected_media_generated']
