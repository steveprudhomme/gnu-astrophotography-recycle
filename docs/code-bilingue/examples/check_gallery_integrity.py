# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# COPIE DE LECTURE / READING COPY — original: examples/check_gallery_integrity.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Les chemins relatifs et contrôles gardent le contexte du fichier original.
# EN: Relative paths and guards retain the original file context.
"""FR : Illustrer des déclarations d'empreintes avec des chaînes inventées.
Aucun fichier de photo n'est ouvert. Une déclaration n'est pas une lecture.
EN: Illustrate hash declarations using invented strings.
No observation file is opened. A declaration is not a content read.
Invented copy declarations only, no filesystem/image operations.
"""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_gallery_integrity import CopyHashDeclarations


def main():
    """FR : Vérifier répétition cohérente, conflit et copie différée, puis afficher le JSON.
    Les hexadécimaux majuscules décrivent ici la même empreinte normalisée.
    Une déclaration contradictoire doit lever ValueError ; sinon l'exercice échoue.
    Le code zéro indique ces attentes fictives, pas l'intégrité de photos réelles.
    EN: Check consistent repeats, conflict and deferred copy, then print JSON.
    Uppercase hexadecimal describes the same normalized hash here.
    A conflicting declaration must raise ValueError or the exercise fails.
    Exit zero indicates these fictional expectations, not real-photo integrity.
    """
    ledger=CopyHashDeclarations();ledger.declare('copie-fictive','a'*64)
    ledger.verify('copie-fictive','a'*64)
    ledger.declare('copie-fictive','A'*64)
    conflict=False
    try:ledger.declare('copie-fictive','b'*64)
    except ValueError:conflict=True
    if not conflict:raise RuntimeError('La déclaration contradictoire doit être refusée.')
    # FR : Sans verify, le contenu de cette autre copie reste non vérifié.
    # EN: Without verify, this other copy’s content remains unverified.
    deferred=CopyHashDeclarations();deferred.declare('autre-copie-fictive','c'*64)
    print(json.dumps(dict(synthetic_only=True,observation_files_opened=False,
                         repeated_consistent_copy='accepted',conflicting_declaration='refused',
                         deferred_copy_content='not_verified',distinct_copy_declarations=len(ledger)),
                     ensure_ascii=False,indent=2))
    return 0


if __name__=='__main__':raise SystemExit(main())
