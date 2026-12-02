# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Contrats fictifs des nouvelles commandes. EN: Synthetic CLI contracts."""
import json
from pathlib import Path
import subprocess
import sys

import pytest

from gar.cli import main
from gar.workset import digest


@pytest.mark.parametrize('command',['archive-survey','archive-gallery'])
def test_bad_registry_is_reported_without_traceback(tmp_path,monkeypatch,capsys,command):
    monkeypatch.chdir(tmp_path)
    base=tmp_path/'local';base.mkdir()
    extra=tmp_path/'extra'
    (base/'private-workspaces.json').write_text('[]',encoding='utf-8')
    arguments=[command,str(extra/'input.json'),'--output',str(extra/'output'),'--local-root',str(extra)]
    if command=='archive-survey':
        arguments+=['--workset',str(extra/'workset.json')]
    assert main(arguments)==1
    error=capsys.readouterr().err
    assert 'registre' in error and 'Traceback' not in error
    assert not (extra/'output').exists()


def test_demo_uses_its_checkout_even_with_another_package_on_import_path(tmp_path):
    fake = tmp_path/'other-package'
    (fake/'gar').mkdir(parents=True)
    (fake/'gar/__init__.py').write_text("raise RuntimeError('Wrong checkout imported')")
    script = Path(__file__).resolve().parents[1]/'examples/make_archive_demo.py'
    code = (f'import sys,runpy;sys.path.insert(0,{str(fake)!r});'
            f'sys.argv=[{str(script)!r},"--help"];'
            f'runpy.run_path({str(script)!r},run_name="__main__")')
    result = subprocess.run([sys.executable, '-I', '-c', code], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert '--gallery-limit' in result.stdout


@pytest.fixture
def command_inputs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    base = tmp_path/'local'
    base.mkdir()
    inventory, workset = base/'inventory.json', base/'workset.json'
    inventory.write_text('[]')
    workset.write_text('{}')
    calls = []

    def survey(ip, wp, output, root, **kwargs):
        calls.append(dict(root=root, **kwargs))
        output.mkdir()
        return dict(candidates=[], summary={'archive_fully_analysed': True})

    monkeypatch.setattr('gar.archive_survey.run_archive_survey', survey)
    arguments = ['archive-survey', str(inventory), '--workset', str(workset),
                 '--output', str(base/'result')]
    return base, arguments, calls


def test_new_command_defaults_to_current_directory_local(command_inputs):
    base, arguments, calls = command_inputs
    assert main(arguments) == 0
    assert calls[0]['root'] == base
    assert calls[0]['maximum_load_bytes'] == 256*1024*1024


def test_source_map_and_budget_reach_survey(command_inputs):
    base, arguments, calls = command_inputs
    table = base/'map.json'
    table.write_text(json.dumps({'old/a.fit': 'Z:/invented/a.fit'}))
    assert main(arguments+['--source-map', str(table), '--maximum-load-mib', '64']) == 0
    assert calls[0]['source_map'] == {'old/a.fit': 'z:/invented/a.fit'}
    assert calls[0]['maximum_load_bytes'] == 64*1024*1024


@pytest.mark.parametrize('text', ['{"x":"a","x":"b"}', '[]', 'null', '{"x":null}'])
def test_invalid_map_refuses_before_analysis(command_inputs, text):
    base, arguments, calls = command_inputs
    table = base/'map.json'
    table.write_text(text)
    assert main(arguments+['--source-map', str(table)]) == 1
    assert not calls and not (base/'result').exists()


@pytest.mark.parametrize('text', ['{}', '[{}]', '[{"designation":"X","source":"fixture","observer_geometry":"geocentric","positions":[{}]}]'])
def test_invalid_reference_refuses_before_analysis(command_inputs, text):
    base, arguments, calls = command_inputs
    references = base/'refs.json'
    references.write_text(text)
    assert main(arguments+['--references', str(references)]) == 1
    assert not calls and not (base/'result').exists()


def test_reference_provenance_is_saved_without_network(command_inputs):
    base, arguments, calls = command_inputs
    references = base/'refs.json'
    references.write_text('[]')
    assert main(arguments+['--references', str(references)]) == 0
    result = json.loads((base/'result/survey.json').read_text(encoding='utf-8'))
    assert result['identification_summary']['reference_file_sha256'] == digest(references)
    assert not result['identification_summary']['network_queries_performed']


@pytest.mark.parametrize('budget', ['0', '-1', '1.5'])
def test_invalid_budget_rejected_by_argument_parser(command_inputs, budget):
    base, arguments, calls = command_inputs
    with pytest.raises(SystemExit) as error:
        main(arguments+['--maximum-load-mib', budget])
    assert error.value.code == 2 and not calls


def test_gallery_cli_transmits_budget(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    base = tmp_path/'local'
    base.mkdir()
    survey = base/'survey.json'
    survey.write_text('{}')
    calls = []
    def gallery(result, output, root, **kwargs):
        calls.append(dict(root=root, **kwargs))
        return {}
    monkeypatch.setattr('gar.archive_gallery.write_archive_gallery', gallery)
    assert main(['archive-gallery', str(survey), '--output', str(base/'gallery'),
                 '--maximum-load-mib', '32']) == 0
    assert calls == [dict(root=base, maximum_load_bytes=32*1024*1024,
                         media_limit=12, candidate_ids=None)]
