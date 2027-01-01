# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Provenance native et refus avant calcul.
EN: Native provenance and refusals before calculation; no real data or fits.
"""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

import pytest

BASE = Path(__file__).parents[1]


def load(name, path):
    """FR : Charger un exemple local. EN: Load a local example."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner = load('precap_runner', BASE / 'examples/run_precap_capacity.py')
fixture = load('precap_fixture', BASE / 'tests/test_precap_capacity.py')


def prepare(tmp_path, monkeypatch):
    """FR : Chaîne fictive complète avec huit catalogues ordonnés.
    EN: Complete fictional chain with eight ordered catalogues. Source-pin
    files are hash fixtures; analysis still uses the actual imported module.
    """
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    local = tmp_path / 'local'
    local.mkdir()
    pins = {}
    for name in runner.SOURCES:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('# synthetic pin fixture\n')
        pins[name] = runner.digest(path)
    p6 = {k: v for k, v in pins.items() if k != 'src/gar/precap_capacity.py'}
    p5 = {k: v for k, v in p6.items() if k != 'src/gar/vote_feasibility.py'}
    p4 = {k: v for k, v in p5.items() if k != 'src/gar/triangle_budget_trace.py'}
    cats, old, trace, feas = fixture.report_fixture()
    for epoch in range(3, 8):
        cats.append(dict(shape=[1000, 1000], catalogue=[]))
        old['epochs'].append(dict(epoch=epoch, status='blocked_catalogue_count'))
        trace['epochs'].append(dict(epoch=epoch, status='not_traced_no_saved_matrix'))
        feas['epochs'].append(dict(epoch=epoch, status='not_analyzed_no_saved_matrix'))
    files = {kind: local / (kind + '.json') for kind in runner.KINDS}
    def write(kind, value):
        files[kind].write_text(json.dumps(value) + '\n', encoding='utf-8')
    write('catalogues', dict(schema='gar-reg02-results-1', complete=True,
          epochs=[dict(epoch=i, local=c) for i, c in enumerate(cats)]))
    old['source_pins'] = p4
    write('previous', old)
    write('trace_provenance', dict(source_pins=p5, catalogues_sha256=runner.digest(files['catalogues']),
                                  previous_sha256=runner.digest(files['previous'])))
    trace.update(source_pins=p5, manifest_sha256=runner.digest(files['trace_provenance']))
    write('trace', trace)
    write('feasibility_provenance', dict(source_pins=p6,
          **{k + '_sha256': runner.digest(files[k]) for k in ('catalogues', 'previous', 'trace')},
          provenance_sha256=runner.digest(files['trace_provenance'])))
    feas.update(source_pins=p6, manifest_sha256=runner.digest(files['feasibility_provenance']))
    write('feasibility', feas)
    plan = dict(schema='gar-reg07-input-1', source_pins=pins)
    for kind, path in files.items():
        plan[kind + '_path'] = str(path)
        plan[kind + '_sha256'] = runner.digest(path)
    manifest = local / 'plan.json'
    manifest.write_text(json.dumps(plan), encoding='utf-8')
    return manifest, local / 'out', plan, files


def test_complete_native_synthetic_chain_without_fit(tmp_path, monkeypatch):
    manifest, output, plan, files = prepare(tmp_path, monkeypatch)
    before = {k: f.read_bytes() for k, f in files.items()}
    with patch('numpy.linalg.svd', side_effect=AssertionError('no fit')):
        result = runner.run(manifest, runner.digest(manifest), output)
    assert result['status'] == 'diagnostic_complete'
    assert result['inputs_unchanged'] and not result['fit_performed']
    assert result['epochs'][1]['diagnosis']['before_certificate']['cardinality'] == 3
    assert before == {k: f.read_bytes() for k, f in files.items()}
    assert json.loads((output / 'result.json').read_text('utf-8')) == result


@pytest.mark.parametrize('case', [
    'manifest_hash', 'manifest_size', 'existing_output', 'outside', 'source_pins',
    'source_changed', 'catalogues_hash', 'previous_hash', 'trace_hash',
    'trace_provenance_hash', 'feasibility_hash', 'feasibility_provenance_hash',
    'report_size', 'count', 'order', 'trace_chain', 'feasibility_chain', 'nested_chain'])
def test_refuse_before_diagnosis(tmp_path, monkeypatch, case):
    manifest, output, plan, files = prepare(tmp_path, monkeypatch)
    def replace(kind, update):
        data = json.loads(files[kind].read_text('utf-8'))
        update(data)
        files[kind].write_text(json.dumps(data), encoding='utf-8')
        plan[kind + '_sha256'] = runner.digest(files[kind])
    if case == 'existing_output':
        output.mkdir()
    elif case == 'outside':
        plan['catalogues_path'] = str(tmp_path / 'outside.json')
    elif case == 'source_pins':
        plan['source_pins'] = {}
    elif case == 'source_changed':
        (tmp_path / 'src/gar/precap_capacity.py').write_text('changed')
    elif case == 'report_size':
        files['catalogues'].write_bytes(b' ' * (4 * 1024 * 1024 + 1))
        plan['catalogues_sha256'] = runner.digest(files['catalogues'])
    elif case in ('count', 'order'):
        replace('catalogues', lambda d: d['epochs'].pop() if case == 'count' else d['epochs'].reverse())
        # FR : Refaire les liens pour atteindre le contrôle de l'ordre.
        # EN: Refresh links to reach the ordering check rather than a hash refusal.
        replace('trace_provenance', lambda d: d.update(catalogues_sha256=plan['catalogues_sha256']))
        replace('trace', lambda d: d.update(manifest_sha256=plan['trace_provenance_sha256']))
        replace('feasibility_provenance', lambda d: d.update(
            catalogues_sha256=plan['catalogues_sha256'], trace_sha256=plan['trace_sha256'],
            provenance_sha256=plan['trace_provenance_sha256']))
        replace('feasibility', lambda d: d.update(manifest_sha256=plan['feasibility_provenance_sha256']))
    elif case == 'trace_chain':
        replace('trace', lambda d: d.update(manifest_sha256='wrong'))
    elif case == 'feasibility_chain':
        replace('feasibility', lambda d: d.update(manifest_sha256='wrong'))
    elif case == 'nested_chain':
        replace('feasibility_provenance', lambda d: d.update(provenance_sha256='wrong'))
        replace('feasibility', lambda d: d.update(manifest_sha256=plan['feasibility_provenance_sha256']))
    elif case.endswith('_hash') and case != 'manifest_hash':
        plan[case[:-5] + '_sha256'] = '0' * 64
    manifest.write_text(json.dumps(plan), encoding='utf-8')
    if case == 'manifest_size':
        manifest.write_bytes(b' ' * (1024 * 1024 + 1))
    expected = '0' * 64 if case == 'manifest_hash' else runner.digest(manifest)
    with patch.object(runner, 'diagnose_catalogues', side_effect=AssertionError('no calculation')):
        with pytest.raises(ValueError):
            runner.run(manifest, expected, output)
    assert not output.exists() or case == 'existing_output'


def test_post_diagnosis_input_mutation_blocks_publication(tmp_path, monkeypatch):
    manifest, output, plan, files = prepare(tmp_path, monkeypatch)
    actual = runner.diagnose_catalogues
    def changed(*args):
        result = actual(*args)
        files['catalogues'].write_text('{}')
        return result
    monkeypatch.setattr(runner, 'diagnose_catalogues', changed)
    with pytest.raises(ValueError):
        runner.run(manifest, runner.digest(manifest), output)
    assert not output.exists()
