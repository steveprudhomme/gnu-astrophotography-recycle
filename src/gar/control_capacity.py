# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Audit comptable sous modèles figés, sans ajustement.
EN: Accounting audit under frozen models, without fitting or repartitioning.
Capacity is necessary, never a guarantee of registration or comet recovery.
"""
import numpy as np
from .registration import mutual,CRITERIA


def audit(replay):
    """FR : Distinguer centres, réserve, correspondances et références partagées.
    EN: Distinguish centres, reserve, matches and shared references. Recount only
    under supplied saved matrices. Missing or malformed records stay explicit;
    no coordinate is fitted, selected, moved or silently replaced.
    """
    ids=replay['frame_ids'];frames=replay['frames']
    if len(ids)!=8 or len(set(ids))!=8 or [r['frame_id'] for r in frames]!=ids or replay['reference_frame_id']!=ids[0]:
        raise ValueError('Huit poses liées requises. / Eight bound frames required.')
    ref=np.asarray(frames[0].get('native_centres',[]),dtype=float)
    rows=[dict(frame_id=ids[0],status='reference_identity_not_control',independent_control=False)]
    for row in frames[1:]:
        out=dict(frame_id=row['frame_id'],status='unknown',recorded_model_status=row.get('model_status'),
                 count_capacity_possible=None,reference_capacity_alone_is_not_global_bound=True)
        rows.append(out)
        try:
            p=np.asarray(row['native_centres'],dtype=float);m=row['model']
            if p.ndim!=2 or p.shape[1]!=2 or ref.ndim!=2 or ref.shape[1]!=2 or not np.isfinite(p).all() or not np.isfinite(ref).all():
                raise ValueError('invalid_saved_centres')
            n=len(p);train,control=m['training_indices'],m['control_indices']
            if (any(not isinstance(v,list) or any(type(i)is not int or not 0<=i<n for i in v) or len(set(v))!=len(v) for v in (train,control))
                    or set(train)&set(control) or set(train)|set(control)!=set(range(n))):
                raise ValueError('invalid_saved_partition')
            expected=max(1,n//4)
            r=np.asarray(m['rotation_matrix'],dtype=float);t=np.asarray(m['translation_pixels'],dtype=float)
            if r.shape!=(2,2) or t.shape!=(2,) or not np.isfinite(r).all() or not np.isfinite(t).all():
                raise ValueError('invalid_saved_transform')
            if m.get('reference_frame_id')!=ids[0]:raise ValueError('wrong_saved_reference')
            counts={};refs={}
            for group,indices in [('training',train),('control',control)]:
                i,j=mutual(p[indices],ref,r,t)
                counts[group]=len(i);refs[group]=set(j.tolist())
            saved={k:m.get('metrics',{}).get(k,{}).get('matches') for k in counts}
            verified=all(type(saved[k])is int and saved[k]==counts[k] for k in counts)
            out.update(status='verified' if verified and len(control)==expected else 'inconsistent_saved_evidence',
                detected_source_centres=n,reference_centres=len(ref),reserved_training=len(train),reserved_control=len(control),
                expected_reserved_control=expected,partition_matches_historical_quota=len(control)==expected,
                maximum_possible_training_matches=len(train),maximum_possible_control_matches=len(control),
                count_capacity_possible=len(train)>=CRITERIA['min_training'] and len(control)>=CRITERIA['min_control'],
                recomputed_matches=counts,recorded_matches=saved,counts_verified=verified,
                reference_indices_shared_between_groups=sorted(refs['training']&refs['control']),
                reference_union_count=len(refs['training']|refs['control']))
        except (KeyError,ValueError,TypeError,IndexError) as error:
            out['reason']=str(error)
    complete=all(r['status']=='verified' for r in rows[1:])
    return dict(schema='gar-control-capacity-1',status='audit_complete' if complete else 'audit_incomplete',
        frames=rows,minimum_source_centres_for_ten_reserved_controls=4*CRITERIA['min_control'],
        capacity_is_necessary_not_sufficient=True,all_recorded_capacity_bounds_allow_counts=
            all(r['count_capacity_possible'] for r in rows[1:]) if complete else None,
        historical_criteria=dict(CRITERIA),new_fit_performed=False,new_partition_created=False,
        recovery_trial_executed=False,source_decisions_changed=False,clock_qualified=False,absolute_astrometry_qualified=False)
