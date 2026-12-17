# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Chaîne guidée sur de nouvelles images fictives, sans lecteur FITS.
EN: Guided pipeline on new synthetic images, without qualifying a FITS reader.

Reserved images are generated only by prepare after the published source freeze.
Predict uses fixed guides and unchanged parents, never truth or the renderer.
All profiles, variants, registrations and interruptions remain visible. A complete
comparison may fail targets. No result authorizes real images or moving objects.
"""
import argparse
import copy
from collections import Counter
from functools import lru_cache
import hashlib
import importlib.metadata
import importlib.util
import json
import math
import os
from pathlib import Path
from statistics import median
import stat
import sys
import time
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_BASE = Path(os.environ.get('GAR_BENCHMARK_BASE', str(
    next((p.parent for p in ROOT.parents if p.name == 'local'), ROOT)))).absolute()
GROUP_IDS = ('parity_00','parity_01','parity_10','parity_11')
LABELS = ['F1','F2','F3','C1','C2']
TRAINING, CONTROLS = LABELS[:3], LABELS[3:]
SHAPE = [384,384]
TIME_LIMIT_SECONDS = 600
MAX_GL_DIFFERENCE_ADU = .0001
NAN_DESCRIPTOR = dict(label='F2',group_index=2,inner_radius_pixels=16,outer_radius_pixels=24)
GUIDE_ANCHORS = {'F1':[68.35,72.65],'F2':[316.45,84.25],'F3':[172.85,310.55],
                 'C1':[132.75,173.45],'C2':[324.65,283.15]}
BASE_ANGLES = [0,-.21,.34,-.18,.42,-.37,.26,-.45]
BASE_TRANSLATIONS = [[0,0],[1.1,-1.5],[-1.8,2.2],[2.7,.8],[-2.2,-1.7],[1.9,2.6],[-2.8,1.3],[3.2,-2.4]]
PARENT_PINS = {
 'examples/guided_stellar_prf_by_parity.py':'7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4',
 'examples/validate_stellar_prf_by_parity_open.py':'16c6558a7651cee473ef02dce4dd7c669ca32bf5e977dda22c8b465a815ad3da',
 'examples/register_stellar_parities.py':'dbea9018f7572e6fd32a1ddd03bcabbfa7627a1791571e250c43712baacb4c7d',
 'examples/validate_stellar_parity_registration.py':'fe3c34d9fb6971fe88afb8e6e78a443cd83fb295721b5a05695ebb98c12c56fe',
 'examples/pixel_integrated_prf.py':'10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a',
 'examples/guided_stellar_prf_wide_start.py':'694d795eb646ea90b1ab5a873423e590d2cb5c977fd4ffb5a3413dfdfb2ff1a6',
 'src/gar/registration.py':'23828292730f324a4a06ba5b247187fd21aa1eeb01bd8e4dfda90c46d3d709da'}
CRITERIA = dict(AB_profiles=80,AB_measurement_groups=320,AB_variants=1600,
 maximum_centre_error_pixels=.5,maximum_group_median_bias_norm_pixels=.15,
 AB_nonreference_registrations=56,AB_nonreference_epochs=14,AB_true_probes=280,
 maximum_true_probe_error_pixels=.5,C_other_profiles=39,C_other_measurement_groups=159,
 C_blocked_registrations=8,C_other_registrations=24,total_accepted_profiles=119,
 total_accepted_measurement_groups=479,total_accepted_registrations=88,
 total_unavailable_registrations=8,valid_reference_identities=11)


def _sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024**2), b''):
            h.update(block)
    return h.hexdigest()


def _safe_local(path):
    """FR : Refuser traversée, lien et point de réanalyse avant toute lecture.
    EN: Refuse traversal, links and reparse points before artifact access.
    """
    path = Path(path).absolute()
    if '..' in path.parts:
        raise ValueError('Traversée refusée. / Parent traversal refused.')
    try:
        relative = path.relative_to(BENCHMARK_BASE)
    except ValueError as exc:
        raise ValueError('Hors base locale. / Outside benchmark base.') from exc
    if not relative.parts or relative.parts[0] != 'local':
        raise ValueError('Dossier local/ requis. / local/ directory required.')
    for candidate in (path, *path.parents):
        if candidate.is_symlink() or getattr(candidate, 'is_junction', lambda: False)():
            raise ValueError('Lien refusé. / Link or junction refused.')
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            continue
        if getattr(info, 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 1024):
            raise ValueError('Point de réanalyse refusé. / Reparse point refused.')
    return path


def _save(path, value):
    path = _safe_local(path)
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)


def _load(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Clé répétée. / Duplicate JSON key: ' + key)
            result[key] = value
        return result
    def constant(value):
        raise ValueError('JSON non fini. / Nonfinite JSON: ' + value)
    with _safe_local(path).open(encoding='utf-8') as stream:
        return json.load(stream, object_pairs_hook=pairs, parse_constant=constant)


def _exact(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return set(a) == set(b) and all(_exact(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(_exact(x, y) for x, y in zip(a, b))
    return a == b


def _new(output):
    out = _safe_local(output)
    if out.exists():
        raise ValueError('Sortie déjà présente. / Output already exists.')
    out.mkdir(parents=True, exist_ok=False)
    return out


def _pin(base, pin):
    if not isinstance(pin, dict) or set(pin) != {'path', 'sha256'}:
        raise ValueError('Empreinte invalide. / Invalid evidence pin.')
    relative = Path(pin['path'])
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Chemin relatif requis. / Relative path required.')
    path = _safe_local(base / relative)
    if _sha(path) != pin['sha256']:
        raise ValueError('Artefact modifié. / Changed artifact: ' + relative.as_posix())
    return path


def _profile():
    """FR : Hacher les parents et dépendances, sans importer de calculateur.
    EN: Hash parents and dependency files without importing a numerical module.
    """
    for name,expected in PARENT_PINS.items():
        if _sha(ROOT/name) != expected:
            raise ValueError('Parent figé différent. / Frozen parent differs: '+name)
    sources = {name:_sha(ROOT/name) for name in [*PARENT_PINS,'examples/validate_stellar_parity_pipeline.py']}
    libraries = {}
    for name in ('numpy','scipy','photutils','astropy'):
        distribution = importlib.metadata.distribution(name)
        digest,count = hashlib.sha256(),0
        for entry in sorted(distribution.files or (),key=str):
            if Path(entry).suffix.lower() not in ('.py','.pyd','.so','.dll'):
                continue
            digest.update(str(entry).encode('utf-8')+b'\0')
            digest.update(_sha(distribution.locate_file(entry)).encode('ascii')+b'\n')
            count += 1
        if not count:
            raise ValueError('Dépendance sans code. / Dependency code missing: '+name)
        libraries[name] = dict(version=distribution.version,code_files=count,code_sha256=digest.hexdigest())
    return dict(sources=sources,libraries=libraries,python=sys.version)


def _ids():
    return [f'{scene}-E{epoch}' for scene in 'ABC' for epoch in range(8)]


def build_specification():
    """FR : Recette publiée uniquement ; aucun pixel ni centre n'est calculé.
    EN: Published parameter recipe only; calculate no pixels or star centres.
    """
    return dict(schema='gar-stellar-parity-pipeline-specification-1',shape=list(SHAPE),
        scenes=list('ABC'),epochs=8,labels=list(LABELS),group_ids=list(GROUP_IDS),
        anchors=copy.deepcopy(GUIDE_ANCHORS),
        group_offsets=[[-.45,.25],[.65,-.35],[.15,.55],[-.30,-.65]],
        angles_degrees=list(BASE_ANGLES),translations=copy.deepcopy(BASE_TRANSLATIONS),
        group_angle_degrees=.08,group_translation=[.35,-.25],background_adu=8000,
        flux_per_group_adu=200000,sigmas_A_pixels=[2,2,2,2],sigmas_BC_pixels=[1.6,2.1,2.8,2.3],
        noise_sigma_adu=250,seed=2026121609,quadrature_orders=[32,64],
        maximum_gl_difference_adu=MAX_GL_DIFFERENCE_ADU,nan_mask=dict(NAN_DESCRIPTOR),
        guide_rule='base-motion anchor; floor(value+0.5)',criteria=dict(CRITERIA),
        synthetic_only=True,physical_colour_mapping=False)


def _apply(rotation,translation,point):
    return [sum(rotation[i][j]*point[j] for j in range(2))+translation[i] for i in range(2)]


def _rotation(degrees):
    angle = math.radians(degrees)
    return [[math.cos(angle),-math.sin(angle)],[math.sin(angle),math.cos(angle)]]


def _expected_guides(scene,epoch):
    """FR : Guides publics uniquement, sans centre de groupe ni réponse.
    EN: Public guides only, without true group centres or an answer lookup.
    Development IO fixtures explicitly replace this helper with other guides.
    """
    if scene not in 'ABC' or type(epoch) is not int or epoch not in range(8):
        raise ValueError('Époque de guide invalide. / Invalid guide epoch.')
    rotation = _rotation(BASE_ANGLES[epoch])
    return {label:dict(zip(('x','y'),[math.floor(v+.5) for v in
        _apply(rotation,BASE_TRANSLATIONS[epoch],anchor)])) for label,anchor in GUIDE_ANCHORS.items()}


def _case_blueprints(specification):
    """FR : Développer le réservé seulement dans prepare après gel publié.
    EN: Expand the reserved recipe only inside prepare after published freezing.
    Never call this generator during development or prediction.
    """
    if not _exact(specification,build_specification()):
        raise ValueError('Recette différente. / Specification differs.')
    cases = []
    for scene_index,scene in enumerate('ABC'):
        for epoch in range(8):
            base_rotation = _rotation(specification['angles_degrees'][epoch])
            base_translation = specification['translations'][epoch]
            guides,stars,truth_stars = {},{},{}
            truth_groups = {gid:dict(reference_true={},current_true={}) for gid in GROUP_IDS}
            for label in LABELS:
                anchor = specification['anchors'][label]
                transformed_anchor = _apply(base_rotation,base_translation,anchor)
                guides[label] = dict(zip(('x','y'),[math.floor(v+.5) for v in transformed_anchor]))
                centres = []
                for q,gid in enumerate(GROUP_IDS):
                    reference = [anchor[i]+specification['group_offsets'][q][i] for i in range(2)]
                    rotation = _rotation(specification['angles_degrees'][epoch]+specification['group_angle_degrees']*q*epoch/7)
                    translation = [base_translation[i]+specification['group_translation'][i]*q*epoch/7 for i in range(2)]
                    centre = _apply(rotation,translation,reference)
                    centres.append(centre)
                    truth_groups[gid]['reference_true'][label] = reference
                    truth_groups[gid]['current_true'][label] = centre
                    inverse = [[rotation[j][i] for j in range(2)] for i in range(2)]
                    truth_groups[gid].update(inverse_R=inverse,
                        inverse_T=[-v for v in _apply(inverse,[0.,0.],translation)])
                widths = specification['sigmas_A_pixels' if scene == 'A' else 'sigmas_BC_pixels']
                stars[label] = dict(centres_xy=centres,sigmas_pixels=list(widths))
                truth_stars[label] = dict(centres_xy=copy.deepcopy(centres))
            cases.append(dict(case_id=f'{scene}-E{epoch}',scene=scene,epoch=epoch,shape=list(SHAPE),
                guides=guides,stars=stars,background_adu=specification['background_adu'],
                flux_per_group_adu=specification['flux_per_group_adu'],
                seed=None if scene == 'A' else specification['seed']+100*scene_index+epoch,
                nan_mask=copy.deepcopy(NAN_DESCRIPTOR) if scene == 'C' and epoch == 0 else None,
                truth=dict(stars=truth_stars,groups=truth_groups)))
    return cases


@lru_cache(maxsize=2)
def _quadrature(order):
    import numpy as np
    if order not in (32,64):
        raise ValueError('Ordre GL inconnu. / Unsupported GL order.')
    nodes,weights = np.polynomial.legendre.leggauss(order)
    return nodes*.5,weights*.5


def _integral_axis(coordinates,centre,sigma,order):
    """FR : Intégrale directe d'une densité 1D, indépendante du PRF ajusté.
    EN: Direct 1D density integral, independent of the fitted production PRF.
    Pixel edges lie half a native pixel on each side of its integer centre.
    """
    import numpy as np
    if not math.isfinite(centre) or not math.isfinite(sigma) or sigma <= 0:
        raise ValueError('Gaussienne invalide. / Invalid Gaussian.')
    nodes,weights = _quadrature(order)
    z = (np.asarray(coordinates,dtype=float)[...,None]+nodes-centre)/sigma
    return (np.exp(-.5*z*z)/(math.sqrt(2*math.pi)*sigma))@weights


def _expected_nan_mask(shape,guides,descriptor):
    """FR : Masque d'anneau local ; jamais le disque ni les autres groupes.
    EN: Local annulus mask, never the whole disk or other parity groups.
    This generic helper also supports distinct open unit-test coordinates.
    """
    import numpy as np
    result = np.zeros(shape,dtype=bool)
    if descriptor is None:
        return result
    label,q = descriptor['label'],descriptor['group_index']
    inner,outer = descriptor['inner_radius_pixels'],descriptor['outer_radius_pixels']
    if q not in range(4) or not 0 <= inner <= outer:
        raise ValueError('Masque invalide. / Invalid mask.')
    y,x = np.indices(shape)
    radius2 = (x-guides[label]['x'])**2+(y-guides[label]['y'])**2
    return (radius2 >= inner*inner)&(radius2 <= outer*outer)&(2*(y%2)+x%2 == q)


def render_case(case):
    """FR : Additionner cinq étoiles par intégration GL, avant bruit et masque.
    EN: Sum stars by independent GL integration, then add noise and local mask.
    Do not call this reserved renderer during development tests.
    """
    import numpy as np
    images = []
    for order in (32,64):
        image = np.full(case['shape'],case['background_adu'],dtype=np.float64)
        y,x = np.arange(case['shape'][0]),np.arange(case['shape'][1])
        for star in case['stars'].values():
            for q,(centre,sigma) in enumerate(zip(star['centres_xy'],star['sigmas_pixels'])):
                gx = _integral_axis(x,centre[0],sigma,order)
                gy = _integral_axis(y,centre[1],sigma,order)
                ym,xm = divmod(q,2)
                image[ym::2,xm::2] += case['flux_per_group_adu']*np.outer(gy[ym::2],gx[xm::2])
        images.append(image)
    maximum = float(np.max(np.abs(images[0]-images[1])))
    if not math.isfinite(maximum) or maximum > MAX_GL_DIFFERENCE_ADU:
        raise ValueError('Quadrature non convergée. / Quadrature convergence failed.')
    image = images[1]
    if case['seed'] is not None:
        image = image+np.random.Generator(np.random.PCG64(case['seed'])).normal(0.,250.,image.shape)
    if not np.isfinite(image).all() or np.any(image >= 65000):
        raise ValueError('Pixels fictifs invalides. / Invalid synthetic pixels.')
    image[_expected_nan_mask(image.shape,case['guides'],case['nan_mask'])] = np.nan
    return dict(image=image,max_gl32_gl64_adu=maximum)


def _validate_manifest(manifest,base):
    """FR : Vérifier uniquement entrées, guides et masque, sans vérité ni rendu.
    EN: Check input ledger, guides and mask only; no truth, recipe expansion or render.
    Specification is hashed opaquely during prediction, not opened as answers.
    """
    if (manifest.get('schema') != 'gar-stellar-parity-pipeline-manifest-1' or manifest.get('complete') is not True
            or not _exact(manifest.get('shape'),SHAPE) or not _exact(manifest.get('criteria'),CRITERIA)
            or manifest.get('labels') != LABELS or manifest.get('training_labels') != TRAINING
            or manifest.get('control_labels') != CONTROLS or not isinstance(manifest.get('cases'),list)
            or [r.get('case_id') for r in manifest['cases']] != _ids()):
        raise ValueError('Manifeste incomplet/différent. / Incomplete or different manifest.')
    if any(not isinstance(manifest.get(k),dict) or manifest[k].get('path') != k+'.json' for k in ('specification','truth')):
        raise ValueError('Chemins de preuves différents. / Evidence paths differ.')
    _pin(base,manifest['specification'])
    for row in manifest['cases']:
        expected_keys = {'case_id','scene','epoch','guides','path','sha256','max_gl32_gl64_adu','nan_mask'}
        if (set(row) != expected_keys or row['scene'] != row['case_id'][0]
                or type(row['epoch']) is not int or row['epoch'] != int(row['case_id'][-1])
                or row['path'] != 'arrays/'+row['case_id']+'.npy' or not isinstance(row['guides'],dict)
                or set(row['guides']) != set(LABELS)):
            raise ValueError('Cas incomplet/différent. / Incomplete or different case.')
        for guide in row['guides'].values():
            if (not isinstance(guide,dict) or set(guide) != {'x','y'} or any(type(v) is not int for v in guide.values())
                    or not 24 <= guide['x'] < SHAPE[1]-24 or not 24 <= guide['y'] < SHAPE[0]-24):
                raise ValueError('Guide entier natif invalide. / Invalid integer native guide.')
        if not _exact(row['guides'],_expected_guides(row['scene'],row['epoch'])):
            raise ValueError('Guides différents du plan. / Guides differ from the published plan.')
        expected_mask = NAN_DESCRIPTOR if row['case_id'] == 'C-E0' else None
        if not _exact(row['nan_mask'],expected_mask):
            raise ValueError('Masque non déclaré. / Undeclared mask.')
        maximum = row['max_gl32_gl64_adu']
        if type(maximum) not in (int,float) or not math.isfinite(maximum) or not 0 <= maximum <= MAX_GL_DIFFERENCE_ADU:
            raise ValueError('Contrôle GL invalide. / Invalid GL check.')
        _pin(base,dict(path=row['path'],sha256=row['sha256']))


def _read_array(path,row):
    """FR : Valider l'en-tête avant allocation, puis exactement le masque prévu.
    EN: Check NPY header before allocation, then require the exact declared mask.
    No FITS reader, resampling, missing-pixel replacement or interpolation.
    """
    import numpy as np
    path = _safe_local(path)
    with path.open('rb') as stream:
        version = np.lib.format.read_magic(stream)
        if version == (1,0):shape,fortran,dtype = np.lib.format.read_array_header_1_0(stream)
        elif version == (2,0):shape,fortran,dtype = np.lib.format.read_array_header_2_0(stream)
        else:raise ValueError('Version NPY refusée. / Unsupported NPY version.')
        if shape != tuple(SHAPE) or fortran or dtype != np.dtype('float64') or path.stat().st_size != stream.tell()+math.prod(SHAPE)*8:
            raise ValueError('Tableau NPY invalide. / Invalid NPY array.')
    image = np.load(path,allow_pickle=False)
    mask = _expected_nan_mask(image.shape,row['guides'],row['nan_mask'])
    if not np.array_equal(np.isnan(image),mask) or not np.isfinite(image[~mask]).all() or np.any(image[~mask] >= 65000):
        raise ValueError('Pixels ou masque non conformes. / Pixels or mask differ from contract.')
    return image


def prepare(output):
    """FR : Fabriquer le réservé après publication ; garder tout échec partiel.
    EN: Generate the reserved images after publication; retain partial failures.
    """
    import numpy as np
    before = _profile()
    out = _new(output)
    specification = build_specification()
    _save(out/'specification.json',specification)
    rows,answers = [],[]
    started = time.monotonic()
    try:
        cases = _case_blueprints(specification)
        if [c['case_id'] for c in cases] != _ids():
            raise ValueError('24 cas ordonnés requis. / 24 ordered cases required.')
        (out/'arrays').mkdir()
        for case in cases:
            if time.monotonic()-started > TIME_LIMIT_SECONDS:
                raise RuntimeError('Budget dépassé. / Time budget exceeded.')
            rendered = render_case(case)
            relative = 'arrays/'+case['case_id']+'.npy'
            with _safe_local(out/relative).open('xb') as stream:
                np.save(stream,rendered['image'],allow_pickle=False)
            rows.append(dict(case_id=case['case_id'],scene=case['scene'],epoch=case['epoch'],
                guides=case['guides'],path=relative,sha256=_sha(out/relative),
                max_gl32_gl64_adu=rendered['max_gl32_gl64_adu'],nan_mask=case['nan_mask']))
            answers.append(dict(case_id=case['case_id'],scene=case['scene'],epoch=case['epoch'],**case['truth']))
        _save(out/'truth.json',dict(schema='gar-stellar-parity-pipeline-truth-1',cases=answers))
        if not _exact(before,_profile()):
            raise ValueError('Sources changées pendant génération. / Sources changed during generation.')
        manifest = dict(schema='gar-stellar-parity-pipeline-manifest-1',complete=True,exit_code=0,
            source_profile=before,criteria=dict(CRITERIA),shape=list(SHAPE),labels=list(LABELS),
            training_labels=list(TRAINING),control_labels=list(CONTROLS),cases=rows,
            specification=dict(path='specification.json',sha256=_sha(out/'specification.json')),
            truth=dict(path='truth.json',sha256=_sha(out/'truth.json')),
            fits_reader_qualified=False,real_images_authorized=False)
        _validate_manifest(manifest,out)
        _save(out/'manifest.json',manifest)
        return manifest
    except Exception as exc:
        _save(out/'failure.json',dict(stage='prepare',complete=False,exit_code=2,
            completed_case_ids=[r['case_id'] for r in rows],error=type(exc).__name__+': '+str(exc)))
        raise


def _engines():
    """FR : Charger les seuls parents épinglés, sans aucun générateur historique.
    EN: Load pinned parents only, without importing any historical generator.
    """
    for name,expected in PARENT_PINS.items():
        if _sha(ROOT/name) != expected:
            raise ValueError('Parent différent. / Parent source differs: '+name)
    def load(name,path):
        spec = importlib.util.spec_from_file_location(name,ROOT/path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    return SimpleNamespace(
        stellar=load('_gar_pipeline_stellar','examples/guided_stellar_prf_by_parity.py'),
        registration=load('_gar_pipeline_registration','examples/register_stellar_parities.py'),
        validate_stellar=load('_gar_pipeline_stellar_contract','examples/validate_stellar_prf_by_parity_open.py')._validate_result,
        validate_registration=load('_gar_pipeline_registration_contract','examples/validate_stellar_parity_registration.py')._validate_result)


def _validate_result(result,engines):
    if (not isinstance(result,dict) or not isinstance(result.get('profiles'),dict)
            or set(result['profiles']) != set(LABELS)):
        raise ValueError('Cinq profils requis. / Five profiles required.')
    expected = {gid:{} for gid in GROUP_IDS}
    for label,profile in result['profiles'].items():
        engines.validate_stellar(profile)
        for group in profile['groups']:
            expected[group['group_id']][label] = dict(accepted=group['accepted'],
                centre_native_pixels=group['centre_native_pixels'])
    if not _exact(result.get('adapted'),expected):
        raise ValueError('Adaptation différente des groupes. / Adaptation differs from groups.')
    engines.validate_registration(result['registration'])


def predict(manifest_path,output):
    """FR : Une lecture par image, cinq profils, puis le recalage par groupe.
    EN: Read each image once, measure five profiles, then register its groups.
    No blueprint, renderer, true centre or answer file is used here.
    """
    path = _safe_local(manifest_path)
    manifest_sha,manifest = _sha(path),_load(path)
    _validate_manifest(manifest,path.parent)
    before = _profile()
    if not _exact(before,manifest['source_profile']):
        raise ValueError('Provenance différente. / Source provenance differs.')
    engines = _engines()
    out = _new(output)
    results,errors,references = [],[],{}
    started = time.monotonic()
    try:
        for row in manifest['cases']:
            if time.monotonic()-started > TIME_LIMIT_SECONDS:
                raise RuntimeError('Budget dépassé. / Time budget exceeded.')
            image = _read_array(_pin(path.parent,dict(path=row['path'],sha256=row['sha256'])),row)
            profiles = {}
            for label in LABELS:
                profiles[label] = engines.stellar.fit_star(image,row['guides'][label])
                engines.validate_stellar(profiles[label])
            image = None
            adapted = engines.registration.adapt_profiles(profiles)
            if row['epoch'] == 0:
                references[row['scene']] = copy.deepcopy(adapted)
            registered = engines.registration.register_epoch(adapted,references[row['scene']],
                training_labels=TRAINING,control_labels=CONTROLS,is_reference=row['epoch'] == 0)
            result = dict(case_id=row['case_id'],profiles=profiles,adapted=adapted,registration=registered)
            _validate_result(result,engines)
            results.append(result)
            _save(out/f'progress-{len(results):02d}.json',dict(complete=False,results=results))
    except Exception as exc:
        errors.append(type(exc).__name__+': '+str(exc))
    try:
        after = _profile()
        _validate_manifest(manifest,path.parent)
        inputs_unchanged,sources_unchanged = _sha(path) == manifest_sha,_exact(before,after)
    except Exception as exc:
        after = None
        inputs_unchanged = sources_unchanged = False
        errors.append(type(exc).__name__+': '+str(exc))
    complete = len(results) == 24 and not errors and inputs_unchanged and sources_unchanged
    report = dict(schema='gar-stellar-parity-pipeline-predictions-1',complete=complete,exit_code=0 if complete else 2,
        results=results,errors=errors,manifest_sha256=manifest_sha,source_profile_before=before,source_profile_after=after,
        stellar_parameters=engines.stellar.PARAMETERS,registration_parameters=engines.registration.PARAMETERS,
        inputs_unchanged=inputs_unchanged,sources_unchanged=sources_unchanged,elapsed_seconds=time.monotonic()-started,
        fits_reader_qualified=False,real_images_authorized=False)
    _save(out/'predictions.json',report)
    _save(out/'prediction-seal.json',dict(predictions_sha256=_sha(out/'predictions.json'),
        case_ids=[r['case_id'] for r in results],manifest_sha256=manifest_sha,complete=complete))
    return report


def _validators():
    """FR : Validation de JSON sans importer l'ajusteur numérique dans compare.
    EN: Validate JSON without importing the numerical fitter during comparison.
    """
    functions = {}
    for key,path in [('validate_stellar','examples/validate_stellar_prf_by_parity_open.py'),
                     ('validate_registration','examples/validate_stellar_parity_registration.py')]:
        if _sha(ROOT/path) != PARENT_PINS[path]:
            raise ValueError('Validateur différent. / Validator source differs.')
        spec = importlib.util.spec_from_file_location('_gar_pipeline_'+key,ROOT/path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        functions[key] = module._validate_result
    return SimpleNamespace(**functions)


def _finite_vector(value,size):
    return isinstance(value,list) and len(value) == size and all(type(v) in (int,float) and math.isfinite(v) for v in value)


def _validate_truth(truth):
    if (truth.get('schema') != 'gar-stellar-parity-pipeline-truth-1'
            or not isinstance(truth.get('cases'),list) or [r.get('case_id') for r in truth['cases']] != _ids()):
        raise ValueError('Réponses incomplètes. / Incomplete answers.')
    for row in truth['cases']:
        if (row.get('scene') != row['case_id'][0] or type(row.get('epoch')) is not int
                or row['epoch'] != int(row['case_id'][-1]) or set(row.get('stars',{})) != set(LABELS)
                or set(row.get('groups',{})) != set(GROUP_IDS)):
            raise ValueError('Cas de réponse invalide. / Invalid answer case.')
        for label in LABELS:
            centres = row['stars'][label].get('centres_xy')
            if not isinstance(centres,list) or len(centres) != 4 or not all(_finite_vector(v,2) for v in centres):
                raise ValueError('Centres vrais invalides. / Invalid true centres.')
        for q,gid in enumerate(GROUP_IDS):
            group = row['groups'][gid]
            for side in ('reference_true','current_true'):
                if (not isinstance(group.get(side),dict) or set(group[side]) != set(LABELS)
                        or not all(_finite_vector(v,2) for v in group[side].values())):
                    raise ValueError('Sondes vraies invalides. / Invalid true probes.')
            if not all(_exact(group['current_true'][label],row['stars'][label]['centres_xy'][q]) for label in LABELS):
                raise ValueError('Réponses de centre/sonde incohérentes. / Inconsistent centre/probe truth.')
            if (not isinstance(group.get('inverse_R'),list) or len(group['inverse_R']) != 2
                    or not all(_finite_vector(v,2) for v in group['inverse_R']) or not _finite_vector(group.get('inverse_T'),2)):
                raise ValueError('Inverse vrai invalide. / Invalid true inverse.')


def compare(manifest_path,prediction_path,output):
    """FR : Vérifier mesures et recalages par scène/groupe après scellement.
    EN: Assess measurements and registrations per scene/group after sealing.
    No fitting or rendering; a complete failed target report is retained with 2.
    """
    manifest_path,prediction_path = _safe_local(manifest_path),_safe_local(prediction_path)
    seal_path = _safe_local(prediction_path.parent/'prediction-seal.json')
    manifest_sha,seal_sha = _sha(manifest_path),_sha(seal_path)
    seal = _load(seal_path)
    if (seal.get('complete') is not True or seal.get('case_ids') != _ids()
            or seal.get('predictions_sha256') != _sha(prediction_path) or seal.get('manifest_sha256') != manifest_sha):
        raise ValueError('Sceau incomplet/modifié. / Incomplete or changed prediction seal.')
    prediction = _load(prediction_path)
    if (prediction.get('complete') is not True or prediction.get('exit_code') != 0
            or prediction.get('inputs_unchanged') is not True or prediction.get('sources_unchanged') is not True
            or prediction.get('manifest_sha256') != manifest_sha
            or [r.get('case_id') for r in prediction.get('results',[])] != _ids()):
        raise ValueError('Prédictions incomplètes. / Incomplete predictions.')
    validators = _validators()
    for result in prediction['results']:
        _validate_result(result,validators)
    manifest = _load(manifest_path)
    _validate_manifest(manifest,manifest_path.parent)
    current = _profile()
    if not all(_exact(current,v) for v in (manifest['source_profile'],prediction['source_profile_before'],prediction['source_profile_after'])):
        raise ValueError('Provenance différente avant comparaison. / Source profile differs before comparison.')
    # FR : Le journal entier est vérifié avant les réponses et la recette.
    # EN: Verify the full ledger before opening answers and the parameter recipe.
    if not _exact(_load(_pin(manifest_path.parent,manifest['specification'])),build_specification()):
        raise ValueError('Recette différente. / Specification differs.')
    truth = _load(_pin(manifest_path.parent,manifest['truth']))
    _validate_truth(truth)
    out = _new(output)
    rows,scene_counts,errors_by_stratum = [],{},{}
    registration_states,measurement_states = Counter(),Counter()
    ab_probe_errors = []
    ab_nonreference_groups = ab_nonreference_epochs = reference_identities = 0
    reference_flags_valid = extrapolation_valid = True
    for predicted,answer in zip(prediction['results'],truth['cases']):
        cid,scene,epoch = answer['case_id'],answer['scene'],answer['epoch']
        counts = scene_counts.setdefault(scene,dict(profiles_total=0,profiles_accepted=0,groups_total=0,
            groups_accepted=0,variants_total=0,variants_accepted=0))
        profiles = {}
        for label in LABELS:
            profile = predicted['profiles'][label]
            counts['profiles_total'] += 1
            counts['profiles_accepted'] += int(profile['accepted'])
            groups = []
            for q,group in enumerate(profile['groups']):
                counts['groups_total'] += 1
                counts['groups_accepted'] += int(group['accepted'])
                centre = group['centre_native_pixels']
                target = answer['stars'][label]['centres_xy'][q]
                error = None if centre is None else [centre[i]-target[i] for i in range(2)]
                if group['accepted']:
                    errors_by_stratum.setdefault((scene,group['group_id']),[]).append(error)
                counts['variants_total'] += len(group['cases'])
                counts['variants_accepted'] += sum(v['accepted'] for v in group['cases'])
                measurement_states.update(v['status'] for v in group['cases'])
                groups.append(dict(group_id=group['group_id'],accepted=group['accepted'],
                    centre_error_pixels=error,centre_error_norm_pixels=None if error is None else math.hypot(*error),
                    refusal_reasons=group['refusal_reasons'],variants=[dict(case_id=v['case_id'],status=v['status'],
                        accepted=v['accepted'],refusal_reasons=v['refusal_reasons']) for v in group['cases']]))
            profiles[label] = dict(accepted=profile['accepted'],groups=groups,refusal_reasons=profile['refusal_reasons'])
        registration = predicted['registration']
        registration_groups = []
        if scene in 'AB' and epoch > 0:
            ab_nonreference_epochs += int(registration['accepted'])
        for group in registration['groups']:
            gid = group['group_id']
            registration_states[group['status']] += 1
            probes = None
            if group['R'] is not None:
                t = answer['groups'][gid]
                probes = {label:math.dist(_apply(group['R'],group['T'],t['current_true'][label]),
                                          t['reference_true'][label]) for label in LABELS}
                extrapolation_valid &= [v['extrapolated'] for v in group['controls']] == [False,True]
                if scene in 'AB' and epoch > 0:
                    ab_nonreference_groups += int(group['accepted'])
                    ab_probe_errors.extend(probes.values())
            if epoch == 0 and group['accepted']:
                reference_identities += 1
                reference_flags_valid &= (group['R'] == [[1.,0.],[0.,1.]] and group['T'] == [0.,0.]
                    and group['reference_identity_by_definition'] is True
                    and group['independent_control_test_performed'] is False
                    and all(v['independent_test'] is False for v in group['controls']))
            registration_groups.append(dict(group,true_probe_errors_pixels=probes))
        rows.append(dict(case_id=cid,scene=scene,epoch=epoch,profiles=profiles,
                         registration=dict(accepted=registration['accepted'],groups=registration_groups)))
    centre_metrics = {}
    ab_centre_checks = []
    for scene in 'ABC':
        centre_metrics[scene] = {}
        for gid in GROUP_IDS:
            values = errors_by_stratum.get((scene,gid),[])
            maximum = max((math.hypot(*v) for v in values),default=None)
            bias = None if not values else [median(v[i] for v in values) for i in range(2)]
            norm = None if bias is None else math.hypot(*bias)
            centre_metrics[scene][gid] = dict(accepted_centres=len(values),maximum_error_pixels=maximum,
                median_bias_pixels=bias,median_bias_norm_pixels=norm)
            if scene in 'AB':
                ab_centre_checks.append(len(values) == 40 and maximum is not None and maximum <= .5
                                        and norm is not None and norm <= .15)
    by_id = {r['case_id']:r for r in prediction['results']}
    c_ref = by_id['C-E0']['profiles']['F2']
    c_bad = c_ref['groups'][2]
    c_mask_refused = (c_ref['accepted'] is False and c_bad['accepted'] is False
        and c_bad['cases'][0]['status'] == 'refused'
        and 'insufficient_background_parity_2' in c_bad['cases'][0]['refusal_reasons']
        and all(v['status'] == 'not_run_primary_refused' for v in c_bad['cases'][1:])
        and all(g['accepted'] for q,g in enumerate(c_ref['groups']) if q != 2))
    c_registration_ok = all(
        by_id[f'C-E{k}']['registration']['groups'][2]['status'] == 'unavailable'
        and by_id[f'C-E{k}']['registration']['groups'][2]['R'] is None
        and by_id[f'C-E{k}']['registration']['groups'][2]['T'] is None
        and 'reference_stellar_profiles_not_accepted' in by_id[f'C-E{k}']['registration']['groups'][2]['refusal_reasons']
        and all(g['accepted'] for q,g in enumerate(by_id[f'C-E{k}']['registration']['groups']) if q != 2)
        and not by_id[f'C-E{k}']['registration']['accepted'] for k in range(8))
    ab_profiles = sum(scene_counts[s]['profiles_accepted'] for s in 'AB')
    ab_groups = sum(scene_counts[s]['groups_accepted'] for s in 'AB')
    ab_variants = sum(scene_counts[s]['variants_accepted'] for s in 'AB')
    total_profiles = sum(v['profiles_accepted'] for v in scene_counts.values())
    total_groups = sum(v['groups_accepted'] for v in scene_counts.values())
    maximum_probe = max(ab_probe_errors,default=None)
    checks = dict(AB_measurements=ab_profiles == 80 and ab_groups == 320 and ab_variants == 1600,
        AB_centres_stratified=all(ab_centre_checks),
        AB_registrations=ab_nonreference_groups == 56 and ab_nonreference_epochs == 14,
        AB_true_probes=len(ab_probe_errors) == 280 and maximum_probe is not None and maximum_probe <= .5,
        C_local_annulus_refusal=c_mask_refused,
        C_other_measurements=scene_counts['C']['profiles_accepted'] == 39 and scene_counts['C']['groups_accepted'] == 159,
        C_reference_group_blocked=c_registration_ok,total_measurements=total_profiles == 119 and total_groups == 479,
        total_registrations=registration_states == Counter(accepted=88,unavailable=8),
        reference_identities=reference_identities == 11 and bool(reference_flags_valid),
        extrapolation_flags=bool(extrapolation_valid))
    passed = all(checks.values())
    measurement_counts = dict(profiles_total=sum(v['profiles_total'] for v in scene_counts.values()),
        profiles_accepted=total_profiles,groups_total=sum(v['groups_total'] for v in scene_counts.values()),
        groups_accepted=total_groups,variants_total=sum(v['variants_total'] for v in scene_counts.values()),
        variant_states=dict(measurement_states),by_scene=scene_counts)
    report = dict(schema='gar-stellar-parity-pipeline-comparison-1',complete=True,exit_code=0 if passed else 2,
        synthetic_image_pipeline_targets_passed=passed,synthetic_image_pipeline_qualified=passed,
        qualification_scope='only this fixed guided synthetic NPY domain; no FITS, detector, real image or motion',
        fits_reader_qualified=False,real_images_authorized=False,target_checks=checks,criteria=dict(CRITERIA),
        case_count=24,measurement_counts=measurement_counts,registration_state_counts=dict(registration_states),
        centre_metrics=centre_metrics,AB_nonreference_accepted_groups=ab_nonreference_groups,
        AB_nonreference_accepted_epochs=ab_nonreference_epochs,AB_true_probe_count=len(ab_probe_errors),
        AB_maximum_true_probe_error_pixels=maximum_probe,reference_identities=reference_identities,results=rows,
        manifest_sha256=manifest_sha,predictions_sha256=_sha(prediction_path),prediction_seal_sha256=seal_sha,
        source_profile=current,global_transform_defined=False,intergroup_covariance_available=False,
        identities_confirmed=False,motion_validated=False,external_scientific_certification=False)
    final_profile = _profile()
    _validate_manifest(manifest,manifest_path.parent)
    _pin(manifest_path.parent,manifest['truth'])
    if (_sha(manifest_path) != manifest_sha or _sha(prediction_path) != seal['predictions_sha256']
            or _sha(seal_path) != seal_sha or not _exact(current,final_profile)):
        raise ValueError('Intégrité finale refusée. / Final integrity check failed.')
    _save(out/'comparison.json',report)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command',required=True)
    command = commands.add_parser('prepare')
    command.add_argument('output')
    for name in ('predict','compare'):
        command = commands.add_parser(name)
        command.add_argument('manifest')
        command.add_argument('--output',required=True)
        if name == 'compare':command.add_argument('--predictions',required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'prepare':result = prepare(args.output)
        elif args.command == 'predict':result = predict(args.manifest,args.output)
        else:result = compare(args.manifest,args.predictions,args.output)
        print(json.dumps(dict(command=args.command,exit_code=result['exit_code']),ensure_ascii=False))
        return result['exit_code']
    except Exception as exc:
        print(type(exc).__name__+': '+str(exc),file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
