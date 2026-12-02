# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# COPIE DE LECTURE / READING COPY — original: examples/make_seestar_pilot_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte original au commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
# EN: Original context at commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
"""FR : Préparer un pilote Bayer entièrement fictif avec réponses séparées.
Ce programme fabrique, inventorie, copie et audite ; il ne lance pas encore le pilote de recherche.
Les scénarios décrivent une intention, pas une découverte ou sensibilité garantie.
EN: Prepare an entirely synthetic Bayer pilot with separate answers.
This program generates, inventories, copies and audits; it does not yet run the search pilot.
Scenarios describe intent, not discovery or guaranteed sensitivity.
Invented Bayer intensity pilot, independent of observations; truth stays separate.
"""
import argparse
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
from astropy.io import fits
from gar.astrometry import local_path
from gar.inventory import inventory
from gar.workset import prepare_workset
from prepare_seestar_series import plan_series, audit_series, save

ROOT = Path(__file__).resolve().parents[1]


def make(output, base=None, case='mobile'):
    """FR : Construire huit poses mobiles, témoins ou pauvres en étoiles.
    Les positions sont natives, à origine zéro ; la vitesse fictive est en pixels par seconde déclarée.
    La durée entre première et dernière pose vaut 91 secondes ; chaque exposition déclare 10 secondes.
    La recherche de placements est bornée : un échec conserve son refus, sans changer la graine.
    Les copies et l'audit restent dans la base locale ; truth n'est pas une entrée de l'audit.
    EN: Build eight moving-object, control or star-poor frames.
    Positions are zero-based native pixels; fictional velocity uses pixels per declared second.
    First-to-last span is 91 seconds; each exposure declares 10 seconds.
    Placement attempts are bounded; failure retains refusal without changing the seed.
    Copies and audit stay within the local root; truth is not an audit input.
    """
    base = ROOT/'local' if base is None else base
    output = local_path(output, base)
    if case not in ('mobile', 'control', 'insufficient'):
        raise ValueError('Cas fictif inconnu.')
    output.mkdir(parents=True, exist_ok=False)
    source = output/'invented-source'; source.mkdir()
    rng = np.random.default_rng(20261118)
    stars = []
    start, velocity = np.array([90., 160.]), np.array([.5, .2])
    # FR : Le corridor est fixé avant les pixels ; les étoiles sont exclues près du trajet prévu.
    # EN: The corridor is fixed before pixels; stars are excluded near the planned path.
    segment = velocity*91
    target = 12 if case == 'insufficient' else 100
    for _ in range(100000):
        if len(stars) == target:
            break
        p = rng.uniform(40, 472, 2)
        along = np.clip(np.dot(p-start, segment)/np.dot(segment, segment), 0, 1)
        if np.linalg.norm(p-start-along*segment) < 25:
            continue
        if stars and min(np.linalg.norm(p-np.array(s[:2])) for s in stars) < 20:
            continue
        stars.append((*p, rng.uniform(600, 1800)))
    if len(stars) != target:
        raise ValueError('Placement fictif impossible ; ne pas changer de graine.')
    yy, xx = np.mgrid[:512, :512]
    response = np.tile([[1., .96], [1.04, 1.]], (256, 256))
    truths = []
    for k in range(8):
        t = 13.*k
        angle = np.deg2rad(.5)*k/7
        r = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        # FR : Rotation autour du centre et dérive du champ ; distinguer cette dérive du mobile.
        # EN: Rotation about the centre and field drift; distinguish field drift from moving-object motion.
        offset = np.array([255.5, 255.5])-r@np.array([255.5, 255.5])+[.05*t, 0]
        image = np.full((512, 512), 100.)
        sources = list(stars)
        if case != 'control':
            position = start+velocity*t
            sources.append((*position, 400.))
            truths.append(dict(frame_index=k, x=float(position[0]), y=float(position[1])))
        for x, y, peak in sources:
            p = r@np.array([x, y])+offset
            image += peak*np.exp(-((xx-p[0])**2+(yy-p[1])**2)/(2*2.2**2))
        image = np.clip(image*response+rng.normal(0, 2, image.shape), 0, 65535).astype('uint16')
        header = fits.Header(dict(OBJECT='Invented pilot '+case, INSTRUME='Fictional instrument',
                                 FILTER='SIMULATED', GAIN=80, EQMODE=0, BAYERPAT='GRBG',
                                 EXPTIME=10., GARSYNTH=True))
        header['DATE-OBS'] = (datetime(2025, 1, 1)+timedelta(seconds=t)).isoformat()
        fits.writeto(source/f'pose-{k+1:02d}.fit', image, header)
    # FR : Ces appels préparent les preuves de copie ; le recalage et la recherche du pilote sont des étapes distinctes.
    # EN: These calls prepare copy evidence; pilot registration and searching are separate stages.
    files, incidents = inventory(source)
    save(output/'manifest.json', dict(schema_version='1.0', input_root=str(source), files=files, traversal_incidents=incidents))
    plan = plan_series(output/'manifest.json', source, output/'plan', base=base)
    prepare_workset(plan['selection'], output/'workset', base)
    audit_series(output/'plan/plan.json', output/'workset/workset.json', output/'audit', base=base)
    save(output/'truth.json', dict(synthetic=True, case=case, reference_positions=truths,
                                  velocity_native_pixels_per_declared_second=velocity.tolist()))
    print('Huit poses fictives préparées ; réponses séparées de l’analyse.', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('output', type=Path)
    parser.add_argument('--case', choices=['mobile', 'control', 'insufficient'], default='mobile')
    args = parser.parse_args(); make(args.output, case=args.case)
