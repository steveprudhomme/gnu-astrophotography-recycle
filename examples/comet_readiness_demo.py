# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Deux dossiers entièrement fictifs, sans image.
EN: Two entirely fictional evidence sets, without images or fitted results.
"""
import json
from copy import deepcopy
from gar.comet_readiness import assess


def fixture():
    """FR : Métriques déclarées pour un exercice, jamais mesurées.
    EN: Declared exercise metrics, never measured values.
    """
    ids=[f'fiction-{i}' for i in range(8)]
    models={ids[0]:dict(reference_frame_id=ids[0],reference_identity=True,model_usable=True,units='native_pixels')}
    for fid in ids[1:]:
        models[fid]=dict(reference_frame_id=ids[0],units='native_pixels',model_usable=True,
            strict_criteria_passed=True,training_indices=list(range(20)),control_indices=list(range(20,30)),
            metrics=dict(training=dict(matches=20),control=dict(matches=10,median_pixels=.5,p95_pixels=1.,
                grid_cells_occupied=6,quadrants_occupied=4)))
    return ids,models


if __name__=='__main__':
    ids,models=fixture()
    ready=assess(ids,models)
    blocked=deepcopy(models)
    blocked[ids[1]]['metrics']['control'].update(matches=0,median_pixels=None,p95_pixels=None)
    print(json.dumps(dict(synthetic_only=True,ready=ready,blocked=assess(ids,blocked)),indent=2))
