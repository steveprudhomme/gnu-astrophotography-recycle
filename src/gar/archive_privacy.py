# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Choisir une racine privée à partir d'une liste explicite d'autorisations.

Une racine est le dossier qui contient les entrées et sorties d'un essai.
Les racines supplémentaires viennent du registre local, jamais d'un rapport
astronomique. Ce contrôle ne crée aucun dossier et ne règle pas ses droits.

EN: Select a private workspace root through an explicit allowlist.
Extra roots come from the local registry, never from an astronomy report.
This check neither creates a directory nor sets filesystem access permissions.
"""
import json
from pathlib import Path
from .workset import no_links


def private_root(requested, default):
    """FR : Accepter local/ et ses descendants, ou une racine inscrite exactement.

    Une racine supplémentaire ne donne pas accès à tous ses dossiers voisins.
    Le rejet des liens demandés précède leur résolution. La confidentialité
    dépend aussi du stockage choisi et de ce qui sera publié ensuite.

    EN: Accept local/ descendants, or one exactly registered extra root.
    Reject links in the requested path before resolving it. Acceptance is a
    path policy, not proof of private storage or permission to publish data.
    """
    default = Path(default).resolve()
    proposed = Path(requested)
    if not no_links(proposed):
        raise ValueError('Racine privée sans lien ou jonction requise.')
    proposed = proposed.resolve()
    # FR : Les produits ordinaires restent sous la racine locale connue.
    # EN: Ordinary products remain under the known local workspace root.
    if proposed == default or default in proposed.parents:
        return proposed
    registry = default/'private-workspaces.json'
    if not registry.is_file() or not no_links(registry):
        raise ValueError('Racine privée supplémentaire non autorisée dans local/private-workspaces.json.')
    # FR : Vérifier la forme complète avant d'accepter une seule entrée.
    # EN: Validate the whole structure before accepting any individual entry.
    document = json.loads(registry.read_text(encoding='utf-8-sig'))
    if not isinstance(document, dict):
        raise ValueError('Le registre privé doit être un objet JSON.')
    roots = document.get('private_workspace_roots', [])
    if (not isinstance(roots, list) or any(not isinstance(p, str) or not p.strip() or '\0' in p for p in roots)):
        raise ValueError('Le registre privé doit contenir une liste de chemins non vides.')
    # FR : Garder la résolution relative existante ; aucun registre n'est réécrit.
    # EN: Preserve existing relative-path resolution; never rewrite the registry.
    approved = [Path(p).resolve() for p in roots]
    # FR : Hors local/, exiger le nom exact ; refuser la racine d'un disque
    # ou un parent englobant local/, qui autoriserait une zone trop vaste.
    # EN: Outside local/, require an exact entry; reject a drive root or an
    # ancestor of local/, which would authorize an unnecessarily broad area.
    if proposed not in approved or proposed.parent == proposed or proposed in default.parents:
        raise ValueError('Choisir local/ ou une racine privée dédiée explicitement autorisée.')
    return proposed
