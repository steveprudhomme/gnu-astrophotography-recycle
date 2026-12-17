# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Examiner l'algèbre du bruit dans un JSON, sans refaire les mesures.
EN: Inspect noise algebra in one JSON without repeating measurements.

Only the named report and pinned source bytes are read. D11 is the sole
imported project module; numerical calculators and embedded paths stay inert.
Predictions are conditional scale factors, never new covariances or admissions.
"""
import argparse
from collections import Counter
import copy
import hashlib
import html
import importlib.util
import json
import math
from pathlib import Path
import stat
import sys

ROOT = Path(__file__).resolve().parents[1]
D11_PATH = ROOT / 'examples/diagnose_stellar_parity_refusals.py'
D11_SHA256 = 'a2b6ca4a7080546623a24cf84d0810121b91d51663e6dfc1486821c3393184bf'
FACTORS = (0.5, 1., 2.)
RATIO_TOLERANCE = 1e-9
SCHEMA = 'gar-stellar-noise-branch-audit-1'
_PARENT = None


def _parent():
    """FR : Exécuter seulement les octets D11 vérifiés, sans cache compilé.
    EN: Execute only verified D11 bytes, without a compiled-source cache.
    A file-loader reread between hashing and execution would break this pin.
    """
    global _PARENT
    if _PARENT is None:
        for path in (D11_PATH, *D11_PATH.parents):
            info = path.lstat()
            if (stat.S_ISLNK(info.st_mode) or getattr(path, 'is_junction', lambda: False)()
                    or getattr(info, 'st_file_attributes', 0) &
                    getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 1024)):
                raise ValueError('Source liée refusée. / Linked source refused.')
        if D11_PATH.stat().st_size > 256 * 1024:
            raise ValueError('Source D11 trop grande. / D11 source too large.')
        raw = D11_PATH.read_bytes()
        if hashlib.sha256(raw).hexdigest() != D11_SHA256:
            raise ValueError('Source D11 différente. / Frozen D11 source changed.')
        spec = importlib.util.spec_from_file_location('_gar_noise_audit_d11', D11_PATH)
        module = importlib.util.module_from_spec(spec)
        exec(compile(raw, str(D11_PATH), 'exec'), module.__dict__)
        _PARENT = module
    return _PARENT


def _source_profile():
    """FR : Hacher les quatre parents et cet outil, sans import numérique.
    EN: Hash four parent sources and this tool without numerical imports.
    """
    parent = _parent()
    historical = parent._source_profile()
    if historical['diagnostic_sha256'] != D11_SHA256:
        raise ValueError('Filiation D11 modifiée. / D11 provenance changed.')
    return dict(d11_sha256=D11_SHA256, sources=historical['sources'],
                audit_sha256=parent._sha(Path(__file__)))


def _number(value, name, *, minimum=0., strict=False, integer=False):
    """FR : Une absence reste absente ; un booléen n'est jamais un nombre.
    EN: Preserve absence; a Boolean is never a numeric measurement.
    """
    if value is None:
        return None
    if (type(value) not in ((int,) if integer else (int, float))
            or not math.isfinite(value) or value < minimum or (strict and value == minimum)):
        raise ValueError('Nombre enregistré invalide / Invalid recorded number: ' + name)
    return value


def _matrix(value, size, name):
    """FR : Contrôler la structure, sans calculer une covariance ou sa précision.
    EN: Check structure without computing covariance or its precision.
    Symmetry and positive diagonal do not constitute a positive-definiteness audit.
    """
    if value is None:
        return None
    if (not isinstance(value, list) or len(value) != size
            or any(not isinstance(line, list) or len(line) != size for line in value)):
        raise ValueError('Dimension de covariance invalide / Invalid covariance shape: ' + name)
    for i, line in enumerate(value):
        for j, element in enumerate(line):
            if type(element) not in (int, float) or not math.isfinite(element):
                raise ValueError('Covariance non numérique / Nonnumeric covariance: ' + name)
    for i, line in enumerate(value):
        for j, element in enumerate(line):
            if (i == j and element <= 0) or not math.isclose(
                    element, value[j][i], rel_tol=1e-9, abs_tol=1e-12):
                raise ValueError('Covariance mal formée / Malformed covariance: ' + name)
    return value


def _prerequisites(case):
    """FR : Séparer conditions satisfaites, non satisfaites et inconnues.
    EN: Separate met, unmet and unknown numerical prerequisites.
    These checks never establish an unchanged optimum after a hypothetical refit.
    """
    def check(status, **details):
        return dict(status=status, **details)

    convergence = case.get('nonlinear_success')
    if convergence is not None and type(convergence) is not bool:
        raise ValueError('Convergence non booléenne. / Convergence must be Boolean.')
    expected = 7 if case['case_id'] == 'constant_background' else 9
    count = _number(case.get('full_parameter_count'), 'full_parameter_count',
                    minimum=0, strict=True, integer=True)
    if count is not None and count != expected:
        raise ValueError('Dimension des paramètres différente. / Parameter dimension differs.')
    rank = _number(case.get('full_jacobian_rank'), 'full_jacobian_rank', integer=True)
    if rank is not None and rank > expected:
        raise ValueError('Rang impossible. / Impossible Jacobian rank.')
    condition = _number(case.get('normalised_jacobian_condition'),
                        'normalised_jacobian_condition', minimum=1.)
    full = _matrix(case.get('formal_parameter_covariance'), expected, 'full')
    centre = _matrix(case.get('formal_centre_covariance_pixels2'), 2, 'centre')
    conditional = case.get('conditional_covariance')
    if conditional is not None and type(conditional) is not bool:
        raise ValueError('Drapeau de covariance invalide. / Invalid covariance flag.')
    active_values = []
    missing_bounds = []
    recorded_bounds = {}
    for name, size in (('linear_active_bounds', expected-5), ('nonlinear_active_bounds', 5)):
        value = case.get(name)
        recorded_bounds[name] = copy.deepcopy(value)
        if value is None:
            missing_bounds.append(name)
        elif (not isinstance(value, list) or len(value) != size
              # FR : D7 peut écrire 0.0 ; conserver le nombre exact sans conversion.
              # EN: D7 can write 0.0; preserve the exact number without conversion.
              or any(type(v) not in (int, float) or not math.isfinite(v)
                     or v not in (-1, 0, 1) for v in value)):
            raise ValueError('Bornes actives invalides / Invalid active bounds: ' + name)
        else:
            active_values.extend(value)
    bounds_status = ('not_met' if any(active_values) else 'unknown' if missing_bounds else 'met')
    covariance_status = 'unknown' if full is None or centre is None else 'met'
    if conditional is False:
        covariance_status = 'not_met'
    elif conditional is None and covariance_status == 'met':
        covariance_status = 'unknown'
    return dict(
        convergence=check('unknown' if convergence is None else 'met' if convergence else 'not_met',
                          recorded_success=convergence),
        rank=check('unknown' if rank is None or count is None else 'met' if rank == count else 'not_met',
                   recorded_rank=rank, recorded_parameter_count=count, expected_parameter_count=expected),
        condition=check('unknown' if condition is None else 'met' if condition <= 1e8 else 'not_met',
                        recorded_condition=condition, frozen_maximum=1e8),
        covariance_presence=check(covariance_status, full_matrix_present=full is not None,
                                  centre_matrix_present=centre is not None,
                                  recorded_conditional_flag=conditional,
                                  positive_definiteness_verified=False),
        bounds=check(bounds_status, missing_fields=missing_bounds, **recorded_bounds))


def _rows(document):
    """FR : Garder les 800 états, y compris les cas sans calcul ou sans champs.
    EN: Retain all 800 states, including unrun cases and missing fields.
    Ratio classification is exact; tolerance checks consistency, not branch choice.
    """
    parent = _parent()
    rows = []
    for frame in document['frames']:
        for label in parent.LABELS:
            for group in frame['profiles'][label]['groups']:
                background = group.get('background_proxy')
                if background is not None and not isinstance(background, dict):
                    raise ValueError('Proxy de fond invalide. / Invalid background proxy object.')
                for case in group['cases']:
                    raw_values = dict(noise_proxy_adu=None if background is None else background.get('noise_proxy_adu'),
                        weighted_rss=case.get('weighted_rss'), degrees_of_freedom=case.get('degrees_of_freedom'),
                        weighted_rss_per_dof=case.get('weighted_rss_per_dof'))
                    values = dict(
                        noise_proxy_adu=_number(raw_values['noise_proxy_adu'], 'noise_proxy_adu', strict=True),
                        weighted_rss=_number(raw_values['weighted_rss'], 'weighted_rss'),
                        degrees_of_freedom=_number(raw_values['degrees_of_freedom'], 'degrees_of_freedom',
                                                  integer=True, strict=True),
                        weighted_rss_per_dof=_number(raw_values['weighted_rss_per_dof'], 'weighted_rss_per_dof'))
                    prerequisites = _prerequisites(case)
                    prerequisite_states = [item['status'] for item in prerequisites.values()]
                    applicability = ('not_met' if 'not_met' in prerequisite_states else
                                     'unknown' if 'unknown' in prerequisite_states else
                                     'recorded_prerequisites_met')
                    missing = [name for name, value in values.items() if value is None]
                    ratio = values['weighted_rss_per_dof']
                    rss, dof = values['weighted_rss'], values['degrees_of_freedom']
                    ratio_checked = rss is not None and dof is not None and ratio is not None
                    if ratio_checked:
                        actual = rss/dof
                        if abs(actual-ratio)/max(1., abs(actual), abs(ratio)) > RATIO_TOLERANCE:
                            raise ValueError('Ratio RSS/nu incohérent. / Inconsistent recorded RSS/nu ratio.')
                    skipped = case['status'] == 'not_run_primary_refused'
                    state = 'not_run' if skipped else 'missing_fields' if missing else 'classified'
                    branch = None
                    predictions = []
                    if state == 'classified':
                        branch = 'proxy' if ratio < 1 else 'boundary' if ratio == 1 else 'residual_floor'
                        for factor in FACTORS:
                            scaling = max(factor*factor, ratio)/max(1., ratio)
                            predictions.append(dict(noise_factor=factor, covariance_factor=scaling,
                                                    standard_error_factor=math.sqrt(scaling)))
                    presence = {}
                    for name in values:
                        container = background if name == 'noise_proxy_adu' else case
                        presence[name] = ('missing' if container is None or name not in container
                                          else 'null' if container[name] is None else 'present')
                    rows.append(dict(epoch=frame['epoch'], label=label,
                        role='training' if label in parent.TRAINING else 'control',
                        group_id=group['group_id'], case_id=case['case_id'],
                        recorded_status=case['status'], recorded_accepted=case['accepted'],
                        recorded_refusal_reasons=copy.deepcopy(case['refusal_reasons']),
                        audit_state=state, missing_fields=missing, field_presence=presence,
                        **values, ratio_consistency_checked=ratio_checked, branch=branch,
                        conditional_predictions=predictions, numerical_prerequisites=prerequisites,
                        prediction_applicability=applicability,
                        fixed_optimum_verified=False, predictions_conditional_only=True,
                        covariance_relation_verified=False))
    return rows


def _counts(rows):
    def tally(values, keys):
        counter = Counter(values)
        return {key: counter[key] for key in keys}
    return dict(variant_states=len(rows),
        audit_states=tally((r['audit_state'] for r in rows), ('classified', 'missing_fields', 'not_run')),
        branches=tally((r['branch'] for r in rows), ('proxy', 'boundary', 'residual_floor')),
        recorded_statuses=tally((r['recorded_status'] for r in rows),
                                ('accepted', 'refused', 'not_run_primary_refused')),
        prerequisite_statuses=tally((p['status'] for r in rows for p in r['numerical_prerequisites'].values()),
                                    ('met', 'not_met', 'unknown')))


def _algebra_controls():
    """FR : Comparer les réponses scalaires déclarées, sans ajustement d'image.
    EN: Compare declared scalar answers without fitting any image.
    These arithmetic controls do not test H3 on real or synthetic pixels.
    """
    controls = []
    for proxy, expected in ((1., [4., 4., 4.]), (8., [16., 64., 256.])):
        predicted = [max((factor*proxy)**2, 4.) for factor in FACTORS]
        controls.append(dict(raw_jacobian=1., raw_rss=4., degrees_of_freedom=1,
            baseline_noise_proxy=proxy, noise_factors=list(FACTORS),
            expected_covariances=expected, algebraic_covariances=predicted,
            answers_match=predicted == expected, fit_performed=False))
    return controls


def _report(result):
    """FR : Rapport bilingue sans interprétation d'admission ou de cause.
    EN: Bilingual report without admission or physical-cause interpretation.
    """
    counts = result['counts']
    lines = ['# Branches de bruit / Noise branches', '',
        'Lecture JSON et algèbre seulement. / JSON inspection and algebra only.',
        'Aucun pixel, ajustement ou covariance recalculée. / No pixels, fit or recomputed covariance.',
        'Les décisions enregistrées restent inchangées. / Recorded decisions stay unchanged.', '',
        '## Comptes / Counts', '', '| Objet / Item | Nombre / Count |', '|---|---:|',
        '| États conservés / Retained states | ' + str(counts['variant_states']) + ' |']
    for category in ('audit_states', 'branches', 'recorded_statuses', 'prerequisite_statuses'):
        for key, count in counts[category].items():
            lines.append('| ' + category + '.' + key + ' | ' + str(count) + ' |')
    lines += ['', '## Conditions / Conditions', '',
        '`r=RSS/nu`; branches exactes / exact branches: `r<1`, `r=1`, `r>1`.',
        'Ratio vérifié à / Ratio checked at `1e-9`; aucune tolérance de reclassement / no branch tolerance.',
        '`C(f)/C(1)=max(f²,r)/max(1,r)`; `SE(f)/SE(1)=sqrt(C(f)/C(1))`.',
        'Facteurs fixes / Fixed factors: `0.5,1,2`.',
        'Optimum, Jacobien, pixels et bornes supposés fixes, jamais vérifiés par un nouvel ajustement.',
        'Optimum, Jacobian, pixels and bounds are assumed unchanged, never verified by a refit.',
        '`met` décrit seulement les champs conservés ; `unknown` reste inconnu, `not_met` reste non satisfait.',
        '`met` describes recorded fields only; `unknown` stays unknown and `not_met` stays unmet.',
        '`prediction_applicability` sépare conditions enregistrées satisfaites, inconnues ou non satisfaites.',
        '`prediction_applicability` separates met recorded prerequisites from unknown or unmet prerequisites.',
        'Les facteurs restent des expressions formelles si ces conditions manquent ou échouent.',
        'Factors remain formal expressions when prerequisites are missing or unmet; no covariance relation is verified.',
        'Présence, structure et symétrie ne prouvent pas une covariance définie positive.',
        'Presence, structure and symmetry do not establish positive-definite covariance.', '',
        '## Registre complet / Complete ledger', '',
        'Les 800 lignes et facteurs sont dans `audit.json`; aucune ligne manquante n’est remplacée par zéro.',
        'All 800 rows and factors are in `audit.json`; missing values are never replaced with zero.',
        'Les témoins scalaires sont des contrôles algébriques déclarés, pas une validation expérimentale de H3.',
        'Scalar controls are declared arithmetic checks, not experimental H3 validation.',
        'Aucune nouvelle admission, précision instrumentale, identité ou cause physique déduite.',
        'No new admission, instrumental precision, identity or physical cause is inferred.']
    return '\n'.join(lines)


def _svg(result):
    """FR : Dessiner les comptes avec texte équivalent et couleurs non essentielles.
    EN: Draw counts with equivalent text and no colour-only information.
    """
    rows = [(name, value) for name, value in result['counts']['audit_states'].items()]
    rows += [(name, value) for name, value in result['counts']['branches'].items()]
    description = '; '.join(name + ': ' + str(value) for name, value in rows)
    elements = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="400" viewBox="0 0 760 400" role="img" aria-labelledby="title desc">',
        '<title id="title">Branches de bruit / Noise branches</title>',
        '<desc id="desc">' + html.escape(description) + '. JSON et algèbre seulement / JSON and algebra only.</desc>',
        '<rect width="760" height="400" fill="white"/>',
        '<g fill="#17212b" font-family="sans-serif" font-size="18">',
        '<text x="24" y="35">États conservés / Retained states: ' + str(result['counts']['variant_states']) + '</text>']
    maximum = max([value for _, value in rows] + [1])
    for index, (name, value) in enumerate(rows):
        y = 78 + 44*index
        elements.append('<text x="24" y="' + str(y) + '">' + html.escape(name) + ': ' + str(value) + '</text>')
        elements.append('<rect x="330" y="' + str(y-19) + '" width="' + str(390*value/maximum) +
                        '" height="24" fill="#205c85"/>')
    elements += ['<text x="24" y="365">Aucun réajustement / No refit. Facteurs conditionnels / Conditional factors.</text>',
                 '</g></svg>']
    return '\n'.join(elements)


def demo(output):
    """FR : Enrichir les états fictifs D11, sans simuler une observation.
    EN: Enrich declared D11 states without simulating an observation.
    Ratios are assigned cyclically to computed cases only; decisions stay intact.
    """
    parent = _parent()
    before = _source_profile()
    document = parent._fixture()
    document['declaration'] = 'Etats et bruit declares, sans pixels / Declared states and noise, no pixels'
    document['source_profile'] = dict(declared_fixture='ROADMAP T1-S2D-13', audit_source=before)
    document['source_profile_after'] = copy.deepcopy(document['source_profile'])
    index = 0
    for frame in document['frames']:
        for label in parent.LABELS:
            for group in frame['profiles'][label]['groups']:
                group['background_proxy'] = dict(noise_proxy_adu=8.)
                for case in group['cases']:
                    if case['status'] == 'not_run_primary_refused':
                        continue
                    ratio = (0.0625, 1., 4.)[index % 3]
                    index += 1
                    count = 7 if case['case_id'] == 'constant_background' else 9
                    case.update(weighted_rss=100*ratio, degrees_of_freedom=100,
                        weighted_rss_per_dof=ratio, full_parameter_count=count,
                        full_jacobian_rank=count, normalised_jacobian_condition=2.,
                        nonlinear_success=True, conditional_covariance=True,
                        linear_active_bounds=[0]*(count-5), nonlinear_active_bounds=[0]*5,
                        formal_parameter_covariance=[[(case['formal_centre_covariance_pixels2'][i][i]
                                                       if i < 2 else 1.) if i == j else 0. for j in range(count)]
                                                      for i in range(count)])
    parent._validate(document)
    _rows(document)
    if _source_profile() != before:
        raise ValueError('Sources modifiées. / Sources changed during declaration.')
    out = parent._new(output)
    parent._write(out / 'fixture.json', document, json_document=True)
    if _source_profile() != before:
        parent._write(out / 'failure.json', dict(complete=False, products_valid=False, exit_code=2,
            error='Sources changed during demo write'), json_document=True)
        raise ValueError('Sources modifiées. / Sources changed during declaration write.')
    return document


def audit(report_path, *, expected_sha, output):
    """FR : Examiner le seul JSON nommé ; préserver refus et absences.
    EN: Audit only the named JSON, preserving refusals and missing values.
    Returned completion means faithful JSON/algebra inspection, not fit validation.
    """
    parent = _parent()
    if not isinstance(expected_sha, str) or not parent.SHA256.fullmatch(expected_sha):
        raise ValueError('SHA-256 complet requis. / A complete expected SHA-256 is required.')
    path = parent._safe_local(report_path)
    if path.suffix.lower() != '.json':
        raise ValueError('Seul un JSON nommé est permis. / Only a named JSON report is allowed.')
    before = _source_profile()
    if parent._sha(path) != expected_sha.lower():
        raise ValueError('Empreinte différente. / Input digest differs.')
    document = parent._validate(parent._load(path))
    rows = _rows(document)
    if len(rows) != 800:
        raise ValueError('Registre différent de 800 états. / Ledger must retain 800 states.')
    out = parent._new(output)
    try:
        result = dict(schema=SCHEMA, complete=False, products_valid=False, exit_code=2,
            input_schema=document['schema'], input_kind=document['input_kind'],
            input_sha256=expected_sha.lower(), input_path=path.relative_to(parent.BENCHMARK_BASE).as_posix(),
            source_profile=before, source_profile_after=None,
            recorded_decisions_authoritative=True, criteria_reevaluated=False,
            pixels_read=False, fit_performed=False, embedded_paths_followed=False,
            covariance_recomputed=False, fixed_optimum_verified=False,
            physical_cause_inferred=False, absolute_uncertainty_inferred=False,
            predictions_conditional_only=True, noise_factors=list(FACTORS),
            completion_scope='through_final_source_and_input_check_only',
            immutable_after_return_claimed=False,
            ratio_relative_tolerance=RATIO_TOLERANCE, rows=rows, counts=_counts(rows),
            algebra_controls=_algebra_controls())
        if not all(control['answers_match'] for control in result['algebra_controls']):
            raise ValueError('Témoin algébrique différent. / Algebraic control differs.')
        report, svg = _report(result), _svg(result)
        after = _source_profile()
        if after != before or parent._sha(path) != expected_sha.lower():
            raise ValueError('Source ou entrée modifiée. / Source or input changed during audit.')
        parent._write(out / 'report.md', report)
        parent._write(out / 'branches.svg', svg)
        if _source_profile() != before or parent._sha(path) != expected_sha.lower():
            raise ValueError('Intégrité modifiée après rendu. / Integrity changed after rendering.')
        result.update(complete=True, products_valid=True, exit_code=0,
                      source_profile_after=after, sources_unchanged=True, inputs_unchanged=True)
        parent._write(out / 'audit.json', result, json_document=True)
        try:
            if _source_profile() != before or parent._sha(path) != expected_sha.lower():
                raise ValueError('Intégrité modifiée après JSON. / Integrity changed after final JSON write.')
        except Exception as exc:
            # FR : Seul notre fichier neuf est invalidé ; garder ses lignes partielles.
            # EN: Invalidate only our new file and retain all partial ledger rows.
            result.update(complete=False, products_valid=False, exit_code=2,
                          sources_unchanged=False, inputs_unchanged=False,
                          source_profile_after=None, integrity_verified=False,
                          integrity_error=type(exc).__name__ + ': ' + str(exc))
            destination = parent._safe_local(out / 'audit.json')
            with destination.open('w', encoding='utf-8', newline='\n') as stream:
                json.dump(result, stream, ensure_ascii=False, indent=2, allow_nan=False)
                stream.write('\n')
            raise
        return result
    except Exception as exc:
        parent._write(out / 'failure.json', dict(complete=False, products_valid=False, exit_code=2,
            error=type(exc).__name__ + ': ' + str(exc)), json_document=True)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    child = commands.add_parser('demo', help='Déclarer un exemple JSON / Declare a JSON example')
    child.add_argument('output', type=Path)
    child = commands.add_parser('audit', help='Examiner le seul rapport JSON / Audit the named JSON report')
    child.add_argument('report', type=Path)
    child.add_argument('--expected-sha', required=True)
    child.add_argument('--output', required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'demo':
            demo(args.output)
        else:
            audit(args.report, expected_sha=args.expected_sha, output=args.output)
        return 0
    except (ValueError, OSError, TypeError, KeyError, RecursionError, OverflowError) as exc:
        print('Audit interrompu / Audit stopped: ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
