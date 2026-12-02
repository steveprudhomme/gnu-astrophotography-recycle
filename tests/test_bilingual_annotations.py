# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Garder les copies expliquées fidèles. EN: Prevent reading-copy drift.

Only public Python text is parsed. No annotated module is imported or executed.
"""
import ast
import hashlib
import json
from pathlib import Path

import pytest

ROOT=Path(__file__).resolve().parents[1]
INDEX=json.loads((ROOT/'docs/code-bilingue/annotation-index.json').read_text(encoding='utf-8'))


class WithoutDocstrings(ast.NodeTransformer):
    def generic_visit(self,node):
        node=super().generic_visit(node)
        if isinstance(node,(ast.Module,ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and node.body:
            first=node.body[0]
            if isinstance(first,ast.Expr) and isinstance(first.value,ast.Constant) and isinstance(first.value.value,str):
                node.body.pop(0)
        return node


@pytest.mark.parametrize('entry',INDEX['files'],ids=lambda e:Path(e['runtime_source']).name)
def test_reading_copy_matches_frozen_runtime_without_execution(entry):
    runtime=ROOT/entry['runtime_source']
    reading=ROOT/entry['annotated_copy']
    assert hashlib.sha256(runtime.read_bytes()).hexdigest()==entry['runtime_sha256']
    assert hashlib.sha256(reading.read_bytes()).hexdigest()==entry['annotated_sha256']
    assert b'\r\n' not in runtime.read_bytes() and b'\r\n' not in reading.read_bytes()
    original=WithoutDocstrings().visit(ast.parse(runtime.read_text(encoding='utf-8')))
    annotated=WithoutDocstrings().visit(ast.parse(reading.read_text(encoding='utf-8')))
    assert ast.dump(original,include_attributes=False)==ast.dump(annotated,include_attributes=False)
    assert not entry['reading_copy_imported_by_application']
    assert 'GPL-3.0-or-later' in reading.read_text(encoding='utf-8')[:300]
