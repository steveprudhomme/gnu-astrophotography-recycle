# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""Invented declarations, no files or image arrays."""
from pathlib import Path,PureWindowsPath
import socket
import subprocess
import sys,json
import pytest
from gar.archive_gallery_integrity import CopyHashDeclarations


def test_repeated_consistent_declarations_share_one_entry():
    ledger=CopyHashDeclarations()
    assert ledger.declare('copy','A'*64)=='a'*64
    ledger.declare('copy','a'*64)
    ledger.verify('copy','a'*64)
    assert len(ledger)==1


def test_conflicting_declaration_is_refused_even_after_verification():
    ledger=CopyHashDeclarations();ledger.declare('copy','a'*64)
    ledger.verify('copy','a'*64)
    with pytest.raises(ValueError,match='contradictoires'):ledger.declare('copy','b'*64)
    ledger.verify('copy','a'*64)


def test_deferred_declarations_are_checked_without_actual_content():
    ledger=CopyHashDeclarations();ledger.declare('copy','a'*64)
    with pytest.raises(ValueError,match='contradictoires'):ledger.declare('copy','b'*64)


@pytest.mark.parametrize('value',[None,3,'','a'*63,'a'*65,'g'*64,' '+'a'*64])
def test_invalid_declarations_refuse(value):
    with pytest.raises(ValueError,match='Empreinte'):CopyHashDeclarations().declare('copy',value)


def test_unknown_and_incorrect_actual_digest_refuse():
    ledger=CopyHashDeclarations()
    with pytest.raises(ValueError,match='sans empreinte'):ledger.verify('copy','a'*64)
    ledger.declare('copy','a'*64)
    with pytest.raises(ValueError,match='incorrecte'):ledger.verify('copy','b'*64)


def test_canonical_windows_paths_keep_case_aliases_together():
    ledger=CopyHashDeclarations();ledger.declare(PureWindowsPath('C:/local/pose.fit'),'a'*64)
    with pytest.raises(ValueError,match='contradictoires'):
        ledger.declare(PureWindowsPath('c:/LOCAL/POSE.FIT'),'b'*64)


def test_distinct_copies_can_have_distinct_hashes():
    ledger=CopyHashDeclarations();ledger.declare('A','a'*64);ledger.declare('B','b'*64)
    ledger.verify('A','a'*64);ledger.verify('B','b'*64)
    assert len(ledger)==2


def test_consistency_check_does_not_read_files_or_network(monkeypatch):
    def forbidden(*a,**k):pytest.fail('No file or network read')
    for name in ['open','stat','resolve','exists']:monkeypatch.setattr(Path,name,forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    ledger=CopyHashDeclarations();ledger.declare('fictional-copy','a'*64)
    assert len(ledger)==1


def test_example_runs_isolated_without_observations(tmp_path):
    example=Path(__file__).resolve().parents[1]/'examples/check_gallery_integrity.py'
    run=subprocess.run([sys.executable,'-I',str(example)],cwd=tmp_path,capture_output=True,text=True,check=True)
    data=json.loads(run.stdout)
    assert data['conflicting_declaration']=='refused' and data['deferred_copy_content']=='not_verified'
    assert not data['observation_files_opened'] and not list(tmp_path.iterdir())
