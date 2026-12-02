# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""Invented identities only; the resolver must never touch any filesystem."""
from copy import deepcopy
import json
from pathlib import Path
import socket
import subprocess
import sys
import pytest

from gar.archive_provenance import SourceResolver, normalize_source_map, resolve_copy_source


@pytest.mark.parametrize('text', ['{"x":"a","x":"a"}', '{"A/B":"x","a\\\\b":"x"}', '[]', 'null'])
def test_json_source_map_rejects_literal_and_normalized_duplicates(text):
    from gar.archive_provenance import parse_source_map_json
    with pytest.raises(ValueError):
        parse_source_map_json(text)


def test_json_source_map_returns_canonical_mapping():
    from gar.archive_provenance import parse_source_map_json
    assert parse_source_map_json('{"Old/A.fit":"Z:/Source/A.fit"}') == {'old/a.fit': 'z:/source/a.fit'}
A = 'Z:/archive-A/champ/pose.fit'
B = 'Z:/archive-B/champ/pose.fit'
REL = 'champ/pose.fit'


@pytest.mark.parametrize('historical', [None, 'a'*64])
def test_different_complete_source_never_falls_back_even_with_identical_hash(historical):
    row = dict(path=REL, source_identifier=A, historical_sha256=historical)
    # Even an identical content digest cannot authorize a different source label.
    available = {B: dict(sha256='a'*64)}
    decision = resolve_copy_source(row, available)
    assert decision['status'] == 'unavailable'
    assert decision['reason'] == 'complete_source_unavailable'
    assert decision['source_identifier'] != B.casefold()


def test_windows_separator_case_and_trailing_separator_convention():
    row = dict(path=REL, source_identifier='z:\\ARCHIVE-a\\champ\\pose.fit')
    assert resolve_copy_source(row, [A+'/'])['status'] == 'matched'


def test_complete_source_remains_exact_with_two_available_archives():
    decision = resolve_copy_source(dict(path=REL, source_identifier=A), [A, B])
    assert decision['source_identifier'] == A.casefold()
    assert decision['match_kind'] == 'exact_identifier'


def test_absolute_legacy_path_is_also_authoritative():
    assert resolve_copy_source(dict(path=A), [B])['status'] == 'unavailable'


@pytest.mark.parametrize('available', [[B], [A, B], []])
def test_legacy_suffix_is_never_guessed(available):
    decision = resolve_copy_source(dict(path=REL), available)
    assert decision['reason'] == 'source_mapping_required'
    assert decision['status'] == 'refused'


def test_exact_relative_source_needs_no_guess():
    decision = resolve_copy_source(dict(path=REL), [REL, B])
    assert decision['status'] == 'matched'
    assert decision['source_identifier'] == REL


def test_explicit_legacy_mapping_selects_one_of_two_origins():
    row, mapping = dict(path=REL), {REL: A}
    before = deepcopy((row, mapping))
    decision = resolve_copy_source(row, [A, B], mapping)
    assert decision['status'] == 'matched'
    assert decision['match_kind'] == 'explicit_legacy_mapping'
    assert decision['source_identifier'] == A.casefold()
    assert (row, mapping) == before
    assert json.loads(json.dumps(decision)) == decision


def test_mapping_cannot_replace_known_identifier_even_if_replacement_available():
    decision = resolve_copy_source(dict(path=REL, source_identifier=A), [B], {REL:B})
    assert decision['status'] == 'refused'
    assert decision['reason'] == 'source_mapping_conflicts_with_identifier'


def test_redundant_consistent_mapping_is_accepted():
    assert resolve_copy_source(dict(path=REL, source_identifier=A), [A], {REL:A})['status'] == 'matched'


def test_missing_mapped_source_is_explicitly_unavailable():
    result = resolve_copy_source(dict(path=REL), [B], {REL:A})
    assert result['reason'] == 'mapped_source_unavailable'
    assert result['status'] == 'unavailable'


@pytest.mark.parametrize('identifier', [None, '', 12, '../pose.fit', 'bad\0name'])
def test_bad_declared_identifier_is_not_replaced_by_relative_path(identifier):
    assert resolve_copy_source(dict(path=REL, source_identifier=identifier), [REL])['status'] == 'refused'


@pytest.mark.parametrize('mapping', [[], 'guess', {REL:None}, {'':A}, {REL:A, 'CHAMP\\POSE.FIT':B}])
def test_malformed_or_ambiguous_mapping_is_rejected(mapping):
    with pytest.raises(ValueError):
        normalize_source_map(mapping)


def test_complete_provenance_unavailable_does_not_probe_source_or_network(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail('Source resolver must not read files or make network calls.')
    for method in ['open', 'exists', 'is_file', 'resolve', 'stat']:
        monkeypatch.setattr(Path, method, forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    assert resolve_copy_source(dict(path=REL, source_identifier=A), [B])['status'] == 'unavailable'


def test_repeated_decisions_reuse_a_single_pass_source_iterator_and_frozen_map():
    mapping={REL:A}
    sources=(source for source in [A,B])
    resolver=SourceResolver(sources,mapping)
    mapping[REL]=B
    for _ in range(50):
        decision=resolver.resolve(dict(path=REL))
        assert decision['status']=='matched'
        assert decision['source_identifier']==A.casefold()
    assert list(sources)==[]


def test_published_example_runs_isolated_without_installation_or_observations(tmp_path):
    example=Path(__file__).resolve().parents[1]/'examples/check_archive_provenance.py'
    execution=subprocess.run([sys.executable,'-I',str(example)],cwd=tmp_path,
                             capture_output=True,text=True,check=True)
    result=json.loads(execution.stdout)
    assert result['synthetic_only'] and not result['observation_files_opened']
    assert [d['status'] for d in result['decisions']]==['unavailable','refused','matched']
    assert list(tmp_path.iterdir())==[]
