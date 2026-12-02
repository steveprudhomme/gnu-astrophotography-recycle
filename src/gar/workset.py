# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: verified local copies and complete header capture.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
"""FR : Préparer des copies locales à partir d'une liste explicite de sources.

Les sources sont lues, jamais modifiées. Les copies et en-têtes complets restent
dans une nouvelle sortie locale. Ils peuvent contenir des renseignements privés.
EN: Prepare local copies from an explicit list of source files.
Sources are read, never modified. Copies and full headers stay in a new local
output and may contain private information.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import warnings

from astropy.io import fits
from astropy.wcs import WCS

from .contracts import json_value


def digest(path):
    """FR : Lire les octets pour calculer SHA-256. EN: Hash all file bytes.

    FR : Une empreinte n'attribue ni origine certaine ni exactitude scientifique.
    EN: A hash does not establish true origin or scientific accuracy.
    """
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def no_links(path):
    """FR : Refuser liens et jonctions, y compris dans les parents du chemin.

    EN: Reject links and junctions, including those in parent path components.
    """
    return not any(p.is_symlink() or getattr(p,'is_junction',lambda:False)()
                   for p in (*reversed(path.parents),path))


def validate_selection(selection, output, local_root):
    """FR : Vérifier la liste et les destinations avant de commencer une copie.

    Chaque source est un fichier absolu explicite. Une empreinte historique
    peut être exigée. La sortie doit être nouvelle, sous la racine locale.
    EN: Validate the file list and destination before copying begins.
    Every source is an explicit absolute file. A historical hash may be required.
    The output must be new and inside the local workspace root.
    """
    if not isinstance(selection,dict) or selection.get('selection_schema_version')!='1.0':
        raise ValueError('Sélection 1.0 attendue.')
    items=selection.get('files')
    if not isinstance(items,list) or not items:
        raise ValueError('La sélection doit contenir des fichiers explicites.')
    if not no_links(local_root) or not no_links(output):
        raise ValueError('Liens et jonctions refusés dans la destination.')
    base=local_root.resolve();output=output.resolve()
    if base not in output.parents or output.exists():
        raise ValueError('Choisir une nouvelle sortie dans le dossier local/ du projet.')
    paths=[]
    for item in items:
        if not isinstance(item,dict) or not isinstance(item.get('source'),str):
            raise ValueError('Chemin source incorrect.')
        path=Path(item['source'])
        if not path.is_absolute() or not no_links(path) or not path.is_file():
            raise ValueError('Source absolue, régulière et sans lien requise.')
        path=path.resolve()
        if output==path or output in path.parents:
            raise ValueError('La sortie ne peut pas contenir une source.')
        expected=item.get('expected_sha256')
        if expected is not None and (not isinstance(expected,str) or not re.fullmatch('[0-9a-f]{64}',expected)):
            raise ValueError('Empreinte historique incorrecte.')
        paths.append(path)
    if len(set(paths))!=len(paths):
        raise ValueError('Fichier source répété dans la sélection.')
    return paths,output


def capture_headers(copy, index, output):
    """FR : Conserver toutes les cartes des en-têtes, dans leur ordre.

    Une carte porte un mot-clé, une valeur et un commentaire FITS. Un éventuel
    modèle WCS est seulement construit ; aucune précision céleste n'est validée.
    EN: Preserve all header cards in order.
    A card holds a FITS keyword, value and comment. Any WCS model is only
    constructed; its celestial accuracy is not validated.
    """
    rows=[]
    with fits.open(copy,mode='readonly',memmap=False,do_not_scale_image_data=True,
                   lazy_load_hdus=False) as hdus:
        for number,hdu in enumerate(hdus):
            header=hdu.header
            text_path=f'headers/file-{index:03d}-hdu-{number:03d}.hdr'
            (output/text_path).write_text(header.tostring(sep='\n',endcard=True,padding=False),encoding='utf-8')
            cards=[{'keyword':c.keyword,'value':json_value(c.value),'comment':c.comment,
                    'value_type':type(c.value).__name__,'image':c.image} for c in header.cards]
            model={'status':'no_primary_celestial_axes_observed','celestial_model_constructed':False,
                   'scientifically_validated':False,'sky_coordinates_computed':False,'warnings':[]}
            if header.get('CTYPE1') and header.get('CTYPE2'):
                # FR : Ne pas confondre modèle lisible et coordonnées exactes.
                # EN: A constructible model is not proof of accurate sky coordinates.
                with warnings.catch_warnings(record=True) as caught:
                    warnings.simplefilter('always')
                    try:
                        wcs=WCS(header,fobj=hdus,naxis=2,relax=True,fix=False)
                        model['celestial_model_constructed']=bool(wcs.has_celestial)
                        model['status']='celestial_model_constructed_not_validated' if wcs.has_celestial else 'no_celestial_model'
                        model['sip_in_model']=wcs.sip is not None
                        model['normalized_cunit']=[str(u) for u in wcs.wcs.cunit]
                    except Exception as exc:
                        model['status']='model_construction_error';model['error']=f'{type(exc).__name__}: {exc}'
                    model['warnings']=[str(w.message) for w in caught]
            rows.append({'hdu_index':number,'type':type(hdu).__name__,'cards':cards,
                         'header_text':text_path,'wcs_model':model})
    return rows


def prepare_workset(selection,output,local_root):
    """FR : Copier les fichiers choisis et comparer leurs empreintes avant/après.

    Aucun dossier source n'est parcouru. Une erreur laisse success=False dans
    le rapport local ; les sorties déjà produites ne sont pas effacées.
    EN: Copy selected files and compare hashes before and after copying.
    No source directory is scanned. Errors leave success=False in the local
    report; already produced outputs are retained.
    """
    paths,output=validate_selection(selection,output,local_root)
    output.mkdir(parents=True,exist_ok=False)
    (output/'copies').mkdir();(output/'headers').mkdir()
    report={'workset_schema_version':'1.0','success':False,'files':[],
            'selection':selection,'sources_open_mode':'rb','science_validated':False}
    try:
        for index,(path,item) in enumerate(zip(paths,selection['files']),1):
            before=digest(path)
            if item.get('expected_sha256') is not None and before!=item['expected_sha256']:
                raise ValueError('Une source ne correspond plus à son empreinte historique.')
            target=output/'copies'/f'{index:03d}-{path.name}'
            stat_before=path.stat()
            # FR : rb lit la source ; xb crée une copie et refuse son écrasement.
            # EN: rb reads the source; xb creates a copy and refuses overwriting.
            with path.open('rb') as source,target.open('xb') as dest:
                while block:=source.read(1024*1024):dest.write(block)
            copied=digest(target);after=digest(path);stat_after=path.stat()
            # FR : Garder séparés l'historique fourni, l'état avant et l'état après.
            # EN: Keep supplied historical evidence separate from before/after checks.
            if before!=copied or before!=after or (stat_before.st_size,stat_before.st_mtime_ns)!=(stat_after.st_size,stat_after.st_mtime_ns):
                raise ValueError('La source a changé ou la copie est différente ; lot non validé.')
            entry={'source':str(path),'local_copy':str(target.relative_to(output)),
                   'sha256_before':before,'sha256_copy':copied,'sha256_after':after,
                   'historical_hash_checked':item.get('expected_sha256') is not None,
                   'hdus':capture_headers(target,index,output)}
            if digest(target)!=copied:raise ValueError('La copie a changé pendant la collecte.')
            report['files'].append(entry)
        report['success']=True
    except Exception as exc:
        report['error']=f'{type(exc).__name__}: {exc}'
        raise ValueError(report['error']) from exc
    finally:
        # FR : Conserver le bilan même si la copie ou la collecte échoue.
        # EN: Preserve the report even when copying or header capture fails.
        (output/'workset.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
    return report
