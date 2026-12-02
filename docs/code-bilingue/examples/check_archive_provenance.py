# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# COPIE DE LECTURE / READING COPY — original: examples/check_archive_provenance.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Les chemins relatifs et contrôles gardent le contexte du fichier original.
# EN: Relative paths and guards retain the original file context.
"""FR : Expliquer trois décisions de provenance, sans ouvrir les chemins inventés.
Un même nom relatif ne suffit pas à choisir une archive.
EN: Explain three provenance decisions without opening the invented paths.
A shared relative name is insufficient to choose an archive.
Run three invented identity decisions, without files or astronomy analysis.
"""
import json
from pathlib import Path
import sys

# FR : Cet import conserve le contexte de l’original ; la copie déplacée ne doit pas s’exécuter.
# EN: This import retains original context; the relocated copy must not run.
# Use this checkout's pure component, also when launched outside the repository.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_provenance import resolve_copy_source


def main():
    """FR : Comparer une origine complète, un ancien chemin et une table déclarée.
    Z: est seulement du texte fictif, pas un support à consulter.
    Les statuts attendus sont unavailable, refused puis matched.
    Un écart provoque RuntimeError ; le JSON expose la raison exacte.
    Un matched déclare une origine : il ne vérifie ni pixels ni empreinte.
    EN: Compare a complete origin, a legacy path and an explicit mapping.
    Z: is fictional text only, not a drive to access.
    Expected states are unavailable, refused, then matched.
    A difference raises RuntimeError; JSON exposes each exact reason.
    Matched declares provenance; it verifies neither pixels nor content hash.
    """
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
