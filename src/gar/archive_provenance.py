# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Décider la provenance déclarée sans ouvrir le support source.

Les identifiants suivent la convention Windows du projet : casse ignorée et
deux séparateurs possibles. Ce sont des étiquettes, jamais des chemins à sonder.
Une correspondance déclarée ne prouve pas l'origine ; empreintes et provenance
de l'inventaire gardent leurs contrôles séparés.

EN: Pure source-identity decisions for the experimental archive survey.

Identifiers follow the project's Windows inventory convention: case-insensitive,
with either slash separator. They are labels, never paths to probe or open.
This internal component does not establish that a declared provenance is true;
copy hashes and inventory provenance still need their separate checks.
"""
from pathlib import PurePosixPath, PureWindowsPath
import json

POLICY = 'exact-or-explicit-v1'


def parse_source_map_json(text):
    """FR : Lire une table sans perdre de clés répétées.

    EN: Parse a map without silently discarding duplicate JSON keys.
    Both literal duplicates and Windows-normalized aliases must refuse.
    FR : Les clés répétées, littérales ou normalisées, doivent toutes être refusées.
    """
    def unique_object(pairs):
        """FR : Garder les paires avant perte de doublon. EN: Reject duplicate pairs."""
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('Clé répétée dans la table JSON de provenance.')
            result[key] = value
        return result
    value = json.loads(text, object_pairs_hook=unique_object)
    if not isinstance(value, dict):
        raise ValueError('La table JSON de provenance doit être un objet, jamais null.')
    return normalize_source_map(value)


def normalize_source(value):
    """FR : Normaliser une étiquette sans accéder au système de fichiers.

    EN: Normalize an identifier lexically, without filesystem access.
    Dots and parent traversals refuse rather than acquiring filesystem meaning.
    FR : Les segments . et .. sont refusés plutôt qu'interprétés comme chemins.
    """
    if not isinstance(value, str) or not value.strip() or '\0' in value:
        raise ValueError('Identifiant source non vide attendu.')
    result = value.replace('\\', '/').rstrip('/').casefold()
    if not result or any(part in ('.', '..') for part in result.split('/')):
        raise ValueError('Identifiant source sans segment . ou .. attendu.')
    return result


def normalize_source_map(source_map=None):
    """FR : Copier et trier la table ; refuser les clés normalisées répétées.

    EN: Return a fresh canonical declaration; normalized duplicate keys refuse.
    None denotes an omitted internal map; an explicit JSON null is rejected
    earlier by parse_source_map_json instead of becoming an empty declaration.
    FR : None signifie absence interne ; le JSON null explicite est refusé avant.
    """
    if source_map is None:
        return {}
    if not isinstance(source_map, dict):
        raise ValueError('La table de provenance doit être un objet chemin:identifiant.')
    result = {}
    for key, value in source_map.items():
        key = normalize_source(key)
        value = normalize_source(value)
        if key in result:
            raise ValueError('Chemin répété après normalisation dans la table de provenance.')
        result[key] = value
    return dict(sorted(result.items()))


class SourceResolver:
    """FR : Préparer une fois les identifiants disponibles, sans accès aux fichiers.

    EN: Build the declared-source index once for a batch, without file access.
    """

    def __init__(self, available_sources, source_map=None):
        """FR : Copier la table et indexer les étiquettes. EN: Cache the source labels."""
        self._mapping = normalize_source_map(source_map)
        self._available = {normalize_source(source) for source in available_sources}

    def resolve(self, record):
        """FR : Décider pour une ligne avec l'index figé. EN: Resolve one record."""
        return _resolve(record, self._available, self._mapping)


def resolve_copy_source(record, available_sources, source_map=None):
    """Choose exactly one declared source, never a matching path suffix.

    A source_identifier field is authoritative, including invalid/empty values.
    An absolute legacy path is authoritative too. Neither can be overridden.
    A legacy relative path needs an exact relative identifier or an explicit map.
    The return value contains no file content and is JSON serializable.

    FR : Un source_identifier présent est prioritaire, même vide ou invalide.
    Un ancien chemin absolu l'est aussi. Aucune table ne peut les remplacer.
    Un ancien chemin relatif demande une étiquette exacte ou une table explicite.
    La décision ne contient aucun octet de fichier et reste sérialisable en JSON.
    """
    return SourceResolver(available_sources, source_map).resolve(record)


def _resolve(record, available, mapping):
    """FR : Garder motif, origine choisie et méthode, y compris lors d'un refus.

    EN: Retain reason, chosen origin and match method for accepted and refused rows.
    A suffix match is never attempted; unavailable differs from ambiguous or
    incomplete declared provenance and must not become a zero-object result.
    FR : Aucun suffixe n'est essayé ; une copie indisponible n'est pas un ciel vide.
    """
    decision = dict(policy=POLICY, status='refused', reason='invalid_source_identifier',
                    source_identifier=None, match_kind=None)
    try:
        path = normalize_source(record['path'])
        declared = record['source_identifier'] if 'source_identifier' in record else path
        source = normalize_source(declared)
    except (ValueError, KeyError, TypeError):
        return decision
    complete = ('source_identifier' in record or PureWindowsPath(path).is_absolute()
                or PurePosixPath(path).is_absolute() or bool(PureWindowsPath(path).drive))
    if complete:
        kind = 'exact_identifier'
        if path in mapping and mapping[path] != source:
            return decision | dict(reason='source_mapping_conflicts_with_identifier',
                                   source_identifier=source)
        missing = 'complete_source_unavailable'
    elif path in mapping:
        source = mapping[path]
        kind, missing = 'explicit_legacy_mapping', 'mapped_source_unavailable'
    else:
        source = path
        kind, missing = 'exact_relative_identifier', 'source_mapping_required'
    if source not in available:
        return decision | dict(status='refused' if missing == 'source_mapping_required' else 'unavailable',
                               reason=missing, source_identifier=source, match_kind=kind)
    return decision | dict(status='matched', reason='declared_source_matched',
                           source_identifier=source, match_kind=kind)
