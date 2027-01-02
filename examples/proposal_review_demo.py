# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Revue fictive avec positions fournies, sans détecteur ni fit.
EN: Fictional review with supplied positions, without detection or fitting.
Declared source reports are fixtures, not outputs of an astronomical search.
"""
import argparse
import importlib.util
from pathlib import Path
import sys

import numpy as np
from astropy.io import fits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.replay_contract import assemble_contract
from gar.workset import no_links

spec = importlib.util.spec_from_file_location('review_demo_runner',Path(__file__).with_name('run_proposal_review.py'))
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def fixture(base,pins):
    """FR : Simuler un mobile, une étoile fixe et une traînée isolée.
    EN: Simulate a mover, a fixed star and an isolated trail. Supplied positions
    for the fixed star drift deliberately; review must not mistake those markers
    for actual pixel motion. Two mover epochs have no retained proposal position.
    """
    base = Path(base)
    copies = base/'inputs/copies'
    copies.mkdir(parents=True)
    records,centres = [],[]
    yy,xx = np.indices((256,256),dtype=float)
    for i in range(8):
        image = np.random.default_rng(600+i).normal(1000,3,(256,256))
        mover = [75+2*i,75+i]
        image += 1200*np.exp(-((xx-mover[0])**2+(yy-mover[1])**2)/8)
        image += 1800*np.exp(-((xx-180)**2+(yy-140)**2)/8)
        if i==3:
            image[198:201,45:185] += 700
        hdu = fits.PrimaryHDU(np.rint(image).astype(np.uint16))
        hdu.header.update(OBJECT='Fictional review',INSTRUME='Synthetic source',FILTER='IR-CUT',
                          EXPTIME=10.,GARSYNTH=True)
        hdu.header['DATE-OBS'] = f'2040-01-02T00:{(11*i)//60:02d}:{(11*i)%60:02d}'
        path = copies/f'frame-{i:02d}.fit'
        hdu.writeto(path)
        value,_ = runner.io.copy_digest(path)
        header,minimum_size,notes = runner.io.header_snapshot(path)
        records.append(dict(frame_id=value+':0',path=str(path),sha256=value,hdu=0,sha256_before=value,
            sha256_after=value,header_opened=True,header=header,minimum_fits_size=minimum_size,reasons=[],warnings=notes))
        centres.append([mover,[180+.6*i,140.]])
    ids = [r['frame_id'] for r in records]
    selection = dict(context='fictional',window_id='W-review-fiction',session_id='S-review-fiction',
                     frame_ids=ids,reference_frame_id=ids[0])
    _,contract = assemble_contract(selection,records,{n:pins[n] for n in runner.io.SOURCES})
    if contract is None:
        raise ValueError('Contrat fictif refusé. / Fictional contract refused.')
    contract['input_kind'] = 'declared_synthetic_review_fixture'
    models = {fid:dict(rotation_matrix=[[1.,0.],[0.,1.]],translation_pixels=[0.,0.],
                       reference_frame_id=ids[0],units='native_pixels') for fid in ids}
    candidates = []
    for number,index in [(1,0),(2,1)]:
        epochs = [i for i in range(8) if index==1 or i not in (2,5)]
        points = [dict(frame_id=ids[i],x=centres[i][index][0],y=centres[i][index][1],
            aligned_x=centres[i][index][0],aligned_y=centres[i][index][1],time_seconds=11.*i,
            native_detection_index=index,position_kind='supplied_synthetic_position') for i in epochs]
        candidates.append(dict(proposal_id=f'P{number:04d}',kind='point',points=points,
            review_status='unreviewed_not_a_discovery',rms_native_pixels=0.,
            detection=dict(points=[dict(frame_index=i,detection_index=index) for i in epochs])))
    candidates.append(dict(proposal_id='P0003',kind='streak',review_status='isolated_trace_unidentified',
        points=[dict(frame_id=ids[3],x=x,y=199.,time_seconds=33.,position_kind='supplied_synthetic_endpoint') for x in (45.,184.)],
        detection=dict(endpoints_pixels=[[22.25,99.25],[91.75,99.25]])))
    search = dict(schema='gar-bounded-passage-search-1',frame_ids=ids,reference_frame_id=ids[0],models=models,
        candidates=candidates,search_complete=True,profile_parameters=runner.previous.PROFILES,
        streak_parameters=runner.previous.STREAK_PARAMETERS,processing_parameters=runner.previous.PROCESSING_PARAMETERS,
        profiles={'point':dict(frames=[dict(frame_id=fid,native_centres=c,selected_detection_indices=[0,1]) for fid,c in zip(ids,centres)]),
                  'diffuse':dict(frames=[]),'streak':dict(frames=[])},
        input_kind='declared_synthetic_review_fixture_not_detector_output')

    def save(name,value):
        p = base/'inputs'/name
        runner.save(p,value)
        return p

    cp,sp = save('contract.json',contract),save('search.json',search)
    old_pins = {n:pins[n] for n in runner.previous.SOURCES}
    mp = save('search-manifest.json',dict(schema='gar-reg11-input-1',mission='REG-11-bounded-passage-search',
        contract_path=str(cp),contract_sha256=runner.io.digest(cp),source_pins=old_pins,
        profile_parameters=runner.previous.PROFILES,streak_parameters=runner.previous.STREAK_PARAMETERS,
        processing_parameters=runner.previous.PROCESSING_PARAMETERS,execution_limits=runner.LIMITS))
    hashes = [r['sha256'] for r in records]
    rp = save('search-result.json',dict(schema='gar-bounded-passage-run-1',status='complete',
        search=search,search_sha256=runner.io.digest(sp),manifest_sha256=runner.io.digest(mp),
        source_pins=old_pins,execution_limits=runner.LIMITS,selection=selection,
        copies_unchanged=True,json_inputs_unchanged=True,search_complete=True,
        copy_hashes_before=hashes,copy_hashes_after=hashes,input_kind='declared_synthetic_review_fixture'))
    plan = dict(schema='gar-reg12-input-1',mission='REG-12-bounded-visual-review',source_pins=pins,
                execution_limits=runner.LIMITS,media_limit=12)
    for kind,p in [('search_result',rp),('search',sp),('search_manifest',mp),('contract',cp)]:
        plan[kind+'_path'],plan[kind+'_sha256'] = str(p),runner.io.digest(p)
    return save('sealed-review.json',plan)


def main():
    """FR : Générer des preuves visuelles, pas une récupération de mobile.
    EN: Generate visual evidence, not a mover recovery. Supplied fixture
    positions and declared reports must never be presented as detector outputs.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    base = args.output.absolute()
    if not base.is_relative_to(ROOT/'local') or not no_links(base) or base.exists():
        parser.error('Sortie locale neuve requise. / New local output required.')
    pins = {n:runner.io.digest(ROOT/n) for n in runner.SOURCES}
    manifest = fixture(base,pins)
    result = runner.run(manifest,runner.io.digest(manifest),base/'review')
    print('Revue fictive / Fictional review:',result['status'],result['gallery']['generated_count'])
    raise SystemExit(0 if result['copies_unchanged'] and result['all_selected_media_generated'] else 2)


if __name__=='__main__': main()
