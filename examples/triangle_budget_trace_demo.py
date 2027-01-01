# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Atelier fictif de soutien des centres. EN: Fictional centre-support workshop."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.catalogue_pairing import pair_catalogues
from gar.catalogue_pairing_all import pair_catalogues_all
from gar.triangle_budget_trace import trace_catalogues


def fixture():
    """FR : Nouveaux centres fictifs irréguliers. EN: New irregular fictional centres."""
    rng=np.random.default_rng(20270107);points=rng.uniform(150,850,(57,2))
    angle=.08;r=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
    target=(points-500)@r.T+500+[12,-6];target=target[rng.permutation(len(target))]
    def cat(p,prefix):return dict(shape=[1000,1000],catalogue=[dict(local_id=f'{prefix}{i}',x_native=float(x),y_native=float(y)) for i,(x,y) in enumerate(p)])
    a,b=cat(points,'s'),cat(target,'r')
    for c in (a,b):
        for i,(x,y) in enumerate(rng.uniform(70,930,(6,2))):c['catalogue'].append(dict(local_id=f'd{i}',x_native=float(x),y_native=float(y)))
    return [a,b]


def main():
    """FR : Construire les entrées fictives puis tracer seulement.
    EN: Build fictional inputs, then trace only. Prior fixture generation may
    create models; the tracer itself never fits a new one.
    """
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=Path(__file__).resolve().parents[1]
    for p in (args.output,*args.output.parents):
        if p.is_symlink() or p.is_junction():parser.error('Lien refusé. / Link refused.')
    output=args.output.resolve()
    if output.exists() or not output.is_relative_to(root/'local'):parser.error('Nouveau dossier local requis. / New local directory required.')
    catalogues=fixture();previous=pair_catalogues_all(catalogues,pair_catalogues(catalogues))
    report=trace_catalogues(catalogues,previous)
    output.mkdir(parents=True)
    (output/'previous.json').write_text(json.dumps(previous,indent=2,allow_nan=False)+'\n','utf-8')
    (output/'trace.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n','utf-8')
    print('Atelier fictif terminé. / Fictional workshop complete.')


if __name__=='__main__':main()
