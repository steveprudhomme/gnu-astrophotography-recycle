# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Diagnostic fictif public. EN: Public fictional diagnostic, no real FITS."""
import argparse
import json
from pathlib import Path

import numpy as np

from gar.process_guard import ROOT, no_links
from gar.star_shortage import annotated_view, diagnose


def fixture():
    """FR : Champ inventé indépendant des réserves. EN: Invented field independent of reserved sets."""
    y, x = np.indices((256, 256))
    a = np.random.default_rng(190719).normal(1000, 8, x.shape)+.15*x
    for cx, cy in [(30,30),(90,40),(180,25),(50,120),(140,110),(210,180),(40,215),(155,220)]:
        a += 350*np.exp(-((x-cx)**2+(y-cy)**2)/6)
    return a


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',required=True,type=Path)
    args=p.parse_args();out=args.output.absolute()
    if out.exists() or '..' in out.parts or not out.is_relative_to(ROOT/'local') or not no_links(out):
        p.error('Sortie locale neuve requise. / New local output required.')
    image=fixture();result=diagnose(image)
    out.mkdir(parents=True)
    (out/'diagnostic.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    annotated_view(image,result,out/'synthetic.png','SYNTHETIC - not an observation')
    print(json.dumps(dict(status=result['status'],stages=result['stages'],image_kind='synthetic')))
