# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Nouveau banc du profil à départ large, séparé du réservé déjà connu.

La génération ne charge aucun moteur, PRF, CDF ou ancienne référence. Elle
intègre directement les densités par sous-pixels uniformes 64/128, puis applique
Richardson. Les réponses et spécifications restent séparées du manifeste moteur.
EN: Seal, predict and compare a distinct internal stellar benchmark. Generation
does not import production PRFs, CDFs or old references. Direct midpoint64/128
integration with Richardson is independent of the fitted model implementation.
This explicit copy changes seed, constellation and profile binding only.
The independent integrator and all acceptance criteria remain unchanged.
This internal reserved exercise is not external scientific certification.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import shutil
import sys

import numpy as np

ROOT=Path(__file__).resolve().parents[1]
BENCHMARK_BASE=next((p.parent for p in ROOT.parents if p.name=='local'),ROOT)
BENCHMARK_BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(BENCHMARK_BASE))).absolute()
SEED=2026121310
PROFILE_ID='guided_stellar_prf_wide_start_v1'
SCENES=('A1','A2','A3','S1','S2','S3','S4','S5')
LABELS=('F1','F2','F3','C1','C2')
TRAINING=list(LABELS[:3]); CONTROLS=list(LABELS[3:])
CRITERIA=dict(nominal_expected=120,nominal_centre_error_max_pixels=.5,
    nominal_median_bias_norm_max_pixels=.15,negative_expected=64,negative_accepted_max=0,
    nominal_nonreference_registrations_expected=21,bad_comparisons_must_block=True,
    reference_refusal_must_block_all=True)


def _sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1024**2),b''):h.update(block)
    return h.hexdigest()


def _save(path,value):
    with Path(path).open('x',encoding='utf-8') as stream:
        json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False)


def _load(path):
    def pairs(items):
        result={}
        for key,value in items:
            if key in result:raise ValueError('Duplicate JSON key: '+key)
            result[key]=value
        return result
    def constant(value):raise ValueError('Nonfinite JSON constant: '+value)
    with Path(path).open(encoding='utf-8') as stream:
        return json.load(stream,object_pairs_hook=pairs,parse_constant=constant)


def _exact(a,b):
    if type(a) is not type(b):return False
    if isinstance(a,dict):return set(a)==set(b) and all(_exact(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(_exact(x,y) for x,y in zip(a,b))
    return a==b


def _array_path(base,row):
    value=row.get('path')
    if not isinstance(value,str):raise ValueError('Array path required')
    relative=Path(value)
    if relative.is_absolute() or '..' in relative.parts or len(relative.parts)!=2 or relative.parts[0]!='arrays' or relative.suffix!='.npy':
        raise ValueError('Relative arrays/*.npy path required')
    return _safe_local(base/relative)


def _safe_local(path):
    """FR : Sources de données et sorties dans la base locale autorisée.
    EN: Bound data/output paths to local/ under the declared benchmark base.
    Source code can be elsewhere; this guard only handles benchmark artifacts.
    """
    path=Path(path).absolute()
    if '..' in path.parts:raise ValueError('Parent traversal refused')
    try:relative=path.relative_to(BENCHMARK_BASE)
    except ValueError as exc:raise ValueError('Path outside benchmark base') from exc
    if not relative.parts or relative.parts[0]!='local':raise ValueError('local/ under benchmark base required')
    for parent in [path,*path.parents]:
        if parent.is_symlink() or getattr(parent,'is_junction',lambda:False)():raise ValueError('Links/junctions refused')
    return path


def _pinned_path(base,pin):
    if not isinstance(pin,dict) or set(pin)!={'path','sha256'} or not isinstance(pin['path'],str) or not isinstance(pin['sha256'],str) or len(pin['sha256'])!=64 or any(c not in '0123456789abcdef' for c in pin['sha256']):raise ValueError('Strict evidence pin required')
    return _safe_local(base/pin['path'])


def _array_descriptor(path,expected_shape):
    """FR : Lire seulement l'en-tête avant toute allocation de pixels.
    EN: Validate NPY shape/dtype/size from the header before allocating pixels.
    """
    with path.open('rb') as stream:
        version=np.lib.format.read_magic(stream)
        if version==(1,0):shape,fortran,dtype=np.lib.format.read_array_header_1_0(stream)
        elif version==(2,0):shape,fortran,dtype=np.lib.format.read_array_header_2_0(stream)
        else:raise ValueError('NPY1/2 required')
        offset=stream.tell()
    size=math.prod(shape)*dtype.itemsize
    if shape!=expected_shape or dtype.kind not in 'ifu' or dtype.hasobject or size>256*1024**2 or path.stat().st_size<offset+size:raise ValueError('NPY shape/dtype/size refused')
    return dict(shape=shape,dtype=dtype.str,fortran=fortran)


def _validate_manifest(manifest,base):
    if manifest.get('stellar_reserved_manifest_schema_version')!='1.0' or type(manifest.get('seed')) is not int or manifest['seed']!=SEED:
        raise ValueError('Reserved manifest1.0 required')
    if manifest.get('profile_id')!=PROFILE_ID:raise ValueError('Wide-start profile manifest required')
    if not _exact(manifest.get('criteria'),CRITERIA) or manifest.get('labels')!=list(LABELS) or manifest.get('training_labels')!=TRAINING or manifest.get('control_labels')!=CONTROLS:
        raise ValueError('Manifest criteria/roles differ')
    if not isinstance(manifest.get('scenes'),list) or len(manifest['scenes'])!=8 or [s.get('scene') for s in manifest['scenes']]!=list(SCENES):
        raise ValueError('Eight ordered scenes required')
    rows=[]
    for scene in manifest['scenes']:
        frames=scene.get('frames')
        if not isinstance(frames,list) or len(frames)!=8:raise ValueError('Eight epochs required')
        for epoch,row in enumerate(frames):
            if set(row)!={'epoch','path','sha256','guides'} or type(row['epoch']) is not int or row['epoch']!=epoch or set(row['guides'])!=set(LABELS):
                raise ValueError('Exact epoch/guide ledger required')
            for position in row['guides'].values():
                if position is not None and (not isinstance(position,dict) or set(position)!={'x','y'} or any(type(v) not in (int,float) or not math.isfinite(v) for v in position.values())):
                    raise ValueError('Finite native guide required')
        rows.extend(frames)
    negatives=manifest.get('negatives')
    if not isinstance(negatives,list) or len(negatives)!=64:raise ValueError('64 negative witnesses required')
    for index,row in enumerate(negatives):
        if set(row)!={'index','path','sha256','guide'} or type(row['index']) is not int or row['index']!=index:
            raise ValueError('Exact witness ledger required')
    rows.extend(negatives)
    for row in rows:
        _array_path(base,row)
        if not isinstance(row['sha256'],str) or len(row['sha256'])!=64 or any(v not in '0123456789abcdef' for v in row['sha256']):raise ValueError('Array hash required')
    if len({row['path'] for row in rows})!=128:raise ValueError('128 distinct array paths required')
    _pinned_path(base,manifest['specification']);_pinned_path(base,manifest['answers'])


def _prediction_ledger(prediction):
    scene=prediction.get('scene');negative=scene=='negatives'
    if scene not in (*SCENES,'negatives'):raise ValueError('Unknown prediction scene')
    if prediction.get('stellar_reserved_predictions_schema_version')!='1.0' or any(type(prediction.get(k)) is not bool for k in ('predictions_complete','all_inputs_unchanged','all_sources_unchanged','manifest_unchanged','benchmark_source_unchanged')):
        raise ValueError('Explicit prediction completion/integrity booleans required')
    rows=prediction.get('results')
    if not isinstance(rows,list) or len(rows)!=(64 if negative else 8):raise ValueError('Incomplete prediction ledger')
    for index,row in enumerate(rows):
        key='index' if negative else 'epoch'
        if type(row.get(key)) is not int or row[key]!=index:raise ValueError('Duplicate or reordered prediction index')
        profiles=[row.get('profile')] if negative else list(row.get('stars',{}).values())
        if not negative and set(row.get('stars',{}))!=set(LABELS):raise ValueError('Exactly five predicted labels required')
        for profile in profiles:
            if not isinstance(profile,dict) or type(profile.get('accepted')) is not bool:raise ValueError('Explicit profile state required')
            if profile['accepted']:
                centre=profile.get('centre_native_pixels')
                if not isinstance(centre,list) or len(centre)!=2 or any(type(v) not in (int,float) or not math.isfinite(v) for v in centre):raise ValueError('Finite accepted centre required')
    if not negative:
        registrations=prediction.get('registrations')
        if not isinstance(registrations,list) or len(registrations)!=8 or any(type(r.get('accepted')) is not bool for r in registrations):raise ValueError('Eight registration states required')


def _answer_ledger(truth):
    if type(truth.get('seed')) is not int or truth['seed']!=SEED:raise ValueError('Answer seed differs')
    scenes=truth.get('scenes')
    if not isinstance(scenes,list) or len(scenes)!=8 or [s.get('scene') for s in scenes]!=list(SCENES):raise ValueError('Exact answer scenes required')
    for scene in scenes:
        epochs=scene.get('epochs')
        if not isinstance(epochs,list) or len(epochs)!=8:raise ValueError('Exact answer epochs required')
        for index,row in enumerate(epochs):
            if type(row.get('epoch')) is not int or row['epoch']!=index or set(row.get('centres',{}))!=set(LABELS) or type(row.get('expected_comparison_blocked')) is not bool:raise ValueError('Exact answer labels/states required')
            for centre in row['centres'].values():
                if not isinstance(centre,list) or len(centre)!=2 or any(type(v) not in (int,float) or not math.isfinite(v) for v in centre):raise ValueError('Finite answer centre required')


def _new(output):
    """FR : Dossier neuf sous local/, sans lien. EN: New local/ folder, no links."""
    path=_safe_local(output)
    if path.exists():raise ValueError('New local/ output required')
    path.mkdir(parents=True,exist_ok=False)
    return path


def _guard(output):
    """FR : Réserve explicite, sans importer une ancienne chaîne scientifique.
    EN: Reserve disk/RAM independently of any production scientific pipeline.
    """
    available=None
    try:
        if os.name=='nt':
            import ctypes
            class MemoryStatus(ctypes.Structure):
                _fields_=[('length',ctypes.c_uint32),('load',ctypes.c_uint32)]+[(name,ctypes.c_uint64) for name in ('total','available','total_page','available_page','total_virtual','available_virtual','extended')]
            state=MemoryStatus();state.length=ctypes.sizeof(state)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(state)):available=int(state.available)
        else:available=os.sysconf('SC_AVPHYS_PAGES')*os.sysconf('SC_PAGE_SIZE')
    except (AttributeError,OSError,ValueError):available=None
    target=Path(output).absolute()
    while not target.exists():target=target.parent
    if shutil.disk_usage(target).free < 3.5*1024**3 or available is None or available<1024**3+128*1024**2:
        raise ValueError('Insufficient known resources for reserved arrays')


def build_specification():
    """FR : Fixer tous les paramètres avant tout pixel ou résultat ajusté.
    EN: Fix every generation parameter before rendering pixels or fitting.
    Draws describe a new constellation, not an old benchmark or observation.
    """
    rng=np.random.default_rng(SEED)
    anchors=np.array([[66.41,80.27],[303.73,68.59],[195.13,303.87],[78.67,265.11],[312.29,241.43]])
    translations=((0,0),(1.7,-2.3),(-2.6,3.7),(3.9,1.4),(-3.2,-2.7),(2.6,4.1),(-4.1,1.9),(4.7,-3.2))
    angles=(0,.29,-.31,.54,-.48,.24,-.62,.43)
    scenes=[]
    for scene_index,scene in enumerate(SCENES):
        entries=[]
        widths=rng.uniform(1.2,2.8,(5,2))
        if scene=='A3':widths=rng.uniform(1.8,2.7,(5,2))
        correlations=rng.uniform(-.4,.4,5)
        for epoch in range(8):
            angle=math.radians(angles[epoch]); rotation=np.array([[math.cos(angle),-math.sin(angle)],[math.sin(angle),math.cos(angle)]])
            positions=(anchors-192)@rotation.T+192+translations[epoch]
            noise=rng.uniform(150,450,4).tolist() if scene!='A1' else [12.]*4
            backgrounds=rng.uniform(5000,33000,4).tolist() if scene!='A1' else [10000.]*4
            slopes=rng.uniform(-.7,.7,2).tolist() if scene!='A1' else [0.,0.]
            stars=[]; guides={}; faults=[]
            for index,label in enumerate(LABELS):
                centre=positions[index].tolist(); sx,sy=widths[index].tolist()
                rho=float(correlations[index]); response=rng.uniform(.75,1.25,4).tolist()
                peak=20000.
                if scene=='A3' and (label=='F1' or label=='C1' and epoch in (0,1,6) or label=='C2' and epoch==1):peak=180000.
                family='moffat' if scene=='S1' and epoch<4 else 'gaussian'
                scales=[.85,1.05,1.15,.95] if scene=='S1' and epoch>=4 else [1.]*4
                if scene=='S4' and label=='F1':centre=[2.2,float(positions[index,1])]
                if scene=='S4' and label=='F2':sx=sy=.45;rho=0.
                limit=.5 if scene=='A1' else 4.
                guide=(np.asarray(centre)+rng.uniform(-limit,limit,2)).tolist()
                if scene=='S4' and label=='C1':guide=(np.asarray(centre)+[5.8,5.8]).tolist()
                companions=[]
                if scene=='S3':
                    companions=[dict(offset=[3.+.5*epoch,2.1],fraction=.2+.1*epoch),dict(offset=[-2.4,1.3],fraction=.15)]
                if scene=='S5' and epoch==1 and label=='C1':guide=None;faults.append('missing_control')
                if scene=='S5' and ((epoch==2 and label=='C2') or (epoch==3 and label=='F2')):
                    companions=[dict(offset=[20.,0.],fraction=1.)]
                    guide=(np.asarray(centre)+[20.,0.]).tolist()
                    faults.append('wrong_control' if label=='C2' else 'wrong_training')
                stars.append(dict(label=label,centre=centre,sigma_x=sx,sigma_y=sy,rho=rho,
                    response=response,peak=peak,family=family,beta=3.2,scales=scales,companions=companions))
                guides[label]=None if guide is None else dict(x=guide[0],y=guide[1])
            entries.append(dict(epoch=epoch,seed=int(rng.integers(1,2**32)),stars=stars,guides=guides,
                backgrounds=backgrounds,noise=noise,slopes=slopes,
                photon_gain=.05 if scene=='S2' and epoch<4 else None,
                correlated_noise=scene=='S2' and epoch>=4,
                nonfinite_label='F3' if scene=='S4' else None,
                expected_comparison_blocked=scene=='S5' and epoch in (1,2,3),faults=faults))
        scenes.append(dict(scene=scene,epochs=entries))
    negatives=[]
    for index in range(64):
        negatives.append(dict(index=index,family=('independent','correlated','hot_pixel','segment')[index//16],
            seed=int(rng.integers(1,2**32)),backgrounds=rng.uniform(5000,33000,4).tolist(),
            noise=rng.uniform(150,450,4).tolist(),guide=dict(x=32.,y=32.),
            defect_offset=rng.integers(-3,4,2).tolist(),segment_length=int(rng.integers(3,8))))
    return dict(stellar_reserved_specification_schema_version='1.0',seed=SEED,profile_id=PROFILE_ID,
        image_shape=[384,384],negative_image_shape=[65,65],labels=list(LABELS),
        training_labels=TRAINING,control_labels=CONTROLS,criteria=CRITERIA,
        integration=dict(orders=[64,128],method='direct_midpoint',richardson='(4*Q128-Q64)/3',
                         convergence_max_per_unit_flux=1e-4,pixel_block=16),
        scenes=scenes,negatives=negatives,reserved_benchmark=True,external_certification=False)


def _density_integral(x,y,star,*,order,scale=1.):
    """FR : Densité directe, sans PRF/CDF/GL, mémoire par blocs de16 pixels.
    EN: Direct density midpoint integration; no production PRF, CDF or GL oracle.
    Unit flux covers the infinite plane, independently of finite image support.
    """
    xx,yy=np.broadcast_arrays(x,y); result=np.empty(xx.size)
    nodes=(np.arange(order)+.5)/order-.5
    sx=star['sigma_x']*scale;sy=star['sigma_y']*scale;rho=star['rho'];one=1-rho*rho
    cx,cy=star['centre'];flatx=xx.ravel();flaty=yy.ravel()
    for start in range(0,xx.size,16):
        stop=min(start+16,xx.size)
        dx=(flatx[start:stop,None]+nodes-cx)/sx
        dy=(flaty[start:stop,None]+nodes-cy)/sy
        q=(dx[:,:,None]**2+dy[:,None,:]**2-2*rho*dx[:,:,None]*dy[:,None,:])/one
        if star['family']=='gaussian':density=np.exp(-q/2)/(2*math.pi*sx*sy*math.sqrt(one))
        else:density=(star['beta']-1)*(1+q)**(-star['beta'])/(math.pi*sx*sy*math.sqrt(one))
        result[start:stop]=density.mean(axis=(1,2))
    return result.reshape(xx.shape)


def _stamp(image,star,diagnostics):
    cx,cy=star['centre'];ix=math.floor(cx+.5);iy=math.floor(cy+.5)
    # FR : Support rendu explicite ; ce n'est pas un découpage choisi après fit.
    # EN: A predeclared49-square signal support; never chosen after fitting.
    xs=np.arange(max(0,ix-24),min(image.shape[1],ix+25))
    ys=np.arange(max(0,iy-24),min(image.shape[0],iy+25))
    x,y=np.meshgrid(xs,ys); parity=(y%2)*2+x%2
    for q in range(4):
        mask=parity==q
        lo=_density_integral(x[mask],y[mask],star,order=64,scale=star['scales'][q])
        hi=_density_integral(x[mask],y[mask],star,order=128,scale=star['scales'][q])
        error=float(np.max(abs(hi-lo)))
        diagnostics.append(error)
        if error>1e-4:raise ValueError('Independent midpoint reference did not converge')
        values=(4*hi-lo)/3
        flux=star['peak']*2*math.pi*star['sigma_x']*star['sigma_y']*math.sqrt(1-star['rho']**2)
        image[y[mask],x[mask]]+=flux*star['response'][q]*values


def _render_frame(entry,shape,diagnostics):
    rng=np.random.default_rng(entry['seed']);y,x=np.indices(shape);q=(y%2)*2+x%2
    image=np.asarray(entry['backgrounds'])[q]+entry['slopes'][0]*(x-192)+entry['slopes'][1]*(y-192)
    for star in entry['stars']:
        _stamp(image,star,diagnostics)
        for companion in star['companions']:
            other=copy.deepcopy(star);other['centre']=(np.asarray(star['centre'])+companion['offset']).tolist()
            other['peak']*=companion['fraction'];other['companions']=[]
            _stamp(image,other,diagnostics)
    if entry['photon_gain']:
        gain=entry['photon_gain'];image=rng.poisson(np.maximum(image,0)*gain)/gain
    image+=rng.normal(size=shape)*np.asarray(entry['noise'])[q]
    if entry['correlated_noise']:
        field=rng.normal(size=shape)
        image+=sum(np.roll(np.roll(field,dy,axis=0),dx,axis=1) for dy in (-1,0,1) for dx in (-1,0,1))/3*300
    image=np.minimum(image,65535.)
    if entry['nonfinite_label']:
        star=next(s for s in entry['stars'] if s['label']==entry['nonfinite_label'])
        cx,cy=map(lambda v:math.floor(v+.5),star['centre']);image[cy-1:cy+2,cx-1:cx+2]=np.nan
    return image


def prepare_reserved(output,*,seal_only=False):
    """FR : Écrire/hacher TOUS les paramètres avant le rendu.
    EN: Write and hash the entire specification before creating any image array.
    Preparing images is permitted before source freeze; predicting is not.
    """
    out=_new(output);spec=build_specification();path=out/'specification.json';_save(path,spec)
    _save(out/'specification-seal.json',dict(path=path.name,sha256=_sha(path),seed=SEED,
        generation_started=False,production_model_imported=False,generator_source_sha256=_sha(Path(__file__)),numpy_version=np.__version__))
    if seal_only:return dict(status='sealed',specification=str(path),sha256=_sha(path))
    return render_reserved(path,out/'rendered')


def render_reserved(specification,output):
    spec_path=_safe_local(specification);spec=_load(spec_path)
    if spec!=build_specification():raise ValueError('Specification differs from sealed protocol')
    seal=_load(spec_path.parent/'specification-seal.json')
    if seal['sha256']!=_sha(spec_path):raise ValueError('Specification seal differs')
    if seal['generator_source_sha256']!=_sha(Path(__file__)):raise ValueError('Generator source changed after seal')
    _guard(output)
    out=_new(output);(out/'arrays').mkdir();scenes=[];answers=[];convergence=[]
    for scene in spec['scenes']:
        frames=[];truth=[]
        for entry in scene['epochs']:
            _guard(out)
            array=_render_frame(entry,tuple(spec['image_shape']),convergence)
            name=f"arrays/{scene['scene']}-{entry['epoch']:02d}.npy";np.save(out/name,array,allow_pickle=False)
            frames.append(dict(epoch=entry['epoch'],path=name,sha256=_sha(out/name),guides=entry['guides']))
            truth.append(dict(epoch=entry['epoch'],centres={s['label']:s['centre'] for s in entry['stars']},
                              expected_comparison_blocked=entry['expected_comparison_blocked']))
        scenes.append(dict(scene=scene['scene'],frames=frames));answers.append(dict(scene=scene['scene'],epochs=truth))
    negatives=[]
    for entry in spec['negatives']:
        rng=np.random.default_rng(entry['seed']);y,x=np.indices(spec['negative_image_shape']);q=(y%2)*2+x%2
        image=np.asarray(entry['backgrounds'])[q]+rng.normal(size=x.shape)*np.asarray(entry['noise'])[q]
        if entry['family']=='correlated':
            field=rng.normal(size=x.shape);image+=sum(np.roll(np.roll(field,dy,0),dx,1) for dy in (-1,0,1) for dx in (-1,0,1))/3*300
        dx,dy=entry['defect_offset'];cx,cy=32+dx,32+dy
        if entry['family']=='hot_pixel':image[cy,cx]+=40000
        if entry['family']=='segment':image[cy,cx:cx+entry['segment_length']]+=20000
        name=f"arrays/negative-{entry['index']:02d}.npy";np.save(out/name,image,allow_pickle=False)
        negatives.append(dict(index=entry['index'],path=name,sha256=_sha(out/name),guide=entry['guide']))
    _save(out/'answers.json',dict(seed=SEED,scenes=answers,negative_truth='No PRF star in any of64 witnesses'))
    manifest=dict(stellar_reserved_manifest_schema_version='1.0',seed=SEED,profile_id=PROFILE_ID,scenes=scenes,negatives=negatives,
        labels=list(LABELS),training_labels=TRAINING,control_labels=CONTROLS,criteria=CRITERIA,
        specification=dict(path=str(spec_path),sha256=_sha(spec_path)),
        answers=dict(path='answers.json',sha256=_sha(out/'answers.json')),
        generation_convergence_max=max(convergence),generation_parameters_sealed_before_pixels=True,
        generation_source_sha256=seal['generator_source_sha256'],generation_numpy_version=seal['numpy_version'])
    manifest['generation_inputs_unchanged']=_sha(spec_path)==seal['sha256']
    manifest['generation_source_unchanged']=_sha(Path(__file__))==seal['generator_source_sha256']
    manifest['generation_complete']=True
    _save(out/'manifest.json',manifest)
    passed=manifest['generation_inputs_unchanged'] and manifest['generation_source_unchanged']
    return dict(status='prepared' if passed else 'partial',manifest=str(out/'manifest.json'),sha256=_sha(out/'manifest.json'),
                generation_convergence_max=max(convergence),exit_code=0 if passed else 2)


def _engine():
    """FR : Import différé, réservé aux prédictions/comparaisons autorisées.
    EN: Import production only in the prediction/comparison phases, not rendering.
    """
    path=ROOT/'examples/measure_guided_stars_wide_start.py'
    spec=importlib.util.spec_from_file_location('_reserved_stellar_engine_wide_start',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def predict(manifest_path,scene_name,output):
    """FR : Ne jamais lire les réponses ou la spécification ici.
    EN: Read only manifest and input arrays; never open specification or answers.
    The coordinator must authorize a frozen source revision before this call.
    """
    path=_safe_local(manifest_path);initial_manifest_sha=_sha(path);initial_benchmark_sha=_sha(Path(__file__))
    manifest=_load(path);base=path.parent;_validate_manifest(manifest,base)
    engine=_engine();maths=engine.maths;profile=copy.deepcopy(engine.source_profile())
    if maths.PARAMETERS.get('profile_id')!=PROFILE_ID or maths.PARAMETERS.get('initial_sigma_pixels')!=3.5:
        raise ValueError('Wide-start source/parameters required before prediction')
    selected=manifest['negatives'] if scene_name=='negatives' else next(s['frames'] for s in manifest['scenes'] if s['scene']==scene_name)
    shape=(65,65) if scene_name=='negatives' else (384,384)
    for row in selected:
        array_path=_array_path(base,row)
        if _sha(array_path)!=row['sha256']:raise ValueError('Changed array before first decode')
        _array_descriptor(array_path,shape)
    _guard(output)
    out=_new(output);results=[];registrations=[];errors=[]
    def fit(image,position):
        try:return maths.fit_star(image,position)
        except (ValueError,OSError,RuntimeError,MemoryError) as exc:
            errors.append(type(exc).__name__+': '+str(exc))
            return dict(accepted=False,status='error',centre_native_pixels=None,refusal_reasons=[str(exc)])
    for row in selected:
        _guard(out)
        array_path=_array_path(base,row);_array_descriptor(array_path,shape)
        image=np.load(array_path,allow_pickle=False)
        if scene_name=='negatives':results.append(dict(index=row['index'],profile=fit(image,row['guide'])))
        else:
            stars={label:fit(image,position) if position is not None else
                dict(accepted=False,status='position_absent',centre_native_pixels=None,refusal_reasons=['no_guide'])
                for label,position in row['guides'].items()}
            results.append(dict(epoch=row['epoch'],stars=stars))
            reference=results[0]['stars']
            registrations.append(maths.fit_stellar_registration(stars,reference,training_labels=TRAINING,
                control_labels=CONTROLS,is_reference=row['epoch']==0))
        image=None
        _save(out/f'progress-{len(results):02d}.json',dict(scene=scene_name,results=results,
            registrations=registrations,errors=errors,complete=False))
    unchanged=all(_sha(base/r['path'])==r['sha256'] for r in selected)
    final_manifest_sha=_sha(path);final_benchmark_sha=_sha(Path(__file__))
    report=dict(stellar_reserved_predictions_schema_version='1.0',scene=scene_name,results=results,
        registrations=registrations,source_profile=profile,parameters=maths.PARAMETERS,
        manifest_sha256=initial_manifest_sha,manifest_final_sha256=final_manifest_sha,
        manifest_unchanged=initial_manifest_sha==final_manifest_sha,
        benchmark_source_sha256=initial_benchmark_sha,benchmark_source_final_sha256=final_benchmark_sha,
        benchmark_source_unchanged=initial_benchmark_sha==final_benchmark_sha,
        errors=errors,predictions_complete=len(results)==len(selected) and not errors,
        all_inputs_unchanged=unchanged and initial_manifest_sha==final_manifest_sha,
        all_sources_unchanged=_exact(profile,engine.source_profile()) and initial_benchmark_sha==final_benchmark_sha)
    stage_passed=report['predictions_complete'] and report['all_inputs_unchanged'] and report['all_sources_unchanged']
    report['exit_code']=0 if stage_passed else 2
    _save(out/'predictions.json',report);_save(out/'predictions-seal.json',dict(sha256=_sha(out/'predictions.json')))
    return dict(status='predicted' if stage_passed else 'partial',scene=scene_name,
        predictions_complete=report['predictions_complete'],all_inputs_unchanged=report['all_inputs_unchanged'],
        all_sources_unchanged=report['all_sources_unchanged'],exit_code=report['exit_code'],
        predictions=str(out/'predictions.json'),sha256=_sha(out/'predictions.json'))


def compare(manifest_path,prediction_paths,output):
    """FR : Sauver/hacher le dossier de prédictions AVANT d'ouvrir les réponses.
    EN: Save/hash all predictions before opening truth, then retain every verdict.
    No re-fit, altered threshold or survivor selection is performed here.
    """
    path=_safe_local(manifest_path);manifest_sha=_sha(path);manifest=_load(path);base=path.parent
    _validate_manifest(manifest,base)
    prediction_paths=[_safe_local(p) for p in prediction_paths]
    predictions=[_load(p) for p in prediction_paths]
    for prediction in predictions:_prediction_ledger(prediction)
    if sorted(p['scene'] for p in predictions)!=sorted([*SCENES,'negatives']):raise ValueError('All nine prediction batches required exactly once')
    if any(p['manifest_sha256']!=_sha(path) for p in predictions):raise ValueError('Prediction manifest differs')
    if any(_load(Path(p).parent/'predictions-seal.json')['sha256']!=_sha(p) for p in prediction_paths):raise ValueError('Prediction hash differs')
    out=_new(output);_save(out/'predictions.json',predictions)
    aggregate_hash=_sha(out/'predictions.json');_save(out/'predictions-seal.json',dict(sha256=aggregate_hash,answers_opened=False))
    # FR : Premier décodage des réponses, après le sceau ci-dessus.
    # EN: First truth decoding occurs only after the prediction seal above.
    truth=_load(base/manifest['answers']['path'])
    _answer_ledger(truth)
    if _sha(base/manifest['answers']['path'])!=manifest['answers']['sha256']:raise ValueError('Answers hash differs')
    expected={s['scene']:s for s in truth['scenes']};by_scene={p['scene']:p for p in predictions}
    errors=[];recovered=0;case_verdicts=[];registration_passes=0;bad_blocked=True
    for scene in SCENES:
        p=by_scene[scene];rows=[]
        for result,answer in zip(p['results'],expected[scene]['epochs']):
            for label in LABELS:
                fit=result['stars'][label];accepted=fit.get('accepted') is True
                error=None
                if accepted:
                    delta=np.asarray(fit['centre_native_pixels'])-answer['centres'][label]
                    error=float(np.linalg.norm(delta))
                    if scene in ('A1','A2','A3'):errors.append(delta.tolist())
                good=accepted and error<=.5
                if scene in ('A1','A2','A3'):recovered+=int(good)
                rows.append(dict(epoch=result['epoch'],label=label,accepted=accepted,centre_error_pixels=error,recovered=good))
            reg=p['registrations'][result['epoch']]
            if scene in ('A1','A2','A3') and result['epoch']>0:registration_passes+=int(reg.get('accepted') is True and reg.get('independent_control_test_performed') is True and reg.get('reference_identity_by_definition') is False)
            if answer['expected_comparison_blocked'] and reg.get('accepted') is True:bad_blocked=False
        case_verdicts.append(dict(scene=scene,stars=rows,registrations=p['registrations']))
    negative_accepted=sum(r['profile'].get('accepted') is True for r in by_scene['negatives']['results'])
    bias=float(np.linalg.norm(np.median(np.asarray(errors),axis=0))) if errors else None
    reference_blocked=any(p.get('accepted') is not True for p in by_scene['S4']['results'][0]['stars'].values()) and all(reg.get('accepted') is False for reg in by_scene['S4']['registrations'])
    complete=all(p['predictions_complete'] is True for p in predictions) and all(len(by_scene[s]['results'])==8 for s in SCENES) and len(by_scene['negatives']['results'])==64
    same_profiles=all(_exact(p['source_profile'],predictions[0]['source_profile']) and _exact(p['parameters'],predictions[0]['parameters']) for p in predictions)
    engine=_engine();unchanged=same_profiles and _exact(predictions[0]['parameters'],engine.maths.PARAMETERS) and _exact(predictions[0]['source_profile'],engine.source_profile()) and all(p['all_sources_unchanged'] is True and p['benchmark_source_unchanged'] is True and p['benchmark_source_sha256']==_sha(Path(__file__)) for p in predictions)
    inputs=all(p['all_inputs_unchanged'] is True for p in predictions) and all(_sha(base/r['path'])==r['sha256'] for s in manifest['scenes'] for r in s['frames']) and all(_sha(base/r['path'])==r['sha256'] for r in manifest['negatives']) and _sha(manifest['specification']['path'])==manifest['specification']['sha256'] and manifest.get('generation_inputs_unchanged') is True and manifest.get('generation_source_unchanged') is True and manifest.get('generation_complete') is True
    criteria_results=dict(nominal_recovered=recovered,nominal_error_passed=recovered==120,
        nominal_median_bias_norm_pixels=bias,nominal_bias_passed=bias is not None and bias<=.15,
        negative_accepted=negative_accepted,negative_passed=negative_accepted==0,
        nominal_nonreference_registrations=registration_passes,nominal_registrations_passed=registration_passes==21,
        bad_comparisons_blocked=bad_blocked,reference_refusal_blocks_all=reference_blocked)
    passed=complete and unchanged and inputs and all(criteria_results[k] for k in
        ('nominal_error_passed','nominal_bias_passed','negative_passed','nominal_registrations_passed','bad_comparisons_blocked','reference_refusal_blocks_all'))
    receipt=dict(guided_stellar_qualification_receipt_schema_version='1.0',record_kind='internal_reserved_stellar_qualification',input_kind='synthetic',
        qualification_passed=bool(passed),predictions_complete=complete,all_inputs_unchanged=inputs,all_sources_unchanged=unchanged,
        source_profile=predictions[0]['source_profile'],parameters=predictions[0]['parameters'],criteria=CRITERIA,criteria_results=criteria_results,
        predictions=dict(path=str(out/'predictions.json'),sha256=aggregate_hash),manifest=dict(path=str(path),sha256=_sha(path)),
        specification=manifest['specification'],answers=dict(path=str(base/manifest['answers']['path']),sha256=manifest['answers']['sha256']),
        reserved_benchmark=True,external_certification=False)
    _save(out/'verdicts.json',case_verdicts)
    final_inputs=inputs and _sha(out/'predictions.json')==aggregate_hash and _sha(path)==manifest_sha and _sha(base/manifest['answers']['path'])==manifest['answers']['sha256'] and _sha(manifest['specification']['path'])==manifest['specification']['sha256'] and all(_sha(base/r['path'])==r['sha256'] for s in manifest['scenes'] for r in s['frames']) and all(_sha(base/r['path'])==r['sha256'] for r in manifest['negatives'])
    final_sources=unchanged and _exact(predictions[0]['source_profile'],engine.source_profile()) and all(p['benchmark_source_sha256']==_sha(Path(__file__)) for p in predictions)
    receipt.update(all_inputs_unchanged=bool(final_inputs),all_sources_unchanged=bool(final_sources),
        qualification_passed=bool(passed and final_inputs and final_sources))
    _save(out/'qualification-receipt.json',receipt)
    return receipt


def main(argv=None):
    parser=argparse.ArgumentParser(description='Sceller/prédire/comparer le banc stellaire. / Seal/predict/compare stellar benchmark.')
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--prepare-reserved',action='store_true');mode.add_argument('--render-reserved')
    mode.add_argument('--predict');mode.add_argument('--compare')
    parser.add_argument('--output',required=True);parser.add_argument('--seal-only',action='store_true')
    parser.add_argument('--scene',choices=[*SCENES,'negatives']);parser.add_argument('--predictions',nargs='+')
    args=parser.parse_args(argv)
    try:
        if args.prepare_reserved:result=prepare_reserved(args.output,seal_only=args.seal_only)
        elif args.render_reserved:result=render_reserved(args.render_reserved,args.output)
        elif args.predict:
            if not args.scene:raise ValueError('--scene required')
            result=predict(args.predict,args.scene,args.output)
        else:
            if not args.predictions:raise ValueError('--predictions required')
            result=compare(args.compare,args.predictions,args.output)
        print(json.dumps(result,ensure_ascii=False,allow_nan=False))
        return result['exit_code'] if 'exit_code' in result else (0 if result.get('qualification_passed',True) else 2)
    except (ValueError,OSError,RuntimeError,KeyError,StopIteration) as exc:
        print(str(exc),file=sys.stderr);return 1


if __name__=='__main__':raise SystemExit(main())
