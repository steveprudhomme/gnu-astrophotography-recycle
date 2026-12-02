# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Décrire deux domaines inventés ; aucune recherche de positions.
EN: Describe two invented time domains; this example does not search positions.
"""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_time_coverage import temporal_seed_domain


def main():
    short=temporal_seed_domain([0,10,20,30,40,100],[1,1,1,0,0,0])
    boundary=temporal_seed_domain([0,25,50,60,80,100],[1,1,1,0,0,0])
    if short['admissible_seed_frame_pairs'] or boundary['admissible_seed_frame_pairs']!=[[0,2]]:
        raise RuntimeError('Domaine temporel inattendu.')
    print(json.dumps(dict(synthetic_only=True,positions_not_searched=True,
                         short_passage=short,boundary_passage=boundary),ensure_ascii=False,indent=2))
    return 0


if __name__=='__main__':raise SystemExit(main())
