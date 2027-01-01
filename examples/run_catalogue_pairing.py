# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Apparier huit catalogues JSON scellés, sans FITS.
EN: Pair eight sealed JSON catalogues without FITS. Use an external resource
monitor. Results and input-centre coordinates remain private.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.catalogue_pairing import pair_catalogues
from gar.workset import no_links


def digest(path):
    """FR : Empreinte sans modification. EN: Hash without mutation."""
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def safe(value):
    """FR : Refuser liens et chemins hors espace local. EN: Reject links and paths outside local workspace."""
    p=Path(value)
    if not p.is_absolute():p=ROOT/p
    if not no_links(p) or not p.resolve().is_relative_to(ROOT/'local'):
        raise ValueError('Chemin local sans lien requis. / Local path without links required.')
    return p.resolve()


def run(manifest,expected,output):
    """FR : Vérifier toutes les entrées avant appariement. EN: Check all inputs before pairing."""
    manifest,output=safe(manifest),safe(output)
    if output.exists() or manifest.suffix!='.json' or manifest.stat().st_size>1024*1024 or digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan=json.loads(manifest.read_text('utf-8'))
    source=safe(plan['input_path'])
    if source.suffix!='.json' or source.stat().st_size>4*1024*1024 or digest(source)!=plan['input_sha256']:
        raise ValueError('Rapport non conforme. / Report does not match.')
    required={'src/gar/catalogue_pairing.py','src/gar/registration.py','src/gar/controlled_registration.py'}
    if set(plan['source_pins'])!=required:
        raise ValueError('Épingles source requises. / Source pins required.')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    report=json.loads(source.read_text('utf-8'))
    if report.get('schema')!='gar-reg02-results-1' or report.get('complete') is not True:
        raise ValueError('Rapport REG-02 complet requis. / Complete REG-02 report required.')
    epochs=report['epochs']
    if len(epochs)!=8 or [e['epoch'] for e in epochs]!=list(range(8)):
        raise ValueError('Huit catalogues ordonnés requis. / Eight ordered catalogues required.')
    catalogues=[e['local'] for e in epochs]
    result=pair_catalogues(catalogues)
    if digest(source)!=plan['input_sha256'] or digest(manifest)!=expected:
        raise ValueError('Entrée modifiée. / Input changed.')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    result.update(input_kind='private_local_catalogues',input_sha256=plan['input_sha256'],
                  input_unchanged=True,manifest_sha256=expected)
    output.mkdir(parents=True)
    (output/'report.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n','utf-8')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--output',required=True);args=parser.parse_args()
    run(args.manifest,args.sha256,args.output)
