# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Certificats de graphe et essai distinct sur apprentissage seul.
EN: Graph certificates and a separate training-only trial. Proof witnesses
are not observed stellar identities. Controls never select the winning
hypothesis; all historical admission gates remain unchanged.
"""
import numpy as np
from .registration import CRITERIA, PARAMETERS, rigid_fit
from .catalogue_pairing import read_catalogue, reserve_ten, unique_mutual_votes
from .controlled_registration import fit_controlled


def matching_certificate(graph,banned=None):
    """FR : Appariement maximal et couverture de même taille.
    EN: Maximum matching and equal-size vertex cover. The cover independently
    certifies the upper bound; this is a graph proof, not pair admission.
    """
    g=np.asarray(graph,dtype=bool).copy()
    if g.ndim!=2 or max(g.shape)>80:
        raise ValueError('Graphe borné requis. / Bounded graph required.')
    if banned is not None:g[tuple(banned)]=False
    m,n=g.shape;adj=[np.flatnonzero(row).tolist() for row in g];right=[-1]*n
    def augment(i,seen):
        for j in adj[i]:
            if j in seen:continue
            seen.add(j)
            if right[j]<0 or augment(right[j],seen):right[j]=i;return True
        return False
    for i in range(m):augment(i,set())
    pairs=sorted((i,j) for j,i in enumerate(right) if i>=0);left=dict(pairs)
    reached_left={i for i in range(m) if i not in left};reached_right=set();queue=list(reached_left)
    while queue:
        i=queue.pop()
        for j in adj[i]:
            if left.get(i)==j or j in reached_right:continue
            reached_right.add(j)
            if right[j]>=0 and right[j] not in reached_left:
                reached_left.add(right[j]);queue.append(right[j])
    cover_left=sorted(set(range(m))-reached_left);cover_right=sorted(reached_right)
    if (len(cover_left)+len(cover_right)!=len(pairs) or
            any(i not in cover_left and j not in cover_right for i,j in zip(*np.nonzero(g)))):
        raise ValueError('Certificat incohérent. / Inconsistent certificate.')
    return dict(cardinality=len(pairs),witness=[list(e) for e in pairs],
                cover_source=cover_left,cover_reference=cover_right)


def graph_uniqueness(graph):
    """FR : Retirer une arête du témoin à la fois. EN: Remove each witness edge in turn."""
    certificate=matching_certificate(graph);essential=[];alternatives=[]
    for edge in certificate['witness']:
        without=matching_certificate(graph,edge)
        if without['cardinality']<certificate['cardinality']:
            essential.append(dict(edge=edge,without_edge_certificate=without))
        else:alternatives.append(dict(omitted_edge=edge,alternative_witness=without['witness']))
    return dict(certificate=certificate,essential=essential,alternatives=alternatives,
                unique_maximum=len(essential)==certificate['cardinality'])


def analyze_votes(votes):
    """FR : Bornes diagnostiques, pas changement de règle stricte.
    EN: Diagnostic bounds, not a change to the strict operational rule.
    """
    v=np.asarray(votes)
    if v.ndim!=2 or not v.size or max(v.shape)>80 or v.dtype.kind not in 'iu' or np.any(v<0):
        raise ValueError('Matrice entière bornée requise. / Bounded integer matrix required.')
    positive=v>0
    mutual=positive&(v==v.max(axis=1)[:,None])&(v==v.max(axis=0)[None,:])
    strict,ambiguous=unique_mutual_votes(v)
    return dict(strict_pairs=[list(p) for p in strict],ambiguous_source=ambiguous,
        positive_graph=matching_certificate(positive),mutual_graph=graph_uniqueness(mutual),
        proof_witnesses_are_not_observations=True,operational_pairing_changed=False)


def enumerate_maxima(graph,essential,cardinality):
    """FR : Énumération complète ou arrêt au plafond historique.
    EN: Complete enumeration or stop at the historical cap. Never select a
    winner from a truncated list.
    """
    g=np.asarray(graph,dtype=bool);fixed=[tuple(e) for e in essential]
    fixed_rows={i for i,j in fixed};used={j for i,j in fixed}
    rows=[i for i in range(len(g)) if i not in fixed_rows and any(g[i,j] for j in range(g.shape[1]) if j not in used)]
    answers=[];limit=PARAMETERS['max_hypotheses'];truncated=False;needed=cardinality-len(fixed)
    def visit(position,chosen):
        nonlocal truncated
        if truncated:return
        if len(chosen)==needed:
            answers.append([list(e) for e in sorted(fixed+chosen)])
            if len(answers)>limit:truncated=True
            return
        if position==len(rows) or len(chosen)+len(rows)-position<needed:return
        i=rows[position]
        for j in np.flatnonzero(g[i]):
            j=int(j)
            if j in used:continue
            used.add(j);chosen.append((i,j));visit(position+1,chosen);chosen.pop();used.remove(j)
            if truncated:return
        visit(position+1,chosen)
    visit(0,[])
    return answers[:limit],not truncated


def training_only_trial(votes,source,reference,analysis=None):
    """FR : Choisir avant de calculer les erreurs de contrôle.
    EN: Select before computing control errors. The controls are essential
    graph edges and remain fixed across every training hypothesis. Selection
    remains conditional on geometric identity assignment, not unbiased truth.
    """
    v=np.asarray(votes);analysis=analyze_votes(votes) if analysis is None else analysis
    a,aids,shape=read_catalogue(source);b,bids,rshape=read_catalogue(reference)
    if shape!=rshape or v.shape!=(min(len(a),80),min(len(b),80)):
        raise ValueError('Catalogue et votes incohérents. / Catalogue and votes inconsistent.')
    result=dict(profile='training_only_tie_v1',status='not_needed_or_ineligible',
        model_usable=False,controls_used_for_selection=False,COM01_gate_passed=False,
        physical_identity_established=False,fit_performed=False)
    mutual=analysis['mutual_graph'];k=mutual['certificate']['cardinality']
    essential=[e['edge'] for e in mutual['essential']]
    if k<30 or k<=len(analysis['strict_pairs']) or len(essential)<10:return result
    selection=reserve_ten(np.array([a[i] for i,j in essential]),shape)
    controls=[tuple(essential[i]) for i in selection['control_indices']]
    result['control_edges']=[list(e) for e in controls]
    if (len(controls)!=10 or selection['grid_cells']<CRITERIA['min_grid_cells']
            or selection['quadrants']!=CRITERIA['required_quadrants']):
        return dict(result,status='blocked_control_coverage')
    graph=(v>0)&(v==v.max(axis=1)[:,None])&(v==v.max(axis=0)[None,:])
    assignments,complete=enumerate_maxima(graph,essential,k)
    result.update(assignments_enumerated=len(assignments),enumeration_complete=complete)
    if not complete:return dict(result,status='blocked_incomplete_enumeration')
    control_set=set(controls);scores=[];candidates={}
    for index,assignment in enumerate(assignments):
        training=[tuple(e) for e in assignment if tuple(e) not in control_set]
        x=np.array([a[i] for i,j in training]);y=np.array([b[j] for i,j in training])
        if len(training)<20 or np.linalg.matrix_rank(x-x.mean(axis=0))<2 or np.linalg.matrix_rank(y-y.mean(axis=0))<2:
            scores.append(dict(index=index,status='degenerate_or_insufficient_training'));continue
        rotation,translation=rigid_fit(x,y);residual=x@rotation.T+translation-y
        sse=float(np.sum(residual*residual));matches=int((np.linalg.norm(residual,axis=1)<=PARAMETERS['match_radius_pixels']).sum())
        if not np.isfinite(sse):return dict(result,status='stopped_nonfinite_training',scores=scores)
        eligible=matches>=CRITERIA['min_training']
        scores.append(dict(index=index,status='training_eligible' if eligible else 'training_refused',training_sse=sse,training_matches=matches))
        if eligible:candidates[index]=(sse,training,rotation,translation)
    result.update(scores=scores,fit_performed=any('training_sse' in s for s in scores))
    if not candidates:return dict(result,status='blocked_training')
    winner=min(candidates,key=lambda i:(candidates[i][0],i));best=candidates[winner][0]
    if sum(np.isclose(c[0],best,rtol=1e-12,atol=1e-12) for c in candidates.values())!=1:
        return dict(result,status='blocked_training_score_tie')
    _,training,rotation,translation=candidates[winner]
    def pairs(edges):
        return [dict(source_id=f's:{aids[i]}',reference_id=f'r:{bids[j]}',source=a[i].tolist(),reference=b[j].tolist()) for i,j in edges]
    # FR : Aucun contrôle n'a été évalué avant le gel de ce choix.
    # EN: No control has been evaluated before this choice is frozen.
    model=fit_controlled(pairs(training),pairs(controls),shape)
    if model['fit_performed']:
        if (not np.allclose(rotation,model['rotation_matrix'],rtol=0,atol=1e-12)
                or not np.allclose(translation,model['translation_pixels'],rtol=0,atol=1e-12)):
            raise ValueError('Modèle modifié par le contrôle. / Model changed during control.')
    return dict(result,status=model['status'],model_usable=model['model_usable'],
        selected_assignment_index=winner,selected_assignment=assignments[winner],
        training_pairs=pairs(training),control_pairs=pairs(controls),model=model)


def analyze_reports(catalogues,previous,trace):
    """FR : Conserver les anciens résultats et isoler les propositions.
    EN: Preserve past results and isolate new-profile proposals. No pixel or
    triangle vote is recomputed. COM-01 is never run here.
    """
    data=[read_catalogue(c) for c in catalogues]
    if previous.get('schema')!='gar-catalogue-pairing-all-1' or trace.get('schema')!='gar-triangle-budget-trace-1':
        raise ValueError('Rapports REG-04/05 requis. / REG-04/05 reports required.')
    ref=previous['reference_epoch']
    if trace['reference_epoch']!=ref or type(ref) is not int or not 0<=ref<len(data):
        raise ValueError('Référence incohérente. / Inconsistent reference.')
    if ([e['epoch'] for e in previous['epochs']]!=list(range(len(data)))
            or [e['epoch'] for e in trace['epochs']]!=list(range(len(data)))):
        raise ValueError('Rapports ordonnés requis. / Ordered reports required.')
    result=dict(schema='gar-vote-feasibility-1',reference_epoch=ref,epochs=[],
        COM01_gate_passed=False,old_results_replaced=False,triangle_votes_changed=False)
    for old,saved in zip(previous['epochs'],trace['epochs']):
        epoch=old['epoch'];record=dict(epoch=epoch,old_status=old['status'])
        if 'assignment' not in old:
            result['epochs'].append(dict(record,status='not_analyzed_no_saved_matrix'));continue
        assignment=old['assignment'];v=np.asarray(assignment['votes']);analysis=analyze_votes(v)
        if analysis['strict_pairs']!=assignment['pairs'] or analysis['ambiguous_source']!=assignment['ambiguous_source']:
            raise ValueError('Paires strictes non reproduites. / Strict pairs not reproduced.')
        if saved['status']!='exact_replay':raise ValueError('Trace exacte requise. / Exact trace required.')
        t=saved['trace']
        for side,sums in [('source',v.sum(axis=1)),('reference',v.sum(axis=0))]:
            rows=t[side]
            if [r['index'] for r in rows]!=list(range(len(rows))):raise ValueError('Indices incohérents. / Inconsistent indices.')
            for i,total in enumerate(sums):
                if rows[i]['support_after_cap']!=int(total) or rows[i]['support_before_cap']<int(total):
                    raise ValueError('Soutien incohérent. / Inconsistent support.')
        bound=min(sum(r.get('support_before_cap',0)>0 for r in t['source']),
                  sum(r.get('support_before_cap',0)>0 for r in t['reference']))
        if analysis['positive_graph']['cardinality']>bound:
            raise ValueError('Borne de soutien incohérente. / Inconsistent support bound.')
        trial=training_only_trial(v,catalogues[epoch],catalogues[ref],analysis)
        result['epochs'].append(dict(record,status='feasibility_assessed',analysis=analysis,
            before_cap_marginal_bound=bound,bound_is_not_admission=True,new_profile_trial=trial))
    return dict(result,status='exploratory_feasibility_complete')
