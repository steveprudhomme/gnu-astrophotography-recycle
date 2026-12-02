# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# COPIE DE LECTURE / READING COPY — original: examples/make_astrometry_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte du fichier original au commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
# EN: Original file context at commit ac1ee001dd4eb62f7711829313cf3c41873b2032.
"""FR : Fabriquer des étoiles et un catalogue fictifs, avec un biais WCS nominal de 0,5 seconde d'arc.
Une seconde d'arc est un angle, pas une seconde de temps. Le catalogue ne vient pas de Gaia.
Le code crée des fichiers avant l'appel au contrôle des copies ; utiliser le chemin local documenté.
Les données générées ne sont pas une mesure de sensibilité ou une qualification de l'horloge.
EN: Make fictional stars and a catalogue with a nominal 0.5-arcsecond WCS bias.
An arcsecond is an angle, not a time second. The catalogue is not Gaia data.
Files are created before the workset check; use the documented local path.
Generated data measure neither sensitivity nor clock qualification.
Fictional stars and reference catalog, with a known 0.5 arcsec WCS offset.
"""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS
from gar.workset import prepare_workset


if __name__=='__main__':
    root=Path(sys.argv[1]).resolve();root.mkdir(parents=True,exist_ok=False)
    # FR : Échelle de deux secondes d’arc par pixel ; les positions Astropy sont ici à origine zéro.
    # EN: Scale is two arcseconds per pixel; Astropy positions here are zero-based.
    w=WCS(naxis=2);w.wcs.crpix=[256,256];w.wcs.crval=[120,30]
    w.wcs.cd=np.array([[-2/3600,0],[0,2/3600]]);w.wcs.ctype=['RA---TAN','DEC--TAN']
    x,y=np.meshgrid(np.arange(50,451,80),np.arange(50,451,80));x=x.ravel();y=y.ravel()
    # FR : Calculer les réponses avant d’ajouter le biais à l’en-tête, avec le bruit de graine fixée.
    # EN: Compute reference answers before biasing the header, using the fixed noise seed.
    sky=w.pixel_to_world(x,y);yy,xx=np.indices((512,512));image=np.random.default_rng(7).normal(100,2,(512,512))
    for a,b in zip(x,y):image+=1000*np.exp(-((xx-a)**2+(yy-b)**2)/(2*(3/2.355)**2))
    # FR : Modifier seulement la carte : les étoiles du catalogue gardent leurs positions de référence.
    # EN: Change only the map; catalogue stars keep their reference positions.
    w.wcs.crval[0]+=.5/(3600*np.cos(np.deg2rad(30)))
    header=w.to_header();header['DATE-OBS']='2025-01-01T00:00:00'
    fits.PrimaryHDU(image.astype('float32'),header=header).writeto(root/'synthetic.fit')
    # FR : Colonnes semblables à Gaia, mais toutes les sources et propriétés sont inventées.
    # EN: Columns resemble Gaia, but all sources and properties are invented.
    n=len(x);catalog=Table({'source_id':np.arange(n),'ra':sky.ra.deg,'dec':sky.dec.deg,
        'pmra':np.zeros(n),'pmdec':np.zeros(n),'ref_epoch':np.full(n,2016.),
        'phot_g_mean_mag':np.full(n,13.),'ruwe':np.ones(n)})
    catalog.write(root/'catalog.csv',format='ascii.csv')
    (root/'provenance.json').write_text(json.dumps({'provider':'Synthetic tutorial; not actual Gaia sources',
        'sha256':hashlib.sha256((root/'catalog.csv').read_bytes()).hexdigest(),'injected_wcs_east_arcsec':.5}),encoding='utf-8')
    # FR : La racine autorisée des copies est local ; les fichiers précédents existent déjà à cette étape.
    # EN: The allowed copy root is local; earlier files already exist at this step.
    prepare_workset({'selection_schema_version':'1.0','files':[{'source':str(root/'synthetic.fit')}]},
                    root/'workset',Path(__file__).resolve().parents[1]/'local')
