# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier publication documentaire et douze appels CLI sur du fictif.

Les outils de publication injectés sont simulés : ils ne prouvent ni génération
DITA-OT, rendu FOP, lecture man/Info ou accessibilité. Les douze commandes gar
emploient au contraire leurs vrais traitements sur des ateliers inventés. Un
code 2 et un critère refusé restent visibles, sans validation scientifique.
EN: Check publication and twelve CLI calls using fictional inputs only.
Injected publication tools are simulations, not evidence of DITA-OT/FOP output,
man/Info reading or accessibility. The twelve gar commands instead execute real
processing of invented workshop inputs. Exit 2 and refused criteria are retained
without claiming scientific validation. UUID fixtures remain in private local/.
"""

import base64
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
from types import SimpleNamespace
import uuid

import pytest


ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / "local/man4-publication-tests"


def _write(path, text):
    """FR : Entrée fictive UTF-8/LF. EN: Synthetic UTF-8/LF input."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _sha(path):
    """FR : Empreinte des fichiers autorisés. EN: Hash permitted files."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _marker_text(text):
    """FR : Lire les tirets roff, sans enlever les autres contrôles.
    EN: Decode roff hyphens for prose markers only; retain all other controls.
    """
    return text.replace(r'\-', '-')


def _snapshot(root):
    return {str(p.relative_to(root)): _sha(p) for p in root.rglob("*") if p.is_file()}


@pytest.fixture
def workspace():
    """FR : Conserver les preuves Windows. EN: Retain Windows evidence."""
    base = PRIVATE / uuid.uuid4().hex
    (base / "local").mkdir(parents=True)
    return base


@pytest.fixture
def offline(monkeypatch):
    """FR : Interdire les connexions de test. EN: Forbid test connections."""
    def no_network(*args, **kwargs):
        raise AssertionError("No network / Aucun réseau")
    monkeypatch.setattr(socket, "create_connection", no_network)
    monkeypatch.setattr(socket.socket, "connect", no_network)


def _module(path, name, monkeypatch):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def support(monkeypatch, offline):
    pytest.importorskip("lxml.etree", reason="Documentary lxml dependency required")
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    return _module(ROOT / "scripts/dita_support.py", "dita_support", monkeypatch)


@pytest.fixture
def publisher(support, monkeypatch):
    module = _module(ROOT / "scripts/publish_dita_manual.py", "fixture_dita_publication", monkeypatch)
    # FR : Les outils sont simulés ; isoler les réserves du disque de l'hôte.
    # EN: Tools are simulated; isolate reserve policy from the host's free space.
    monkeypatch.setattr(module.shutil, 'disk_usage', lambda path: SimpleNamespace(
        total=20 * 1024**3, used=10 * 1024**3, free=10 * 1024**3))
    return module


def _fixture_validator(path, tree):
    """FR : Aucun faux passage XSD officiel. EN: Never claim an official XSD pass."""
    return {"fixture_only": True, "valid": True}


def _manual(root, language="fr", body=None):
    """FR : Manuel minimal inventé. EN: Minimal invented manual."""
    directory = root / "docs/dita" / language
    if body is None:
        body = '<p id="detail">A fictional warning; not scientific validation.</p>'
    topic = _write(directory / "cmd-inventory.dita", (
        f'<reference id="cmd-inventory" xml:lang="{language}"><title>Inventory fixture</title>'
        f'<refbody>{body}</refbody></reference>'))
    map_path = _write(directory / "manual.ditamap", (
        f'<map id="manual-{language}" xml:lang="{language}"><title>Fictional manual {language}</title>'
        '<topicref href="cmd-inventory.dita#cmd-inventory"/></map>'))
    _write(root / "VERSION", "0.17.0-alpha.5\n")
    return {"root": root, "map": map_path, "topic": topic, "directory": directory}


def _graph(support, case):
    return support.collect_graph(case["map"], project_root=case["root"],
                                 validator=_fixture_validator)


def test_roff_and_texinfo_keep_commands_inline_text_and_warnings(support, workspace):
    command = '.\\.venv\\Scripts\\gar.exe inventory local/input --output local/out\n$LASTEXITCODE'
    case = _manual(workspace, body='<p>Before <codeph>--help</codeph> after-inline-marker.</p>'
                   '<codeblock>' + command + '</codeblock><p>Last-warning-marker.</p>')
    graph = _graph(support, case)
    for text in [support.render_roff(graph), support.render_texinfo(graph)]:
        plain = _marker_text(text)
        assert '--help' in text or r'\-\-help' in text
        assert 'after-inline-marker.' in plain
        assert 'Last-warning-marker.' in plain
        assert 'LASTEXITCODE' in text
        assert 'inventory' in text and 'local/input' in text and 'local/out' in text


def test_texinfo_escapes_input_and_protects_example_delimiters(support, workspace):
    case = _manual(workspace, body='<p>Email x@y; braces {left}; accent é.</p>'
                   '<codeblock>@end example\n@bye\n{literal}</codeblock>')
    text = support.render_texinfo(_graph(support, case))
    assert 'x@@y' in text
    assert '@{left@}' in text
    assert '@@end example' in text
    assert '@@bye' in text
    assert '@{literal@}' in text
    assert 'é' in text


def test_roff_control_lines_and_backslashes_are_literal(support, workspace):
    case = _manual(workspace, body='<codeblock>.TH INJECTED\n\'comment-marker\nC:\\fictional\\file</codeblock>')
    text = support.render_roff(_graph(support, case))
    assert '\n.TH INJECTED' not in text
    assert "\n'comment-marker" not in text
    assert 'INJECTED' in text and 'comment-marker' in _marker_text(text) and 'fictional' in text


def test_top_menu_order_and_local_cross_reference(support, workspace):
    case = _manual(workspace, body='<p id="detail">Detail-marker.</p>'
                   '<p><xref href="#cmd-inventory/detail">Read-detail-marker</xref> after-ref-marker.</p>')
    second = _write(case["directory"] / 'cmd-zeta.dita', '<reference id="cmd-zeta"><title>Zeta-first-marker</title>'
                    '<refbody><p>Zeta-body-marker.</p></refbody></reference>')
    _write(case["map"], '<map id="m" xml:lang="fr"><title>Menu-fixture</title>'
           '<topicref href="cmd-zeta.dita#cmd-zeta"/><topicref href="cmd-inventory.dita#cmd-inventory"/></map>')
    text = support.render_texinfo(_graph(support, case))
    assert '@node Top' in text and '@top ' in text
    assert '@menu' in text and '@end menu' in text
    menu = text.split('@menu', 1)[1].split('@end menu', 1)[0]
    assert menu.index('Zeta-first-marker') < menu.index('Inventory fixture')
    assert 'after-ref-marker.' in text
    refs = re.findall(r'@(?:xref|ref|pxref)\{([^,}]+)', text)
    assert refs
    assert all('@node ' + name in text or '@anchor{' + name + '}' in text for name in refs)


@pytest.mark.parametrize("body", [
    '<p>Before <unhandled>Critical-warning-marker.</unhandled> after.</p>',
    '<p conref="cmd-inventory.dita#cmd-inventory/detail"/>',
    '<p><xref keyref="not-implemented"/></p>',
    '<p audience="expert">Filtered warning.</p>',
])
def test_unsupported_semantics_refused_not_silently_flattened(support, workspace, body):
    case = _manual(workspace, body=body)
    with pytest.raises(ValueError):
        graph = _graph(support, case)
        support.render_roff(graph)
        support.render_texinfo(graph)


def test_graph_cycle_and_duplicate_inclusion_refused(support, workspace):
    case = _manual(workspace)
    _write(case["directory"] / 'nested.ditamap', '<map id="n" xml:lang="fr"><title>Nested</title>'
           '<topicref href="manual.ditamap" format="ditamap"/></map>')
    _write(case["map"], '<map id="m" xml:lang="fr"><title>Cycle</title>'
           '<topicref href="nested.ditamap" format="ditamap"/></map>')
    with pytest.raises(ValueError):
        _graph(support, case)
    _write(case["map"], '<map id="m" xml:lang="fr"><title>Duplicate</title>'
           '<topicref href="cmd-inventory.dita"/><topicref href="cmd-inventory.dita"/></map>')
    with pytest.raises(ValueError):
        _graph(support, case)


def test_source_hashes_unchanged_by_both_text_renderers(support, workspace):
    case = _manual(workspace)
    before = _snapshot(workspace)
    graph = _graph(support, case)
    support.render_roff(graph)
    support.render_texinfo(graph)
    assert _snapshot(workspace) == before


def test_figure_descriptions_are_available_in_terminal_formats(support, workspace):
    case = _manual(workspace, body='<fig><title>Caption-marker.</title>'
                   '<desc>Description-marker: invented image.</desc>'
                   '<image href="../../images/fixture.png"><alt>Alt-marker: fictitious dot.</alt></image></fig>')
    asset = workspace / 'docs/images/fixture.png'
    asset.parent.mkdir(parents=True)
    asset.write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aM1kAAAAASUVORK5CYII='))
    graph = _graph(support, case)
    for text in [support.render_roff(graph), support.render_texinfo(graph)]:
        for marker in ['Caption-marker.', 'Description-marker', 'Alt-marker']:
            assert marker in _marker_text(text)


def test_related_link_description_survives_all_terminal_formats(support, workspace):
    case = _manual(workspace)
    _write(case["topic"], '<reference id="cmd-inventory" xml:lang="fr"><title>Links</title>'
           '<refbody><p>Body warning.</p></refbody><related-links>'
           '<link href="https://example.invalid/reference" scope="external" format="html">'
           '<linktext>Link-label-marker</linktext><desc>Link-warning-marker.</desc></link>'
           '</related-links></reference>')
    graph = _graph(support, case)
    for text in [support.render_roff(graph), support.render_texinfo(graph)]:
        assert 'Link-label-marker' in _marker_text(text) and 'Link-warning-marker.' in _marker_text(text)


@pytest.mark.parametrize("language", ['fr', 'en'])
def test_texinfo_declares_language_and_utf8(support, workspace, language):
    case = _manual(workspace, language, '<p>Accent é; literal command <codeph>--help</codeph>.</p>')
    text = support.render_texinfo(_graph(support, case))
    assert '@documentlanguage ' + language in text
    assert '@documentencoding UTF-8' in text
    assert 'é' in text


def test_private_topic_refused_before_probe(support, workspace, monkeypatch):
    case = _manual(workspace)
    forbidden = _write(workspace / 'local/private.dita', '<reference id="private"><title>Private fixture</title>'
                       '<refbody><p>Never read outside docs.</p></refbody></reference>')
    _write(case['map'], '<map id="m" xml:lang="fr"><title>Private target</title>'
           '<topicref href="../../../local/private.dita#private"/></map>')
    original_open, original_lstat = Path.open, Path.lstat

    def guarded_open(path, *args, **kwargs):
        assert Path(path) != forbidden, 'Private input must not be opened'
        return original_open(path, *args, **kwargs)

    def guarded_lstat(path, *args, **kwargs):
        assert Path(path) != forbidden, 'Private input must be refused before probing'
        return original_lstat(path, *args, **kwargs)

    monkeypatch.setattr(Path, 'open', guarded_open)
    monkeypatch.setattr(Path, 'lstat', guarded_lstat)
    with pytest.raises(ValueError):
        _graph(support, case)


def test_nested_map_titles_and_warnings_survive_terminal_exports(support, workspace):
    case = _manual(workspace)
    _write(case['directory'] / 'nested.ditamap', '<map id="nested" xml:lang="fr">'
           '<title>Nested-title-marker</title><topicmeta><shortdesc>Nested-warning-marker.</shortdesc>'
           '</topicmeta><topicref href="cmd-inventory.dita#cmd-inventory"/></map>')
    _write(case['map'], '<map id="root" xml:lang="fr"><title>Root</title>'
           '<topicref href="nested.ditamap" format="ditamap"/></map>')
    graph = _graph(support, case)
    for text in [support.render_roff(graph), support.render_texinfo(graph)]:
        assert 'Nested-title-marker' in _marker_text(text)
        assert 'Nested-warning-marker.' in _marker_text(text)
        assert 'A fictional warning; not scientific validation.' in text


def test_command_man_page_does_not_include_unrelated_command(support, workspace):
    case = _manual(workspace)
    _write(case['directory'] / 'cmd-other.dita', '<reference id="cmd-other"><title>Unrelated-title-marker</title>'
           '<refbody><p>Unrelated-body-marker.</p></refbody></reference>')
    _write(case['map'], '<map id="m" xml:lang="fr"><title>Commands</title>'
           '<topicref href="cmd-inventory.dita#cmd-inventory"/>'
           '<topicref href="cmd-other.dita#cmd-other"/></map>')
    graph = _graph(support, case)
    text = support.render_roff(graph, case['topic'])
    assert 'Inventory fixture' in text
    assert 'A fictional warning; not scientific validation.' in text
    assert 'Unrelated-body-marker' not in _marker_text(text)


def test_staging_keeps_codeblock_text_and_original_sources(support, workspace):
    command = 'gar inventory "local/a &amp; b" --output local/out\n$LASTEXITCODE'
    case = _manual(workspace, body='<p>Staged-warning-marker.</p><codeblock>' + command + '</codeblock>')
    before = _snapshot(workspace)
    graph = _graph(support, case)
    destination = workspace / 'local/staged'
    result = support.stage_graph(graph, destination)
    assert isinstance(result, dict)
    topics = list(destination.rglob('*.dita'))
    assert topics
    from lxml import etree
    values = []
    for topic in topics:
        tree = etree.fromstring(topic.read_bytes())
        values.extend(node.text for node in tree.iter('codeblock'))
    assert 'gar inventory "local/a & b" --output local/out\n$LASTEXITCODE' in values
    for relative, digest in before.items():
        assert _sha(workspace / relative) == digest


def test_navigation_title_does_not_discard_original_title(support, workspace):
    case = _manual(workspace)
    _write(case['map'], '<map id="m" xml:lang="fr"><title>Navigation</title>'
           '<topicref href="cmd-inventory.dita#cmd-inventory" navtitle="Short-navigation-marker"/></map>')
    graph = _graph(support, case)
    for text in [support.render_roff(graph), support.render_texinfo(graph)]:
        assert 'Short-navigation-marker' in _marker_text(text)
        assert 'Inventory fixture' in text


def test_texinfo_reference_to_inline_id_has_a_real_anchor(support, workspace):
    case = _manual(workspace, body='<p>Option <codeph id="flag">--help</codeph> remains literal.</p>'
                   '<p><xref href="#cmd-inventory/flag">Read-flag-marker</xref></p>')
    text = support.render_texinfo(_graph(support, case))
    match = re.search(r'@ref\{([^,}]+),,Read-flag-marker', text)
    assert match
    assert '@anchor{' + match.group(1) + '}' in text


def test_texinfo_reference_to_figure_description_has_an_anchor(support, workspace):
    case = _manual(workspace, body='<fig><title>Figure fixture</title>'
                   '<desc id="description">Figure-description-marker.</desc>'
                   '<image href="../../images/fixture.png"><alt>Fictitious dot.</alt></image></fig>'
                   '<p><xref href="#cmd-inventory/description">Read-description-marker</xref></p>')
    asset = workspace / 'docs/images/fixture.png'
    asset.parent.mkdir(parents=True)
    asset.write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aM1kAAAAASUVORK5CYII='))
    text = support.render_texinfo(_graph(support, case))
    match = re.search(r'@ref\{([^,}]+),,Read-description-marker', text)
    assert match
    assert '@anchor{' + match.group(1) + '}' in text


def _configuration(root):
    """FR : Outils volontairement fictifs. EN: Deliberately fictitious tools."""
    cases = {language: _manual(root, language) for language in ['fr', 'en']}
    configuration = {
        'publication_configuration_schema_version': '1.0',
        'maps': {language: str(case['map'].relative_to(root)).replace('\\', '/')
                 for language, case in cases.items()},
        'commands': {
            'pdf': ['fixture-pdf', '{output}', '{lang}'],
            'html': ['fixture-html', '{output}', '{lang}'],
            'info': ['fixture-info', '{info}', '{lang}'],
        },
        'path_styles': {'pdf': 'native', 'html': 'native', 'info': 'native'},
        'timeout_seconds': 15,
    }
    path = _write(root / 'docs/dita/publishing/fixture.json', json.dumps(configuration))
    return path, cases


def _simulated_runner(command, *, cwd, env, timeout):
    """FR : Petits fichiers de test, pas de vrais formats lus.
    EN: Small test artifacts, never evidence that real format readers worked.
    """
    output = Path(command[1])
    if command[0] == 'fixture-info':
        _write(output, 'SIMULATED INFO FIXTURE; NOT READER-VERIFIED\n')
    elif command[0] == 'fixture-pdf':
        output.mkdir(parents=True, exist_ok=True)
        (output / 'manual.pdf').write_bytes(b'%PDF-1.4\n% SIMULATED FIXTURE; NOT A REAL PDF REVIEW\n')
    elif command[0] == 'fixture-html':
        _write(output / 'index.html', '<!doctype html><html lang="' + command[2] + '">'
               '<head><link rel="stylesheet" href="style.css"></head>'
               '<body><a href="topic.html#warning">Read warning</a>'
               '<a href="https://example.invalid/reference">External reference, no fetch required</a>'
               '</body></html>')
        _write(output / 'topic.html', '<html><body><p id="warning">Synthetic warning.</p></body></html>')
        _write(output / 'style.css', '@import "extra.css"; body { color: #111; background: #fff; }')
        _write(output / 'extra.css', 'p { line-height: 1.5; }')
    else:
        raise AssertionError('Unexpected simulated command: ' + repr(command))
    return SimpleNamespace(returncode=0, stdout='SIMULATED TOOL OUTPUT', stderr='')


def test_publication_simulation_treats_both_languages_and_all_formats(publisher, workspace):
    config, cases = _configuration(workspace)
    before = _snapshot(workspace)
    output = workspace / 'local/published'
    report = publisher.publish(config, output, project_root=workspace,
                               validator=_fixture_validator, runner=_simulated_runner)
    for language in ['fr', 'en']:
        for suffix in ['pdf/manual.pdf', 'html/index.html', 'info/gar.texi', 'info/gar.info', 'man/man1/gar.1']:
            assert (output / language / suffix).is_file()
        assert (output / language / 'man/man1/gar-inventory.1').is_file()
    assert report['complete'] is True
    for relative, digest in before.items():
        assert _sha(workspace / relative) == digest
    assert 'injected' in json.dumps(report).lower() or 'simulated' in json.dumps(report).lower()


@pytest.mark.parametrize("failure", ['missing', 'nonzero', 'timeout'])
def test_one_tool_failure_does_not_hide_other_formats(publisher, workspace, failure):
    config, cases = _configuration(workspace)
    calls = []

    def failing(command, **kwargs):
        calls.append(command)
        if command[0] == 'fixture-pdf':
            if failure == 'missing':
                raise FileNotFoundError('Fictional missing PDF tool')
            if failure == 'timeout':
                raise subprocess.TimeoutExpired(command, 15)
            return SimpleNamespace(returncode=7, stdout='', stderr='Fictional PDF failure')
        return _simulated_runner(command, **kwargs)

    output = workspace / 'local/partial'
    report = publisher.publish(config, output, project_root=workspace,
                               validator=_fixture_validator, runner=failing)
    assert report['complete'] is False
    assert len([c for c in calls if c[0] == 'fixture-html']) == 2
    assert len([c for c in calls if c[0] == 'fixture-info']) == 2
    for language in ['fr', 'en']:
        assert (output / language / 'html/index.html').is_file()
        assert (output / language / 'info/gar.info').is_file()
        assert (output / language / 'man/man1/gar.1').is_file()


def test_existing_or_outside_publication_directory_refused_before_tools(publisher, workspace):
    config, cases = _configuration(workspace)
    existing = workspace / 'local/existing'
    existing.mkdir()
    called = []
    for output in [existing, workspace / 'docs/outside']:
        with pytest.raises(ValueError):
            publisher.publish(config, output, project_root=workspace,
                              validator=_fixture_validator,
                              runner=lambda *args, **kwargs: called.append(args))
    assert not called


def test_linked_publication_directory_refused_before_tools(publisher, workspace):
    config, cases = _configuration(workspace)
    target = workspace / 'local/real-target'
    target.mkdir()
    link = workspace / 'local/link'
    if os.name == 'nt':
        result = subprocess.run(['cmd', '/c', 'mklink', '/J', str(link), str(target)],
                                capture_output=True, text=True)
        if result.returncode:
            pytest.skip('Synthetic Windows junction creation unavailable')
    else:
        link.symlink_to(target, target_is_directory=True)
    called = []
    with pytest.raises(ValueError):
        publisher.publish(config, link / 'published', project_root=workspace,
                          validator=_fixture_validator,
                          runner=lambda *args, **kwargs: called.append(args))
    assert not called


@pytest.mark.parametrize("resource", [
    '<script src="https://example.invalid/library.js"></script>',
    '<img src="file:///E:/private/image.png">',
    '<img src="data:image/png;base64,AA==">',
    '<script src="//example.invalid/cdn.js"></script>',
    '<link rel="stylesheet" href="https://example.invalid/style.css">',
    '<img src="missing.png">',
    '<a href="topic.html#absent">Missing anchor</a>',
])
def test_html_dependency_or_anchor_failure_keeps_publication_partial(publisher, workspace, resource):
    config, cases = _configuration(workspace)

    def unsafe_html(command, **kwargs):
        result = _simulated_runner(command, **kwargs)
        if command[0] == 'fixture-html':
            _write(Path(command[1]) / 'index.html', '<html><body>' + resource + '</body></html>')
        return result

    report = publisher.publish(config, workspace / 'local/html-failure', project_root=workspace,
                               validator=_fixture_validator, runner=unsafe_html)
    assert report['complete'] is False


@pytest.mark.parametrize("css", [
    '@import "https://example.invalid/theme.css";',
    'body { background: url(https://example.invalid/image.png); }',
    '@import "missing.css";',
])
def test_css_dependency_failure_cannot_claim_offline_html(publisher, workspace, css):
    config, cases = _configuration(workspace)

    def unsafe_css(command, **kwargs):
        result = _simulated_runner(command, **kwargs)
        if command[0] == 'fixture-html':
            _write(Path(command[1]) / 'style.css', css)
        return result

    report = publisher.publish(config, workspace / 'local/css-failure', project_root=workspace,
                               validator=_fixture_validator, runner=unsafe_css)
    assert report['complete'] is False


def test_tool_exit_zero_without_expected_product_is_failure(publisher, workspace):
    config, cases = _configuration(workspace)

    def empty_success(command, **kwargs):
        return SimpleNamespace(returncode=0, stdout='No artifact written by this fixture', stderr='')

    output = workspace / 'local/empty-products'
    report = publisher.publish(config, output, project_root=workspace,
                               validator=_fixture_validator, runner=empty_success)
    assert report['complete'] is False
    assert (output / 'fr/man/man1/gar.1').is_file()


def test_low_disk_skips_external_tools_but_keeps_terminal_sources(publisher, workspace, monkeypatch):
    config, cases = _configuration(workspace)
    monkeypatch.setattr(publisher.shutil, 'disk_usage', lambda path: SimpleNamespace(
        total=1024**3, used=512 * 1024**2 + 1, free=512 * 1024**2 - 1))
    called = []
    output = workspace / 'local/low-disk'
    report = publisher.publish(config, output, project_root=workspace,
                               validator=_fixture_validator,
                               runner=lambda *args, **kwargs: called.append(args))
    assert report['complete'] is False
    assert not called
    for language in ['fr', 'en']:
        assert (output / language / 'man/man1/gar.1').is_file()
        assert (output / language / 'info/gar.texi').is_file()
        assert report['languages'][language]['formats']['man']['generated'] is True
        assert report['languages'][language]['formats']['info']['generated'] is False


def test_publication_source_changed_after_collection_is_not_complete(publisher, workspace):
    config, cases = _configuration(workspace)
    changed = False

    def modify_source(command, **kwargs):
        nonlocal changed
        if not changed:
            topic = cases['fr']['topic']
            _write(topic, topic.read_text(encoding='utf-8') + '\n<!-- changed by fixture -->')
            changed = True
        return _simulated_runner(command, **kwargs)

    report = publisher.publish(config, workspace / 'local/changed-source', project_root=workspace,
                               validator=_fixture_validator, runner=modify_source)
    assert report['complete'] is False


@pytest.mark.skipif(os.name != 'nt', reason='Windows-to-WSL placeholder conversion')
def test_wsl_converts_placeholder_paths_not_literal_command_prefix(publisher, workspace):
    config, cases = _configuration(workspace)
    data = json.loads(config.read_text(encoding='utf-8'))
    data['path_styles']['info'] = 'wsl'
    data['commands']['info'] = ['C:/fictional-tool-prefix.exe', '{info}', '{lang}']
    _write(config, json.dumps(data))
    observed = []

    def capture(command, **kwargs):
        if command[0] == 'C:/fictional-tool-prefix.exe':
            observed.append(command)
            raise FileNotFoundError('Simulated tool; no executable is probed')
        return _simulated_runner(command, **kwargs)

    publisher.publish(config, workspace / 'local/wsl-conversion', project_root=workspace,
                      validator=_fixture_validator, runner=capture)
    assert len(observed) == 2
    assert all(command[0] == 'C:/fictional-tool-prefix.exe' for command in observed)
    assert all(command[1].startswith('/mnt/') for command in observed)


def test_each_public_cli_command_executes_on_fictional_workshops(workspace, offline, capsys):
    """FR : Vrais calculs, pas des aides. EN: Real calculations, not help calls."""
    from gar.cli import main

    # FR : Les générateurs existants sont exécutés sans les modifier.
    # EN: Execute existing generators without modifying their recipes.
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
    generators = [
        ("examples/make_demo.py", "basic"),
        ("examples/make_workset_demo.py", "selection"),
        ("examples/make_gaia_frames_demo.py", "gaia"),
        ("examples/make_moving_demo.py", "moving"),
        ("examples/make_archive_demo.py", "archive"),
    ]
    preparation = []
    for script, folder in generators:
        command = [sys.executable, str(ROOT / script), str(workspace / folder)]
        run = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, timeout=120)
        preparation.append({"command": command, "exit_code": run.returncode,
                            "stdout": run.stdout, "stderr": run.stderr})
        assert run.returncode == 0, run.stderr
    input_hashes = _snapshot(workspace)
    p = lambda name: str(workspace / name)
    calls = [
        (["inventory", p("basic"), "--output", p("inventory")], 0, "inventory/manifest.json"),
        (["sessions", p("inventory/manifest.json"), "--output", p("sessions")], 2, "sessions/sessions.json"),
        (["timing", p("inventory/manifest.json"), "--output", p("timing")], 2, "timing/timing.json"),
        (["wcs", p("inventory/manifest.json"), "--output", p("wcs")], 2, "wcs/wcs.json"),
        (["workset", p("selection/selection.json"), "--output", p("workset")], 0, "workset/workset.json"),
        (["astrometry", p("gaia/workset.json"), "--file-index", "4", "--catalog", p("gaia/catalog.csv"),
          "--output", p("astrometry")], 0, "astrometry/astrometry.json"),
        (["register", p("gaia/workset.json"), "--reference-index", "4", "--frame-indices", "1", "2", "3",
          "--output", p("registration")], 0, "registration/registration.json"),
        (["gaia-frames", p("gaia/workset.json"), "--registration", p("registration/registration.json"),
          "--catalog", p("gaia/catalog.csv"), "--output", p("gaia-report")], 0, "gaia-report/gaia-frames.json"),
        (["time-evidence", p("workset/workset.json"), "--output", p("time-evidence")], 2, "time-evidence/time-evidence.json"),
        (["moving-synthetic", p("moving/manifest.json"), "--truth", p("moving/truth.json"),
          "--output", p("moving-report")], 0, "moving-report/moving.json"),
        (["archive-survey", p("archive/development/inventory.json"), "--workset", p("archive/development/workset.json"),
          "--output", p("archive-report")], 0, "archive-report/survey.json"),
        (["archive-gallery", p("archive-report/survey.json"), "--output", p("archive-gallery"),
          "--media-limit", "1"], 0, "archive-gallery/gallery.json"),
    ]
    observed = []
    for arguments, expected_code, result_path in calls:
        capsys.readouterr()
        code = main(arguments)
        captured = capsys.readouterr()
        result = workspace / result_path
        observed.append({"arguments": arguments, "exit_code": code, "expected_exit_code": expected_code,
                         "stdout": captured.out, "stderr": captured.err,
                         "result": str(result), "result_exists": result.exists(),
                         "result_sha256": _sha(result) if result.exists() else None})
        _write(workspace / "local/cli-execution-proof.json", json.dumps({
            "input_kind": "entirely_synthetic_workshops", "invocation": "gar.cli.main, genuine dispatch and algorithms",
            "preparation": preparation, "calls": observed,
            "scientific_validation": False}, ensure_ascii=False, indent=2))
        assert code == expected_code, observed[-1]
        assert result.is_file(), observed[-1]
    assert len({row["arguments"][0] for row in observed}) == 12
    for relative, digest in input_hashes.items():
        assert _sha(workspace / relative) == digest
