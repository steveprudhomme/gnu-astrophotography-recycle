# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Qualifier les préconditions, sans rechercher ou identifier une comète.
EN: Qualify prerequisites without searching for or identifying a comet.
Retained registration gates are not a measurement of recovery sensitivity.
"""
from .window_readiness import model_evidence
from .registration import CRITERIA


def assess(frame_ids,models):
    """FR : Distinguer référence, refus et inconnue ; ne pas relancer de fit.
    EN: Distinguish reference, refusal and unknown; never refit. Eight ordered
    identities and exactly bound models are required. A missing residual stays
    unknown, even when the number of matched controls is zero.
    """
    if (len(frame_ids)!=8 or len(set(frame_ids))!=8 or set(models)!=set(frame_ids)
            or any(not isinstance(f,str) or not f for f in frame_ids)):
        raise ValueError('Huit identités distinctes requises. / Eight distinct identities required.')
    rows=[]
    for i,fid in enumerate(frame_ids):
        evidence=model_evidence(models[fid],fid,frame_ids[0],i==0)
        rows.append(dict(frame_id=fid,role='reference' if i==0 else 'control_check',evidence=evidence))
    ready=all(r['evidence']['eligible_for_preparation'] for r in rows)
    return dict(schema='gar-comet-readiness-1',status='ready_for_separate_trial' if ready else 'blocked_prerequisites',
        frames=rows,criteria=dict(CRITERIA),eligible_for_separate_trial=ready,
        reference_is_independent_control=False,recovery_trial_executed=False,
        comet_missed=None,natural_recovery_qualified=False,clock_qualified=False,
        absolute_astrometry_qualified=False,detector_calls=0,registration_fit_calls=0)
