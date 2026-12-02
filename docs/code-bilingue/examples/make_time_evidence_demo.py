# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# COPIE DE LECTURE / READING COPY — original: examples/make_time_evidence_demo.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Contexte original au commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
# EN: Original context at commit f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda.
"""FR : Créer quatre copies fictives pour préparer les preuves de temps.
Des déclarations détaillées, absentes ou contradictoires ne qualifient aucune horloge.
Le workset contient des empreintes locales et une source fictive à ne pas ouvrir.
EN: Create four synthetic copies for time-evidence preparation.
Detailed, missing or contradictory declarations qualify no clock.
The workset holds local hashes and a fictional source that must not be opened.
Synthetic local workset for evidence preparation; no external source.
"""
import argparse
import json
from pathlib import Path
from astropy.io import fits
import numpy as np
from gar.workset import digest


def make_demo(output):
    """FR : Écrire quatre en-têtes, trois images 32×32 et un cube de trois plans.
    Les durées et erreurs déclarées sont en secondes, sans mesure indépendante.
    Le cas trois garde date répétée, fin antérieure et erreur négative.
    Seul output/copies doit être neuf ; une racine output existante n'est pas refusée à elle seule.
    EN: Write four headers, three 32×32 images and a three-plane cube.
    Declared durations and errors use seconds without independent measurement.
    Case three retains a duplicate date, reversed end and negative error.
    Only output/copies must be new; an existing output root alone is not rejected.
    """
    output = Path(output)
    (output/'copies').mkdir(parents=True, exist_ok=False)
    files = []
    for i in range(1, 5):
        header = fits.Header()
        header['DATE-OBS'] = ('2025-01-01T00:00:00.123456', 'Image created time')
        header['EXPTIME'] = 10.
        header['PROGRAM'] = 'Synthetic acquisition software'
        # FR : Ajouter des déclarations UTC et firmware fictif, pas une preuve de justesse.
        # EN: Add UTC and fictional firmware declarations, not accuracy evidence.
        if i >= 2:
            header['TIMESYS'] = 'UTC'; header['TIMEUNIT'] = 's'
            header['DATE-BEG'] = '2025-01-01T00:00:00'
            header['DATE-END'] = '2025-01-01T00:00:10'
            header['DATE-AVG'] = '2025-01-01T00:00:05'
            header['TELAPSE'] = 10.; header['TIMSYER'] = .001; header['TIMRDER'] = .0001
            header['FIRMWARE'] = 'FICTITIOUS-1.0'
        if i == 3:
            header.append(('DATE-OBS', '2025-01-01T00:00:01', 'Conflicting declaration'))
            header['DATE-END'] = '2024-12-31T23:59:59'
            header['EXPOSURE'] = 12.; header['TIMSYER'] = -.1
        data = np.zeros((3, 32, 32) if i == 4 else (32, 32), dtype=np.uint16)
        if i == 4:
            header['STACKCNT'] = 20; header['TOTALEXP'] = 200.
        path = output/'copies'/f'synthetic-{i}.fit'
        fits.writeto(path, data, header)
        files.append({'local_copy': f'copies/{path.name}', 'sha256_copy': digest(path),
                      'source': 'UNUSED_EXTERNAL_SOURCE_DO_NOT_OPEN'})
    # FR : workset.json peut remplacer un fichier dans une racine existante, même si copies doit être neuf.
    # FR : L’exercice recommande une racine neuve ; la fonction ne garantit pas ce refus.
    # EN: workset.json can replace a file in an existing root, even though copies must be new.
    # EN: The exercise recommends a new root; the function does not enforce that refusal.
    (output/'workset.json').write_text(json.dumps({'success': True, 'files': files}, indent=2), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    make_demo(parser.parse_args().output)
