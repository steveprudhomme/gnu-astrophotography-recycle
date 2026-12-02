# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# FR : Copie de lecture de examples/make_archive_demo.py ; ne pas exécuter ni importer.
# EN: Reading-only copy of examples/make_archive_demo.py; do not execute or import.
# Les originaux restent dans examples/ / Runtime originals remain in examples/.
"""FR : Copie de lecture ; fabriquer deux séances fictives, réponses séparées.

Ne pas exécuter ou importer cette copie documentaire. L'original reste dans
examples/make_archive_demo.py. Les positions (x, y) sont en pixels natifs à
partir de zéro ; les tableaux utilisent [y, x]. Les temps et en-têtes sont
inventés. Les intensités du modèle ne sont pas des magnitudes calibrées.

Chaque séance utilise une graine aléatoire distincte, avec la même recette.
Les pixels, dates et objets sont inventés. Ils ne simulent pas toutes les
conditions du Seestar et ne mesurent pas sa sensibilité réelle.
La vérité est le fichier des positions ajoutées ; le détecteur ne le reçoit pas.

EN: Reading-only copy; do not execute or import this documentation file. The
original is examples/make_archive_demo.py. Positions use zero-based native
(x, y) pixels; arrays use [y, x]. Times and headers are invented. Model intensities
are not calibrated magnitudes. Generate separately seeded sessions before analysis.
Both use the same recipe. Pixels, dates and objects are invented, without a
complete Seestar instrument model or a claim of real detection sensitivity.
The injected-position truth file is kept separate from detector inputs.
"""
import argparse
from datetime import datetime, timedelta
import json
from pathlib import Path
import sys

# FR : Dans la recette originale, ce chemin choisit les sources du dépôt concerné.
# EN: In the original recipe, this path selects that checkout's sources.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))

from astropy.io import fits
import numpy as np

from gar.astrometry import local_path
from gar.workset import digest


# FR : Garder cette recette et ses graines fixes après examen des résultats.
# Les vitesses ci-dessous sont des pixels natifs par seconde fictive.
# EN: Keep this recipe and its seeds fixed after inspecting results.
# Velocities below are native pixels per fictional second.
RECIPE = dict(frame_count=20, shape=[400, 400], noise_sigma_adu=2., background_adu=100.,
              star_count=100, star_sigma_pixels=2.5,
              point_velocity=[.06, .02], diffuse_velocity=[.04, -.02],
              faint_velocity=[-.04, .04], point_peak_adu=100., diffuse_peak_adu=35.,
              faint_peak_adu=3., diffuse_sigma_pixels=5.5, streak_frame_index=10,
              streak_length_pixels=65., streak_sigma_pixels=1.2,
              seed_development=2026111801, seed_reserved=2026111802)


def _save(path, value):
    """FR : Écrire le JSON en refusant les nombres non finis.

    EN: Write JSON while refusing non-finite numeric values.
    """
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')


def make(output, base=None):
    """FR : Générer les images et réponses avant tout appel au détecteur.

    Un dossier de sortie nouveau évite d'écraser une génération précédente.
    Les deux jeux changent de bruit et d'étoiles, pas de famille de scénarios.
    Le premier sert au développement, le second à l'essai réservé avec la même
    recette. Ils ne représentent pas toutes les conditions d'un véritable ciel.

    EN: Generate all pixels and answers before invoking the detector.
    A new output directory preserves earlier runs. The two sets vary noise
    and stars, not the family of simulated scenarios.
    development and reserved separate development from the held-out trial under
    the same recipe; these sets do not represent every real observing condition.
    """
    base = ROOT/'local' if base is None else Path(base)
    output = local_path(output, base)
    output.mkdir(parents=True, exist_ok=False)
    yy, xx = np.mgrid[:400, :400]
    yy, xx = yy.astype(float), xx.astype(float)
    # FR : Vingt instants à cadence variable, exprimés en secondes fictives.
    # EN: Twenty nonuniform sample times, expressed in fictitious seconds.
    times = np.r_[0., np.cumsum([31., 34., 33., 36., 32., 35., 37., 33., 31., 36.,
                               34., 35., 32., 37., 33., 31., 36., 34., 35.])]
    products = {}
    for split, seed in [('development', RECIPE['seed_development']), ('reserved', RECIPE['seed_reserved'])]:
        folder = output/split
        (folder/'copies').mkdir(parents=True)
        # FR : La graine fixe permet de refaire ce jeu, pas de choisir une version
        # plus favorable après avoir examiné les candidats.
        # EN: A fixed seed reproduces the set; do not select a more favourable
        # seed after inspecting candidates.
        rng = np.random.default_rng(seed)
        starts = {'point': np.array([75., 82.]), 'diffuse': np.array([245., 265.]),
                  'faint': np.array([285., 90.])}
        # FR : L'exercice écarte les étoiles des trajets ajoutés. Il ne teste
        # donc pas toutes les confusions d'un mobile passant près d'une étoile.
        # EN: Stars are kept away from injected tracks. This exercise does not
        # cover every confusion caused by a moving source near a star.
        stars = []
        for _ in range(100000):
            if len(stars) == RECIPE['star_count']:
                break
            position = rng.uniform(30, 370, 2)
            if stars and min(np.linalg.norm(position-np.array(s[:2])) for s in stars) < 22:
                continue
            if any(min(np.linalg.norm(position-(start+np.array(RECIPE[kind+'_velocity'])*t))
                       for t in times) < (35 if kind == 'diffuse' else 22)
                   for kind, start in starts.items()):
                continue
            stars.append((*position, rng.uniform(160, 500)))
        if len(stars) != RECIPE['star_count']:
            raise ValueError('Placement fictif impossible ; ne pas changer la graine après analyse.')
        inventory, entries, truth = [], [], []
        start_date = datetime(2025, 1, 1 if split == 'development' else 2)
        for k, t in enumerate(times):
            # FR : R transforme un point du repère commun vers la pose native.
            # La translation centre la rotation puis ajoute une dérive.
            # EN: R maps common-reference points into the native frame.
            # Translation rotates about the image center and adds a drift.
            # FR : L'angle est en radians ; la dérive est en pixels natifs par
            # seconde fictive. Ce mouvement de champ est une géométrie inventée.
            # EN: Angle uses radians; drift uses native pixels per fictitious
            # second. This field motion is invented geometry.
            angle = .00001*t
            rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
            translation = np.array([199.5, 199.5])-rotation@np.array([199.5, 199.5])+[.002*t, .001*t]
            image = np.full((400, 400), RECIPE['background_adu'])
            for x, y, peak in stars:
                position = rotation@np.array([x, y])+translation
                image += peak*np.exp(-((xx-position[0])**2+(yy-position[1])**2)/(2*2.5**2))
            objects = []
            for kind, start in starts.items():
                # FR : Le mobile avance d'abord dans le repère commun ; la
                # même géométrie que les étoiles le place dans l'image native.
                # EN: Move the object in the common frame first, then apply
                # the same reference-to-native geometry as for the stars.
                p = rotation@(start+np.array(RECIPE[kind+'_velocity'])*t)+translation
                sigma = RECIPE['diffuse_sigma_pixels'] if kind == 'diffuse' else 2.5
                image += RECIPE[kind+'_peak_adu']*np.exp(-((xx-p[0])**2+(yy-p[1])**2)/(2*sigma**2))
                objects.append(dict(object_id=kind, kind=kind, x=float(p[0]), y=float(p[1]),
                                    nominal_sigma_pixels=sigma))
            if k == RECIPE['streak_frame_index']:
                # FR : Cette traînée existe dans une seule pose. Ses axes
                # mesurent la distance le long du segment et sa largeur.
                # EN: This streak exists in one frame only. Its coordinates
                # measure distance along the segment and across its width.
                theta = .6
                center = np.array([160., 200.])
                dx, dy = xx-center[0], yy-center[1]
                along, cross = dx*np.cos(theta)+dy*np.sin(theta), -dx*np.sin(theta)+dy*np.cos(theta)
                image += 70*np.exp(-cross**2/(2*RECIPE['streak_sigma_pixels']**2))*(np.abs(along) < RECIPE['streak_length_pixels']/2)
                objects.append(dict(object_id='streak', kind='streak', x=160., y=200.,
                                    length_pixels=RECIPE['streak_length_pixels'], angle_radians=theta))
            # FR : Le bruit ajouté est gaussien, sans modèle complet de photons
            # ou de capteur. Les formes sont des profils idéalisés.
            # EN: Added noise is Gaussian, without a complete photon or sensor
            # model. Source shapes are idealised profiles.
            image += rng.normal(0, RECIPE['noise_sigma_adu'], image.shape)
            header = fits.Header(dict(GARSYNTH=True, OBJECT='Invented archive '+split,
                INSTRUME='Fictional instrument', FILTER='SIMULATED', EXPTIME=10.))
            # FR : DATE-OBS et EXPTIME sont des déclarations fictives. Le profil
            # mobile est placé à t, sans intégration physique du déplacement sur
            # l'exposition déclarée. Aucune horloge instrumentale n'est évaluée.
            # EN: DATE-OBS and EXPTIME are fictional declarations. Moving-source
            # profiles are placed at t, without physically integrating their
            # motion over the declared exposure. No instrument clock is assessed.
            header['DATE-OBS'] = (start_date+timedelta(seconds=float(t))).isoformat()
            name = f'frame-{k:03d}.fit'
            copy = folder/'copies'/name
            fits.writeto(copy, image.astype('float32'), header)
            # FR : source_id est une étiquette déclarée, pas un autre FITS à ouvrir.
            # EN: source_id is a declared identifier, not another FITS file to open.
            source_id = str(folder/'invented-identifiers'/name)
            inventory.append(dict(path=source_id, group=split, status='header_read', kind='individual_candidate',
                **{'DATE-OBS': header['DATE-OBS'], 'NAXIS': 2, 'NAXIS1': 400, 'NAXIS2': 400,
                   'EXPTIME': 10., 'OBJECT': header['OBJECT'], 'INSTRUME': header['INSTRUME'], 'FILTER': 'SIMULATED'}))
            entries.append(dict(source=source_id, local_copy='copies/'+name, sha256_copy=digest(copy),
                hdus=[dict(hdu_index=0, cards=[dict(keyword=card.keyword, value=card.value)
                                              for card in header.cards])]))
            truth.append(dict(frame_index=k, file=name, time_seconds=float(t), objects=objects))
        # FR : Le manifeste des copies et l'inventaire suffisent au détecteur.
        # Les réponses restent dans un fichier distinct pour un bilan ultérieur.
        # EN: The detector receives only the inventory and copy manifest.
        # Keep answers in a separate file for subsequent evaluation.
        _save(folder/'inventory.json', inventory)
        _save(folder/'workset.json', dict(workset_schema_version='1.0', success=True, files=entries))
        _save(folder/'truth.json', dict(synthetic=True, split=split, recipe=RECIPE,
                                      frames=truth, not_used_by_detector=True))
        products[split] = dict(inventory=str(folder/'inventory.json'), workset=str(folder/'workset.json'),
                               truth=str(folder/'truth.json'))
    _save(output/'recipe.json', dict(synthetic=True, recipe=RECIPE, products=products,
                                    frozen_before_analysis=True))
    return products


def run(output, base=None, *, exploratory=False, deep=False, gallery_limit=12):
    """FR : Analyser les jeux figés, puis créer un échantillon visuel explicite.

    Les options choisissent les profils avant le traitement. La limite de
    médias réduit les images produites, pas le registre des propositions.
    Une proposition reste un candidat à vérifier, jamais une découverte.
    exploratory autorise le mode de recalage faible déjà séparé ; deep active
    une grille bornée d'addition décalée. Aucun réglage n'est choisi à partir
    des réponses. Une fiche différée ne signifie pas un candidat supprimé.

    EN: Analyse the frozen sets, then create an explicit visual sample.
    Options select profiles before processing. The media limit reduces rendered
    images, not the proposal ledger. A candidate is not a discovery.
    exploratory selects the existing separate weak-registration mode; deep
    enables a bounded shift-and-stack grid. Known answers do not select settings.
    Deferred media do not mean a candidate was discarded.
    """
    if type(gallery_limit) is not int or gallery_limit < 1:
        raise ValueError('Le nombre de fiches visuelles doit être un entier positif.')
    base = ROOT/'local' if base is None else Path(base)
    products = make(output, base)
    from gar.archive_survey import run_archive_survey
    from gar.archive_processing import process_window, process_window_exploratory
    from gar.archive_gallery import write_archive_gallery
    detector = process_window_exploratory if exploratory else process_window
    if deep:
        from gar.archive_processing import process_window_deep, process_window_exploratory_deep
        detector = process_window_exploratory_deep if exploratory else process_window_deep
    summaries = {}
    for split, paths in products.items():
        folder = Path(paths['inventory']).parent
        result = run_archive_survey(paths['inventory'], [paths['workset']], folder/'analysis', base, detector=detector)
        # FR : Étiquette de provenance pour ces pixels fabriqués ici.
        # EN: Provenance label for the fictional pixels generated here.
        # FR : Cette balise décrit les pixels que la recette vient de fabriquer ;
        # elle ne change ni leurs détections ni les règles du moteur.
        # EN: This label describes pixels just generated by the recipe; it does
        # not change their detections or search rules.
        result['input_kind'] = 'synthetic_demo'
        gallery = write_archive_gallery(result, folder/'gallery', base, media_limit=gallery_limit)
        selection = {key: gallery[key] for key in ('candidate_count', 'rendered_candidate_count',
                     'deferred_candidate_count', 'selection_rule', 'selected_candidate_ids')}
        summaries[split] = dict(summary=result['summary'], gallery_selection=selection)
    _save(Path(output)/'demonstration-summary.json', summaries)
    return summaries


if __name__ == '__main__':
    # FR : Dans l'original, --run génère puis analyse ; sans --run, génération seule.
    # Lire les copies commentées n'autorise ni leur exécution ni un nouvel essai réel.
    # EN: In the original, --run generates then analyses; otherwise generate only.
    # Reading annotated copies authorises neither executing them nor a real-data trial.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--run', action='store_true', help='Analyser après génération des deux jeux figés.')
    parser.add_argument('--exploratory', action='store_true', help='Mode exploratoire distinct, avec refus strict conservé.')
    parser.add_argument('--deep', action='store_true', help='Activer explicitement le profil collectif de décalage-addition.')
    parser.add_argument('--gallery-limit', type=int, default=12,
                        help='Échantillon visuel explicite ; tous les candidats restent dans le rapport (défaut : 12).')
    args = parser.parse_args()
    report = run(args.output, exploratory=args.exploratory, deep=args.deep,
                 gallery_limit=args.gallery_limit) if args.run else make(args.output)
    print(json.dumps(report, ensure_ascii=False, indent=2))
