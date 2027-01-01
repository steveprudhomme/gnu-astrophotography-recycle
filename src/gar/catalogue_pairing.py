# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Paires géométriques conditionnelles, sans lecture des pixels.
EN: Conditional geometric pairs without reading pixels. Control positions
participate in pair assignment, but never in the fitted transform. This is
not independent identity validation or an unbiased accuracy assessment.
"""
import numpy as np
from scipy.spatial import cKDTree
from .registration import triangles, metrics, CRITERIA, PARAMETERS
from .controlled_registration import fit_controlled


def read_catalogue(catalogue):
    """FR : Valider centres natifs et identifiants locaux. EN: Validate native centres and local IDs."""
    if not isinstance(catalogue,dict) or not {'shape','catalogue'}<=catalogue.keys():
        raise ValueError('Catalogue requis. / Catalogue required.')
    shape=catalogue['shape'];rows=catalogue['catalogue']
    if (not isinstance(shape,list) or len(shape)!=2 or
            any(type(n) is not int or n<=0 for n in shape) or not isinstance(rows,list)):
        raise ValueError('Catalogue mal formé. / Malformed catalogue.')
    if any(not isinstance(r,dict) or not {'local_id','x_native','y_native'}<=r.keys() for r in rows):
        raise ValueError('Centre mal formé. / Malformed centre.')
    ids=[r['local_id'] for r in rows]
    if any(not isinstance(i,str) or not i.strip() for i in ids) or len(set(ids))!=len(ids):
        raise ValueError('Identifiants uniques requis. / Unique identifiers required.')
    coords=[[r['x_native'],r['y_native']] for r in rows]
    if any(type(v) not in (int,float) for xy in coords for v in xy):
        raise ValueError('Coordonnées numériques requises. / Numeric coordinates required.')
    p=np.asarray(coords,dtype=float).reshape(-1,2)
    if (not np.isfinite(p).all() or np.any(p<0) or np.any(p>=[shape[1],shape[0]])
            or len(np.unique(p,axis=0))!=len(p)):
        raise ValueError('Centres uniques dans le domaine requis. / Unique in-domain centres required.')
    return p,ids,shape


def reserve_ten(points,shape):
    """FR : Dix témoins répartis, sans résidus. EN: Ten spatial controls without residuals.
    Prioritize unvisited grid cells inside each quadrant, then populated cells.
    """
    h,w=shape;buckets={}
    for i,(x,y) in enumerate(points):
        key=(int(y>=h/2),int(x>=w/2),int(3*y/h),int(3*x/w))
        buckets.setdefault(key,[]).append(i)
    selected=[];visited=set();target=min(10,len(points))
    while len(selected)<target:
        for q in [(0,0),(0,1),(1,0),(1,1)]:
            choices=[k for k,v in buckets.items() if k[:2]==q and v]
            if choices:
                key=min(choices,key=lambda k:(k[2:] in visited,-len(buckets[k]),k))
                selected.append(buckets[key].pop(0));visited.add(key[2:])
            if len(selected)==target:break
    controls=np.sort(selected).astype(int)
    training=np.setdiff1d(np.arange(len(points)),controls)
    spread=metrics(np.asarray(points)[controls],np.zeros((len(controls),2)),shape)
    eligible=(len(training)>=CRITERIA['min_training'] and len(controls)>=CRITERIA['min_control']
        and spread['grid_cells_occupied']>=CRITERIA['min_grid_cells']
        and spread['quadrants_occupied']==CRITERIA['required_quadrants'])
    return dict(training_indices=training.tolist(),control_indices=controls.tolist(),
        grid_cells=spread['grid_cells_occupied'],quadrants=spread['quadrants_occupied'],
        eligible=bool(eligible),selection='fixed_ten_spatial_v1')


def unique_mutual_votes(votes):
    """FR : Refuser les maxima ex æquo. EN: Refuse tied maxima rather than pick arbitrarily."""
    v=np.asarray(votes)
    if v.ndim!=2 or not v.size:return [],[]
    pairs=[];ambiguous=[]
    for i,row in enumerate(v):
        maximum=row.max()
        if maximum<=0:continue
        winners=np.flatnonzero(row==maximum)
        if len(winners)!=1:
            ambiguous.append(i);continue
        j=int(winners[0]);column=np.flatnonzero(v[:,j]==v[:,j].max())
        if len(column)==1 and column[0]==i:pairs.append((i,j,int(maximum)))
        else:ambiguous.append(i)
    return pairs,ambiguous


def geometric_pairs(source,reference):
    """FR : Voter avant tout modèle. EN: Vote before any model, using fixed historical limits."""
    a=np.asarray(source)[:PARAMETERS['triangle_brightest']]
    b=np.asarray(reference)[:PARAMETERS['triangle_brightest']]
    votes=np.zeros((len(a),len(b)),dtype=int)
    if len(a)<3 or len(b)<3:return dict(pairs=[],ambiguous_source=[],votes=votes.tolist(),triangles_used=0)
    lengths_a,ids_a,sign_a=triangles(a);lengths_b,ids_b,sign_b=triangles(b)
    count=0
    if len(lengths_a) and len(lengths_b):
        distance,index=cKDTree(lengths_b).query(lengths_a)
        candidates=np.flatnonzero((distance<=PARAMETERS['triangle_tolerance_pixels'])&(sign_a==sign_b[index]))
        candidates=candidates[np.lexsort((candidates,distance[candidates]))[:PARAMETERS['max_hypotheses']]]
        count=len(candidates)
        np.add.at(votes,(ids_a[candidates].ravel(),ids_b[index[candidates]].ravel()),1)
    pairs,ambiguous=unique_mutual_votes(votes)
    return dict(pairs=[list(p) for p in pairs],ambiguous_source=ambiguous,
        votes=votes.tolist(),triangles_used=count,source_considered=len(a),reference_considered=len(b))


def choose_reference(catalogues):
    """FR : Choisir sans regarder les succès d'appariement. EN: Choose without examining pairing success."""
    choices=[];capacity=[]
    for epoch,c in enumerate(catalogues):
        p,_,shape=read_catalogue(c);split=reserve_ten(p,shape)
        capacity.append(dict(epoch=epoch,selected=len(p),partition=split))
        if split['eligible']:choices.append((-len(p),epoch))
    return (min(choices)[1] if choices else None),capacity


def pair_catalogues(catalogues):
    """FR : Apparier puis contrôler une seule fois. EN: Pair then check once; never retry on controls."""
    validated=[read_catalogue(c) for c in catalogues]
    if not validated or any(v[2]!=validated[0][2] for v in validated):
        raise ValueError('Dimensions communes requises. / Common dimensions required.')
    reference,capacity=choose_reference(catalogues)
    result=dict(schema='gar-catalogue-pairing-1',reference_epoch=reference,capacity=capacity,
        epochs=[],COM01_gate_passed=False,independent_identity_validation=False,
        controls_participate_in_assignment=True,controls_participate_in_fit=False)
    if reference is None:return dict(result,status='blocked_no_reference')
    b,bids,shape=validated[reference]
    for epoch,(a,aids,_) in enumerate(validated):
        record=dict(epoch=epoch)
        if epoch==reference:
            result['epochs'].append(dict(record,status='reference_identity_not_a_control',model_usable=False));continue
        if len(a)<CRITERIA['min_training']+CRITERIA['min_control']:
            result['epochs'].append(dict(record,status='blocked_catalogue_count',model_usable=False));continue
        proposals=geometric_pairs(a,b);pairs=proposals['pairs']
        record['assignment']=proposals
        rows=[dict(source_id=f'{epoch}:{aids[i]}',reference_id=f'{reference}:{bids[j]}',
              source=a[i].tolist(),reference=b[j].tolist()) for i,j,_ in pairs]
        split=reserve_ten(np.array([r['source'] for r in rows]).reshape(-1,2),shape)
        record.update(pairs=rows,partition=split)
        if not split['eligible']:
            result['epochs'].append(dict(record,status='blocked_paired_count_or_coverage',model_usable=False));continue
        # FR : Les indices sont scellés avant l'unique ajustement.
        # EN: Indices are fixed before the single fit; controls never tune it.
        model=fit_controlled([rows[i] for i in split['training_indices']],
                             [rows[i] for i in split['control_indices']],shape)
        result['epochs'].append(dict(record,status=model['status'],model=model,model_usable=model['model_usable']))
    return dict(result,status='exploratory_pairs_assessed')
