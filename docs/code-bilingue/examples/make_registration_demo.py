# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# COPIE DE LECTURE / READING COPY — original: examples/make_registration_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte du fichier original au commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
# EN: Original file context at commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
"""FR : Générer des poses et une référence fictives pour expliquer le recalage.
Les transformations connues restent dans truth.json, séparées des copies d'analyse.
Aucune source externe n'est ouverte ; le champ source du workset est un avertissement fictif.
Les images et couleurs simplifiées ne qualifient aucun capteur réel.
EN: Generate fictional frames and a reference to explain registration.
Known transformations stay in truth.json, separate from analysis copies.
No external source is opened; the workset source field is a fictional warning.
Simplified images and colours qualify no real sensor.
Generate local synthetic copies; no original/external path is used.
"""
from pathlib import Path
import argparse
import json
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
from gar.workset import digest


def synthetic_points(seed=42, size=768, count=180):
    """FR : Choisir jusqu'à count points espacés, puis leurs amplitudes fictives.
    Les positions sont x/y en pixels à origine zéro.
    Pour count positif, les distances entre points retenus sont strictement supérieures à 18 pixels.
    Le tirage est fini : count est une cible, sans garantie pour tout paramètre.
    Le retour contient les points retenus et une amplitude par point.
    EN: Select up to count spaced points, then their synthetic amplitudes.
    Positions are zero-based x/y pixels.
    For positive count, distances between selected points are strictly greater than 18 pixels.
    Sampling is finite: count is a target, not a guarantee for every parameter.
    Return selected points and one amplitude per point.
    """
    rng = np.random.default_rng(seed)
    points = rng.uniform(60, size-60, (count*3, 2))
    chosen = []
    for point in points:
        if not chosen or cKDTree(chosen).query(point)[0] > 18:
            chosen.append(point)
        if len(chosen) == count:
            break
    points = np.asarray(chosen)
    flux = rng.uniform(1000, 10000, len(points))
    return points, flux


def render(points, flux, size=768, seed=1, bayer=False):
    """FR : Dessiner des profils gaussiens, du bruit et un motif Bayer facultatif.
    size est la hauteur et la largeur en pixels. Les amplitudes ne sont pas des magnitudes.
    Le sigma des profils vaut 1,6 pixel ; le bruit ajouté a un sigma de trois unités.
    Les valeurs sont écrêtées avant conversion uint16. Le motif Bayer actuel suppose size pair.
    EN: Draw Gaussian profiles, noise and an optional Bayer pattern.
    size is both height and width in pixels. Amplitudes are not magnitudes.
    Profile sigma is 1.6 pixels; added-noise sigma is three units.
    Values are clipped before uint16 conversion. The current Bayer pattern assumes even size.
    """
    rng = np.random.default_rng(seed)
    image = np.full((size, size), 1000.)
    for (x, y), peak in zip(points, flux):
        left, right = max(0, int(x)-8), min(size, int(x)+10)
        bottom, top = max(0, int(y)-8), min(size, int(y)+10)
        if left >= right or bottom >= top:
            continue
        yy, xx = np.mgrid[bottom:top, left:right]
        image[bottom:top, left:right] += peak*np.exp(-((xx-x)**2+(yy-y)**2)/(2*1.6**2))
    if bayer:
        # FR : Cette modulation GRBG est inventée ; elle ne calibre pas les couleurs.
        # EN: This GRBG modulation is invented; it does not calibrate colours.
        # Synthetic GRBG response, not a real sensor calibration.
        image *= np.tile([[1., .8], [.65, 1.]], (size//2, size//2))
    return np.clip(image+rng.normal(0, 3, image.shape), 0, 65535).astype(np.uint16)


def make_demo(output):
    """FR : Créer trois poses transformées et une référence à trois plans identiques.
    Les rotations sont en degrés ; les translations sont en pixels natifs.
    La relation conservée est p_reference = R @ p_pose + t, sans réflexion ou changement d'échelle.
    Le workset garde les empreintes des quatre copies ; truth garde les réponses connues.
    Un dossier existant est refusé. Aucun recalage n'est calculé par ce générateur.
    EN: Create three transformed frames and a reference with three identical planes.
    Rotations use degrees; translations use native pixels.
    The preserved relation is p_reference = R @ p_frame + t, without reflection or scale change.
    The workset holds four copy hashes; truth holds known answers.
    An existing directory is rejected. This generator computes no registration.
    """
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    copies = output/'copies'
    copies.mkdir()
    points, flux = synthetic_points()
    wcs = WCS(naxis=2)
    wcs.wcs.crpix = [384, 384]
    wcs.wcs.crval = [120, 30]
    wcs.wcs.cd = [[-2/3600, 0], [0, 2/3600]]
    wcs.wcs.ctype = ['RA---TAN', 'DEC--TAN']
    ref = render(points, flux)
    files = []
    truth = []
    for index, (angle, shift) in enumerate([(-12., [35., -20.]), (3., [-8., 12.]), (18., [80., -65.])], 1):
        theta = np.deg2rad(angle)
        rotation = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
        # FR : Définir la rotation autour du centre vers la référence, puis générer les points par la relation inverse.
        # EN: Define rotation about the centre towards the reference, then generate points using the inverse relation.
        translation = np.array([384., 384.])-rotation@np.array([384., 384.])+shift
        frame_points = (points-translation)@rotation
        image = render(frame_points, flux, seed=index+1, bayer=True)
        path = copies/f'pose-{index}.fit'
        fits.writeto(path, image)
        files.append({'local_copy': f'copies/{path.name}', 'sha256_copy': digest(path),
                      'source': 'UNUSED_EXTERNAL_SOURCE_DO_NOT_OPEN'})
        truth.append({'file_index': index, 'rotation_degrees': angle, 'translation_pixels': translation.tolist()})
    path = copies/'reference.fit'
    fits.writeto(path, np.stack([ref, ref, ref]), wcs.to_header())
    files.append({'local_copy': f'copies/{path.name}', 'sha256_copy': digest(path),
                  'source': 'UNUSED_EXTERNAL_SOURCE_DO_NOT_OPEN'})
    (output/'workset.json').write_text(json.dumps({'success': True, 'files': files}, indent=2), encoding='utf-8')
    # FR : Les réponses sont écrites séparément ; une vérification peut les lire après l’ajustement.
    # EN: Answers are written separately; verification can read them after fitting.
    (output/'truth.json').write_text(json.dumps(truth, indent=2), encoding='utf-8')
    return truth


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    make_demo(parser.parse_args().output)
