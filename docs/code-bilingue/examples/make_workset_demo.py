# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# COPIE DE LECTURE / READING COPY — original: examples/make_workset_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte du fichier original au commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
# EN: Original file context at commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
"""FR : Préparer des entrées WCS fictives et une sélection explicite de trois fichiers.
Dans le programme original, l'import vise son générateur voisin make_wcs_demo.py.
La copie reste non exécutable pour cet exercice.
La sélection contient des chemins absolus locaux et leurs empreintes SHA-256.
Elle doit rester dans le dossier de travail ignoré, sans publication automatique.
EN: Prepare fictional WCS inputs and an explicit three-file selection.
In the original program, the import targets its neighbouring make_wcs_demo.py generator.
The copy must not be executed for this exercise.
Selection includes local absolute paths and their SHA-256 hashes.
Keep it in the ignored working directory; no automatic publication occurs.
Create fictional inputs and a private local selection for the workset command.
"""
import hashlib
import json
from pathlib import Path
import sys
from make_wcs_demo import make_demo


if __name__=='__main__':
    # FR : L’argument désigne un dossier neuf ; aucun contrôle sous local n’est fait ici.
    # EN: The argument names a new directory; no under-local check occurs here.
    root=Path(sys.argv[1]).resolve()
    root.mkdir(parents=True,exist_ok=False)
    make_demo(root/'inputs')
    files=[]
    # FR : Les trois noms sont fixés ; aucun parcours d’archive ni recherche par ressemblance.
    # EN: Three names are fixed; there is no archive traversal or similarity search.
    for name in ['frame-01.fit','frame-03.fit','frame-05.fit']:
        path=root/'inputs'/name
        files.append({'source':str(path),'expected_sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    # FR : Une empreinte décrit les octets, sans prouver une origine indépendante ou une qualité scientifique.
    # EN: A hash describes bytes, without proving independent provenance or scientific quality.
    (root/'selection.json').write_text(json.dumps({'selection_schema_version':'1.0','files':files},indent=2),encoding='utf-8')
