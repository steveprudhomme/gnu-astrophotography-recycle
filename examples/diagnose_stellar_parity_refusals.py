# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Expliquer les refus JSON conservés, sans pixels ou nouvelle décision.
EN: Explain saved JSON refusals without pixels or a new admission decision.

Only the explicitly supplied JSON and fixed Python source bytes are read.
Embedded paths are inert text. This program never imports D7, D8 or D10.
"""
import argparse
from collections import Counter
import copy
import hashlib
import html
import json
import math
import os
from pathlib import Path
import re
import stat
import sys

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_BASE = Path(os.environ.get('GAR_BENCHMARK_BASE', str(ROOT))).absolute()
MAX_JSON_BYTES = 64 * 1024 * 1024
SHA256 = re.compile(r'[0-9a-fA-F]{64}\Z')
LABELS = ['F1', 'F2', 'F3', 'C1', 'C2']
TRAINING, CONTROLS = LABELS[:3], LABELS[3:]
GROUP_IDS = ['parity_00', 'parity_01', 'parity_10', 'parity_11']
VARIANTS = ['primary', 'radius_10', 'radius_14', 'dilated_mask', 'constant_background']
FIXTURE_SCHEMA = 'gar-stellar-parity-refusal-fixture-1'
MEASUREMENT_SCHEMA = 'gar-stellar-parity-fits-measurement-1'
COUNTS = dict(frames=8, profiles=40, measurement_groups=160,
              variant_states=800, registration_groups=32)
SOURCE_PINS = {
    'examples/guided_stellar_prf_by_parity.py':
        '7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4',
    'examples/register_stellar_parities.py':
        'dbea9018f7572e6fd32a1ddd03bcabbfa7627a1791571e250c43712baacb4c7d',
    'examples/measure_stellar_parity_fits.py':
        'ecbf42fda5ff3efa531c011c8ca3f22a0198c27177fe480f69ae80358f6d5d53',
}
D7, D8, D10 = list(SOURCE_PINS)
# FR : Seules des valeurs déjà enregistrées sont rapprochées de ces bornes.
# EN: These limits annotate recorded numbers; they never decide admission.
METRICS = {
    'centre_max_standard_error_pixels': (.5, 'pixel', D7),
    'distance_from_primary_pixels': (.5, 'pixel', D7),
    'weighted_rss_per_dof': (5., 'dimensionless weighted residual proxy', D7),
}
REASON_MAP = {
    'centre_uncertainty_exceeded': ('centre_max_standard_error_pixels', D7),
    'sensitivity_distance_exceeded_or_unavailable': ('distance_from_primary_pixels', D7),
    'weighted_residual_proxy_exceeded': ('weighted_rss_per_dof', D7),
    'primary_refused': (None, D7),
    'one_or_more_sensitivities_refused': (None, D7),
    'one_or_more_groups_refused': (None, D7),
    'reference_stellar_profiles_not_accepted': (None, D8),
    'current_stellar_profiles_not_accepted': (None, D8),
    'control_residual_exceeded': ('residual_pixels', D8),
    'training_rms_exceeded': ('training_rms_pixels', D8),
    'one_or_more_groups_refused_or_unavailable': (None, D8),
}
for _reason in ('outer_nonconvergence', 'nonlinear_active_bound', 'zero_or_bounded_response',
                'insufficient_full_jacobian_rank', 'ill_conditioned_full_jacobian',
                'invalid_conditional_covariance', 'weak_valid_pixel_peak_in_parity',
                'incomplete_native_window'):
    REASON_MAP[_reason] = (None, D7)


def _fail(message):
    raise ValueError(message)


def _check_links(path):
    """FR : Refuser aussi les jonctions et les ancêtres liés.
    EN: Reject linked ancestors, junctions and all reparse points.
    """
    for candidate in (path, *path.parents):
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(info.st_mode) or getattr(candidate, 'is_junction', lambda: False)()
                or getattr(info, 'st_file_attributes', 0) &
                getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 1024)):
            _fail('Lien refusé. / Link or reparse point refused.')


def _safe_local(path):
    raw = Path(path)
    if '..' in raw.parts or '..' in BENCHMARK_BASE.parts:
        _fail('Traversée refusée. / Parent traversal refused.')
    path = raw.absolute()
    try:
        relative = path.relative_to(BENCHMARK_BASE)
    except ValueError:
        _fail('Hors base locale. / Outside declared benchmark base.')
    if not relative.parts or relative.parts[0] != 'local':
        _fail('Dossier local/ requis. / local/ directory required.')
    _check_links(path)
    return path


def _sha(path):
    _check_links(Path(path))
    digest = hashlib.sha256()
    total = 0
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            total += len(block)
            if Path(path).suffix.lower() == '.json' and total > MAX_JSON_BYTES:
                _fail('JSON trop grand. / JSON exceeds 64 MiB.')
            digest.update(block)
    return digest.hexdigest()


def _source_profile():
    """FR : Épingler les octets de trois sources, sans les importer.
    EN: Pin three source files by bytes without importing their calculators.
    Application version metadata is deliberately outside this historical check.
    """
    sources = {name: _sha(ROOT / name) for name in SOURCE_PINS}
    if sources != SOURCE_PINS:
        _fail('Source figée différente. / Frozen source bytes changed.')
    return dict(sources=sources, diagnostic_sha256=_sha(Path(__file__)))


def _load(path):
    """FR : JSON borné, sans doublons, NaN, infini ou suivi de chemins.
    EN: Bound JSON input; reject duplicate keys and every nonfinite number.
    """
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                _fail('Clé JSON répétée. / Duplicate JSON key: ' + key)
            result[key] = value
        return result

    def number(value):
        result = float(value)
        if not math.isfinite(result):
            _fail('Nombre non fini. / Nonfinite JSON number.')
        return result

    def constant(value):
        _fail('Constante non finie. / Nonfinite JSON constant: ' + value)

    path = _safe_local(path)
    if path.suffix.lower() != '.json':
        _fail('Seul un JSON nommé est permis. / Only an explicitly named JSON is allowed.')
    if path.stat().st_size > MAX_JSON_BYTES:
        _fail('JSON trop grand. / JSON exceeds 64 MiB.')
    with path.open('rb') as stream:
        raw = stream.read(MAX_JSON_BYTES + 1)
    if len(raw) > MAX_JSON_BYTES:
        _fail('JSON trop grand. / JSON exceeds 64 MiB.')
    return json.loads(raw.decode('utf-8'), object_pairs_hook=pairs,
                      parse_float=number, parse_constant=constant)


def _write(path, value, *, json_document=False):
    with _safe_local(path).open('x', encoding='utf-8', newline='\n') as stream:
        if json_document:
            json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write('\n')
        else:
            stream.write(value.rstrip('\n') + '\n')


def _new(output):
    out = _safe_local(output)
    if out.exists():
        _fail('Sortie déjà présente. / Output already exists.')
    out.mkdir(parents=True, exist_ok=False)
    return out


def _reasons(row):
    values = row.get('refusal_reasons')
    if not isinstance(values, list) or any(not isinstance(v, str) or not v for v in values):
        _fail('Raisons invalides. / Invalid recorded reasons.')
    return values


def _state(row, states):
    if not isinstance(row, dict):
        _fail('État absent. / Missing state object.')
    accepted, status = row.get('accepted'), row.get('status')
    if (type(accepted) is not bool or status not in states
            or accepted != (status == 'accepted') or bool(_reasons(row)) == accepted):
        _fail('État incohérent. / Inconsistent recorded state.')


def _ordered(rows, key, expected):
    if (not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows)
            or [row.get(key) for row in rows] != expected):
        _fail('Registre incomplet ou désordonné. / Incomplete or unordered ledger.')


def _number_or_missing(value):
    if value is not None and (type(value) not in (int, float) or not math.isfinite(value)):
        _fail('Métrique invalide. / Invalid recorded metric.')


def _finite_vector(value, size):
    return (isinstance(value, list) and len(value) == size
            and all(type(v) in (int, float) and math.isfinite(v) for v in value))


def _false_flags(row, flags):
    for flag in flags:
        if flag in row and row[flag] is not False:
            _fail('Qualification non autorisée. / Unsupported qualification flag: ' + flag)


def _validate(document):
    """FR : Vérifier le registre, jamais réévaluer un seuil scientifique.
    EN: Validate ledger completeness and dependency states, never a fit criterion.
    No covariance, centre, distance, rotation or translation is calculated.
    """
    if not isinstance(document, dict) or document.get('schema') not in (FIXTURE_SCHEMA, MEASUREMENT_SCHEMA):
        _fail('Schéma refusé. / Unsupported report schema.')
    _false_flags(document, ('common_centre_defined', 'global_transform_defined',
        'intergroup_covariance_available', 'reference_identity_independent',
        'physical_orientation_qualified', 'physical_colour_mapping',
        'real_scientific_qualification', 'identities_confirmed', 'motion_validated'))
    for flag in ('complete', 'execution_complete', 'products_valid', 'sources_unchanged',
                 'inputs_unchanged', 'evidence_unchanged'):
        if document.get(flag) is not True:
            _fail('Rapport incomplet ou invalidé. / Incomplete or invalidated report: ' + flag)
    if (type(document.get('exit_code')) is not int or document['exit_code'] != 0
            or document.get('errors') != [] or type(document.get('reference_epoch')) is not int
            or document['reference_epoch'] != 0
            or document.get('training_labels') != TRAINING or document.get('control_labels') != CONTROLS
            or document.get('source_profile') != document.get('source_profile_after')
            or not isinstance(document.get('source_profile'), dict)):
        _fail('Contrat de rapport invalide. / Invalid completed-report contract.')
    if document['schema'] == FIXTURE_SCHEMA:
        if (document.get('input_kind') != 'declared_synthetic_states'
                or document.get('no_pixels_or_fitting') is not True):
            _fail('Déclaration fictive absente. / Synthetic declaration missing.')
    else:
        # FR : Le reçu historique garde ses métadonnées, même après alpha.16.
        # EN: Preserve historical metadata, including older application versions.
        source = document['source_profile']
        pipeline = source.get('pipeline_profile', {})
        if (source.get('driver_sha256') != SOURCE_PINS[D10]
                or not isinstance(pipeline, dict)
                or not isinstance(pipeline.get('sources'), dict)
                or any(pipeline.get('sources', {}).get(name) != SOURCE_PINS[name] for name in (D7, D8))):
            _fail('Filiation D7/D8/D10 absente. / Missing frozen D7/D8/D10 provenance.')
    if document.get('expected_counts') != COUNTS:
        _fail('Effectifs attendus invalides. / Invalid expected counts.')
    actual = dict(COUNTS)
    actual['processed_frames'] = actual.pop('frames')
    if document.get('actual_counts') != actual:
        _fail('Effectifs déclarés invalides. / Invalid declared actual counts.')
    frames = document.get('frames')
    _ordered(frames, 'epoch', list(range(8)))
    references = {}
    for frame in frames:
        if (type(frame['epoch']) is not int or frame.get('status') != 'processed'
                or frame.get('reason') is not None):
            _fail('Époque non traitée. / Unprocessed epoch.')
        profiles = frame.get('profiles')
        if not isinstance(profiles, dict) or set(profiles) != set(LABELS):
            _fail('Cinq profils requis. / Five labelled profiles required.')
        for label in LABELS:
            profile = profiles[label]
            _state(profile, ('accepted', 'refused'))
            _ordered(profile.get('groups'), 'group_id', GROUP_IDS)
            if (profile.get('profile_id') != 'guided_stellar_prf_by_parity_v1'
                    or profile.get('common_centre_defined') is not False
                    or profile.get('intergroup_covariance_available') is not False
                    or any(name in profile for name in ('centre_native_pixels', 'formal_centre_covariance_pixels2'))):
                _fail('Centre commun interdit. / Common centre is not defined.')
            for group_index, group in enumerate(profile['groups']):
                _state(group, ('accepted', 'refused'))
                if group.get('parity_yx') != [group_index // 2, group_index % 2]:
                    _fail('Parité incohérente. / Inconsistent parity.')
                _ordered(group.get('cases'), 'case_id', VARIANTS)
                primary = group['cases'][0]
                for index, case in enumerate(group['cases']):
                    _state(case, ('accepted', 'refused', 'not_run_primary_refused'))
                    for name in METRICS:
                        _number_or_missing(case.get(name))
                    centre = case.get('centre_native_pixels')
                    if centre is not None and not _finite_vector(centre, 2):
                        _fail('Centre enregistré invalide. / Invalid recorded centre.')
                    if case['accepted'] and centre is None:
                        _fail('Centre admis absent. / Missing accepted centre.')
                    if index == 0 and case['status'] == 'not_run_primary_refused':
                        _fail('Primaire non exécuté. / Primary cannot be skipped.')
                    if index > 0 and ((case['status'] == 'not_run_primary_refused') == primary['accepted']):
                        _fail('Dépendance primaire incohérente. / Inconsistent primary dependency.')
                if group['accepted'] != all(case['accepted'] for case in group['cases']):
                    _fail('Bilan de groupe incohérent. / Inconsistent measurement-group summary.')
                if frame['epoch'] == 0 and not group['accepted']:
                    references.setdefault(group['group_id'], []).append(label)
            if profile['accepted'] != all(group['accepted'] for group in profile['groups']):
                _fail('Bilan de profil incohérent. / Inconsistent profile summary.')
        registration = frame.get('registration')
        _state(registration, ('accepted', 'refused'))
        _false_flags(registration, ('global_transform_defined', 'formal_registration_covariance_available',
            'intergroup_covariance_available', 'pixel_pipeline_qualified', 'real_images_authorized',
            'identities_confirmed', 'motion_validated'))
        if any(name in registration for name in ('R', 'T')):
            _fail('Transformation globale interdite. / Global transform is not defined.')
        _ordered(registration.get('groups'), 'group_id', GROUP_IDS)
        for group in registration['groups']:
            _state(group, ('accepted', 'refused', 'unavailable'))
            _false_flags(group, ('formal_registration_covariance_available', 'intergroup_covariance_available',
                'pixel_pipeline_qualified', 'real_images_authorized', 'identities_confirmed', 'motion_validated'))
            is_reference = frame['epoch'] == 0
            if (group.get('is_reference_epoch') is not is_reference
                    or type(group.get('reference_identity_by_definition')) is not bool
                    or type(group.get('independent_control_test_performed')) is not bool):
                _fail('Marqueurs E0 invalides. / Invalid E0 markers.')
            if group['status'] == 'unavailable':
                if (group.get('R') is not None or group.get('T') is not None
                        or group.get('controls') != []
                        or group['reference_identity_by_definition']
                        or group['independent_control_test_performed']):
                    _fail('Transformation indisponible exposée. / Unavailable transform exposed.')
            else:
                # FR : Contrôler la présence, sans interpréter R/T ni les centres.
                # EN: Check presence only; do not interpret R/T or centre values.
                rotation = group.get('R')
                if (not isinstance(rotation, list) or len(rotation) != 2
                        or not all(_finite_vector(line, 2) for line in rotation)
                        or not _finite_vector(group.get('T'), 2)
                        or group['reference_identity_by_definition'] is not is_reference
                        or group['independent_control_test_performed'] is is_reference):
                    _fail('Transformation ou identité E0 incohérente. / Invalid transform/E0 state.')
                _ordered(group.get('controls'), 'label', CONTROLS)
                for control in group['controls']:
                    _number_or_missing(control.get('residual_pixels'))
                    if (type(control.get('extrapolated')) is not bool
                            or type(control.get('independent_test')) is not bool
                            or control['independent_test'] is is_reference):
                        _fail('Marqueur de contrôle invalide. / Invalid control marker.')
            _number_or_missing(group.get('training_rms_pixels'))
            if group['group_id'] in references:
                if (group['status'] != 'unavailable' or
                        'reference_stellar_profiles_not_accepted' not in group['refusal_reasons']):
                    _fail('Blocage de référence perdu. / Lost reference-profile blockage.')
            elif 'reference_stellar_profiles_not_accepted' in group['refusal_reasons']:
                _fail('Blocage de référence sans profil refusé. / Reference blockage lacks refused profile.')
            current_refused = any(not profiles[label]['groups'][GROUP_IDS.index(group['group_id'])]['accepted']
                                  for label in LABELS)
            if current_refused and group['status'] != 'unavailable':
                _fail('Mesure courante refusée avec transformation. / Refused current measurement exposes a transform.')
            if ('current_stellar_profiles_not_accepted' in group['refusal_reasons'] and not current_refused):
                _fail('Blocage courant sans profil refusé. / Current blockage lacks a refused profile.')
        if registration['accepted'] != all(group['accepted'] for group in registration['groups']):
            _fail('Bilan de recalage incohérent. / Inconsistent registration summary.')
    return document


def _fixture():
    """FR : Écrire des états déclarés ; aucune simulation d'image ou mesure.
    EN: Declare educational states without rendering an image or fitting pixels.
    The two reference failures and late control refusal were fixed in ROADMAP.
    """
    frames = []
    for epoch in range(8):
        profiles = {}
        for label in LABELS:
            groups = []
            for index, group_id in enumerate(GROUP_IDS):
                cases = []
                for case_id in VARIANTS:
                    cases.append(dict(case_id=case_id, status='accepted', accepted=True,
                        refusal_reasons=[], centre_native_pixels=[100., 100.],
                        formal_centre_covariance_pixels2=[[.04, 0.], [0., .04]],
                        centre_max_standard_error_pixels=.2, weighted_rss_per_dof=1.,
                        **({} if case_id == 'primary' else dict(distance_from_primary_pixels=.1))))
                if epoch == 0 and label == 'F2' and group_id == 'parity_01':
                    cases[0].update(accepted=False, status='refused',
                        refusal_reasons=['centre_uncertainty_exceeded'],
                        centre_max_standard_error_pixels=.8,
                        formal_centre_covariance_pixels2=[[.64, 0.], [0., .64]])
                    for case in cases[1:]:
                        case.update(accepted=False, status='not_run_primary_refused',
                            refusal_reasons=['primary_refused'], centre_native_pixels=None,
                            formal_centre_covariance_pixels2=None,
                            centre_max_standard_error_pixels=None)
                        case.pop('weighted_rss_per_dof')
                        case.pop('distance_from_primary_pixels')
                if epoch == 0 and label == 'C2' and group_id == 'parity_00':
                    cases[2].update(accepted=False, status='refused',
                        refusal_reasons=['sensitivity_distance_exceeded_or_unavailable'],
                        distance_from_primary_pixels=.9)
                accepted = all(case['accepted'] for case in cases)
                groups.append(dict(group_id=group_id, parity_yx=[index // 2, index % 2],
                    accepted=accepted, status='accepted' if accepted else 'refused',
                    refusal_reasons=[] if accepted else [
                        'primary_refused' if not cases[0]['accepted'] else 'one_or_more_sensitivities_refused'],
                    cases=cases, **{key: copy.deepcopy(cases[0][key]) for key in
                        ('centre_native_pixels', 'formal_centre_covariance_pixels2',
                         'centre_max_standard_error_pixels')}))
            accepted = all(group['accepted'] for group in groups)
            profiles[label] = dict(profile_id='guided_stellar_prf_by_parity_v1',
                accepted=accepted, status='accepted' if accepted else 'refused',
                refusal_reasons=[] if accepted else ['one_or_more_groups_refused'],
                common_centre_defined=False, intergroup_covariance_available=False, groups=groups)
        registered = []
        for group_id in GROUP_IDS:
            unavailable = group_id in ('parity_00', 'parity_01')
            late = epoch == 5 and group_id == 'parity_11'
            accepted = not (unavailable or late)
            controls = [] if unavailable else [dict(label=label, residual_pixels=2.4 if late and label == 'C1' else 0.,
                extrapolated=label == 'C2', independent_test=epoch != 0) for label in CONTROLS]
            registered.append(dict(group_id=group_id, accepted=accepted,
                status='unavailable' if unavailable else 'refused' if late else 'accepted',
                refusal_reasons=['reference_stellar_profiles_not_accepted'] if unavailable else
                    ['control_residual_exceeded'] if late else [],
                R=None if unavailable else [[1., 0.], [0., 1.]],
                T=None if unavailable else [0., 0.], training_rms_pixels=None if unavailable else 0.,
                controls=controls, is_reference_epoch=epoch == 0,
                reference_identity_by_definition=epoch == 0 and not unavailable,
                independent_control_test_performed=epoch != 0 and not unavailable))
        accepted = all(group['accepted'] for group in registered)
        frames.append(dict(epoch=epoch, status='processed', reason=None, profiles=profiles,
            registration=dict(accepted=accepted, status='accepted' if accepted else 'refused',
                refusal_reasons=[] if accepted else ['one_or_more_groups_refused_or_unavailable'],
                groups=registered)))
    actual = dict(COUNTS)
    actual['processed_frames'] = actual.pop('frames')
    return dict(schema=FIXTURE_SCHEMA, input_kind='declared_synthetic_states',
        no_pixels_or_fitting=True, declaration='Decisions fictives declarees / Declared fictional decisions',
        complete=True, execution_complete=True, products_valid=True, exit_code=0, errors=[],
        sources_unchanged=True, inputs_unchanged=True, evidence_unchanged=True,
        source_profile=dict(declared_fixture='ROADMAP T1-S2D-11'),
        source_profile_after=dict(declared_fixture='ROADMAP T1-S2D-11'),
        reference_epoch=0, training_labels=TRAINING, control_labels=CONTROLS,
        expected_counts=copy.deepcopy(COUNTS), actual_counts=actual, frames=frames)


def _metrics(case):
    """FR : Une valeur absente reste absente ; aucune valeur zéro inventée.
    EN: Missing values remain missing; never substitute a zero or derive a value.
    """
    return {name: dict(value=case.get(name), availability='recorded' if case.get(name) is not None else 'missing',
        field_present=name in case, frozen_limit=limit, unit=unit, source=source,
        source_sha256=SOURCE_PINS[source]) for name, (limit, unit, source) in METRICS.items()}


def _explain(document):
    """FR : Compter et recopier les décisions, sans admission nouvelle.
    EN: Count and copy recorded decisions without any new admission.
    """
    counts = Counter(COUNTS)
    refused, skipped, registrations, propagation, identities = [], [], [], [], []
    reason_counts = Counter()
    reason_locations = {}
    all_groups, reference_blockers = {}, []

    def catalog(row, location):
        for reason in row['refusal_reasons']:
            reason_counts[reason] += 1
            reason_locations.setdefault(reason, []).append(location)

    for frame in document['frames']:
        epoch = frame['epoch']
        for label in LABELS:
            profile = frame['profiles'][label]
            counts['profiles_accepted' if profile['accepted'] else 'profiles_refused'] += 1
            catalog(profile, dict(layer='profile', epoch=epoch, label=label))
            for group in profile['groups']:
                group_id = group['group_id']
                all_groups[epoch, label, group_id] = group
                counts['measurement_groups_accepted' if group['accepted'] else 'measurement_groups_refused'] += 1
                catalog(group, dict(layer='measurement_group', epoch=epoch, label=label, group_id=group_id))
                for case in group['cases']:
                    state = 'accepted' if case['accepted'] else 'skipped' if case['status'] == 'not_run_primary_refused' else 'refused'
                    counts['variants_' + state] += 1
                    row = dict(epoch=epoch, label=label, role='training' if label in TRAINING else 'mandatory_control',
                        group_id=group_id, case_id=case['case_id'], status=case['status'],
                        refusal_reasons=list(case['refusal_reasons']), metrics=_metrics(case))
                    catalog(case, dict(layer='variant', **{key: row[key] for key in ('epoch', 'label', 'group_id', 'case_id')}))
                    if state == 'refused':
                        refused.append(row)
                    elif state == 'skipped':
                        skipped.append(row)
        catalog(frame['registration'], dict(layer='registration', epoch=epoch))
        for group in frame['registration']['groups']:
            group_id = group['group_id']
            counts['registration_' + group['status']] += 1
            location = dict(layer='registration_group', epoch=epoch, group_id=group_id)
            catalog(group, location)
            inherited = 'reference_stellar_profiles_not_accepted' in group['refusal_reasons']
            propagation.append(dict(epoch=epoch, group_id=group_id, status=group['status'],
                inherited_reference_block=inherited, refusal_reasons=list(group['refusal_reasons']),
                R_present=group.get('R') is not None, T_present=group.get('T') is not None,
                reference_identity_by_definition=group['reference_identity_by_definition'],
                independent_control_test_performed=group['independent_control_test_performed'],
                extrapolation=[dict(label=c['label'], extrapolated=c['extrapolated']) for c in group['controls']]))
            if group['reference_identity_by_definition']:
                identities.append(dict(epoch=epoch, group_id=group_id, independent=False))
            if not group['accepted']:
                registrations.append(dict(epoch=epoch, group_id=group_id, status=group['status'],
                    inherited_reference_block=inherited, refusal_reasons=list(group['refusal_reasons']),
                    training_rms_pixels=group.get('training_rms_pixels'), frozen_training_limit_pixels=1.5,
                    controls=[dict(label=c['label'], residual_pixels=c.get('residual_pixels'),
                        availability='missing' if c.get('residual_pixels') is None else 'recorded',
                        frozen_limit_pixels=1.5, extrapolated=c['extrapolated'], independent_test=c['independent_test'])
                        for c in group['controls']], source=D8, source_sha256=SOURCE_PINS[D8]))
    for group_id in GROUP_IDS:
        blocking = []
        for label in LABELS:
            group = all_groups[0, label, group_id]
            if not group['accepted']:
                blocking.append(dict(label=label, role='training' if label in TRAINING else 'mandatory_control',
                    refusal_reasons=list(group['refusal_reasons']),
                    refused_variants=[row for row in refused if row['epoch'] == 0 and row['label'] == label and row['group_id'] == group_id]))
        if blocking:
            reference_blockers.append(dict(group_id=group_id, blocking_profiles=blocking,
                dependent_epochs=list(range(8)), dependent_states=8,
                R_absent_all_epochs=True, T_absent_all_epochs=True))
    # FR : Le catalogue conserve aussi les raisons de résumé et d'état sauté.
    # EN: Catalogue summary and skipped-state reasons separately from primary causes.
    reason_catalog = []
    for reason in sorted(reason_counts):
        mapped = REASON_MAP.get(reason)
        reason_catalog.append(dict(reason=reason, occurrences=reason_counts[reason],
            mapping_status='mapped' if mapped else 'unmapped',
            metric_field=mapped[0] if mapped else None, source=mapped[1] if mapped else None,
            source_sha256=SOURCE_PINS[mapped[1]] if mapped else None,
            locations=reason_locations[reason]))
    for key in ('profiles_accepted', 'profiles_refused', 'measurement_groups_accepted',
                'measurement_groups_refused', 'variants_accepted', 'variants_refused', 'variants_skipped',
                'registration_accepted', 'registration_refused', 'registration_unavailable'):
        counts.setdefault(key, 0)
    counts['reference_identities'] = len(identities)
    return dict(counts=dict(counts), measurement_refusals=refused, skipped_variants=skipped,
        registration_refusals=registrations, reference_blockers=reference_blockers,
        propagation=propagation, reason_catalog=reason_catalog, reference_identities=identities,
        recorded_expected_counts=copy.deepcopy(document['expected_counts']),
        recorded_actual_counts=copy.deepcopy(document['actual_counts']))


def _text(value):
    # FR : Échapper le texte embarqué aussi dans Markdown et SVG.
    # EN: Escape embedded text for both Markdown tables and SVG text nodes.
    value = ''.join(character if ord(character) >= 32 else f'\\u{ord(character):04x}' for character in str(value))
    escaped = html.escape(value, quote=True)
    for character in '|\\`[]()!*_#':
        escaped = escaped.replace(character, '&#' + str(ord(character)) + ';')
    return escaped


def _report(result):
    counts = result['counts']
    lines = ['# Refus enregistrés / Recorded refusals', '',
        'Décisions conservées, jamais recalculées. / Recorded decisions are never recalculated.', '',
        'Aucun pixel ni ajustement. / No pixels or fitting.', '',
        'Exemple fictif déclaré. / Declared fictional example.' if result['input_schema'] == FIXTURE_SCHEMA else
        'Rapport conservé ; les détails restent locaux. / Saved report; details remain local.', '',
        '| Effectif / Count | Valeur / Value |', '|---|---:|']
    lines.extend(f'| {_text(key)} | {value} |' for key, value in counts.items())
    lines.extend(['', '## Mesures refusées / Refused measurements', '',
        'Les états sautés sont distincts. / Skipped states are separate.', '',
        '| E | Profil / Profile | Rôle / Role | Groupe / Group | Variante / Variant | Raisons / Reasons |',
        '|---|---|---|---|---|---|'])
    for row in result['measurement_refusals']:
        lines.append('| ' + ' | '.join(_text(row[key]) for key in ('epoch', 'label', 'role', 'group_id', 'case_id'))
                     + ' | ' + '; '.join(_text(reason) for reason in row['refusal_reasons']) + ' |')
        for name, metric in row['metrics'].items():
            value = 'absente / missing' if metric['value'] is None else str(metric['value'])
            lines.append(f'\n{_text(name)}: {_text(value)}; borne figée / frozen limit: {metric["frozen_limit"]} '
                         f'{_text(metric["unit"])}; source: {_text(metric["source"])} ({metric["source_sha256"]}).\n')
    lines.extend(['', '## États non exécutés / Skipped states', ''])
    for row in result['skipped_variants']:
        lines.append(f'- E{row["epoch"]}/{_text(row["label"])}/{_text(row["group_id"])}/{_text(row["case_id"])}: '
                     + '; '.join(_text(reason) for reason in row['refusal_reasons']))
    lines.extend(['', '## Référence et propagation / Reference and propagation', ''])
    for blocker in result['reference_blockers']:
        labels = ', '.join(_text(p['label']) + ' (' + _text(p['role']) + ')' for p in blocker['blocking_profiles'])
        lines.append(f'- {_text(blocker["group_id"])}: {labels}; E0–E7, 8 états indisponibles / unavailable states; R/T absents / absent.')
    lines.extend(['', '| E | Groupe / Group | État / State | Référence bloquante / Reference block |',
                  '|---|---|---|---|'])
    for row in result['propagation']:
        lines.append(f'| {row["epoch"]} | {_text(row["group_id"])} | {_text(row["status"])} | {row["inherited_reference_block"]} |')
    lines.extend(['', '## Refus du recalage / Registration refusals', ''])
    for row in result['registration_refusals']:
        lines.append(f'- E{row["epoch"]}/{_text(row["group_id"])}: {_text(row["status"])}; '
                     + '; '.join(_text(reason) for reason in row['refusal_reasons']))
        for control in row['controls']:
            value = 'absente / missing' if control['residual_pixels'] is None else str(control['residual_pixels'])
            lines.append(f'  {_text(control["label"])}: {_text(value)} pixel; borne figée / frozen limit: 1.5 pixel; '
                         f'extrapolation descriptive: {control["extrapolated"]}; source {_text(D8)} ({SOURCE_PINS[D8]}).')
    lines.extend(['', '## Catalogue des raisons / Reason catalogue', '',
        '| Raison / Reason | Occurrences | Correspondance / Mapping |', '|---|---:|---|'])
    for row in result['reason_catalog']:
        lines.append(f'| {_text(row["reason"])} | {row["occurrences"]} | {_text(row["mapping_status"])} |')
    lines.extend(['', '## Limites / Limits', '',
        'E0 est construit, non indépendant. / E0 is constructed, not independent.', '',
        'Une valeur sous une borne ne prouve pas une admission. / A value below a limit does not prove admission.', '',
        'Les valeurs absentes restent absentes. / Missing values remain missing.', '',
        'Les extrapolations restent descriptives. / Extrapolation markers remain descriptive.', '',
        'Les états sautés ne sont pas de nouvelles causes primaires. / Skipped states are not new primary causes.', '',
        'Aucune cause physique ou incertitude absolue déduite. / No physical cause or absolute uncertainty is inferred.', '',
        '![États des mesures et recalages / Measurement and registration states](reasons.svg)', '',
        'Description : effectifs des décisions enregistrées, refus et états sautés séparés. '
        '/ Description: counts of recorded decisions, with refusals and skipped states separate.'])
    return '\n'.join(lines)


def _svg(result):
    rows = [('Variantes admises / Accepted variants', result['counts']['variants_accepted']),
            ('Variantes refusées / Refused variants', result['counts']['variants_refused']),
            ('Variantes sautées / Skipped variants', result['counts']['variants_skipped']),
            ('Recalages admis / Accepted registrations', result['counts']['registration_accepted']),
            ('Recalages refusés / Refused registrations', result['counts']['registration_refused']),
            ('Recalages indisponibles / Unavailable registrations', result['counts']['registration_unavailable'])]
    body = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 330" role="img" aria-labelledby="title desc">',
        '<title id="title">États enregistrés / Recorded states</title>',
        '<desc id="desc">Refus séparés des états non exécutés. Aucun nouvel ajustement. '
        '/ Refusals separate from skipped states. No new fitting. '
        + _text('; '.join(f'{label}: {count}' for label, count in rows)) + '</desc>',
        '<rect width="960" height="330" fill="white"/>',
        '<g font-family="sans-serif" font-size="18" fill="#17212b">']
    for index, (label, count) in enumerate(rows):
        y = 42 + index * 44
        body.extend([f'<text x="16" y="{y}">{_text(label)}</text>',
            f'<rect x="520" y="{y-18}" width="{320*count/800:.3f}" height="22" fill="#244f76"/>',
            f'<text x="860" y="{y}">{count}</text>'])
    body.extend(['<text x="16" y="315">E0 construit, non indépendant / E0 constructed, not independent</text>', '</g></svg>'])
    return '\n'.join(body)


def demo(output):
    """FR : Créer un nouveau dossier fictif. EN: Create a new fictional folder."""
    before = _source_profile()
    document = _fixture()
    _validate(document)
    if _source_profile() != before:
        _fail('Sources modifiées. / Sources changed.')
    out = _new(output)
    _write(out / 'fixture.json', document, json_document=True)
    return document


def diagnose(report_path, *, expected_sha, output):
    """FR : Diagnostiquer ce seul JSON ; tout échec garde un code technique.
    EN: Diagnose only this JSON; any technical failure remains an error.
    The expected digest is mandatory. Saved provenance paths are never opened.
    """
    if not isinstance(expected_sha, str) or not SHA256.fullmatch(expected_sha):
        _fail('SHA-256 requis. / A complete expected SHA-256 is required.')
    path = _safe_local(report_path)
    if path.suffix.lower() != '.json':
        _fail('Rapport JSON requis. / A JSON report is required.')
    before = _source_profile()
    if path.stat().st_size > MAX_JSON_BYTES or _sha(path) != expected_sha.lower():
        _fail('Empreinte ou taille refusée. / Input digest or size refused.')
    document = _load(path)
    _validate(document)
    out = _new(output)
    try:
        result = dict(schema='gar-stellar-parity-refusal-diagnosis-1', complete=False,
            products_valid=False, exit_code=2, input_schema=document['schema'],
            input_sha256=expected_sha.lower(), input_path=path.relative_to(BENCHMARK_BASE).as_posix(),
            input_kind=document['input_kind'], source_profile=before, source_profile_after=None,
            recorded_decisions_authoritative=True, criteria_reevaluated=False,
            pixels_read=False, fit_performed=False, embedded_paths_followed=False,
            common_centre_computed=False, transform_computed=False,
            absolute_uncertainty_inferred=False, physical_cause_inferred=False,
            **_explain(document))
        # FR : Rendre d'abord en mémoire, puis revérifier avant toute sortie valide.
        # EN: Render in memory, then recheck before publishing any valid products.
        report, svg = _report(result), _svg(result)
        after = _source_profile()
        if after != before or _sha(path) != expected_sha.lower():
            _fail('Source ou entrée modifiée. / Source or input changed during diagnosis.')
        result.update(complete=True, products_valid=True, exit_code=0,
                      source_profile_after=after, sources_unchanged=True, inputs_unchanged=True)
        _write(out / 'report.md', report)
        _write(out / 'reasons.svg', svg)
        # FR : Contrôle final après les médias, avant le JSON canonique.
        # EN: Recheck after media writes, before the canonical completed JSON.
        if _source_profile() != before or _sha(path) != expected_sha.lower():
            _fail('Intégrité modifiée après rendu. / Integrity changed after rendering.')
        _write(out / 'diagnosis.json', result, json_document=True)
        return result
    except Exception as exc:
        _write(out / 'failure.json', dict(complete=False, products_valid=False, exit_code=2,
            error=type(exc).__name__ + ': ' + str(exc)), json_document=True)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    child = commands.add_parser('demo', help='Exemple JSON déclaré / Declared JSON example')
    child.add_argument('output', type=Path)
    child = commands.add_parser('diagnose', help='Lire un seul JSON / Read one JSON only')
    child.add_argument('report', type=Path)
    child.add_argument('--expected-sha', required=True)
    child.add_argument('--output', required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'demo':
            demo(args.output)
        else:
            diagnose(args.report, expected_sha=args.expected_sha, output=args.output)
        return 0
    except (ValueError, OSError, TypeError, KeyError, RecursionError, OverflowError) as exc:
        print('Diagnostic interrompu / Diagnostic stopped: ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
