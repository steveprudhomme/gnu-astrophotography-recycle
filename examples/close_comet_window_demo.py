# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Étoiles entièrement fictives et sélection sans scores.
EN: Entirely synthetic stars and selection without scores; no comet recovery.
"""
import argparse,importlib.util,json
from pathlib import Path
from astropy.io import fits


def load(name,path):
    """FR : Charger un exemple conservé. EN: Load a retained example."""
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


runner=load('close_runner',Path(__file__).with_name('run_close_comet_window.py'))
old=load('stellar_demo',Path(__file__).with_name('registration_replay_demo.py'))


def fixture(base,pins):
    """FR : Créer huit copies et leurs cartes fictives.
    EN: Create eight copies and fictional cached headers. Known transforms are
    used only by the generator, never supplied to replay or selection.
    """
    base=Path(base);(base/'copies').mkdir(parents=True)
    images,_=old.render();records=[]
    for i,image in enumerate(images):
        hdu=fits.PrimaryHDU(image);hdu.header.update(OBJECT='Synthetic stars',INSTRUME='Fictional',EXPTIME=10.,GAIN=80)
        hdu.header['DATE-OBS']=f'2040-01-02T00:{11*i//60:02d}:{11*i%60:02d}'
        p=base/'copies'/f'{i:02d}.fit';hdu.writeto(p);value=runner.io.digest(p)
        records.append(dict(local_copy='copies/'+p.name,sha256_copy=value,sha256_before=value,sha256_after=value,
            hdus=[dict(hdu_index=0,type='PrimaryHDU',cards=[dict(keyword=c.keyword,value=c.value) for c in hdu.header.cards])]))
    wp=base/'workset.json';runner.save(wp,dict(success=True,files=records))
    plan=dict(mission='REG-15-close-comet-window',source_pins=pins,workset_path=str(wp),workset_sha256=runner.io.digest(wp),
              selection=runner.select(dict(success=True,files=records)))
    mp=base/'manifest.json';runner.save(mp,plan);return mp


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    base=runner.io.local(a.output)
    if base.exists():p.error('Sortie neuve requise. / New output required.')
    manifest=fixture(base,{n:runner.io.digest(runner.ROOT/n) for n in runner.SOURCES})
    r=runner.run(manifest,runner.io.digest(manifest),base/'run')
    print('Fictif / Synthetic:',r['replay']['status'],r['eligible_for_separate_recovery_trial'])
    raise SystemExit(0 if r['eligible_for_separate_recovery_trial'] else 2)
