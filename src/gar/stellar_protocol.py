# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Sceller un protocole futur, sans image ou appel au détecteur.
EN: Seal a future protocol, without images or detector calls. This contract is
not an extractor and provides no evidence of improved recovery.
"""
from copy import deepcopy
import hashlib
from importlib.metadata import version
from inspect import signature
import json
from pathlib import Path

from photutils.detection import DAOStarFinder

from .registration import CRITERIA, PARAMETERS
from .workset import no_links


SOURCE_FILES = (
    'src/gar/registration.py',
    'src/gar/archive_processing.py',
    'src/gar/stellar_protocol.py',
)


def build_protocol(root):
    """FR : Déclarer paramètres, unités, graines et sources ; ne rien simuler.
    EN: Declare parameters, units, seeds and source pins; simulate nothing.
    Only the three named local Python sources are read. No input path is taken
    from an observation manifest. Each call returns an independent JSON value.
    """
    root = Path(root).absolute()
    pins = {}
    for name in SOURCE_FILES:
        path = root / name
        if not no_links(path) or not path.is_file():
            raise ValueError('Source locale sans lien requise. / Local unlinked source required.')
        pins[name] = hashlib.sha256(path.read_bytes()).hexdigest()

    # FR : Capturer les valeurs par défaut sans construire de détecteur.
    # EN: Capture installed defaults without constructing a detector. The
    # dependency version is pinned; defaults must not drift between arms.
    defaults = {}
    for name, parameter in signature(DAOStarFinder).parameters.items():
        if name not in ('threshold', 'fwhm'):
            if parameter.default is parameter.empty:
                raise ValueError('Défaut inconnu. / Unknown detector default: ' + name)
            value = parameter.default
            try:
                json.dumps(value, allow_nan=False)
            except TypeError:
                if repr(value) != '<deprecated>':
                    raise ValueError('Défaut non représentable. / Unsupported default: ' + name)
                # FR : Ne jamais transmettre ce marqueur comme argument.
                # EN: This records omission, never an argument value to pass.
                value = 'omit_installed_deprecated_argument'
            defaults[name] = value
    defaults.update(min_separation=4, exclude_border=True)

    baseline = dict(parameters=deepcopy(PARAMETERS), finder_options=defaults,
                    noise=dict(sigma_clip=3, maxiters=5, statistic='sigma_clipped_stats'),
                    reduction='2_by_2_mean',
                    mask='any_nonfinite_or_native_value_ge_65000_per_block',
                    masked_fill='background_before_background_subtraction',
                    centres='native_zero_based_2_times_reduced_plus_0.5',
                    selection='finite_centres_flux_then_margin_then_min3_then_isolation',
                    ordering='descending_flux_stable',
                    registration=dict(source_control_count='max(1,N//4)',
                                      spatial_split_seed=20261118,
                                      criteria=deepcopy(CRITERIA),
                                      reference_matching='separate_mutual_matches_per_group'))
    candidate = deepcopy(baseline)
    candidate['parameters']['binned_fwhm'] = 3

    # FR : Les deux ensembles sont déclarés, jamais générés ou consultés ici.
    # EN: Declare both sets; neither is generated or opened by this module.
    scenes = []
    for i, (name, count, width) in enumerate((
            ('rich', 64, 4), ('broad', 64, 6), ('sparse', 32, 4), ('noise_only', 0, 4))):
        scenes.append(dict(id=name, sources=count, native_fwhm_pixels=width,
                           frames=8, native_shape=[512, 512],
                           design_seed=2027010100+i, reserved_seed=2027010200+i))
    return dict(
        schema='gar-stellar-protocol-1',
        status='prepared_not_executed',
        source_pins=pins,
        dependencies={name: version(name) for name in ('numpy', 'scipy', 'astropy', 'photutils')},
        allowed_difference='parameters.binned_fwhm:2->3_reduced_pixels',
        baseline=baseline, candidate=candidate, scenes=scenes,
        scene_recipe=dict(
            rng='numpy.random.Generator(PCG64(seed))',
            draw_order='centres_then_fluxes_then_noise_frame_order',
            centres='uniform[32,480),x_then_y_per_trial,reject_if_distance_lt_24,accept_in_draw_order',
            maximum_centre_trials=100000,
            total_flux_adu='uniform[2000,6000),one_draw_per_accepted_source',
            background_adu=1000, independent_gaussian_noise_sigma_adu=8,
            psf='point_sampled_circular_gaussian_F_over_2pi_sigma2; sigma=FWHM/sqrt(8ln2)',
            pixels='float64,native_zero_based_integer_centres,no_clipping,no_poisson',
            translations_native_pixels=[[0, 0], [.6, -.4], [1.2, -.8], [1.8, -1.2],
                                         [2.4, -1.6], [3, -2], [3.6, -2.4], [4.2, -2.8]],
            shared_inputs_between_arms=True, masks_in_scenes=False,
            rendering_order='background_plus_sources_in_accepted_order_then_noise',
            fail_on_generation_error=True),
        measurements=dict(
            truth_match='maximum_cardinality_one_to_one_then_minimum_total_squared_distance',
            truth_radius_native_pixels=3,
            truth_radius_is_admission_gate=False,
            tie_break='lexicographic_truth_then_detection_index',
            measures=['truth_recovered_per_frame', 'unmatched_detections_per_frame',
                      'centroid_error_median_p95_native_pixels', 'counts_before_after_filters',
                      'reserved_control_capacity', 'all_six_registration_gates'],
            report_zero_denominators_as='not_applicable',
            assess_false_matches_against_noise_only=True,
            no_tuning_after_reserved=True,
            keep_all_failures=True,
            equal_noise_multiplier_is_equal_false_alarm_probability=False),
        future_resource_guard=dict(seconds_max=600, resident_bytes_strictly_below=4*1024**3,
                                   free_ram_bytes_strictly_above=1024**3,
                                   free_disk_bytes_strictly_above=3*1024**3,
                                   max_frames=8, parallel_runs=1,
                                   unit_of_run='one_scene_one_arm', automatic_retry=False),
        experiment_executed=False, reserved_scenes_opened=False,
        real_images_used=False, recovery_qualified=False,
    )


def validate_protocol(protocol, root):
    """FR : Refuser tout écart au contrat, y compris les sources ou dépendances.
    EN: Reject every deviation, including changed sources or dependencies.
    Validation checks declarations only. It does not run the future resource
    guard, detector, truth matcher or registration. It certifies no recovery.
    """
    expected = build_protocol(root)
    # FR : Comparer les types JSON ; True ne doit pas passer pour 1.
    # EN: Compare JSON types so True cannot silently replace the number 1.
    if json.dumps(protocol, sort_keys=True, allow_nan=False) != json.dumps(expected, sort_keys=True, allow_nan=False):
        raise ValueError('Protocole modifié ou périmé. / Changed or stale protocol.')
    return dict(status='valid_prepared_protocol', source_pins_checked=len(SOURCE_FILES),
                experiment_executed=False, reserved_scenes_opened=False,
                real_images_used=False, recovery_qualified=False)
