# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Expliquer les critères de modèles conservés, sans nouveau recalage.

Lire uniquement le survey et les résultats JSON explicitement liés. Comparer
les métriques natives aux six critères gelés ne valide ni une image, ni une WCS,
ni l'horloge. Les modèles appartiennent à leur fenêtre, pas à une pose globale.

EN: Explain saved model criteria without fitting again. Read only the survey
and explicitly linked JSON window results. Comparing saved native-pixel metrics
with six frozen criteria qualifies neither images, WCS nor clock. Models belong
to their window; a frame-level cached model is not a substitute.
"""
import argparse
from copy import deepcopy
import hashlib
import json
import math
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))

from gar import registration
from gar.archive_privacy import private_root
from gar.astrometry import local_path
from gar.workset import no_links


CRITERIA = dict(registration.CRITERIA)
# FR : Les noms restent ceux du contrat. Ne jamais chercher un meilleur modèle.
# EN: Keep contract names; never search for a more favourable model here.
GATES = {
    'min_training': ('training', 'matches', 'ge', 'stars', True, None),
    'min_control': ('control', 'matches', 'ge', 'stars', True, None),
    'median_max_pixels': ('control', 'median_pixels', 'le', 'native_pixels', False, None),
    'p95_max_pixels': ('control', 'p95_pixels', 'le', 'native_pixels', False, None),
    'min_grid_cells': ('control', 'grid_cells_occupied', 'ge', 'grid_cells', True, 9),
    'required_quadrants': ('control', 'quadrants_occupied', 'eq', 'quadrants', True, 4),
}
STATUSES = ('pass', 'fail', 'unknown', 'malformed')


def _flag(model, name):
    """FR : Ne pas convertir 0/1 en booléens. EN: Never coerce 0/1 into booleans."""
    if name not in model:
        return None, 'missing'
    return (model[name], 'valid') if type(model[name]) is bool else (None, 'malformed')


def _metric(model, group, name):
    """FR : Séparer absence et forme invalide. EN: Separate missing and bad shape."""
    container = model
    for key in ('metrics', group):
        if key not in container:
            return None, 'unknown', 'metric_missing'
        container = container[key]
        if not isinstance(container, dict):
            return None, 'malformed', 'metric_container_not_object'
    if name not in container:
        return None, 'unknown', 'metric_missing'
    return container[name], None, None


def assess_model(model):
    """FR : Comparer six portes, sans corriger les décisions enregistrées.

    Une référence identité sans métriques reste à part. Une valeur manquante
    reste inconnue ; booléen numérique, non-fini ou mauvais domaine est mal formé.
    Les résidus requièrent explicitement units='native_pixels'. Le verdict strict
    n'est calculable que lorsque les six métriques sont valides.

    EN: Compare six gates without changing recorded decisions. An identity
    reference without metrics is separate. Missing values stay unknown; numeric
    booleans, nonfinite values and invalid domains are malformed. Residuals require
    explicit native-pixel units. All six valid metrics are needed for a strict
    verdict. This check neither refits a model nor validates its matrix.
    """
    absent = model is None
    wrong_shape = model is not None and not isinstance(model, dict)
    model = model if isinstance(model, dict) else {}
    strict, strict_state = _flag(model, 'strict_criteria_passed')
    usable, usable_state = _flag(model, 'model_usable')
    flag_states = dict(strict_criteria_passed=strict_state, model_usable=usable_state)
    identity = model.get('reference_identity') is True and 'metrics' not in model
    optional_bad = [key for key in ('reference_identity', 'exploratory_only')
                    if key in model and type(model[key]) is not bool]
    gates = {}
    for key, (group, metric, comparison, unit, integer, ceiling) in GATES.items():
        observed, status, reason = _metric(model, group, metric)
        if identity:
            observed, status, reason = None, 'unknown', 'identity_reference_not_measured'
        elif wrong_shape:
            observed, status, reason = None, 'malformed', 'model_not_object'
        elif absent:
            observed, status, reason = None, 'unknown', 'model_missing'
        elif unit == 'native_pixels' and 'units' not in model:
            observed, status, reason = None, 'unknown', 'units_missing'
        elif unit == 'native_pixels' and (type(model['units']) is not str or model['units'] != 'native_pixels'):
            observed, status, reason = None, 'malformed', 'units_not_native_pixels'
        if status is None:
            try:
                valid = (type(observed) is int if integer else type(observed) in (int, float))
                valid = (valid and math.isfinite(observed) and observed >= 0
                         and (ceiling is None or observed <= ceiling))
            except (TypeError, ValueError, OverflowError):
                valid = False
            if not valid:
                observed, status, reason = None, 'malformed', 'invalid_metric_value'
            else:
                required = CRITERIA[key]
                passed = (observed >= required if comparison == 'ge' else
                          observed <= required if comparison == 'le' else observed == required)
                status, reason = ('pass', 'criterion_satisfied') if passed else ('fail', 'criterion_failed')
        gates[key] = dict(status=status, observed=observed if status in ('pass', 'fail') else None,
                          required=CRITERIA[key], comparison=comparison, unit=unit,
                          source_path=f'metrics.{group}.{metric}', reason=reason)
    states = [gate['status'] for gate in gates.values()]
    computed = all(state == 'pass' for state in states) if all(
        state in ('pass', 'fail') for state in states) else None
    malformed = wrong_shape or optional_bad or 'malformed' in states or 'malformed' in flag_states.values()
    state = ('reference_identity' if identity else 'malformed' if malformed else
             'unknown' if 'unknown' in states else 'assessed')
    disagreements = []
    consistency = 'not_applicable' if identity else 'unknown'
    exploratory = model.get('exploratory_only') is True
    if identity:
        # FR : L'identité déclare un repère utilisable, pas six métriques réussies.
        # EN: Identity declares a usable reference, not six successful metrics.
        if usable_state == 'valid' and usable is False:
            disagreements.append('identity_reference_model_unusable')
        if strict_state == 'valid' and strict is True:
            disagreements.append('identity_reference_strict_verdict_without_metrics')
        if disagreements:
            consistency = 'inconsistent'
        elif usable_state != 'valid' or optional_bad or strict_state == 'malformed':
            consistency = 'unknown'
    if not identity and computed is not None:
        if strict_state == 'valid' and strict != computed:
            disagreements.append('strict_criteria_passed')
        if usable_state == 'valid' and usable != computed and not (
                computed is False and usable is True and exploratory):
            disagreements.append('model_usable')
        if disagreements:
            consistency = 'inconsistent'
        elif strict_state == usable_state == 'valid' and not optional_bad:
            consistency = 'consistent'
    return dict(model_state=state, gates=gates, computed_strict_criteria_passed=computed,
                reported_strict_criteria_passed=strict, reported_model_usable=usable,
                recorded_flag_states=flag_states, verdict_consistency=consistency,
                verdict_disagreements=disagreements, exploratory_only=exploratory,
                malformed_optional_flags=optional_bad,
                clock_qualified=False, absolute_astrometry_qualified=False,
                matrix_revalidated=False, model_refitted=False)


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Clé JSON répétée / Duplicate JSON key: '+key)
        result[key] = value
    return result


def _read_json(path, watched):
    """FR : Signer les octets réellement lus. EN: Hash exactly the bytes read."""
    if not no_links(path):
        raise ValueError('Liens et jonctions refusés / Links and junctions refused.')
    raw = path.read_bytes()
    watched[str(path)] = hashlib.sha256(raw).hexdigest()
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=_unique_object)


def _safe_value(value):
    """FR : Ne pas écrire NaN dans le diagnostic. EN: Never emit JSON NaN."""
    if isinstance(value, dict):
        return {key: _safe_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_safe_value(item) for item in value]
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return deepcopy(value)


def _json_path(path, base):
    """FR : Refuser l'extérieur avant ouverture. EN: Reject outside before opening."""
    safe = local_path(path, base)
    if safe.suffix.lower() != '.json':
        raise ValueError('Rapport JSON explicite requis / Explicit JSON report required.')
    if safe.exists() and not safe.is_file():
        raise ValueError('Fichier JSON régulier requis / Regular JSON file required.')
    return safe


def _historical_sources(survey, current):
    """FR : Distinguer critères actuels et sources déclarées dans l'ancien essai.

    Une signature absente reste inconnue ; elle n'est pas reconstruite depuis
    les fichiers présents. EN: An absent historical signature stays unknown;
    never reconstruct it from the currently available source files.
    """
    signature = survey.get('source_signature')
    malformed = 'source_signature' in survey and not isinstance(signature, dict)
    package = signature.get('package_sources') if isinstance(signature, dict) else None
    malformed = malformed or (isinstance(signature, dict) and 'package_sources' in signature
                              and not isinstance(package, dict))
    rows = {}
    for name, actual in current.items():
        declared = package.get(name) if isinstance(package, dict) else None
        if malformed:
            status, declared = 'malformed', None
        elif not isinstance(package, dict) or name not in package:
            status = 'missing'
        elif (not isinstance(declared, str) or len(declared) != 64
              or any(char not in '0123456789abcdefABCDEF' for char in declared)):
            status, declared = 'malformed', None
        else:
            declared = declared.lower()
            status = 'matched' if declared == actual else 'mismatch'
        rows[name] = dict(path='src/gar/'+name, status=status,
                          declared_sha256=declared, current_sha256=actual)
    states = [row['status'] for row in rows.values()]
    state = ('malformed' if 'malformed' in states else 'mismatch' if 'mismatch' in states
             else 'unknown' if 'missing' in states else 'matched')
    return dict(status=state, same_historical_criteria_verified=state == 'matched', sources=rows,
                limitation='absent_signature_is_not_reconstructed; comparison_covers_two_declared_source_files_only')


def diagnose_survey(survey_path, output, *, local_root):
    """FR : Relire les modèles par fenêtre dans une sortie privée neuve.

    Les seuls chemins de données ouverts sont le survey et ses result_path JSON.
    Les chemins d'observation mentionnés dans ces rapports ne sont jamais sondés.
    Une porte échouée n'est pas une cause physique démontrée. Les anciennes
    erreurs et décisions restent visibles, même si le diagnostic les contredit.

    EN: Read window-local saved models into a fresh private output. Open only the
    survey and its explicit JSON result_path entries, never observation paths
    mentioned within them. A failed gate is not an established physical cause.
    Retain old errors and decisions even when the diagnostic contradicts them.
    """
    base = Path(os.path.abspath(local_root))
    if not no_links(base) or not base.is_dir():
        raise ValueError('Racine locale existante sans lien requise / Existing link-free local root required.')
    base = base.resolve()
    survey_path, output = _json_path(survey_path, base), local_path(output, base)
    if output.exists():
        raise ValueError('Choisir une sortie neuve / Choose a fresh output directory.')
    if output in survey_path.parents:
        raise ValueError('La sortie ne peut contenir une entrée / Output cannot contain an input.')
    watched = {}
    survey = _read_json(survey_path, watched)
    if not isinstance(survey, dict) or not isinstance(survey.get('windows'), list) or not survey['windows']:
        raise ValueError('Survey avec liste non vide de fenêtres requis / Survey with nonempty windows required.')
    selected, seen = [], set()
    # FR : Valider toutes les références avant de créer la sortie ou d'ouvrir
    # un résultat. Aucune recherche de fichier par suffixe ou remplacement.
    # EN: Validate all pointers before output creation or reading any result.
    # Never discover or substitute a result through filename suffix matching.
    for window in survey['windows']:
        if (not isinstance(window, dict) or not isinstance(window.get('window_id'), str)
                or not window['window_id'] or window['window_id'] in seen
                or not isinstance(window.get('session_id'), str) or not window['session_id']
                or not isinstance(window.get('frame_ids'), list) or not window['frame_ids']
                or any(not isinstance(fid, str) or not fid for fid in window['frame_ids'])
                or len(set(window['frame_ids'])) != len(window['frame_ids'])
                or not isinstance(window.get('result_path'), str) or not window['result_path']):
            raise ValueError('Référence de fenêtre incorrecte / Invalid window reference.')
        seen.add(window['window_id'])
        declared = Path(window['result_path'])
        result_path = _json_path(declared if declared.is_absolute() else survey_path.parent/declared, base)
        if result_path == survey_path or output in result_path.parents:
            raise ValueError('Entrée et sortie imbriquées / Conflicting input and output.')
        selected.append((window, result_path))
    criteria_path = Path(registration.__file__).resolve()
    processing_path = ROOT/'src/gar/archive_processing.py'
    source_hashes = {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                     for path in (criteria_path, processing_path, Path(__file__).resolve())}
    historical = _historical_sources(survey, {
        'registration.py': source_hashes[str(criteria_path)],
        'archive_processing.py': source_hashes[str(processing_path)]})
    windows = []
    coverage = dict(window_count=len(selected), windows_read=0, windows_unavailable=0,
                    model_count=0, model_states={key: 0 for key in
                        ('assessed', 'reference_identity', 'unknown', 'malformed')},
                    gate_states={key: {state: 0 for state in STATUSES} for key in GATES},
                    computed_strict_pass=0, computed_strict_fail=0,
                    computed_strict_unknown=0, inconsistent_models=0)
    complete = historical['status'] not in ('mismatch', 'malformed')
    for window, result_path in selected:
        entry = dict(window_id=window['window_id'], session_id=window['session_id'],
                     frame_ids=list(window['frame_ids']), result_path=str(result_path),
                     saved_window_status=_safe_value(window.get('status')), models=[], issues=[])
        try:
            record = _read_json(result_path, watched)
            if not isinstance(record, dict):
                raise ValueError('Résultat non objet / Result is not an object.')
            if any(record.get(key) != window[key] for key in ('window_id', 'session_id', 'frame_ids')):
                raise ValueError('Identité de fenêtre contradictoire / Window identity mismatch.')
            models = record.get('frames_models', {})
            if not isinstance(models, dict):
                raise ValueError('Table de modèles incorrecte / Invalid models object.')
            if set(models)-set(window['frame_ids']):
                entry['issues'].append('models_outside_declared_window')
            entry.update(saved_window_status=_safe_value(record.get('status')),
                         saved_diagnostics=_safe_value(record.get('diagnostics', {})),
                         saved_load_preflight=_safe_value(record.get('load_preflight')),
                         saved_error=_safe_value(record.get('error')),
                         saved_elapsed_seconds=_safe_value(record.get('elapsed_seconds')),
                         result_read=True)
            coverage['windows_read'] += 1
        except (OSError, ValueError, TypeError, KeyError) as exc:
            models = {}
            entry.update(result_read=False, read_error=f'{type(exc).__name__}: {exc}')
            coverage['windows_unavailable'] += 1
            complete = False
        for position, fid in enumerate(window['frame_ids']):
            assessed = assess_model(models.get(fid))
            if assessed['model_state'] == 'reference_identity' and position != 0:
                assessed['verdict_consistency'] = 'inconsistent'
                assessed['verdict_disagreements'].append('identity_reference_not_first_frame')
            entry['models'].append(dict(frame_id=fid, **assessed))
            coverage['model_count'] += 1
            coverage['model_states'][assessed['model_state']] += 1
            for key, gate in assessed['gates'].items():
                coverage['gate_states'][key][gate['status']] += 1
            computed = assessed['computed_strict_criteria_passed']
            coverage['computed_strict_unknown' if computed is None else
                     'computed_strict_pass' if computed else 'computed_strict_fail'] += 1
            if assessed['verdict_consistency'] == 'inconsistent':
                coverage['inconsistent_models'] += 1
            if (assessed['model_state'] not in ('assessed', 'reference_identity')
                    or assessed['verdict_consistency'] not in ('consistent', 'not_applicable')
                    or assessed['malformed_optional_flags']
                    or 'malformed' in assessed['recorded_flag_states'].values()):
                complete = False
        if entry['issues']:
            complete = False
        windows.append(entry)
    unchanged, changed = True, []
    for path, expected in {**watched, **source_hashes}.items():
        try:
            if path in watched:
                local_path(path, base)
            matches = hashlib.sha256(Path(path).read_bytes()).hexdigest() == expected
        except (OSError, ValueError):
            matches = False
        if not matches:
            unchanged = False
            changed.append(path)
    complete = complete and unchanged
    result = dict(diagnostic_schema_version='1.0', status='complete' if complete else 'partial',
                  diagnostic_complete=bool(complete), criteria=dict(CRITERIA),
                  criteria_source=dict(path='src/gar/registration.py', sha256=source_hashes[str(criteria_path)]),
                  recipe_sha256=source_hashes[str(Path(__file__).resolve())],
                  survey_sha256=watched[str(survey_path)], input_sha256=watched,
                  historical_source_compatibility=historical,
                  inputs_unchanged=unchanged, changed_inputs=changed, coverage=coverage, windows=windows,
                  scope='saved_registration_criteria_only_no_new_fit',
                  models_from_window_results_only=True, observation_paths_accessed=False,
                  pixels_read=False, detector_run=False, model_refitted=False,
                  clock_qualified=False, absolute_astrometry_qualified=False,
                  physical_cause_established=False, new_candidate_count=0,
                  limitation='window_refusal_is_not_failure_of_every_frame; identity_reference_is_not_astrometric_success')
    output.mkdir(parents=True, exist_ok=False)
    (output/'diagnostic.json').write_text(json.dumps(result, ensure_ascii=False, indent=2,
                                                    allow_nan=False), encoding='utf-8')
    return result


def main(argv=None):
    """FR : Codes 0 complet, 2 partiel, 1 entrée refusée. EN: Exit status contract.

    Un diagnostic complet peut expliquer des critères échoués ; le code 0 ne
    transforme pas ce refus en réussite scientifique. EN: A complete diagnostic
    may explain failed criteria; exit 0 does not turn refusal into scientific success.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('survey', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--local-root', type=Path, default=Path.cwd()/'local')
    args = parser.parse_args(argv)
    try:
        base = private_root(args.local_root, Path.cwd()/'local')
        result = diagnose_survey(args.survey, args.output, local_root=base)
        print(json.dumps(dict(status=result['status'], coverage=result['coverage'],
                              inputs_unchanged=result['inputs_unchanged']), ensure_ascii=False))
        return 0 if result['diagnostic_complete'] else 2
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f'Erreur / Error: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
