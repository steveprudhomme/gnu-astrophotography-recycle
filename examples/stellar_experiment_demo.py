# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Comparaison fictive bornée. EN: Bounded fictional comparison, Windows."""
import argparse
import ctypes
from ctypes import wintypes
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

from gar.stellar_experiment import guard_reason, trial
from gar.stellar_protocol import validate_protocol
from gar.workset import no_links

ROOT = Path(__file__).resolve().parents[1]


def local(path):
    """FR : Limiter toutes les entrées/sorties à local. EN: Restrict I/O to local."""
    path = Path(path).absolute()
    if '..' in path.parts or not path.is_relative_to(ROOT/'local') or not no_links(path):
        raise ValueError('Chemin local sans lien requis. / Local unlinked path required.')
    return path


def save(path, value):
    """FR : Remplacer seulement un rapport du dossier neuf. EN: Save a new-run report atomically."""
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    temporary.replace(path)


def probe(pid, output):
    """FR : Lire RAM libre et mémoire résidente sous Windows.
    EN: Read available physical RAM and resident working set on Windows.
    Sampling is not a hard allocation cap; record sampling and observed peaks.
    Fail closed if the platform or memory probe is unavailable.
    """
    if os.name != 'nt':
        raise OSError('Garde Windows requise. / Windows resource guard required.')

    class Memory(ctypes.Structure):
        _fields_ = [('length', wintypes.DWORD), ('load', wintypes.DWORD)]+[
            (name, ctypes.c_ulonglong) for name in
            ('total', 'available', 'page_total', 'page_available', 'virtual_total', 'virtual_available', 'extended')]

    class Process(ctypes.Structure):
        _fields_ = [('cb', wintypes.DWORD), ('faults', wintypes.DWORD)]+[
            (name, ctypes.c_size_t) for name in
            ('peak', 'working', 'peak_paged', 'paged', 'peak_nonpaged', 'nonpaged', 'pagefile', 'peak_pagefile')]

    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    psapi = ctypes.WinDLL('psapi', use_last_error=True)
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(Process), wintypes.DWORD]
    handle = kernel.OpenProcess(0x410, False, pid)
    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        state, process = Memory(), Process()
        state.length, process.cb = ctypes.sizeof(state), ctypes.sizeof(process)
        if not kernel.GlobalMemoryStatusEx(ctypes.byref(state)) or not psapi.GetProcessMemoryInfo(handle, ctypes.byref(process), process.cb):
            raise ctypes.WinError(ctypes.get_last_error())
        return dict(resident=int(process.working), resident_peak=int(process.peak),
                    free_ram=int(state.available), free_disk=shutil.disk_usage(output).free)
    finally:
        kernel.CloseHandle(handle)


def run(args):
    """FR : Conception puis réserve scellée ; aucun réessai automatique.
    EN: Run sequential arms in monitored child processes. Identical scene hashes
    bind the two widths. A guard stop preserves progress and leaves later arms
    explicitly unattempted. The reserved lock is never automatically removed.
    """
    source = local(args.protocol)
    if source.stat().st_size > 1024**2:
        raise ValueError('Protocole trop grand. / Oversized protocol.')
    raw = source.read_bytes()
    protocol = json.loads(raw)
    validate_protocol(protocol, ROOT)
    output = local(args.output)
    if output.exists():
        raise ValueError('Sortie neuve requise. / New output required.')
    pins = dict(protocol['source_pins'])
    for name in ('src/gar/stellar_experiment.py', 'examples/stellar_experiment_demo.py'):
        pins[name] = hashlib.sha256((ROOT/name).read_bytes()).hexdigest()

    def verify():
        if source.read_bytes() != raw or any(hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != value for name, value in pins.items()):
            raise ValueError('Entrée ou source modifiée. / Input or source changed.')

    design_sha = None
    if args.cohort == 'reserved':
        if not args.design_report:
            raise ValueError('Rapport de conception requis. / Design report required.')
        design_path = local(args.design_report)
        if design_path.stat().st_size > 16*1024**2:
            raise ValueError('Rapport trop grand. / Oversized report.')
        data = design_path.read_bytes()
        design_sha = hashlib.sha256(data).hexdigest()
        design = json.loads(data)
        if (design.get('status') != 'complete' or design.get('cohort') != 'design'
                or design.get('source_pins') != pins or design.get('protocol_sha256') != hashlib.sha256(raw).hexdigest()):
            raise ValueError('Conception complète liée requise. / Bound complete design required.')
        lock = ROOT/'local/reg18-reserved-started.json'
        with lock.open('x', encoding='utf-8') as stream:
            json.dump(dict(protocol_sha256=hashlib.sha256(raw).hexdigest(), source_pins=pins,
                           design_sha256=design_sha, output=str(output.relative_to(ROOT))), stream, indent=2)
    output.mkdir(parents=True)
    report = dict(schema='gar-stellar-experiment-1', cohort=args.cohort, status='incomplete',
                  protocol_sha256=hashlib.sha256(raw).hexdigest(), source_pins=pins,
                  design_sha256=design_sha, real_images_used=False, natural_recovery_qualified=False,
                  sampling_seconds=.1, resource_guard_is_sampled_not_hard_allocation_cap=True, trials=[])
    save(output/'protocol.json', protocol)
    stopped = None
    for index, scene in enumerate(protocol['scenes']):
        for width in (2, 3):
            entry = dict(scene=scene['id'], width_reduced_pixels=width, status='not_attempted')
            report['trials'].append(entry)
            if stopped:
                entry['reason'] = stopped
                continue
            verify()
            preflight = dict(probe(os.getpid(), output), seconds=0)
            reason = guard_reason(preflight, protocol['future_resource_guard'])
            if reason:
                stopped = entry['reason'] = reason
                continue
            destination = output/f"{scene['id']}-width-{width}"
            destination.mkdir()
            start = time.monotonic()
            with (destination/'worker.log').open('wb') as log:
                worker = subprocess.Popen([sys.executable, '-B', str(Path(__file__).absolute()),
                    '--protocol', str(source), '--cohort', args.cohort, '--output', str(destination),
                    '--worker', '--scene', str(index), '--width', str(width)], cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
                samples, peak = 0, 0
                try:
                    while worker.poll() is None:
                        try:
                            current = dict(probe(worker.pid, output), seconds=time.monotonic()-start)
                        except OSError:
                            if worker.poll() is not None:
                                break
                            raise
                        samples += 1
                        peak = max(peak, current['resident_peak'])
                        reason = guard_reason(dict(current, resident=peak), protocol['future_resource_guard'])
                        if reason:
                            stopped = reason
                            worker.kill()
                            break
                        time.sleep(.1)
                except BaseException:
                    worker.kill()
                    worker.wait()
                    raise
                worker.wait()
            entry.update(seconds=time.monotonic()-start, peak_resident_bytes=peak, resource_samples=samples)
            if stopped or worker.returncode != 0:
                entry.update(status='stopped', reason=stopped or 'worker_error')
                stopped = entry['reason']
            else:
                entry.update(status='complete', result=json.loads((destination/'trial.json').read_bytes()))
            save(output/'progress.json', report)
    verify()
    if not stopped:
        for i in range(0, len(report['trials']), 2):
            if report['trials'][i]['result']['input_hashes'] != report['trials'][i+1]['result']['input_hashes']:
                raise ValueError('Pixels des profils différents. / Arm input pixels differ.')
        report['status'] = 'complete'
        report['identical_inputs_between_arms_verified'] = True
    save(output/'result.json', report)
    print(json.dumps(dict(cohort=args.cohort, status=report['status'], trials=len(report['trials']))))
    return 0 if report['status'] == 'complete' else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--protocol', required=True)
    parser.add_argument('--cohort', choices=['design', 'reserved'], required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--design-report')
    parser.add_argument('--worker', action='store_true', help=argparse.SUPPRESS)
    parser.add_argument('--scene', type=int, choices=range(4), help=argparse.SUPPRESS)
    parser.add_argument('--width', type=int, choices=[2, 3], help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker:
        source, output = local(args.protocol), local(args.output)
        protocol = json.loads(source.read_bytes())
        validate_protocol(protocol, ROOT)
        result = trial(protocol, args.scene, args.cohort, args.width,
                       lambda state: save(output/'progress.json', state))
        save(output/'trial.json', result)
        raise SystemExit(0)
    # FR : Pause de sécurité : le premier contrôle suivait le lanceur Windows.
    # EN: Safety pause: the first guard followed the Windows launcher. Preserve
    # its evidence; do not start another cohort until actual-worker monitoring
    # is implemented and checked. Internal workers are not a supported CLI.
    parser.error('Essais suspendus : garde mémoire à corriger. / Trials suspended: memory guard correction pending.')
