# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Comparer deux règles depuis des JSON scellés, sans FITS.
EN: Compare two rules from sealed JSON without FITS. Use an external resource
monitor; real positions, votes and models remain private.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.catalogue_pairing_all import pair_catalogues_all
from gar.workset import no_links


def digest(path):
    """FR : Empreinte en lecture seule. EN: Read-only hash."""
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def safe(value):
    """FR : Refuser liens et chemins étrangers. EN: Reject links and foreign paths."""
    path=Path(value)
    if not path.is_absolute():path=ROOT/path
    if not no_links(path) or not path.resolve().is_relative_to(ROOT/'local'):
        raise ValueError('Chemin local sans lien requis. / Local path without links required.')
    return path.resolve()


def run(manifest,expected,output):
    """FR : Vérifier avant le calcul puis conserver les deux méthodes.
    EN: Verify before calculation, then retain both methods without choosing
    whichever happened to pass a real frame.
    """
    manifest,output=safe(manifest),safe(output)
    if output.exists() or manifest.suffix!='.json' or manifest.stat().st_size>1024*1024 or digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan=json.loads(manifest.read_text('utf-8'));paths={}
    for kind in ('catalogues','baseline'):
        path=safe(plan[kind+'_path']);paths[kind]=path
        if path.suffix!='.json' or path.stat().st_size>4*1024*1024 or digest(path)!=plan[kind+'_sha256']:
            raise ValueError('Rapport non conforme. / Report does not match.')
    required={'src/gar/catalogue_pairing_all.py','src/gar/catalogue_pairing.py',
              'src/gar/controlled_registration.py','src/gar/registration.py'}
    if set(plan['source_pins'])!=required:
        raise ValueError('Épingles source requises. / Source pins required.')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    catalogues=json.loads(paths['catalogues'].read_text('utf-8'));baseline=json.loads(paths['baseline'].read_text('utf-8'))
    if (catalogues.get('schema')!='gar-reg02-results-1' or catalogues.get('complete') is not True
            or baseline.get('input_sha256')!=plan['catalogues_sha256']):
        raise ValueError('Provenance incohérente. / Inconsistent provenance.')
    epochs=catalogues['epochs']
    if len(epochs)!=8 or [e['epoch'] for e in epochs]!=list(range(8)):
        raise ValueError('Huit catalogues ordonnés requis. / Eight ordered catalogues required.')
    result=pair_catalogues_all([e['local'] for e in epochs],baseline)
    for kind,path in paths.items():
        if digest(path)!=plan[kind+'_sha256']:raise ValueError('Entrée modifiée. / Input changed.')
    if digest(manifest)!=expected:raise ValueError('Manifeste modifié. / Manifest changed.')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    result.update(input_kind='private_local_catalogues',inputs_unchanged=True,
        manifest_sha256=expected,source_pins=plan['source_pins'])
    output.mkdir(parents=True)
    (output/'report.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n','utf-8')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--output',required=True);args=parser.parse_args()
    run(args.manifest,args.sha256,args.output)
