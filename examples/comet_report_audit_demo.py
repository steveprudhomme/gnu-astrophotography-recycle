# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Rapports fictifs sans image. EN: Fictional reports, no images or fitting."""
import argparse
from copy import deepcopy
import json
from pathlib import Path

from gar.comet_report_audit import audit
from gar.process_guard import ROOT,no_links


def fixture(n=40):
    """FR : Déclarer des métriques inventées. EN: Declare invented metrics, not measured stars."""
    ids=[f'{i+1:064x}:0' for i in range(8)];files=[];models={}
    for i,fid in enumerate(ids):
        h=dict(NAXIS=2,NAXIS1=512,NAXIS2=512,BITPIX=16,OBJECT='FICTIONAL',INSTRUME='FICTIONAL',
               FILTER='FICTIVE',BAYERPAT='GRBG',EXPTIME=10.,GAIN=80,DATE_OBS=f'2020-01-01T00:00:{i*5:02d}')
        h['DATE-OBS']=h.pop('DATE_OBS');sha=fid[:64]
        files.append(dict(sha256_copy=sha,sha256_before=sha,sha256_after=sha,
                          local_copy='X:/NEVER_OPEN/fiction.fit',hdus=[dict(hdu_index=0,type='PrimaryHDU',
                          cards=[dict(keyword=k,value=v) for k,v in h.items()])]))
        if i==0:
            models[fid]=dict(reference_identity=True,model_usable=True,reference_frame_id=ids[0],units='native_pixels')
        else:
            c=max(1,n//4)
            models[fid]=dict(reference_frame_id=ids[0],model_usable=True,strict_criteria_passed=True,units='native_pixels',
                training_indices=list(range(n-c)),control_indices=list(range(n-c,n)),
                metrics=dict(training=dict(matches=n-c),control=dict(matches=c,median_pixels=.25,
                            p95_pixels=.5,grid_cells_occupied=6,quadrants_occupied=4)))
    return dict(success=True,files=files),dict(context=f'fiction-{n}',window=dict(
        window_id=f'fiction-{n}',session_id='fictional-session',frame_ids=ids,frames_models=models))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();out=a.output.absolute()
    if out.exists() or '..' in out.parts or not out.is_relative_to(ROOT/'local') or not no_links(out):
        p.error('Sortie locale neuve requise. / New local output required.')
    workset,forty=fixture(40);_,thirty_nine=fixture(39)
    missing=deepcopy(forty);missing['context']='fiction-missing'
    missing['window']['frames_models'].pop(missing['window']['frame_ids'][1])
    result=audit(workset,[thirty_nine,forty,missing])
    out.mkdir(parents=True);(out/'audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status=result['status'],classifications=result['classifications'],images_read=0)))
