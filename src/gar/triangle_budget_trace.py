# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Tracer le soutien sans créer de paire ou de modèle.
EN: Trace support without creating pairs or models. Reproduce the saved
REG-04 vote matrix exactly before reporting diagnostics. Algorithmic causes
do not establish a star's physical presence, absence or identity.
"""
import heapq
import numpy as np
from scipy.spatial import cKDTree
from .registration import triangles, PARAMETERS
from .catalogue_pairing import read_catalogue
from .catalogue_pairing_all import classify_votes


def _counters(points,ids):
    """FR : Compter l'incidence des triangles. EN: Count triangle incidence, not identities."""
    n=len(points)
    return dict(raw=np.full(n,(n-1)*(n-2)//2 if n>=3 else 0,dtype=np.int64),
        usable=np.bincount(ids.ravel(),minlength=n).astype(np.int64),
        lengths=np.zeros(n,dtype=np.int64),before=np.zeros(n,dtype=np.int64),
        after=np.zeros(n,dtype=np.int64))


def _rows(total,counts,classes):
    """FR : Première étape sans soutien, plus pertes partielles.
    EN: First stage without support, plus partial losses. These categories
    describe this comparison only, not an astronomical cause.
    """
    result=[]
    for i in range(total):
        if i>=len(counts['raw']):
            result.append(dict(index=i,cause='outside_centre_cap',saved_vote_class=None));continue
        values={k:int(v[i]) for k,v in counts.items()}
        if values['raw']==0:cause='no_raw_triangle'
        elif values['usable']==0:cause='all_triangles_filtered'
        elif values['lengths']==0:cause='no_compatible_lengths'
        elif values['before']==0:cause='orientation_incompatible'
        elif values['after']==0:cause='all_support_lost_at_cap'
        else:cause='support_retained'
        result.append(dict(index=i,cause=cause,raw_triangle_incidence=values['raw'],
            usable_triangle_incidence=values['usable'],length_compatible_support=values['lengths'],
            support_before_cap=values['before'],support_after_cap=values['after'],
            support_lost=values['before']-values['after'],
            partial_loss=0<values['after']<values['before'],saved_vote_class=classes[i]))
    return result


def trace_pair(source,reference,saved):
    """FR : Rejouer la sélection REG-04, pas son fit.
    EN: Replay REG-04 selection, not its fit. Every candidate is counted,
    while the unchanged heap retains at most 1000 triangle correspondences.
    """
    a=np.asarray(source)[:PARAMETERS['triangle_brightest']]
    b=np.asarray(reference)[:PARAMETERS['triangle_brightest']]
    def available(points):
        return triangles(points) if len(points)>=3 else (np.empty((0,3)),np.empty((0,3),dtype=int),np.empty(0))
    la,ia,sa=available(a);lb,ib,sb=available(b)
    ca,cb=_counters(a,ia),_counters(b,ib)
    votes=np.zeros((len(a),len(b)),dtype=int)
    heap=[];seen=0;limit=PARAMETERS['max_hypotheses'];radius=PARAMETERS['triangle_tolerance_pixels']
    if len(la) and len(lb):
        tree=cKDTree(lb)
        for i,lengths in enumerate(la):
            for j in tree.query_ball_point(lengths,r=radius):
                distance=float(np.linalg.norm(lengths-lb[j]))
                if distance>radius:continue
                np.add.at(ca['lengths'],ia[i],1);np.add.at(cb['lengths'],ib[j],1)
                if sa[i]!=sb[j]:continue
                seen+=1;np.add.at(ca['before'],ia[i],1);np.add.at(cb['before'],ib[j],1)
                key=(-distance,-i,-int(j))
                if len(heap)<limit:heapq.heappush(heap,key)
                elif key>heap[0]:heapq.heapreplace(heap,key)
    kept=sorted((-d,-i,-j) for d,i,j in heap)
    for _,i,j in kept:
        np.add.at(votes,(ia[i],ib[j]),1)
        np.add.at(ca['after'],ia[i],1);np.add.at(cb['after'],ib[j],1)
    expected=np.asarray(saved['votes'])
    if (not np.array_equal(votes,expected) or seen!=saved['compatible_edges_seen']
            or len(kept)!=saved['triangles_used'] or (seen>limit)!=saved['cap_hit']):
        raise ValueError('Votes ou plafond non reproduits. / Votes or cap not reproduced.')
    if not np.array_equal(ca['after'],votes.sum(axis=1)) or not np.array_equal(cb['after'],votes.sum(axis=0)):
        raise ValueError('Compteurs incohérents. / Inconsistent counters.')
    source_rows=_rows(len(source),ca,classify_votes(expected))
    reference_rows=_rows(len(reference),cb,classify_votes(expected.T))
    return dict(votes_reproduced_exactly=True,compatible_edges_seen=seen,
        triangles_used=len(kept),cap_hit=seen>limit,
        source=source_rows,reference=reference_rows,
        source_causes={c:sum(r['cause']==c for r in source_rows) for c in sorted({r['cause'] for r in source_rows})},
        reference_causes={c:sum(r['cause']==c for r in reference_rows) for c in sorted({r['cause'] for r in reference_rows})})


def trace_catalogues(catalogues,previous):
    """FR : Garder les comparaisons absentes distinctes des zéros.
    EN: Keep absent comparisons distinct from zero votes. No reference choice,
    pair assignment, transform, score or model is produced by this function.
    """
    data=[read_catalogue(c) for c in catalogues]
    if previous.get('schema')!='gar-catalogue-pairing-all-1':
        raise ValueError('Rapport REG-04 requis. / REG-04 report required.')
    reference=previous['reference_epoch']
    result=dict(schema='gar-triangle-budget-trace-1',reference_epoch=reference,epochs=[],
        pairing_performed=False,fit_performed=False,COM01_gate_passed=False,
        physical_cause_established=False)
    if reference is None:return dict(result,status='no_saved_reference')
    if type(reference) is not int or not 0<=reference<len(data):
        raise ValueError('Référence invalide. / Invalid reference.')
    if [e['epoch'] for e in previous['epochs']]!=list(range(len(catalogues))):
        raise ValueError('Rapport ordonné complet requis. / Complete ordered report required.')
    b,_,_=data[reference]
    for record,(a,_,_) in zip(previous['epochs'],data):
        if 'assignment' not in record:
            result['epochs'].append(dict(epoch=record['epoch'],status='not_traced_no_saved_matrix',
                saved_status=record['status']));continue
        trace=trace_pair(a,b,record['assignment'])
        result['epochs'].append(dict(epoch=record['epoch'],status='exact_replay',trace=trace))
    return dict(result,status='trace_complete')
