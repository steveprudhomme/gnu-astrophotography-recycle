# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# COPIE DE LECTURE / READING COPY — original: examples/make_slow_motion_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte original au commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
# EN: Original context at commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
"""FR : Préparer deux fonds Bayer fictifs longs, puis leurs bilans de recalage et recherche.
Les graines réservées partagent les mêmes positions de grille ; ce ne sont pas des nuits indépendantes.
Les corridors anticipent les ajouts d'une étape distincte ; ce générateur n'y injecte pas ces mobiles.
EN: Prepare two long synthetic Bayer backgrounds, then registration and search baselines.
Reserved seeds share grid positions; they are not independent nights.
Corridors anticipate additions in a separate stage; this generator does not inject those movers.
Prepare two predeclared, entirely invented long-cadence Bayer backgrounds.
"""
import argparse
from datetime import datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path

from astropy.io import fits
import numpy as np
from gar.astrometry import local_path
from gar.workset import digest, prepare_workset

ROOT = Path(__file__).resolve().parents[1]
SEEDS = (2026112301, 2026112302)
SHAPE = (512, 512)
TIMES = tuple(float(k*300) for k in range(8))
STARTS = ((.35, .35, 30.), (.65, .65, 150.))
RATES = (10., 30., 60.)
# FR : Taille de pixel 0,0029 mm et focale 250 mm ; échelle nominale, pas calibration du ciel.
# EN: Pixel size 0.0029 mm and focal length 250 mm; nominal scale, not sky calibration.
SCALE = 206264.806247*.0029/250.


def save(path, value):
    """FR : Écrire le JSON strict ; un non-fini est refusé, sans remplacer sa valeur.
    EN: Write strict JSON; a nonfinite value is rejected without replacing it.
    """
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')


def background_sources(seed):
    """FR : Garder la grille prévue, exclure les corridors et ajouter deux voisines fixes.
    Les graines changent les amplitudes, pas les positions retenues.
    Les taux des corridors sont en secondes d'arc par heure ; SCALE est nominal, en secondes d'arc par pixel natif.
    Aucune détection ou réponse de recherche ne choisit ces positions.
    EN: Keep the planned grid, exclude corridors and add two fixed neighbours.
    Seeds change amplitudes, not retained positions.
    Corridor rates use arcseconds per hour; SCALE is nominal arcseconds per native pixel.
    No detection or search outcome selects these positions.
    The two reserved seeds change brightness, never the predefined positions.
    """
    if seed not in SEEDS:
        raise ValueError('Choisir une des deux graines réservées du protocole lent.')
    rng = np.random.default_rng(seed)
    starts = [np.array([fx*SHAPE[1], fy*SHAPE[0]]) for fx, fy, _ in STARTS]
    near_stars = [start+[0., -14.] for start in starts]
    corridors = []
    for start, (_, _, angle) in zip(starts, STARTS):
        for rate in RATES:
            vector = (rate/(3600*SCALE))*TIMES[-1]*np.array([
                np.cos(np.deg2rad(angle)), np.sin(np.deg2rad(angle))])
            corridors.append((start, vector))
    sources = []
    for y in np.linspace(48., 464., 10):
        for x in np.linspace(48., 464., 10):
            point = np.array([x, y])
            if any(np.linalg.norm(point-near) < 20 for near in near_stars):
                continue
            if any(np.linalg.norm(point-start-np.clip(
                    np.dot(point-start, vector)/np.dot(vector, vector), 0, 1)*vector) < 25
                    for start, vector in corridors):
                continue
            sources.append((float(x), float(y), float(rng.uniform(600., 1800.))))
    sources.extend([(*near_stars[0], 900.), (*near_stars[1], 1100.)])
    return sources


def make_context(output, seed, base):
    """FR : Créer huit poses sur 2100 secondes fictives, copier puis préparer le profil lent.
    La rotation totale vaut 0,5 degré autour du centre ; la dérive ajoutée vaut 3,5 pixels natifs en x.
    La translation inclut aussi le terme centre−R@centre.
    prepare ne fait pas seulement des fichiers : il recale les étoiles puis cherche si le recalage est disponible.
    Le retour garde registration_available ; une recherche bloquée ne devient pas zéro candidat.
    EN: Create eight frames over 2100 fictional seconds, copy, then prepare the slow profile.
    Total rotation is 0.5 degree about the centre; added drift is 3.5 native pixels in x.
    Translation also includes the centre−R@centre term.
    prepare does more than write files: it registers stars, then searches if registration is available.
    The return retains registration_available; a blocked search does not become zero candidates.
    """
    from slow_motion_profile import prepare

    output.mkdir(parents=True, exist_ok=False)
    source = output/'invented-source'
    source.mkdir()
    sources = background_sources(seed)
    rng = np.random.default_rng(seed+1_000_000)
    yy, xx = np.mgrid[:512, :512]
    response = np.tile([[1., .96], [1.04, 1.]], (256, 256))
    selected = []
    for k, time in enumerate(TIMES):
        angle = np.deg2rad(.5)*k/7
        rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        center = np.array([255.5, 255.5])
        translation = center-rotation@center+[3.5*k/7, 0.]
        image = np.full(SHAPE, 100.)
        for x, y, peak in sources:
            point = rotation@np.array([x, y])+translation
            image += peak*np.exp(-((xx-point[0])**2+(yy-point[1])**2)/(2*2.2**2))
        pixels = np.clip(image*response+rng.normal(0., 2., SHAPE), 0, 65535).astype('uint16')
        header = fits.Header(dict(OBJECT=f'Invented slow motion background {seed}',
            INSTRUME='Fictional instrument', FILTER='SIMULATED', GAIN=80, EQMODE=0,
            BAYERPAT='GRBG', EXPTIME=10., XPIXSZ=2.9, YPIXSZ=2.9, FOCALLEN=250., GARSYNTH=True))
        header['DATE-OBS'] = (datetime(2025, 1, 1)+timedelta(seconds=time)).isoformat()
        path = source/f'pose-{k+1:02d}.fit'
        fits.writeto(path, pixels, header)
        selected.append(dict(source=str(path.resolve()), expected_sha256=digest(path)))
    selection = dict(selection_schema_version='1.0', files=selected)
    save(output/'selection.json', selection)
    prepare_workset(selection, output/'workset', base)
    # FR : Ce chemin effectue réellement un calcul sur fond fictif ; ne pas exécuter cette copie de lecture.
    # EN: This path actually computes on a synthetic background; do not execute this reading copy.
    baseline = prepare(output/'workset/workset.json', output/'baseline', base)
    return dict(seed=seed, baseline_path=str(output/'baseline/baseline.json'),
        workset_path=str(output/'workset/workset.json'),
        registration_available=baseline['registration_available'], source_count=len(sources))


def make(output, base=None):
    """FR : Préparer les deux graines fixées et conserver progression, refus et erreur.
    status complete décrit la fin de la préparation, pas la disponibilité de tous les contextes.
    Les positions de grille partagées limitent les conclusions ; aucun ajustement des critères n'est fait ici.
    La CLI donne deux si un recalage est refusé, un pour les erreurs qu'elle intercepte.
    EN: Prepare both fixed seeds and preserve progress, refusals and errors.
    Complete status describes preparation finishing, not availability of every context.
    Shared grid positions limit conclusions; no criteria are tuned here.
    CLI returns two if registration is refused, one for errors it catches.
    """
    base = ROOT/'local' if base is None else base
    output = local_path(output, base)
    output.mkdir(parents=True, exist_ok=False)
    result = dict(slow_motion_demo_version='1.0', synthetic=True, status='running',
        generator_sha256_lf=sha256(Path(__file__).read_text(encoding='utf-8').encode()).hexdigest(),
        seeds=list(SEEDS), image_shape=list(SHAPE), relative_fictitious_seconds=list(TIMES),
        nominal_pixel_micrometers=2.9, nominal_focal_length_mm=250., exposure_declared_seconds=10.,
        total_rotation_degrees=.5, total_translation_native_pixels=[3.5, 0.],
        fixed_grid=True, contexts_share_grid_positions=True, corridor_margin_native_pixels=25.,
        near_stationary_star_offset_native=[0., -14.],
        controls_are_independent_nights=False, performance_claim=False, contexts=[])
    save(output/'contexts.json', result)
    try:
        for seed in SEEDS:
            result['contexts'].append(make_context(output/f'context-s{seed}', seed, base))
            save(output/'contexts.json', result)
        result.update(status='complete', all_contexts_available=all(
            c['registration_available'] for c in result['contexts']))
        save(output/'contexts.json', result)
    except Exception as exc:
        result.update(status='incomplete', error=str(exc))
        save(output/'contexts.json', result)
        raise
    print('Deux séries fictives de huit poses préparées. Les refus restent dans contexts.json.', flush=True)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        result = make(args.output)
        if not result['all_contexts_available']:
            parser.exit(2, 'Au moins un recalage est refusé. Conserver son rapport.\n')
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, f'Erreur : {exc}\n')
