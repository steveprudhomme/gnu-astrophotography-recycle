# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Nouvel atelier fictif de votes. EN: New fictional voting workshop."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.catalogue_pairing import pair_catalogues
from gar.catalogue_pairing_all import pair_catalogues_all


def fixture():
    """FR : Géométrie réservée, avec distracteurs. EN: Reserved geometry with distractors."""
    rng=np.random.default_rng(20270105);points=rng.uniform(140,860,(58,2))
    angle=-.09;r=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
    target=(points-500)@r.T+500+[-9,13];order=rng.permutation(len(points));target=target[order]
    def cat(p,prefix):return dict(shape=[1000,1000],catalogue=[dict(local_id=f'{prefix}{i}',x_native=float(x),y_native=float(y)) for i,(x,y) in enumerate(p)])
    a,b=cat(points,'s'),cat(target,'r')
    for c in (a,b):
        for i,(x,y) in enumerate(rng.uniform(80,920,(5,2))):c['catalogue'].append(dict(local_id=f'd{i}',x_native=float(x),y_native=float(y)))
    truth={f's{i}':f'r{int(np.flatnonzero(order==i)[0])}' for i in range(len(points))}
    return [a,b],truth


def main():
    """FR : Sauver les propositions avant les réponses. EN: Save proposals before answers."""
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=Path(__file__).resolve().parents[1]
    for p in (args.output,*args.output.parents):
        if p.is_symlink() or p.is_junction():parser.error('Lien refusé. / Link refused.')
    output=args.output.resolve()
    if output.exists() or not output.is_relative_to(root/'local'):parser.error('Nouveau dossier local requis. / New local directory required.')
    catalogues,truth=fixture();baseline=pair_catalogues(catalogues);result=pair_catalogues_all(catalogues,baseline)
    output.mkdir(parents=True)
    (output/'baseline.json').write_text(json.dumps(baseline,indent=2,allow_nan=False)+'\n','utf-8')
    (output/'predictions.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n','utf-8')
    (output/'truth.json').write_text(json.dumps(truth,indent=2)+'\n','utf-8')
    print('Atelier fictif terminé. / Fictional workshop complete.')


if __name__=='__main__':main()
