# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""Metadata only: no large image or memory-exhaustion experiment."""
from copy import deepcopy
import json
from pathlib import Path
import socket
import subprocess
import sys
import pytest
from gar.archive_load_budget import (assess_window_load, normalize_capabilities,
    MIB, DEFAULT_MAXIMUM_LOAD_BYTES, RESERVE_BYTES)


def descriptor(height=1080, width=1920, bitpix=16, **extra):
    return dict(dimensions=[height,width],bitpix=bitpix,compressed=False,**extra)


@pytest.mark.parametrize('bitpix',[8,16,32,64,-32,-64])
def test_supported_storage_and_scaling_use_eight_decoded_bytes(bitpix):
    image=descriptor(bitpix=bitpix, bscale=2., bzero=32768.)
    before=deepcopy(image)
    decision=assess_window_load([image]*8)
    assert decision['status']=='accepted'
    assert decision['decoded_bytes']==8*1080*1920*8
    assert decision['transient_copy_bytes']==1080*1920*8
    assert decision['estimated_loading_bytes']==9*1080*1920*8+RESERVE_BYTES
    assert image==before
    assert json.loads(json.dumps(decision))==decision


def test_budget_boundary_exactly_inclusive_and_one_byte_over_refuses():
    images=[descriptor(64,64)]*2
    need=assess_window_load(images)['estimated_loading_bytes']
    assert assess_window_load(images, maximum_load_bytes=need)['status']=='accepted'
    assert assess_window_load(images, maximum_load_bytes=need-1)['reason']=='loading_budget_exceeded'


def test_combined_budget_refuses_even_when_each_frame_is_individually_allowed():
    image=descriptor(2000,2000)
    assert assess_window_load([image], maximum_load_bytes=128*MIB)['status']=='accepted'
    assert assess_window_load([image]*4, maximum_load_bytes=128*MIB)['reason']=='loading_budget_exceeded'


def test_largest_not_first_frame_is_used_for_transient_copy():
    result=assess_window_load([descriptor(64,64),descriptor(100,200)])
    assert result['transient_copy_bytes']==100*200*8


def test_frame_capacity_and_configured_lower_capacity():
    assert assess_window_load([descriptor()]*9)['reason']=='processor_frame_capacity'
    assert assess_window_load([descriptor()]*3,capabilities={'maximum_frames':2})['reason']=='processor_frame_capacity'


def test_native_pixel_limit_and_arbitrarily_large_integer_dimensions():
    assert assess_window_load([descriptor(4000,5000)])['reason']=='loading_budget_exceeded'
    assert assess_window_load([descriptor(4000,5001)])['reason']=='frame_pixel_limit'
    assert assess_window_load([descriptor(2**100,2**100)])['reason']=='frame_pixel_limit'


def test_processor_geometry_even_minimum_and_common_shape():
    caps=dict(minimum_axis=64,require_even=True,require_common_shape=True)
    for image in [descriptor(63,64),descriptor(64,65)]:
        assert assess_window_load([image],capabilities=caps)['reason']=='processor_geometry'
    assert assess_window_load([descriptor(64,64),descriptor(64,66)],capabilities=caps)['reason']=='processor_common_shape'
    assert assess_window_load([descriptor(64,64)],capabilities=caps)['status']=='accepted'


@pytest.mark.parametrize('value',[0,-1,True,1.2,None,'256'])
def test_invalid_budgets_raise(value):
    with pytest.raises(ValueError):assess_window_load([descriptor()],maximum_load_bytes=value)


@pytest.mark.parametrize('shape',[[0,64],[-1,64],[64.0,64],[True,64],[64],[64,64,1],None])
def test_invalid_dimensions_refuse(shape):
    image=descriptor(); image['dimensions']=shape
    assert assess_window_load([image])['reason']=='invalid_descriptor'


@pytest.mark.parametrize('bitpix',[0,12,128,True,'16',None])
def test_unknown_storage_refuses(bitpix):
    assert assess_window_load([descriptor(bitpix=bitpix)])['reason']=='unsupported_storage'


def test_compressed_or_missing_window_is_not_accepted():
    image=descriptor();image['compressed']=True
    assert assess_window_load([image])['reason']=='unsupported_compression'
    assert assess_window_load([])['reason']=='empty_window'


@pytest.mark.parametrize('caps',[{'unknown':3},{'maximum_frames':0},{'maximum_frames':65},
    {'minimum_axis':False},{'maximum_native_pixels':20_000_001},{'require_even':1},[]])
def test_invalid_processor_capabilities_raise(caps):
    with pytest.raises(ValueError):normalize_capabilities(caps)


def test_budget_does_not_probe_filesystem_or_network(monkeypatch):
    def forbidden(*args,**kwargs):pytest.fail('No file/network access permitted')
    for name in ['open','exists','stat','resolve']:monkeypatch.setattr(Path,name,forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    result=assess_window_load([descriptor()]*8)
    assert result['maximum_load_bytes']==DEFAULT_MAXIMUM_LOAD_BYTES
    assert result['status']=='accepted'
    assert not result['process_peak_measured']
    assert not result['memory_exhaustion_impossible']


def test_public_example_runs_isolated_without_large_arrays_or_observations(tmp_path):
    example=Path(__file__).resolve().parents[1]/'examples/check_archive_load_budget.py'
    result=subprocess.run([sys.executable,'-I',str(example)],cwd=tmp_path,
                          capture_output=True,text=True,check=True)
    data=json.loads(result.stdout)
    assert data['synthetic_only'] and not data['observation_files_opened'] and not data['pixel_arrays_created']
    assert [x['status'] for x in data['decisions']]==['accepted','refused','refused','refused']
    assert not list(tmp_path.iterdir())
