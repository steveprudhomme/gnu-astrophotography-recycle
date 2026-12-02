# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tracer onze tableaux inventés, sans exécuter une recette orbitale.

Les positions sont des degrés locaux fictifs, les temps des secondes relatives.
Ce programme observe un calcul historique et ses dépendances numériques. Il ne
propose aucune correction et ne qualifie ni identité, ni horloge, ni résultat réel.
EN: Trace eleven invented arrays without executing an orbital recipe. Positions
use fictional local degrees and times use relative seconds. This observes a
historical calculation and its numerical dependencies, without proposing a fix
or qualifying identity, clock accuracy or any real result.
"""
from pathlib import Path
import argparse
import ast
import copy
import csv
import hashlib
import json
import os
import stat
import warnings

import numpy as np


ROOT = Path(__file__).resolve().parents[1]


def compatible_intervals(offsets,along,exposure):
    """FR : Copie isolée fidèle ; aucun filtrage ajouté. EN: Faithful isolated copy."""
    if np.nanmin(along)>0 or np.nanmax(along)<1:return None
    order=np.argsort(along);ta,tb=np.interp([0,1],along[order],offsets[order]);enter,leave=sorted([float(ta),float(tb)])
    if leave-enter>exposure:return None
    return dict(predicted_field_entry_offset_seconds=enter,predicted_field_exit_offset_seconds=leave,
        beginning_timestamp_offset_interval=[leave-exposure,enter],
        midpoint_timestamp_offset_interval=[leave-exposure/2,enter+exposure/2],
        ending_timestamp_offset_interval=[leave,enter+exposure],
        uncertainty='conditional_interval_ignores_unquantified_orbit_geometry_clock_errors')


def fixed_cases():
    """FR : Construire exactement les onze cas du plan, sans hasard ni réglage.
    EN: Build exactly the eleven planned cases, without randomness or tuning.
    """
    base = dict(case_id='base', offsets=list(range(-4, 5)),
                xy=list(map(list, zip([-.25,.05,.2,.35,.5,.65,.8,.95,1.25],
                                      [-.004,-.003,-.002,-.001,0,.001,.002,.003,.004]))),
                errors=[0]*9, altitude_degrees=[10.]*9, exposure_seconds=10.)
    cases = [base]
    for index in [0, 3, 2]:
        before = copy.deepcopy(base)
        before['case_id'] = f'error{index}_before'
        before['errors'][index] = 1
        after = copy.deepcopy(before)
        after['case_id'] = f'error{index}_after'
        if index == 0:
            after['xy'][0][0] = -1.
        elif index == 3:
            after['xy'][3][1] = -.1
        else:
            after['xy'][2] = [.21, -.2]
        cases.extend([before, after])
    for name in ['altitude0_negative', 'y3_nan', 'x2_nan', 'x2_duplicate_x3']:
        case = copy.deepcopy(base)
        case['case_id'] = name
        if name == 'altitude0_negative':
            case['altitude_degrees'][0] = -5.
        elif name == 'y3_nan':
            case['xy'][3][1] = float('nan')
        elif name == 'x2_nan':
            case['xy'][2][0] = float('nan')
        else:
            case['xy'][2][0] = case['xy'][3][0]
        cases.append(case)
    return cases


def _safe(value, paths, path='$'):
    """FR : Garder la trace des non-finis remplacés par null dans le JSON.
    EN: Record every nonfinite value replaced by null in JSON.
    """
    if isinstance(value, np.ndarray):
        value = value.tolist()
    if isinstance(value, np.generic):
        value = value.item()
    if isinstance(value, dict):
        return {k: _safe(v, paths, f'{path}.{k}') for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_safe(v, paths, f'{path}[{i}]') for i, v in enumerate(value)]
    if isinstance(value, float) and not np.isfinite(value):
        paths.append(path)
        return None
    return value


def _contributor(index, weight, masks, weight_key):
    return dict(index=int(index), **{weight_key: float(weight)},
                **{key: bool(value[index]) for key, value in masks.items()})


def _gradient_support(offsets, j, masks):
    """FR : Poids du stencil NumPy par défaut (edge_order=1), sans filtrage.
    Un voisin hors segment n'est pas pour autant une erreur de propagation.
    EN: Weights of NumPy's default stencil (edge_order=1), without filtering.
    Being outside the segment does not by itself mean a propagation error.
    """
    if j == 0:
        h = offsets[1] - offsets[0]
        pairs = [(0, -1/h), (1, 1/h)]
    elif j == len(offsets)-1:
        h = offsets[-1] - offsets[-2]
        pairs = [(j-1, -1/h), (j, 1/h)]
    else:
        hs, hd = offsets[j]-offsets[j-1], offsets[j+1]-offsets[j]
        pairs = [(j-1, -hd/(hs*(hs+hd))),
                 (j, (hd-hs)/(hs*hd)), (j+1, hs/(hd*(hs+hd)))]
    return [_contributor(i, w, masks, 'weight_per_second') for i, w in pairs if w != 0]


def _interpolation_trace(offsets, along, masks):
    """FR : Expliquer les supports seulement si l'abscisse est finie et unique.
    Avec NaN ou doublons, conserver le résultat historique sans lui attribuer des
    poids fiables. Le tri historique est observé, pas remplacé par une correction.
    EN: Explain supports only for finite, unique abscissae. With NaN or duplicates,
    retain the historical output without asserting reliable weights. Observe the
    historical sort rather than replacing it with a correction.
    """
    order = np.argsort(along)
    xp = along[order]
    finite = bool(np.isfinite(xp).all())
    unique = bool(len(np.unique(xp)) == len(xp))
    increasing = bool(finite and np.all(np.diff(xp) > 0))
    preconditions = dict(along_finite=finite, no_duplicate_along=unique,
                         strictly_increasing_after_sort=increasing,
                         offsets_finite=bool(np.isfinite(offsets).all()),
                         targets_bracketed=bool(finite and xp[0] <= 0 and xp[-1] >= 1))
    crossings = []
    values = np.interp([0, 1], xp, offsets[order])
    for target, value in zip([0, 1], values):
        contributors = []
        defined = increasing and preconditions['offsets_finite']
        if defined:
            k = int(np.searchsorted(xp, target, side='left'))
            if k == len(xp):
                pairs = [(len(xp)-1, 1.)]
            elif xp[k] == target or k == 0:
                pairs = [(k, 1.)]
            else:
                right = (target-xp[k-1])/(xp[k]-xp[k-1])
                pairs = [(k-1, 1-right), (k, right)]
            contributors = [_contributor(order[i], w, masks, 'weight') for i, w in pairs]
        crossings.append(dict(target=target, value_seconds=float(value),
                              contributors=contributors, weights_defined=defined))
    return dict(preconditions=preconditions, sorted_indices=order.tolist(), crossings=crossings)


def diagnose_case(case):
    """FR : Rejouer le classement historique, la dérivée et les intervalles.
    Les quatre portes sont séparées. Seuls les écarts classés utilisent valid ;
    la dérivée et l'interpolation reçoivent la série entière. Une sortie finie ne
    prouve pas que ses préconditions sont remplies.
    EN: Replay historical ranking, derivative and intervals. Keep four gates
    separate. Only ranked offsets use valid; derivative and interpolation receive
    the whole series. A finite output does not prove its preconditions hold.
    Seule la fonction d'intervalle est rejouée directement : avec moins de trois
    points classables, le pipeline historique passerait au jeu suivant, tandis que
    ce diagnostic mathématique conserve aussi la trace d'interpolation isolée.
    Only the interval function is directly replayed: with fewer than three ranked
    points the historical pipeline would skip that set, whereas this mathematical
    diagnostic also retains the isolated interpolation trace.
    """
    offsets = np.asarray(case['offsets'], dtype=float)
    xy = np.asarray(case['xy'], dtype=float)
    errors = np.asarray(case['errors'])
    altitude = np.asarray(case['altitude_degrees'], dtype=float)
    if (offsets.ndim != 1 or len(offsets) < 3 or xy.shape != (len(offsets), 2)
            or errors.shape != offsets.shape or altitude.shape != offsets.shape
            or not np.isfinite(offsets).all() or not np.all(np.diff(offsets) > 0)):
        raise ValueError('Expected matching arrays and finite increasing relative times.')
    # FR : Segment fixé (0,0)→(1,0) degré ; aucun modèle orbital n'est appelé.
    # EN: Fixed segment (0,0)→(1,0) degree; no orbital model is called.
    a, b = np.array([0., 0.]), np.array([1., 0.])
    unit = (b-a)/np.linalg.norm(b-a)
    delta = xy-a
    along = delta @ unit / np.linalg.norm(b-a)
    cross = (delta[:,0]*unit[1]-delta[:,1]*unit[0])*3600
    masks = dict(error_ok=errors == 0, finite=np.isfinite(xy).all(axis=1),
                 visible=altitude > 0, on_segment=(along >= 0) & (along <= 1))
    masks['valid'] = masks['error_ok'] & masks['finite'] & masks['visible'] & masks['on_segment']
    valid = masks['valid']
    ranking = dict(valid_count=int(valid.sum()), j=None,
                   median_cross_track_arcsec=None, minimum_cross_track_arcsec=None,
                   orientation_difference_degrees=None)
    derivative = dict(at_index=None, vector_degrees_per_second=None,
                      contributors=[], stencil_finite=None)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always', RuntimeWarning)
        if valid.sum() >= 3:
            j = int(np.argmin(np.where(valid, abs(cross), np.inf)))
            gradient = np.gradient(xy, offsets, axis=0)
            speed = np.linalg.norm(gradient[j])
            angle = float(np.rad2deg(np.arccos(np.clip(abs(gradient[j] @ unit) / max(speed, 1e-20), 0, 1))))
            ranking.update(j=j, median_cross_track_arcsec=float(np.median(abs(cross[valid]))),
                           minimum_cross_track_arcsec=float(abs(cross[j])),
                           orientation_difference_degrees=angle)
            contributors = _gradient_support(offsets, j, masks)
            derivative.update(at_index=j, vector_degrees_per_second=gradient[j],
                              contributors=contributors,
                              stencil_finite=bool(all(masks['finite'][r['index']] for r in contributors)))
        interpolation = _interpolation_trace(offsets, along, masks)
        interpolation['historical_result'] = compatible_intervals(offsets, along, case['exposure_seconds'])
    result = dict(case_id=case['case_id'], input=copy.deepcopy(case), along=along,
                  cross_track_arcsec=cross, masks=masks, ranking=ranking,
                  derivative=derivative, interpolation=interpolation,
                  runtime_warnings=[str(w.message) for w in caught],
                  scientific_validity_assessed=False)
    paths = []
    result = _safe(result, paths)
    result['nonfinite_paths'] = paths
    return result


def source_fidelity():
    """FR : Comparer l'AST sans importer ou exécuter la source historique.
    EN: Compare ASTs without importing or executing the historical source.
    """
    source = ROOT/'examples/satellite_recipe/orbit.py'
    pipeline = ROOT/'examples/satellite_recipe/pipeline.py'
    target = Path(__file__)
    trees = []
    for path in [source, target]:
        tree = ast.parse(path.read_text(encoding='utf-8'))
        function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'compatible_intervals')
        if (function.body and isinstance(function.body[0], ast.Expr)
                and isinstance(function.body[0].value, ast.Constant)
                and isinstance(function.body[0].value.value, str)):
            function.body.pop(0)
        trees.append(ast.dump(function, include_attributes=False))
    return dict(original='examples/satellite_recipe/orbit.py',
                original_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                original_pipeline='examples/satellite_recipe/pipeline.py',
                pipeline_sha256=hashlib.sha256(pipeline.read_bytes()).hexdigest(),
                isolated_function_ast_equal=trees[0] == trees[1],
                function_ast_sha256=hashlib.sha256(trees[0].encode()).hexdigest())


def diagnose(output):
    """FR : Écrire dans un dossier local neuf, sans aucune entrée astronomique.
    EN: Write into a new local folder, without any astronomical input.
    """
    # FR : Contrôler d'abord la frontière lexicale, puis chaque parent existant.
    # Un lien ou une jonction ne doit pas déplacer les sorties hors du checkout.
    # EN: Check the lexical boundary first, then every existing parent. A link
    # or junction must not redirect outputs outside this checkout.
    output = Path(os.path.abspath(os.fspath(output)))
    local_root = Path(os.path.abspath(os.fspath(ROOT/'local')))
    if output == local_root or local_root not in output.parents:
        raise ValueError('Choose a new dedicated folder beneath this checkout local/.')
    current = local_root
    for part in [None, *output.relative_to(local_root).parts]:
        if part is not None:
            current = current/part
        try:
            metadata = current.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(metadata.st_mode)
                or getattr(metadata, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError('Links and junctions are not allowed in the output path.')
        if current == output:
            raise ValueError('Choose a new dedicated folder beneath this checkout local/.')
    fidelity = source_fidelity()
    if not fidelity['isolated_function_ast_equal']:
        raise ValueError('Isolated historical function AST differs from original.')
    cases = [diagnose_case(case) for case in fixed_cases()]
    by_id = {case['case_id']: case for case in cases}
    comparisons = []
    for before, after in [('error0_before','error0_after'), ('error3_before','error3_after'),
                          ('error2_before','error2_after')]+[('base', name) for name in
                          ['altitude0_negative','y3_nan','x2_nan','x2_duplicate_x3']]:
        left, right = by_id[before], by_id[after]
        comparisons.append(dict(before=before, after=after,
            historical_interval_changed=left['interpolation']['historical_result'] != right['interpolation']['historical_result'],
            observed_direction_changed=left['ranking']['orientation_difference_degrees'] != right['ranking']['orientation_difference_degrees'],
            direction_nonfinite=right['ranking']['orientation_difference_degrees'] is None,
            finite_outputs_are_not_validation=True))
    report = dict(schema_version='1.0', input_kind='fixed_synthetic_arrays', case_count=len(cases),
                  source_fidelity=fidelity, cases=cases, comparisons=comparisons,
                  numpy_version=np.__version__, astronomical_calculations_performed=False,
                  historical_sources_modified=False, real_impact_assessed=False,
                  limitations=['Synthetic mathematical diagnostic only; no orbital propagation.',
                               'Outputs observe historical arithmetic, not scientific validity.',
                               'Outside-segment samples can legitimately bracket endpoint crossings.',
                               'No correction, clock qualification or identity confirmation.'])
    output.mkdir(parents=True)
    (output/'diagnostic.json').write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    with (output/'samples.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['case_id','index','offset_seconds','x_degrees','y_degrees',
                                                   'error_ok','finite','visible','on_segment','valid'])
        writer.writeheader()
        for case in cases:
            for i, (offset, point) in enumerate(zip(case['input']['offsets'], case['input']['xy'])):
                writer.writerow(dict(case_id=case['case_id'], index=i, offset_seconds=offset,
                                     x_degrees=point[0], y_degrees=point[1],
                                     **{k: v[i] for k, v in case['masks'].items()}))
    return report


def main(argv=None):
    """FR : Code 0 = diagnostic écrit, pas validation. EN: Code 0 means written only."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        report = diagnose(args.output)
    except (ValueError, OSError) as error:
        print(f'Arrêt / stopped: {error}')
        return 2
    print(json.dumps(dict(case_count=report['case_count'], real_impact_assessed=False)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
