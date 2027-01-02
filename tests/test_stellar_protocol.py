# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Vérifier les déclarations seules. EN: Check declarations only."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

import pytest

from gar import registration
from gar.stellar_protocol import build_protocol, validate_protocol

ROOT = Path(__file__).resolve().parents[1]


def test_only_declared_width_can_differ():
    """FR : Un seul paramètre varie. EN: Exactly one parameter varies."""
    p = build_protocol(ROOT)
    candidate = deepcopy(p['candidate'])
    assert candidate['parameters']['binned_fwhm'] == 3
    candidate['parameters']['binned_fwhm'] = 2
    assert candidate == p['baseline']
    assert p['baseline']['parameters'] == registration.PARAMETERS
    assert p['baseline']['registration']['criteria'] == registration.CRITERIA
    assert validate_protocol(json.loads(json.dumps(p)), ROOT)['status'] == 'valid_prepared_protocol'


@pytest.mark.parametrize('section,key,value', [
    ('parameters', 'threshold_sigma', 4), ('parameters', 'isolation_pixels', 7),
    ('parameters', 'max_hypotheses', 1001), ('parameters', 'max_refinements', 11),
    ('parameters', 'margin_pixels', 9), ('parameters', 'saturation_adu', 66000),
    ('parameters', 'binned_fwhm', 4), ('finder_options', 'min_separation', 3),
    ('finder_options', 'exclude_border', False), ('noise', 'sigma_clip', 2),
])
def test_undeclared_extractor_changes_rejected(section, key, value):
    """FR : Refuser une variante non prévue. EN: Reject unplanned variants."""
    p = build_protocol(ROOT)
    p['candidate'][section][key] = value
    with pytest.raises(ValueError, match='Changed or stale'):
        validate_protocol(p, ROOT)


@pytest.mark.parametrize('change', ['seed', 'count', 'gate', 'cap', 'claim', 'type', 'source', 'dependency', 'extra'])
def test_stale_or_overstated_contract_rejected(change):
    """FR : Ni fuite de réserve ni succès inventé. EN: No reserve leak or invented success."""
    p = build_protocol(ROOT)
    if change == 'seed':
        p['scenes'][0]['reserved_seed'] = p['scenes'][0]['design_seed']
    elif change == 'count':
        p['scenes'][0]['sources'] = 80
    elif change == 'gate':
        p['candidate']['registration']['criteria']['min_control'] = 9
    elif change == 'cap':
        p['future_resource_guard']['max_frames'] = 9
    elif change == 'claim':
        p['experiment_executed'] = True
    elif change == 'type':
        p['future_resource_guard']['parallel_runs'] = True
    elif change == 'source':
        p['source_pins']['src/gar/registration.py'] = '0'*64
    elif change == 'dependency':
        p['dependencies']['photutils'] = 'other'
    else:
        p['unplanned'] = True
    with pytest.raises(ValueError, match='Changed or stale'):
        validate_protocol(p, ROOT)


def test_scopes_seeds_and_pins():
    """FR : Quatre scènes et sources traçables. EN: Four scenes and traceable sources."""
    p = build_protocol(ROOT)
    assert [s['sources'] for s in p['scenes']] == [64, 64, 32, 0]
    seeds = [s[k] for s in p['scenes'] for k in ('design_seed', 'reserved_seed')]
    assert len(seeds) == len(set(seeds)) == 8
    assert all(s['frames'] == 8 and s['native_shape'] == [512, 512] for s in p['scenes'])
    assert all(hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == pin for name, pin in p['source_pins'].items())
    assert not p['measurements']['equal_noise_multiplier_is_equal_false_alarm_probability']


def test_no_detector_fit_or_image_access(monkeypatch):
    """FR : Interdire l'analyse durant la préparation. EN: Forbid analysis during preparation."""
    def forbidden(*args, **kwargs):
        raise AssertionError('No image analysis in protocol preparation')
    for name in ('detect', 'solve', 'rigid_fit'):
        monkeypatch.setattr(registration, name, forbidden)
    monkeypatch.setattr(registration.fits, 'open', forbidden)
    monkeypatch.setattr(registration.DAOStarFinder, '__call__', forbidden)
    assert validate_protocol(build_protocol(ROOT), ROOT)['experiment_executed'] is False


def test_fresh_objects_cannot_modify_baseline():
    """FR : Protéger les paramètres historiques. EN: Protect historical parameters."""
    p = build_protocol(ROOT)
    p['baseline']['parameters']['threshold_sigma'] = 99
    assert build_protocol(ROOT)['baseline']['parameters']['threshold_sigma'] == 5
    assert registration.PARAMETERS['threshold_sigma'] == 5
