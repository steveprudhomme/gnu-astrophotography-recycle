# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier l'algèbre H3 avec des registres JSON entièrement fictifs.
EN: Check H3 algebra against wholly fabricated JSON ledgers.

The independent D11 test fixture supplies declared decisions only. No demo,
archived report, pixel, native numerical library or fitting engine is used.
"""

import ast
import builtins
import copy
import hashlib
import importlib.util
import io
import json
import math
import os
from pathlib import Path
import sys
import unittest
from unittest import mock
import uuid


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'examples/audit_stellar_noise_branches.py'
FIXTURE_SOURCE = ROOT / 'tests/test_stellar_parity_refusals.py'
FIXTURE_SHA = '39665767e7b6ec108de914cd1a48970231214977bee31f5951461fef1a9138e1'
D11_SHA = 'a2b6ca4a7080546623a24cf84d0810121b91d51663e6dfc1486821c3393184bf'
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d13-control/tests')))
NATIVE = ('numpy', 'scipy', 'astropy', 'photutils', 'PIL')
GROUPS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
LABELS = ('F1', 'F2', 'F3', 'C1', 'C2')
VARIANTS = ('primary', 'radius_10', 'radius_14', 'dilated_mask', 'constant_background')


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _module(path, prefix):
    spec = importlib.util.spec_from_file_location(prefix + uuid.uuid4().hex, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _save(path, document):
    Path(path).write_text(json.dumps(document, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def _iter_cases(document):
    for frame in document['frames']:
        for label in LABELS:
            for group in frame['profiles'][label]['groups']:
                for case in group['cases']:
                    yield frame['epoch'], label, group, case


def _fixture(legacy):
    """FR : Enrichir 800 déclarations indépendantes, sans appeler la démo.
    EN: Enrich 800 independent declarations without calling the public demo.
    Covariances and prerequisites are bookkeeping values, not fitted results.
    """
    document = legacy._fixture()
    for index, (_, _, group, case) in enumerate(_iter_cases(document)):
        ratio = (.0625, 1., 4.)[index % 3]
        dimension = 7 if case['case_id'] == 'constant_background' else 9
        group['background_proxy'] = dict(noise_proxy_adu=8., median_adu=1234.)
        case.update(weighted_rss=100. * ratio, degrees_of_freedom=100,
                    weighted_rss_per_dof=ratio, nonlinear_success=True, conditional_covariance=True,
                    full_parameter_count=dimension, full_jacobian_rank=dimension,
                    normalised_jacobian_condition=2.,
                    nonlinear_active_bounds=[0] * 5,
                    linear_active_bounds=[0] * (2 if dimension == 7 else 4),
                    formal_parameter_covariance=[[(.0144 if i == 0 else .0225 if i == 1 else .04)
                                                  if i == j else 0. for j in range(dimension)]
                                                 for i in range(dimension)])
    return document


def _case(document, index=0):
    return list(_iter_cases(document))[index][3]


class NoiseBranchTests(unittest.TestCase):
    """FR : Conserver les témoins et sorties sous un nouveau dossier local.
    EN: Retain fixtures and outputs in a new local folder for each test.
    Native imports and network calls fail before they can perform any work.
    """

    def setUp(self):
        self.base = PRIVATE / uuid.uuid4().hex
        (self.base / 'local').mkdir(parents=True)
        env = mock.patch.dict(os.environ, {'GAR_BENCHMARK_BASE': str(self.base)})
        env.start()
        self.addCleanup(env.stop)
        original_import = builtins.__import__

        def guarded_import(name, *args, **kwargs):
            if name.split('.')[0] in NATIVE:
                raise AssertionError('Native numerical import forbidden: ' + name)
            return original_import(name, *args, **kwargs)

        imports = mock.patch('builtins.__import__', side_effect=guarded_import)
        imports.start()
        self.addCleanup(imports.stop)
        for target in ('socket.socket.connect', 'socket.create_connection', 'socket.getaddrinfo'):
            guard = mock.patch(target, side_effect=AssertionError('Network forbidden in JSON-only tests'))
            guard.start()
            self.addCleanup(guard.stop)
        self.assertEqual(_sha(FIXTURE_SOURCE), FIXTURE_SHA)
        self.legacy = _module(FIXTURE_SOURCE, '_independent_d11_fixture_')
        self.driver = _module(SCRIPT, '_noise_audit_')
        self.document = _fixture(self.legacy)
        self.input = self.base / 'local' / 'declared.json'
        self.output = self.base / 'local' / 'audit'

    def audit(self, document=None, output=None):
        _save(self.input, self.document if document is None else document)
        return self.driver.audit(self.input, expected_sha=_sha(self.input),
                                 output=self.output if output is None else output)

    def reject(self, document):
        _save(self.input, document)
        with self.assertRaises((ValueError, OSError, TypeError)):
            self.driver.audit(self.input, expected_sha=_sha(self.input),
                              output=self.base / 'local' / ('rejected-' + uuid.uuid4().hex))

    def test_full_ledger_branches_factors_and_recorded_decisions_are_preserved(self):
        result = self.audit()
        self.assertEqual(result['schema'], 'gar-stellar-noise-branch-audit-1')
        self.assertTrue(result['complete'])
        self.assertEqual(result['exit_code'], 0)
        self.assertEqual(len(result['rows']), 800)
        self.assertEqual(result['counts']['variant_states'], 800)
        self.assertEqual(result['counts']['branches'], dict(proxy=267, boundary=267, residual_floor=266))
        self.assertEqual(result['counts']['prerequisite_statuses'], dict(met=4000, not_met=0, unknown=0))
        for flag in ('criteria_reevaluated', 'pixels_read', 'fit_performed', 'embedded_paths_followed',
                     'covariance_recomputed', 'fixed_optimum_verified', 'physical_cause_inferred',
                     'absolute_uncertainty_inferred'):
            self.assertFalse(result[flag], flag)
        self.assertTrue(result['recorded_decisions_authoritative'])
        self.assertEqual(result['source_profile']['d11_sha256'], D11_SHA)
        self.assertEqual(result['source_profile_after'], result['source_profile'])
        expected_factors = {
            .0625: ('proxy', [.25, 1., 4.]),
            1.: ('boundary', [1., 1., 4.]),
            4.: ('residual_floor', [1., 1., 1.]),
        }
        for row, (epoch, label, group, case) in zip(result['rows'], _iter_cases(self.document)):
            self.assertEqual((row['epoch'], row['label'], row['group_id'], row['case_id']),
                             (epoch, label, group['group_id'], case['case_id']))
            self.assertEqual(row['recorded_status'], case['status'])
            self.assertEqual(row['recorded_accepted'], case['accepted'])
            self.assertEqual(row['recorded_refusal_reasons'], case['refusal_reasons'])
            self.assertEqual(row['audit_state'], 'classified')
            branch, factors = expected_factors[case['weighted_rss_per_dof']]
            self.assertEqual(row['branch'], branch)
            self.assertEqual([p['noise_factor'] for p in row['conditional_predictions']], [.5, 1., 2.])
            self.assertEqual([p['covariance_factor'] for p in row['conditional_predictions']], factors)
            for prediction, factor in zip(row['conditional_predictions'], factors):
                self.assertAlmostEqual(prediction['standard_error_factor'], math.sqrt(factor), places=14)
            self.assertFalse(row['fixed_optimum_verified'])
            self.assertTrue(all(item['status'] == 'met' for item in row['numerical_prerequisites'].values()))
            self.assertEqual(row['prediction_applicability'], 'recorded_prerequisites_met')
            self.assertFalse(row['covariance_relation_verified'])
        self.assertEqual(json.loads((self.output / 'audit.json').read_text(encoding='utf-8')), result)
        for name in ('audit.json', 'report.md', 'branches.svg'):
            self.assertTrue((self.output / name).is_file())

    def test_missing_fields_are_not_zero_and_zero_rss_is_valid(self):
        cases = [_case(self.document, index) for index in range(3)]
        cases[0].pop('weighted_rss')
        cases[1]['weighted_rss'] = None
        cases[2].update(weighted_rss=0., weighted_rss_per_dof=0.)
        rows = self.audit()['rows']
        for row in rows[:2]:
            self.assertEqual(row['audit_state'], 'missing_fields')
            self.assertIn('weighted_rss', row['missing_fields'])
            self.assertIsNone(row['weighted_rss'])
            self.assertIsNone(row['branch'])
            self.assertFalse(row['conditional_predictions'])
        self.assertEqual(rows[0]['field_presence']['weighted_rss'], 'missing')
        self.assertEqual(rows[1]['field_presence']['weighted_rss'], 'null')
        self.assertEqual(rows[2]['audit_state'], 'classified')
        self.assertEqual(rows[2]['weighted_rss'], 0.)
        self.assertEqual(rows[2]['branch'], 'proxy')
        self.assertEqual([p['covariance_factor'] for p in rows[2]['conditional_predictions']], [.25, 1., 4.])

    def test_missing_group_noise_preserves_five_unknown_states(self):
        group = next(_iter_cases(self.document))[2]
        group.pop('background_proxy')
        rows = self.audit()['rows']
        self.assertTrue(all(r['audit_state'] == 'missing_fields' for r in rows[:5]))
        self.assertTrue(all(r['noise_proxy_adu'] is None for r in rows[:5]))
        self.assertEqual(rows[5]['audit_state'], 'classified')

    def test_exact_boundary_is_not_reclassified_by_consistency_tolerance(self):
        # FR : La tolérance vérifie le quotient ; elle ne déplace pas la frontière.
        # EN: The tolerance checks the quotient; it does not move the branch boundary.
        for index, ratio in enumerate((1. - 1e-12, 1., 1. + 1e-12)):
            _case(self.document, index).update(weighted_rss=100. * ratio, weighted_rss_per_dof=ratio)
        self.assertEqual([r['branch'] for r in self.audit()['rows'][:3]],
                         ['proxy', 'boundary', 'residual_floor'])

    def test_ratio_consistency_accepts_roundoff_but_rejects_disagreement(self):
        case = _case(self.document)
        case.update(weighted_rss=100., weighted_rss_per_dof=1. + 5e-10)
        self.assertEqual(self.audit()['rows'][0]['branch'], 'residual_floor')
        case['weighted_rss_per_dof'] = 1. + 1e-7
        self.reject(self.document)

    def test_present_invalid_core_values_are_technical_errors(self):
        for field, values in {
                'weighted_rss': [-1., True, '0', [], {}],
                'degrees_of_freedom': [0, -1, True, 1.5, '100'],
                'weighted_rss_per_dof': [-.1, False, '1', []]}.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    document = copy.deepcopy(self.document)
                    _case(document)[field] = value
                    self.reject(document)
        for value in (0., -1., True, '8', []):
            with self.subTest(noise=value):
                document = copy.deepcopy(self.document)
                next(_iter_cases(document))[2]['background_proxy']['noise_proxy_adu'] = value
                self.reject(document)

    def test_numerical_prerequisites_unknown_and_not_met_are_not_admissions(self):
        absent, failed = _case(self.document), _case(self.document, 1)
        for key in ('nonlinear_success', 'full_parameter_count', 'full_jacobian_rank',
                    'normalised_jacobian_condition',
                    'formal_parameter_covariance', 'linear_active_bounds', 'nonlinear_active_bounds'):
            absent.pop(key)
        failed.update(nonlinear_success=False, full_jacobian_rank=8,
                      normalised_jacobian_condition=1e9, nonlinear_active_bounds=[1, 0, 0, 0, 0],
                      formal_parameter_covariance=None)
        rows = self.audit()['rows']
        self.assertTrue(all(x['status'] == 'unknown' for x in rows[0]['numerical_prerequisites'].values()))
        for key in ('convergence', 'rank', 'condition', 'bounds'):
            self.assertEqual(rows[1]['numerical_prerequisites'][key]['status'], 'not_met')
        self.assertEqual(rows[1]['numerical_prerequisites']['covariance_presence']['status'], 'unknown')
        self.assertTrue(all(row['recorded_accepted'] for row in rows[:2]))
        self.assertTrue(all(row['audit_state'] == 'classified' for row in rows[:2]))
        self.assertEqual(rows[0]['prediction_applicability'], 'unknown')
        self.assertEqual(rows[1]['prediction_applicability'], 'not_met')

    def test_absent_parameter_count_is_not_invented_for_rank_prerequisite(self):
        _case(self.document).pop('full_parameter_count')
        row = self.audit()['rows'][0]
        self.assertEqual(row['numerical_prerequisites']['rank']['status'], 'unknown')
        self.assertEqual(row['audit_state'], 'classified')

    def test_float_bound_serialization_preserves_exact_values_and_active_status(self):
        """FR : Les drapeaux flottants exacts conservent le sens du JSON historique.
        EN: Exact floating flags retain the historical JSON serialization meaning.
        Numeric representation must not alter decisions or round an active flag.
        """
        inactive, active = _case(self.document), _case(self.document, 1)
        inactive.update(linear_active_bounds=[0.0] * 4, nonlinear_active_bounds=[0.0] * 5)
        active.update(linear_active_bounds=[-1.0, 0.0, 0.0, 0.0],
                      nonlinear_active_bounds=[1.0, 0.0, 0.0, 0.0, 0.0])
        rows = self.audit()['rows']
        self.assertEqual(rows[0]['numerical_prerequisites']['bounds']['status'], 'met')
        self.assertEqual(rows[1]['numerical_prerequisites']['bounds']['status'], 'not_met')
        for row, case in zip(rows[:2], (inactive, active)):
            recorded = row['numerical_prerequisites']['bounds']
            for name in ('linear_active_bounds', 'nonlinear_active_bounds'):
                self.assertEqual(recorded[name], case[name])
                self.assertTrue(all(type(value) is float for value in recorded[name]))
            self.assertTrue(row['recorded_accepted'])
        self.assertEqual(rows[1]['prediction_applicability'], 'not_met')

    def test_bound_serialization_rejects_fractional_boolean_and_string_flags(self):
        for name in ('linear_active_bounds', 'nonlinear_active_bounds'):
            for invalid in (.25, -1.25, 1.0000000000000002, True, False, '0.0'):
                with self.subTest(field=name, invalid=invalid):
                    document = copy.deepcopy(self.document)
                    _case(document)[name][0] = invalid
                    self.reject(document)

    def test_present_malformed_numerical_prerequisites_are_rejected(self):
        for field, value in [('nonlinear_success', 1), ('full_jacobian_rank', '9'),
                             ('full_parameter_count', '9'), ('normalised_jacobian_condition', '2'),
                             ('linear_active_bounds', 'inactive'),
                             ('nonlinear_active_bounds', [0, 'bad', 0, 0, 0]),
                             ('formal_parameter_covariance', [['bad']])]:
            with self.subTest(field=field):
                document = copy.deepcopy(self.document)
                _case(document)[field] = value
                self.reject(document)

    def test_refused_and_four_unrun_states_keep_decisions_without_new_prediction(self):
        self.legacy._refuse(self.document, 0, 'F2', 'parity_01', 'primary', 'explicit_fixture_refusal')
        self.legacy._block_reference(self.document, 'parity_01')
        group = self.legacy._group(self.document, 0, 'F2', 'parity_01')
        for case in group['cases'][1:]:
            for key in ('weighted_rss', 'degrees_of_freedom', 'nonlinear_success', 'full_jacobian_rank',
                        'normalised_jacobian_condition', 'formal_parameter_covariance',
                        'linear_active_bounds', 'nonlinear_active_bounds'):
                case.pop(key)
        before = copy.deepcopy(self.document)
        rows = self.audit()['rows']
        skipped = [r for r in rows if r['audit_state'] == 'not_run']
        self.assertEqual(len(skipped), 4)
        for row in skipped:
            self.assertEqual(row['recorded_status'], 'not_run_primary_refused')
            self.assertFalse(row['recorded_accepted'])
            self.assertEqual(row['recorded_refusal_reasons'], ['primary_refused'])
            self.assertIsNone(row['branch'])
            self.assertFalse(row['conditional_predictions'])
        refused = [r for r in rows if r['recorded_status'] == 'refused']
        self.assertEqual(len(refused), 1)
        self.assertEqual(refused[0]['recorded_refusal_reasons'], ['explicit_fixture_refusal'])
        self.assertEqual(self.document, before)

    def test_invalid_present_number_is_rejected_even_in_an_unrun_state(self):
        self.legacy._refuse(self.document, 0, 'F2', 'parity_01', 'primary', 'explicit_fixture_refusal')
        self.legacy._block_reference(self.document, 'parity_01')
        self.legacy._group(self.document, 0, 'F2', 'parity_01')['cases'][1]['weighted_rss'] = -1.
        self.reject(self.document)

    def test_nonconditional_covariance_is_an_unmet_prerequisite(self):
        _case(self.document)['conditional_covariance'] = False
        row = self.audit()['rows'][0]
        self.assertEqual(row['numerical_prerequisites']['covariance_presence']['status'], 'not_met')
        self.assertEqual(row['prediction_applicability'], 'not_met')
        self.assertFalse(row['covariance_relation_verified'])
        self.assertTrue(row['recorded_accepted'])

    def test_input_bytes_and_historical_metadata_are_unchanged(self):
        _save(self.input, self.document)
        before = self.input.read_bytes()
        result = self.driver.audit(self.input, expected_sha=_sha(self.input), output=self.output)
        self.assertTrue(result['complete'])
        self.assertEqual(self.input.read_bytes(), before)
        self.assertEqual(self.document['source_profile']['package_version'], '0.17.0a15')

    def test_declared_scalar_controls_match_both_analytic_branches(self):
        controls = self.audit()['algebra_controls']
        self.assertEqual(len(controls), 2)
        for row, proxy, expected in zip(controls, (1., 8.), ([4., 4., 4.], [16., 64., 256.])):
            self.assertEqual(row['baseline_noise_proxy'], proxy)
            self.assertEqual(row['algebraic_covariances'], expected)
            self.assertEqual(row['expected_covariances'], expected)
            self.assertTrue(row['answers_match'])
            self.assertFalse(row['fit_performed'])

    def test_embedded_paths_are_inert_and_native_imports_network_forbidden(self):
        _save(self.input, self.document)
        originals = builtins.open, io.open
        opened = []

        def guard(original):
            def checked(path, *args, **kwargs):
                if not isinstance(path, int):
                    text = os.fspath(path).lower()
                    self.assertFalse(text.endswith(('.fit', '.fits', '.fts', '.npy')))
                    for bait in ('usb_never_open', 'unreachable.invalid', 'no-network.invalid'):
                        self.assertNotIn(bait, text)
                    opened.append(Path(path))
                return original(path, *args, **kwargs)
            return checked

        with mock.patch('builtins.open', side_effect=guard(originals[0])), \
                mock.patch('io.open', side_effect=guard(originals[1])):
            self.assertTrue(self.driver.audit(self.input, expected_sha=_sha(self.input),
                                              output=self.output)['complete'])
        self.assertIn(self.input, opened)

    def test_duplicate_keys_and_nonfinite_json_are_technical_errors(self):
        text = json.dumps(self.document)
        for prefix in ['"schema":"duplicate",', *['"unused":' + x + ','
                                                    for x in ('NaN', 'Infinity', '-Infinity', '1e999')]]:
            with self.subTest(prefix=prefix):
                self.input.write_text('{' + prefix + text[1:], encoding='utf-8')
                with self.assertRaises((ValueError, OSError)):
                    self.driver.audit(self.input, expected_sha=_sha(self.input),
                                      output=self.base / 'local' / ('json-' + uuid.uuid4().hex))

    def test_incomplete_input_and_historical_source_mismatch_are_rejected(self):
        faults = [lambda d: d.update(complete=False), lambda d: d.update(products_valid=False),
                  lambda d: d['frames'].pop(), lambda d: d['frames'][0]['profiles'].pop('C2'),
                  lambda d: next(_iter_cases(d))[2]['cases'].pop(),
                  lambda d: d['source_profile_after'].update(historical_test_source='0' * 64)]
        for index, fault in enumerate(faults):
            with self.subTest(fault=index):
                document = copy.deepcopy(self.document)
                fault(document)
                self.reject(document)

    def test_forged_d10_transitive_provenance_is_rejected(self):
        # FR : Une fausse filiation est déclarée ; aucun ancien rapport n'est lu.
        # EN: Declare forged provenance without opening any historical report.
        document = copy.deepcopy(self.document)
        provenance = dict(driver_sha256='0' * 64, package_version='0.17.0a15',
                          pipeline_profile=dict(sources={
                              'examples/guided_stellar_prf_by_parity.py': '0' * 64,
                              'examples/register_stellar_parities.py': '0' * 64}))
        document.update(schema='gar-stellar-parity-fits-measurement-1', input_kind='synthetic',
                        source_profile=provenance, source_profile_after=copy.deepcopy(provenance))
        self.reject(document)

    def test_wrong_digest_paths_and_existing_output_are_rejected(self):
        _save(self.input, self.document)
        for digest in ('0' * 64, 'z' * 64, '', 'ab'):
            with self.subTest(digest=digest), self.assertRaises((ValueError, OSError)):
                self.driver.audit(self.input, expected_sha=digest,
                                  output=self.base / 'local' / ('hash-' + uuid.uuid4().hex))
        self.output.mkdir()
        marker = self.output / 'preserve.txt'
        marker.write_text('unchanged\n', encoding='utf-8')
        for output in (self.output, self.base / 'outside', self.base / 'local' / '..' / 'escape'):
            with self.subTest(output=output), self.assertRaises((ValueError, OSError)):
                self.driver.audit(self.input, expected_sha=_sha(self.input), output=output)
        self.assertEqual(marker.read_text(encoding='utf-8'), 'unchanged\n')
        bad_input = self.base / 'local' / 'named.txt'
        bad_input.write_bytes(self.input.read_bytes())
        with self.assertRaises((ValueError, OSError)):
            self.driver.audit(bad_input, expected_sha=_sha(bad_input),
                              output=self.base / 'local' / 'non-json')

    def test_non_json_argument_is_rejected_before_any_body_read(self):
        """FR : Le suffixe doit bloquer la lecture, y compris le hachage.
        EN: The suffix must block reading, including any preliminary hashing.
        Image/array baits do not exist; only the ordinary .bin sentinel is made.
        """
        for suffix in ('.fit', '.npy', '.bin'):
            bait = self.base / 'local' / ('never-read' + suffix)
            if suffix == '.bin':
                bait.write_bytes(b'not an image; do not read')
            original_open, original_io = builtins.open, io.open

            def guard(original):
                def checked(path, *args, **kwargs):
                    if not isinstance(path, int):
                        self.assertNotEqual(Path(path), bait, 'Non-JSON argument body was opened')
                    return original(path, *args, **kwargs)
                return checked

            with self.subTest(suffix=suffix), \
                    mock.patch('builtins.open', side_effect=guard(original_open)), \
                    mock.patch('io.open', side_effect=guard(original_io)), \
                    self.assertRaises(ValueError):
                self.driver.audit(bait, expected_sha='0' * 64,
                                  output=self.base / 'local' / ('suffix-' + uuid.uuid4().hex))

    def test_symlink_input_and_output_are_rejected_without_following(self):
        _save(self.input, self.document)
        linked = self.base / 'local' / 'linked.json'
        target = self.base / 'local' / 'target'
        target.mkdir()
        parent = self.base / 'local' / 'linked-parent'
        try:
            linked.symlink_to(self.input)
            parent.symlink_to(target, target_is_directory=True)
        except (OSError, NotImplementedError) as exc:
            self.skipTest('Symlink unavailable: ' + str(exc))
        for source, output in ((linked, self.output), (self.input, parent / 'audit')):
            with self.subTest(source=source), self.assertRaises((ValueError, OSError)):
                self.driver.audit(source, expected_sha=_sha(self.input), output=output)
        self.assertEqual(list(target.iterdir()), [])

    def test_cli_invalid_digest_returns_two(self):
        _save(self.input, self.document)
        with mock.patch('sys.stderr', new_callable=io.StringIO):
            code = self.driver.main(['audit', str(self.input), '--expected-sha', '0' * 64,
                                     '--output', str(self.output)])
        self.assertEqual(code, 2)

    def test_source_change_invalidates_output_instead_of_completing_audit(self):
        """FR : Simuler une empreinte modifiée sans toucher aux sources figées.
        EN: Simulate a changed fingerprint without editing frozen sources.
        A partial directory must retain an explicit technical-failure record.
        """
        _save(self.input, self.document)
        source = self.driver._source_profile()
        changed = dict(source, test_changed_source='changed-after-validation')
        with mock.patch.object(self.driver, '_source_profile', side_effect=[source, changed]), \
                self.assertRaises((ValueError, OSError)):
            self.driver.audit(self.input, expected_sha=_sha(self.input), output=self.output)
        if self.output.exists():
            failure = json.loads((self.output / 'failure.json').read_text(encoding='utf-8'))
            self.assertFalse(failure['complete'])
            self.assertFalse(failure['products_valid'])
            self.assertEqual(failure['exit_code'], 2)

    def test_input_change_during_report_write_is_not_a_complete_audit(self):
        _save(self.input, self.document)
        expected = _sha(self.input)
        parent = self.driver._parent()
        original_write = parent._write

        def write_then_change(path, *args, **kwargs):
            result = original_write(path, *args, **kwargs)
            if Path(path).name == 'report.md':
                with self.input.open('a', encoding='utf-8') as stream:
                    stream.write(' ')
            return result

        with mock.patch.object(parent, '_write', side_effect=write_then_change), \
                self.assertRaises((ValueError, OSError)):
            self.driver.audit(self.input, expected_sha=expected, output=self.output)
        self.assertNotEqual(_sha(self.input), expected)
        failure = json.loads((self.output / 'failure.json').read_text(encoding='utf-8'))
        self.assertFalse(failure['complete'])
        self.assertFalse(failure['products_valid'])
        self.assertEqual(failure['exit_code'], 2)

    def test_changed_d11_pin_prevents_parent_import(self):
        self.assertIsNone(self.driver._PARENT)
        with mock.patch.object(self.driver, 'D11_SHA256', '0' * 64), \
                self.assertRaises(ValueError):
            self.audit()
        self.assertIsNone(self.driver._PARENT)

    def test_input_change_during_final_json_write_invalidates_completion_marker(self):
        """FR : Un changement pendant la dernière écriture invalide aussi le JSON.
        EN: A change during the final write must also invalidate the JSON marker.
        The test changes only its own fictional input and retains partial evidence.
        """
        _save(self.input, self.document)
        expected = _sha(self.input)
        parent = self.driver._parent()
        original_write = parent._write

        def write_then_change(path, *args, **kwargs):
            result = original_write(path, *args, **kwargs)
            if Path(path).name == 'audit.json':
                with self.input.open('a', encoding='utf-8') as stream:
                    stream.write(' ')
            return result

        with mock.patch.object(parent, '_write', side_effect=write_then_change), \
                self.assertRaises((ValueError, OSError)):
            self.driver.audit(self.input, expected_sha=expected, output=self.output)
        for name in ('audit.json', 'failure.json'):
            row = json.loads((self.output / name).read_text(encoding='utf-8'))
            self.assertFalse(row['complete'], name)
            self.assertFalse(row['products_valid'], name)
            self.assertEqual(row['exit_code'], 2, name)
    def test_source_uses_only_stdlib_imports_and_d11_pin_is_present(self):
        text = SCRIPT.read_text(encoding='utf-8')
        self.assertIn(D11_SHA, text)
        tree = ast.parse(text)
        for node in ast.walk(tree):
            modules = [x.name for x in node.names] if isinstance(node, ast.Import) else (
                [node.module] if isinstance(node, ast.ImportFrom) else [])
            for module in modules:
                self.assertIn(module.split('.')[0], sys.stdlib_module_names)
        self.assertIn('GPL-3.0-or-later', text)


if __name__ == '__main__':
    unittest.main()
