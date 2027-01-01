# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Auditer les votes puis tester tous les triangles compatibles.
EN: Audit votes, then test all compatible triangle neighbours. The historical
cap and numerical gates are unchanged. Geometry is not independent identity
truth; control positions participate in assignment but never in fitting.
"""
import heapq
import numpy as np
from scipy.spatial import cKDTree
from .registration import triangles, PARAMETERS, CRITERIA
from .catalogue_pairing import read_catalogue, reserve_ten, choose_reference, unique_mutual_votes
from .controlled_registration import fit_controlled


def classify_votes(matrix):
    """FR : Une raison par ligne, sans modèle. EN: One reason per row, without a model."""
    v=np.asarray(matrix)
    if v.ndim!=2 or v.dtype.kind not in 'iu' or np.any(v<0) or max(v.shape)>80:
        raise ValueError('Matrice de votes invalide. / Invalid vote matrix.')
    reasons=[]
    for i,row in enumerate(v):
        if not len(row) or row.max()==0:reasons.append('no_vote');continue
        winner=np.flatnonzero(row==row.max())
        if len(winner)!=1:reasons.append('row_tie');continue
        j=int(winner[0]);column=np.flatnonzero(v[:,j]==v[:,j].max())
        if len(column)!=1:reasons.append('column_tie')
        elif column[0]!=i:reasons.append('non_mutual')
        else:reasons.append('retained_pair')
    return reasons


def audit_baseline(catalogues,baseline):
    """FR : Reproduire les décisions sauvées, sans refaire le fit.
    EN: Reproduce saved decisions without refitting. Missing matrices stay
    missing rather than being counted as all-zero matrices.
    """
    reference,_=choose_reference(catalogues)
    if baseline.get('schema')!='gar-catalogue-pairing-1' or baseline.get('reference_epoch')!=reference:
        raise ValueError('Référence ou schéma incohérent. / Inconsistent reference or schema.')
    result=[]
    for record in baseline['epochs']:
        epoch=record['epoch']
        if type(epoch) is not int or not 0<=epoch<len(catalogues):
            raise ValueError('Époque invalide. / Invalid epoch.')
        if 'assignment' not in record:
            result.append(dict(epoch=epoch,status='matrix_not_saved',original_status=record['status']));continue
        assignment=record['assignment'];v=np.asarray(assignment['votes'])
        reasons=classify_votes(v);pairs,ambiguous=unique_mutual_votes(v)
        expected_shape=(min(len(catalogues[epoch]['catalogue']),80),min(len(catalogues[reference]['catalogue']),80))
        if (v.shape!=expected_shape or [list(p) for p in pairs]!=assignment['pairs']
                or ambiguous!=assignment['ambiguous_source']):
            raise ValueError('Décisions non reproduites. / Decisions not reproduced.')
        result.append(dict(epoch=epoch,status='vote_decisions_reproduced',reasons=reasons,
            counts={name:reasons.count(name) for name in ('no_vote','row_tie','column_tie','non_mutual','retained_pair')},
            beyond_cap=max(0,len(catalogues[epoch]['catalogue'])-80)))
    return result


def geometric_pairs_all(source,reference):
    """FR : Sélection bornée de candidats avant tout fit.
    EN: Streaming bounded candidate selection before any fit. Every compatible
    edge is considered, but only the best fixed-cap edges contribute votes.
    """
    a=np.asarray(source)[:PARAMETERS['triangle_brightest']]
    b=np.asarray(reference)[:PARAMETERS['triangle_brightest']]
    votes=np.zeros((len(a),len(b)),dtype=int)
    if len(a)<3 or len(b)<3:
        return dict(pairs=[],ambiguous_source=[],votes=votes.tolist(),compatible_edges_seen=0,
                    triangles_used=0,cap_hit=False,source_considered=len(a),reference_considered=len(b))
    la,ia,sa=triangles(a);lb,ib,sb=triangles(b)
    heap=[];seen=0;limit=PARAMETERS['max_hypotheses'];radius=PARAMETERS['triangle_tolerance_pixels']
    if len(la) and len(lb):
        tree=cKDTree(lb)
        for i,lengths in enumerate(la):
            for j in tree.query_ball_point(lengths,r=radius):
                if sa[i]!=sb[j]:continue
                distance=float(np.linalg.norm(lengths-lb[j]))
                if distance>radius:continue
                seen+=1;key=(-distance,-i,-int(j))
                if len(heap)<limit:heapq.heappush(heap,key)
                elif key>heap[0]:heapq.heapreplace(heap,key)
    kept=sorted((-d,-i,-j) for d,i,j in heap)
    for _,i,j in kept:np.add.at(votes,(ia[i],ib[j]),1)
    pairs,ambiguous=unique_mutual_votes(votes)
    return dict(pairs=[list(p) for p in pairs],ambiguous_source=ambiguous,votes=votes.tolist(),
        compatible_edges_seen=seen,triangles_used=len(kept),cap_hit=seen>limit,
        source_considered=len(a),reference_considered=len(b))


def pair_catalogues_all(catalogues,baseline):
    """FR : Comparer sans remplacer les anciens résultats.
    EN: Compare without replacing past results or selecting the better method.
    Every gain and regression remains in the report.
    """
    data=[read_catalogue(c) for c in catalogues]
    if not data or any(v[2]!=data[0][2] for v in data):
        raise ValueError('Dimensions communes requises. / Common dimensions required.')
    audit=audit_baseline(catalogues,baseline);reference=baseline['reference_epoch']
    result=dict(schema='gar-catalogue-pairing-all-1',profile='all_compatible_v1',
        reference_epoch=reference,baseline_audit=audit,epochs=[],comparison=[],
        COM01_gate_passed=False,independent_identity_validation=False,
        controls_participate_in_assignment=True,controls_participate_in_fit=False)
    if reference is None:return dict(result,status='blocked_no_reference')
    if [e['epoch'] for e in baseline['epochs']]!=list(range(len(catalogues))):
        raise ValueError('Bilan ordonné complet requis. / Complete ordered baseline required.')
    b,bids,shape=data[reference]
    for epoch,(a,aids,_) in enumerate(data):
        record=dict(epoch=epoch,model_usable=False)
        if epoch==reference:record['status']='reference_identity_not_a_control'
        elif len(a)<CRITERIA['min_training']+CRITERIA['min_control']:
            record['status']='blocked_catalogue_count'
        else:
            assignment=geometric_pairs_all(a,b)
            rows=[dict(source_id=f'{epoch}:{aids[i]}',reference_id=f'{reference}:{bids[j]}',
                  source=a[i].tolist(),reference=b[j].tolist()) for i,j,_ in assignment['pairs']]
            split=reserve_ten(np.array([r['source'] for r in rows]).reshape(-1,2),shape)
            record.update(assignment=assignment,pairs=rows,partition=split)
            if not split['eligible']:record['status']='blocked_paired_count_or_coverage'
            else:
                model=fit_controlled([rows[i] for i in split['training_indices']],
                                     [rows[i] for i in split['control_indices']],shape)
                record.update(status=model['status'],model=model,model_usable=model['model_usable'])
        old=baseline['epochs'][epoch]
        result['comparison'].append(dict(epoch=epoch,old_status=old['status'],new_status=record['status'],
            old_pairs=len(old.get('pairs',[])),new_pairs=len(record.get('pairs',[])),
            old_model_usable=old['model_usable'],new_model_usable=record['model_usable']))
        result['epochs'].append(record)
    return dict(result,status='exploratory_comparison_complete')
