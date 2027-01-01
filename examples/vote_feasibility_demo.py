# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Matrice fictive et essai sur apprentissage seul. EN: Fictional matrix and training-only trial."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.vote_feasibility import analyze_votes,training_only_trial


def fixture():
    """FR : Une égalité fictive, une vraie position et un distracteur.
    EN: A fictional tie with one true position and one distractor. Truth is
    not supplied to hypothesis selection.
    """
    rng=np.random.default_rng(20270108)
    grid=np.array([(x,y) for y in [100,500,900] for x in [100,500,900]],dtype=float)
    points=np.vstack([grid+rng.uniform(-10,10,grid.shape),rng.uniform(150,850,(20,2)),[[575,650]]])
    angle=.05;r=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
    target=(points-500)@r.T+500+[12,-9];target=np.vstack([target,target[-1]+[140,-110]])
    def cat(p,prefix):return dict(shape=[1000,1000],catalogue=[dict(local_id=f'{prefix}{i}',x_native=float(x),y_native=float(y)) for i,(x,y) in enumerate(p)])
    votes=np.zeros((30,31),dtype=int)
    for i in range(29):votes[i,i]=10
    votes[29,29:31]=1
    return votes,cat(points,'s'),cat(target,'r'),[29,29]


def main():
    """FR : Sauver le résultat avant la réponse. EN: Save result before truth."""
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=Path(__file__).resolve().parents[1]
    for p in (args.output,*args.output.parents):
        if p.is_symlink() or p.is_junction():parser.error('Lien refusé. / Link refused.')
    output=args.output.resolve()
    if output.exists() or not output.is_relative_to(root/'local'):parser.error('Nouveau dossier local requis. / New local directory required.')
    v,source,reference,truth=fixture();analysis=analyze_votes(v);trial=training_only_trial(v,source,reference,analysis)
    output.mkdir(parents=True)
    (output/'result.json').write_text(json.dumps(dict(input_kind='synthetic',analysis=analysis,trial=trial),indent=2,allow_nan=False)+'\n','utf-8')
    (output/'truth.json').write_text(json.dumps(dict(true_ambiguous_edge=truth))+'\n','utf-8')
    print('Atelier fictif terminé. / Fictional workshop complete.')


if __name__=='__main__':main()
