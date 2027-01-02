# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Bornes fictives, sans image. EN: Fictional capacity bounds, no images."""
import argparse
from copy import deepcopy
import numpy as np
from gar.control_capacity import audit
from pathlib import Path
import json


def fixture(n=40,reuse=False):
    """FR : Centres déclarés pour contrôler les comptages, jamais mesurés.
    EN: Declared centres for count checks, never measurements. Optional duplicate
    coordinates across groups illustrate separate matching, not realistic stars.
    """
    points=np.column_stack([np.arange(n)*10.,np.zeros(n)])
    c=max(1,n//4);train=list(range(n-c));control=list(range(n-c,n))
    source=points.copy()
    if reuse:source[control]=source[:c]
    ids=[f'fiction-{i}' for i in range(8)]
    rows=[dict(frame_id=ids[0],native_centres=points.tolist())]
    for fid in ids[1:]:
        rows.append(dict(frame_id=fid,native_centres=source.tolist(),model_status='declared_fixture',
            model=dict(reference_frame_id=ids[0],rotation_matrix=[[1.,0.],[0.,1.]],translation_pixels=[0.,0.],
                training_indices=train,control_indices=control,metrics=dict(training=dict(matches=n-c),control=dict(matches=c)))))
    return dict(frame_ids=ids,reference_frame_id=ids[0],frames=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    from gar.workset import no_links
    base=a.output.absolute();root=Path(__file__).resolve().parents[1]
    if base.exists() or not base.is_relative_to(root/'local') or not no_links(base):p.error('Sortie locale neuve requise. / New local output required.')
    base.mkdir(parents=True)
    for n in (39,40):
        (base/f'{n}.json').write_text(json.dumps(audit(fixture(n)),indent=2)+'\n',encoding='utf-8')
    (base/'reused-reference.json').write_text(json.dumps(audit(fixture(40,True)),indent=2)+'\n',encoding='utf-8')
    print('Fictif / Synthetic: 39 insufficient; 40 count-capacity possible, admission not established.')
