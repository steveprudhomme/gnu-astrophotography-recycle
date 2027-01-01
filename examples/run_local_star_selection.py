# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Lire huit copies scellées, sans cible au détecteur.
EN: Read eight sealed local copies, without a target hint to the detector.
Run under a resource monitor. Outputs are private catalogue measurements only.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from astropy.io import fits
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.workset import no_links
from gar.registration import detect
from gar.local_star_selection import select_local_stars


def safe(value):
    """FR : Refuser liens et chemins étrangers. EN: Reject links and foreign paths."""
    path=Path(value)
    if not path.is_absolute():path=ROOT/path
    if not no_links(path) or not path.resolve().is_relative_to(ROOT/'local'):
        raise ValueError('Chemin local sans lien requis. / Local path without links required.')
    return path.resolve()


def digest(path):
    """FR : Empreinte en lecture seule. EN: Read-only file hash."""
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def run(manifest,expected,output):
    """FR : Sceller les entrées, puis conserver chaque refus. EN: Seal inputs, then retain every refusal."""
    manifest,output=safe(manifest),safe(output)
    if output.exists() or manifest.stat().st_size>1024*1024 or digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan=json.loads(manifest.read_text('utf-8'))
    frames=plan['frames']
    if (plan['schema']!='gar-reg02-input-1' or len(frames)!=8 or
            [f['epoch'] for f in frames]!=list(range(8)) or len({f['path'] for f in frames})!=8):
        raise ValueError('Huit poses sélectionnées requises. / Eight selected frames required.')
    required={'src/gar/local_star_selection.py','src/gar/registration.py'}
    if set(plan['source_pins'])!=required:
        raise ValueError('Épingles source requises. / Source pins required.')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    # FR : Vérifier toutes les copies avant le premier pixel.
    # EN: Check every copy before the first pixel is loaded.
    paths=[safe(f['path']) for f in frames]
    for f,path in zip(frames,paths):
        if path.suffix.lower() not in ('.fit','.fits') or digest(path)!=f['sha256']:
            raise ValueError('Copie non conforme. / Copy does not match.')
    output.mkdir(parents=True)
    results=[]
    for frame,path in zip(frames,paths):
        if digest(path)!=frame['sha256']:raise ValueError('Copie modifiée. / Copy changed.')
        with fits.open(path,mode='readonly',memmap=False) as hdus:
            image=np.asarray(hdus[0].data,dtype=float).copy()
        del hdus
        if list(image.shape)!=frame['shape']:
            raise ValueError('Dimensions modifiées. / Shape changed.')
        record=dict(epoch=frame['epoch'],input_sha256=frame['sha256'])
        try:
            old,stats=detect(image)
            record['historical']=dict(selected=len(old),statistics=stats)
        except ValueError as exc:record['historical']=dict(status='refused',reason=str(exc))
        try:record['local']=select_local_stars(image)
        except ValueError as exc:record['local']=dict(status='refused',reason=str(exc))
        del image
        if digest(path)!=frame['sha256']:raise ValueError('Copie modifiée. / Copy changed.')
        record['input_unchanged']=True
        results.append(record)
        (output/f'epoch-{frame["epoch"]}.json').write_text(json.dumps(record,indent=2,allow_nan=False)+'\n','utf-8')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    if digest(manifest)!=expected:raise ValueError('Manifeste modifié. / Manifest changed.')
    summary=dict(schema='gar-reg02-results-1',input_kind='private_local_copies',complete=True,
        manifest_sha256=expected,epochs=results,matching_performed=False,
        registration_qualified=False,COM01_gate_passed=False)
    (output/'report.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n','utf-8')
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    run(args.manifest,args.sha256,args.output)
