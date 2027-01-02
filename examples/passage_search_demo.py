# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Démonstration entièrement fictive, avec mobile connu.
EN: Entirely synthetic demonstration with a known moving point. Generation
truth never enters registration or search and is saved after their outcomes.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))
from gar.workset import no_links


def load(name, path):
    """FR : Charger un exemple conservé. EN: Load a retained example."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner = load('passage_runner', Path(__file__).with_name('run_passage_search.py'))
stellar_demo = load('passage_stellar_demo', Path(__file__).with_name('registration_replay_demo.py'))


def render():
    """FR : Ajouter un point gaussien aux seuls fonds fictifs.
    EN: Add one Gaussian point to synthetic backgrounds only. The prescribed
    motion is two native x pixels and one y pixel every eleven declared seconds.
    A deterministic clear starting position avoids blending in this software
    check; it is not an estimate of sensitivity in real crowded images.
    """
    images, transforms = stellar_demo.render()
    candidates = [np.array([x, y], dtype=float) for x in range(80, 410, 30) for y in range(80, 410, 30)]

    def native(origin, i):
        r = np.asarray(transforms[i]['source_to_reference_rotation'])
        t = np.asarray(transforms[i]['source_to_reference_translation'])
        return (origin+np.array([2., 1.])*i-t)@r

    def clearance(origin):
        return min(float(np.linalg.norm(np.asarray(t['source_centres'])-native(origin, i), axis=1).min())
                   for i, t in enumerate(transforms))

    origin = max(candidates, key=clearance)
    truth = []
    for i, image in enumerate(images):
        x, y = native(origin, i)
        xi, yi = int(x), int(y)
        yy, xx = np.mgrid[yi-9:yi+11, xi-9:xi+11]
        image[yi-9:yi+11, xi-9:xi+11] += np.rint(18000*np.exp(-((xx-x)**2+(yy-y)**2)/(2*1.9**2))).astype(np.uint16)
        truth.append(dict(epoch=i, native_position=[float(x), float(y)],
                          common_native_position=(origin+np.array([2., 1.])*i).tolist()))
    return images, transforms, truth


def fixture(base, pins):
    """FR : Construire REG-09/10 fictifs puis sceller REG-11.
    EN: Build synthetic REG-09/10 inputs, then seal REG-11. Cached comparison
    models remain declared fictional records. Actual fitted models feed search.
    """
    base = Path(base)
    images, transforms, truth = render()
    original = stellar_demo.render
    stellar_demo.render = lambda: (images, transforms)
    try:
        reg10, _ = stellar_demo.fixture(base/'registration', {n:pins[n] for n in stellar_demo.runner.SOURCES})
    finally:
        stellar_demo.render = original
    reg10_output = base/'registration/run'
    stellar_demo.runner.run(reg10, runner.io.digest(reg10), reg10_output)
    reg10_plan = json.loads(reg10.read_text('utf-8'))
    plan = dict(schema='gar-reg11-input-1', mission='REG-11-bounded-passage-search',
        source_pins=pins, profile_parameters=runner.PROFILES, streak_parameters=runner.STREAK_PARAMETERS,
        processing_parameters=runner.PROCESSING_PARAMETERS, execution_limits=runner.LIMITS)
    for kind, path in [('registration_result', reg10_output/'result.json'),
                       ('registration_replay', reg10_output/'replay.json'),
                       ('registration_manifest', reg10), ('contract', Path(reg10_plan['contract_path']))]:
        plan[kind+'_path'] = str(path)
        plan[kind+'_sha256'] = runner.io.digest(path)
    manifest = base/'sealed-search.json'
    runner.save(manifest, plan)
    return manifest, truth


def main():
    """FR : Sauver la vérité après la recherche, jamais comme entrée.
    EN: Save truth after search, never as input. Exit zero means all requested
    searches completed, not that a real object was recovered or identified.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    base = args.output.absolute()
    if not base.is_relative_to(ROOT/'local') or not no_links(base) or base.exists():
        parser.error('Sortie locale neuve requise. / New local output required.')
    pins = {n:runner.io.digest(ROOT/n) for n in runner.SOURCES}
    manifest, truth = fixture(base, pins)
    result = runner.run(manifest, runner.io.digest(manifest), base/'search')
    runner.save(base/'truth.json', truth)
    print('Fictif / Synthetic:', result['search']['status'], result['search']['proposal_count'])
    raise SystemExit(0 if result['copies_unchanged'] and result['search_complete'] else 2)


if __name__ == '__main__':
    main()
