# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Capacité avant plafond depuis six JSON scellés, sans FITS ni fit.
EN: Before-cap capacity from six sealed JSON inputs, without FITS or fitting.
Use the existing external resource guard; real graph details remain private.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from gar.precap_capacity import diagnose_catalogues
from gar.workset import no_links

KINDS = ('catalogues', 'previous', 'trace', 'trace_provenance',
         'feasibility', 'feasibility_provenance')
SOURCES = {'src/gar/precap_capacity.py', 'src/gar/vote_feasibility.py',
           'src/gar/triangle_budget_trace.py', 'src/gar/catalogue_pairing_all.py',
           'src/gar/catalogue_pairing.py', 'src/gar/controlled_registration.py',
           'src/gar/registration.py'}


def digest(path):
    """FR : Empreinte sans écriture. EN: Hash without writing."""
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def safe(value):
    """FR : Chemin local sans lien. EN: Local path without links or junctions."""
    path = Path(value)
    if not path.is_absolute():
        path = ROOT / path
    if not no_links(path) or not path.resolve().is_relative_to(ROOT / 'local'):
        raise ValueError('Chemin local sans lien requis. / Local path without links required.')
    return path.resolve()


def run(manifest, expected, output):
    """FR : Refuser avant calcul si une preuve de provenance manque.
    EN: Refuse before calculation if provenance evidence is missing. Read
    each bounded JSON once; rehash inputs and source pins after diagnosis.
    """
    manifest, output = safe(manifest), safe(output)
    if (output.exists() or manifest.suffix != '.json' or not manifest.is_file()
            or manifest.stat().st_size > 1024 * 1024 or digest(manifest) != expected):
        raise ValueError('Manifeste ou sortie refusé. / Manifest or output refused.')
    plan = json.loads(manifest.read_text('utf-8'))
    if plan.get('schema') != 'gar-reg07-input-1' or set(plan.get('source_pins', {})) != SOURCES:
        raise ValueError('Contrat source requis. / Source contract required.')
    paths = {kind: safe(plan[kind + '_path']) for kind in KINDS}

    def verify():
        for kind, path in paths.items():
            if (path.suffix != '.json' or not path.is_file() or path.stat().st_size > 4 * 1024 * 1024
                    or digest(path) != plan[kind + '_sha256']):
                raise ValueError('Rapport non conforme. / Report does not match.')
        for name, sha in plan['source_pins'].items():
            if digest(ROOT / name) != sha:
                raise ValueError('Source modifiée. / Source changed.')
        if digest(manifest) != expected:
            raise ValueError('Manifeste modifié. / Manifest changed.')

    verify()
    data = {kind: json.loads(path.read_text('utf-8')) for kind, path in paths.items()}
    p6 = {k: v for k, v in plan['source_pins'].items() if k != 'src/gar/precap_capacity.py'}
    p5 = {k: v for k, v in p6.items() if k != 'src/gar/vote_feasibility.py'}
    p4 = {k: v for k, v in p5.items() if k != 'src/gar/triangle_budget_trace.py'}
    t, tp = data['trace'], data['trace_provenance']
    f, fp = data['feasibility'], data['feasibility_provenance']
    # FR : Relier les six fichiers sans suivre un autre chemin de rapport.
    # EN: Link all six files without following another report path.
    if (data['catalogues'].get('schema') != 'gar-reg02-results-1'
            or data['catalogues'].get('complete') is not True
            or data['previous'].get('source_pins') != p4
            or t.get('manifest_sha256') != plan['trace_provenance_sha256']
            or t.get('source_pins') != p5 or tp.get('source_pins') != p5
            or f.get('manifest_sha256') != plan['feasibility_provenance_sha256']
            or f.get('source_pins') != p6 or fp.get('source_pins') != p6
            or any(tp.get(k + '_sha256') != plan[k + '_sha256'] for k in ('catalogues', 'previous'))
            or any(fp.get(k + '_sha256') != plan[k + '_sha256'] for k in ('catalogues', 'previous', 'trace'))
            or fp.get('provenance_sha256') != plan['trace_provenance_sha256']):
        raise ValueError('Provenance incohérente. / Inconsistent provenance.')
    epochs = data['catalogues']['epochs']
    if len(epochs) != 8 or [e['epoch'] for e in epochs] != list(range(8)):
        raise ValueError('Huit catalogues ordonnés requis. / Eight ordered catalogues required.')
    result = diagnose_catalogues([e['local'] for e in epochs], data['previous'], t, f)
    verify()
    result.update(input_kind='private_local_catalogues', inputs_unchanged=True,
                  manifest_sha256=expected, source_pins=plan['source_pins'])
    output.mkdir(parents=True)
    (output / 'result.json').write_text(json.dumps(result, indent=2, allow_nan=False) + '\n', 'utf-8')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    run(args.manifest, args.sha256, args.output)
