# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Comparer des positions célestes aux références locales, sans réseau.

EN: Offline comparison to explicitly supplied ephemerides; no network effect.
"""
import numpy as np
from astropy.coordinates import SkyCoord
from astropy import units as u


def validate_references(references):
    """FR : Vérifier les références avant toute analyse, même sans candidat.

    EN: Validate offline reference structure even when no candidate is found.
    Valid structure does not establish accurate ephemerides or qualified times.
    """
    if not isinstance(references, (list, tuple)):
        raise ValueError('Liste de références locales requise.')
    for ref in references:
        if not isinstance(ref, dict) or any(not isinstance(ref.get(key), str) or not ref[key].strip()
                for key in ('designation', 'source', 'observer_geometry')):
            raise ValueError('Référence sans désignation, provenance ou géométrie.')
        rows = ref.get('positions')
        if not isinstance(rows, list):
            raise ValueError('Liste de positions de référence requise.')
        seen = set()
        for point in rows:
            if not isinstance(point, dict) or any(not isinstance(point.get(k), str) or not point[k]
                    for k in ('frame_id', 'epoch_key')):
                raise ValueError('Position de référence sans pose ou époque explicite.')
            key = (point['frame_id'], point['epoch_key'])
            if key in seen:
                raise ValueError('Référence temporelle ambiguë.')
            seen.add(key)
            values = [point.get('ra_deg'), point.get('dec_deg')]
            if (any(type(v) not in (int, float) for v in values)
                    or not np.isfinite(values).all() or abs(values[1]) > 90):
                raise ValueError('Coordonnées célestes finies et déclinaisons valides requises.')
    return references


def compare_ephemerides(candidate, references, *, radius_arcsec=30., minimum_positions=3):
    """Compare simultaneous celestial positions, never infer an ID from a folder.

    Each measured/reference point must share frame_id and epoch_key. The caller
    supplies the declared-time interpretation and observer geometry explicitly.

    FR : Une éphéméride prédit la position d'un objet à une date donnée.
    Il faut la même pose et la même époque de chaque côté. Des coordonnées
    en pixels seules ne permettent aucune comparaison céleste. Le géocentre
    ne remplace pas le lieu réel ; les qualifications restent explicites.
    """
    if not np.isfinite(radius_arcsec) or radius_arcsec <= 0 or minimum_positions < 3:
        raise ValueError('Rayon positif et au moins trois positions requis.')
    points = candidate.get('points', [])
    eligible = [p for p in points if all(k in p for k in ('frame_id', 'epoch_key', 'ra_deg', 'dec_deg'))
        and p.get('position_kind') != 'predicted_from_resampled_collective_proposal']
    if len({p['frame_id'] for p in eligible}) != len(eligible):
        raise ValueError('Positions célestes répétées pour une pose.')
    if len(eligible) < minimum_positions:
        return dict(status='unidentified', reason='insufficient_measured_celestial_positions', matches=[],
            discovery_claim=False, references_examined=len(references))
    matches = []
    for ref in references:
        if not ref.get('designation') or not ref.get('observer_geometry') or not ref.get('source'):
            raise ValueError('Référence sans désignation, provenance ou géométrie.')
        rows = ref.get('positions', [])
        by_key = {(p['frame_id'], p['epoch_key']): p for p in rows}
        if len(by_key) != len(rows):
            raise ValueError('Référence temporelle ambiguë.')
        measured, predicted = [], []
        for p in eligible:
            q = by_key.get((p['frame_id'], p['epoch_key']))
            if q is not None:
                measured.append(p)
                predicted.append(q)
        if len(measured) < minimum_positions:
            continue
        arrays = [np.array([[p['ra_deg'], p['dec_deg']] for p in collection], dtype=float)
            for collection in (measured, predicted)]
        if any(not np.isfinite(a).all() or np.any(abs(a[:, 1]) > 90) for a in arrays):
            raise ValueError('Coordonnées célestes finies et déclinaisons valides requises.')
        separation = SkyCoord(arrays[0][:, 0]*u.deg, arrays[0][:, 1]*u.deg).separation(
            SkyCoord(arrays[1][:, 0]*u.deg, arrays[1][:, 1]*u.deg)).arcsec
        if np.all(separation <= radius_arcsec):
            qualified = (candidate.get('clock_qualified') is True
                and candidate.get('absolute_astrometry_qualified') is True
                and candidate.get('human_reviewed') is True
                and ref.get('observer_geometry') == 'qualified_topocentric'
                and ref.get('time_scale_verified') is True)
            matches.append(dict(designation=ref['designation'], source=ref['source'],
                observer_geometry=ref['observer_geometry'], matched_positions=len(measured),
                max_separation_arcsec=float(separation.max()),
                median_separation_arcsec=float(np.median(separation)),
                qualified=qualified))
    # FR : Plusieurs correspondances restent ambiguës, même avec qualifications.
    # EN: Competing matches remain ambiguous even when ingredients are qualified.
    status = ('identified_with_evidence' if len(matches) == 1 and matches[0]['qualified']
        else 'plausible_match' if len(matches) == 1 else 'ambiguous_matches' if matches else 'unidentified')
    return dict(status=status, matches=matches, radius_arcsec=radius_arcsec,
        references_examined=len(references), discovery_claim=False,
        reason='catalogue_and_qualification_limits_apply')


def assess_identifications(result, references=()):
    """FR : Conserver toutes les propositions, même sans correspondance.

    EN: Annotate in memory, retaining non-identifications without filtering.
    """
    validate_references(references)
    for candidate in result.get('candidates', []):
        candidate['identification'] = compare_ephemerides(candidate, list(references))
    result['identification_summary'] = dict(network_queries_performed=False,
        supplied_references=len(references), automatic_submission=False,
        satellite_historical_elements_available=any(r.get('kind') == 'satellite' for r in references))
    return result
