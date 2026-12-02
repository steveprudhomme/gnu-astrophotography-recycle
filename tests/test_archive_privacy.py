# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
import json
import pytest
from gar.archive_privacy import private_root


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
