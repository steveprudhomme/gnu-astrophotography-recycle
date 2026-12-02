# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: module entry point.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
"""FR : Entrée de ``python -m gar`` ; transmettre le code de sortie de la CLI.

EN: Entry point for ``python -m gar``; propagate the CLI exit status.
Importing this entry module invokes the command parser; import gar.cli instead
when calling main explicitly from another Python program or a test.
FR : Importer ce module lance le parseur ; utiliser gar.cli pour appeler main.
"""
from .cli import main

raise SystemExit(main())
