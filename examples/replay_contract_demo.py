# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Huit FITS entièrement fictifs, puis vérification sans décodage.
EN: Eight fully fictional FITS files, then verification without decoding.
Toy pixel arrays and saved model metrics are declared fixtures, not celestial
observations or the results of a detector or fitted transform.
"""
import argparse
from datetime import datetime, timedelta
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
from astropy.io import fits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.replay_contract import resolve_copies
from gar.workset import no_links

spec = importlib.util.spec_from_file_location('local_replay_runner', Path(__file__).with_name('prepare_local_replay.py'))
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def fixture(base, pins):
    """FR : Fabriquer les seules entrées fictives dans une sortie neuve.
    EN: Create only fictional inputs in a fresh output. Cache headers from
    generated HDUs; do not open an observation or fit a model.
    """
    base = Path(base)
    inputs = base / 'inputs'
    (inputs / 'copies').mkdir(parents=True)
    (inputs / 'windows').mkdir()
    entries, ids = [], []
    start = datetime(2040, 1, 2)
    for index in range(8):
        image = fits.PrimaryHDU(np.full((16, 16), index + 100, dtype=np.uint16))
        image.header.update(OBJECT='Fictional field', INSTRUME='Fictional instrument',
            FILTER='IR-CUT', EXPTIME=10., GAIN=80, BAYERPAT='RGGB', EQMODE=True,
            TIMESYS='UTC', GARSYNTH=True)
        image.header['DATE-OBS'] = (start + timedelta(seconds=11*index)).isoformat(timespec='microseconds')
        path = inputs / 'copies' / f'{index:02d}.fit'
        image.writeto(path)
        sha = runner.digest(path)
        ids.append(sha + ':0')
        entries.append(dict(source=f'X:/USB/original-{index:02d}.fit',
            local_copy='copies/' + path.name, sha256_before=sha, sha256_copy=sha, sha256_after=sha,
            hdus=[dict(hdu_index=0, type='PrimaryHDU', cards=[dict(keyword=c.keyword, value=c.value)
                for c in image.header.cards])]))

    def save(name, value):
        p = inputs / name
        p.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', 'utf-8')
        return p

    wp = save('workset.json', dict(workset_schema_version='1.0', success=True, files=entries))
    ap = save('aliases.json', dict(workset_schema_version='1.0', success=True, files=entries[:2]))
    selection = dict(context='fictional', window_id='W-fictional', session_id='S-fictional',
        frame_ids=ids, reference_frame_id=ids[0], next_contract_required=True,
        copy_and_metadata_recheck_required=True)
    models = {ids[0]: dict(reference_frame_id=ids[0], model_usable=True,
        reference_identity=True, units='native_pixels')}
    for fid in ids[1:]:
        models[fid] = dict(reference_frame_id=ids[0], model_usable=True,
            strict_criteria_passed=True, units='native_pixels',
            training_indices=list(range(20)), control_indices=list(range(20, 30)),
            metrics=dict(training=dict(matches=20), control=dict(matches=10,
                median_pixels=.5, p95_pixels=1., grid_cells_occupied=6, quadrants_occupied=4)))
    window = save('windows/W-fictional.json', dict(window_id=selection['window_id'],
        session_id=selection['session_id'], frame_ids=ids, frames_models=models))
    checkpoint = save('checkpoint.json', dict(survey_version='1.0', completed_windows={
        selection['window_id']: dict(path='windows/W-fictional.json', sha256=runner.digest(window))}))
    old_pins = {k: pins[k] for k in runner.OLD_SOURCES}
    previous = save('readiness-manifest.json', dict(schema='gar-reg08-input-1', source_pins=old_pins,
        contexts=[dict(context='fictional', checkpoint_path=str(checkpoint), checkpoint_sha256=runner.digest(checkpoint),
            windows=[dict(window_id=selection['window_id'], path=str(window), sha256=runner.digest(window))])]))
    readiness = save('readiness.json', dict(schema='gar-window-readiness-1', status='preparatory_selection',
        proposed_selection=selection, manifest_sha256=runner.digest(previous), source_pins=old_pins,
        fit_performed=False, observations_requalified=False, COM01_executed=False))
    worksets = [dict(path=str(p), sha256=runner.digest(p)) for p in (wp, ap)]
    resolved = resolve_copies(selection, [dict(path=str(p), document=json.loads(p.read_text('utf-8'))) for p in (wp, ap)])
    fields = ('frame_id', 'path', 'sha256', 'hdu', 'workset_path', 'workset_file_index')
    plan = dict(schema='gar-reg09-input-1', input_kind='synthetic_fixture', selection=selection,
        source_pins=pins, worksets=worksets, frames=[{k: f[k] for k in fields} for f in resolved])
    for kind, path in [('readiness', readiness), ('readiness_manifest', previous), ('checkpoint', checkpoint), ('window', window)]:
        plan[kind + '_path'] = str(path)
        plan[kind + '_sha256'] = runner.digest(path)
    return save('sealed-inputs.json', plan)


def main():
    """FR : Générer le jouet, puis exercer le vrai vérificateur.
    EN: Generate the toy, then exercise the actual verifier. Pixel creation
    belongs only to fixture generation; verification never decodes them.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    base = args.output.absolute()
    if not base.is_relative_to(ROOT / 'local') or not no_links(base) or base.exists():
        parser.error('Sortie locale neuve requise. / New local output required.')
    pins = {n: runner.digest(ROOT / n) for n in runner.SOURCES}
    manifest = fixture(base, pins)
    result = runner.run(manifest, runner.digest(manifest), base / 'prepared')
    print('Contrat fictif : / Fictional contract:', result['status'])
    raise SystemExit(0 if result['status'] == 'ready_for_future_replay' else 2)


if __name__ == '__main__':
    main()
