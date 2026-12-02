# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Observer quatre mesures fictives, sans importer la recette historique.

Trois cas utilisent les vrais calculs. Le quatrième simule seulement un retour
d'optimiseur. Aucune image astronomique ou correction du moteur n'est utilisée.
EN: Observe four synthetic measurements without importing the historical recipe.
Three cases use real numerical calculations. The fourth simulates only an
optimizer response. No astronomical image or engine correction is used.
"""
from pathlib import Path
from types import SimpleNamespace
import argparse
import ast
import copy
import csv
import hashlib
import json
import os
import stat
import warnings

import astropy
from astropy.stats import sigma_clipped_stats
import numpy as np
import scipy
from scipy import ndimage, optimize


ROOT = Path(__file__).resolve().parents[1]
ORIGINAL_SOURCE = 'examples/satellite_recipe/imaging.py'
EXPECTED_SHA256 = '81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9'
CONTROLLED_MESSAGE = 'controlled synthetic optimizer response; no Powell run'


def _source_function():
    """FR : Vérifier les octets avant d'extraire la seule fonction, sans import.
    EN: Check bytes before extracting just the function, without an import.
    """
    source = ROOT / ORIGINAL_SOURCE
    raw = source.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError('Historical imaging source hash differs; no compilation allowed.')
    tree = ast.parse(raw.decode('utf-8'), filename=ORIGINAL_SOURCE)
    functions = [node for node in tree.body
                 if isinstance(node, ast.FunctionDef) and node.name == 'line_fit']
    if len(functions) != 1:
        raise ValueError('Exactly one historical line_fit function is required.')
    original = functions[0]
    isolated = copy.deepcopy(original)
    first = ast.dump(original, include_attributes=False)
    second = ast.dump(isolated, include_attributes=False)
    if first != second:
        raise ValueError('Isolated historical function AST differs.')
    fidelity = dict(original_source=ORIGINAL_SOURCE, original_sha256=digest,
                    expected_sha256=EXPECTED_SHA256, source_hash_matches=True,
                    isolated_function_ast_equal=True,
                    function_ast_sha256=hashlib.sha256(first.encode('utf-8')).hexdigest())
    return isolated, fidelity


def source_fidelity():
    """FR : Décrire la fidélité des octets et de l'AST sans compiler le calcul.
    EN: Describe byte and AST fidelity without compiling the calculation.
    """
    return _source_function()[1]


def _isolated_line_fit(statistic=None, minimize=None):
    """FR : Compiler uniquement la fonction vérifiée avec ses dépendances nommées.
    Les valeurs par défaut permettent une comparaison sans espion. Aucun import
    de imaging, pipeline ou de la recette orbitale n'est exécuté.
    EN: Compile only the checked function with its named dependencies.
    Defaults permit an unobserved comparison. No imaging, pipeline or orbital
    recipe import is executed.
    """
    function, _ = _source_function()
    module = ast.Module(body=[function], type_ignores=[])
    environment = dict(np=np, ndimage=ndimage,
                       sigma_clipped_stats=sigma_clipped_stats if statistic is None else statistic,
                       optimize=SimpleNamespace(minimize=optimize.minimize if minimize is None else minimize))
    exec(compile(module, ORIGINAL_SOURCE + ':isolated_line_fit', 'exec'), environment)
    return environment['line_fit']


def fixed_cases():
    """FR : Construire les quatre tableaux prévus, sans adaptation aux résultats.
    Les coordonnées natives x/y commencent à zéro. La largeur 1,1 est un sigma
    gaussien en pixels ; l'amplitude est une valeur fictive, pas une magnitude.
    EN: Build the four planned arrays without adapting to results.
    Native x/y coordinates start at zero. Width 1.1 is a Gaussian sigma in
    pixels; amplitude is a synthetic value, not a magnitude.
    """
    rng = np.random.default_rng(2026120201)
    yy, xx = np.indices((128, 128))
    nominal = rng.normal(0, 1, (128, 128)) + 8*np.exp(-0.5*((yy-(48+0.1*xx))/1.1)**2)
    single_nan = nominal.copy()
    single_nan[64, 64] = np.nan
    return [dict(case_id=name, image=image, initial=[[0, 48], [127, 60.7]], optimizer_mode=mode)
            for name, image, mode in [
                ('nominal', nominal, 'real_powell'),
                ('constant_zero', np.zeros((128, 128)), 'real_powell'),
                ('single_nan', single_nan, 'real_powell'),
                ('controlled_unsuccessful', nominal.copy(), 'controlled_unsuccessful')]]


def _exception(error):
    """FR : Garder type et message, sans ajouter de verdict. EN: Keep type and message."""
    return dict(type=type(error).__name__, message=str(error))


def _safe(value, nonfinite, path='$'):
    """FR : Décrire chaque non-fini avant son remplacement de restitution par null.
    null ne devient jamais une valeur valide. Les tableaux restent uniquement
    des tableaux fictifs ; aucune donnée de fichier n'est chargée ici.
    EN: Describe each nonfinite value before replacing it with display-only null.
    null never becomes a valid value. Arrays are synthetic only; this function
    loads no file data.
    """
    if isinstance(value, np.ndarray):
        value = value.tolist()
    if isinstance(value, np.generic):
        value = value.item()
    if isinstance(value, dict):
        return {key: _safe(item, nonfinite, f'{path}.{key}') for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_safe(item, nonfinite, f'{path}[{index}]') for index, item in enumerate(value)]
    if isinstance(value, float) and not np.isfinite(value):
        kind = 'nan' if np.isnan(value) else ('positive_infinity' if value > 0 else 'negative_infinity')
        nonfinite.append(dict(path=path, kind=kind))
        return None
    return value


def diagnose_case(case):
    """FR : Observer un appel sans modifier ses arguments ou son retour réel.
    Une exception ou un avertissement est un résultat conservé. Seul le mode
    contrôlé remplace l'optimiseur ; il n'appelle ni Powell ni l'objectif.
    EN: Observe one call without changing its arguments or actual return value.
    Exceptions and warnings are retained outcomes. Only controlled mode replaces
    the optimizer; it calls neither Powell nor the objective.
    """
    mode = case['optimizer_mode']
    if mode not in ('real_powell', 'controlled_unsuccessful'):
        raise ValueError('Unknown optimizer mode.')
    image = case['image']
    initial = case['initial']
    statistics, optimizations = [], []
    powell_calls = 0

    def observe_statistic(*args, **kwargs):
        # FR : Renvoyer le même objet ; les observations ne filtrent aucun pixel.
        # EN: Return the same object; observation filters no pixel.
        result = sigma_clipped_stats(*args, **kwargs)
        noise = float(result[2])
        statistics.append(dict(result=result, noise_sigma=noise,
                               noise_finite=bool(np.isfinite(noise)), noise_positive=bool(noise > 0)))
        return result

    def observe_optimizer(*args, **kwargs):
        nonlocal powell_calls
        x0 = args[1] if len(args) > 1 else kwargs['x0']
        record = dict(method=kwargs.get('method'), x0=copy.deepcopy(x0),
                      bounds=copy.deepcopy(kwargs.get('bounds')), options=copy.deepcopy(kwargs.get('options')),
                      simulation=mode == 'controlled_unsuccessful', powell_called=False,
                      result=None, exception=None)
        optimizations.append(record)
        try:
            if mode == 'controlled_unsuccessful':
                # FR : État imposé, pas un échec numérique observé de Powell.
                # EN: Imposed state, not an observed numerical Powell failure.
                result = optimize.OptimizeResult(x=np.asarray(x0, dtype=float).copy(),
                                                success=False, status=-99, message=CONTROLLED_MESSAGE)
            else:
                powell_calls += 1
                record['powell_called'] = True
                result = optimize.minimize(*args, **kwargs)
            record['result'] = {key: copy.deepcopy(getattr(result, key, None))
                                for key in ('x', 'success', 'status', 'message', 'nit', 'nfev', 'fun')}
            return result
        except Exception as error:
            record['exception'] = _exception(error)
            raise

    function = _isolated_line_fit(observe_statistic, observe_optimizer)
    historical, failure = None, None
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        try:
            historical = function(image, initial)
        except Exception as error:
            failure = _exception(error)
    # FR : Essayer la vraie sérialisation historique AVANT tout remplacement.
    # EN: Try actual historical serialization BEFORE replacing any value.
    serialization = dict(attempted=historical is not None, success=None, error=None)
    if historical is not None:
        try:
            json.dumps(historical, ensure_ascii=False, indent=2, allow_nan=False)
            serialization['success'] = True
        except (ValueError, TypeError, OverflowError) as error:
            serialization.update(success=False, error=_exception(error))
    result_nonfinite = []
    if historical is not None:
        _safe(historical, result_nonfinite, '$.historical_result')
    invalid_input = []
    for index in np.argwhere(~np.isfinite(image)):
        value = image[tuple(index)]
        kind = 'nan' if np.isnan(value) else ('positive_infinity' if value > 0 else 'negative_infinity')
        invalid_input.append(dict(index=index.tolist(), kind=kind))
    raw = dict(case_id=case['case_id'], synthetic_only=True, optimizer_mode=mode,
               input=dict(shape=list(image.shape), initial=copy.deepcopy(initial),
                          image_sha256=hashlib.sha256(image.tobytes(order='C')).hexdigest(),
                          nonfinite_count=int(np.count_nonzero(~np.isfinite(image))),
                          nonfinite_positions=invalid_input),
               execution=dict(returned=historical is not None, exception=failure,
                              warnings=[dict(category=entry.category.__name__, message=str(entry.message))
                                        for entry in caught]),
               statistic=dict(call_count=len(statistics), calls=statistics),
               optimizer=dict(call_count=len(optimizations), powell_call_count=powell_calls,
                              controlled_simulation=mode == 'controlled_unsuccessful', calls=optimizations),
               historical_result=historical,
               result_finiteness=dict(all_numeric_finite=not result_nonfinite if historical is not None else None,
                                     native_endpoints_finite=bool(np.isfinite(historical['native_endpoints']).all())
                                     if historical is not None else None,
                                     nonfinite_paths=[entry['path'] for entry in result_nonfinite]),
               historical_serialization=serialization)
    nonfinite = []
    result = _safe(raw, nonfinite)
    result['nonfinite_values'] = nonfinite
    return result


def _new_output(output):
    """FR : Refuser d'abord une sortie hors local, puis les liens et jonctions.
    Le contrôle lexical précède toute résolution. Cette garde ne constitue pas
    une garantie contre une modification concurrente hostile du système.
    EN: First reject outputs outside local, then links and junctions.
    Lexical checking precedes resolution. This guard is not a guarantee against
    hostile concurrent filesystem modification.
    """
    output = Path(os.path.abspath(os.fspath(output)))
    local_root = Path(os.path.abspath(os.fspath(ROOT / 'local')))
    if output == local_root or local_root not in output.parents:
        raise ValueError('Choose a new dedicated folder beneath this checkout local/.')
    current = local_root
    for part in [None, *output.relative_to(local_root).parts]:
        if part is not None:
            current = current / part
        try:
            metadata = current.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(metadata.st_mode)
                or getattr(metadata, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError('Links and junctions are not allowed in the output path.')
        if current == output:
            raise ValueError('Output already exists; choose a new folder.')
        if not stat.S_ISDIR(metadata.st_mode):
            raise ValueError('An output parent is not a directory.')
    return output


def diagnose(output):
    """FR : Écrire les quatre résultats, sans choisir ceux qui semblent réussir.
    EN: Write all four outcomes without selecting those that appear successful.
    """
    output = _new_output(output)
    fidelity = source_fidelity()
    cases = [diagnose_case(case) for case in fixed_cases()]
    report = dict(schema_version='1.0', input_kind='fixed_synthetic_arrays', case_count=len(cases),
                  source_fidelity=fidelity, cases=cases,
                  versions=dict(numpy=np.__version__, scipy=scipy.__version__, astropy=astropy.__version__),
                  real_impact_assessed=False, historical_sources_modified=False,
                  limitations=['Synthetic diagnostic only; no FITS, TLE, catalogue or real report input.',
                               'Three cases use real numerical calls; controlled_unsuccessful simulates an optimizer response.',
                               'Finite coordinates and JSON serializability do not prove convergence or scientific validity.',
                               'No effect on historical measurements, clock qualification or satellite identities is established.'])
    # FR : Recontrôler les sources et parents après calcul, avant toute écriture.
    # EN: Recheck sources and parents after computation, before writing anything.
    if source_fidelity() != fidelity:
        raise ValueError('Historical source changed during diagnostic.')
    output = _new_output(output)
    document = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
    output.mkdir(parents=True)
    (output / 'diagnostic.json').write_text(document, encoding='utf-8')
    fields = ['case_id', 'optimizer_mode', 'returned', 'exception_type', 'warning_count',
              'noise_sigma', 'noise_finite', 'noise_positive', 'powell_call_count',
              'controlled_simulation', 'optimizer_success', 'optimizer_status',
              'native_endpoints_finite', 'all_numeric_finite', 'historical_json_success', 'nonfinite_value_count']
    with (output / 'summary.csv').open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for case in cases:
            statistic = case['statistic']['calls'][0] if case['statistic']['calls'] else {}
            optimization = case['optimizer']['calls'][-1] if case['optimizer']['calls'] else {}
            result = optimization.get('result') or {}
            writer.writerow(dict(case_id=case['case_id'], optimizer_mode=case['optimizer_mode'],
                returned=case['execution']['returned'], exception_type=(case['execution']['exception'] or {}).get('type'),
                warning_count=len(case['execution']['warnings']), noise_sigma=statistic.get('noise_sigma'),
                noise_finite=statistic.get('noise_finite'), noise_positive=statistic.get('noise_positive'),
                powell_call_count=case['optimizer']['powell_call_count'],
                controlled_simulation=case['optimizer']['controlled_simulation'],
                optimizer_success=result.get('success'), optimizer_status=result.get('status'),
                native_endpoints_finite=case['result_finiteness']['native_endpoints_finite'],
                all_numeric_finite=case['result_finiteness']['all_numeric_finite'],
                historical_json_success=case['historical_serialization']['success'],
                nonfinite_value_count=len(case['nonfinite_values'])))
    return report


def main(argv=None):
    """FR : Zéro signifie diagnostic écrit ; deux signifie arrêt global.
    EN: Zero means the diagnostic was written; two means a global stop.
    """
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
