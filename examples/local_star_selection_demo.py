# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Atelier fictif de sélection locale. EN: Fictional local-selection workshop."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.local_star_selection import select_local_stars
from gar.registration import detect


def fixture(amplitude=600):
    """FR : Étoiles fictives sur un gradient. EN: Fictional stars on a gradient."""
    rng=np.random.default_rng(20270101)
    y,x=np.mgrid[:1024,:1024]
    image=1000+1.8*x+0.7*y+rng.normal(0,6,x.shape)
    stars=np.array([(a,b) for b in range(90,960,110) for a in range(90,960,110)],dtype=float)
    stars+=rng.uniform(-12,12,stars.shape)
    for a,b in stars:image+=amplitude*np.exp(-((x-a)**2+(y-b)**2)/(2*1.7**2))
    return image,stars


def main():
    """FR : Écrire seulement une sortie neuve locale. EN: Write only a new local output."""
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=Path(__file__).resolve().parents[1]
    for p in (args.output,*args.output.parents):
        if p.is_symlink() or p.is_junction():parser.error('Lien refusé. / Link refused.')
    output=args.output.resolve()
    if not output.is_relative_to(root/'local') or output.exists():parser.error('Nouveau dossier local requis. / New local directory required.')
    image,truth=fixture();report=select_local_stars(image)
    try:old,_=detect(image);historical=len(old)
    except ValueError:historical=None
    report=dict(input_kind='synthetic',local=report,historical_selected=historical,
                injected_truth_native=truth.tolist())
    output.mkdir(parents=True)
    (output/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n','utf-8')
    print('Atelier fictif terminé. / Fictional workshop complete.')


if __name__=='__main__':main()
