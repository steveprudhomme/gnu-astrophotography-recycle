# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Essai exploratoire borné sur huit copies locales, sans cible au moteur.
EN: Bounded exploratory trial on eight local copies, without a target hint to the engine.
Native pixels and declared seconds do not establish UTC, astrometry or identity.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import shutil
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(ROOT))).absolute()
if str(ROOT/'src') not in sys.path:sys.path.insert(0,str(ROOT/'src'))
import numpy as np
from astropy.io import fits
from PIL import Image, ImageDraw
from gar.archive_processing import process_window_exploratory, PROCESSING_PARAMETERS, intensity, _aligned_plane
from gar.archive_detection import PROFILES, STREAK_PARAMETERS

SHA=re.compile(r'[0-9a-f]{64}\Z')
INDICES=(0,19,39,58,78,97,117,136)
REQUIRED_SOURCES=('src/gar/archive_processing.py','src/gar/archive_detection.py','src/gar/registration.py','src/gar/nearby_moving.py','src/gar/archive_time_coverage.py')
DISPLAY=dict(lower_percentile=5.,upper_percentile=99.5,duration_ms=700)


def _safe(path,*,image=False):
    """FR : Contrôler C:/local avant accès. EN: Check C:/local before access."""
    path=Path(path)
    if '..' in path.parts or PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:':raise ValueError('Chemin refusé. / Path refused.')
    if path.suffix.lower() in ('.fit','.fits','.fts') and not image:raise ValueError('Image hors sélection refusée. / Unselected image refused.')
    if not path.is_absolute():path=BASE/path
    path=Path(os.path.abspath(path))
    if not path.is_relative_to(BASE/'local'):raise ValueError('Copie locale requise. / Local copy required.')
    for part in (path,*path.parents):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Lien refusé. / Link refused.')
    return path


def _hash(path):
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def _number(x):return type(x) in (int,float) and math.isfinite(x)


def _pairs(items):
    result={}
    for k,v in items:
        if k in result:raise ValueError('Clé répétée. / Duplicate key.')
        result[k]=v
    return result


def _load_plan(path,digest):
    path=_safe(path)
    if path.suffix!='.json' or not isinstance(digest,str) or not SHA.fullmatch(digest) or _hash(path)!=digest:raise ValueError('Plan ou empreinte invalide. / Invalid plan or hash.')
    def floating(text):
        value=float(text)
        if not math.isfinite(value):raise ValueError('Nombre non fini. / Nonfinite number.')
        return value
    with path.open('rb') as stream:plan=json.load(stream,object_pairs_hook=_pairs,parse_float=floating,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nombre non fini. / Nonfinite number.')))
    if _hash(path)!=digest:raise ValueError('Plan modifié. / Plan changed.')
    return plan,path


def _source_pins(entries):
    """FR : Épingler le code exécuté de ROOT, pas une autre copie de BASE.
    EN: Pin executed code under ROOT, not another BASE checkout.
    """
    if not isinstance(entries,list):raise ValueError('Sources requises. / Sources required.')
    pins={}
    for entry in entries:
        if not isinstance(entry,dict) or set(entry)!={'path','sha256'} or not isinstance(entry['path'],str) or not isinstance(entry['sha256'],str) or not SHA.fullmatch(entry['sha256']):raise ValueError('Épingle source invalide. / Invalid source pin.')
        relative=Path(entry['path'])
        if relative.is_absolute() or PureWindowsPath(relative).drive or '..' in relative.parts or relative.suffix!='.py' or not relative.parts or relative.parts[0]!='src':raise ValueError('Source hors projet. / Source outside project.')
        path=ROOT/relative
        for part in (path,*path.parents):
            if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Lien source refusé. / Source link refused.')
        if entry['path'] in pins or _hash(path)!=entry['sha256']:raise ValueError('Source modifiée ou répétée. / Changed or repeated source.')
        pins[entry['path']]=entry['sha256']
    if not set(REQUIRED_SOURCES)<=pins.keys():raise ValueError('Sources gelées manquantes. / Missing frozen sources.')
    return pins


def resource_snapshot():
    """FR : Mesurer une réserve, sans la garantir dans le futur.
    EN: Measure a reserve without guaranteeing future availability.
    """
    if os.name=='nt':
        import ctypes
        class MemoryStatus(ctypes.Structure):
            _fields_=[('length',ctypes.c_ulong),('load',ctypes.c_ulong)]+[(name,ctypes.c_ulonglong) for name in ('total_physical','available_physical','total_page','available_page','total_virtual','available_virtual','extended')]
        status=MemoryStatus();status.length=ctypes.sizeof(status)
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):raise OSError('Memory status unavailable')
        available=int(status.available_physical)
    else:available=int(os.sysconf('SC_AVPHYS_PAGES')*os.sysconf('SC_PAGE_SIZE'))
    return dict(available_memory_bytes=available,free_disk_bytes=shutil.disk_usage(BASE).free)


def _header_hash(path):
    """FR : Lire seulement les blocs d'en-tête primaire, avant/après pixels.
    EN: Read primary header blocks only, before/after pixels.
    This avoids confusing Astropy's in-memory BSCALE/BZERO edits with file edits.
    """
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        for _ in range(4096):
            block=stream.read(2880)
            if len(block)!=2880:raise ValueError('En-tête FITS tronqué. / Truncated FITS header.')
            if stream.tell()==2880 and block[:8]!=b'SIMPLE  ':raise ValueError('FITS primaire non compressé requis. / Uncompressed primary FITS required.')
            digest.update(block)
            if any(block[i:i+8]==b'END     ' for i in range(0,2880,80)):return digest.hexdigest()
    raise ValueError('En-tête trop grand. / Header too large.')


def _read_frame(frame):
    """FR : Décoder une seule fois en lecture seule ; garder l'en-tête original.
    EN: Decode once in read-only mode; retain the original header snapshot.
    The returned float64 array is read-only; no header is passed to the engine.
    """
    path=_safe(frame['path'],image=True);before=_hash(path)
    if before!=frame['sha256']:raise ValueError('FITS modifié. / FITS changed.')
    header_before=_header_hash(path)
    with fits.open(path,mode='readonly',memmap=False,lazy_load_hdus=True) as hdus:
        hdu=hdus[0]
        if type(hdu) is not fits.PrimaryHDU:raise ValueError('HDU primaire standard requis. / Standard primary HDU required.')
        header=hdu.header.copy()
        shape=[header.get('NAXIS2'),header.get('NAXIS1')]
        if header.get('NAXIS')!=2 or shape!=frame['shape'] or header.get('PCOUNT',0)!=0 or header.get('GCOUNT',1)!=1 or header.get('BITPIX') not in (8,16,32,64,-32,-64):raise ValueError('Stockage FITS différent. / FITS storage differs.')
        if any(not _number(header.get(k,default)) for k,default in [('BSCALE',1),('BZERO',0)]):raise ValueError('Échelle FITS invalide. / Invalid FITS scaling.')
        if any(header.get(k)!=v for k,v in frame['expected_header'].items()):raise ValueError('En-tête différent. / Header differs.')
        # FR : Cet accès est le seul décodage natif de cette pose.
        # EN: This access is the frame's only native pixel decode.
        array=np.array(hdu.data,dtype=np.float64,copy=True)
        if array.shape!=tuple(frame['shape']):raise ValueError('Pixels de forme différente. / Different pixel shape.')
    header_after=_header_hash(path);after=_hash(path)
    if before!=after or header_before!=header_after:raise ValueError('FITS modifié pendant lecture. / FITS changed during reading.')
    array.flags.writeable=False
    return array,dict(frame_id=frame['frame_id'],sha256_before=before,sha256_after=after,header_sha256_before=header_before,header_sha256_after=header_after,decoded_once=True,readonly=True,header_not_sent_to_engine=True)


def _region_source(plan):
    """FR : Lier la région à sa preuve privée, jamais à des coordonnées publiques.
    EN: Bind the region to its private evidence, never to public coordinates.
    Paths from that evidence are compared lexically; no extra image is inspected.
    """
    pin=plan.get('post_search_region_source')
    if pin is None:
        if plan['input_kind']=='private_local_copy':raise ValueError('Preuve régionale requise. / Region evidence required.')
        return
    if not isinstance(pin,dict) or set(pin)!={'path','sha256'}:raise ValueError('Épingle régionale invalide. / Invalid region pin.')
    source,_=_load_plan(pin['path'],pin['sha256'])
    region=plan['post_search_region'];recorded=source.get('region',{});frame=source.get('frame',{})
    if not isinstance(recorded,dict) or any(recorded.get(k)!=region[r] for k,r in [('x','x'),('y','y'),('exclusion_radius_pixels','radius')]):raise ValueError('Région différente de sa preuve. / Region differs from its evidence.')
    def lexical(path):
        if not isinstance(path,str) or not path:raise ValueError('Chemin régional invalide. / Invalid region frame path.')
        value=Path(path)
        if '..' in value.parts or PureWindowsPath(value).drive and PureWindowsPath(value).drive.lower()!='c:':raise ValueError('Copie régionale hors périmètre. / Region frame outside scope.')
        return Path(os.path.abspath(value if value.is_absolute() else BASE/value))
    first=plan['frames'][0]
    if not isinstance(frame,dict) or lexical(frame.get('local_copy'))!=lexical(first['path']) or frame.get('sha256')!=first['sha256']:raise ValueError('Preuve d’une autre pose. / Evidence belongs to another frame.')


def _validate(plan):
    if not isinstance(plan,dict) or plan.get('schema')!='gar-local-comet-trial-plan-1' or plan.get('input_kind') not in ('synthetic','private_local_copy'):raise ValueError('Plan invalide. / Invalid plan.')
    if plan['input_kind']=='private_local_copy' and plan.get('session_id')!='T1-S1':raise ValueError('Séance substituée. / Substituted session.')
    frames=plan.get('frames')
    if not isinstance(frames,list) or len(frames)!=8:raise ValueError('Huit poses requises. / Eight frames required.')
    ids=set();paths=set();digests=set();seconds=[];shapes=[];size=0
    for epoch,frame in enumerate(frames):
        if not isinstance(frame,dict) or frame.get('epoch')!=epoch or type(frame.get('epoch')) is not int or type(frame.get('manifest_index')) is not int or frame['manifest_index']!=INDICES[epoch]:raise ValueError('Indices différents. / Different indices.')
        if not isinstance(frame.get('frame_id'),str) or not frame['frame_id'] or frame['frame_id'] in ids:raise ValueError('Identifiant répété ou absent. / Repeated or missing ID.')
        ids.add(frame['frame_id']);path=_safe(frame['path'],image=True)
        if path.suffix.lower() not in ('.fit','.fits','.fts') or str(path) in paths or not isinstance(frame['sha256'],str) or not SHA.fullmatch(frame['sha256']) or frame['sha256'] in digests:raise ValueError('FITS répété ou invalide. / Repeated or invalid FITS.')
        paths.add(str(path));digests.add(frame['sha256'])
        shape=frame.get('shape')
        if not isinstance(shape,list) or len(shape)!=2 or any(type(n) is not int or n<64 or n%2 for n in shape) or math.prod(shape)>20_000_000:raise ValueError('Dimensions refusées. / Dimensions refused.')
        shapes.append(tuple(shape));size+=math.prod(shape)*8
        header=frame.get('expected_header')
        if not isinstance(header,dict) or any(header.get(k)!=v for k,v in [('NAXIS',2),('NAXIS1',shape[1]),('NAXIS2',shape[0])]):raise ValueError('En-tête prévu incomplet. / Incomplete expected header.')
        t=frame.get('seconds_declared')
        if not _number(t) or seconds and t<=seconds[-1]:raise ValueError('Secondes déclarées croissantes requises. / Increasing declared seconds required.')
        seconds.append(t)
    if len(set(shapes))!=1 or size>256*1024**2:raise ValueError('Budget natif dépassé. / Native budget exceeded.')
    frozen=_source_pins(plan.get('source_pins'))
    expected=dict(processing_parameters=PROCESSING_PARAMETERS,profiles=PROFILES,streak_parameters=STREAK_PARAMETERS)
    if plan.get('parameters')!=expected:raise ValueError('Paramètres modifiés. / Parameters changed.')
    region=plan.get('post_search_region')
    if not isinstance(region,dict) or set(region)!={'reference_frame_id','x','y','radius'} or region['reference_frame_id']!=frames[0]['frame_id'] or not all(_number(region[k]) for k in ('x','y','radius')) or region['radius']<=0:raise ValueError('Région invalide. / Invalid region.')
    _region_source(plan)
    resources=resource_snapshot()
    if resources['available_memory_bytes']<=1024**3 or resources['free_disk_bytes']<=3*1024**3+512*1024**2:raise ValueError('Réserve insuffisante. / Insufficient reserve.')
    # FR : Tous les SHA passent avant le premier décodage, même si le dernier échoue.
    # EN: Every SHA passes before the first decode, even if the last one fails.
    for frame in frames:
        if _hash(_safe(frame['path'],image=True))!=frame['sha256']:raise ValueError('FITS différent. / FITS differs.')
    return frozen,resources,size


def _json_default(value):
    if isinstance(value,np.ndarray):return value.tolist()
    if isinstance(value,np.generic):return value.item()
    raise TypeError(type(value).__name__)


def _write(path,value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        if isinstance(value,dict):json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False,default=_json_default);stream.write('\n')
        else:stream.write(value)


def _media(images,frames,out,prefix,labels):
    """FR : Affichage seul, étirement par pose ; pixels du moteur inchangés.
    EN: Display-only per-frame stretch; engine pixels remain unchanged.
    """
    thumbnails=[]
    for i,(array,label) in enumerate(zip(images,labels)):
        finite=np.asarray(array)[np.isfinite(array)]
        if finite.size:
            low,high=np.percentile(finite,[DISPLAY['lower_percentile'],DISPLAY['upper_percentile']])
            if high<=low:high=low+1
            scaled=np.nan_to_num(np.clip((np.asarray(array)-low)/(high-low),0,1),nan=0,posinf=1,neginf=0)
        else:scaled=np.zeros(np.asarray(array).shape)
        image=Image.fromarray(np.asarray(scaled*255,dtype=np.uint8)).convert('RGB');image.thumbnail((480,480))
        canvas=Image.new('RGB',(480,510),'black');canvas.paste(image,((480-image.width)//2,25));ImageDraw.Draw(canvas).text((8,5),f'Epoch {i} | {label}',fill='white');thumbnails.append(canvas)
    montage=Image.new('RGB',(960,2040),'black')
    for i,im in enumerate(thumbnails):montage.paste(im,((i%2)*480,(i//2)*510))
    montage.save(out/(prefix+'-montage.png'))
    thumbnails[0].save(out/(prefix+'.gif'),save_all=True,append_images=thumbnails[1:],duration=DISPLAY['duration_ms'],loop=0,optimize=False)
    return dict(montage=prefix+'-montage.png',animation=prefix+'.gif',frames=8,display_parameters=DISPLAY,artificial_cadence=True,pixel_measurement=False)


def _match_region(result,region,frames):
    """FR : Comparer après sauvegarde ; une région ne confirme pas une identité.
    EN: Compare after saving; a region does not confirm identity.
    Positions extrapolated to the first frame remain explicitly predicted.
    """
    comparisons=[];first=frames[0]['frame_id'];t0=frames[0]['seconds_declared']
    for index,candidate in enumerate(result.get('candidates',[])):
        points=candidate.get('points',[]);observed=[p for p in points if p.get('frame_id')==first];positions=[];kind='not_comparable'
        if observed:
            positions=[dict(x=p['x'],y=p['y']) for p in observed];kind='measured_in_first_native_frame'
        else:
            usable=[p for p in points if all(_number(p.get(k)) for k in ('aligned_x','aligned_y','time_seconds'))]
            velocity=candidate.get('velocity_pixels_per_declared_second')
            if usable and isinstance(velocity,list) and len(velocity)==2 and all(_number(x) for x in velocity):
                point=min(usable,key=lambda p:p['time_seconds']);dt=t0-point['time_seconds']
                positions=[dict(x=point['aligned_x']+velocity[0]*dt,y=point['aligned_y']+velocity[1]*dt)];kind='predicted_at_first_epoch_not_observed'
        distances=[math.hypot(p['x']-region['x'],p['y']-region['y']) for p in positions]
        distance=min(distances) if distances else None
        if candidate.get('kind')=='streak' and len(positions)==2:
            a,b=positions;dx,dy=b['x']-a['x'],b['y']-a['y'];norm=dx*dx+dy*dy
            fraction=max(0.,min(1.,((region['x']-a['x'])*dx+(region['y']-a['y'])*dy)/norm)) if norm else 0.
            distance=math.hypot(a['x']+fraction*dx-region['x'],a['y']+fraction*dy-region['y'])
        comparisons.append(dict(candidate_index=index,kind=candidate.get('kind'),comparison_position_kind=kind,positions_at_first_epoch=positions,distance_native_pixels=distance,region_overlap=None if distance is None else distance<=region['radius'],identity_confirmed=False))
    matched=[c['candidate_index'] for c in comparisons if c['region_overlap'] is True]
    return dict(schema='gar-local-comet-region-comparison-1',reference_region=region,comparisons=comparisons,compatible_candidate_indices=matched,ambiguous=len(matched)>1,compatibility_is_not_identification=True,independent_truth_positions=0,blind_result_saved_before_match=True)


def run_trial(plan_path,*,expected_plan_sha,output):
    started=time.monotonic();plan,plan_file=_load_plan(plan_path,expected_plan_sha);frozen,resources,estimate=_validate(plan)
    out=_safe(output)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True);source_sha=_hash(Path(__file__));frames=plan['frames'];receipts=[];media={}
    trial=dict(schema='gar-local-comet-trial-1',input_kind=plan['input_kind'],plan_sha256=expected_plan_sha,source_sha256=source_sha,complete=False,products_valid=False,exit_code=2)
    def integrity():
        if _hash(plan_file)!=expected_plan_sha or _hash(Path(__file__))!=source_sha:raise ValueError('Plan ou recette modifié. / Plan or recipe changed.')
        region_pin=plan.get('post_search_region_source')
        if region_pin is not None and _hash(_safe(region_pin['path']))!=region_pin['sha256']:raise ValueError('Preuve régionale modifiée. / Region evidence changed.')
        for relative,digest in frozen.items():
            if _hash(ROOT/relative)!=digest:raise ValueError('Moteur modifié. / Engine changed.')
        for frame in frames:
            if _hash(_safe(frame['path'],image=True))!=frame['sha256']:raise ValueError('FITS modifié. / FITS changed.')
    try:
        images=[]
        for frame in frames:
            array,receipt=_read_frame(frame);images.append(array);receipts.append(receipt)
        media['raw']=_media(images,frames,out,'raw',['RAW / BRUT']*8)
        # FR : Aucune région, métadonnée, cible ou réponse n'entre dans cet appel.
        # EN: No region, metadata, target or answer enters this call.
        result=process_window_exploratory(images,[f['seconds_declared'] for f in frames],[f['frame_id'] for f in frames],metadata=None)
        blind=dict(schema='gar-local-comet-blind-result-1',input_kind=plan['input_kind'],engine_result=result,target_hints_sent=False,metadata_sent=False,shift_stack_requested=False)
        integrity();_write(out/'blind-result.json',blind)
        # FR : Sauvegarder les propositions avant tout rapprochement avec la région.
        # EN: Save proposals before any comparison with the reference region.
        comparison=_match_region(result,plan['post_search_region'],frames);_write(out/'region-comparison.json',comparison)
        models=result.get('frames_models',{})
        if all(models.get(f['frame_id'],{}).get('model_usable') is True for f in frames):
            labels=['REFERENCE' if models[f['frame_id']].get('reference_identity') else 'WEAK / FAIBLE' if models[f['frame_id']].get('exploratory_only') else 'STRICT' for f in frames]
            aligned=[_aligned_plane(intensity(a),models[f['frame_id']]) for a,f in zip(images,frames)]
            media['aligned']=_media(aligned,frames,out,'aligned',labels)
        else:media['aligned']=dict(status='unavailable',reason='at_least_one_registration_model_not_usable',raw_views_preserved=True)
        integrity()
        trial.update(engine_status=result.get('status'),engine_diagnostics=result.get('diagnostics'),frames_models=models,candidate_count=len(result.get('candidates',[])),
            compatible_candidate_count=len(comparison['compatible_candidate_indices']),ambiguous_region_matches=comparison['ambiguous'],media=media,frame_receipts=receipts,
            native_float64_estimate_bytes=estimate,initial_resources=resources,elapsed_seconds=time.monotonic()-started,display_parameters=DISPLAY,
            selection_indices=list(INDICES),seconds_are_declared_not_qualified=True,region_used_only_after_saved_search=True,independent_truth_positions=0,
            post_search_region_source=plan.get('post_search_region_source'),
            clock_qualified=False,absolute_astrometry_qualified=False,identity_confirmed=False,natural_recovery_qualified=False,historical_thresholds_changed=False,shift_stack_requested=False,
            complete=True,products_valid=True,exit_code=0)
        _write(out/'trial.json',trial)
        _write(out/'report.md','# Essai exploratoire / Exploratory trial\n\nÉtat du moteur / Engine status: '+str(result.get('status'))+'\n\nLes refus stricts et contrôles faibles restent visibles. Une région compatible ne confirme aucune identité.\nStrict refusals and weak controls remain visible. Region compatibility confirms no identity.\n\nLes temps sont déclarés ; la cadence GIF de 700 ms est artificielle.\nTimes are declared; the 700 ms GIF cadence is artificial.\n')
        integrity()
    except Exception as exc:
        trial.update(complete=False,products_valid=False,exit_code=2,error=type(exc).__name__+': '+str(exc),frame_receipts=receipts,media=media,elapsed_seconds=time.monotonic()-started)
        with (out/'trial.json').open('w',encoding='utf-8') as stream:json.dump(trial,stream,ensure_ascii=False,indent=2,allow_nan=False,default=_json_default)
        _write(out/'failure.json',dict(complete=False,products_valid=False,exit_code=2,error=trial['error']))
        raise
    return trial


def make_demo(output):
    """FR : Fabriquer huit FITS fictifs ; les réponses restent dans truth.json.
    EN: Make eight fictional FITS; answers remain separate in truth.json.
    """
    out=_safe(output)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True);rng=np.random.default_rng(2026123036);shape=(512,512);yy,xx=np.indices(shape);sky=np.zeros(shape)
    stars=rng.uniform(30,482,(48,2))
    for x,y in stars:sky+=rng.uniform(400,900)*np.exp(-((xx-x)**2+(yy-y)**2)/8)
    frames=[];truth=[]
    for epoch,index in enumerate(INDICES):
        x,y=210+4*epoch,280+2*epoch
        array=100+sky+350*np.exp(-((xx-x)**2+(yy-y)**2)/(2*6**2))+rng.normal(0,2,shape)
        # FR : Le stockage unsigned teste BZERO sans écriture pendant lecture.
        # EN: Unsigned storage exercises BZERO without writes during reading.
        hdu=fits.PrimaryHDU(np.asarray(np.clip(array,0,65000),dtype=np.uint16));hdu.header['GARSYNTH']=True;hdu.header['DATE-OBS']=f'2000-01-01T00:{epoch:02}:00';hdu.header['EXPTIME']=10
        path=out/f'frame-{epoch}.fits';hdu.writeto(path,overwrite=False)
        frames.append(dict(epoch=epoch,manifest_index=index,frame_id=f'demo-{epoch}',path=path.relative_to(BASE).as_posix(),sha256=_hash(path),shape=list(shape),seconds_declared=60.*epoch,expected_header=dict(NAXIS=2,NAXIS1=512,NAXIS2=512,GARSYNTH=True,BZERO=32768,BSCALE=1)))
        truth.append(dict(frame_id=f'demo-{epoch}',x=x,y=y,synthetic=True))
    plan=dict(schema='gar-local-comet-trial-plan-1',input_kind='synthetic',session_id='fictional-S36',frames=frames,
        source_pins=[dict(path=relative,sha256=_hash(ROOT/relative)) for relative in REQUIRED_SOURCES],
        parameters=dict(processing_parameters=PROCESSING_PARAMETERS,profiles=PROFILES,streak_parameters=STREAK_PARAMETERS),
        post_search_region=dict(reference_frame_id='demo-0',x=210,y=280,radius=40))
    _write(out/'plan.json',plan);_write(out/'truth.json',dict(schema='gar-local-comet-demo-truth-1',never_read_by_runner=True,stars=stars.tolist(),positions=truth))
    return out/'plan.json'


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--make-demo',type=Path);parser.add_argument('--plan',type=Path);parser.add_argument('--expected-plan-sha');parser.add_argument('--output',type=Path)
    try:
        args=parser.parse_args(argv)
        if args.make_demo:
            if args.plan or args.expected_plan_sha or args.output:raise ValueError('Modes exclusifs. / Exclusive modes.')
            print(make_demo(args.make_demo));return 0
        if not args.plan or not args.expected_plan_sha or not args.output:raise ValueError('Plan, SHA et sortie requis. / Plan, SHA and output required.')
        run_trial(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output);return 0
    except Exception as exc:
        print('Essai interrompu / Trial interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
