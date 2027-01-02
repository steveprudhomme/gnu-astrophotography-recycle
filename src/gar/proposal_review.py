# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Registre et vues de revue, sans détecteur ni nouvelle mesure.
EN: Review registry and display views, without detection or new measurement.
Exact detection sharing and nearest reference features are descriptive only.
They never identify objects, merge proposals or automatically reject a signal.
"""
from collections import defaultdict
from copy import deepcopy
import json
import math

import numpy as np
from PIL import Image, ImageDraw

from .archive_gallery import _bounds, _sample, _gray, _mark
from .archive_processing import _map

MEDIA_LIMIT = 12


def prepare(search):
    """FR : Fixer la sélection avant pixels, conserver toutes les propositions.
    EN: Fix selection before pixels and retain every proposal. Neighbourhoods
    use the same-profile first-frame catalogue in native reference pixels.
    A nearest detection has no physical identity or stationary-star guarantee.
    """
    ids = search['frame_ids']
    if len(ids) != 8 or len(set(ids)) != 8 or search['reference_frame_id'] != ids[0]:
        raise ValueError('Huit poses ordonnées requises. / Eight ordered frames required.')
    candidates = search['candidates']
    pids = [c['proposal_id'] for c in candidates]
    if len(set(pids)) != len(pids) or any(not isinstance(p, str) or not p for p in pids):
        raise ValueError('Identifiants distincts requis. / Distinct proposal IDs required.')
    links, rows = defaultdict(set), []
    for c in candidates:
        kind, pid, points = c['kind'], c['proposal_id'], c['points']
        if kind not in ('point', 'diffuse', 'streak') or not points:
            raise ValueError('Proposition historique requise. / Historical proposal required.')
        if any(p['frame_id'] not in ids or not np.isfinite([p['x'],p['y']]).all() for p in points):
            raise ValueError('Positions natives finies requises. / Finite native positions required.')
        epochs = [ids.index(p['frame_id']) for p in points]
        row = dict(proposal_id=pid, kind=kind, supporting_frames=len(set(epochs)),
            recorded_epochs=sorted(set(epochs)), context_only_epochs=sorted(set(range(8))-set(epochs)),
            visual_status='deferred', source_status=c['review_status'],
            physical_identity_established=False, automatically_rejected=False,
            reference_neighbours=[], shared_detection_ids=[])
        if kind != 'streak':
            if len(set(epochs)) != len(points) or len(points) != len(c['detection']['points']):
                raise ValueError('Indices de détection incohérents. / Inconsistent detection indices.')
            frames = search['profiles'][kind]['frames']
            first = np.asarray(frames[0]['native_centres'], dtype=float).reshape(-1,2)
            for p, d in zip(points, c['detection']['points']):
                i, j = d['frame_index'], d['detection_index']
                index = p['native_detection_index']
                if (type(i) is not int or type(j) is not int or type(index) is not int
                        or i != ids.index(p['frame_id']) or not 0 <= j < len(frames[i]['selected_detection_indices'])
                        or index != frames[i]['selected_detection_indices'][j]
                        or not 0 <= index < len(frames[i]['native_centres'])
                        or [p['x'],p['y']] != frames[i]['native_centres'][index]):
                    raise ValueError('Position non liée au catalogue. / Position not bound to catalogue.')
                key = (kind, p['frame_id'], index)
                links[key].add(pid)
                row['shared_detection_ids'].append(list(key))
                if len(first):
                    distance = np.linalg.norm(first-np.array([p['aligned_x'],p['aligned_y']]),axis=1)
                    nearest = int(np.argmin(distance))
                    row['reference_neighbours'].append(dict(frame_id=p['frame_id'],
                        reference_detection_index=nearest, distance_native_pixels=float(distance[nearest])))
        rows.append(row)
    for row in rows:
        shared = set()
        for key in row['shared_detection_ids']:
            shared.update(links[tuple(key)]-{row['proposal_id']})
        row['other_proposals_sharing_detections'] = sorted(shared)
        indices = {n['reference_detection_index'] for n in row['reference_neighbours']}
        row['distinct_nearest_reference_features'] = len(indices) if indices else None
    streaks = sorted((c for c in candidates if c['kind']=='streak'), key=lambda c:c['proposal_id'])
    others = sorted((c for c in candidates if c['kind']!='streak'), key=lambda c:(
        -len({p['frame_id'] for p in c['points']}), c['rms_native_pixels'], c['proposal_id']))
    selected = [c['proposal_id'] for c in (streaks+others)[:MEDIA_LIMIT]]
    for row in rows:
        if row['proposal_id'] in selected:
            row['visual_status'] = 'selected_not_yet_inspected'
    return dict(schema='gar-proposal-review-registry-1', frame_ids=list(ids),
        proposal_count=len(rows), selected_proposal_ids=selected, media_limit=MEDIA_LIMIT,
        deferred_count=len(rows)-len(selected), proposals=rows,
        selection_rule='streak_id_then_descending_support_increasing_rms_id',
        new_detection_performed=False, new_fit_performed=False, new_temporal_association=False,
        reference_neighbour_is_descriptive_only=True, all_proposals_are_distinct_objects=False,
        human_review_performed=False, independent_validation=False,
        clock_qualified=False, absolute_astrometry_qualified=False)


def render(images, search, registry, output, progress=None):
    """FR : Montrer huit poses par fiche, même sans position conservée.
    EN: Show all eight epochs per card, including epochs without retained
    positions. Historical resampling is display only; arrays and source proposals
    stay unchanged. Fixed crop and first-usable contrast prevent recentering.
    """
    ids = search['frame_ids']
    if len(images) != 8 or any(np.asarray(a).ndim != 2 for a in images):
        raise ValueError('Huit images natives requises. / Eight native images required.')
    if registry != prepare(search):
        raise ValueError('Sélection figée différente. / Changed frozen selection.')
    output.mkdir(parents=True, exist_ok=False)
    by_id = {c['proposal_id']:c for c in search['candidates']}
    entries = []
    for ordinal, pid in enumerate(registry['selected_proposal_ids'],1):
        candidate = by_id[pid]
        points = deepcopy(candidate['points'])
        for p in points:
            # FR : Coordonner l'affichage seulement, sans modifier la proposition.
            # EN: Map display coordinates only, without changing the proposal.
            xy = _map([[p['x'],p['y']]],search['models'][p['frame_id']])[0]
            p['aligned_x'],p['aligned_y'] = map(float,xy)
        native_bounds, aligned_bounds = _bounds(points), _bounds(points,True)
        samples = [_sample(image,native_bounds) for image in images]
        contrast = None
        for sample in samples:
            finite = sample[np.isfinite(sample)]
            if len(finite):
                low, high = np.percentile(finite,[5,99.5])
                contrast = [float(low),float(max(high,low+1))]
                break
        if contrast is None:
            entries.append(dict(proposal_id=pid,status='refused_no_finite_crop', represented_epochs=[]))
            if progress: progress(deepcopy(entries))
            continue
        panels, contexts = [], []
        for i,(fid,image,sample) in enumerate(zip(ids,images,samples)):
            retained = [p for p in points if p['frame_id']==fid]
            raw = _gray(sample,contrast)
            marked = raw.copy()
            _mark(marked,retained,native_bounds)
            aligned = _gray(_sample(image,aligned_bounds,search['models'][fid]),contrast)
            _mark(aligned,retained,aligned_bounds,True)
            panel = Image.new('RGB',(624,248),'white')
            draw = ImageDraw.Draw(panel)
            label = 'positions conservees / retained positions' if retained else 'contexte sans position / context, no retained position'
            draw.text((4,2),f'{pid} | pose/frame {i+1}/8 | {label}',fill='black')
            for x,title,view in [(0,'Natif brut / Raw native',raw),(208,'Natif marque / Marked native',marked),
                                  (416,'Recale, affichage / Aligned display',aligned)]:
                draw.text((x+3,20),title,fill='black')
                panel.paste(view,(x,40))
            panels.append(panel)
            contexts.append(dict(epoch=i,frame_id=fid,retained_position_count=len(retained)))
        sheet = Image.new('RGB',(1248,992),'white')
        for i,panel in enumerate(panels): sheet.paste(panel,((i%2)*624,(i//2)*248))
        name = f'card-{ordinal:02d}'
        sheet.save(output/(name+'.png'))
        panels[0].save(output/(name+'.gif'),save_all=True,append_images=panels[1:],duration=700,loop=0,optimize=False)
        entries.append(dict(proposal_id=pid,status='generated_not_yet_inspected',sheet=name+'.png',gif=name+'.gif',
            represented_epochs=list(range(8)),epoch_contexts=contexts,contrast=contrast,
            native_bounds=[native_bounds[0].tolist(),native_bounds[1]],
            aligned_bounds=[aligned_bounds[0].tolist(),aligned_bounds[1]],
            playback_milliseconds=700,display_resampled=True,native_measurements_recomputed=False))
        if progress: progress(deepcopy(entries))
    lines = ['# Revue privee / Private review','',
        'Vues interpolees pour affichage ; aucune nouvelle mesure. / Resampled display, no new measurement.',
        'GIF : cadence artificielle 700 ms. / GIF: artificial 700 ms cadence.',
        'Positions absentes du rapport ne signifient pas objet absent. / No recorded position does not mean no object.','']
    for entry in entries:
        lines += ['## '+entry['proposal_id'],'',entry['status'],'']
        if entry.get('sheet'):
            lines += [f"![Huit poses : brut, marque et recale / Eight epochs: raw, marked and aligned]({entry['sheet']})",'',
                      f"[GIF, huit poses / Eight-epoch GIF]({entry['gif']})",'']
    (output/'index.md').write_text('\n'.join(lines),encoding='utf-8')
    report = dict(schema='gar-proposal-review-gallery-1',media_limit=MEDIA_LIMIT,
        selected_count=len(entries),generated_count=sum(e['status']=='generated_not_yet_inspected' for e in entries),
        entries=entries,all_epochs_in_generated_cards=True,display_only=True,observations_not_yet_written=True)
    (output/'gallery.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    return report
