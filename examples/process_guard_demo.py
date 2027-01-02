# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Vérifier la garde sans images. EN: Check process monitoring without images."""
import argparse
import json
from pathlib import Path
import sys
import time

from gar.process_guard import LIMITS, ROOT, no_links, run_guarded


def simulate_limit(sample, state):
    """FR : Simuler 4 Gio après accord, sans les allouer.
    EN: Simulate a 4 GiB reading after task permission; allocate no such amount.
    The production limit stays fixed. The report labels evaluated values as
    simulated and retains the actual measured peak separately.
    """
    if state['task_permitted']:
        sample['resident'] = LIMITS['resident_bytes_strictly_below']
    return sample


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--fixture', choices=['allocate', 'fast', 'error', 'wait'], help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.fixture:
        if args.fixture == 'error':
            raise RuntimeError('Erreur fictive attendue. / Expected fixture error.')
        if args.fixture in ('allocate', 'fast'):
            memory = bytearray(64*1024**2)
            for offset in range(0, len(memory), 4096):
                memory[offset] = 1
            if args.fixture == 'allocate':
                time.sleep(.35)
        else:
            time.sleep(60)
        return 0
    output = args.output.absolute()
    if (output.exists() or '..' in output.parts or not output.is_relative_to(ROOT/'local')
            or not no_links(output)):
        parser.error('Sortie locale neuve requise. / New local output required.')
    output.mkdir(parents=True)
    results = {}
    for name, fixture, transform in [('allocation', 'allocate', None), ('error', 'error', None),
                                      ('simulated_limit', 'wait', simulate_limit)]:
        results[name] = run_guarded(Path(__file__).absolute(),
            ['--output', str(output), '--fixture', fixture], output/name, _sample_transform=transform)
    a, e, s = (results[name] for name in ('allocation', 'error', 'simulated_limit'))
    checks = dict(actual_worker_identified=all(r['identity_verified'] for r in results.values()),
        memory_growth_observed=a['peak_resident_bytes']-a['initial_resident_bytes'] >= 48*1024**2,
        normal_completion=a['status']=='complete' and a['completion_verified'],
        fixture_error_preserved=e['status']=='worker_error' and e.get('returncode')==1,
        limit_stops_job=s['reason']=='resident_limit' and s['cleanup_verified'],
        all_groups_empty=all(r['cleanup_verified'] for r in results.values()))
    report = dict(schema='gar-process-guard-demo-1', status='pass' if all(checks.values()) else 'fail',
                  checks=checks, results=results, allocated_bytes=64*1024**2,
                  original_memory_evidence_requalified=False, images_used=False, reserved_replayed=False)
    (output/'result.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(status=report['status'], checks=checks)))
    return 0 if report['status']=='pass' else 1


if __name__ == '__main__':
    sys.exit(main())
