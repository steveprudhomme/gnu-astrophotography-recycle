# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Contrôler les déclarations d'empreinte sans ouvrir de fichier.

L'appelant fournit des clés déjà confinées et normalisées. Une déclaration
ne prouve pas le contenu réel ; sa lecture et son empreinte sont séparées.

EN: Pure consistency ledger for confined, normalized copy identifiers.

The caller supplies canonical hashable identifiers and separately read digests.
Declaring an expected digest does not read or certify the file's actual content.
"""
import re


def normalized_hash(value):
    """FR : Exiger 64 chiffres hexadécimaux et rendre leur forme minuscule.

    EN: Require exactly 64 hexadecimal characters and return lowercase.
    This checks a SHA-256 declaration's format, not its truth or file origin.
    FR : Le format correct ne prouve ni le contenu du fichier, ni son origine.
    """
    if not isinstance(value,str) or re.fullmatch('[0-9a-fA-F]{64}',value) is None:
        raise ValueError('Empreinte SHA-256 déclarée incorrecte.')
    return value.lower()


class CopyHashDeclarations:
    """FR : Associer une clé de copie à une seule empreinte attendue.

    EN: Bind each caller-normalized copy key to one expected digest.
    Consistent repeated declarations are allowed; contradictions refuse even
    when another caller has already cached the file's actual hash.
    FR : Répéter la même valeur est permis ; une contradiction reste refusée.
    """
    def __init__(self):
        """FR : Créer le registre vide. EN: Start an empty declaration ledger."""
        self._expected={}

    def declare(self,key,expected):
        """FR : Valider la déclaration et refuser un conflit sur la même clé.

        EN: Validate a declaration and refuse conflicting values for one key.
        Keys must be stable and hashable; path confinement belongs to the caller.
        FR : La clé doit être stable ; son confinement reste celui de l'appelant.
        """
        value=normalized_hash(expected)
        try:
            previous=self._expected.get(key)
        except TypeError as exc:
            raise ValueError('Identifiant de copie normalisé et stable requis.') from exc
        if previous is not None and previous!=value:
            raise ValueError('Empreintes déclarées contradictoires pour une même copie.')
        self._expected[key]=value
        return value

    def verify(self,key,actual):
        """FR : Comparer à l'empreinte réellement lue et fournie par l'appelant.

        EN: Compare a declared key with the actual digest supplied by the caller.
        No file is opened here; unrendered media can remain only declared.
        FR : Aucun fichier n'est ouvert ici ; un média différé peut rester non vérifié.
        """
        if key not in self._expected:
            raise ValueError('Copie sans empreinte déclarée.')
        if normalized_hash(actual)!=self._expected[key]:
            raise ValueError('Empreinte de copie incorrecte avant le dessin.')

    def __len__(self):
        """FR : Compter les clés distinctes, pas les poses. EN: Count unique keys."""
        return len(self._expected)
