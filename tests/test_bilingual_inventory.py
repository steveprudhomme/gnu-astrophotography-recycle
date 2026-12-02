# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Vérifier un relevé statique fictif. EN: Check a synthetic static inventory."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1]/'examples/audit_bilingual_inventory.py'
SPEC = importlib.util.spec_from_file_location('bilingual_inventory_recipe',SCRIPT)
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


def git(root,*args,input=None):
    return subprocess.run(['git','-C',str(root),*args],input=input,capture_output=True,check=True).stdout


@pytest.fixture
def repo(tmp_path):
    root = tmp_path/'repo'
    root.mkdir()
    git(root,'init','--quiet')
    return root


def track(root,name,contents):
    path = root/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(contents,encoding='utf-8')
    git(root,'add','--',name)
    return path


def by_path(result):
    return {r['path']:r for r in result['records']}


def test_only_tracked_public_files_and_no_source_execution(repo):
    track(repo,'sample.py',"from pathlib import Path\nPath('must-not-exist').write_text('bad')\ndef f():\n    '''FR : exemple. EN: example.'''\n    return 1\n")
    track(repo,'.gitignore','local/\n')
    (repo/'local').mkdir()
    (repo/'local/private.txt').write_text('not inventoried')
    (repo/'untracked.md').write_text('not inventoried')
    result = audit.inventory(repo)
    rows = by_path(result)
    assert set(rows) == {'.gitignore','sample.py'}
    assert not (repo/'must-not-exist').exists()
    signals = rows['sample.py']['python_signals']
    assert signals['function_count'] == signals['docstring_count'] == 1
    assert signals['has_fr_marker'] and signals['has_en_marker']
    assert not signals['language_quality_assessed'] and not result['all_project_bilingual_verified']


def test_force_tracked_private_folder_is_still_excluded(repo,monkeypatch):
    track(repo,'.gitignore','local/\n')
    private = repo/'local/private.py'
    private.parent.mkdir()
    private.write_text("raise RuntimeError('private source must not be read')")
    git(repo,'add','--force','--','local/private.py')
    saved = Path.read_text
    def refuse(path,*args,**kwargs):
        if path == private:
            raise AssertionError('Private tracked content must remain excluded')
        return saved(path,*args,**kwargs)
    monkeypatch.setattr(Path,'read_text',refuse)
    result = audit.inventory(repo)
    assert 'local/private.py' not in by_path(result)
    assert result['summary']['excluded_private_entries'] == 1


@pytest.mark.parametrize('source,peer',[
    ('README.md','README.en.md'),('INSTALL.md','INSTALL.en.md'),
    ('docs/CONTRAT.md','docs/en/CONTRAT.md'),
    ('docs/images/reels/LICENCE.md','docs/en/images/reels/LICENCE.md'),
    ('examples/README.md','examples/README.en.md'),
    ('docs/PROPOSITIONS-SEESTAR-S50.md','docs/SEESTAR-S50-FITS-RECOMMENDATIONS.en.md')])
def test_peer_conventions_round_trip(source,peer):
    assert audit.markdown_peer(source) == ('source',peer)
    assert audit.markdown_peer(peer) == ('english_mirror',source)


def test_peer_presence_is_not_a_parity_certificate(repo):
    track(repo,'README.md','Français : mêmes résultats et limites.')
    track(repo,'README.en.md','English: unrelated or stale text.')
    result = audit.inventory(repo)
    assert result['summary']['sources_with_tracked_peer'] == 1
    assert by_path(result)['README.md']['peer_tracked']
    assert not by_path(result)['README.md']['parity_verified']


def test_binary_and_scientific_data_are_not_read(repo,monkeypatch):
    track(repo,'image.fit','not actually FITS')
    track(repo,'data.csv','do not parse measurements')
    track(repo,'image.png','not actually PNG')
    saved = Path.read_text
    def refuse(path,*args,**kwargs):
        if path.suffix in ('.fit','.csv','.png'):
            raise AssertionError('Scientific/binary contents must not be read')
        return saved(path,*args,**kwargs)
    monkeypatch.setattr(Path,'read_text',refuse)
    result = audit.inventory(repo)
    assert all(not r['content_read'] for r in result['records'])
    assert not result['scientific_data_file_contents_read']
    assert not result['fits_contents_read'] and not result['binary_media_contents_read']


def test_git_symlink_mode_is_never_followed(repo):
    outside = repo.parent/'outside-secret.md'
    outside.write_text('must not be read')
    oid = git(repo,'hash-object','-w','--stdin',input=str(outside).encode()).decode().strip()
    git(repo,'update-index','--add','--cacheinfo',f'120000,{oid},linked.md')
    row = by_path(audit.inventory(repo))['linked.md']
    assert row['review_status'] == 'symlink_not_followed' and not row['content_read']


def test_changed_parent_link_is_rejected_before_read(repo,monkeypatch):
    track(repo,'docs/guide.md','safe tracked text')
    saved_link,saved_read = Path.is_symlink,Path.read_text
    def linked(path):
        return path == repo/'docs' or saved_link(path)
    def checked_read(path,*args,**kwargs):
        if path == repo/'docs/guide.md':
            raise AssertionError('A linked parent must be rejected before content reads')
        return saved_read(path,*args,**kwargs)
    monkeypatch.setattr(Path,'is_symlink',linked)
    monkeypatch.setattr(Path,'read_text',checked_read)
    row = by_path(audit.inventory(repo))['docs/guide.md']
    assert row['review_status'] == 'linked_component_not_followed' and not row['content_read']


@pytest.mark.parametrize('ancestor',[False,True])
def test_linked_root_is_refused_before_git_access(repo,monkeypatch,ancestor):
    saved = Path.is_symlink
    target = repo.parent if ancestor else repo
    monkeypatch.setattr(Path,'is_symlink',lambda path:path == target or saved(path))
    def no_git(*args,**kwargs):
        raise AssertionError('Root link must be refused before reading Git metadata')
    monkeypatch.setattr(audit,'_git',no_git)
    with pytest.raises(ValueError,match='Linked'):
        audit.inventory(repo)


def test_linked_output_parent_refused_before_resolving_it(repo,monkeypatch):
    target = repo/'linked'
    target.mkdir()
    saved = Path.is_symlink
    monkeypatch.setattr(Path,'is_symlink',lambda path:path == target or saved(path))
    with pytest.raises(ValueError,match='Linked output'):
        audit._new_output(repo,target/'result.json')


def test_parse_error_is_preserved_without_aborting_other_files(repo):
    track(repo,'broken.py','def bad(:\n')
    track(repo,'README.md','À traduire.')
    rows = by_path(audit.inventory(repo))
    assert rows['broken.py']['python_signals']['parse_status'] == 'error'
    assert rows['README.md']['peer'] == 'README.en.md'


def test_generated_report_excludes_itself(repo):
    track(repo,audit.SELF_REPORT,'{}')
    track(repo,'README.md','Bonjour')
    result = audit.inventory(repo)
    assert list(by_path(result)) == ['README.md']
    assert result['excluded_self_report'] == audit.SELF_REPORT


def test_text_hash_is_independent_of_crlf(repo):
    path = track(repo,'README.md','A\nB\n')
    first = by_path(audit.inventory(repo))['README.md']['canonical_text_sha256']
    path.write_bytes(b'A\r\nB\r\n')
    second = by_path(audit.inventory(repo))['README.md']['canonical_text_sha256']
    assert first == second


def test_missing_tracked_file_is_explicit(repo):
    path = track(repo,'README.md','present')
    path.unlink()
    row = by_path(audit.inventory(repo))['README.md']
    assert row['review_status'] == 'unreadable' and not row['content_read']


def test_cli_refuses_existing_or_external_output(repo,tmp_path):
    track(repo,'README.md','Bonjour')
    existing = repo/'keep.json'
    existing.write_text('keep')
    for output in (existing,tmp_path/'outside.json'):
        result = subprocess.run([sys.executable,'-I',str(SCRIPT),'--root',str(repo),'--output',str(output)],capture_output=True)
        assert result.returncode == 1
    assert existing.read_text() == 'keep' and not (tmp_path/'outside.json').exists()


def test_cli_isolated_run_produces_an_honest_worklist(repo):
    track(repo,'README.md','Bonjour')
    output = repo/'local/inventory.json'
    result = subprocess.run([sys.executable,'-I',str(SCRIPT),'--root',str(repo),'--output',str(output)],capture_output=True)
    assert result.returncode == 0,result.stderr
    report = json.loads(output.read_text(encoding='utf-8'))
    assert report['summary']['markdown_sources'] == 1
    assert report['summary']['sources_with_tracked_peer'] == 0
    assert report['source_revision'] is None and report['working_tree_dirty'] is None
    assert not report['working_tree_status_assessed']
