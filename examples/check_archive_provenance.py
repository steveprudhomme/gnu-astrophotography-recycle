# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""Run three invented identity decisions, without files or astronomy analysis."""
import json
from pathlib import Path
import sys

# Use this checkout's pure component, also when launched outside the repository.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_provenance import resolve_copy_source


def main():
    path = 'champ/pose.fit'
    a, b = 'Z:/archive-A/'+path, 'Z:/archive-B/'+path
    cases = [
        ('autre_archive_refusee', dict(path=path, source_identifier=a), [b], None,
         'unavailable', 'complete_source_unavailable'),
        ('ancien_chemin_non_devine', dict(path=path), [a,b], None,
         'refused', 'source_mapping_required'),
        ('correspondance_declaree', dict(path=path), [a,b], {path:a},
         'matched', 'declared_source_matched'),
    ]
    results = []
    for name, row, sources, mapping, status, reason in cases:
        decision = resolve_copy_source(row, sources, mapping)
        if decision['status'] != status or decision['reason'] != reason:
            raise RuntimeError('Résultat inattendu pour '+name)
        results.append(dict(case=name, **decision))
    print(json.dumps(dict(synthetic_only=True, observation_files_opened=False,
                          astronomy_analysis=False, decisions=results),ensure_ascii=False,indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
