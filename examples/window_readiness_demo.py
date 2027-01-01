# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Atelier de preuves JSON fictives déclarées, sans mesure d'image.
EN: Workshop of declared fictional JSON evidence without image measurements.
The saved metrics are test inputs, not outputs from a detector or a fit.
"""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.window_readiness import catalogue_evidence, assess_window, summarize_windows
from gar.workset import no_links


def fictional_window(label, group=1):
    """FR : Huit identités et sept modèles déclarés. EN: Eight identities and seven declared models."""
    ids = [f'{group*100+i:064x}:0' for i in range(8)]
    models = {ids[0]: dict(reference_frame_id=ids[0], units='native_pixels',
                          model_usable=True, reference_identity=True)}
    for fid in ids[1:]:
        models[fid] = dict(reference_frame_id=ids[0], units='native_pixels',
            model_usable=True, strict_criteria_passed=True,
            training_indices=list(range(20)), control_indices=list(range(20, 30)),
            metrics=dict(training=dict(matches=20), control=dict(matches=10,
                median_pixels=.5, p95_pixels=1., grid_cells_occupied=6, quadrants_occupied=4)))
    return dict(window_id=label, session_id='S-fictional-' + str(group), frame_ids=ids, frames_models=models)


def fictional_catalogue(concentrated=False):
    """FR : Quarante positions fictives, réparties ou concentrées.
    EN: Forty fictional positions, spread or concentrated. Brightness order
    is declared for this exercise; no image or source detector is involved.
    """
    rows = []
    for i in range(40):
        x = 150 + 330*(i % 3) + .1*i
        y = 150 + 330*((i // 3) % 3) + .07*i
        if concentrated:
            x, y = 100 + i, 110 + .1*i
        rows.append(dict(local_id=str(i), x_native=x, y_native=y))
    return dict(shape=[1000, 1000], profile='local_noise_v1', catalogue=rows)


def fixture():
    """FR : Trois contextes fictifs distincts. EN: Three distinct fictional contexts."""
    rich = fictional_window('W-rich', 1)
    concentrated = fictional_window('W-concentrated', 2)
    missing = fictional_window('W-incomplete', 3)
    for model in list(concentrated['frames_models'].values())[1:]:
        model['metrics']['control'].update(grid_cells_occupied=1, quadrants_occupied=1)
        model.update(model_usable=False, strict_criteria_passed=False)
    del missing['frames_models'][missing['frame_ids'][3]]
    return [rich, concentrated, missing]


def workshop():
    """FR : Évaluer les déclarations, sans produire de modèle.
    EN: Assess declarations without creating a model. Only saved evidence
    selects a preparatory window; catalogue density is never an admission.
    """
    windows = fixture()
    index = {}
    for w in windows:
        cat = catalogue_evidence(fictional_catalogue(w['window_id'] == 'W-concentrated'))
        for fid in w['frame_ids']:
            index[fid] = deepcopy(cat)
    result = summarize_windows([assess_window(w, 'fictional', index) for w in windows])
    result['input_kind'] = 'declared_fictional_json'
    return result, dict(windows=windows, catalogue_summaries=index)


def main():
    """FR : Sortie neuve sous local. EN: Fresh output under local."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output = args.output.absolute()
    if not output.is_relative_to(ROOT / 'local') or not no_links(output) or output.exists():
        parser.error('Sortie locale neuve requise. / New local output required.')
    result, inputs = workshop()
    output.mkdir(parents=True)
    for name, value in [('inputs.json', inputs), ('result.json', result)]:
        (output / name).write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', 'utf-8')
    print('Atelier JSON fictif terminé. / Fictional JSON workshop complete.')


if __name__ == '__main__':
    main()
