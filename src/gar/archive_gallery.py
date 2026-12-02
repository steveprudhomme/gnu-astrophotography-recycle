# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Fabriquer une galerie locale de revue à partir de copies vérifiées.
Interpolation, contraste et cercles servent à l'affichage, pas à de nouvelles
mesures natives. Les fiches gardent propositions, provenance et inconnues.

EN: Build a local review gallery from checked copies.
Interpolation, contrast and circles are display tools, not new native-pixel
measurements. Reports retain proposals, provenance and unknowns."""
import json
import math
from html import escape
from pathlib import Path

from astropy.io import fits
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import map_coordinates

from .astrometry import local_path
from .workset import digest
from .archive_gallery_integrity import CopyHashDeclarations
from .archive_load_budget import DEFAULT_MAXIMUM_LOAD_BYTES, assess_window_load, validate_budget
from .archive_survey import _plain_hdus, _storage_descriptor


def _gallery_preflight(path, hdu_index, budget):
    """FR : Vérifier une pose par son en-tête avant de décoder ses pixels.
    Les poses sont dessinées successivement : le budget porte sur un chargement.
    Les panneaux conservés sont exclus de cette estimation, qui n'est pas un pic RAM.

    EN: Check one frame's header before decoding pixels.
    Frames are drawn sequentially, so this budget concerns one loading step.
    Retained panels are excluded; this estimate is not a process peak-RAM cap."""
    if type(hdu_index) is not int or hdu_index < 0:
        raise ValueError('Indice HDU entier positif ou nul requis.')
    try:
        with _plain_hdus(path) as hdus:
            descriptor = _storage_descriptor(hdus[hdu_index])
    except IndexError as exc:
        raise ValueError('HDU de galerie introuvable.') from exc
    decision = assess_window_load([descriptor], maximum_load_bytes=budget)
    if decision['status'] != 'accepted':
        raise ValueError('Chargement galerie refusé par le budget : '+decision['reason'])
    return dict(descriptor=descriptor, decision=decision)


def _text(value):
    """FR : Protéger des libellés pour leur lecture dans le Markdown produit.
    Aplatir les retours à la ligne, échapper HTML et certains délimiteurs Markdown.
    Ce traitement n'est pas un assainissement universel de tous les contextes Web.

    EN: Protect labels for reading in the generated Markdown.
    Flatten line breaks and escape HTML and selected Markdown delimiters.
    This is not universal sanitisation for every web context."""
    text = escape(str(value).replace('\r', ' ').replace('\n', ' '), quote=False)
    for char in ('\\', '[', ']', '`', '*', '_', '|'):
        text = text.replace(char, '\\'+char)
    return text


def _plane(data):
    """FR : Garder la géométrie native ; moyenner les canaux RGB pour l'affichage seul.
    Ce helper accepte aussi RGB, mais le contrôle du parcours galerie n'admet
    actuellement que les FITS ordinaires 2D non compressés.

    EN: Keep native geometry; average RGB channels for display only.
    This helper also accepts RGB, while the gallery's preflight currently admits
    only ordinary uncompressed 2D FITS images."""
    a = np.asarray(data)
    if a.ndim == 3 and a.shape[0] == 3:
        return np.asarray(a, dtype=np.float32).mean(axis=0)
    if a.ndim == 3 and a.shape[-1] == 3:
        return np.asarray(a, dtype=np.float32).mean(axis=-1)
    if a.ndim != 2:
        raise ValueError('Affichage : image 2D ou trois plans RGB requis.')
    return a


def _bounds(points, aligned=False):
    """FR : Fixer un cadrage carré commun à partir de toutes les positions.
    Ne pas recentrer chaque pose sur le candidat : ce déplacement resterait caché.
    Les marges sont des pixels du repère choisi, natif ou aligné.

    EN: Fix one common square crop using all positions.
    Do not recenter each frame on the candidate, which would hide its motion.
    Margins use pixels of the chosen native or aligned reference system."""
    keys = ('aligned_x', 'aligned_y') if aligned else ('x', 'y')
    a = np.asarray([[p[k] for k in keys] for p in points], dtype=float)
    low, high = a.min(axis=0)-24, a.max(axis=0)+24
    center = (low+high)/2
    size = max(96., float((high-low).max()))
    return center-size/2, size


def _sample(plane, bounds, model=None, size=208):
    """FR : Rééchantillonner une vignette d'affichage, sans réécrire la copie FITS.
    R et t vont du natif vers la référence. Pour lire les pixels source, appliquer
    l'inverse rigide : avec des vecteurs lignes, source = (référence - t) @ R.
    Les zones hors image deviennent inconnues, pas des mesures de ciel noir.

    EN: Resample a display crop without rewriting the FITS copy.
    R and t map native coordinates to the reference. Sample source pixels through
    the inverse rigid map: for row vectors, source = (reference - t) @ R.
    Out-of-image regions become unknown, not measured black sky."""
    low, span = bounds
    axis = np.linspace(0, span, size, endpoint=False)+span/(2*size)
    xx, yy = np.meshgrid(axis+low[0], axis+low[1])
    if model is not None:
        rotation = np.asarray(model['rotation_matrix'], dtype=float)
        translation = np.asarray(model['translation_pixels'], dtype=float)
        if (rotation.shape != (2, 2) or translation.shape != (2,)
                or not np.isfinite(rotation).all() or not np.isfinite(translation).all()
                or not np.allclose(rotation.T@rotation, np.eye(2), atol=1e-6)
                or not np.isclose(np.linalg.det(rotation), 1, atol=1e-6)):
            raise ValueError('Modèle rigide fini requis pour la vue alignée.')
        source = (np.column_stack([xx.ravel(), yy.ravel()])-translation)@rotation
        xx, yy = source[:, 0].reshape(xx.shape), source[:, 1].reshape(yy.shape)
    return map_coordinates(np.asarray(plane, dtype=np.float32), [yy, xx],
                           order=1, mode='constant', cval=np.nan, prefilter=False)


def _gray(sample, contrast):
    """FR : Convertir l'intensité en gris lisible avec les bornes d'affichage reçues.
    L'étirement asinh et l'écrêtage changent la vue, pas les flux FITS d'origine.

    EN: Convert intensity to readable grey using supplied display limits.
    Asinh stretching and clipping change the view, not the original FITS fluxes."""
    low, high = contrast
    scaled = np.arcsinh(np.maximum(np.nan_to_num(sample, nan=low)-low, 0)
                        /max((high-low)/8, 1e-6))/np.arcsinh(8)
    return Image.fromarray(np.uint8(np.clip(scaled, 0, 1)*255)).convert('RGB')


def _mark(image, points, bounds, aligned=False):
    """FR : Entourer les positions proposées dans le repère du cadrage.
    Le rayon des cercles est en pixels de dessin ; ce n'est pas une incertitude.

    EN: Circle proposed positions in the crop's coordinate system.
    Circle radius is in drawing pixels; it is not an uncertainty estimate."""
    low, span = bounds
    draw = ImageDraw.Draw(image)
    keys = ('aligned_x', 'aligned_y') if aligned else ('x', 'y')
    for point in points:
        x, y = [(float(point[key])-low[k])/span*image.width for k, key in enumerate(keys)]
        draw.ellipse((x-6, y-6, x+6, y+6), outline='cyan', width=2)


def _panel(native, aligned, ordinal, time):
    """FR : Juxtaposer les vues native et alignée et une heure déclarée abrégée.
    Les libellés n'effectuent ni conversion de fuseau ni qualification d'horloge.

    EN: Place native and aligned views beside a shortened declared-time label.
    Labels perform neither time-zone conversion nor clock qualification."""
    width = native.width*(2 if aligned is not None else 1)
    result = Image.new('RGB', (width, native.height+60), 'white')
    draw = ImageDraw.Draw(result)
    short_time = str(time).partition('T')[2] or str(time)
    draw.text((6, 3), f'Pose {ordinal} - {short_time[:20]}', fill='black')
    draw.text((6, 23), 'Native (affichage)', fill='black')
    result.paste(native, (0, 48))
    if aligned is not None:
        draw.text((native.width+6, 23), 'Alignee : affichage seul', fill='black')
        result.paste(aligned, (native.width, 48))
    return result


def write_archive_gallery(result, output, base, *, media_limit=12, candidate_ids=None,
                          maximum_load_bytes=DEFAULT_MAXIMUM_LOAD_BYTES):
    """FR : Écrire des fiches privées et un échantillon explicite de médias.
    Les centres natifs x/y partent de zéro. R,t transforment ces centres vers la
    référence native commune propre au candidat, sans mélanger les fenêtres.
    Contrôler déclarations et chemins pour toutes les fiches, mais ne lire les
    copies que pour les médias représentés. Une fiche différée ne prouve donc
    pas l'intégrité réelle de sa copie. Les contrôles précèdent le décodage ;
    les empreintes relues ensuite détectent un changement pendant le dessin.
    Ce parcours ne cherche pas de catalogue et ne confirme aucune identité.

    EN: Write private candidate reports and an explicit media sample.
    Native x/y centres start at zero. R,t map them to the candidate's shared
    native-reference system without mixing windows. Check declarations and paths
    for every report, but read copies only for represented media. A deferred card
    does not establish its copy's actual integrity. Preflight precedes decoding;
    subsequent hashes detect changes during drawing. This path performs no
    catalogue query and confirms no identity."""
    validate_budget(maximum_load_bytes)
    output = local_path(output, base)
    if output.exists():
        raise ValueError('Choisir un nouveau dossier de galerie dans local/.')
    frames = result.get('frames', [])
    candidates = result.get('candidates', [])
    by_id = {str(frame['frame_id']): frame for frame in frames}
    if len(by_id) != len(frames):
        raise ValueError('Identifiants de poses répétés dans la galerie.')
    if len({str(c['candidate_id']) for c in candidates}) != len(candidates):
        raise ValueError('Identifiants de candidats répétés.')
    if media_limit is not None and (type(media_limit) is not int or media_limit < 0):
        raise ValueError('La limite de médias doit être un entier positif ou nul, ou None.')
    requested = None if candidate_ids is None else set(map(str, candidate_ids))
    if requested is not None and requested - {str(c['candidate_id']) for c in candidates}:
        raise ValueError('Identifiant de candidat demandé inconnu.')
    ranked = sorted((c for c in candidates if requested is None or str(c['candidate_id']) in requested),
                    key=lambda c: (-len(c.get('points', [])), str(c.get('kind', '')), str(c['candidate_id'])))
    if media_limit is not None:
        ranked = ranked[:media_limit]
    rendered_ids = {str(c['candidate_id']) for c in ranked}
    watched, paths_by_id = {}, {}
    declarations=CopyHashDeclarations()
    for candidate in candidates:
        points = candidate.get('points', [])
        if not points:
            raise ValueError('Un candidat doit conserver au moins une position.')
        for point in points:
            if str(point['frame_id']) not in by_id:
                raise ValueError('Position associée à une pose inconnue.')
            if not np.isfinite([float(point['x']), float(point['y'])]).all():
                raise ValueError('Positions natives finies requises.')
            frame = by_id[str(point['frame_id'])]
            frame_id = str(point['frame_id'])
            if frame_id not in paths_by_id:
                paths_by_id[frame_id] = local_path(frame['local_copy'], base)
            path = paths_by_id[frame_id]
            if path == output or output in path.parents:
                raise ValueError('Une copie ne doit pas être contenue dans la sortie.')
            declarations.declare(path,frame['sha256'])
            if str(candidate['candidate_id']) in rendered_ids:
                if path not in watched:watched[path]=digest(path)
                declarations.verify(path,watched[path])
    uris_by_id={frame_id:path.as_uri() for frame_id,path in paths_by_id.items()}
    # FR : Aucun décodage avant le contrôle de tous les médias demandés.
    # Les empreintes ont pu lire les octets, sans allouer un tableau d'image.
    # EN: Preflight every requested media input before decoding pixels.
    # Hashing may already have read bytes without allocating an image array.
    preflights = {}
    for candidate in ranked:
        for point in candidate['points']:
            frame_id = str(point['frame_id'])
            key = (paths_by_id[frame_id], by_id[frame_id].get('hdu_index', 0))
            if key not in preflights:
                preflights[key] = _gallery_preflight(*key, maximum_load_bytes)
    output.mkdir(parents=True, exist_ok=False)
    synthetic = result.get('input_kind') in ('synthetic_demo', 'synthetic')
    origin = ('IMAGES FICTIVES' if synthetic else 'IMAGES RÉELLES — GALERIE PRIVÉE'
              if result.get('input_kind') == 'real' else 'IMAGES LOCALES — TYPE NON QUALIFIÉ — GALERIE PRIVÉE')
    introduction = (f'{origin}. Un candidat reste à vérifier. Sans correspondance, '
                    'il est non identifié ; cela ne prouve aucune découverte. '
                    'Les heures sont déclarées, sans qualification implicite. '
                    'Les intensités et interpolations servent uniquement à lire les images.')
    budget_note = (f"Registre complet : {len(candidates)} propositions. Médias produits : {len(rendered_ids)} ; "
                   f"différés : {len(candidates)-len(rendered_ids)}. La sélection utilise le nombre de positions, "
                   'puis le type et l’identifiant. Elle ne mesure pas la fiabilité. Toutes les fiches conservent leurs mesures et leur provenance.')
    md = ['# Galerie des passages proposés', '', introduction, '',
          f"Nombre de candidats : **{len(candidates)}**.", '', budget_note, '']
    html = ['<!doctype html><html lang="fr"><meta charset="utf-8">',
            '<title>Galerie des passages proposés</title>',
            '<style>body{font:18px Arial,sans-serif;max-width:1100px;margin:2em auto;padding:0 1em;color:#16324f;background:white}img{max-width:100%;height:auto}table{border-collapse:collapse}td,th{border:1px solid #627d91;padding:.4em}a{color:#0645ad}</style>',
            '<h1>Galerie des passages proposés</h1><p>'+escape(introduction)+'</p>',
            f'<p>Nombre de candidats : <strong>{len(candidates)}</strong>.</p>', '<p>'+escape(budget_note)+'</p>']
    entries = []
    for ordinal, candidate in enumerate(candidates, 1):
        name = f'candidate-{ordinal:04d}'
        points = candidate['points']
        render_media = str(candidate['candidate_id']) in rendered_ids
        models = {str(k): v for k, v in candidate.get('models_by_frame', {}).items()}
        native_bounds = _bounds(points)
        frame_ids = list(dict.fromkeys(str(p['frame_id']) for p in points))
        aligned_available = render_media and all('aligned_x' in p and 'aligned_y' in p
                                and np.isfinite([p['aligned_x'], p['aligned_y']]).all()
                                and models.get(str(p['frame_id'])) is not None for p in points)
        aligned_bounds = _bounds(points, True) if aligned_available else None
        panels, contrast = [], None
        table = ['| Pose | Heure déclarée | x natif | y natif | Secondes déclarées |',
                 '|---|---|---|---|---|']
        for frame_ordinal, frame_id in enumerate(frame_ids, 1):
            frame = by_id[frame_id]
            path = paths_by_id[frame_id]
            selected = [p for p in points if str(p['frame_id']) == frame_id]
            if render_media:
                with _plain_hdus(path, decode=True) as hdus:
                    hdu_index = frame.get('hdu_index', 0)
                    hdu = hdus[hdu_index]
                    expected = preflights[(path, hdu_index)]['descriptor']
                    if _storage_descriptor(hdu) != expected:
                        raise ValueError('En-tête modifié après le contrôle galerie.')
                    plane = _plane(hdu.data)
                    if list(plane.shape) != expected['dimensions']:
                        raise ValueError('Dimensions galerie différentes de l’en-tête contrôlé.')
                    sample = _sample(plane, native_bounds)
                    if contrast is None:
                        finite = sample[np.isfinite(sample)]
                        if not len(finite):
                            raise ValueError('Aucun pixel fini dans la vignette.')
                        low, high = np.percentile(finite, [5, 99.5])
                        contrast = [float(low), float(max(high, low+1))]
                    native = _gray(sample, contrast)
                    _mark(native, selected, native_bounds)
                    aligned = None
                    if aligned_available:
                        aligned = _gray(_sample(plane, aligned_bounds, models[frame_id]), contrast)
                        _mark(aligned, selected, aligned_bounds, True)
                    panels.append(_panel(native, aligned, frame_ordinal, frame.get('declared_time', '?')))
                if digest(path) != watched[path]:
                    raise ValueError('Une copie a changé pendant le dessin.')
            for point in selected:
                table.append('| '+ ' | '.join(map(_text, [frame_id, frame.get('declared_time', '?'),
                    round(float(point['x']), 4), round(float(point['y']), 4), point.get('time_seconds', '?')]))+' |')
        if render_media:
            columns = min(3, len(panels))
            rows = math.ceil(len(panels)/columns)
            sheet = Image.new('RGB', (panels[0].width*columns, panels[0].height*rows), 'white')
            for k, panel in enumerate(panels):
                sheet.paste(panel, ((k % columns)*panel.width, (k//columns)*panel.height))
            sheet.save(output/(name+'.png'))
        animated = len(panels) > 1
        if animated:
            panels[0].save(output/(name+'.gif'), save_all=True, append_images=panels[1:],
                           duration=700, loop=0, optimize=False)
        title = f"Candidat {candidate['candidate_id']} — {candidate.get('kind', 'signal')}"
        status = candidate.get('review_status', 'unreviewed_not_a_discovery')
        reasons = '; '.join(map(str, candidate.get('reasons', []))) or 'À examiner.'
        velocity = candidate.get('velocity_pixels_per_declared_second')
        note = (f"Statut : {status}. Raisons : {reasons}. "
                f"Déplacement : {velocity if velocity is not None else 'non estimé'} pixels par seconde déclarée. "
                'Coordonnées natives à origine zéro. Cercles : positions proposées. '
                'Champ fixe dans chaque colonne ; contraste commun. Lecture GIF artificielle : 0,7 seconde par pose.')
        position_kinds = sorted({str(p.get('position_kind', 'native_detection')) for p in points})
        note += ' Origine des positions : '+', '.join(position_kinds)+'.'
        if any('predicted' in kind for kind in position_kinds):
            note += ' Les positions prédites collectivement ne sont pas des détections indépendantes dans chaque pose.'
        local_md = ['# '+_text(title), '', introduction, '', _text(note), '']
        quoted_id = "'"+str(candidate['candidate_id']).replace("'", "''").replace('\n', ' ').replace('\r', ' ')+"'"
        deferred_command = ('gar archive-gallery .\\local\\essai\\survey.json '
                            '--output .\\local\\fiche-suivante --candidate '+quoted_id)
        if render_media:
            local_md += [f'![Planche fixe des {len(frame_ids)} poses du candidat]({name}.png)', '']
        else:
            local_md += ['**Médias différés.** Cette fiche conserve les mesures sans relire les pixels.', '',
                         'Adapter les chemins dans cette commande PowerShell pour produire ses images :', '',
                         '```powershell', deferred_command, '```', '']
        if animated:
            local_md += [f'[Lire le GIF, équivalent animé de la planche fixe]({name}.gif)', '']
        local_md += table + ['', '## Retrouver les copies', '']
        for frame_id in frame_ids:
            frame = by_id[frame_id]
            local_md.append(f"- Pose {_text(frame_id)} : [{_text(paths_by_id[frame_id].name)}](<{uris_by_id[frame_id]}>), SHA-256 `{frame['sha256']}`.")
        identity = candidate.get('identification', {'status': 'not_identified'})
        local_md += ['', '## Identification proposée', '', '```json',
                     json.dumps(identity, ensure_ascii=False, indent=2, allow_nan=False), '```', '']
        (output/(name+'.md')).write_text('\n'.join(local_md), encoding='utf-8')
        md += [f'## {_text(title)}', '', _text(note), '',
               f'[Fiche, mesures, identification et provenance]({name}.md)', '']
        html += ['<section><h2>'+escape(title)+'</h2><p>'+escape(note)+'</p>',
                 f'<p><a href="{name}.md">Fiche, mesures, identification et provenance</a></p>']
        if render_media:
            md += [f'![Planche fixe du candidat {ordinal}]({name}.png)', '']
            html += [f'<img src="{name}.png" alt="Planche fixe des {len(frame_ids)} poses du candidat {ordinal}">']
        else:
            md += ['**Médias différés.** Voir la fiche pour produire les images.', '']
            html += ['<p><strong>Médias différés.</strong> Voir la fiche pour produire les images.</p>']
        if animated:
            md += [f'[Lire le GIF du candidat {ordinal}]({name}.gif)', '']
            html += [f'<p><a href="{name}.gif">Lire le GIF : lecture artificielle, 0,7 seconde par pose</a></p>']
        html += ['</section>']
        entries.append({'candidate_id': candidate['candidate_id'], 'sheet': name+'.png' if render_media else None,
                        'gif': name+'.gif' if animated else None, 'report': name+'.md',
                        'media_status': 'generated' if render_media else 'deferred',
                        'represented_frame_ids': frame_ids if render_media else [],
                        'all_candidate_points_in_text': True, 'all_candidate_points_represented': bool(render_media),
                        'aligned_display_available': bool(aligned_available),
                        'contrast_from_first_native_crop': contrast})
    if not candidates:
        message = ('Aucun candidat proposé dans le domaine effectivement examiné. '
                   'Consulter le bilan de couverture et les refus ; ce résultat ne prouve pas une archive sans mobile.')
        md += [message, '']
        html += ['<p>'+escape(message)+'</p>']
    (output/'index.md').write_text('\n'.join(md), encoding='utf-8')
    (output/'index.html').write_text('\n'.join(html+['</html>']), encoding='utf-8')
    if any(digest(path) != expected for path, expected in watched.items()):
        raise ValueError('Une entrée a changé pendant la création de la galerie.')
    media = [p for p in output.iterdir() if p.suffix in ('.png', '.gif')]
    report = {'gallery_schema_version': '1.0', 'candidate_count': len(candidates),
              'rendered_candidate_count': len(rendered_ids), 'deferred_candidate_count': len(candidates)-len(rendered_ids),
              'media_limit': media_limit, 'selection_rule': 'descending_support_then_kind_then_candidate_id',
              'selected_candidate_ids': sorted(rendered_ids), 'all_candidates_in_registry': True,
              'synthetic_only': synthetic, 'real_outputs_private': not synthetic,
              'resampling_display_only': True, 'native_measures_recomputed': False,
              'hash_validation_scope': 'represented_media_copies_only_deferred_copies_not_opened',
              'hash_declaration_validation_scope':'all_referenced_copy_declarations',
              'declared_referenced_copy_count':len(declarations),
              'verified_copy_count': len(watched),
              'load_preflight_scope': 'represented_media_per_frame_not_process_peak',
              'maximum_load_bytes': maximum_load_bytes,
              'load_preflights': [dict(local_copy=str(path), hdu_index=index, **value)
                                  for (path, index), value in preflights.items()],
              'input_hashes_unchanged': True, 'candidates': entries,
              'figures_sha256': {p.name: digest(p) for p in media}}
    (output/'gallery.json').write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
    return report
