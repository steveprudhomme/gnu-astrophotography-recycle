# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Quatre recalages de coordonnées déclarées, sans transformation globale.
EN: Register declared coordinates separately in four native parity groups.

Three fixed training labels determine each rigid transform; two fixed controls
are excluded from fitting. This coordinate contract does not qualify pixels,
stellar identity, physical colours, astrometry or real moving objects.
"""
import copy
import hashlib
import importlib.util
import math
from numbers import Real
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PROFILE_ID = 'stellar_parity_registration_v1'
GROUP_IDS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
PARENT_SOURCE_PINS = {
    'examples/guided_stellar_prf_by_parity.py':
        '7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4',
    'examples/validate_stellar_prf_by_parity_open.py':
        '16c6558a7651cee473ef02dce4dd7c669ca32bf5e977dda22c8b465a815ad3da',
    'src/gar/registration.py':
        '23828292730f324a4a06ba5b247187fd21aa1eeb01bd8e4dfda90c46d3d709da',
    'examples/guided_stellar_prf_wide_start.py':
        '694d795eb646ea90b1ab5a873423e590d2cb5c977fd4ffb5a3413dfdfb2ff1a6',
}
PARAMETERS = dict(profile_id=PROFILE_ID, group_ids=list(GROUP_IDS), training_count=3,
    control_count=2, minimum_triangle_height_pixels=20., maximum_training_rms_pixels=1.5,
    maximum_control_residual_pixels=1.5, transform='reference = R @ current + T',
    rotation_determinant=1, scale_fitted=False, shear_fitted=False,
    associations_searched=False, replacement_points_allowed=False,
    reference_requires_identical_measurements=True, extrapolation_is_descriptive=True,
    global_transform_defined=False, formal_registration_covariance_available=False,
    intergroup_covariance_available=False, pixel_pipeline_qualified=False,
    real_images_authorized=False)


def _check_parent_sources():
    """FR : Vérifier la filiation sans importer détecteur, moteur ou ajusteur.
    EN: Check parent bytes without importing a detector, pixel engine or fitter.
    """
    for name, expected in PARENT_SOURCE_PINS.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError('Source parente différente. / Frozen parent differs: ' + name)


_check_parent_sources()


def _validator():
    """FR : Charger seulement le validateur exact, jamais son moteur différé.
    EN: Load only the exact validator; never call its deferred pixel engine.
    """
    _check_parent_sources()
    path = ROOT / 'examples/validate_stellar_prf_by_parity_open.py'
    spec = importlib.util.spec_from_file_location('_gar_registration_parity_contract', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module._validate_result


def adapt_profiles(profiles_by_label):
    """FR : Extraire les groupes admis, sans calculer ou moyenner de centre.
    EN: Extract each group's admission, without calculating or averaging centres.
    A top-level refusal does not erase another group's valid admission.
    Exact D7 profile validation checks all twenty states before extraction.
    """
    if (not isinstance(profiles_by_label, dict) or not profiles_by_label
            or any(not isinstance(label, str) or not label for label in profiles_by_label)):
        raise ValueError('Profils étiquetés requis. / Nonempty labelled profiles required.')
    validate = _validator()
    result = {group_id: {} for group_id in GROUP_IDS}
    for label, profile in profiles_by_label.items():
        validate(profile)
        for group in profile['groups']:
            result[group['group_id']][label] = dict(accepted=group['accepted'],
                centre_native_pixels=copy.deepcopy(group['centre_native_pixels']))
    return result


def rigid_fit(source, target):
    """Column-vector convention: target = R @ source + t; determinant +1."""
    a, b = source.mean(axis=0), target.mean(axis=0)
    left, _, right = np.linalg.svd((source-a).T @ (target-b))
    rotation = right.T @ np.diag([1., np.linalg.det(right.T @ left.T)]) @ left.T
    return rotation, b-rotation@a


# FR : Copie explicite de la petite formule historique ci-dessus, source épinglée
# 2382829... ; les moyennes concernent trois repères d'un seul groupe.
# EN: Explicit copy of the pinned historical formula above, source 2382829... .
# Its means centre three training points within one group, never across groups.


def _geometry(points):
    """FR : Hauteur minimale du triangle, en pixels natifs.
    EN: Minimum training-triangle height in native pixels, without a new cutoff.
    """
    p = np.asarray(points, dtype=float)
    longest = max(np.linalg.norm(p[a]-p[b]) for a, b in ((0, 1), (1, 2), (2, 0)))
    cross = float(np.linalg.det(np.column_stack([p[1]-p[0], p[2]-p[0]])))
    return abs(cross)/longest if longest > 0 else 0.


def _labels(training_labels, control_labels):
    """FR : Les rôles sont fixés par l'appelant, sans choix de remplaçant.
    EN: Caller-specified roles are fixed, with no substitute point selection.
    """
    if (not isinstance(training_labels, (list, tuple)) or not isinstance(control_labels, (list, tuple))
            or len(training_labels) != 3 or len(control_labels) != 2):
        raise ValueError('Trois F et deux C requis. / Three training and two control labels required.')
    labels = [*training_labels, *control_labels]
    if any(not isinstance(label, str) or not label for label in labels) or len(set(labels)) != 5:
        raise ValueError('Cinq rôles distincts requis. / Five distinct labelled roles required.')
    return labels


def _group_coordinates(by_group, group_id, labels, side):
    """FR : Refuser un groupe incomplet sans inventer de coordonnées nulles.
    EN: Refuse incomplete groups rather than inventing zero-valued coordinates.
    Nonfinite or malformed values stay local failures, preserving other groups.
    """
    if not isinstance(by_group, dict) or group_id not in by_group:
        raise ValueError(side + '_group_missing')
    group = by_group[group_id]
    if not isinstance(group, dict) or set(group) != set(labels):
        raise ValueError(side + '_label_set_incomplete_or_unexpected')
    positions = []
    for label in labels:
        row = group[label]
        if (not isinstance(row, dict) or set(row) != {'accepted', 'centre_native_pixels'}
                or type(row['accepted']) is not bool):
            raise ValueError(side + '_measurement_contract_invalid')
        if not row['accepted']:
            raise ValueError(side + '_stellar_profiles_not_accepted')
        centre = row['centre_native_pixels']
        if (not isinstance(centre, (list, tuple)) or len(centre) != 2 or any(
                isinstance(v, (bool, np.bool_)) or not isinstance(v, Real) or not math.isfinite(v)
                for v in centre)):
            raise ValueError(side + '_accepted_centres_invalid')
        positions.append(centre)
    return np.asarray(positions, dtype=float)


def _empty_group(group_id, is_reference):
    return dict(group_id=group_id, accepted=False, status='unavailable', refusal_reasons=[],
        R=None, T=None, training_rms_pixels=None, triangle_minimum_heights_pixels=None,
        reference_training_triangle_height_pixels=None, current_training_triangle_height_pixels=None,
        controls=[], independent_control_test_performed=False, is_reference_epoch=is_reference,
        reference_identity_by_definition=False, formal_registration_covariance_available=False,
        intergroup_covariance_available=False, identities_confirmed=False, motion_validated=False,
        pixel_pipeline_qualified=False, real_images_authorized=False)


def register_epoch(current_by_group, reference_by_group, *, training_labels,
                   control_labels, is_reference=False):
    """FR : Quatre transformations séparées, trois repères et deux contrôles.
    EN: Return four separate transforms from three training and two control labels.
    Reference failure or degeneracy blocks its own group without R/T. E0 requires
    equal current/reference values before imposing identity by construction.
    """
    labels = _labels(training_labels, control_labels)
    if type(is_reference) is not bool:
        raise ValueError('Drapeau E0 booléen requis. / Boolean reference flag required.')
    # FR : Une clé inconnue invalide le schéma ; une clé attendue absente
    # reste une indisponibilité locale, traitée dans la boucle ci-dessous.
    # EN: Unknown group keys invalidate the schema. Missing expected keys stay
    # local unavailable states handled below, preserving the other groups.
    for by_group in (current_by_group, reference_by_group):
        if isinstance(by_group, dict) and set(by_group) - set(GROUP_IDS):
            raise ValueError('Groupe inconnu. / Unknown group identifier.')
    output = dict(profile_id=PROFILE_ID, accepted=False, status='unavailable',
        refusal_reasons=[], groups=[], global_transform_defined=False,
        formal_registration_covariance_available=False, intergroup_covariance_available=False,
        pixel_pipeline_qualified=False, real_images_authorized=False,
        identities_confirmed=False, motion_validated=False)
    for group_id in GROUP_IDS:
        result = _empty_group(group_id, is_reference)
        try:
            # FR : La référence défectueuse garde priorité, pour toute époque.
            # EN: A bad reference has priority and blocks this group at every epoch.
            reference_all = _group_coordinates(reference_by_group, group_id, labels, 'reference')
            reference = reference_all[:3]
            reference_height = _geometry(reference)
            if not math.isfinite(reference_height):
                raise ValueError('reference_triangle_geometry_nonfinite')
            result['reference_training_triangle_height_pixels'] = reference_height
            if reference_height < 20:
                raise ValueError('insufficient_reference_training_triangle_height')
            current_all = _group_coordinates(current_by_group, group_id, labels, 'current')
            current = current_all[:3]
            current_height = _geometry(current)
            if not math.isfinite(current_height):
                raise ValueError('current_triangle_geometry_nonfinite')
            result['current_training_triangle_height_pixels'] = current_height
            result['triangle_minimum_heights_pixels'] = [current_height, reference_height]
            if current_height < 20:
                raise ValueError('insufficient_current_training_triangle_height')
            if is_reference and not np.array_equal(current_all, reference_all):
                raise ValueError('reference_epoch_measurements_not_identical')
            rotation, translation = (np.eye(2), np.zeros(2)) if is_reference else rigid_fit(current, reference)
            if not np.isfinite(rotation).all() or not np.isfinite(translation).all():
                raise ValueError('transformation_nonfinite')
            residual = np.linalg.norm(current @ rotation.T + translation-reference, axis=1)
            rms = float(np.sqrt(np.mean(residual**2)))
            if not math.isfinite(rms):
                raise ValueError('training_residual_nonfinite')
            result.update(R=rotation.tolist(), T=translation.tolist(), training_rms_pixels=rms,
                independent_control_test_performed=not is_reference,
                reference_identity_by_definition=is_reference)
            for index, label in enumerate(control_labels, start=3):
                point, target = current_all[index], reference_all[index]
                displacement = rotation @ point + translation-target
                barycentric = np.linalg.solve(np.vstack([reference.T, np.ones(3)]), np.r_[target, 1.])
                norm = float(np.linalg.norm(displacement))
                if not math.isfinite(norm) or not np.isfinite(barycentric).all():
                    raise ValueError('control_diagnostic_nonfinite')
                result['controls'].append(dict(label=label, residual_vector_pixels=displacement.tolist(),
                    residual_pixels=norm,
                    extrapolated=bool(np.any(barycentric < 0)),
                    reference_triangle_barycentric=barycentric.tolist(), independent_test=not is_reference))
            if rms > 1.5:
                result['refusal_reasons'].append('training_rms_exceeded')
            if any(control['residual_pixels'] > 1.5 for control in result['controls']):
                result['refusal_reasons'].append('control_residual_exceeded')
            result['accepted'] = not result['refusal_reasons']
            result['status'] = 'accepted' if result['accepted'] else 'refused'
        except (ValueError, RuntimeError, FloatingPointError, OverflowError, np.linalg.LinAlgError) as exc:
            # FR : Une opération incomplète n'expose jamais une transformation partielle.
            # EN: An incomplete operation never exposes a partial transformation.
            result.update(R=None, T=None, training_rms_pixels=None, controls=[],
                independent_control_test_performed=False, reference_identity_by_definition=False,
                accepted=False, status='unavailable')
            result['refusal_reasons'].append(str(exc))
        output['groups'].append(result)
    output['accepted'] = all(group['accepted'] for group in output['groups'])
    output['status'] = 'accepted' if output['accepted'] else 'refused'
    output['refusal_reasons'] = [] if output['accepted'] else ['one_or_more_groups_refused_or_unavailable']
    return output
