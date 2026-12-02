# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""Pure consistency ledger for already confined, normalized copy identifiers.

The caller supplies canonical hashable identifiers and separately read digests.
Declaring an expected digest does not read or certify the file's actual content.
"""
import re


def normalized_hash(value):
    if not isinstance(value,str) or re.fullmatch('[0-9a-fA-F]{64}',value) is None:
        raise ValueError('Empreinte SHA-256 déclarée incorrecte.')
    return value.lower()


class CopyHashDeclarations:
    def __init__(self):
        self._expected={}

    def declare(self,key,expected):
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
        if key not in self._expected:
            raise ValueError('Copie sans empreinte déclarée.')
        if normalized_hash(actual)!=self._expected[key]:
            raise ValueError('Empreinte de copie incorrecte avant le dessin.')

    def __len__(self):
        return len(self._expected)
