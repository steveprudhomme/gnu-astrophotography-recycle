# Lire le code conservé avec des explications FR/EN

[English version](../en/code-bilingue/README.md).

Les quatre premiers fichiers Python sont des **copies de lecture de moteurs gelés**. Trente-deux copies d’exemples les complètent ci-dessous.
Leurs commentaires et docstrings sont bilingues. L'application importe toujours les fichiers originaux dans `src/gar/`.
Ne pas exécuter, importer ou recopier ces fichiers sur les originaux pour faire l'exercice.

| Original exécuté et conservé | Copie expliquée |
|---|---|
| [registration.py](../../src/gar/registration.py) | [registration.py](registration.py) |
| [moving.py](../../src/gar/moving.py) | [moving.py](moving.py) |
| [moving_reports.py](../../src/gar/moving_reports.py) | [moving_reports.py](moving_reports.py) |
| [slow_moving.py](../../src/gar/slow_moving.py) | [slow_moving.py](slow_moving.py) |

Des recettes historiques vérifient l'empreinte exacte des originaux.
Même un commentaire différent les ferait refuser. Le premier essai de cette révision l'a confirmé.
Les originaux sont donc restaurés à l'octet près. Leurs empreintes de référence restent inchangées.

L'[index des correspondances](annotation-index.json) conserve les chemins, empreintes et vérifications.
Les instructions sont identiques entre chaque original et sa copie après retrait des docstrings pour la comparaison.
Cette preuve protège les calculs écrits ; elle ne constitue pas une validation scientifique indépendante.

Commencer par le rôle du module. Lire ensuite les entrées, unités, étapes, refus et limites de chaque fonction.
Les noms Python et chaînes des rapports restent ceux des originaux ; l'interface complète n'est pas encore traduite.
Le [guide de révision](../REVUE-CODE-BILINGUE.md) explique la méthode et ses limites.
Les anciens résultats et recettes restent conservés, avec la version exacte de leur code.

## Huit recettes conservées

Une recette est un programme qui enchaîne des étapes. Ces originaux ne sont pas modifiés. Leurs copies expliquent les entrées, unités, contrôles et limites en français et en anglais.

| Original conservé | Copie de lecture | Rôle |
|---|---|---|
| [run_seestar_pilot.py](../../examples/run_seestar_pilot.py) | [FR/EN](examples/run_seestar_pilot.py) | Pilote et contrôles de série |
| [make_archive_demo.py](../../examples/make_archive_demo.py) | [FR/EN](examples/make_archive_demo.py) | Fabriquer un atelier fictif |
| [prepare_archive_pilot.py](../../examples/prepare_archive_pilot.py) | [FR/EN](examples/prepare_archive_pilot.py) | Préparer le lot local sans détection |
| [prepare_seestar_series.py](../../examples/prepare_seestar_series.py) | [FR/EN](examples/prepare_seestar_series.py) | Fixer une sélection de série |
| [copy_survey_worksets.py](../../examples/copy_survey_worksets.py) | [FR/EN](examples/copy_survey_worksets.py) | Copies choisies depuis un manifeste |
| [reproduce_series34.py](../../examples/reproduce_series34.py) | [FR/EN](examples/reproduce_series34.py) | Choisir une phase de reproduction |
| [satellite_recipe/orbit.py](../../examples/satellite_recipe/orbit.py) | [FR/EN](examples/satellite_recipe/orbit.py) | Calcul orbital conditionnel et contrôles |
| [satellite_recipe/pipeline.py](../../examples/satellite_recipe/pipeline.py) | [FR/EN](examples/satellite_recipe/pipeline.py) | Enchaîner les phases et leurs preuves |

Ne pas exécuter ou importer ces copies. Utiliser une recette originale seulement dans ses consignes et autorisations documentées. Lire sa copie n’autorise ni téléchargement ni accès aux observations.
Chaque nouvelle entrée de l’index indique son commit source. Le commit initial de l’index décrit les quatre premiers moteurs.
L’application reste en `0.17.0-alpha.3` ; ce lot de lecture ne change aucune méthode scientifique ou source exécutée.

## Huit exemples supplémentaires

Ces copies expliquent unités, contrôles, refus et limites. Les trente-six paires source/copie sont contrôlées par le même index.

| Original conservé | Copie de lecture | Rôle |
|---|---|---|
| [satellite_recipe/__init__.py](../../examples/satellite_recipe/__init__.py) | [FR/EN](examples/satellite_recipe/__init__.py) | Rôle du paquet de reproduction |
| [satellite_recipe/imaging.py](../../examples/satellite_recipe/imaging.py) | [FR/EN](examples/satellite_recipe/imaging.py) | Mesures de lignes et pixels natifs ou réduits |
| [satellite_recipe/report.py](../../examples/satellite_recipe/report.py) | [FR/EN](examples/satellite_recipe/report.py) | Tableaux, figures et hypothèses non confirmées |
| [check_gallery_integrity.py](../../examples/check_gallery_integrity.py) | [FR/EN](examples/check_gallery_integrity.py) | Empreintes avant sortie de galerie |
| [check_archive_provenance.py](../../examples/check_archive_provenance.py) | [FR/EN](examples/check_archive_provenance.py) | Provenance explicite des copies |
| [check_archive_load_budget.py](../../examples/check_archive_load_budget.py) | [FR/EN](examples/check_archive_load_budget.py) | Estimation de chargement et refus |
| [check_short_passage_coverage.py](../../examples/check_short_passage_coverage.py) | [FR/EN](examples/check_short_passage_coverage.py) | Domaine temporel et passages courts |
| [seestar_survey.py](../../examples/seestar_survey.py) | [FR/EN](examples/seestar_survey.py) | Fenêtres sélectionnées et états conservés |

Les huit copies du lot C contiennent 24 docstrings bilingues. Une docstring est un texte explicatif attaché à un module ou une fonction Python.
Chaque original reste intact. Ne pas lancer les copies de lecture. Leur contrôle compare les textes sans exécuter les recettes.
Deux questions historiques sur le bruit local et la réussite de l’optimisation figurent dans ROADMAP sous RC-F3. Leur impact réel est inconnu ; aucune correction appliquée ici.

## Huit ateliers fictifs à lire

Ces huit copies du lot D expliquent les générateurs des premiers exercices. Un générateur construit des données inventées.
Les originaux restent ceux du commit `ac1ee001dd4eb62f7711829313cf3c41873b2032`.

| Original conservé | Copie de lecture | Rôle |
|---|---|---|
| [make_demo.py](../../examples/make_demo.py) | [FR/EN](examples/make_demo.py) | Formes FITS, doublon et HDU |
| [make_sessions_demo.py](../../examples/make_sessions_demo.py) | [FR/EN](examples/make_sessions_demo.py) | Dates et configurations pour les séances |
| [make_workset_demo.py](../../examples/make_workset_demo.py) | [FR/EN](examples/make_workset_demo.py) | Sélection explicite et empreintes de trois fichiers |
| [make_wcs_demo.py](../../examples/make_wcs_demo.py) | [FR/EN](examples/make_wcs_demo.py) | Déclarations WCS complètes ou incomplètes |
| [make_astrometry_demo.py](../../examples/make_astrometry_demo.py) | [FR/EN](examples/make_astrometry_demo.py) | Catalogue fictif et biais nominal de 0,5 seconde d’arc |
| [make_registration_demo.py](../../examples/make_registration_demo.py) | [FR/EN](examples/make_registration_demo.py) | Positions, rotations et copies fictives |
| [make_gaia_frames_demo.py](../../examples/make_gaia_frames_demo.py) | [FR/EN](examples/make_gaia_frames_demo.py) | Catalogue de forme Gaia, sans téléchargement |
| [make_timing_demo.py](../../examples/make_timing_demo.py) | [FR/EN](examples/make_timing_demo.py) | Dates déclarées, contradictions et inconnues |

Commencer par le rôle du module, puis lire les unités, les décisions et les limites.
Un module est un fichier Python ; une fonction rassemble des instructions sous un nom.
Les dates et catalogues de ces ateliers sont fictifs. Aucun catalogue Gaia ou FITS personnel n’est nécessaire pour cette lecture.
Les copies contiennent 16 docstrings bilingues. Les 36 paires de l’index gardent les mêmes instructions après retrait des docstrings.
Ne pas importer ou exécuter les copies : ce contrôle lit leur texte. Il ne teste pas la compréhension d’un enfant ou une méthode scientifique.
Si une empreinte diffère, conserver le message et vérifier la version ; ne pas remplacer la référence pour faire passer le contrôle.
Les autres exemples et tests restent à revoir par lots. Ces huit copies ne rendent pas tout le projet déjà commenté en deux langues.

## Huit ateliers de temps et de détection

Ces copies du lot E gardent les instructions du commit `f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda`.
Un générateur peut aussi appeler des contrôles : lire la fonction entière avant de conclure à son rôle.

| Original conservé | Copie de lecture | Rôle |
|---|---|---|
| [make_time_evidence_demo.py](../../examples/make_time_evidence_demo.py) | [FR/EN](examples/make_time_evidence_demo.py) | Déclarations et contradictions temporelles fictives |
| [make_series_demo.py](../../examples/make_series_demo.py) | [FR/EN](examples/make_series_demo.py) | Douze poses avec dérive du champ |
| [make_seestar_pilot_demo.py](../../examples/make_seestar_pilot_demo.py) | [FR/EN](examples/make_seestar_pilot_demo.py) | Inventaire, copies et audit du pilote fictif |
| [make_moving_demo.py](../../examples/make_moving_demo.py) | [FR/EN](examples/make_moving_demo.py) | Grille commune, cas jitter et réponses séparées |
| [make_slow_motion_demo.py](../../examples/make_slow_motion_demo.py) | [FR/EN](examples/make_slow_motion_demo.py) | Fonds longs, recalage et recherche de référence |
| [make_asymmetric_slow_demo.py](../../examples/make_asymmetric_slow_demo.py) | [FR/EN](examples/make_asymmetric_slow_demo.py) | Fonds irréguliers et contrôle géométrique |
| [make_detector_trace_demo.py](../../examples/make_detector_trace_demo.py) | [FR/EN](examples/make_detector_trace_demo.py) | Plans réduits pour lire les portes du détecteur |
| [make_peak_absence_demo.py](../../examples/make_peak_absence_demo.py) | [FR/EN](examples/make_peak_absence_demo.py) | Plans réduits pour expliquer les maxima |

Ces huit copies ajoutent 27 docstrings FR/EN. Les 36 paires sont indexées ; les autres sources restent à revoir.
Les deux ateliers lents préparent aussi un bilan de recalage et une recherche sur leurs fonds fictifs, avec refus conservés.
Les ateliers de traces gardent des plans réduits et des réponses natives séparées. Une réponse connue n’est pas une détection.
Ne pas importer ou exécuter les copies. Le contrôle AST lit du texte ; il ne rejoue pas ces calculs.
Une preuve de fidélité des instructions ne démontre ni sensibilité, ni indépendance statistique, ni compréhension par un enfant.
