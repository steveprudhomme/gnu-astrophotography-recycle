# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier les refus de JSON fictifs, sans lire une image ou un ancien bilan.
EN: Check refusals in fabricated JSON ledgers, without images or archived reports.

The fixture below is independently written. It does not call the public demo,
the D9 reserve, a stellar fit, a registration engine, or a native library.
Its numbers represent declared decisions, not computed scientific results.
"""

import ast
import builtins
import copy
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import sys
import unittest
from unittest import mock
import uuid


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'examples/diagnose_stellar_parity_refusals.py'
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d11-control/tests')))
GROUPS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
LABELS = ('F1', 'F2', 'F3', 'C1', 'C2')
VARIANTS = ('primary', 'radius_10', 'radius_14', 'dilated_mask', 'constant_background')
NATIVE = ('numpy', 'scipy', 'astropy', 'photutils', 'PIL')
COUNTS = dict(frames=8, profiles=40, measurement_groups=160,
              variant_states=800, registration_groups=32)


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _save(path, document):
    Path(path).write_text(json.dumps(document, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def _profile(label_index, epoch):
    """FR : Cinq décisions par groupe, sans modèle ni bruit à réutiliser.
    EN: Five declared decisions per group; no reusable model or noise exists.
    Coordinates, finite metrics and covariances are bookkeeping fixtures only.
    """
    groups = []
    for q, group_id in enumerate(GROUPS):
        centre = [46.25 + 27 * label_index + .125 * q + .25 * epoch,
                  67.75 + 31 * label_index - .25 * q - .125 * epoch]
        cases = [dict(case_id=name, accepted=True, status='accepted', refusal_reasons=[],
                      centre_native_pixels=copy.deepcopy(centre),
                      formal_centre_covariance_pixels2=[[.0144, 0.], [0., .0225]],
                      centre_max_standard_error_pixels=.15,
                      weighted_rss_per_dof=1.7,
                      distance_from_primary_pixels=0. if name == 'primary' else .125)
                 for name in VARIANTS]
        groups.append(dict(group_id=group_id, parity_yx=[q // 2, q % 2], cases=cases,
                           accepted=True, status='accepted', refusal_reasons=[],
                           centre_native_pixels=copy.deepcopy(centre),
                           formal_centre_covariance_pixels2=[[.0144, 0.], [0., .0225]],
                           centre_max_standard_error_pixels=.15))
    return dict(profile_id='guided_stellar_prf_by_parity_v1',
                guide=dict(x=46 + 27 * label_index, y=68 + 31 * label_index), groups=groups,
                accepted=True, status='accepted', refusal_reasons=[],
                common_centre_defined=False, intergroup_covariance_available=False,
                stellar_identity_confirmed=False, physical_model_validated=False)


def _registered(group_id, epoch):
    """FR : Aucun recalage calculé : des états indépendants sont déclarés.
    EN: No registration is computed; independent states are simply declared.
    E0 is an identity by definition; later controls are independent checks.
    """
    controls = [dict(label=label, residual_vector_pixels=[0. if epoch == 0 else .2, 0.],
                     residual_pixels=0. if epoch == 0 else .2,
                     extrapolated=label == 'C2',
                     reference_triangle_barycentric=[.4, .3, .3] if label == 'C1' else [-.2, .6, .6],
                     independent_test=epoch != 0)
                for label in LABELS[3:]]
    return dict(group_id=group_id, accepted=True, status='accepted', refusal_reasons=[],
                R=[[1., 0.], [0., 1.]], T=[0., 0.] if epoch == 0 else [.25 * epoch, -.125 * epoch],
                training_rms_pixels=0. if epoch == 0 else .09,
                triangle_minimum_heights_pixels=[43., 43.],
                reference_training_triangle_height_pixels=43., current_training_triangle_height_pixels=43.,
                controls=controls, independent_control_test_performed=epoch != 0,
                is_reference_epoch=epoch == 0, reference_identity_by_definition=epoch == 0,
                formal_registration_covariance_available=False, intergroup_covariance_available=False,
                identities_confirmed=False, motion_validated=False,
                pixel_pipeline_qualified=False, real_images_authorized=False)


def _fixture():
    """FR : Construire 800 états fictifs différents de l'exemple publié.
    EN: Construct 800 fictional states independently of the published demo.
    Embedded paths deliberately include nonexistent local and remote targets.
    A diagnostic must treat them as text and open only its explicitly named JSON.
    """
    frames = []
    for epoch in range(8):
        groups = [_registered(gid, epoch) for gid in GROUPS]
        frames.append(dict(epoch=epoch, record_id=f'test-declared-{epoch}', status='processed', reason=None,
                           local_copy=f'X:/USB_NEVER_OPEN/E{epoch}.fit', sha256='9' * 64,
                           declared_time=f'2042-05-06T03:{epoch:02d}:00', shape_native=[180, 220],
                           pixel_read_attempted=True, pixel_read_successful=True,
                           guides={label: dict(x=46 + 27 * i, y=68 + 31 * i) for i, label in enumerate(LABELS)},
                           profiles={label: _profile(i, epoch) for i, label in enumerate(LABELS)},
                           adapted=None, figures=['https://no-network.invalid/never-read.svg'],
                           registration=dict(profile_id='stellar_parity_registration_v1', accepted=True,
                                             status='accepted', refusal_reasons=[], groups=groups,
                                             global_transform_defined=False,
                                             formal_registration_covariance_available=False,
                                             intergroup_covariance_available=False,
                                             pixel_pipeline_qualified=False, real_images_authorized=False,
                                             identities_confirmed=False, motion_validated=False)))
    provenance = dict(historical_test_source='d' * 64, package_version='0.17.0a15')
    return dict(schema='gar-stellar-parity-refusal-fixture-1', input_kind='declared_synthetic_states',
                synthetic_only=True, no_pixels_or_fitting=True, complete=True, execution_complete=True,
                products_valid=True, exit_code=0, errors=[], reference_epoch=0,
                training_labels=list(LABELS[:3]), control_labels=list(LABELS[3:]),
                alias_map=dict(F1='U3', F2='F2', F3='C2', C1='U1', C2='C1'),
                source_profile=provenance, source_profile_after=copy.deepcopy(provenance),
                sources_unchanged=True, inputs_unchanged=True, evidence_unchanged=True,
                expected_counts=copy.deepcopy(COUNTS),
                actual_counts=dict(processed_frames=8, **{k: v for k, v in COUNTS.items() if k != 'frames'}),
                frames=frames, plan=dict(path='\\\\unreachable.invalid\\private\\plan.json', sha256='a' * 64),
                evidence=dict(reader=dict(path='X:/USB_NEVER_OPEN/proof.npy', sha256='b' * 64)),
                common_centre_defined=False, global_transform_defined=False,
                intergroup_covariance_available=False, reference_identity_independent=False,
                physical_orientation_qualified=False, physical_colour_mapping=False,
                real_scientific_qualification=False, identities_confirmed=False, motion_validated=False)


def _group(document, epoch, label, group_id):
    return document['frames'][epoch]['profiles'][label]['groups'][GROUPS.index(group_id)]


def _registration(document, epoch, group_id):
    return document['frames'][epoch]['registration']['groups'][GROUPS.index(group_id)]


def _summaries(document):
    """FR : Agréger seulement les booléens déclarés, jamais les seuils.
    EN: Aggregate only recorded booleans, never compare metrics with thresholds.
    """
    for frame in document['frames']:
        for profile in frame['profiles'].values():
            for group in profile['groups']:
                group['accepted'] = all(case['accepted'] for case in group['cases'])
                group['status'] = 'accepted' if group['accepted'] else 'refused'
                group['refusal_reasons'] = [] if group['accepted'] else [
                    'primary_refused' if not group['cases'][0]['accepted'] else 'one_or_more_sensitivities_refused']
            profile['accepted'] = all(group['accepted'] for group in profile['groups'])
            profile['status'] = 'accepted' if profile['accepted'] else 'refused'
            profile['refusal_reasons'] = [] if profile['accepted'] else ['one_or_more_groups_refused']
        registration = frame['registration']
        registration['accepted'] = all(group['accepted'] for group in registration['groups'])
        registration['status'] = 'accepted' if registration['accepted'] else 'refused'
        registration['refusal_reasons'] = [] if registration['accepted'] else ['one_or_more_groups_refused_or_unavailable']


def _refuse(document, epoch, label, group_id, variant, reason, **metrics):
    group = _group(document, epoch, label, group_id)
    case = group['cases'][VARIANTS.index(variant)]
    case.update(accepted=False, status='refused', refusal_reasons=[reason], **metrics)
    if variant == 'primary':
        for skipped in group['cases'][1:]:
            skipped.update(accepted=False, status='not_run_primary_refused', refusal_reasons=['primary_refused'],
                           centre_native_pixels=None, formal_centre_covariance_pixels2=None,
                           centre_max_standard_error_pixels=None, weighted_rss_per_dof=None,
                           distance_from_primary_pixels=None)
        for key in ('centre_native_pixels', 'formal_centre_covariance_pixels2', 'centre_max_standard_error_pixels'):
            group[key] = copy.deepcopy(case[key])
    _summaries(document)


def _block_reference(document, group_id):
    """FR : Un seul groupe est indisponible aux huit époques, sans R/T.
    EN: One group is unavailable at all eight epochs, without any R/T fallback.
    """
    for epoch in range(8):
        group = _registration(document, epoch, group_id)
        group.update(accepted=False, status='unavailable', refusal_reasons=['reference_stellar_profiles_not_accepted'],
                     R=None, T=None, controls=[], training_rms_pixels=None,
                     triangle_minimum_heights_pixels=None,
                     reference_training_triangle_height_pixels=None, current_training_triangle_height_pixels=None,
                     independent_control_test_performed=False, reference_identity_by_definition=False)
    _summaries(document)


class RefusalDiagnosticTests(unittest.TestCase):
    """FR : Chaque essai garde ses JSON fictifs dans le dossier privé du lot.
    EN: Each test retains its synthetic JSON under this lot's private folder.
    """

    def setUp(self):
        self.base = PRIVATE / uuid.uuid4().hex
        (self.base / 'local').mkdir(parents=True)
        self.environment = mock.patch.dict(os.environ, {'GAR_BENCHMARK_BASE': str(self.base)})
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.import_original = builtins.__import__

        def import_without_native(name, *args, **kwargs):
            if name.split('.')[0] in NATIVE:
                raise AssertionError('Native imports forbidden in JSON-only diagnostic tests: ' + name)
            return self.import_original(name, *args, **kwargs)

        guard = mock.patch('builtins.__import__', side_effect=import_without_native)
        guard.start()
        self.addCleanup(guard.stop)
        spec = importlib.util.spec_from_file_location('_refusals_' + uuid.uuid4().hex, SCRIPT)
        self.driver = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.driver)
        for target in ('socket.socket.connect', 'socket.create_connection', 'socket.getaddrinfo'):
            patch = mock.patch(target, side_effect=AssertionError('Network forbidden in JSON-only tests'))
            patch.start()
            self.addCleanup(patch.stop)
        self.document = _fixture()
        self.input = self.base / 'local' / 'fabricated.json'
        self.output = self.base / 'local' / 'diagnostic'

    def diagnose(self, document=None):
        _save(self.input, self.document if document is None else document)
        return self.driver.diagnose(self.input, expected_sha=_sha(self.input), output=self.output)

    def reject(self, document):
        _save(self.input, document)
        with self.assertRaises((ValueError, OSError)):
            self.driver.diagnose(self.input, expected_sha=_sha(self.input),
                                 output=self.base / 'local' / ('rejected-' + uuid.uuid4().hex))

    def test_nominal_complete_ledger_preserves_all_states_and_e0_limits(self):
        result = self.diagnose()
        self.assertTrue(result['complete'])
        self.assertEqual(result['exit_code'], 0)
        counts = result['counts']
        for key, value in COUNTS.items():
            self.assertEqual(counts[key], value, key)
        for key, value in dict(profiles_accepted=40, profiles_refused=0,
                               measurement_groups_accepted=160, measurement_groups_refused=0,
                               variants_accepted=800, variants_refused=0, variants_skipped=0,
                               registration_accepted=32, registration_refused=0,
                               registration_unavailable=0, reference_identities=4).items():
            self.assertEqual(counts[key], value, key)
        self.assertEqual(result['measurement_refusals'], [])
        self.assertEqual(result['registration_refusals'], [])
        self.assertEqual(result['reference_blockers'], [])
        self.assertEqual(len(result['propagation']), 32)
        for row in result['propagation']:
            self.assertTrue(row['R_present'])
            self.assertTrue(row['T_present'])
            self.assertFalse(row['inherited_reference_block'])
            self.assertEqual(row['reference_identity_by_definition'], row['epoch'] == 0)
            self.assertEqual(row['independent_control_test_performed'], row['epoch'] != 0)
            self.assertEqual([control['extrapolated'] for control in row['extrapolation']], [False, True])
        for flag in ('criteria_reevaluated', 'pixels_read', 'fit_performed', 'embedded_paths_followed',
                     'common_centre_computed', 'transform_computed', 'absolute_uncertainty_inferred',
                     'physical_cause_inferred'):
            self.assertFalse(result[flag], flag)
        self.assertTrue(result['recorded_decisions_authoritative'])
        for name in ('diagnosis.json', 'report.md', 'reasons.svg'):
            self.assertTrue((self.output / name).is_file())
        self.assertEqual(json.loads((self.output / 'diagnosis.json').read_text(encoding='utf-8')), result)

    def test_primary_sensitivity_mandatory_control_and_late_control_stay_distinct(self):
        """FR : Une borne atteinte ne réadmet jamais une décision déjà refusée.
        EN: Reaching a limit never readmits an already refused recorded decision.
        Two different reference roles block their own groups at all eight epochs.
        Four skipped sensitivity states remain consequences, not new causes.
        """
        _refuse(self.document, 0, 'F3', 'parity_10', 'primary', 'centre_uncertainty_exceeded',
                centre_max_standard_error_pixels=.5)
        _block_reference(self.document, 'parity_10')
        _refuse(self.document, 0, 'C1', 'parity_00', 'radius_10',
                'sensitivity_distance_exceeded_or_unavailable', distance_from_primary_pixels=.3)
        _block_reference(self.document, 'parity_00')
        late = _registration(self.document, 6, 'parity_11')
        late.update(accepted=False, status='refused', refusal_reasons=['control_residual_exceeded'])
        late['controls'][1].update(residual_pixels=1.5, residual_vector_pixels=[1.5, 0.])
        _summaries(self.document)
        result = self.diagnose()
        self.assertTrue(result['complete'])
        expected = dict(profiles_accepted=38, profiles_refused=2,
                        measurement_groups_accepted=158, measurement_groups_refused=2,
                        variants_accepted=794, variants_refused=2, variants_skipped=4,
                        registration_accepted=15, registration_refused=1,
                        registration_unavailable=16, reference_identities=2)
        for key, value in expected.items():
            self.assertEqual(result['counts'][key], value, key)
        refusals = result['measurement_refusals']
        self.assertEqual(len(refusals), 2)
        by_label = {row['label']: row for row in refusals}
        self.assertEqual(by_label['F3']['case_id'], 'primary')
        self.assertEqual(by_label['C1']['case_id'], 'radius_10')
        self.assertNotEqual(by_label['F3']['role'], by_label['C1']['role'])
        self.assertEqual(by_label['F3']['refusal_reasons'], ['centre_uncertainty_exceeded'])
        self.assertEqual(by_label['C1']['refusal_reasons'], ['sensitivity_distance_exceeded_or_unavailable'])
        self.assertEqual(by_label['F3']['role'], 'training')
        self.assertEqual(by_label['C1']['role'], 'mandatory_control')
        for row, field, value, limit in (
                (by_label['F3'], 'centre_max_standard_error_pixels', .5, .5),
                (by_label['C1'], 'distance_from_primary_pixels', .3, .5),
                (by_label['F3'], 'weighted_rss_per_dof', 1.7, 5.)):
            metric = row['metrics'][field]
            self.assertEqual(metric['value'], value)
            self.assertEqual(metric['availability'], 'recorded')
            self.assertTrue(metric['field_present'])
            self.assertEqual(metric['frozen_limit'], limit)
            self.assertEqual(metric['source'], 'examples/guided_stellar_prf_by_parity.py')
            self.assertEqual(metric['source_sha256'], self.driver.SOURCE_PINS[metric['source']])
            self.assertEqual(metric['unit'], 'dimensionless weighted residual proxy'
                             if field == 'weighted_rss_per_dof' else 'pixel')
        self.assertEqual(len(result['skipped_variants']), 4)
        self.assertEqual({row['case_id'] for row in result['skipped_variants']}, set(VARIANTS[1:]))
        blockers = {row['group_id']: row for row in result['reference_blockers']}
        self.assertEqual(set(blockers), {'parity_10', 'parity_00'})
        for group_id, label in (('parity_10', 'F3'), ('parity_00', 'C1')):
            blocker = blockers[group_id]
            self.assertEqual(blocker['dependent_epochs'], list(range(8)))
            self.assertEqual(blocker['dependent_states'], 8)
            self.assertEqual([row['label'] for row in blocker['blocking_profiles']], [label])
            self.assertTrue(blocker['R_absent_all_epochs'])
            self.assertTrue(blocker['T_absent_all_epochs'])
            for epoch in range(8):
                group = _registration(self.document, epoch, group_id)
                self.assertIsNone(group['R'])
                self.assertIsNone(group['T'])
        inherited = [row for row in result['propagation'] if row['inherited_reference_block']]
        self.assertEqual(len(inherited), 16)
        self.assertEqual({(row['epoch'], row['group_id']) for row in inherited},
                         {(epoch, group_id) for epoch in range(8) for group_id in blockers})
        self.assertTrue(all(not row['R_present'] and not row['T_present'] for row in inherited))
        late_rows = [row for row in result['registration_refusals'] if row['status'] == 'refused']
        self.assertEqual(len(late_rows), 1)
        self.assertEqual((late_rows[0]['epoch'], late_rows[0]['group_id']), (6, 'parity_11'))
        self.assertEqual(late_rows[0]['refusal_reasons'], ['control_residual_exceeded'])
        self.assertEqual(late_rows[0]['controls'][1]['residual_pixels'], 1.5)
        self.assertEqual(late_rows[0]['controls'][1]['frozen_limit_pixels'], 1.5)
        self.assertTrue(late_rows[0]['controls'][1]['extrapolated'])
        self.assertTrue(late_rows[0]['controls'][1]['independent_test'])
        self.assertFalse(late_rows[0]['inherited_reference_block'])

    def test_unknown_reason_and_absent_metric_survive_without_zero_or_physical_cause(self):
        _refuse(self.document, 0, 'C2', 'parity_01', 'radius_14', 'unmapped_test_reason',
                centre_max_standard_error_pixels=None, weighted_rss_per_dof=None,
                distance_from_primary_pixels=None)
        _group(self.document, 0, 'C2', 'parity_01')['cases'][2].pop('distance_from_primary_pixels')
        _block_reference(self.document, 'parity_01')
        result = self.diagnose()
        self.assertEqual(result['measurement_refusals'][0]['refusal_reasons'], ['unmapped_test_reason'])
        self.assertEqual(result['counts']['variants_refused'], 1)
        self.assertEqual(result['counts']['variants_skipped'], 0)
        self.assertEqual(result['counts']['registration_unavailable'], 8)
        # FR : Les détails de métrique sont examinés sans faire un nouveau test de seuil.
        # EN: Metric details are inspected without making a new threshold decision.
        row = result['measurement_refusals'][0]
        for field, present in (('centre_max_standard_error_pixels', True),
                               ('weighted_rss_per_dof', True), ('distance_from_primary_pixels', False)):
            self.assertIsNone(row['metrics'][field]['value'])
            self.assertEqual(row['metrics'][field]['availability'], 'missing')
            self.assertEqual(row['metrics'][field]['field_present'], present)
        unknown = [entry for entry in result['reason_catalog'] if entry['reason'] == 'unmapped_test_reason']
        self.assertEqual(len(unknown), 1)
        self.assertEqual(unknown[0]['mapping_status'], 'unmapped')
        self.assertEqual(unknown[0]['occurrences'], 1)
        self.assertIsNone(unknown[0]['source'])
        self.assertIsNone(unknown[0]['source_sha256'])
        self.assertIsNone(unknown[0]['metric_field'])
        self.assertFalse(result['physical_cause_inferred'])

    def test_report_bytes_and_historical_provenance_remain_unchanged(self):
        _save(self.input, self.document)
        before = self.input.read_bytes()
        historical = copy.deepcopy(self.document['source_profile'])
        result = self.driver.diagnose(self.input, expected_sha=_sha(self.input), output=self.output)
        self.assertTrue(result['complete'])
        self.assertEqual(self.input.read_bytes(), before)
        self.assertEqual(self.document['source_profile'], historical)
        self.assertEqual(historical['package_version'], '0.17.0a15')

    def test_fabricated_d10_provenance_accepts_historical_metadata_and_checks_frozen_sources(self):
        """FR : Un faux bilan D10 teste sa filiation sans ouvrir un bilan ancien.
        EN: A fabricated D10 report tests provenance without opening an old report.
        Historical package/library metadata must not be compared with alpha.16.
        """
        source = dict(driver_sha256=self.driver.SOURCE_PINS[self.driver.D10],
                      package_version='0.17.0a15',
                      pipeline_profile=dict(sources={name: self.driver.SOURCE_PINS[name]
                                                    for name in (self.driver.D7, self.driver.D8)},
                                            libraries={'fictional-library': {'version': 'old-test-version'}}))
        self.document.update(schema='gar-stellar-parity-fits-measurement-1', input_kind='synthetic',
                             source_profile=source, source_profile_after=copy.deepcopy(source))
        self.assertTrue(self.diagnose()['complete'])
        for path in (self.driver.D7, self.driver.D8):
            with self.subTest(source=path):
                document = copy.deepcopy(self.document)
                for key in ('source_profile', 'source_profile_after'):
                    document[key]['pipeline_profile']['sources'][path] = '0' * 64
                self.reject(document)
        document = copy.deepcopy(self.document)
        for key in ('source_profile', 'source_profile_after'):
            document[key]['driver_sha256'] = '0' * 64
        self.reject(document)

    def test_embedded_image_usb_network_and_evidence_paths_are_never_opened(self):
        """FR : Les appâts restent des chaînes ; aucun fichier image n'est créé.
        EN: Baits remain strings; no image file is created or deliberately opened.
        The guard intercepts before opening, including Path.open via io.open.
        """
        _save(self.input, self.document)
        original_open, original_io_open = builtins.open, io.open
        opened = []

        def guarded(original):
            def checked(path, *args, **kwargs):
                if not isinstance(path, int):
                    name = os.fspath(path)
                    lowered = str(name).lower()
                    self.assertFalse(lowered.endswith(('.fit', '.fits', '.fts', '.npy')),
                                     'Embedded images must never be followed')
                    self.assertNotIn('usb_never_open', lowered)
                    self.assertNotIn('unreachable.invalid', lowered)
                    self.assertNotIn('no-network.invalid', lowered)
                    opened.append(Path(name))
                return original(path, *args, **kwargs)
            return checked

        with mock.patch('builtins.open', side_effect=guarded(original_open)), \
                mock.patch('io.open', side_effect=guarded(original_io_open)):
            result = self.driver.diagnose(self.input, expected_sha=_sha(self.input), output=self.output)
        self.assertTrue(result['complete'])
        self.assertIn(self.input, opened)

    def test_wrong_sha_and_nonhex_sha_are_rejected(self):
        _save(self.input, self.document)
        for sha in ('0' * 64, 'g' * 64, 'ab', ''):
            with self.subTest(sha=sha), self.assertRaises((ValueError, OSError)):
                self.driver.diagnose(self.input, expected_sha=sha,
                                     output=self.base / 'local' / ('sha-' + uuid.uuid4().hex))

    def test_duplicate_keys_and_nonfinite_numbers_are_rejected_by_json_reader(self):
        text = json.dumps(self.document)
        variants = ['{"schema":"duplicate",' + text[1:]]
        variants.append(text.replace('"epoch": 0', '"epoch": 0, "epoch": 1', 1))
        for token in ('NaN', 'Infinity', '-Infinity', '1e999'):
            variants.append('{"unused_nonfinite":' + token + ',' + text[1:])
        for value in variants:
            with self.subTest(prefix=value[:50]):
                self.input.write_text(value, encoding='utf-8')
                with self.assertRaises((ValueError, OSError)):
                    self.driver.diagnose(self.input, expected_sha=_sha(self.input),
                                         output=self.base / 'local' / ('json-' + uuid.uuid4().hex))

    def test_incomplete_invalidated_and_incoherent_ledgers_are_rejected(self):
        """FR : Une omission ne devient ni zéro ni un groupe silencieusement ignoré.
        EN: An omission never becomes zero or a silently skipped group.
        Each rejection has a new output path, so an old directory cannot mask it.
        """
        faults = {
            'complete': lambda d: d.update(complete=False),
            'execution_complete': lambda d: d.update(execution_complete=False),
            'invalid_products': lambda d: d.update(products_valid=False),
            'technical_exit': lambda d: d.update(exit_code=2),
            'errors': lambda d: d.update(errors=['test incident']),
            'source_changed': lambda d: d.update(sources_unchanged=False),
            'input_changed': lambda d: d.update(inputs_unchanged=False),
            'evidence_changed': lambda d: d.update(evidence_unchanged=False),
            'source_mismatch': lambda d: d['source_profile_after'].update(historical_test_source='c' * 64),
            'missing_frame': lambda d: d['frames'].pop(),
            'frame_order': lambda d: d['frames'].reverse(),
            'missing_profile': lambda d: d['frames'][3]['profiles'].pop('C2'),
            'missing_group': lambda d: d['frames'][1]['profiles']['F1']['groups'].pop(),
            'group_order': lambda d: d['frames'][1]['profiles']['F1']['groups'].reverse(),
            'parity_mismatch': lambda d: _group(d, 2, 'F2', 'parity_10').update(parity_yx=[0, 0]),
            'missing_case': lambda d: _group(d, 3, 'C1', 'parity_00')['cases'].pop(),
            'case_order': lambda d: _group(d, 3, 'C1', 'parity_00')['cases'].reverse(),
            'role_duplicate': lambda d: d.update(control_labels=['C1', 'F1']),
            'role_order': lambda d: d.update(training_labels=['F2', 'F1', 'F3']),
            'reference_epoch': lambda d: d.update(reference_epoch=1),
            'missing_registration': lambda d: d['frames'][4].update(registration=None),
            'registration_order': lambda d: d['frames'][5]['registration']['groups'].reverse(),
            'expected_counts': lambda d: d['expected_counts'].update(variant_states=799),
            'actual_counts': lambda d: d['actual_counts'].update(measurement_groups=159),
            'accepted_with_reasons': lambda d: _group(d, 2, 'F1', 'parity_11')['cases'][0].update(
                refusal_reasons=['test_contradiction']),
            'accepted_status_false': lambda d: _group(d, 2, 'F1', 'parity_11')['cases'][0].update(accepted=False),
            'accepted_integer': lambda d: _group(d, 2, 'F1', 'parity_11')['cases'][0].update(accepted=1),
            'unexplained_refusal': lambda d: _group(d, 2, 'F1', 'parity_11')['cases'][0].update(
                accepted=False, status='refused'),
            'nan_metric': lambda d: _group(d, 2, 'F1', 'parity_11')['cases'][0].update(
                centre_max_standard_error_pixels='not-a-number'),
            'global_centre': lambda d: d.update(common_centre_defined=True),
            'global_transform': lambda d: d.update(global_transform_defined=True),
            'real_qualification': lambda d: d.update(real_scientific_qualification=True),
        }
        for name, change in faults.items():
            with self.subTest(fault=name):
                document = copy.deepcopy(self.document)
                change(document)
                self.reject(document)

    def test_reference_refusal_requires_eight_unavailable_groups_without_rt(self):
        _refuse(self.document, 0, 'F1', 'parity_11', 'primary', 'explicit_test_refusal')
        _block_reference(self.document, 'parity_11')
        for field, value in (('R', [[1., 0.], [0., 1.]]), ('T', [0., 0.]),
                             ('status', 'accepted'), ('accepted', True)):
            with self.subTest(field=field):
                document = copy.deepcopy(self.document)
                _registration(document, 7, 'parity_11')[field] = value
                self.reject(document)
        document = copy.deepcopy(self.document)
        _registration(document, 4, 'parity_11').update(_registered('parity_11', 4))
        _summaries(document)
        self.reject(document)

    def test_skipped_states_are_allowed_only_after_a_refused_primary(self):
        document = copy.deepcopy(self.document)
        case = _group(document, 1, 'F2', 'parity_01')['cases'][1]
        case.update(accepted=False, status='not_run_primary_refused', refusal_reasons=['primary_refused'])
        _summaries(document)
        self.reject(document)
        _refuse(self.document, 0, 'F2', 'parity_01', 'primary', 'explicit_test_refusal')
        _block_reference(self.document, 'parity_01')
        _group(self.document, 0, 'F2', 'parity_01')['cases'][2].update(
            status='refused', refusal_reasons=['fake_new_sensitivity_cause'])
        self.reject(self.document)

    def test_current_profile_refusal_blocks_only_its_current_group(self):
        _refuse(self.document, 3, 'F1', 'parity_10', 'primary', 'test_current_profile_refusal')
        group = _registration(self.document, 3, 'parity_10')
        group.update(accepted=False, status='unavailable', refusal_reasons=['current_stellar_profiles_not_accepted'],
                     R=None, T=None, controls=[], training_rms_pixels=None,
                     independent_control_test_performed=False, reference_identity_by_definition=False)
        _summaries(self.document)
        result = self.diagnose()
        self.assertEqual(result['reference_blockers'], [])
        self.assertEqual(result['counts']['registration_unavailable'], 1)
        self.assertEqual(result['counts']['registration_accepted'], 31)
        self.assertEqual(len(result['registration_refusals']), 1)
        self.assertFalse(result['registration_refusals'][0]['inherited_reference_block'])
        document = copy.deepcopy(self.document)
        _registration(document, 3, 'parity_10').update(_registered('parity_10', 3))
        _summaries(document)
        self.reject(document)

    def test_existing_output_and_output_outside_local_are_rejected(self):
        _save(self.input, self.document)
        self.output.mkdir()
        marker = self.output / 'retain.json'
        marker.write_text('{"preserve":true}\n', encoding='utf-8')
        before = marker.read_bytes()
        for output in (self.output, self.base / 'outside-local'):
            with self.subTest(output=str(output)), self.assertRaises((ValueError, OSError)):
                self.driver.diagnose(self.input, expected_sha=_sha(self.input), output=output)
        self.assertEqual(marker.read_bytes(), before)
        self.assertFalse((self.base / 'outside-local').exists())

    def test_symlink_input_output_and_parent_are_rejected_without_following(self):
        _save(self.input, self.document)
        target = self.base / 'local' / 'target'
        target.mkdir()
        linked_file = self.base / 'local' / 'linked-report.json'
        linked_dir = self.base / 'local' / 'linked-parent'
        try:
            linked_file.symlink_to(self.input)
            linked_dir.symlink_to(target, target_is_directory=True)
        except (OSError, NotImplementedError) as exc:
            self.skipTest('Symlink creation unavailable: ' + str(exc))
        for input_path, output in ((linked_file, self.output),
                                   (self.input, linked_dir / 'new'), (self.input, linked_dir)):
            with self.subTest(input=str(input_path), output=str(output)), self.assertRaises((ValueError, OSError)):
                self.driver.diagnose(input_path, expected_sha=_sha(self.input), output=output)
        self.assertEqual(list(target.iterdir()), [])

    def test_source_change_during_diagnosis_invalidates_partial_output(self):
        _save(self.input, self.document)
        source = self.driver._source_profile()
        changed = copy.deepcopy(source)
        changed['test_mutation_marker'] = 'changed-after-validation'
        for sequence in ([source, changed], [source, source, changed]):
            with self.subTest(stage=len(sequence)):
                self.output = self.base / 'local' / ('source-change-' + str(len(sequence)))
                with mock.patch.object(self.driver, '_source_profile', side_effect=sequence), \
                        self.assertRaises((ValueError, OSError)):
                    self.driver.diagnose(self.input, expected_sha=_sha(self.input), output=self.output)
                self._assert_failure_if_created()

    def test_input_mutation_after_validation_is_not_a_completed_diagnosis(self):
        _save(self.input, self.document)
        expected = _sha(self.input)
        original_validate = self.driver._validate

        def validate_then_change(document):
            result = original_validate(document)
            with self.input.open('a', encoding='utf-8') as stream:
                stream.write(' ')
            return result

        with mock.patch.object(self.driver, '_validate', side_effect=validate_then_change), \
                self.assertRaises((ValueError, OSError)):
            self.driver.diagnose(self.input, expected_sha=expected, output=self.output)
        self.assertNotEqual(_sha(self.input), expected)
        self._assert_failure_if_created()

    def _assert_failure_if_created(self):
        """FR : Un incident reste explicite, sans produit déclaré valide.
        EN: An incident remains explicit, without declaring a valid product.
        """
        if self.output.exists():
            failure = json.loads((self.output / 'failure.json').read_text(encoding='utf-8'))
            self.assertFalse(failure['complete'])
            self.assertFalse(failure['products_valid'])
            self.assertEqual(failure['exit_code'], 2)
        if (self.output / 'diagnosis.json').exists():
            diagnosis = json.loads((self.output / 'diagnosis.json').read_text(encoding='utf-8'))
            self.assertFalse(diagnosis['complete'])

    def test_cli_technical_incident_returns_two(self):
        _save(self.input, self.document)
        with mock.patch('sys.stderr', new_callable=io.StringIO):
            code = self.driver.main(['diagnose', str(self.input), '--expected-sha', '0' * 64,
                                     '--output', str(self.output)])
        self.assertEqual(code, 2)

    def test_driver_imports_are_standard_library_and_do_not_import_calculators(self):
        tree = ast.parse(SCRIPT.read_text(encoding='utf-8'))
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imports.append(node.module or '')
        for name in imports:
            self.assertIn(name.split('.')[0], sys.stdlib_module_names)
            self.assertNotIn(name.split('.')[0], NATIVE)
            self.assertNotIn('guided_stellar', name)
            self.assertNotIn('register_stellar', name)
            self.assertNotIn('validate_stellar', name)
            self.assertNotIn('measure_stellar', name)


if __name__ == '__main__':
    unittest.main()
