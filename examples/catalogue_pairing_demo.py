# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Atelier fictif d'appariement. EN: Fictional pairing workshop."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.catalogue_pairing import pair_catalogues


def fixture():
    """FR : Nouvelle géométrie irrégulière réservée. EN: New reserved irregular geometry."""
    rng=np.random.default_rng(20270102)
    points=rng.uniform(150,850,(60,2))
    angle=.12;r=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
    target=(points-500)@r.T+500+[8,-11]
    order=rng.permutation(60);target=target[order]
    def catalogue(p,prefix):
        return dict(shape=[1000,1000],catalogue=[dict(local_id=f'{prefix}{i}',x_native=float(x),y_native=float(y)) for i,(x,y) in enumerate(p)])
    source=catalogue(points,'s');reference=catalogue(target,'r')
    truth={f's{i}':f'r{int(np.flatnonzero(order==i)[0])}' for i in range(60)}
    return [source,reference],truth


def main():
    """FR : Sauver les prédictions avant comparaison. EN: Save predictions before truth comparison."""
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=Path(__file__).resolve().parents[1]
    for p in (args.output,*args.output.parents):
        if p.is_symlink() or p.is_junction():parser.error('Lien refusé. / Link refused.')
    output=args.output.resolve()
    if output.exists() or not output.is_relative_to(root/'local'):parser.error('Nouveau dossier local requis. / New local directory required.')
    catalogues,truth=fixture();result=pair_catalogues(catalogues)
    output.mkdir(parents=True)
    (output/'predictions.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n','utf-8')
    # FR : La vérité n'est jamais transmise à l'apparieur.
    # EN: Truth is never supplied to the matcher.
    (output/'truth.json').write_text(json.dumps(truth,indent=2)+'\n','utf-8')
    print('Atelier fictif terminé. / Fictional workshop complete.')


if __name__=='__main__':main()
