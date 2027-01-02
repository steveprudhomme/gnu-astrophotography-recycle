# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Étendre la revue sans nouvelle détection ou mesure.
EN: Extend review without new detection or measurement. Previous observations
are provenance records, not physical identifications or independent validation.
"""
from copy import deepcopy
import hashlib
import json

from PIL import Image,ImageDraw

from .proposal_review import prepare,render,MEDIA_LIMIT


def schedule(search,previous,observations):
    """FR : Partition exhaustive des propositions sans observation antérieure.
    EN: Exhaustively partition proposals without a previous observation. Require
    bindings to the previous frozen registry and recorded sheet hashes. Merely
    generated cards must never be silently marked inspected or skipped.
    """
    registry=prepare(search)
    raw=(json.dumps(registry,indent=2,allow_nan=False)+'\n').encode('utf-8')
    if (previous.get('schema')!='gar-bounded-proposal-review-run-1'
            or previous.get('status')!='complete' or previous.get('registry')!=registry
            or previous.get('registry_sha256')!=hashlib.sha256(raw).hexdigest()
            or previous.get('all_selected_media_generated') is not True
            or observations.get('schema')!='gar-internal-visual-observations-1'
            or observations.get('frozen_registry_sha256')!=previous['registry_sha256']
            or observations.get('source_proposals_preserved') is not True):
        raise ValueError('Historique de revue lié requis. / Bound review history required.')
    notes=observations.get('observations',[])
    inspected=[n['proposal_id'] for n in notes]
    selected=registry['selected_proposal_ids']
    if (len(set(inspected))!=len(inspected) or set(inspected)!=set(selected)
            or observations.get('selected_proposals_inspected')!=len(selected)):
        raise ValueError('Observations antérieures incomplètes. / Incomplete previous observations.')
    entries={e['proposal_id']:e for e in previous['gallery']['entries']}
    for note in notes:
        entry=entries[note['proposal_id']]
        if (entry.get('status')!='generated_not_yet_inspected' or note.get('sheet')!=entry.get('sheet')
                or note.get('sheet_sha256')!=previous['media_sha256'].get(entry.get('sheet'))
                or not isinstance(note.get('visual_observation'),str) or not note['visual_observation'].strip()):
            raise ValueError('Observation sans preuve de planche. / Observation lacks sheet evidence.')
    candidates=search['candidates']
    ordered=sorted(candidates,key=lambda c:(0,c['proposal_id']) if c['kind']=='streak' else (
        1,-len({p['frame_id'] for p in c['points']}),c['rms_native_pixels'],c['proposal_id']))
    remaining=[c['proposal_id'] for c in ordered if c['proposal_id'] not in set(inspected)]
    batches=[dict(batch_id=f'B{i//MEDIA_LIMIT+1:03d}',proposal_ids=remaining[i:i+MEDIA_LIMIT])
             for i in range(0,len(remaining),MEDIA_LIMIT)]
    return dict(schema='gar-deferred-review-schedule-1',source_proposal_count=len(candidates),
        previous_inspected_ids=sorted(inspected),remaining_count=len(remaining),batches=batches,
        media_limit_per_batch=MEDIA_LIMIT,all_members_fixed_before_pixels=True,
        new_detection_performed=False,new_fit_performed=False,new_temporal_association=False,
        human_review_performed=False,independent_validation=False)


def render_batch(images,search,batch,output,progress=None):
    """FR : Adapter seulement la liste d'affichage, moteur REG-12 conservé.
    EN: Adapt only the display list, preserving the REG-12 renderer. Catalogues,
    transforms and retained points remain exactly those in the frozen search.
    Detailed sheets/GIFs are generated before any atlas is assembled.
    """
    ids=batch['proposal_ids']
    by_id={c['proposal_id']:c for c in search['candidates']}
    if not 1<=len(ids)<=MEDIA_LIMIT or len(set(ids))!=len(ids) or not set(ids)<=set(by_id):
        raise ValueError('Lot explicite de une à douze fiches requis. / Explicit one-to-twelve-card batch required.')
    subset=deepcopy(search)
    subset['candidates']=[deepcopy(by_id[p]) for p in ids]
    registry=prepare(subset)
    if registry['selected_proposal_ids']!=ids:
        raise ValueError('Ordre de lot différent. / Changed batch order.')
    gallery=render(images,subset,registry,output,progress)
    atlases=[]
    generated=[e for e in gallery['entries'] if e['status']=='generated_not_yet_inspected']
    for start in range(0,len(generated),4):
        group=generated[start:start+4]
        atlas=Image.new('RGB',(832,32+240*len(group)),'white')
        draw=ImageDraw.Draw(atlas)
        draw.text((3,2),f"{batch['batch_id']} | Atlas reduit / Reduced display atlas | epochs 1 ... 8",fill='black')
        for row,entry in enumerate(group):
            y=32+row*240
            draw.text((3,y),entry['proposal_id']+' | haut: natif sans marque / top: unmarked native',fill='black')
            draw.text((3,y+12),'bas: recale marque / bottom: marked aligned | no new measurement',fill='black')
            with Image.open(output/entry['sheet']) as sheet:
                for epoch in range(8):
                    x0,y0=(epoch%2)*624,(epoch//2)*248+40
                    for offset,dy in [(0,24),(416,128)]:
                        crop=sheet.crop((x0+offset,y0,x0+offset+208,y0+208))
                        atlas.paste(crop.resize((104,104),Image.Resampling.BILINEAR),(epoch*104,y+dy))
        name=f'atlas-{start//4+1:02d}.png'
        atlas.save(output/name)
        atlases.append(dict(file=name,proposal_ids=[e['proposal_id'] for e in group],
            epochs=list(range(8)),display_crop_pixels=104,source_crop_pixels=208,
            views=['unmarked_native','marked_aligned'],full_native_resolution_inspection=False))
    report=dict(schema='gar-deferred-review-gallery-1',batch_id=batch['batch_id'],
        source_proposal_count=len(search['candidates']),display_subset_ids=ids,
        gallery=gallery,atlases=atlases,detector_calls=0,registration_fit_calls=0,
        reviewed_proposal_count=0,observations_not_yet_written=True)
    (output/'batch-gallery.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    return report
