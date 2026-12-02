# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
import pytest
from gar.archive_identification import compare_ephemerides, assess_identifications


def case():
    p = [dict(frame_id=str(i), epoch_key=str(i), ra_deg=359.999+i*.0001, dec_deg=1.) for i in range(3)]
    return dict(points=p), [dict(designation='FICTIF', source='synthetic_test',
        observer_geometry='geocentric', positions=p)]


def test_geocentric_is_only_plausible():
    candidate, refs = case()
    r = compare_ephemerides(candidate, refs)
    assert r['status'] == 'plausible_match' and not r['discovery_claim']


def test_missing_sky_is_unidentified_not_discovery():
    r = assess_identifications(dict(candidates=[dict(points=[dict(frame_id='1', x=2, y=3)])]))
    assert r['candidates'][0]['identification']['status'] == 'unidentified'
    assert not r['identification_summary']['network_queries_performed']


def test_qualified_match_and_ambiguity():
    candidate, refs = case()
    candidate.update(clock_qualified=True, absolute_astrometry_qualified=True, human_reviewed=True)
    refs[0].update(observer_geometry='qualified_topocentric', time_scale_verified=True)
    assert compare_ephemerides(candidate, refs)['status'] == 'identified_with_evidence'
    assert compare_ephemerides(candidate, refs+refs)['status'] == 'ambiguous_matches'


def test_epoch_mismatch_not_compared():
    candidate, refs = case()
    refs[0]['positions'] = [dict(p, epoch_key='wrong') for p in refs[0]['positions']]
    assert compare_ephemerides(candidate, refs)['status'] == 'unidentified'


def test_distant_catalogue_not_a_match():
    candidate, refs = case()
    refs[0]['positions'] = [dict(p, ra_deg=20.) for p in refs[0]['positions']]
    assert not compare_ephemerides(candidate, refs)['matches']


def test_duplicate_frame_rejected():
    candidate, refs = case()
    candidate['points'].append(candidate['points'][0])
    with pytest.raises(ValueError):
        compare_ephemerides(candidate, refs)


def test_shift_stack_predictions_not_independent_positions():
    candidate, refs = case()
    candidate['points'] = [dict(p, position_kind='predicted_from_resampled_collective_proposal') for p in candidate['points']]
    assert compare_ephemerides(candidate, refs)['status'] == 'unidentified'
