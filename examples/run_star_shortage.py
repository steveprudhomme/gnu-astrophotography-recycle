# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Deux copies explicites, sans recalage. EN: Two explicit copies, no fitting."""
import argparse
import hashlib
import importlib
from importlib.metadata import version
import json
import os
from pathlib import Path

from gar.process_guard import ROOT, no_links, run_guarded


def local(value):
    """FR : Refuser chemins externes et liens. EN: Reject external paths and links."""
    p=Path(value).absolute()
    if '..' in p.parts or not p.is_relative_to(ROOT/'local') or not no_links(p):
        raise ValueError('Chemin local requis. / Local unlinked path required.')
    return p


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def read(path, expected):
    if path.stat().st_size>1024**2 or digest(path)!=expected:
        raise ValueError('JSON modifié ou trop grand. / Changed or oversized JSON.')
    return json.loads(path.read_bytes())


def verify(manifest, expected):
    """FR : Vérifier provenance et sélection avant pixels.
    EN: Check selection, exact source/library pins and both local copies before
    pixels. The manifest is fixed outside this runner; no file discovery occurs.
    """
    plan=read(local(manifest),expected)
    if plan.get('mission')!='REG-19-two-copy-diagnostic':
        raise ValueError('Mandat REG-19 requis. / REG-19 mandate required.')
    selection=read(local(plan['selection_path']),plan['selection_sha256'])
    if (selection.get('schema')!='gar-star-shortage-selection-1' or len(selection.get('cases',[]))!=2
            or [c['label'] for c in selection['cases']]!=['case_a_refused','case_b_accepted']):
        raise ValueError('Deux cas scellés requis. / Two sealed cases required.')
    for name,sha in plan['source_pins'].items():
        path=(ROOT/name).absolute()
        if '..' in path.parts or not path.is_relative_to(ROOT) or not no_links(path) or digest(path)!=sha:
            raise ValueError('Source modifiée. / Changed source.')
    for name,sha in plan['library_pins'].items():
        if name not in ('photutils.detection.daofinder','photutils.detection.core'):
            raise ValueError('Bibliothèque non prévue. / Unplanned library.')
        if digest(Path(importlib.import_module(name).__file__))!=sha:
            raise ValueError('Bibliothèque modifiée. / Changed library.')
    for name,expected_version in plan['dependencies'].items():
        if version(name)!=expected_version:
            raise ValueError('Version différente. / Changed dependency version.')
    for name,sha in selection['evidence'].items():
        if digest(local(ROOT/name))!=sha:
            raise ValueError('Preuve historique différente. / Changed historical evidence.')
    for case in selection['cases']:
        path=local(case['path'])
        if path.suffix.lower() not in ('.fit','.fits','.fts') or path.stat().st_size!=case['size'] or digest(path)!=case['sha256']:
            raise ValueError('Copie différente. / Changed copy.')
    return plan,selection


def worker(args):
    """FR : Tracer deux copies une à une. EN: Trace two copies sequentially, never fit."""
    from gar.archive_survey import _load_images
    from gar.star_shortage import annotated_view,diagnose
    plan,selection=verify(args.manifest,args.sha256)
    output=local(args.output);rows=[]
    for case in selection['cases']:
        h=case['header']
        frames=[dict(local_copy=case['path'],hdu_index=case['hdu'],dimensions=[h['NAXIS2'],h['NAXIS1']],metadata=h)]
        image=_load_images(frames)[0]
        result=diagnose(image,case['expected_centres'],case['expected_statistics'])
        result.update(label=case['label'],saved_model_status=case['saved_model_status'],
                      input_sha256=case['sha256'])
        annotated_view(image,result,output/(case['label']+'.png'),case['label']+' REAL PRIVATE')
        del image
        rows.append(result)
        (output/'task-progress.json').write_text(json.dumps(dict(completed=len(rows),total=2))+'\n',encoding='utf-8')
    verify(args.manifest,args.sha256)
    report=dict(schema='gar-star-shortage-run-1',status='complete',frames=rows,
                known_confounders=selection['known_confounders'],causal_conclusion_established=False,
                detector_calls=2,fit_calls=0,reserved_replayed=False,USB_access=False,
                input_hashes_unchanged=True,selection_sha256=plan['selection_sha256'])
    (output/'analysis.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest',required=True)
    p.add_argument('--sha256',required=True)
    p.add_argument('--output',required=True)
    p.add_argument('--worker',action='store_true',help=argparse.SUPPRESS)
    a=p.parse_args()
    if a.worker:
        if not os.environ.get('_GAR_GUARDED_WORKER'):
            p.error('Processus surveillé requis. / Monitored worker required.')
        worker(a)
    else:
        verify(a.manifest,a.sha256)
        result=run_guarded(Path(__file__).absolute(),[
            '--manifest',str(local(a.manifest)),'--sha256',a.sha256,
            '--output',str(local(a.output)),'--worker'],local(a.output))
        print(json.dumps(dict(status=result['status'],reason=result['reason'],cleanup_verified=result['cleanup_verified'])))
        raise SystemExit(0 if result['status']=='complete' and result['cleanup_verified'] else 2)
