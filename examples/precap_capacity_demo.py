# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Atelier fictif avant plafond. EN: Fictional before-cap workshop."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.catalogue_pairing_all import geometric_pairs_all
from gar.triangle_budget_trace import trace_pair
from gar.vote_feasibility import matching_certificate
from gar.precap_capacity import replay_pair
from gar.workset import no_links


def fixtures():
    """FR : Géométries nouvelles, positions en pixels natifs.
    EN: New geometries, positions in native pixels. The reflected scalene
    triangle has opposite orientation and must contribute no compatible edge.
    """
    rng = np.random.default_rng(20270108)
    points = rng.uniform(100, 900, (35, 2))
    small = np.array([[100., 100.], [157., 103.], [113., 191.]])
    return [('translated', points, points + [11., -7.]),
            ('reflected', small, small * [-1., 1.] + [300., 0.])]


def workshop():
    """FR : Aucun fit, même pour préparer le témoin.
    EN: No fit, even to prepare the baseline. Known identities are not passed
    to the diagnostic. Historical helper results are compared before truth.
    """
    cases, inputs = [], []
    for label, source, reference in fixtures():
        saved = geometric_pairs_all(source, reference)
        trace = trace_pair(source, reference, saved)
        positive = matching_certificate(np.asarray(saved['votes']) > 0)
        diagnosis = replay_pair(source, reference, saved, trace, positive)
        cases.append(dict(label=label, diagnosis=diagnosis))
        inputs.append(dict(label=label, source=source.tolist(), reference=reference.tolist(),
                           saved=saved, trace=trace, positive_certificate=positive))
    return dict(schema='gar-precap-capacity-demo-1', input_kind='fictional', cases=cases), inputs


def main():
    """FR : Écrire dans une sortie locale neuve. EN: Write to a new local output."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if not no_links(args.output):
        parser.error('Lien refusé. / Link refused.')
    output = args.output.resolve()
    if output.exists() or not output.is_relative_to(ROOT / 'local'):
        parser.error('Nouveau dossier local requis. / New local directory required.')
    result, inputs = workshop()
    output.mkdir(parents=True)
    for name, value in [('inputs.json', inputs), ('result.json', result)]:
        (output / name).write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', 'utf-8')
    # FR : Réponse connue séparée, après le diagnostic.
    # EN: Separate known answer, written after the diagnostic.
    truth = dict(translated_identity_edges=[[i, i] for i in range(35)],
                 reflected_compatible_edges=0, physical_validation=False)
    (output / 'truth.json').write_text(json.dumps(truth, indent=2) + '\n', 'utf-8')
    print('Atelier fictif terminé. / Fictional workshop complete.')


if __name__ == '__main__':
    main()
