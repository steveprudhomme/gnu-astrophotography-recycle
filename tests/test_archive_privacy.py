# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
import json
import pytest
from gar.archive_privacy import private_root


@pytest.mark.parametrize('document',[None,[],42,'not-an-object',True])
def test_registry_document_type_is_a_controlled_value_error(tmp_path,document):
    base=tmp_path/'local';base.mkdir()
    (base/'private-workspaces.json').write_text(json.dumps(document),encoding='utf-8')
    with pytest.raises(ValueError,match='objet JSON'):
        private_root(tmp_path/'extra',base)


@pytest.mark.parametrize('roots',[None,42,'extra',{'path':'extra'},[None],[''],['   '],['bad\0path']])
def test_registry_root_list_has_an_explicit_type_contract(tmp_path,roots):
    base=tmp_path/'local';base.mkdir()
    (base/'private-workspaces.json').write_text(json.dumps({'private_workspace_roots':roots}),encoding='utf-8')
    with pytest.raises(ValueError,match='liste de chemins'):
        private_root(tmp_path/'extra',base)


def test_invalid_mixed_list_is_not_partly_accepted(tmp_path):
    base=tmp_path/'local';base.mkdir()
    extra=tmp_path/'extra'
    (base/'private-workspaces.json').write_text(json.dumps({'private_workspace_roots':[str(extra),None]}),encoding='utf-8')
    with pytest.raises(ValueError,match='liste de chemins'):
        private_root(extra,base)


def test_utf8_bom_registry_is_supported(tmp_path):
    base=tmp_path/'local';base.mkdir()
    extra=tmp_path/'extra'
    (base/'private-workspaces.json').write_text(json.dumps({'private_workspace_roots':[str(extra)]}),encoding='utf-8-sig')
    assert private_root(extra,base)==extra


def test_existing_relative_root_resolution_is_preserved(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path)
    base=tmp_path/'local';base.mkdir()
    (base/'private-workspaces.json').write_text(json.dumps({'private_workspace_roots':['extra']}),encoding='utf-8')
    assert private_root(tmp_path/'extra',base)==tmp_path/'extra'


def test_default_workspace_does_not_consult_unused_bad_registry(tmp_path):
    base=tmp_path/'local';base.mkdir()
    (base/'private-workspaces.json').write_text('null',encoding='utf-8')
    assert private_root(base/'run',base)==base/'run'


def test_default_and_descendant_only_without_registry(tmp_path):
    base=tmp_path/'local';base.mkdir()
    assert private_root(base/'run',base)==base/'run'
    with pytest.raises(ValueError): private_root(tmp_path,base)
    with pytest.raises(ValueError): private_root(tmp_path/'elsewhere',base)


def test_explicit_extra_private_workspace(tmp_path):
    base=tmp_path/'repo/local';base.mkdir(parents=True)
    extra=tmp_path/'dedicated-private'
    (base/'private-workspaces.json').write_text(json.dumps({'private_workspace_roots':[str(extra),str(tmp_path/'repo')]}))
    assert private_root(extra,base)==extra
    with pytest.raises(ValueError): private_root(tmp_path/'repo',base)
    with pytest.raises(ValueError): private_root(extra/'unregistered',base)
