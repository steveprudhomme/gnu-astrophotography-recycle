# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Vraies fonctions historiques sur huit images entièrement synthétiques.
EN: Actual historical functions on eight entirely synthetic images. Known
transforms stay outside fitting; fictional cached metrics are declared inputs,
not historical observations or independently measured reference values.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
from astropy.io import fits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.replay_contract import assemble_contract
from gar.workset import no_links

spec = importlib.util.spec_from_file_location('registration_demo_runner', Path(__file__).with_name('run_registration_replay.py'))
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def render():
    """FR : Champ irrégulier, étoiles gaussiennes et bruit reproductible.
    EN: Irregular field, Gaussian stars and reproducible noise. Positions use
    native pixels; source-to-reference transforms are retained separately.
    """
    rng = np.random.default_rng(20270112)
    points = []
    while len(points) < 64:
        candidate = rng.uniform(40, 472, 2)
        if not points or min(np.linalg.norm(candidate-p) for p in points) > 26:
            points.append(candidate)
    points = np.asarray(points)
    flux = rng.uniform(6500, 15000, len(points))
    centre = np.array([256., 256.])
    images, truth = [], []
    for epoch in range(8):
        angle = .0015*epoch
        r = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        shift = np.array([.45*epoch, -.3*epoch])
        moved = (points-centre) @ r.T + centre + shift
        image = rng.normal(1100, 12, (512, 512))
        for (x, y), amplitude in zip(moved, flux):
            xi, yi = int(x), int(y)
            yy, xx = np.mgrid[yi-9:yi+11, xi-9:xi+11]
            image[yi-9:yi+11, xi-9:xi+11] += amplitude*np.exp(-((xx-x)**2+(yy-y)**2)/(2*1.9**2))
        images.append(np.rint(image).astype(np.uint16))
        truth.append(dict(epoch=epoch, source_to_reference_rotation=r.T.tolist(),
            source_to_reference_translation=(centre-r.T@centre-r.T@shift).tolist(),
            source_centres=moved.tolist(), reference_centres=points.tolist()))
    return images, truth


def fixture(base, pins):
    """FR : Préparer le contrat fictif avant le vrai rejeu des fonctions.
    EN: Prepare a fictional contract before actually replaying functions.
    Small saved-model records are declared comparators only, never fit inputs.
    """
    base = Path(base)
    inputs = base/'inputs'
    (inputs/'copies').mkdir(parents=True)
    images, truth = render()
    records = []
    for i, image in enumerate(images):
        hdu = fits.PrimaryHDU(image)
        hdu.header.update(OBJECT='Fictional stellar field', INSTRUME='Fictional source',
                          FILTER='IR-CUT', EXPTIME=10., GAIN=80, GARSYNTH=True)
        hdu.header['DATE-OBS'] = f'2040-01-02T00:{(11*i)//60:02d}:{(11*i)%60:02d}.000000'
        path = inputs/'copies'/f'{i:02d}.fit'
        hdu.writeto(path)
        sha, _ = runner.io.copy_digest(path)
        values, minimum_size, notes = runner.io.header_snapshot(path)
        records.append(dict(frame_id=sha+':0', path=str(path), sha256=sha,
            sha256_before=sha, sha256_after=sha, hdu=0, header_opened=True,
            header=values, minimum_fits_size=minimum_size, reasons=[], warnings=notes))
    ids = [r['frame_id'] for r in records]
    selection = dict(context='fictional', window_id='W-fictional-replay', session_id='S-fictional',
                     frame_ids=ids, reference_frame_id=ids[0])
    old_pins = {n: pins[n] for n in runner.io.SOURCES}

    def save(name, value):
        p = inputs/name
        p.write_text(json.dumps(value, indent=2, allow_nan=False)+'\n', 'utf-8')
        return p

    old_models = {ids[0]: dict(rotation_matrix=[[1., 0.], [0., 1.]], translation_pixels=[0., 0.],
        model_usable=True, reference_identity=True, units='native_pixels', reference_frame_id=ids[0])}
    for fid in ids[1:]:
        old_models[fid] = dict(reference_frame_id=ids[0], rotation_matrix=[[1., 0.], [0., 1.]],
            translation_pixels=[0., 0.], model_usable=True, strict_criteria_passed=True,
            metrics=dict(training=dict(matches=20), control=dict(matches=10, median_pixels=.5,
                p95_pixels=1., grid_cells_occupied=6, quadrants_occupied=4)))
    historical = save('historical.json', dict(window_id=selection['window_id'],
        session_id=selection['session_id'], frame_ids=ids, frames_models=old_models,
        input_kind='declared_fictional_comparison'))
    previous = save('preparation-manifest.json', dict(schema='gar-reg09-input-1', selection=selection,
        source_pins=old_pins, frames=[{k:r[k] for k in ('frame_id', 'path', 'sha256', 'hdu')} for r in records],
        window_path=str(historical), window_sha256=runner.io.digest(historical)))
    prepared, contract = assemble_contract(selection, records, old_pins)
    if contract is None:
        raise ValueError('Préparation fictive refusée. / Fictional preparation refused.')
    contract.update(preparation_manifest_sha256=runner.io.digest(previous), input_kind='synthetic_fixture')
    cp = save('contract.json', contract)
    prepared.update(source_pins=old_pins, manifest_sha256=runner.io.digest(previous),
                    contract_sha256=runner.io.digest(cp), input_kind='synthetic_fixture')
    pp = save('preparation.json', prepared)
    plan = dict(schema='gar-reg10-input-1', mission='REG-10-registration-only', source_pins=pins)
    for kind, p in [('contract', cp), ('preparation', pp), ('preparation_manifest', previous), ('historical', historical)]:
        plan[kind+'_path'] = str(p)
        plan[kind+'_sha256'] = runner.io.digest(p)
    return save('sealed-execution.json', plan), truth


def main():
    """FR : Sauver la réponse connue après le résultat figé.
    EN: Save the known answer after the frozen result. This is a synthetic
    software check, not independent astronomical validation or mobile recovery.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    base = args.output.absolute()
    if not base.is_relative_to(ROOT/'local') or not no_links(base) or base.exists():
        parser.error('Sortie locale neuve requise. / New local output required.')
    pins = {n: runner.io.digest(ROOT/n) for n in runner.SOURCES}
    manifest, truth = fixture(base, pins)
    result = runner.run(manifest, runner.io.digest(manifest), base/'run')
    (base/'truth.json').write_text(json.dumps(truth, indent=2)+'\n', 'utf-8')
    print('Rejeu fictif : / Fictional replay:', result['replay']['status'], result['registration_passed'])
    raise SystemExit(0 if result['eligible_for_next_step'] else 2)


if __name__ == '__main__':
    main()
