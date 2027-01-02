# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Examiner des preuves JSON sans image ni calcul de modèle.
EN: Audit saved JSON evidence without images or model computation. Counts
inferred from partitions, measured counts and matched controls stay distinct.
"""
from .contracts import parse_declared_time
from .registration import CRITERIA
from .window_readiness import assess_window

CONFIG=('NAXIS','NAXIS1','NAXIS2','BITPIX','OBJECT','INSTRUME','FILTER','BAYERPAT','EXPTIME','GAIN','EQMODE','TIMESYS')


def cached_frames(workset):
    """FR : Lire les cartes déjà conservées ; ignorer tous les chemins image.
    EN: Read saved cards, never inspect image paths. A target label is not proof
    of a comet's physical presence. Inconsistent aliases invalidate the manifest.
    """
    if workset.get('success') is not True:
        raise ValueError('Manifeste incomplet. / Incomplete workset.')
    result={}
    for item in workset['files']:
        sha=item['sha256_copy']
        if (not isinstance(sha,str) or len(sha)!=64 or any(c not in '0123456789abcdef' for c in sha)
                or item['sha256_before']!=sha or item['sha256_after']!=sha):
            raise ValueError('Empreinte incohérente. / Inconsistent manifest hash.')
        primary=[h for h in item['hdus'] if h['hdu_index']==0 and h['type']=='PrimaryHDU']
        if len(primary)!=1:
            raise ValueError('HDU primaire ambigu. / Ambiguous primary HDU.')
        header={}
        for card in primary[0]['cards']:
            key=card['keyword']
            if key in (*CONFIG,'DATE-OBS'):
                if key in header:
                    raise ValueError('Carte répétée. / Repeated cached card.')
                header[key]=card['value']
        fid=sha+':0'
        if fid in result and header!=result[fid]:
            raise ValueError('Alias incompatible. / Inconsistent cached alias.')
        result[fid]=header
    return result


def partition_count(model, measured=None):
    """FR : Décrire les indices conservés, sans prétendre mesurer des étoiles.
    EN: Infer represented count from saved contiguous indices, not new pixels.
    A complete-looking prefix cannot independently prove that no tail was lost.
    Measured counts, when supplied by the same context, must agree.
    """
    train,control=model.get('training_indices'),model.get('control_indices')
    result=dict(status='unknown',inferred_count=None,measured_count=measured,
                basis='saved_partition_indices_not_new_measurement',control_capacity=None)
    if not all(isinstance(v,list) and all(type(i)is int and i>=0 for i in v)
               and len(set(v))==len(v) for v in (train,control)):
        return dict(result,reason='partition_missing_or_malformed')
    union=set(train)|set(control);n=len(union)
    if set(train)&set(control) or union!=set(range(n)):
        return dict(result,reason='partition_overlap_or_noncontiguous')
    if len(control)!=max(1,n//4) or (measured is not None and (type(measured)is not int or measured!=n)):
        return dict(result,reason='partition_quota_or_measured_count_disagrees')
    return dict(result,status='saved_indices_consistent',inferred_count=n,
                control_capacity=len(control),count_capacity_possible=(n>=4*CRITERIA['min_control']))


def metadata_status(ids,frames):
    """FR : Vérifier compatibilité et ordre déclarés. EN: Check cached compatibility and declared ordering."""
    if any(fid not in frames for fid in ids):
        return 'unknown','identity_outside_manifest'
    headers=[frames[fid] for fid in ids]
    if not headers:
        return 'unknown','empty_selection'
    if any(any(h.get(k) is None for k in CONFIG if k not in ('EQMODE','TIMESYS')) for h in headers):
        return 'unknown','required_cached_metadata_missing'
    if any(tuple(h.get(k) for k in CONFIG)!=tuple(headers[0].get(k) for k in CONFIG) for h in headers):
        return 'blocked','incompatible_cached_configuration'
    try:
        times=[parse_declared_time(h.get('DATE-OBS')) for h in headers]
    except (ValueError,TypeError):
        return 'unknown','missing_or_invalid_cached_time'
    if any(not 0<(b-a).total_seconds()<=1800 for a,b in zip(times,times[1:])):
        return 'blocked','invalid_declared_order_or_gap'
    return 'compatible_cached','not_UTC_or_copy_revalidation'


def audit(workset,contexts,exclusions=None):
    """FR : Classer chaque contexte sans transporter ses modèles.
    EN: Classify each original context. Admission means preparation evidence
    only, never validated recovery. Missing evidence is not converted to zero.
    """
    frames=cached_frames(workset);rows=[];seen=set();represented=set();with_counts=set();measured_ids=set()
    for context in sorted(contexts,key=lambda c:c['context']):
        key=context['context']
        if key in seen:
            raise ValueError('Contexte répété. / Repeated context.')
        seen.add(key)
        window=context['window'];ids=window.get('frame_ids',[])
        if not isinstance(ids,list) or any(not isinstance(fid,str) for fid in ids):
            rows.append(dict(context=key,window_id=window.get('window_id'),frame_ids=[],
                             status='unknown',reason='malformed_frame_id_list',frames=[]))
            continue
        represented.update(fid for fid in ids if fid in frames)
        meta,reason=metadata_status(ids,frames)
        record=dict(context=key,window_id=window.get('window_id'),frame_ids=list(ids),
                    metadata_status=meta,metadata_reason=reason,status='unknown',frames=[])
        rows.append(record)
        try:
            evidence=assess_window(window,key)
        except (ValueError,TypeError,KeyError) as error:
            record['reason']='malformed_saved_context: '+str(error)
            continue
        known_failure=(meta=='blocked' or len(ids)!=8)
        unknown=(meta=='unknown')
        for i,row in enumerate(evidence['frames']):
            fid=row['frame_id'];saved=row['saved_model']
            if i==0:
                record['frames'].append(dict(frame_id=fid,role='reference_not_independent_control',saved=saved,count=None))
                unknown|=not saved['eligible_for_preparation']
                continue
            model=window.get('frames_models',{}).get(fid) or {}
            measured=context.get('measured_counts',{}).get(fid)
            count=partition_count(model,measured)
            record['frames'].append(dict(frame_id=fid,role='source',saved=saved,count=count))
            if count['status']=='saved_indices_consistent':
                with_counts.add(fid)
                if measured is not None:
                    measured_ids.add(fid)
                known_failure|=not count['count_capacity_possible']
            else:
                unknown=True
            known_failure|=any(g['status']=='fail' for g in saved['gates'].values())
            known_failure|=(model.get('model_usable') is False or model.get('strict_criteria_passed') is False
                            or model.get('exploratory_only') is True)
            unknown|=not saved['eligible_for_preparation'] and not any(g['status']=='fail' for g in saved['gates'].values())
        eligible=(evidence['eligible_for_preparation'] and meta=='compatible_cached'
                  and not known_failure and not unknown)
        record.update(status='ready_for_separate_preparation' if eligible else 'blocked' if known_failure else 'unknown',
                      eligible_for_preparation=eligible,
                      reason='saved_evidence_passes' if eligible else 'saved_failure' if known_failure else 'incomplete_or_inconsistent_evidence')
    eligible=[r for r in rows if r.get('eligible_for_preparation')]
    unique={tuple(r['frame_ids']) for r in rows}
    proposed=None
    if eligible:
        chosen=eligible[0]
        proposed=dict(context=chosen['context'],window_id=chosen['window_id'],frame_ids=chosen['frame_ids'],
                      copy_and_metadata_recheck_required=True,new_trial_not_authorized=True)
    return dict(schema='gar-comet-report-audit-1',status='audit_complete',windows=rows,
                contexts_examined=len(rows),unique_ordered_selections=len(unique),
                duplicate_contexts=len(rows)-len(unique),eligible_contexts=len(eligible),proposed_selection=proposed,
                classifications={s:sum(r['status']==s for r in rows) for s in
                                 ('ready_for_separate_preparation','blocked','unknown')},
                coverage=dict(manifest_identities=len(frames),represented_in_reports=len(represented),
                              with_consistent_source_partition=len(with_counts),with_measured_source_count=len(measured_ids),
                              not_represented_ids=sorted(set(frames)-represented)),
                exclusions=exclusions or [],criteria=dict(CRITERIA),selection_rule='lexical_context_only',
                reference_is_independent_control=False,images_read=0,detector_calls=0,fit_calls=0,
                reserved_replayed=False,clock_qualified=False,natural_recovery_qualified=False,
                target_presence_confirmed=False,copy_availability='not_rechecked',scope='declared_saved_reports_only')
