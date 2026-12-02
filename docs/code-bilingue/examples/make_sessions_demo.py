# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: fictional observations for session grouping.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
# COPIE DE LECTURE / READING COPY — original: examples/make_sessions_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte du fichier original au commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
# EN: Original file context at commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
"""FR : Fabriquer neuf fichiers fictifs pour expliquer les groupes de poses.
Les écarts de dates, filtres et cibles sont choisis, pas observés.
Une copie et un cube aident à vérifier les exclusions, sans regrouper réellement ici.
EN: Make nine fictional files to explain frame grouping.
Date gaps, filters and targets are chosen rather than observed.
A copy and cube help check exclusions; this generator does not group frames.
Generate nine local FITS files, without overwriting any directory.
"""
from pathlib import Path
import shutil
import sys

from astropy.io import fits
import numpy as np


def make_demo(destination):
    """FR : Écrire sept poses, une copie exacte et un cube déclaré empilé.
    Les dates servent à l'exercice : elles ne certifient ni UTC ni une cadence réelle.
    Une date est absente ; les configurations différentes ne doivent pas être confondues.
    Le dossier doit être neuf. Les pixels constants ne simulent pas une photométrie.
    EN: Write seven frames, one exact copy and a cube declared as stacked.
    Dates serve the exercise; they certify neither UTC nor a real cadence.
    One date is absent; different configurations must not be conflated.
    The directory must be new. Constant pixels do not simulate photometry.
    """
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=False)
    # FR : Séparer les changements de temps, filtre et cible pour rendre les décisions lisibles.
    # EN: Separate time, filter and target changes to make decisions readable.
    scenarios = [
        ('2025-01-01T20:00:00', 'Simulated A', 'SIMULATED-CLEAR'),
        ('2025-01-01T20:00:10', 'Simulated A', 'SIMULATED-CLEAR'),
        ('2025-01-01T21:00:00', 'Simulated A', 'SIMULATED-CLEAR'),
        ('2025-01-02T20:00:00', 'Simulated A', 'SIMULATED-CLEAR'),
        ('2025-01-01T20:00:05', 'Simulated A', 'SIMULATED-LP'),
        ('2025-01-01T20:00:00', 'Simulated B', 'SIMULATED-CLEAR'),
        (None, 'Simulated A', 'SIMULATED-CLEAR'),
    ]
    for index, (date, target, filter_name) in enumerate(scenarios, 1):
        hdu = fits.PrimaryHDU(np.full((48, 64), index, dtype=np.uint16))
        for key, value in {'OBJECT':target, 'FILTER':filter_name, 'INSTRUME':'Simulated camera',
                           'BAYERPAT':'GRBG', 'EQMODE':False, 'EXPTIME':10.0}.items():
            hdu.header[key] = value
        if date is not None:
            hdu.header['DATE-OBS'] = (date, 'Synthetic declared timestamp')
        hdu.writeto(destination/f'frame-{index:02d}.fit')
    # FR : Le doublon ne représente pas une deuxième observation ; le cube garde un cas distinct.
    # EN: The duplicate is not a second observation; the cube retains a separate case.
    shutil.copyfile(destination/'frame-01.fit', destination/'zz-copy.fit')
    stacked = fits.PrimaryHDU(np.zeros((3,48,64), dtype=np.uint16))
    stacked.header['STACKCNT'] = 2
    stacked.writeto(destination/'Stacked-demo.fit')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python examples/make_sessions_demo.py NOUVEAU_DOSSIER')
    make_demo(sys.argv[1])
