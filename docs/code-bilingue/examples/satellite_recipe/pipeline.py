# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# FR : Copie de lecture seule de examples/satellite_recipe/pipeline.py ; ne pas importer ni exécuter.
# EN: Read-only reading copy of examples/satellite_recipe/pipeline.py; do not import or execute.
# FR : Les originaux restent inchangés. EN: The original files remain unchanged.
"""FR : Reproduire une chaîne guidée, avec entrées exactes et références tracées.

Les seize poses viennent du manifeste public autorisé, sans fouille générale.
Les empreintes contrôlent les octets, pas la justesse physique des métadonnées.
La recherche de lignes propose ; la sélection conservée guide ensuite les mesures.
La WCS fournie relie les pixels au ciel sans reconstruction indépendante ici.
Les orbites sont classées avec une géométrie et des temps supposés : aucune
identité, horloge ou précision absolue n'est confirmée par cette reproduction.
EN: Reproduce a guided pipeline with exact inputs and recorded references.
The sixteen frames come from the authorized public manifest, not a general
archive search. Hashes check bytes, not physical metadata accuracy. Line search
proposes signals; the saved selection then guides measurements. A supplied WCS
maps pixels to the sky without independent reconstruction here. Orbital ranking
uses assumed geometry and times; this reproduction confirms no identity, clock
or absolute accuracy."""
from pathlib import Path
from importlib.metadata import version
import hashlib
import json
import shutil
import subprocess
import warnings
from urllib.parse import urlencode
import numpy as np
from scipy import ndimage
from astropy.io import fits
from astropy.wcs import WCS
from gar.registration import detect, register_points
from spatial_controls import register_spatial
from .imaging import line_fit, detect_lines
from .orbit import (Satrec, Time, u, SkyCoord, SkyOffsetFrame, EarthLocation,
                    AltAz, altaz, checks, compatible_intervals)

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'examples/data/seestar-series34'
GRID = 'ca_nrc_HT2_2010v70.tif'
GRID_SHA = '5033fa377cb734a99a849b11bf6f8e99ec998b131224969f00f22f966456b773'


def read(path):
    """FR : Lire un document JSON local en UTF-8. Une lecture réussie ne certifie
pas son contenu scientifique. EN: Read a local UTF-8 JSON document; successful
parsing does not certify its scientific content."""
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, document):
    """FR : Écrire du JSON lisible, en refusant les nombres non finis.

Cette fonction peut remplacer son chemin cible ; le choix d'un dossier neuf
appartient aux phases et à la personne qui les lance.
EN: Write readable JSON, refusing nonfinite numbers. This function may replace
its target path; phases and the operator are responsible for a fresh run folder."""
    Path(path).write_text(json.dumps(document, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')


def digest(path):
    """FR : Calculer SHA-256 depuis les octets, sans interpréter leur contenu.
EN: Compute SHA-256 from bytes without interpreting their contents."""
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def checked_copy(source, target, expected=None):
    """FR : Copier vers un nouveau fichier et comparer les empreintes.

Le contrôle avant copie peut imposer l'empreinte publiée. Les contrôles après
copie comparent source et destination ; ils n'attestent pas la provenance seuls.
Une erreur n'efface pas automatiquement une copie partielle.
EN: Copy into a new file and compare hashes. The pre-copy check can require the
published hash. Post-copy checks compare source and destination; hashes alone
do not establish provenance. Failure does not automatically remove a partial copy."""
    source, target = Path(source), Path(target)
    before = digest(source)
    if expected is not None and before != expected:
        raise ValueError(f'Empreinte différente : {source.name}')
    with source.open('rb') as incoming, target.open('xb') as outgoing:
        shutil.copyfileobj(incoming, outgoing)
    if digest(source) != before or digest(target) != before:
        raise ValueError('Source ou copie modifiée pendant la copie.')
    return before


def frames(run):
    """FR : Relire le manifeste du travail et vérifier chaque copie locale.
EN: Reload the run manifest and verify every local frame copy."""
    rows = read(run / 'inputs.json')['frames']
    for row in rows:
        if digest(run / 'fits' / row['file']) != row['sha256']:
            raise ValueError(f'Copie modifiée : {row["frame_id"]}')
    return rows


def prepare(run, source_folder=None):
    """FR : Contrôler les seize entrées exactes avant de créer le travail.

Les dimensions natives attendues sont 1920 lignes par 1080 colonnes et la durée
est de dix secondes. La date doit égaler le manifeste, sans qualification UTC
implicite. Aucun dossier source n'est énuméré. Les versions enregistrées décrivent
l'environnement ; elles ne rendent pas à elles seules les résultats indépendants.
EN: Check sixteen exact inputs before creating the run. Expected native shape
is 1920 rows by 1080 columns, with ten-second exposures. Dates must match the
manifest without implicitly qualifying UTC. No source directory is enumerated.
Recorded dependency versions describe the environment; they alone do not make
results independent."""
    if run.exists():
        raise ValueError('Choisir un nouveau dossier de travail ; aucune sortie ancienne écrasée.')
    source_folder = (source_folder or DATA).resolve()
    manifest = read(DATA / 'manifest.json')
    # FR : Vérifier toutes les entrées exactes avant de créer le dossier ; aucun parcours source.
    # EN: Validate all exact inputs before creating the run; never enumerate sources.
    sources = []
    for row in manifest['frames']:
        source = source_folder / row['file']
        if not source.exists():
            source = source_folder / row['original_name']
        if digest(source) != row['sha256']:
            raise ValueError(f'Ce fichier diffère de la sélection publiée : {row["frame_id"]}')
        with fits.open(source, mode='readonly', memmap=False) as hdus:
            header = hdus[0].header
            if hdus[0].data.shape != (1920, 1080) or float(header['EXPTIME']) != 10:
                raise ValueError('Dimensions ou durée inattendues.')
            if header['DATE-OBS'] != row['date_obs']:
                raise ValueError('Date différente du manifeste.')
        sources.append(source)
    run.mkdir(parents=True)
    (run / 'fits').mkdir()
    for source, row in zip(sources, manifest['frames']):
        checked_copy(source, run / 'fits' / row['file'], row['sha256'])
    write(run / 'inputs.json', manifest)
    write(run / 'environment.json', {n: version(n) for n in ['numpy', 'scipy', 'astropy',
          'astropy-iers-data', 'photutils', 'matplotlib', 'pillow', 'sgp4', 'pyproj']})
    return dict(copies=16, hashes_equal=True, source_access='exact_read_only_paths', large_archive_started=False)


def download(url, target):
    """FR : Télécharger une référence par HTTPS avec durée limitée.

La requête n'ajoute ni suivi des redirections ni reprise automatique. Le fichier
.part devient la cible seulement après succès de curl. La fonction references
contrôle ensuite la structure, le contenu attendu et les empreintes prévues ;
ces contrôles ne constituent pas une validation scientifique.
EN: Download one HTTPS reference with a time limit. The request adds neither
redirect following nor automatic retries. The .part file becomes the target only
after curl succeeds; references separately checks expected hashes and content.
These checks do not establish scientific validity."""
    partial = target.with_suffix(target.suffix + '.part')
    command = ['curl.exe' if __import__('os').name == 'nt' else 'curl', '-4', '--fail',
               '--connect-timeout', '10', '--max-time', '45', '--silent', '--show-error',
               '--output', str(partial), url]
    result = subprocess.run(command, capture_output=True, text=True, timeout=50,
                            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    if result.returncode:
        raise RuntimeError('Téléchargement arrêté : ' + result.stderr[:400])
    partial.replace(target)


def references(run, catalog=None, geoid=None, permit=False):
    """FR : Importer les caches fournis ou télécharger sur activation explicite.

La pagination doit atteindre le total déclaré, avec la date attendue. Ce contrôle
ne prouve pas que toutes les orbites physiques existent dans le catalogue. La
grille géodésique doit garder son empreinte documentée. Le reçu distingue un
cache historique exact d'une récupération ultérieure ; il ne les assimile pas.
EN: Import supplied caches or download only after explicit opt-in. Pagination
must reach its declared total at the expected date; this does not prove every
physical orbit is present. The geodetic grid must retain its documented hash.
The receipt distinguishes the exact historical cache from a later retrieval."""
    frames(run)
    folder = run / 'references'
    folder.mkdir(exist_ok=True)
    if (catalog is None or geoid is None) and not permit:
        raise ValueError('Fournir les deux caches, ou --download-references après lecture du tutoriel.')
    if catalog:
        checked_copy(catalog, folder / 'catalogue.json')
    elif not (folder / 'catalogue.json').exists():
        # FR : La requête transmet la date du catalogue, sans position du site.
        # EN: The request sends the catalogue date, without the observing site.
        provenance = read(DATA / 'orbital-provenance.json')
        rows, page, total = [], 1, None
        while total is None or len(rows) < total:
            url = provenance['endpoint'] + '?' + urlencode(dict(epoch=provenance['epoch_jd'],
                   page=page, per_page=2000, format='json'))
            target = folder / f'page-{page:04}.json'
            if not target.exists():
                download(url, target)
            data = read(target)
            response = data[0] if isinstance(data, list) else data
            if total is None:
                total = response['total_results']
            if (response['total_results'] != total or response['page'] != page
                    or not response['data'] or page >= 1000):
                raise ValueError('Pagination incohérente ; catalogue incomplet conservé.')
            rows.extend(response['data'])
            print(f'Catalogue : {len(rows)}/{total}', flush=True)
            page += 1
        if len(rows) != total:
            raise ValueError('Nombre de lignes différent du total annoncé.')
        write(folder / 'catalogue.json', dict(total=total, rows=rows, pagination_complete=True,
              epoch=provenance['epoch_jd'], transmitted='date_only'))
    doc = read(folder / 'catalogue.json')
    provenance = read(DATA / 'orbital-provenance.json')
    if (not doc.get('pagination_complete') or len(doc['rows']) != doc['total']
            or str(doc['epoch']) != provenance['epoch_jd']):
        raise ValueError('Le cache ne décrit pas le catalogue complet à la date attendue.')
    if geoid:
        checked_copy(geoid, folder / GRID, GRID_SHA)
    elif not (folder / GRID).exists():
        download('https://cdn.proj.org/' + GRID, folder / GRID)
    if digest(folder / GRID) != GRID_SHA:
        raise ValueError('La grille géodésique diffère de la grille documentée.')
    receipt = dict(rows=doc['total'], catalogue_sha256=digest(folder / 'catalogue.json'),
                   grid_sha256=GRID_SHA, external_payload='date_only; grid_request_without_coordinates',
                   exact_historical_cache=digest(folder / 'catalogue.json') == provenance['original_cache_sha256'])
    write(run / 'reference-receipt.json', receipt)
    return receipt


def map_points(points, model):
    """FR : Appliquer rotation et translation à des points natifs (x, y).

Les tableaux de points utilisent une ligne par point. La translation est en
pixels ; le modèle ne change pas l'échelle. EN: Apply rotation and translation
to native (x, y) points, one point per row. Translation uses pixels; the model
does not change scale."""
    return np.asarray(points) @ np.array(model['rotation_matrix']).T + model['translation_pixels']


def images(run):
    """FR : Recaler les poses et proposer des lignes sur des différences réduites.

Le pont relie S03 à la référence fournie ; le recalage croisé relie S04 à S03.
Chaque série garde sa première pose comme identité exacte. Une moyenne 4 × 4
prépare l'affichage de recherche ; elle ne mesure pas un nouveau centre natif.
Le fond médian temporel retire les structures communes. Les scores de lignes
restent empiriques, sans taux de fausse alarme validé.
EN: Register frames and propose lines in reduced difference images. The bridge
links S03 to the supplied reference; cross registration links S04 to S03. Each
series keeps its first frame as exact identity. A 4x4 average prepares the search
plane without measuring a new native centroid. The temporal median background
subtracts common structure. Line scores remain empirical, without a validated
false-alarm rate."""
    rows = frames(run)
    calibration = read(DATA / 'calibration.json')
    if digest(DATA / 'reference-stars.csv') != calibration['reference_stars_sha256']:
        raise ValueError('Centres de référence modifiés.')
    pixels = {r['frame_id']: fits.getdata(run / 'fits' / r['file']).astype(float) for r in rows}
    points = {key: detect(value)[0] for key, value in pixels.items()}
    reference = np.loadtxt(DATA / 'reference-stars.csv', delimiter=',', skiprows=1)
    bridge = register_points(points['S03-01'], reference, pixels['S03-01'].shape)
    cross = register_spatial(points['S04-01'], points['S03-01'], pixels['S03-01'].shape)
    models = {}
    for row in rows:
        key = row['frame_id']
        # FR : Garder l'identité exacte ; un arrondi d'ajustement change les masques de bord.
        # EN: Preserve exact identity; tiny fitting roundoff changes edge masks.
        models[key] = (dict(model_usable=True, kind='measured_reference_identity',
                           rotation_matrix=np.eye(2).tolist(), translation_pixels=[0., 0.], independent_control=False)
                       if row['pose'] == 1 else register_spatial(points[key], points[row['series'] + '-01'], pixels[key].shape))
        if not models[key]['model_usable']:
            raise ValueError('Recalage refusé : ' + key)
    if not bridge['model_usable'] or not cross['model_usable']:
        raise ValueError('Pont vers la référence refusé.')
    write(run / 'registration.json', dict(bridge=bridge, cross=cross, models=models,
          supplied_calibration=True, independent_WCS_reconstruction=False))
    proposals = []
    for series in ['S03', 'S04']:
        planes = []
        for pose in range(1, 9):
            key = f'{series}-{pose:02}'
            image = pixels[key]
            h, w = image.shape
            blocks = image.reshape(h // 4, 4, w // 4, 4)
            reduced = blocks.mean(axis=(1, 3))
            reduced[(~np.isfinite(blocks) | (blocks >= 65000)).any(axis=(1, 3))] = np.nan
            reduced -= np.nanmedian(reduced)
            r = np.array(models[key]['rotation_matrix'])
            t = np.array(models[key]['translation_pixels'])
            # FR : Un centre réduit x correspond à 4*x + 1,5 en pixels natifs.
            # L'interpolation reçoit l'ordre (y, x), contrairement aux points (x, y).
            # EN: Reduced centre x corresponds to native 4*x + 1.5 pixels.
            # Interpolation uses (y, x), unlike the point coordinates (x, y).
            offset = ((np.array([1.5, 1.5]) - t) @ r - 1.5) / 4
            planes.append(ndimage.affine_transform(reduced, r.T[::-1, ::-1],
                          offset=offset[::-1], order=1, cval=np.nan, prefilter=False))
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            background = np.nanmedian(planes, axis=0)
        for pose, plane in enumerate(planes, 1):
            key = f'{series}-{pose:02}'
            difference = plane - background
            found = detect_lines(difference)
            np.savez_compressed(run / (key + '-difference.npz'), difference=difference)
            proposals.append(dict(frame_id=key, proposals=found, count=len(found)))
            print(f'{key} : {len(found)} propositions, pas des objets confirmés', flush=True)
    write(run / 'proposals.json', dict(rows=proposals, threshold=8, binning=4,
          angular_step_deg=.5, minimum_support=100, false_alarm_rate_validated=False))
    frames(run)
    return dict(frames=16, proposals=sum(p['count'] for p in proposals), registrations_accepted=True)


def measure(run):
    """FR : Ajuster les quatre traces sélectionnées, puis projeter vers le ciel.

Les bouts initiaux viennent de la sélection conservée : ce n'est pas une détection
aveugle. La mesure reste un ajustement de ligne sur pixels natifs. Les modèles
successifs rejoignent la WCS fournie, sans refaire son étalonnage absolu. Les
angles de sortie sont en degrés ICRS ; les drapeaux gardent les limites temporelles
et d'identité. EN: Fit four saved trace selections, then map them to the sky.
Initial endpoints come from the saved selection, so detection is not blind.
The measurement remains a native-pixel line fit. Successive models reach the
supplied WCS without rebuilding its absolute calibration. Output angles use
ICRS degrees; flags retain timing and identity limitations."""
    rows = {r['frame_id']: r for r in frames(run)}
    registration = read(run / 'registration.json')
    calibration = read(DATA / 'calibration.json')
    wcs = WCS(fits.Header.fromstring(calibration['reference_wcs_header'], sep='\n'), naxis=2, fix=False)
    results = []
    for selection in read(DATA / 'review-selection.json')['selection']:
        key = selection['frame_id']
        row = rows[key]
        measurement = line_fit(fits.getdata(run / 'fits' / row['file']), selection['initial_native_endpoints'])
        points = map_points(measurement['native_endpoints'], registration['models'][key])
        # FR : Composition des repères : pose, série, S03, puis référence WCS.
        # EN: Compose frames: individual image, series, S03, then WCS reference.
        if row['series'] == 'S04':
            points = map_points(points, registration['cross'])
        points = map_points(points, registration['bridge'])
        sky = wcs.pixel_to_world(points[:, 0], points[:, 1])
        results.append(dict(frame_id=key, sha256=row['sha256'], date_obs=row['date_obs'],
             exptime=row['exposure_seconds'], measurement=measurement, visual_status=selection['visual_status'],
             sky_endpoints=[dict(ra_deg=float(a), dec_deg=float(d)) for a, d in zip(sky.ra.deg, sky.dec.deg)],
             identity_confirmed=False, clock_qualified=False))
    write(run / 'measurements.json', dict(traces=results, guided_selection=True, blind_detection=False))
    return dict(measured=4, source_FITS_unchanged=True, independent_WCS_reconstruction=False)


def height(run):
    """FR : Convertir une hauteur de terrain fournie, sans mesurer le télescope.

Les angles d'entrée sont en degrés et les hauteurs en mètres. La valeur de 68 m
CGVD28 vient de l'étude ; la grille donne une hauteur ellipsoïdale NAD83(CSRS).
Le retour numérique vérifie la conversion, pas le repère horizontal du site ni
la hauteur physique du télescope. Le réseau PROJ est explicitement désactivé.
EN: Convert a supplied terrain height, without surveying the telescope. Input
angles use degrees and heights use metres. The 68 m CGVD28 value comes from the
study; the grid supplies a NAD83(CSRS) ellipsoidal height. A numerical round trip
checks conversion, not the site's horizontal realization or actual telescope
height. PROJ networking is explicitly disabled."""
    from pyproj import Transformer, network, datadir
    network.set_network_enabled(False)
    datadir.append_data_dir(str(run / 'references'))
    if digest(run / 'references' / GRID) != GRID_SHA:
        raise ValueError('Grille modifiée.')
    header = fits.getheader(run / 'fits/S03-01.fit')
    lon, lat = float(header['SITELONG']), float(header['SITELAT'])
    transformer = Transformer.from_pipeline('+proj=pipeline +step +proj=unitconvert +xy_in=deg +xy_out=rad '
                 '+step +proj=vgridshift +grids=' + GRID + ' +multiplier=1 '
                 '+step +proj=unitconvert +xy_in=rad +xy_out=deg')
    converted = transformer.transform(lon, lat, 68, errcheck=True)
    back = transformer.transform(*converted, direction='INVERSE', errcheck=True)
    if not np.allclose(back, [lon, lat, 68], atol=1e-7):
        raise ValueError('Retour de conversion géodésique incorrect.')
    write(run / 'height.json', dict(terrain_CGVD28_m=68, ellipsoidal_NAD83CSRS_m=converted[2],
          terrain_source='RNCan CDEM lookup recorded in the study; value supplied, not surveyed',
          horizontal_realization_verified=False, telescope_height_surveyed=False))
    return EarthLocation.from_geodetic(lon * u.deg, lat * u.deg, converted[2] * u.m)


def orbits(run):
    """FR : Classer localement les jeux orbitaux admissibles pour chaque trace.

Chaque couple de lignes TLE distinct compte comme un jeu : un même satellite
peut en avoir plusieurs. Les temps déclarés sont interprétés comme UTC, sans
qualification de l'horloge. Une recherche grossière puis fine couvre seulement
les bornes fixées. Les écarts transversaux et orientations classent des hypothèses,
sans probabilité d'identité. Aucune réponse attendue ne choisit les noms recherchés.
EN: Locally rank eligible orbital element sets for each trace. Each distinct
TLE line pair counts as one set; a satellite may have several. Declared times
are interpreted as UTC without qualifying the clock. Coarse then fine search
covers only fixed bounds. Cross-track offsets and orientations rank hypotheses,
not identity probabilities. No expected answer selects the searched names."""
    rows = frames(run)
    write(run / 'orbit-checks.json', checks())
    receipt = read(run / 'reference-receipt.json')
    if digest(run / 'references/catalogue.json') != receipt['catalogue_sha256']:
        raise ValueError('Catalogue modifié depuis sa réception.')
    catalog = read(run / 'references/catalogue.json')
    unique = {}
    for row in catalog['rows']:
        unique.setdefault((row['satellite_id'], row['tle_line1'], row['tle_line2']), row)
    # FR : L'âge admissible est comparé à la première pose, en jours.
    # EN: Element-set eligibility uses age relative to the first frame, in days.
    epoch0 = Time(rows[0]['date_obs'], scale='utc')
    records, satellites, excluded = [], [], dict(parse_error=0, epoch_more_than_seven_days=0)
    for row in unique.values():
        try:
            satellite = Satrec.twoline2rv(row['tle_line1'], row['tle_line2'])
        except (ValueError, TypeError):
            excluded['parse_error'] += 1
            continue
        if abs(epoch0.jd - satellite.jdsatepoch - satellite.jdsatepochF) > 7:
            excluded['epoch_more_than_seven_days'] += 1
            continue
        records.append(row)
        satellites.append(satellite)
    if not satellites:
        raise ValueError('Aucun élément orbital admissible.')
    site = height(run)
    results = []
    for trace in read(run / 'measurements.json')['traces']:
        epoch = Time(trace['date_obs'], scale='utc')
        endpoints = SkyCoord([p['ra_deg'] for p in trace['sky_endpoints']] * u.deg,
                            [p['dec_deg'] for p in trace['sky_endpoints']] * u.deg, frame='icrs')
        center = SkyCoord(ra=endpoints.ra.mean(), dec=endpoints.dec.mean(), frame='icrs')
        # FR : Échantillons grossiers à -10, 0, 10 et 20 s ; proximité de 10 degrés.
        # EN: Coarse samples use -10, 0, 10 and 20 s, with a 10-degree proximity gate.
        coarse_t = epoch + np.array([-10, 0, 10, 20]) * u.s
        aa, error = altaz(satellites, coarse_t, site)
        field = center.transform_to(AltAz(obstime=coarse_t, location=site, pressure=0 * u.hPa))
        distance = aa.separation(field).deg
        selected = np.flatnonzero(np.any((error == 0) & (aa.alt.deg > 0)
                                  & np.isfinite(distance) & (distance < 10), axis=1))
        # FR : Puis 301 temps espacés de 0,1 s, sans élargissement automatique.
        # EN: Then use 301 times spaced by 0.1 s, without automatic range expansion.
        offsets = np.linspace(-10, 20, 301)
        times = epoch + offsets * u.s
        ranked = []
        error_counts = {str(int(code)): int((error == code).sum()) for code in np.unique(error) if code}
        fine_error_counts = {}
        if len(selected):
            aa, error = altaz([satellites[i] for i in selected], times, site)
            fine_error_counts = {str(int(code)): int((error == code).sum()) for code in np.unique(error) if code}
            angular = SkyCoord(az=aa.az, alt=aa.alt,
                       frame=AltAz(obstime=times, location=site, pressure=0 * u.hPa)).icrs
            tangent = angular.transform_to(SkyOffsetFrame(origin=center))
            xy = np.stack([tangent.lon.deg, tangent.lat.deg], axis=-1)
            reference = endpoints.transform_to(SkyOffsetFrame(origin=center))
            a = np.array([reference.lon.deg[0], reference.lat.deg[0]])
            b = np.array([reference.lon.deg[1], reference.lat.deg[1]])
            length = np.linalg.norm(b - a)
            unit = (b - a) / length
            for k, index in enumerate(selected):
                delta = xy[k] - a
                # FR : along est une fraction du segment ; cross devient une seconde d'arc.
                # EN: along is a segment fraction; cross is converted to arcseconds.
                along = delta @ unit / length
                cross = (delta[:, 0] * unit[1] - delta[:, 1] * unit[0]) * 3600
                valid = (error[k] == 0) & np.isfinite(xy[k]).all(axis=1) & (aa.alt.deg[k] > 0) & (along >= 0) & (along <= 1)
                if valid.sum() < 3:
                    continue
                j = np.argmin(np.where(valid, abs(cross), np.inf))
                gradient = np.gradient(xy[k], offsets, axis=0)
                speed = np.linalg.norm(gradient[j])
                # FR : La valeur absolue ignore le sens de parcours de la ligne.
                # EN: Absolute projection makes line orientation insensitive to direction.
                angle = float(np.rad2deg(np.arccos(np.clip(abs(gradient[j] @ unit) / max(speed, 1e-20), 0, 1))))
                row = records[index]
                # FR : valid filtre les écarts classés ; l'intervalle reçoit toute la série along.
                # EN: valid filters ranked offsets; the interval receives the whole along series.
                ranked.append(dict(norad_id=row['satellite_id'], name=row['satellite_name'], source=row['data_source'],
                    median_cross_track_arcsec=float(np.median(abs(cross[valid]))),
                    minimum_cross_track_arcsec=float(abs(cross[j])), orientation_difference_degrees=angle,
                    orbital_element_age_days=float(abs(epoch.jd - satellites[index].jdsatepoch - satellites[index].jdsatepochF)),
                    time_compatibility=compatible_intervals(offsets, along, trace['exptime']),
                    tle_sha256=hashlib.sha256((row['tle_line1']+'\n'+row['tle_line2']).encode()).hexdigest(),
                    status='ranked_hypothesis_not_confirmed'))
        # FR : Trier tous les jeux retenus, sans transformer le rang en certitude.
        # EN: Sort every retained set without treating rank as certainty.
        ranked.sort(key=lambda r: (r['median_cross_track_arcsec'], r['orientation_difference_degrees']))
        results.append(dict(frame_id=trace['frame_id'], ranked_hypotheses=ranked,
              fine_orbital_sets=len(selected), coarse_sgp4_errors=error_counts,
              fine_sgp4_errors=fine_error_counts, identity_confirmed=False))
        print(trace['frame_id'], ' : ', [(r['name'], round(r['median_cross_track_arcsec'], 2)) for r in ranked[:2]], flush=True)
    write(run / 'orbital-results.json', dict(results=results, unique_element_sets=len(unique),
          eligible_element_sets=len(satellites), excluded=excluded, all_eligible_names_searched=True,
          expected_answers_read=False, clock_qualified=False, large_archive_started=False))
    return dict(traces=4, eligible_element_sets=len(satellites), expected_answers_read=False)
