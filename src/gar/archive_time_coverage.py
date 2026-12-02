# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Décrire le domaine temporel figé, sans détecter ni relier de positions.

EN: Describe a fixed seed-time domain without detecting or linking positions.
"""
import math


def temporal_seed_domain(times,detection_counts,*,seed_min_span_fraction=.5,minimum_frames=3):
    """FR : Décrire les paires de poses autorisées par la seule règle de durée.

    Les temps sont des secondes déclarées, sans qualification d'horloge. Les
    effectifs indiquent seulement quelles poses contiennent des détections.
    Les indices de pose commencent à zéro. Une paire admissible n'est ni une
    trajectoire, ni une hypothèse géométrique essayée, ni un objet confirmé.
    Les entrées ne sont pas modifiées ; les valeurs invalides lèvent ValueError.

    EN: Describe frame pairs admitted by the duration rule alone. Times are
    declared seconds, with no clock qualification. Counts only identify frames
    containing detections; indices are zero-based. An admitted pair is neither
    a track, an attempted geometric hypothesis, nor a confirmed object. Inputs
    stay unchanged; invalid values raise ValueError.
    """
    # FR : Valider le contrat avant de calculer des durées ou de compter.
    # EN: Validate the contract before computing durations or pair counts.
    if type(minimum_frames) is not int or not 3<=minimum_frames<=64:
        raise ValueError('Support minimum entier entre trois et 64 requis.')
    if (not isinstance(times,(list,tuple)) or not isinstance(detection_counts,(list,tuple))
            or len(times)!=len(detection_counts) or not minimum_frames<=len(times)<=64):
        raise ValueError('Temps et effectifs de trois à 64 poses compatibles requis.')
    if type(seed_min_span_fraction) not in (int,float) or not 0<=seed_min_span_fraction<=1:
        raise ValueError('Fraction temporelle finie entre zéro et un requise.')
    values=[]
    for t in times:
        try:
            if type(t) not in (int,float) or not math.isfinite(float(t)):raise ValueError
            values.append(float(t))
        except (ValueError,OverflowError) as exc:
            raise ValueError('Temps déclarés finis requis.') from exc
    if any(b<=a for a,b in zip(values,values[1:])):
        raise ValueError('Temps strictement croissants requis.')
    if any(type(n) is not int or n<0 for n in detection_counts):
        raise ValueError('Effectifs de détections entiers positifs ou nuls requis.')
    # FR : Utiliser le même zéro relatif que le moteur ; il ne s'agit pas d'UTC.
    # EN: Use the engine's relative zero; this does not establish UTC.
    values=[t-values[0] for t in values]
    if not all(math.isfinite(t) for t in values):raise ValueError('Durée déclarée finie requise.')
    threshold=float(seed_min_span_fraction)*values[-1]
    occupied=[i for i,n in enumerate(detection_counts) if n]
    # FR : Compter des paires de poses, pas toutes les combinaisons de points.
    # EN: Count frame pairs, not every combination of detected positions.
    pairs=[[a,b] for i,a in enumerate(occupied) for b in occupied[i+1:]]
    allowed=[pair for pair in pairs if values[pair[1]]-values[pair[0]]>=threshold]
    return dict(scope='temporal_seed_conditions_only_not_detection_sensitivity',
        span_declared_seconds=values[-1],minimum_seed_span_seconds=threshold,
        seed_min_span_fraction=float(seed_min_span_fraction),minimum_support_frames=minimum_frames,
        nonempty_frame_indices=occupied,admissible_seed_frame_pairs=allowed,
        temporally_excluded_pairs=len(pairs)-len(allowed),
        search_complete_scope='configured_hypotheses_only_not_all_moving_objects',
        geometric_hypotheses_not_counted=True,natural_recovery_measured=False)
