# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: fictional timing faults for the tutorial.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
# COPIE DE LECTURE / READING COPY — original: examples/make_timing_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte du fichier original au commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
# EN: Original file context at commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
"""FR : Inventer onze FITS pour distinguer déclaration d'heure et preuve d'horloge.
Les dates manquantes, répétées ou hors du sous-ensemble pris en charge restent intentionnelles.
Même une étiquette UTC avec début de pose ne mesure pas la justesse d'une horloge.
EN: Invent eleven FITS files to distinguish time declarations from clock evidence.
Missing, repeated or unsupported dates remain intentional.
Even a UTC label with exposure start does not measure clock accuracy.
Produce eleven tiny fictional FITS, not real clock measurements.
"""
from pathlib import Path
import shutil
import sys

from astropy.io import fits
import numpy as np


def make_demo(destination):
    """FR : Écrire neuf poses, une copie identique et un cube déclaré empilé.
    Les durées EXPTIME/EXPOSURE sont en secondes déclarées ; le cas huit les contredit.
    La liste inclut une seconde intercalaire, sans promettre son traitement par le parseur.
    Les décimales des dates ne constituent pas une précision mesurée.
    Le dossier doit être nouveau ; aucune observation personnelle n'est lue.
    EN: Write nine frames, one identical copy and a cube declared as stacked.
    EXPTIME/EXPOSURE durations use declared seconds; case eight makes them disagree.
    The list includes a leap second without promising parser support.
    Date decimals are not measured accuracy.
    The directory must be new; no personal observation is read.
    """
    destination=Path(destination)
    destination.mkdir(parents=True,exist_ok=False)
    dates=['2025-01-01T00:00:00.123456','2025-01-01T00:00:05.123456',
           '2025-01-01T00:00:05.123456','2025-01-01T00:40:00.123456',None,
           '2025-01-01','2016-12-31T23:59:60','2025-01-01T00:40:10.123456',
           '2025-01-01T00:40:20.123456']
    for index,date in enumerate(dates,1):
        hdu=fits.PrimaryHDU(np.full((48,64),index,dtype=np.uint16))
        for key,value in {'OBJECT':'Simulated timing field','INSTRUME':'Simulated camera',
                           'FILTER':'SIMULATED','BAYERPAT':'GRBG','EQMODE':False,
                           'EXPTIME':10.0,'EXPOSURE':20.0 if index==8 else 10.0}.items():
            hdu.header[key]=value
        if date is not None:
            hdu.header['DATE-OBS']=(date,'Start of exposure' if index==9 else 'Image created time')
        # FR : Ce cas déclare UTC ; aucune synchronisation ou erreur instrumentale n’est mesurée.
        # EN: This case declares UTC; no synchronization or instrumental error is measured.
        if index==9:
            hdu.header['TIMESYS']='UTC'
        hdu.writeto(destination/f'frame-{index:02d}.fit')
    # FR : Le doublon et le cube ne doivent pas artificiellement augmenter la cadence de poses indépendantes.
    # EN: The duplicate and cube must not artificially increase independent-frame cadence.
    shutil.copyfile(destination/'frame-01.fit',destination/'zz-copy.fit')
    stacked=fits.PrimaryHDU(np.zeros((3,48,64),dtype=np.uint16))
    stacked.header['STACKCNT']=2
    stacked.writeto(destination/'Stacked-demo.fit')


if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('Usage: python examples/make_timing_demo.py NOUVEAU_DOSSIER')
    make_demo(sys.argv[1])
