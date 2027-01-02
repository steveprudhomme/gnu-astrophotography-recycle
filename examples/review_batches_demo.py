# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Plusieurs lots fictifs, historique de revue déclaré, sans détecteur.
EN: Multiple fictional batches with declared review-history fixtures, without
detection or fitting. Supplied past observations are simulated test inputs,
not a claim that those previous cards were actually generated or inspected.
"""
import argparse
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.proposal_review import prepare
from gar.workset import no_links


def load(name,path):
    """FR : Charger un exemple conservé. EN: Load a retained example."""
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner=load('review_batch_runner',Path(__file__).with_name('run_review_batch.py'))
old_demo=load('review_batch_old_demo',Path(__file__).with_name('proposal_review_demo.py'))


def fixture(base,pins):
    """FR : Répéter des propositions, jamais des objets identifiés distincts.
    EN: Repeat proposals, never distinct identified objects. Twenty-six copies
    of one supplied proposal exercise batching and shared detections. No source
    search is run and no past human/AI inspection is fabricated as an observation.
    """
    base=Path(base)
    old_manifest=old_demo.fixture(base/'prior',{n:pins[n] for n in old_demo.runner.SOURCES})
    old_plan=json.loads(old_manifest.read_text())
    search_path=Path(old_plan['search_path'])
    search=json.loads(search_path.read_text())
    source=deepcopy(search['candidates'][0])
    for i in range(1,27):
        c=deepcopy(source)
        c['proposal_id']=f'N{i:03d}'
        search['candidates'].append(c)
    runner.save(search_path,search)
    old_plan['search_sha256']=runner.io.digest(search_path)
    # FR : Garder cohérent l'exemple de manifeste source déjà fourni.
    # EN: Keep the supplied source-manifest fixture internally consistent.
    reg11_path=Path(old_plan['search_result_path'])
    reg11=json.loads(reg11_path.read_text())
    reg11.update(search=search,search_sha256=old_plan['search_sha256'])
    runner.save(reg11_path,reg11)
    old_plan['search_result_sha256']=runner.io.digest(reg11_path)
    runner.save(old_manifest,old_plan)
    registry=prepare(search)
    registry_path=base/'declared-prior-registry.json'
    registry_sha=runner.save(registry_path,registry)
    entries,notes,media=[],[],{}
    for i,pid in enumerate(registry['selected_proposal_ids'],1):
        name=f'declared-prior-{i:02d}.png'
        media[name]='d'*64
        entries.append(dict(proposal_id=pid,status='generated_not_yet_inspected',sheet=name))
        notes.append(dict(proposal_id=pid,sheet=name,sheet_sha256='d'*64,
            visual_observation='Declared synthetic history fixture, not actual past inspection.'))
    contract=json.loads(Path(old_plan['contract_path']).read_text())
    hashes=[f['sha256'] for f in contract['frames']]
    result=dict(schema='gar-bounded-proposal-review-run-1',status='complete',registry=registry,
        registry_sha256=registry_sha,all_selected_media_generated=True,gallery=dict(entries=entries),
        media_sha256=media,source_pins=old_plan['source_pins'],manifest_sha256=runner.io.digest(old_manifest),
        execution_limits=runner.LIMITS,selection=contract['selection'],copies_unchanged=True,
        json_inputs_unchanged=True,copy_hashes_before=hashes,copy_hashes_after=hashes,
        input_kind='declared_synthetic_history_not_actual_inspection')
    observations=dict(schema='gar-internal-visual-observations-1',frozen_registry_sha256=registry_sha,
        source_proposals_preserved=True,selected_proposals_inspected=len(notes),observations=notes,
        input_kind='declared_synthetic_history_not_actual_inspection')
    rp,op=base/'declared-prior-result.json',base/'declared-prior-observations.json'
    runner.save(rp,result)
    runner.save(op,observations)
    plan=dict(schema='gar-reg13-input-1',mission='REG-13-deferred-review-batches',source_pins=pins,
        execution_limits=runner.LIMITS,media_limit=12,previous_manifest_json=old_manifest.read_text('utf-8'),
        batch_plan=runner.schedule(search,result,observations))
    for kind,p in [('search',search_path),('review_result',rp),('observations',op),('contract',Path(old_plan['contract_path']))]:
        plan[kind+'_path'],plan[kind+'_sha256']=str(p),runner.io.digest(p)
    manifest=base/'sealed-batches.json'
    runner.save(manifest,plan)
    return manifest


def main():
    """FR : Rendre chaque lot une fois, sans prétendre l'avoir inspecté.
    EN: Render each batch once, without claiming inspection. Frozen simulated
    history is distinguished from newly generated sheets and atlases.
    """
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    base=a.output.absolute()
    if not base.is_relative_to(ROOT/'local') or not no_links(base) or base.exists():
        p.error('Sortie locale neuve requise. / New local output required.')
    manifest=fixture(base,{n:runner.io.digest(ROOT/n) for n in runner.SOURCES})
    plan=json.loads(manifest.read_text())
    results=[]
    for batch in plan['batch_plan']['batches']:
        result=runner.run(manifest,runner.io.digest(manifest),batch['batch_id'],base/batch['batch_id'])
        results.append(dict(batch_id=batch['batch_id'],generated=result['gallery']['gallery']['generated_count'],
                            copies_unchanged=result['copies_unchanged'],status=result['status']))
    runner.save(base/'summary.json',dict(schema='gar-fictional-review-batches-summary-1',
        declared_history_not_actual_inspection=True,partition=plan['batch_plan'],batches=results,
        no_detector_or_fit=True,coordinator_visual_review_performed=False))
    print('Lots fictifs / Fictional batches:',len(results),[r['generated'] for r in results])
    raise SystemExit(0 if all(r['copies_unchanged'] and r['status']=='complete' for r in results) else 2)


if __name__=='__main__':main()
