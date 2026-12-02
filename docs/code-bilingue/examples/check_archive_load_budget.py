# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# COPIE DE LECTURE / READING COPY — original: examples/check_archive_load_budget.py
# FR : Documentation seulement ; ne pas importer, exécuter ou remplacer l’original.
# EN: Documentation only; do not import, execute or replace the original.
# FR : Les chemins relatifs et contrôles gardent le contexte du fichier original.
# EN: Relative paths and guards retain the original file context.
"""FR : Tester des descriptions inventées, sans créer d'image ou tableau de pixels.
Le budget de chargement estime des octets, pas toute la mémoire du processus.
EN: Check invented descriptors without creating images or pixel arrays.
The loading budget estimates bytes, not total process memory.
Decide from invented descriptors; no FITS or pixel array is created.
"""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_load_budget import assess_window_load


def main():
    """FR : Exposer quatre décisions et leurs motifs avant tout décodage de pixels.
    Dimensions donne des tailles d'axes ; BITPIX décrit le stockage FITS déclaré.
    L'estimation inclut les entrées décodées, une copie transitoire et une réserve.
    Elle ne réserve pas la RAM et ne mesure ni bibliothèques ni calcul ultérieur.
    Un motif inattendu provoque RuntimeError. Zéro valide ce petit exercice seul.
    EN: Show four decisions and reasons before any pixel decoding.
    Dimensions holds axis sizes; BITPIX describes declared FITS storage.
    The estimate includes decoded inputs, one transient copy and a reserve.
    It neither reserves RAM nor measures libraries or later computation.
    An unexpected reason raises RuntimeError. Zero checks this small exercise only.
    """
    small=dict(dimensions=[1080,1920],bitpix=16,compressed=False)
    large=dict(dimensions=[600_000,64],bitpix=16,compressed=False)
    # FR : Distinguer nombre de poses, plafond de pixels et budget cumulé.
    # EN: Separate frame capacity, pixel limit and cumulative loading budget.
    cases=[('huit_poses', [small]*8, 'accepted', 'within_loading_budget'),
           ('neuf_poses', [small]*9, 'refused', 'processor_frame_capacity'),
           ('trop_de_pixels', [large], 'refused', 'frame_pixel_limit'),
           ('budget_cumule', [dict(dimensions=[2000,2000],bitpix=16,compressed=False)]*8,
            'refused','loading_budget_exceeded')]
    decisions=[]
    for name,descriptors,status,reason in cases:
        result=assess_window_load(descriptors)
        if result['status']!=status or result['reason']!=reason:
            raise RuntimeError('Résultat inattendu pour '+name)
        decisions.append(dict(case=name,**result))
    print(json.dumps(dict(synthetic_only=True,observation_files_opened=False,pixel_arrays_created=False,
                          decisions=decisions),ensure_ascii=False,indent=2))
    return 0


if __name__=='__main__':raise SystemExit(main())
