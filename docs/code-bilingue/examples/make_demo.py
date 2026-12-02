# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: generate public, synthetic tutorial inputs.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
# COPIE DE LECTURE / READING COPY — original: examples/make_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte du fichier original au commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
# EN: Original file context at commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
"""FR : Présenter cinq petits FITS entièrement inventés pour l'inventaire.
Les formes 2D, cube, copie identique et extension illustrent des cas différents.
Aucune donnée du télescope n'est lue ; les heures écrites ne sont pas qualifiées.
EN: Present five small invented FITS files for inventory practice.
Two-dimensional images, a cube, an identical copy and an extension show different cases.
No telescope data are read; written times are not qualified.
Create small fictional FITS files; never overwrite an existing directory.
"""
from pathlib import Path
import shutil
import sys

from astropy.io import fits
import numpy as np


def make_demo(destination):
    """FR : Écrire deux poses 48×64, leur copie, un cube et un fichier à extension.
    La forme est hauteur×largeur ; les valeurs uint16 sont des nombres inventés.
    Le cube répète trois plans et déclare STACKCNT=2, sans empilement scientifique.
    Le dossier doit être nouveau : mkdir refuse un dossier déjà présent.
    Pour l'atelier, choisir un chemin sous local ; cette fonction ne l'impose pas.
    EN: Write two 48×64 frames, their copy, a cube and a file with an extension.
    Shape is height×width; uint16 values are invented numbers.
    The cube repeats three planes and declares STACKCNT=2 without scientific stacking.
    The directory must be new: mkdir rejects an existing directory.
    For the workshop, choose a path under local; this function does not enforce it.
    """
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=False)
    pixels = np.arange(48 * 64, dtype=np.uint16).reshape(48, 64)
    for index in (1, 2):
        hdu = fits.PrimaryHDU(pixels + index)
        hdu.header['OBJECT'] = 'Synthetic tutorial field'
        hdu.header['DATE-OBS'] = (f'2025-01-01T00:00:{10*index:02d}', 'Synthetic timestamp, unqualified')
        hdu.header['EXPTIME'] = 10.0
        hdu.header['BAYERPAT'] = 'GRBG'
        hdu.header['FILTER'] = 'SIMULATED'
        hdu.writeto(destination / f'pose-{index}.fit')
    # FR : Cette copie garde les mêmes octets ; elle doit rester un doublon, pas une pose indépendante.
    # EN: This copy keeps identical bytes; it remains a duplicate, not an independent frame.
    shutil.copyfile(destination/'pose-1.fit', destination/'pose-1-copy.fit')
    stacked = fits.PrimaryHDU(np.stack([pixels] * 3))
    stacked.header['STACKCNT'] = 2
    stacked.header['BAYERPAT'] = 'GRBG'
    stacked.writeto(destination/'Stacked-demo.fit')
    # FR : Le primaire est vide ; les pixels appartiennent ici à la première extension.
    # EN: The primary HDU is empty; pixels belong to the first extension here.
    fits.HDUList([fits.PrimaryHDU(), fits.ImageHDU(pixels)]).writeto(destination/'multi-hdu.fit')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python examples/make_demo.py NOUVEAU_DOSSIER')
    make_demo(sys.argv[1])
