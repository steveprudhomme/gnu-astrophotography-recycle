# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""Decide from invented descriptors; no FITS or pixel array is created."""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gar.archive_load_budget import assess_window_load


def main():
    small=dict(dimensions=[1080,1920],bitpix=16,compressed=False)
    large=dict(dimensions=[600_000,64],bitpix=16,compressed=False)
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
