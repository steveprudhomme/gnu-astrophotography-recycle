# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: fictional WCS headers for the tutorial.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
# COPIE DE LECTURE / READING COPY — original: examples/make_wcs_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte du fichier original au commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
# EN: Original file context at commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
"""FR : Construire huit FITS fictifs pour lire des déclarations WCS.
Une WCS relie des pixels à des directions du ciel ; une déclaration peut être incomplète.
Les variantes comprennent des cartes partielles, singulières et avec distorsion SIP.
Ce générateur n'établit pas la validité astrométrique d'observations.
EN: Build eight fictional FITS files for reading WCS declarations.
WCS links pixels to sky directions; a declaration may be incomplete.
Variants include partial, singular and SIP-distorted maps.
This generator does not establish astrometric validity of observations.
Create eight small fictional FITS; no existing directory is overwritten.
"""
from pathlib import Path
import shutil
import sys

from astropy.io import fits
import numpy as np


def make_demo(destination):
    """FR : Écrire six variantes 48×64, une copie et une extension d'image.
    CRVAL est en degrés ; les coefficients CD sont en degrés par pixel.
    CRPIX garde la convention FITS d'origine un.
    Les nombres sont des exemples, sans calibration réelle ou téléchargement.
    La matrice nulle est volontairement singulière ; le contrôle doit garder ce refus.
    Un dossier existant est refusé avant la génération.
    EN: Write six 48×64 variants, one copy and an image extension.
    CRVAL uses degrees; CD coefficients use degrees per pixel.
    CRPIX retains the FITS one-based convention.
    Numbers are examples without real calibration or downloads.
    The zero matrix is intentionally singular; the diagnostic must retain that refusal.
    An existing directory is rejected before generation.
    """
    destination=Path(destination)
    destination.mkdir(parents=True,exist_ok=False)
    wcs={'CTYPE1':'RA---TAN','CTYPE2':'DEC--TAN','CRPIX1':32.0,'CRPIX2':24.0,
         'CRVAL1':120.0,'CRVAL2':30.0,'CD1_1':-0.001,'CD1_2':0.0,
         'CD2_1':0.0,'CD2_2':0.001,'CUNIT1':'deg','CUNIT2':'deg'}
    # FR : Chaque variante teste la lecture de cartes, pas l’exactitude absolue du ciel.
    # EN: Each variant tests header interpretation, not absolute sky accuracy.
    variants=[{'RA':120.0,'DEC':30.0},{'CTYPE1':'RA---TAN'},dict(wcs),
              dict(wcs,CD1_1=0.0,CD2_2=0.0),
              dict(wcs,CTYPE1='RA---TAN-SIP',CTYPE2='DEC--TAN-SIP',
                   A_ORDER=2,B_ORDER=2,A_2_0=1e-5,B_0_2=1e-5),
              {k:v for k,v in wcs.items() if k!='CRPIX1'}]
    for i,metadata in enumerate(variants,1):
        hdu=fits.PrimaryHDU(np.full((48,64),i,dtype=np.uint16))
        hdu.header['OBJECT']='Synthetic WCS field'
        for key,value in metadata.items():hdu.header[key]=value
        hdu.writeto(destination/f'frame-{i:02d}.fit')
    shutil.copyfile(destination/'frame-03.fit',destination/'zz-copy.fit')
    # FR : L’en-tête WCS appartient à l’extension ; ne pas le supposer présent dans le primaire vide.
    # EN: WCS belongs to the extension; do not assume it exists in the empty primary.
    extension=fits.ImageHDU(np.zeros((48,64),dtype=np.uint16))
    for key,value in wcs.items():extension.header[key]=value
    fits.HDUList([fits.PrimaryHDU(),extension]).writeto(destination/'multi-hdu.fit')


if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('Usage: python examples/make_wcs_demo.py NOUVEAU_DOSSIER')
    make_demo(sys.argv[1])
