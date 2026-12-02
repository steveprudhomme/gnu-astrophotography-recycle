# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# FR : Copie de lecture seule de examples/reproduce_series34.py ; ne pas importer ni exécuter.
# EN: Read-only reading copy of examples/reproduce_series34.py; do not import or execute.
# FR : Les originaux restent inchangés. EN: The original files remain unchanged.
"""FR : Refaire une étude guidée sur seize poses expressément sélectionnées.

Cette copie sert seulement à lire les explications. L'original exécutable est
examples/reproduce_series34.py. Les six phases gardent leurs entrées et leurs
limites : copies, références, images, mesures guidées, orbites, puis rapport.
Une correspondance classée reste une hypothèse ; l'horloge n'est pas qualifiée.
EN: Reproduce a guided study using sixteen explicitly selected frames. This
copy is for reading only; examples/reproduce_series34.py is the executable
original. The six phases retain their inputs and limits: copies, references,
images, guided measurements, orbits, then report. A ranked match remains a
hypothesis; the clock is not qualified."""
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from satellite_recipe.pipeline import prepare, references, images, measure, orbits
from satellite_recipe.report import report


def main():
    """FR : Choisir une phase et un sous-dossier dédié sous local/.

Les chemins explicites évitent un parcours récursif des archives. Le drapeau de
téléchargement autorise seulement les références prévues par la recette. Les
phases ultérieures utilisent le dossier préparé, sans relancer automatiquement
les phases précédentes. Un arrêt peut laisser des sorties partielles à examiner.
EN: Select one phase and a dedicated subfolder beneath local/. Explicit paths
avoid a recursive archive scan. The download flag permits only the recipe's
documented references. Later phases use the prepared folder without rerunning
prior phases automatically. A failure may leave partial outputs to inspect."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=['prepare', 'references', 'images', 'measure', 'orbits', 'report'])
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--fits', type=Path, help='Exact folder containing the sixteen files; no recursive scan.')
    parser.add_argument('--catalog', type=Path, help='Previously downloaded complete SatChecker JSON cache.')
    parser.add_argument('--geoid', type=Path, help='Previously downloaded HT2_2010v70 grid.')
    parser.add_argument('--download-references', action='store_true', help='Permit the two documented reference downloads.')
    args = parser.parse_args()
    run = args.run.resolve()
    # FR : La résolution du chemin précède le contrôle du dossier de sortie.
    # EN: Resolve the path before checking the dedicated output location.
    if ROOT / 'local' not in run.parents or run == ROOT / 'local':
        parser.error('--run must be a dedicated subfolder of this checkout local/.')
    try:
        if args.phase == 'prepare':
            result = prepare(run, args.fits)
        elif args.phase == 'references':
            result = references(run, args.catalog, args.geoid, args.download_references)
        else:
            result = dict(images=images, measure=measure, orbits=orbits, report=report)[args.phase](run)
    # FR : Le code 2 signale un arrêt maîtrisé, pas un résultat astronomique.
    # EN: Exit code 2 signals a handled failure, not an astronomical result.
    except (ValueError, OSError, RuntimeError) as error:
        print(f'Arrêt : {error}', file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
