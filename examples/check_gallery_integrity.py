# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""Invented copy declarations only, no filesystem/image operations."""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_gallery_integrity import CopyHashDeclarations


def main():
    ledger=CopyHashDeclarations();ledger.declare('copie-fictive','a'*64)
    ledger.verify('copie-fictive','a'*64)
    ledger.declare('copie-fictive','A'*64)
    conflict=False
    try:ledger.declare('copie-fictive','b'*64)
    except ValueError:conflict=True
    if not conflict:raise RuntimeError('La déclaration contradictoire doit être refusée.')
    deferred=CopyHashDeclarations();deferred.declare('autre-copie-fictive','c'*64)
    print(json.dumps(dict(synthetic_only=True,observation_files_opened=False,
                         repeated_consistent_copy='accepted',conflicting_declaration='refused',
                         deferred_copy_content='not_verified',distinct_copy_declarations=len(ledger)),
                     ensure_ascii=False,indent=2))
    return 0


if __name__=='__main__':raise SystemExit(main())
