# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Faisabilité et essai conditionnel sur quatre JSON scellés.
EN: Feasibility and conditional trial on four sealed JSON inputs. Use an
external resource monitor. Real graph witnesses and models stay private.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gar.vote_feasibility import analyze_reports
from gar.workset import no_links


def digest(path):
    """FR : Empreinte sans modification. EN: Hash without mutation."""
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def safe(value):
    """FR : Refuser liens et chemins étrangers. EN: Reject links and foreign paths."""
    path=Path(value)
    if not path.is_absolute():path=ROOT/path
    if not no_links(path) or not path.resolve().is_relative_to(ROOT/'local'):
        raise ValueError('Chemin local sans lien requis. / Local path without links required.')
    return path.resolve()


def run(manifest,expected,output):
    """FR : Vérifier les liens entre rapports avant le calcul.
    EN: Verify report provenance before calculation. No reference, vote or
    baseline result is changed by this reader.
    """
    manifest,output=safe(manifest),safe(output)
    if output.exists() or manifest.suffix!='.json' or manifest.stat().st_size>1024*1024 or digest(manifest)!=expected:
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan=json.loads(manifest.read_text('utf-8'));paths={}
    for kind in ('catalogues','previous','trace','provenance'):
        path=safe(plan[kind+'_path']);paths[kind]=path
        if path.suffix!='.json' or path.stat().st_size>4*1024*1024 or digest(path)!=plan[kind+'_sha256']:
            raise ValueError('Rapport non conforme. / Report does not match.')
    required={'src/gar/vote_feasibility.py','src/gar/triangle_budget_trace.py','src/gar/catalogue_pairing_all.py',
        'src/gar/catalogue_pairing.py','src/gar/controlled_registration.py','src/gar/registration.py'}
    if set(plan['source_pins'])!=required:raise ValueError('Épingles source requises. / Source pins required.')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    data={k:json.loads(p.read_text('utf-8')) for k,p in paths.items()}
    p5={k:v for k,v in plan['source_pins'].items() if k!='src/gar/vote_feasibility.py'}
    p4={k:v for k,v in p5.items() if k!='src/gar/triangle_budget_trace.py'}
    if (data['catalogues'].get('schema')!='gar-reg02-results-1' or data['catalogues'].get('complete') is not True
            or data['trace'].get('manifest_sha256')!=plan['provenance_sha256']
            or data['provenance'].get('previous_sha256')!=plan['previous_sha256']
            or data['provenance'].get('catalogues_sha256')!=plan['catalogues_sha256']
            or data['trace'].get('source_pins')!=p5 or data['provenance'].get('source_pins')!=p5
            or data['previous'].get('source_pins')!=p4):
        raise ValueError('Provenance incohérente. / Inconsistent provenance.')
    epochs=data['catalogues']['epochs']
    if len(epochs)!=8 or [e['epoch'] for e in epochs]!=list(range(8)):
        raise ValueError('Huit catalogues ordonnés requis. / Eight ordered catalogues required.')
    result=analyze_reports([e['local'] for e in epochs],data['previous'],data['trace'])
    for kind,path in paths.items():
        if digest(path)!=plan[kind+'_sha256']:raise ValueError('Entrée modifiée. / Input changed.')
    if digest(manifest)!=expected:raise ValueError('Manifeste modifié. / Manifest changed.')
    for name,sha in plan['source_pins'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Source modifiée. / Source changed.')
    result.update(input_kind='private_local_catalogues',inputs_unchanged=True,
        manifest_sha256=expected,source_pins=plan['source_pins'])
    output.mkdir(parents=True)
    (output/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n','utf-8')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--output',required=True);args=parser.parse_args()
    run(args.manifest,args.sha256,args.output)
