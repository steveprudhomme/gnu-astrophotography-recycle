# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# COPIE DE LECTURE / READING COPY — original: examples/check_short_passage_coverage.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Les chemins relatifs et contrôles gardent le contexte du fichier original.
# EN: Relative paths and guards retain the original file context.
"""FR : Décrire deux domaines temporels inventés ; aucune recherche de positions.
Les secondes sont déclarées et les indices commencent à zéro.
EN: Describe two invented time domains; this example does not search positions.
Seconds are declared and indices are zero-based.
"""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_time_coverage import temporal_seed_domain


def main():
    """FR : Comparer un passage trop court avec la frontière exacte de durée.
    Les trois premières poses seules contiennent des détections fictives.
    Sur 100 secondes, la paire doit couvrir au moins 50 secondes.
    Le premier cas ne propose aucune paire ; le second permet [0, 2].
    Cette admissibilité n'est ni une trajectoire calculée ni une sensibilité mesurée.
    EN: Compare a short passage with the exact duration boundary.
    Only the first three frames contain fictional detections.
    Across 100 seconds, a pair must span at least 50 seconds.
    The first case admits no pair; the second admits [0, 2].
    Admission is neither a calculated track nor measured detection sensitivity.
    """
    short=temporal_seed_domain([0,10,20,30,40,100],[1,1,1,0,0,0])
    boundary=temporal_seed_domain([0,25,50,60,80,100],[1,1,1,0,0,0])
    if short['admissible_seed_frame_pairs'] or boundary['admissible_seed_frame_pairs']!=[[0,2]]:
        raise RuntimeError('Domaine temporel inattendu.')
    print(json.dumps(dict(synthetic_only=True,positions_not_searched=True,
                         short_passage=short,boundary_passage=boundary),ensure_ascii=False,indent=2))
    return 0


if __name__=='__main__':raise SystemExit(main())
