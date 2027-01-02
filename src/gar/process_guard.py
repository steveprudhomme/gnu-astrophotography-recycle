# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Surveiller le vrai processus Windows, sans dépendance astronomique.
EN: Monitor the actual Windows process, without astronomical dependencies.
A kill-on-close job contains the launcher and descendants before startup. A
launch-bound handshake gates work and exit so the parent can take both readings.
Sampling is not a hard allocation cap. Historical memory evidence stays invalid.
"""
import contextlib
import ctypes as C
from ctypes import wintypes as W
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import time
import traceback
import uuid

ROOT = Path(__file__).resolve().parents[2]
LIMITS = dict(seconds_max=600, resident_bytes_strictly_below=4*1024**3,
              free_ram_bytes_strictly_above=1024**3,
              free_disk_bytes_strictly_above=3*1024**3)
INTERVAL = .1


def no_links(path):
    """FR : Refuser liens et jonctions des parents. EN: Reject parent links and junctions."""
    return not any(p.is_symlink() or getattr(p, 'is_junction', lambda: False)()
                   for p in (*reversed(path.parents), path))


class _Memory(C.Structure):
    _fields_ = [('length', W.DWORD), ('load', W.DWORD)]+[
        (n, C.c_ulonglong) for n in ('total', 'available', 'page_total', 'page_available',
                                   'virtual_total', 'virtual_available', 'extended')]


class _Counters(C.Structure):
    _fields_ = [('cb', W.DWORD), ('faults', W.DWORD)]+[
        (n, C.c_size_t) for n in ('peak', 'working', 'peak_paged', 'paged', 'peak_nonpaged',
                                'nonpaged', 'pagefile', 'peak_pagefile')]


class _BasicLimits(C.Structure):
    _fields_ = [('user', C.c_longlong), ('job_user', C.c_longlong), ('flags', W.DWORD),
                ('minimum', C.c_size_t), ('maximum', C.c_size_t), ('active', W.DWORD),
                ('affinity', C.c_size_t), ('priority', W.DWORD), ('scheduling', W.DWORD)]


class _ExtendedLimits(C.Structure):
    _fields_ = [('basic', _BasicLimits), ('io', C.c_ulonglong*6),
                ('process_memory', C.c_size_t), ('job_memory', C.c_size_t),
                ('peak_process', C.c_size_t), ('peak_job', C.c_size_t)]


class _Accounting(C.Structure):
    _fields_ = [(n, C.c_longlong) for n in ('user', 'kernel', 'period_user', 'period_kernel')]+[
        (n, W.DWORD) for n in ('faults', 'total', 'active', 'terminated')]


class _Startup(C.Structure):
    _fields_ = [('cb', W.DWORD), ('reserved', W.LPWSTR), ('desktop', W.LPWSTR), ('title', W.LPWSTR)]+[
        (n, W.DWORD) for n in ('x', 'y', 'xsize', 'ysize', 'xcount', 'ycount', 'fill', 'flags')]+[
        ('show', W.WORD), ('reserved_size', W.WORD), ('reserved_bytes', C.POINTER(W.BYTE)),
        ('stdin', W.HANDLE), ('stdout', W.HANDLE), ('stderr', W.HANDLE)]


class _ProcessInfo(C.Structure):
    _fields_ = [('process', W.HANDLE), ('thread', W.HANDLE), ('pid', W.DWORD), ('tid', W.DWORD)]


def _api():
    """FR : Déclarer les types Windows 64 bits. EN: Bind pointer-safe Windows API types."""
    if os.name != 'nt':
        raise OSError('Windows requis. / Windows required.')
    k = C.WinDLL('kernel32', use_last_error=True)
    signatures = {
        'CreateJobObjectW': ([C.c_void_p, W.LPCWSTR], W.HANDLE),
        'SetInformationJobObject': ([W.HANDLE, C.c_int, C.c_void_p, W.DWORD], W.BOOL),
        'QueryInformationJobObject': ([W.HANDLE, C.c_int, C.c_void_p, W.DWORD, C.c_void_p], W.BOOL),
        'AssignProcessToJobObject': ([W.HANDLE, W.HANDLE], W.BOOL),
        'IsProcessInJob': ([W.HANDLE, W.HANDLE, C.POINTER(W.BOOL)], W.BOOL),
        'TerminateJobObject': ([W.HANDLE, W.UINT], W.BOOL),
        'CreateProcessW': ([W.LPCWSTR, W.LPWSTR, C.c_void_p, C.c_void_p, W.BOOL, W.DWORD,
                            C.c_void_p, W.LPCWSTR, C.POINTER(_Startup), C.POINTER(_ProcessInfo)], W.BOOL),
        'OpenProcess': ([W.DWORD, W.BOOL, W.DWORD], W.HANDLE),
        'CloseHandle': ([W.HANDLE], W.BOOL),
        'ResumeThread': ([W.HANDLE], W.DWORD),
        'TerminateProcess': ([W.HANDLE, W.UINT], W.BOOL),
        'WaitForSingleObject': ([W.HANDLE, W.DWORD], W.DWORD),
        'GetExitCodeProcess': ([W.HANDLE, C.POINTER(W.DWORD)], W.BOOL),
        'GlobalMemoryStatusEx': ([C.POINTER(_Memory)], W.BOOL),
    }
    for name, (args, result) in signatures.items():
        function = getattr(k, name)
        function.argtypes, function.restype = args, result
    p = C.WinDLL('psapi', use_last_error=True)
    p.GetProcessMemoryInfo.argtypes = [W.HANDLE, C.POINTER(_Counters), W.DWORD]
    p.GetProcessMemoryInfo.restype = W.BOOL
    return k, p


def _require(ok):
    if not ok:
        raise C.WinError(C.get_last_error())


def _sample(handle, output, api):
    memory, counters = _Memory(), _Counters()
    memory.length, counters.cb = C.sizeof(memory), C.sizeof(counters)
    k, p = api
    _require(k.GlobalMemoryStatusEx(C.byref(memory)))
    _require(p.GetProcessMemoryInfo(handle, C.byref(counters), counters.cb))
    return dict(resident=int(counters.working), resident_peak=int(counters.peak),
                free_ram=int(memory.available), free_disk=shutil.disk_usage(output).free)


def probe(pid, output):
    """FR : Mesurer un PID explicite. EN: Measure one explicit PID, not an inferred launcher."""
    api = _api()
    handle = api[0].OpenProcess(0x410, False, pid)
    _require(handle)
    try:
        return _sample(handle, output, api)
    finally:
        api[0].CloseHandle(handle)


def reason(sample, limits=LIMITS):
    """FR : Conserver les comparaisons historiques. EN: Retain the historical strict comparisons."""
    if sample['seconds'] > limits['seconds_max']:
        return 'duration_limit'
    for field, bound, high, label in [
        ('resident', 'resident_bytes_strictly_below', True, 'resident_limit'),
        ('free_ram', 'free_ram_bytes_strictly_above', False, 'free_ram_limit'),
        ('free_disk', 'free_disk_bytes_strictly_above', False, 'free_disk_limit')]:
        if (high and sample[field] >= limits[bound]) or (not high and sample[field] <= limits[bound]):
            return label
    return None


def _save(path, value):
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    temporary.replace(path)


def _permit(path, token):
    """FR : Publier l'accord complet d'un seul coup. EN: Publish each complete permission atomically."""
    temporary = path.with_suffix('.tmp')
    temporary.write_text(token, encoding='utf-8')
    temporary.replace(path)


class _Job:
    """FR : Contenir les descendants avant tout démarrage.
    EN: Contain descendants before execution. Only kill-on-close is configured;
    a committed-memory job limit would differ from the historical resident cap.
    """

    def __init__(self, command):
        self.api = _api()
        self.k = self.api[0]
        self.job = self.process = self.actual = None
        info = _ProcessInfo()
        try:
            self.job = self.k.CreateJobObjectW(None, None)
            _require(self.job)
            limits = _ExtendedLimits()
            limits.basic.flags = 0x2000  # KILL_ON_JOB_CLOSE, no memory-rule change.
            _require(self.k.SetInformationJobObject(self.job, 9, C.byref(limits), C.sizeof(limits)))
            startup = _Startup()
            startup.cb, startup.flags, startup.show = C.sizeof(startup), 1, 0
            text = C.create_unicode_buffer(subprocess.list2cmdline(command))
            _require(self.k.CreateProcessW(command[0], text, None, None, False,
                                           0x08000004, None, str(ROOT), C.byref(startup), C.byref(info)))
            self.process, self.pid = info.process, int(info.pid)
            # FR : Affecter le groupe avant de libérer le thread suspendu.
            # EN: Assign the job before releasing the suspended primary thread.
            _require(self.k.AssignProcessToJobObject(self.job, self.process))
            if self.k.ResumeThread(info.thread) == 0xFFFFFFFF:
                _require(False)
        except BaseException:
            if info.process:
                self.k.TerminateProcess(info.process, 1)
                self.k.WaitForSingleObject(info.process, 5000)
            self.close()
            raise
        finally:
            if info.thread:
                self.k.CloseHandle(info.thread)

    def identify(self, pid):
        handle = self.k.OpenProcess(0x410, False, pid)
        _require(handle)
        try:
            belongs = W.BOOL()
            _require(self.k.IsProcessInJob(handle, self.job, C.byref(belongs)))
            if not belongs.value:
                raise ValueError('PID hors groupe. / PID outside launch group.')
        except BaseException:
            self.k.CloseHandle(handle)
            raise
        self.actual = handle

    def poll(self):
        status = self.k.WaitForSingleObject(self.process, 0)
        if status == 258:
            return None
        if status != 0:
            _require(False)
        result = W.DWORD()
        _require(self.k.GetExitCodeProcess(self.process, C.byref(result)))
        return int(result.value)

    def stop(self):
        _require(self.k.TerminateJobObject(self.job, 1))
        start = time.monotonic()
        while True:
            counts = _Accounting()
            _require(self.k.QueryInformationJobObject(self.job, 1, C.byref(counts), C.sizeof(counts), None))
            if not counts.active:
                return True
            if time.monotonic()-start > 5:
                return False
            time.sleep(.01)

    def close(self):
        for name in ('actual', 'process', 'job'):
            handle = getattr(self, name, None)
            if handle:
                self.k.CloseHandle(handle)
                setattr(self, name, None)


def run_guarded(script, arguments, output, limits=None, *, _sample_transform=None):
    """FR : Surveiller une tâche, avec identité et mesure finale obligatoires.
    EN: Require a verified identity, pre-task permission and final measurement.
    The private transform is an image-free test seam; reports label simulated
    readings separately from actual peaks. Production resource values cannot vary.
    """
    limits = dict(LIMITS if limits is None else limits)
    if any(limits.get(k) != v for k, v in LIMITS.items()):
        raise ValueError('Limites historiques requises. / Historical limits required.')
    script, output = Path(script).absolute(), Path(output).absolute()
    if (not script.is_relative_to(ROOT/'examples') or not script.is_file() or not no_links(script)
            or '..' in script.parts or '..' in output.parts or not output.is_relative_to(ROOT/'local')
            or not no_links(output) or output.exists()):
        raise ValueError('Source du dépôt et sortie locale neuve requises. / Repository script and new local output required.')
    output.mkdir(parents=True)
    token = uuid.uuid4().hex
    state = dict(schema='gar-process-guard-1', status='stopped', reason=None,
                 launcher_pid=None, worker_pid=None, identity_verified=False,
                 task_permitted=False, completion_verified=False, cleanup_verified=False,
                 final_reading_after_completion=False,
                 initial_resident_bytes=None, peak_resident_bytes=0, evaluated_peak_bytes=0,
                 samples=0, sampling_seconds=INTERVAL, simulated_readings=_sample_transform is not None,
                 sampled_not_hard_allocation_cap=True, limits=limits, image_access=False)
    job = None
    started = time.monotonic()
    try:
        preflight = dict(probe(os.getpid(), output), resident=0, seconds=0)
        why = reason(preflight, limits)
        if why:
            state['reason'] = why
            return state
        command = [sys.executable, '-B', '-m', 'gar.process_guard', '--bootstrap',
                   str(output), token, str(script), *map(str, arguments)]
        job = _Job(command)
        state['launcher_pid'] = job.pid
        while True:
            elapsed = time.monotonic()-started
            identity = output/'identity.json'
            if not state['identity_verified'] and identity.exists():
                if identity.stat().st_size > 4096:
                    raise ValueError('Identité trop grande. / Oversized identity.')
                message = json.loads(identity.read_bytes())
                pid = message.get('pid')
                if message.get('token') != token or type(pid) is not int or pid <= 0:
                    raise ValueError('Identité invalide. / Invalid launch identity.')
                job.identify(pid)
                state.update(worker_pid=pid, identity_verified=True)
            if state['identity_verified']:
                observed = _sample(job.actual, output, job.api)
                state['samples'] += 1
                state['peak_resident_bytes'] = max(state['peak_resident_bytes'], observed['resident_peak'])
                if state['initial_resident_bytes'] is None:
                    state['initial_resident_bytes'] = observed['resident']
                measured = dict(observed, resident=observed['resident_peak'], seconds=elapsed)
                if _sample_transform:
                    measured = _sample_transform(dict(measured), dict(state))
                state['evaluated_peak_bytes'] = max(state['evaluated_peak_bytes'], measured['resident'])
                why = reason(measured, limits)
                if why:
                    state['reason'] = why
                    break
                if not state['task_permitted']:
                    _permit(output/'start.ack', token)
                    state['task_permitted'] = True
                finished = output/'finished.json'
                if finished.exists():
                    if finished.stat().st_size > 4096:
                        raise ValueError('Fin trop grande. / Oversized completion.')
                    message = json.loads(finished.read_bytes())
                    if message.get('token') != token or type(message.get('returncode')) is not int:
                        raise ValueError('Fin invalide. / Invalid completion identity.')
                    # FR : Le processus attend encore : sa pointe reste mesurable.
                    # EN: Read AFTER the completion message. A short allocation
                    # can occur between the regular sample and message arrival.
                    last = _sample(job.actual, output, job.api)
                    state['samples'] += 1
                    state['peak_resident_bytes'] = max(state['peak_resident_bytes'], last['resident_peak'])
                    final = dict(last, resident=last['resident_peak'], seconds=time.monotonic()-started)
                    if _sample_transform:
                        final = _sample_transform(dict(final), dict(state))
                    state['evaluated_peak_bytes'] = max(state['evaluated_peak_bytes'], final['resident'])
                    state['final_reading_after_completion'] = True
                    why = reason(final, limits)
                    if why:
                        state['reason'] = why
                        break
                    state.update(completion_verified=True, returncode=message['returncode'])
                    _permit(output/'finish.ack', token)
                    state['status'] = 'complete' if message['returncode'] == 0 else 'worker_error'
                    break
            else:
                health = dict(probe(job.pid, output), resident=0, seconds=elapsed)
                why = reason(health, limits)
                if why:
                    state['reason'] = why
                    break
            if job.poll() is not None:
                state['reason'] = 'worker_exited_without_completion'
                break
            _save(output/'progress.json', state)
            time.sleep(INTERVAL)
    except (OSError, ValueError, TypeError) as error:
        state.update(reason='monitor_error', error=str(error))
    except BaseException as error:
        state.update(reason='unexpected_monitor_exception', error=type(error).__name__)
        raise
    finally:
        try:
            state['cleanup_verified'] = job.stop() if job else True
            if not state['cleanup_verified']:
                state.update(status='stopped', reason='cleanup_unverified')
        finally:
            if job:
                job.close()
            state['seconds'] = time.monotonic()-started
            _save(output/'guard.json', state)
    return state


def _bootstrap(output, token, script, arguments):
    """FR : Attendre les accords du parent avant tâche et sortie.
    EN: Gate both work and exit. This bootstrap imports no image library; the
    job is already assigned. Closing the parent job handle stops this wait too.
    """
    output = Path(output)
    with (output/'worker.log').open('w', encoding='utf-8') as log, contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
        _save(output/'identity.json', dict(pid=os.getpid(), token=token))
        def wait(name):
            while not (output/name).exists():
                time.sleep(.01)
            if (output/name).read_text('utf-8') != token:
                raise ValueError('Accord invalide. / Invalid parent permission.')
        wait('start.ack')
        code = 0
        try:
            sys.argv = [script, *arguments]
            os.environ['_GAR_GUARDED_WORKER'] = token
            runpy.run_path(script, run_name='__main__')
        except SystemExit as error:
            code = error.code if type(error.code) is int else (0 if error.code is None else 1)
        except BaseException:
            traceback.print_exc()
            code = 1
        log.flush()
        _save(output/'finished.json', dict(token=token, returncode=code))
        wait('finish.ack')
    return code


if __name__ == '__main__':
    if len(sys.argv) < 5 or sys.argv[1] != '--bootstrap':
        raise SystemExit('Interne uniquement. / Internal bootstrap only.')
    raise SystemExit(_bootstrap(Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5:]))
