# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# COPIE DE LECTURE / READING COPY — original: examples/make_series_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte original au commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
# EN: Original context at commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
"""FR : Inventer douze poses étiquetées Bayer pour préparer une série.
Le champ entier glisse légèrement entre images ; il ne contient pas de mobile isolé ajouté.
Les déclarations de temps et réponse couleur restent fictives.
EN: Invent twelve Bayer-labelled frames for series preparation.
The whole field drifts slightly between images; no isolated moving object is added.
Time declarations and colour response remain synthetic.
Twelve fictional Bayer-labelled poses for the local preparation tutorial.
"""
import argparse
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
from astropy.io import fits
from gar.astrometry import local_path

ROOT = Path(__file__).resolve().parents[1]


def make_demo(output, base=None):
    """FR : Créer douze images 256×256 dans une nouvelle destination confinée.
    Le défaut de base est local ; local_path vérifie le chemin avant création.
    Chaque étoile se décale de 0,08 pixel natif par image en x, pas par seconde.
    Les dates déclarées sont espacées de 13 secondes ; aucune cadence réelle n'est mesurée.
    Les empreintes et l'audit de série seront produits par les étapes suivantes.
    EN: Create twelve 256×256 images in a new confined destination.
    The default root is local; local_path checks the path before creation.
    Every star shifts 0.08 native pixel per image in x, not per second.
    Declared dates are 13 seconds apart; no real cadence is measured.
    Hashes and series audit are produced by subsequent stages.
    """
    output = local_path(output, ROOT/'local' if base is None else base)
    output.mkdir(parents=True, exist_ok=False)
    rng = np.random.default_rng(20261117)
    yy, xx = np.mgrid[:256, :256]
    stars = [(float(x), float(y), float(peak)) for x, y, peak in zip(rng.uniform(15, 241, 40), rng.uniform(15, 241, 40), rng.uniform(500, 4000, 40))]
    # FR : Motif de sensibilité inventé ; ni dématriçage ni calibration réelle.
    # EN: Invented sensitivity pattern; neither demosaicing nor real calibration.
    response = np.tile([[1., .9], [.8, 1.]], (128, 128))  # GRBG-like, not a calibrated sensor.
    for k in range(12):
        image = np.full((256, 256), 100.)
        for x, y, peak in stars:
            image += peak*np.exp(-((xx-x-.08*k)**2+(yy-y)**2)/(2*1.3**2))
        image = np.clip(image*response+rng.normal(0, 2, image.shape), 0, 65535).astype('uint16')
        # FR : GARSYNTH distingue les pixels générés ; DATE-OBS reste une étiquette non qualifiée.
        # EN: GARSYNTH marks generated pixels; DATE-OBS remains an unqualified label.
        header = fits.Header(dict(OBJECT='Fictional preparation field', INSTRUME='Fictional instrument',
                                 FILTER='SIMULATED', GAIN=80, EQMODE=0, BAYERPAT='GRBG', EXPTIME=10.,
                                 GARSYNTH=True))
        header['DATE-OBS'] = ((datetime(2025, 1, 1)+timedelta(seconds=13*k)).isoformat(), 'Invented, unqualified timestamp')
        fits.writeto(output/f'pose-{k+1:02d}.fit', image, header)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('output', type=Path)
    make_demo(parser.parse_args().output)
