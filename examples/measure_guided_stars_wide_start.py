# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Huit poses locales, cinq guides préalables, sans mesure de comète.
EN: Measure five predeclared stellar guides across eight local copies. Reuse
frozen evidence/guards, retain refusals, and separate completion from acceptance.
No original source path, network catalogue or answer file selects a coordinate.
FR : Profil distinct au depart sigma 3,5 ; criteres et calculs S2D-3 conserves.
EN: Separate sigma-3.5 start profile; preserve all S2D-3 criteria and calculations.
"""
import argparse
import copy
import csv
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]


def _load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


S2C_PATH=ROOT/'examples/diagnose_guided_stars.py'
S2C_SHA256='03babdeefb08e0e2ca7d6c156eb6643dc34abe48cabf2075c107772b628904f0'
if hashlib.sha256(S2C_PATH.read_bytes()).hexdigest()!=S2C_SHA256:
    raise ValueError('Diagnostic historique différent. / Frozen diagnostic differs.')
S2C=_load('_gar_wide_start_frozen_diagnostic',S2C_PATH)
S2B=S2C.S2B;S1=S2C.S1
maths=_load('_gar_guided_stellar_wide_start_math',ROOT/'examples/guided_stellar_prf_wide_start.py')
PARAMETERS=maths.PARAMETERS
PARENT_PROFILE_SOURCES = {
    'examples/guided_stellar_prf.py': '6da11f340a75e46743caf16e65ef4d78b829df25b1ef9501b11cd7b56d83e3c7',
    'examples/measure_guided_stars.py': '7362b78ae0ad775d32825f943a5f2c2598b39f1798bfecc33854f1a7c780bc25',
    'examples/validate_stellar_prf.py': '53323798f9d4f5cb9722840f29690282b396768006c6f6814ebfa88a4d531df5',
    'tests/test_guided_stellar_prf.py': '4b072d262dc800e10fdad8e38e0b1ca0be9f21887db7484a07803f383e24c1bd',
    'tests/test_guided_stellar_measurement.py': '6e533d1156421e25fb99dabce7f4c20f95e705a5021297b0e262af20b21e6408',
}
_read_image=S2B._read_image
resource_snapshot=S1.resource_snapshot
_resource_check=S1._resource_check
WORKING_ARRAY_BYTES=32*1024**2
QUALIFICATION_CRITERIA=dict(nominal_expected=120,nominal_centre_error_max_pixels=.5,
    nominal_median_bias_norm_max_pixels=.15,negative_expected=64,negative_accepted_max=0,
    nominal_nonreference_registrations_expected=21,bad_comparisons_must_block=True,
    reference_refusal_must_block_all=True)


def source_profile():
    """FR : Sources exactes de l'export, sans Git ni processus enfant.
    EN: Record exact source bytes and libraries; exports require no .git or child
    process. Historical proof versions stay provenance, not an equality gate.
    """
    profile=S2C._source_profile()
    profile['profile_id']=maths.PROFILE_ID
    for name,expected in PARENT_PROFILE_SOURCES.items():
        if S1._digest(ROOT/name)!=expected:
            raise ValueError('Source parente modifiee. / Frozen parent source changed: '+name)
    profile['parent_profile']=dict(name='S2D-3',sources=dict(PARENT_PROFILE_SOURCES))
    for name,module in [('examples/guided_stellar_prf_wide_start.py',maths),
                        ('examples/pixel_integrated_prf.py',maths.prf)]:
        path=Path(module.__file__).resolve()
        if path!=(ROOT/name).resolve():raise ValueError('Foreign imported source')
        profile['sources'][name]=S1._digest(path)
    profile['sources']['examples/measure_guided_stars_wide_start.py']=S1._digest(Path(__file__))
    profile['sources']['installed:photutils.psf.GaussianPRF']=S1._digest(Path(inspect.getsourcefile(maths.prf.GaussianPRF)))
    return profile


def _exact(a,b):
    """FR : Un booléen ne remplace jamais zéro/un dans une preuve.
    EN: Require recursive JSON type equality, including boolean/integer distinction.
    """
    if type(a) is not type(b):return False
    if isinstance(a,dict):return set(a)==set(b) and all(_exact(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(_exact(x,y) for x,y in zip(a,b))
    return a==b


def _validate_plan(plan):
    fields={'guided_stellar_measurement_plan_schema_version','input_kind','diagnostic','diagnostic_plan',
            'training_labels','control_labels','qualification_receipt'}
    if (not isinstance(plan,dict) or set(plan)!=fields or
        plan.get('guided_stellar_measurement_plan_schema_version')!='1.0' or
        plan.get('input_kind') not in ('synthetic','private_local_copy')):
        raise ValueError('Plan stellaire strict1.0 requis. / Strict stellar plan1.0 required.')
    train,control=plan['training_labels'],plan['control_labels']
    if (not isinstance(train,list) or not isinstance(control,list) or len(train)!=3 or len(control)!=2
        or any(not isinstance(s,str) or not s.strip() for s in train+control) or len(set(train+control))!=5):
        raise ValueError('Trois F et deux C distincts requis. / Three distinct F and two C required.')
    if plan['input_kind']=='private_local_copy' and (train!=['U3','F2','C2'] or control!=['U1','C1']):
        raise ValueError('Rôles privés différents du sceau. / Private roles differ from the seal.')
    return train+control


def _receipt(pin,base,profile):
    """FR : Vérifier le reçu courant et hacher ses preuves, sans lire les réponses.
    EN: Check current reserved qualification and hash its evidence. Answer bytes
    are only hashed after qualification; they never provide stellar coordinates.
    """
    receipt,path,sha=S2B._pin(pin,base)
    fields={'guided_stellar_qualification_receipt_schema_version','record_kind','input_kind',
        'qualification_passed','predictions_complete','all_inputs_unchanged','all_sources_unchanged',
        'source_profile','parameters','criteria','criteria_results','predictions','manifest',
        'specification','answers','reserved_benchmark','external_certification'}
    if (not isinstance(receipt,dict) or set(receipt)!=fields or
        receipt.get('guided_stellar_qualification_receipt_schema_version')!='1.0' or
        receipt.get('record_kind')!='internal_reserved_stellar_qualification' or receipt.get('input_kind')!='synthetic'
        or any(receipt.get(k) is not True for k in ('qualification_passed','predictions_complete',
             'all_inputs_unchanged','all_sources_unchanged','reserved_benchmark'))
        or receipt.get('external_certification') is not False
        or not _exact(receipt.get('source_profile'),profile)
        or not _exact(receipt.get('parameters'),PARAMETERS)
        or not _exact(receipt.get('criteria'),QUALIFICATION_CRITERIA)):
        raise ValueError('Reçu réservé courant refusé. / Current reserved qualification receipt refused.')
    results=receipt['criteria_results']
    bool_keys=('nominal_error_passed','nominal_bias_passed','negative_passed','nominal_registrations_passed',
               'bad_comparisons_blocked','reference_refusal_blocks_all')
    if (not isinstance(results,dict) or any(results.get(k) is not True for k in bool_keys)
        or type(results.get('nominal_recovered')) is not int or results['nominal_recovered']!=120
        or type(results.get('negative_accepted')) is not int or results['negative_accepted']!=0
        or type(results.get('nominal_nonreference_registrations')) is not int or results['nominal_nonreference_registrations']!=21
        or type(results.get('nominal_median_bias_norm_pixels')) not in (int,float)
        or not 0<=results['nominal_median_bias_norm_pixels']<=.15):
        raise ValueError('Critères du reçu refusés. / Receipt criteria results refused.')
    watched=[(path,sha,'qualification_receipt')]
    for key in ('predictions','manifest','specification','answers'):
        item=receipt[key]
        if not isinstance(item,dict) or set(item)!={'path','sha256'} or not isinstance(item['sha256'],str) or not S1.SHA256.fullmatch(item['sha256']):
            raise ValueError('Empreinte de qualification invalide. / Invalid qualification evidence pin.')
        candidate=S1._safe(item['path'],base,regular=True)
        if S1._digest(candidate)!=item['sha256']:raise ValueError('Qualification evidence hash mismatch: '+key)
        watched.append((candidate,item['sha256'],'qualification_'+key))
    return receipt,watched


def _evidence(plan,base,profile):
    """FR : Relier les quarante guides exacts avant la première lecture de pixels.
    EN: Rebind diagnostic, plan, preparation and S1/S2A before decoding. Earlier
    environment versions are retained but never compared with current versions.
    """
    labels=_validate_plan(plan)
    diagnostic,diagnostic_path,diagnostic_sha=S2B._pin(plan['diagnostic'],base)
    descriptive,plan_path,plan_sha=S2B._pin(plan['diagnostic_plan'],base)
    _,choices=S2C._validate_plan(descriptive)
    if descriptive['input_kind']!=plan['input_kind']:raise ValueError('Diagnostic input kind differs')
    if (not isinstance(diagnostic,dict)
        or diagnostic.get('guided_star_diagnostic_schema_version')!='1.0'
        or not _exact(diagnostic.get('labels'),descriptive['labels'])
        or diagnostic.get('record_kind')!='guided_star_cutout_diagnostic' or diagnostic.get('input_kind')!=plan['input_kind']
        or diagnostic.get('diagnostic_complete') is not True or diagnostic.get('status')!='complete'
        or any(diagnostic.get(k) is not True for k in ('all_inputs_unchanged','all_sources_unchanged'))
        or diagnostic.get('all_generated_products_invalidated') is not False
        or diagnostic.get('plan_sha256')!=plan_sha
        or not _exact(diagnostic.get('parameters'),S2C.PARAMETERS)
        or not _exact(diagnostic.get('preparation'),descriptive['preparation'])
        or not isinstance(diagnostic.get('source_profile'),dict)
        or diagnostic['source_profile'].get('sources')!=S2C._source_profile()['sources']):
        raise ValueError('Diagnostic antérieur incomplet ou différent. / Prior diagnostic incomplete or different.')
    prepared,frames,watched=S2C._evidence(descriptive,base)
    if not isinstance(diagnostic.get('frames'),list) or len(diagnostic['frames'])!=8:
        raise ValueError('Huit diagnostics requis. / Eight frame diagnostics required.')
    guides=[]
    for epoch,((frame,_),expected,record) in enumerate(zip(frames,choices,diagnostic['frames'])):
        if (not isinstance(record,dict) or type(record.get('epoch')) is not int or record['epoch']!=epoch
            or type(record.get('record_id')) is not int or record['record_id']!=frame['record_id']
            or record.get('local_copy')!=frame['local_copy'] or record.get('expected_sha256')!=frame['sha256']
            or record.get('pixels_decoded') is not True or not isinstance(record.get('choices'),list)
            or len(record['choices'])!=len(expected)):
            raise ValueError('Diagnostic d’époque différent. / Frame diagnostic differs: '+str(epoch))
        by_label={}
        for before,after in zip(expected,record['choices']):
            if not isinstance(after,dict) or any(not _exact(before[k],after.get(k)) for k in ('label','position','reason')):
                raise ValueError('Guide changé depuis le diagnostic. / Guide changed after diagnostic.')
            by_label[before['label']]=before['position']
        if any(name not in by_label or by_label[name] is None for name in labels):
            raise ValueError('Guide requis absent à époque / Required guide absent at epoch '+str(epoch))
        guides.append({name:copy.deepcopy(by_label[name]) for name in labels})
    watched=[(diagnostic_path,diagnostic_sha,'diagnostic'),(plan_path,plan_sha,'diagnostic_plan'),*watched]
    receipt=None
    if plan['qualification_receipt'] is not None:
        receipt,extra=_receipt(plan['qualification_receipt'],base,profile);watched+=extra
    elif plan['input_kind']=='private_local_copy':
        raise ValueError('Reçu réservé requis avant pixels réels. / Reserved qualification required before real pixels.')
    return prepared,frames,guides,watched,receipt


def _csv(path,rows,fields):
    with path.open('x',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows)


def _frame_figure(path,image,stars):
    """FR : Pixels bruts agrandis et symboles distincts ; jamais mesure du rendu.
    EN: Nearest-neighbour raw pixels with guide crosses and conditional circles.
    """
    canvas=Image.new('RGB',(1000,260),'#20242b');draw=ImageDraw.Draw(canvas)
    draw.text((8,5),'Fictif ou prive selon le bilan / synthetic or private as declared in report',fill='white')
    for index,(label,star) in enumerate(stars.items()):
        guide=np.array([star['guide']['x'],star['guide']['y']]);data,*_=maths._cutout(image,guide)
        finite=np.isfinite(data);pixels=np.zeros((49,49),dtype=np.uint8)
        if finite.any():
            low,high=np.quantile(data[finite],[.01,.99]);high=max(high,low+1.)
            pixels[finite]=np.clip((data[finite]-low)/(high-low)*255,0,255).astype(np.uint8)
        tile=Image.fromarray(pixels).convert('RGB').resize((196,196),Image.Resampling.NEAREST)
        left=index*200;canvas.paste(tile,(left,35))
        draw.text((left+4,20),label+' '+star['status'],fill='white')
        origin=np.floor(guide+.5)-24;g=(guide-origin)*4+np.array([left,35])
        draw.line((g[0]-5,g[1],g[0]+5,g[1]),fill='#ffcc33',width=2)
        draw.line((g[0],g[1]-5,g[0],g[1]+5),fill='#ffcc33',width=2)
        if star.get('centre_native_pixels') is not None:
            c=(np.asarray(star['centre_native_pixels'])-origin)*4+np.array([left,35])
            if star['accepted']:draw.ellipse((c[0]-7,c[1]-7,c[0]+7,c[1]+7),outline='#33ddbb',width=2)
            else:
                draw.line((c[0]-6,c[1]-6,c[0]+6,c[1]+6),fill='#ff6699',width=2)
                draw.line((c[0]-6,c[1]+6,c[0]+6,c[1]-6),fill='#ff6699',width=2)
    draw.text((8,240),'Croix jaune : guide. Cercle : admis. Croix rose : refuse. / Guide cross; accepted circle; refused cross.',fill='white')
    canvas.save(path)


def _registration_figure(path,frames):
    canvas=Image.new('RGB',(900,330),'white');draw=ImageDraw.Draw(canvas)
    draw.text((20,12),'Recalage stellaire conditionnel / Conditional stellar registration',fill='black')
    draw.text((20,32),'E0 : identite par definition, pas un controle independant / identity, not independent control',fill='black')
    for frame in frames:
        x=65+frame['epoch']*105;r=frame['registration']
        draw.text((x-15,280),'E'+str(frame['epoch']),fill='black')
        for index,c in enumerate(r.get('controls',[])):
            y=255-min(c['residual_pixels'],4.)*45;dx=(index-.5)*12
            if frame['epoch']==0:draw.rectangle((x+dx-4,y-4,x+dx+4,y+4),outline='black',width=2)
            elif r['accepted']:draw.ellipse((x+dx-4,y-4,x+dx+4,y+4),fill='#006b59')
            else:
                draw.line((x+dx-4,y-4,x+dx+4,y+4),fill='#b00020',width=2)
                draw.line((x+dx-4,y+4,x+dx+4,y-4),fill='#b00020',width=2)
        if not r.get('controls'):draw.text((x-12,245),'N/A',fill='black')
    y=255-1.5*45;draw.line((30,y,860,y),fill='#9c4200',width=2)
    draw.text((35,y-16),'1.5 pixel : limite / limit',fill='#9c4200')
    draw.text((20,305),'Cercles admis, croix refuses, carre E0. Valeurs au-dela de4 pixels plafonnees ici ; voir JSON.',fill='black')
    canvas.save(path)


def measure_session(plan,output,*,base=None):
    """FR : Précontrôler huit copies, une lecture chacune, puis intégrité finale.
    EN: Preflight all eight inputs before decoding. Save per-frame progress; only
    final integrity authorizes interpretation. Code0 means complete, not accepted.
    """
    base=Path.cwd() if base is None else Path(base)
    plan_path=S1._safe(plan,base,regular=True);output=S1._safe(output,base)
    if output.exists():raise ValueError('Sortie existante. / Output exists.')
    document,plan_sha=S2B._read_json(plan_path);labels=_validate_plan(document)
    maths.prf.check_version();initial=copy.deepcopy(source_profile());initial_sources=dict(initial['sources'])
    prepared,frames,guides,watched,receipt=_evidence(document,base,initial)
    descriptors=S2B._preflight(frames,document['input_kind'],base)
    for positions,descriptor in zip(guides,descriptors):
        for position in positions.values():S2C._position(position,descriptor['dimensions'])
    estimate=max(S2B.estimate_loading(d['dimensions']) for d in descriptors)+WORKING_ARRAY_BYTES
    _resource_check(resource_snapshot(base),estimate)
    watched=[(plan_path,plan_sha,'measurement_plan'),*watched,
             *[(path,row['sha256'],'frame_'+str(row['epoch'])) for row,path in frames]]
    output.mkdir(parents=True,exist_ok=False)
    report=dict(guided_stellar_measurement_schema_version='1.0',record_kind='conditional_guided_stellar_measurement_wide_start',profile_id=maths.PROFILE_ID,
        input_kind=document['input_kind'],parameters=PARAMETERS,source_profile=initial,
        previous_source_profiles=dict(preparation=prepared['source_profile']),plan_sha256=plan_sha,
        diagnostic=document['diagnostic'],diagnostic_plan=document['diagnostic_plan'],
        qualification_receipt=document['qualification_receipt'],qualification_admitted=receipt is not None,
        training_labels=document['training_labels'],control_labels=document['control_labels'],reference_epoch=0,
        estimated_array_bytes=estimate,working_array_allowance_bytes=WORKING_ARRAY_BYTES,frames=[],errors=[],products=[],
        execution_complete=False,all_inputs_unchanged=False,all_sources_unchanged=False,
        all_generated_products_invalidated=False,accepted_star_count=0,accepted_nonreference_registration_count=0,
        reference_identity_accepted=False,comet_fit_run=False,motion_validated=False,
        measured_comet_centroid_available=False,identities_confirmed=False,astrometry_qualified=False,
        clock_qualified=False,source_paths_accessed=False,scientific_submission_certified=False)
    for (row,path),descriptor,positions in zip(frames,descriptors,guides):
        frame=dict(epoch=row['epoch'],record_id=row['record_id'],local_copy=row['local_copy'],
            expected_sha256=row['sha256'],pixels_decoded=False,processing_complete=False,stars={},error=None)
        image=None
        try:
            _resource_check(resource_snapshot(base),estimate)
            if S1._digest(S1._safe(path,base,regular=True))!=row['sha256']:
                raise ValueError('Copie changée après prélecture. / Copy changed after preflight.')
            image,current=_read_image(path);frame['pixels_decoded']=True
            if current!=descriptor:raise ValueError('Header changed after preflight')
            for label in labels:frame['stars'][label]=maths.fit_star(image,positions[label])
            frame['processing_complete']=True
            try:
                name=f'frame-{row["epoch"]:02d}.png';_frame_figure(output/name,image,frame['stars']);report['products'].append(name)
            except (ValueError,OSError,MemoryError) as exc:report['errors'].append('frame_media_error: '+str(exc))
            image=None
            _resource_check(resource_snapshot(base),estimate)
        except (ValueError,OSError,RuntimeError,MemoryError,FloatingPointError) as exc:
            frame['error']=f'{type(exc).__name__}: {exc}';report['errors'].append('frame_error: '+str(row['epoch']))
        finally:
            # FR : Libérer aussi après une erreur avant la pose suivante.
            # EN: Release the native plane on every path before the next frame.
            image=None
        for label in labels:
            if label not in frame['stars']:frame['stars'][label]=dict(status='unavailable',accepted=False,
                guide=positions[label],centre_native_pixels=None,refusal_reasons=['frame_processing_error'],cases=[])
        report['frames'].append(frame)
        try:
            S2B._save(output/f'progress-{row["epoch"]:02d}.json',dict(record_kind='unverified_stellar_progress',
                input_kind=document['input_kind'],epoch=row['epoch'],frames=report['frames'],
                final_integrity_check_performed=False,interpretation_authorized=False))
        except (ValueError,OSError,MemoryError) as exc:report['errors'].append('progress_write_error: '+str(exc))
        print('Pose / Frame '+str(row['epoch']+1)+'/8 : '+('processed' if frame['processing_complete'] else 'partial'),flush=True)
    reference=report['frames'][0]['stars']
    for frame in report['frames']:
        frame['registration']=maths.fit_stellar_registration(frame['stars'],reference,
            training_labels=document['training_labels'],control_labels=document['control_labels'],is_reference=frame['epoch']==0)
    stars=[dict(epoch=f['epoch'],label=label,accepted=s['accepted'],status=s['status'],
        centre_x=None if s.get('centre_native_pixels') is None else s['centre_native_pixels'][0],
        centre_y=None if s.get('centre_native_pixels') is None else s['centre_native_pixels'][1],
        centre_max_standard_error_pixels=s.get('centre_max_standard_error_pixels'),
        refusal_reasons=';'.join(s['refusal_reasons'])) for f in report['frames'] for label,s in f['stars'].items()]
    registrations=[dict(epoch=f['epoch'],accepted=f['registration']['accepted'],
        reference_identity_by_definition=f['epoch']==0,training_rms_pixels=f['registration']['training_rms_pixels'],
        refusal_reasons=';'.join(f['registration']['refusal_reasons'])) for f in report['frames']]
    for name,rows,fields in [('stars.csv',stars,['epoch','label','accepted','status','centre_x','centre_y',
        'centre_max_standard_error_pixels','refusal_reasons']),('registrations.csv',registrations,
        ['epoch','accepted','reference_identity_by_definition','training_rms_pixels','refusal_reasons'])]:
        try:_csv(output/name,rows,fields);report['products'].append(name)
        except (ValueError,OSError,MemoryError) as exc:report['errors'].append('csv_write_error: '+str(exc))
    try:_registration_figure(output/'registration.png',report['frames']);report['products'].append('registration.png')
    except (ValueError,OSError,MemoryError) as exc:report['errors'].append('registration_media_error: '+str(exc))
    report['integrity']=S2B._integrity(watched,base)
    report['data_inputs_unchanged']=all(v=='unchanged' for v in report['integrity'].values())
    try:
        final=source_profile()['sources']
        report['source_integrity']={k:'unchanged' if initial_sources.get(k)==final.get(k) else 'changed'
            for k in sorted(set(initial_sources)|set(final))}
    except (ValueError,OSError,RuntimeError,TypeError,KeyError):report['source_integrity']={'source_profile':'unreadable'}
    report['all_sources_unchanged']=all(v=='unchanged' for v in report['source_integrity'].values())
    report['all_inputs_unchanged']=report['data_inputs_unchanged'] and report['all_sources_unchanged']
    report['all_generated_products_invalidated']=not report['all_inputs_unchanged']
    report['product_interpretation_warning']=None
    if not report['all_inputs_unchanged']:
        report['errors'].append('input_or_source_integrity_failed')
        report['product_interpretation_warning']='Tous produits invalides ; ne pas interpreter. / All products invalid; do not interpret.'
        for frame in report['frames']:
            for star in frame['stars'].values():
                star['accepted_before_integrity_check']=star['accepted'];star['accepted']=False
                star['status']='invalidated';star['usable_centre_available']=False
            registration=frame['registration'];registration['accepted_before_integrity_check']=registration['accepted']
            registration.update(accepted=False,status='invalidated',R=None,T=None)
    report['accepted_star_count']=sum(s['accepted'] for f in report['frames'] for s in f['stars'].values())
    report['accepted_nonreference_registration_count']=sum(f['registration']['accepted'] for f in report['frames'][1:])
    report['reference_identity_accepted']=report['frames'][0]['registration']['accepted']
    report['execution_complete']=bool(not report['errors'] and report['all_inputs_unchanged']
        and all(f['processing_complete'] for f in report['frames']))
    report['status']='complete' if report['execution_complete'] else 'partial'
    report['exit_code']=0 if report['execution_complete'] else 2
    S2B._save(output/'measurement.json',report)
    return S1._strict(report)


def make_demo(output,*,base=None):
    """FR : Huit FITS historiques fictifs et tous les guides préalables fournis.
    EN: Reuse historical synthetic inputs/guidance without reading truth. Unlike
    S2C.make_demo, do not deliberately omit the C1 choice at epoch3.
    """
    base=Path.cwd() if base is None else Path(base)
    output=S1._safe(output,base)
    if output.exists():raise ValueError('Demo exists; choose a new folder')
    _resource_check(resource_snapshot(base),S2B.estimate_loading([512,512])+WORKING_ARRAY_BYTES)
    output.mkdir(parents=True,exist_ok=False)
    S2B.make_demo(output/'inputs',base=base)
    S2B.prepare_session(output/'inputs/prepare-plan.json',output/'preparation',base=base)
    prep=output/'preparation/preparation.json'
    guidance,_=S2B._read_json(output/'inputs/demo-guidance.json');S2B._guidance_document(guidance)
    labels=['F1','F2','F3','C1','C2'];epochs=[]
    for epoch,row in enumerate(guidance['frames']):
        choices=[dict(label=label,position=dict(x=xy[0],y=xy[1]),
            reason='Approximate predeclared synthetic guide, not a fitted centre.')
            for label,xy in zip(labels,[*row['training_seeds'],*row['control_seeds']])]
        epochs.append(dict(epoch=epoch,choices=choices))
    diagnostic_plan=dict(guided_star_diagnostic_plan_schema_version='1.0',input_kind='synthetic',
        preparation=dict(path=prep.relative_to(base).as_posix(),sha256=S1._digest(prep)),labels=labels,epochs=epochs)
    diagnostic_plan_path=output/'diagnostic-plan.json';S2B._save(diagnostic_plan_path,diagnostic_plan)
    diagnostic=S2C.diagnose_session(diagnostic_plan_path,output/'diagnostic',base=base)
    if diagnostic['diagnostic_complete'] is not True:raise ValueError('Synthetic diagnostic incomplete')
    diagnostic_path=output/'diagnostic/diagnostic.json'
    plan=dict(guided_stellar_measurement_plan_schema_version='1.0',input_kind='synthetic',
        diagnostic=dict(path=diagnostic_path.relative_to(base).as_posix(),sha256=S1._digest(diagnostic_path)),
        diagnostic_plan=dict(path=diagnostic_plan_path.relative_to(base).as_posix(),sha256=S1._digest(diagnostic_plan_path)),
        training_labels=labels[:3],control_labels=labels[3:],qualification_receipt=None)
    _validate_plan(plan);S2B._save(output/'plan.json',plan)
    return dict(status='complete',input_kind='synthetic',frames=8,guides=40,plan=str(output/'plan.json'),
        truth_read_for_choices=False,stellar_fit_run=False)


def main(argv=None):
    parser=argparse.ArgumentParser(description='Mesurer des etoiles guidees. / Measure guided stars.')
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--make-demo');mode.add_argument('--plan');parser.add_argument('--output')
    args=parser.parse_args(argv)
    try:
        if args.make_demo:
            if args.output:raise ValueError('--make-demo prend sa destination directement. / --make-demo takes its own destination.')
            result=make_demo(args.make_demo);print(json.dumps(result,ensure_ascii=False));return 0
        if not args.output:raise ValueError('--output requis. / --output required.')
        result=measure_session(args.plan,args.output)
        print(json.dumps({k:result[k] for k in ('status','execution_complete','accepted_star_count',
            'accepted_nonreference_registration_count','all_inputs_unchanged','exit_code')},ensure_ascii=False))
        return result['exit_code']
    except (ValueError,OSError,RuntimeError,MemoryError) as exc:
        print('Refus ou erreur globale. / Refusal or global error: '+str(exc),file=sys.stderr);return 1


if __name__=='__main__':raise SystemExit(main())
