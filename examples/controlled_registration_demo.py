# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Atelier fictif de recalage contrôlé. EN: Fictional controlled-registration workshop."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from gar.controlled_registration import fit_controlled


def fixture():
    """FR : Étoiles fictives réparties, sans symétrie exacte. EN: Spread fictional stars, no exact symmetry."""
    rng = np.random.default_rng(20261230)
    training = rng.uniform(70, 930, (24, 2))
    control = np.array([[100,100],[500,100],[900,100],[100,500],[500,500],
                        [900,500],[100,900],[500,900],[900,900],[250,750]], dtype=float)
    angle = .023
    r = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    def rows(points, prefix):
        target = points @ r.T + [12, 9]
        return [dict(source_id=f'{prefix}s{i}', reference_id=f'{prefix}r{i}',
                     source=p.tolist(), reference=q.tolist()) for i,(p,q) in enumerate(zip(points,target))]
    return rows(training,'t'), rows(control,'c'), r


def main():
    """FR : Écrire dans un nouveau dossier local. EN: Write into a new local directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    local = Path(__file__).resolve().parents[1] / 'local'
    if not output.is_relative_to(local.resolve()) or output.exists():
        parser.error('Nouveau dossier sous local/ requis. / New directory under local/ required.')
    for part in (args.output, *args.output.parents):
        if part.is_symlink() or part.is_junction():
            parser.error('Lien refusé. / Link refused.')
    training, control, _ = fixture()
    bad = deepcopy(control)
    for row in bad:
        row['reference'][0] += 2
    report = dict(input_kind='synthetic', accepted=fit_controlled(training,control,[1000,1000]),
                  perturbed_controls=fit_controlled(training,bad,[1000,1000]))
    output.mkdir(parents=True)
    (output/'result.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n', encoding='utf-8')
    print('Exemple fictif terminé. / Fictional example complete.')


if __name__ == '__main__':
    main()
