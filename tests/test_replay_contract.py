# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Identités et limites du contrat. EN: Contract identities and limits."""
from copy import deepcopy
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

import pytest

from gar import replay_contract as contract
from gar.registration import PARAMETERS, CRITERIA
from gar.archive_processing import PROCESSING_PARAMETERS


def header(index=0):
    """FR : Métadonnées déclarées fictives. EN: Declared fictional metadata."""
    result = {k: contract.DEFAULTS.get(k) for k in contract.KEYS}
    result.update(SIMPLE=True, BITPIX=16, NAXIS=2, NAXIS1=16, NAXIS2=16,
        OBJECT='Fictional', INSTRUME='Fictional', FILTER='IR-CUT', EXPTIME=10.,
        DATE_OBS='unused', **{'DATE-OBS': (datetime(2040, 1, 2) + timedelta(seconds=11*index)).isoformat()})
    return result


def selection():
    """FR : Huit empreintes distinctes. EN: Eight distinct hashes."""
    ids = [f'{i+1:064x}:0' for i in range(8)]
    return dict(frame_ids=ids, reference_frame_id=ids[0], context='fictional',
                window_id='W', session_id='S')


def worksets():
    """FR : Deux manifestes sans fichier. EN: Two manifests without filesystem reads."""
    files = [dict(local_copy=f'copies/{i}.fit', source='X:/USB/never-open.fit',
        sha256_copy=f'{i+1:064x}', sha256_before=f'{i+1:064x}', sha256_after=f'{i+1:064x}',
        hdus=[dict(hdu_index=0, type='PrimaryHDU', cards=[dict(keyword=k, value=v)
            for k, v in header(i).items() if k in contract.KEYS])]) for i in range(8)]
    return [dict(path='local/a/workset.json', document=dict(workset_schema_version='1.0', success=True, files=files)),
            dict(path='local/b/workset.json', document=dict(workset_schema_version='1.0', success=True, files=deepcopy(files)))]


def verified_frames():
    """FR : Preuves fictives complètes. EN: Complete fictional verification records."""
    return [dict(frame_id=fid, path=f'local/copies/{i}.fit', sha256=fid[:64],
        sha256_before=fid[:64], sha256_after=fid[:64], hdu=0, header_opened=True,
        header=header(i), reasons=[]) for i, fid in enumerate(selection()['frame_ids'])]


PINS = {n: 'a'*64 for n in ('src/gar/replay_contract.py', 'src/gar/registration.py', 'src/gar/archive_processing.py')}


def test_lexical_resolution_retains_aliases_without_any_file_access():
    ws = worksets()
    before = deepcopy(ws)
    with patch.object(Path, 'open', side_effect=AssertionError('no I/O')):
        result = contract.resolve_copies(selection(), ws)
    assert ws == before and len(result) == 8
    assert all(r['workset_order'] == 0 and len(r['aliases']) == 2 for r in result)
    ws[0]['document']['files'].reverse()
    again = contract.resolve_copies(selection(), ws)
    assert [r['path'] for r in result] == [r['path'] for r in again]


@pytest.mark.parametrize('case', ['sha', 'missing', 'foreign_path', 'parent_path', 'alias_header', 'hdu', 'duplicate_card'])
def test_resolution_conflicts_are_not_silently_replaced(case):
    ws = worksets()
    item = ws[0]['document']['files'][0]
    if case == 'sha': item['sha256_before'] = 'bad'
    elif case == 'missing':
        for w in ws: w['document']['files'].pop(0)
    elif case == 'foreign_path': item['local_copy'] = 'X:/USB/image.fit'
    elif case == 'parent_path': item['local_copy'] = '../image.fit'
    elif case == 'alias_header': ws[1]['document']['files'][0]['hdus'][0]['cards'][0]['value'] = False
    elif case == 'hdu': item['hdus'][0]['hdu_index'] = 1
    else: item['hdus'][0]['cards'].append(dict(keyword='BITPIX', value=16))
    with pytest.raises(ValueError): contract.resolve_copies(selection(), ws)


@pytest.mark.parametrize('case', ['count', 'reference', 'hdu', 'duplicate', 'nonstring'])
def test_selection_order_and_primary_hdu_contract(case):
    selected = selection()
    if case == 'count': selected['frame_ids'].pop()
    elif case == 'reference': selected['reference_frame_id'] = selected['frame_ids'][1]
    elif case == 'hdu': selected['frame_ids'][1] = selected['frame_ids'][1][:-1] + '1'
    elif case == 'duplicate': selected['frame_ids'][1] = selected['frame_ids'][0]
    else: selected['frame_ids'][1] = []
    with pytest.raises(ValueError): contract.selected_identity(selected)


@pytest.mark.parametrize('key,value', [('EXPTIME', 0), ('EXPTIME', True), ('EXPTIME', float('inf')),
    ('EXPTIME', 10**400), ('BITPIX', 12), ('NAXIS', 3), ('NAXIS', 2.), ('NAXIS1', 0),
    ('STACKCNT', 3), ('FILTER', None), ('DATE-OBS', '2040-01-02T00:00:00Z')])
def test_structural_and_declared_metadata_domains(key, value):
    old = header()
    altered = deepcopy(old)
    altered[key] = value
    assert contract.check_header(altered, old)


def test_ready_contract_copies_frozen_parameters_without_fitting():
    selected, frames = selection(), verified_frames()
    before = deepcopy((selected, frames, PARAMETERS, CRITERIA, PROCESSING_PARAMETERS))
    with patch('numpy.linalg.svd', side_effect=AssertionError('no fit')):
        report, sealed = contract.assemble_contract(selected, frames, PINS)
    assert report['status'] == 'ready_for_future_replay'
    assert sealed['registration_parameters'] == PARAMETERS
    assert sealed['criteria'] == CRITERIA and sealed['processing_parameters'] == PROCESSING_PARAMETERS
    assert sealed['frames'][-1]['seconds_declared'] == 77
    assert not sealed['image_processing_authorized_by_this_file']
    assert not sealed['clock_qualified'] and not report['pixels_decoded']
    assert (selected, frames, PARAMETERS, CRITERIA, PROCESSING_PARAMETERS) == before


@pytest.mark.parametrize('case', ['gain', 'scale', 'filter', 'date', 'duplicate_time', 'reverse_time', 'gap', 'header_missing', 'copy_changed', 'no_header_open', 'recorded_failure'])
def test_blocked_contract_never_substitutes_frames(case):
    frames = verified_frames()
    h = frames[1]['header']
    if case == 'gain': h['GAIN'] = 80
    elif case == 'scale': h['BZERO'] = 32768
    elif case == 'filter': h['FILTER'] = 'other'
    elif case == 'date': h['DATE-OBS'] = '2040-01-03T00:00:11'
    elif case == 'duplicate_time': h['DATE-OBS'] = frames[0]['header']['DATE-OBS']
    elif case == 'reverse_time': h['DATE-OBS'] = '2040-01-01T23:59:59'
    elif case == 'gap': h['DATE-OBS'] = '2040-01-02T01:00:00'
    elif case == 'header_missing': frames[1].pop('header')
    elif case == 'copy_changed': frames[1]['sha256_after'] = 'b'*64
    elif case == 'no_header_open': frames[1]['header_opened'] = False
    else: frames[1]['reasons'] = ['hash_failure']
    report, sealed = contract.assemble_contract(selection(), frames, PINS)
    assert report['status'] == 'blocked' and sealed is None
    assert report['selection'] == selection() and report['blocking_reasons']


def test_1800_second_gap_is_inclusive_without_qualifying_utc():
    frames = verified_frames()
    for i, frame in enumerate(frames):
        frame['header']['DATE-OBS'] = (datetime(2040, 1, 2) + timedelta(seconds=1800*i)).isoformat()
        frame['header']['TIMESYS'] = 'UTC'
    result, sealed = contract.assemble_contract(selection(), frames, PINS)
    assert sealed is not None and not result['clock_qualified']
