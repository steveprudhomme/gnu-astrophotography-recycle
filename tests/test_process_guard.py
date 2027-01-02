# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Aucun pixel ou détecteur. EN: Process-only fixtures, never images."""
import ast
import json
import os
from pathlib import Path
import subprocess
import sys
import uuid

import pytest

from gar import process_guard as guard

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT/'examples/process_guard_demo.py'
pytestmark = pytest.mark.skipif(os.name != 'nt', reason='Windows process guard')


@pytest.fixture
def output():
    """FR : Conserver les preuves locales. EN: Keep independent local proof folders."""
    return ROOT/'local/reg18g-control/tests'/uuid.uuid4().hex


def run(output, fixture, **kwargs):
    return guard.run_guarded(SCRIPT, ['--output', str(output), '--fixture', fixture], output, **kwargs)


@pytest.mark.parametrize('field,value', [('seconds', 600.1), ('resident', 4*1024**3),
                                       ('free_ram', 1024**3), ('free_disk', 3*1024**3)])
def test_limits_match_historical_function_without_importing_images(field, value):
    tree = ast.parse((ROOT/'src/gar/stellar_experiment.py').read_text('utf-8-sig'))
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name=='guard_reason')
    scope = {}
    exec(compile(ast.Module(body=[node], type_ignores=[]), '<historical pure guard>', 'exec'), scope)
    sample = dict(seconds=600, resident=4*1024**3-1, free_ram=1024**3+1, free_disk=3*1024**3+1)
    assert guard.reason(sample) is None
    sample[field] = value
    assert guard.reason(sample) == scope['guard_reason'](sample, guard.LIMITS)


def test_limits_cannot_be_relaxed(output):
    changed = dict(guard.LIMITS, seconds_max=601)
    with pytest.raises(ValueError, match='Historical limits required'):
        run(output, 'error', limits=changed)
    assert not output.exists()


@pytest.mark.parametrize('fixture', ['allocate', 'fast'])
def test_actual_process_peak_and_final_measurement(output, fixture):
    report = run(output, fixture)
    assert report['status']=='complete', report
    assert report['identity_verified'] and report['task_permitted']
    assert report['final_reading_after_completion'] and report['completion_verified']
    assert report['peak_resident_bytes']-report['initial_resident_bytes'] >= 48*1024**2
    assert report['cleanup_verified'] and report['worker_pid'] != os.getpid()
    assert not report['simulated_readings']


def test_worker_error_keeps_traceback_and_cleans_group(output):
    report = run(output, 'error')
    assert report['status']=='worker_error' and report['returncode']==1
    assert report['cleanup_verified'] and report['final_reading_after_completion']
    assert 'Expected fixture error' in (output/'worker.log').read_text('utf-8')


def test_simulated_reading_stops_real_group_without_changing_cap(output):
    def transform(sample, state):
        if state['task_permitted']:
            sample['resident'] = guard.LIMITS['resident_bytes_strictly_below']
        return sample
    report = run(output, 'wait', _sample_transform=transform)
    assert report['reason']=='resident_limit' and report['cleanup_verified']
    assert report['evaluated_peak_bytes']==4*1024**3
    assert report['peak_resident_bytes'] < 4*1024**3 and report['simulated_readings']
    assert not report['completion_verified']


def test_foreign_process_identity_cannot_be_admitted(monkeypatch, output):
    original = guard._Job.identify
    monkeypatch.setattr(guard._Job, 'identify', lambda self, pid: original(self, os.getpid()))
    report = run(output, 'wait')
    assert report['reason']=='monitor_error' and not report['task_permitted']
    assert report['cleanup_verified'] and 'PID outside' in report['error']


def test_wrong_launch_token_cannot_permit_task(monkeypatch, output):
    original = guard._Job
    class WrongToken(original):
        def __init__(self, command):
            command = list(command)
            command[6] = 'wrong-token'
            super().__init__(command)
    monkeypatch.setattr(guard, '_Job', WrongToken)
    report = run(output, 'wait')
    assert report['reason']=='monitor_error' and not report['task_permitted']
    assert report['cleanup_verified'] and 'Invalid launch identity' in report['error']


def test_probe_failure_stops_group_before_task(monkeypatch, output):
    original = guard._sample
    calls = []
    def broken(*args):
        calls.append(1)
        if len(calls)>2:
            raise OSError('fixture probe failure')
        return original(*args)
    monkeypatch.setattr(guard, '_sample', broken)
    report = run(output, 'wait')
    assert report['reason']=='monitor_error' and report['cleanup_verified']


def test_unexpected_parent_exception_still_stops_group(output):
    def broken(sample, state):
        raise RuntimeError('fixture monitor exception')
    with pytest.raises(RuntimeError, match='fixture monitor exception'):
        run(output, 'wait', _sample_transform=broken)
    report = json.loads((output/'guard.json').read_bytes())
    assert report['cleanup_verified'] and report['reason']=='unexpected_monitor_exception'


def test_missing_identity_never_permits_task(monkeypatch, output):
    class EmptyJob:
        def __init__(self, command):
            self.pid = os.getpid()
        def poll(self):
            return 0
        def stop(self):
            return True
        def close(self):
            pass
    monkeypatch.setattr(guard, '_Job', EmptyJob)
    report = run(output, 'error')
    assert report['reason']=='worker_exited_without_completion'
    assert not report['identity_verified'] and not report['task_permitted']


def test_occupied_output_is_preserved(output):
    output.mkdir(parents=True)
    (output/'keep.txt').write_text('unchanged')
    with pytest.raises(ValueError, match='new local output'):
        run(output, 'error')
    assert (output/'keep.txt').read_text()=='unchanged'


def test_scientific_cli_remains_blocked_without_opening_protocol(output):
    p = subprocess.run([sys.executable, '-B', str(ROOT/'examples/stellar_experiment_demo.py'),
        '--protocol', str(output/'nonexistent.json'), '--cohort', 'reserved', '--output', str(output)],
        capture_output=True, text=True)
    assert p.returncode != 0 and 'New scientific trial not authorized' in p.stderr
    assert not output.exists()
