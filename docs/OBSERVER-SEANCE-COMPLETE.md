# Observer une séance complète sans inventer de candidat

[English version](en/OBSERVER-SEANCE-COMPLETE.md).

**But.** Retrouver toutes les copies d’une séance dans un inventaire, puis lire huit époques choisies avant les images.
Cette étape T1-S1 prépare une future mesure du mouvement d’une condensation.
Elle ne mesure encore ni son centre, ni son déplacement ou sa vitesse, et n’établit aucune identité astronomique.
Le plan `7450b900552b70d8a68b16ec20e9444ec09e1862` précède le code et les nouvelles lectures de pixels.

Imagine un carnet contenant toutes les photos d’une séance.
Nous vérifions d’abord que les copies correspondent exactement à sa liste.
Nous prenons ensuite huit repères dans l’ordre des photos, du début à la fin.
Une photo difficile ne disparaît pas parce que son alignement échoue.

Ce parcours vise les personnes débutantes, dès 10 ans, avec de l’aide pour préparer les outils.
Cet objectif ne constitue ni niveau scolaire vérifié, essai enfant ou certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) précisent ces distinctions.

![Schéma conceptuel bilingue entièrement fictif : réconcilier 24 poses, fixer huit indices, conserver les vues et les refus, lire une planche et son GIF sans mesurer de mouvement](images/schema-seance-complete.svg)

**Lire sans image.** Le dessin utilise 24 poses inventées.
Dans une numérotation commençant à 1, les poses choisies sont 1, 4, 8, 11, 14, 17, 21 et 24.
Les huit vues brutes restent représentées.
La première pose sert de référence identité ; ce n’est pas un contrôle de recalage mesuré.
Un alignement refusé reçoit un panneau explicatif à la même époque.
Le GIF et la planche fixe contiennent les mêmes huit époques.
Ce schéma explique une méthode ; il ne représente ni photo, capture d’écran ou résultat réel.

## 1. Comprendre les mots

| Mot | Sens dans ce parcours |
|---|---|
| Pose | Image individuelle prise pendant une exposition |
| Séance | Groupe de poses selon la cible, la configuration et les dates déclarées |
| Inventaire | Liste des fichiers et de leurs renseignements |
| Workset | Lot de copies locales avec leur rapport de provenance |
| Réconcilier | Vérifier que la liste attendue et les copies correspondent, sans omission cachée |
| Époque | Une pose choisie pour représenter un endroit dans la liste chronologique |
| Empreinte SHA-256 | Code calculé depuis le contenu d’un fichier pour en vérifier l’intégrité |
| Recalage | Calcul qui place les étoiles dans le repère d’une pose de référence |
| Étoile de contrôle | Étoile réservée pour vérifier le recalage, sans participer à son ajustement |
| Pixel natif | Case de l’image d’origine ; les résidus de recalage utilisent ces unités |
| Interpolation | Calcul de valeurs pour afficher l’image dans un autre repère |

« Complète » signifie ici complète **relativement à l’inventaire fourni**.
Cela ne démontre pas que l’inventaire contient toutes les observations physiques de l’archive.
Vérifier toutes les copies ne signifie pas analyser les pixels de chaque pose.
Seules les huit époques prédéfinies sont décodées pour ce parcours.

## 2. Préparer les outils et les sorties

Suivre le [parcours de démarrage](DEMARRER-DE-ZERO.md) avec les outils de figures déjà installés.
Il faut Python, NumPy, Astropy, SciPy et les outils graphiques de l’environnement préparé du projet.
Ouvrir PowerShell **à la racine de la copie du projet** utilisée pour l’exercice.
Le script emploie les sources de cette copie ; il ne remplace pas les moteurs historiques.

Les arguments `--inventory`, `--workset` et `--output` doivent viser le dossier `local/` de cette racine.
Choisir une destination encore inexistante. Conserver les essais précédents.
Les liens, jonctions et chemins qui sortent de ce périmètre sont refusés avant leur lecture.
Le programme ne consulte pas les chemins historiques des supports sources.

Les contrôles de ressources précèdent les pixels :

- estimation de huit plans float64 par pose, limitée à 256 Mio ;
- réserve disque de 3 Gio, avec une provision supplémentaire de 512 Mio pour la sortie ;
- mémoire physique disponible suffisante pour l’estimation et une réserve de 1 Gio ;
- refus d’une ressource inconnue, puis nouvelle vérification avant le rendu.

Un Mio vaut 1 048 576 octets. Un Gio vaut 1 024 Mio.
Ces estimations et réserves ne garantissent pas un pic mémoire maximal du processus.
La surveillance de l’essai réel appartient au coordinateur ; elle ne qualifie pas les résultats scientifiques.

## 3. Fabriquer l’exercice entièrement fictif

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --make-demo local/seance-fictive
$LASTEXITCODE
```

Le complément `af83be737667f3231c87b4db5031285d8ab875b2` précède cette fabrique publique.
La commande crée 24 FITS entièrement fictifs de 512 × 512 pixels, espacés de 120 secondes inventées.
Aucun mobile n’est ajouté. Les positions d’étoiles et les pixels ne proviennent pas d’observations privées.
Les fonctions originales de fabrication sont réutilisées sans modifier leurs sources.

**Vérifier :** le dossier contient `inventory.json`, `workset.json` et les copies fictives.
`$LASTEXITCODE` doit donner `0` lorsque la fabrication est terminée.
L’exercice demande une nouvelle destination ; il ne remplace pas un ancien essai.

## 4. Observer la séance inventée

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --inventory local/seance-fictive/inventory.json --workset local/seance-fictive/workset.json --source-root-label Z:/fictional-archive --output local/seance-fictive-observation
$LASTEXITCODE
```

`--source-root-label Z:/fictional-archive` donne une étiquette lexicale à l’origine inventée.
« Lexicale » signifie que le programme compare du texte de chemin ; il ne visite pas un disque `Z:`.
Cette option n’autorise aucune lecture de support source.

Le programme réconcilie les copies avec l’inventaire avant les pixels.
Il groupe par cible, configuration, date déclarée et interruption de plus de 1800 secondes.
Il choisit la séance admissible de plus grande durée ; une égalité est départagée par clé triée.
Les empreintes et en-têtes primaires 2D ordinaires de toutes les copies choisies sont vérifiés avant le décodage.
Il lit ensuite les huit époques fixées, une à la fois, puis recontrôle les ressources et les entrées.

**Lire :** ouvrir `observation.json` et `epochs.csv` dans `local/seance-fictive-observation`.
Le premier conserve couverture, provenance, contrôles et états ; le second facilite la lecture des huit époques.
`source_profile` conserve les sources et versions réellement importées, avec `own_checkout_imports_verified` pour le contrôle de cette copie.
`all_inputs_unchanged` récapitule l’intégrité des entrées ; lire aussi les détails par copie.
Si le rendu aboutit, les trois médias sont `first.png`, `contact-sheet.png` et `comparison.gif`.
Ouvrir d’abord la première vue, puis la planche fixe ; le GIF est facultatif.
Leur présence ne signifie pas qu’un objet mobile a été retrouvé.

| Champ du rapport | Valeur conservée | Sens |
|---|---|---|
| `input_kind` | Nature explicitement déclarée dans le rapport | Lire la provenance ; une étiquette seule ne prouve pas l’origine physique |
| `motion_measured` | `false` | Aucun déplacement de condensation mesuré |
| `automatic_search_run` | `false` | Aucune recherche automatique de mobile exécutée |
| `natural_positive_validated` | `false` | Aucun contrôle positif naturel validé |

## 5. Comprendre les huit époques

Le programme ordonne les poses par leurs temps déclarés, après les vérifications de configuration et de provenance.
Il fixe huit indices avant les pixels :

```text
floor(k*(n-1)/7+0.5), k=0..7
```

Ici, `n` est le nombre de poses de la séance ; l’indice commence à zéro.
La formule choisit des positions dans la liste, pas nécessairement des intervalles de temps égaux.
Avec 24 poses inventées, les indices sont `0, 3, 7, 10, 13, 16, 20, 23`.
Ils correspondent aux huit numéros écrits sous le schéma.
Moins de huit poses ou un doublon dans cette sélection fait refuser ce lot.

La première pose chronologique est la référence.
Son modèle identité signifie simplement « ne pas changer de repère ».
Une différence nulle avec elle-même ne constitue ni résidu de contrôle mesuré, ni preuve de précision.
Les sept autres époques possèdent chacune un résultat d’ajustement ou un refus expliqué.

## 6. Lire les contrôles et les images

Le recalage réutilise `registration.detect` et `archive_processing.fit_registration`, sans modification.
Des étoiles sont réservées avant le choix des hypothèses et l’ajustement.
Les six critères stricts restent les suivants :

| Critère | Limite |
|---|---|
| Associations d’ajustement | Au moins 20 |
| Associations de contrôle | Au moins 10 |
| Médiane des résidus de contrôle | Au plus 0,75 pixel natif |
| P95 des résidus de contrôle | Au plus 1,5 pixel natif |
| Cellules occupées de la grille 3 × 3 | Au moins six |
| Quadrants occupés | Les quatre |

Un **résidu** est l’écart entre deux positions associées après recalage.
La médiane coupe les écarts en deux groupes égaux.
Le **P95** est une valeur que 95 % des écarts ne dépassent pas.
Un modèle accepté satisfait ces critères internes ; il ne devient pas une vérité absolue.
La région de la condensation n’est pas encore exclue du recalage.
Ces contrôles n’établissent donc pas une mesure indépendante du mouvement de cette condensation.

Lorsque le décodage est disponible, chaque époque présente une vue brute et un emplacement pour la vue alignée.
Si le modèle est refusé, cet emplacement explique l’indisponibilité ; l’époque et sa vue brute restent présentes.
Il n’existe pas de repli vers un contrôle faible ni de suppression d’époque pour améliorer la présentation.
Si les pixels ou le contraste de référence sont indisponibles, le rapport conserve la raison ; certains médias peuvent manquer.

L’affichage utilise un étirement **asinh**, qui aide à lire des valeurs faibles et fortes ensemble.
Les bornes sont les percentiles 5 et 99,7 des valeurs finies non saturées de la première vue.
Ces bornes restent fixes : le contraste n’est pas adapté séparément à chaque époque.
Un affichage plus lisible n’est pas une mesure photométrique ou une calibration du capteur.
L’interpolation concerne seulement l’affichage aligné ; les mesures futures devront revenir aux pixels natifs.

La première vue mesure au plus 960 pixels de côté.
Chaque panneau mesure au plus 480 × 270 pixels ; la planche conserve huit rangées.
Le GIF possède huit vues, chacune pendant 600 millisecondes.
Une palette commune de 256 niveaux de gris est utilisée sans tramage.
Cette vitesse de lecture est artificielle ; elle ne reproduit pas les intervalles des observations.
La planche fixe donne les mêmes informations sans animation.

**Petite vérification.** Un panneau aligné indisponible autorise-t-il à enlever sa rangée ?
**Réponse.** Non. Le refus fait partie du résultat ; les huit époques restent représentées.

## 7. Garder les refus et les inconnues

Le code `0` signifie inspection complète selon les contrôles de cette recette.
Le code `2` conserve une inspection partielle ou un refus expliqué.
Le code `1` indique un refus ou une erreur globale ; des produits partiels peuvent subsister.
Une erreur d’arguments peut aussi donner `2` avec l’aide dans les messages, avant toute inspection.
Lire le rapport et les messages : un code ne remplace pas le statut de chaque époque.
Un refus strict correctement décrit peut rester dans une inspection complète de code `0`.
L’état `strict_model_refused` ne devient pas un alignement accepté.

| État d’époque | Lecture simple |
|---|---|
| `reference_identity` | Première pose utilisée comme référence, sans contrôle mesuré contre elle-même |
| `strict_model_accepted` | Les six critères stricts du modèle sont satisfaits |
| `strict_model_refused` | Le modèle ne satisfait pas les critères ; le panneau aligné est indisponible |
| `unavailable` | Une erreur ou un prérequis empêche cette observation ; lire la raison |

| Problème | Action utile |
|---|---|
| Sortie déjà présente | Choisir un nouveau nom ; conserver la sortie précédente |
| Copie manquante, ambiguë ou modifiée | Retrouver les entrées vérifiées ; ne pas recalculer une empreinte pour cacher le changement |
| Métadonnées incompatibles ou temps ambigus | Conserver le refus ; ne pas corriger un en-tête pour obtenir une séance |
| En-tête ou format hors contrat | Garder la raison ; ne pas forcer le décodage |
| Estimation ou réserve insuffisante, ressource inconnue | Garder le refus ; revoir les ressources avant une nouvelle sortie |
| Trop peu d’étoiles ou contrôles insuffisants | Lire les critères ; conserver le panneau d’indisponibilité |
| Erreur pendant l’écriture | Conserver les produits partiels ; choisir une nouvelle sortie après résolution |

Une valeur inconnue n’est pas un zéro mesuré.
Un refus de recalage ne signifie ni absence de mouvement ni absence d’objet.
Une sortie complète peut contenir des refus correctement conservés.

## 8. Ce que cette étape permet de conclure

Cette fiche est une **observation de séance**, séparée de la galerie des candidats.
Elle ne lance aucune recherche de trajectoire, addition décalée ou comparaison à un catalogue.
Elle ne crée aucun candidat et ne mesure aucun centre de condensation, déplacement ou vitesse.

Une tache visible et un nom de cible dans l’en-tête ne suffisent pas à confirmer une comète.
La référence identité n’est pas un contrôle positif mesuré.
Les temps restent déclarés ; ni UTC, géométrie absolue ou photométrie ne sont qualifiés par ces vues.
Un GIF, un recalage accepté ou une référence géocentrique ne valide pas un contrôle positif naturel.

Les détails, médias et rapports des séances réelles restent privés sous `local/`.
L’exercice et le schéma publics utilisent uniquement des données inventées.
Ce parcours n’autorise ni lecture USB, nouvelle copie depuis une archive source ou requête externe.
La [préparation antérieure du contrôle positif](CONTROLE-POSITIF-REEL.md) conserve ses refus et ses limites.

Après ces vues, une étape distincte T1-S2 devra fixer une mesure guidée dans les pixels natifs.
Elle devra séparer les contrôles stellaires de la condensation avant les mesures réservées.
La récupération automatique sur la séance entière restera une évaluation distincte.
T1-S1 ne termine donc pas le jalon scientifique T1.

## 9. Vérifier le parcours

L’exercice de développement a été exécuté dans des dossiers fictifs neufs avec un interpréteur déjà préparé.
Les deux appels utilisent la CLI ci-dessus ; seuls les noms des dossiers de cet essai sont dédiés à la pédagogie.
Ils rendent `0`, puis `0`.
Le rapport donne `status: complete`, `inspection_complete: true` et `input_kind: synthetic_fixture`.
Les 24 copies sont réconciliées, les huit époques sont décodées et les empreintes restent inchangées.
La première époque est `reference_identity` ; les sept suivantes sont `strict_model_accepted` dans cet exemple.
Les trois indicateurs de mouvement, recherche automatique et contrôle positif restent `false`.

La première image mesure 960 × 960 pixels ; la planche mesure 960 × 2160 pixels.
Le GIF mesure 960 × 270 pixels et contient huit vues de 600 ms chacune.
La planche fictive a été inspectée : les deux colonnes et les huit rangées restent présentes.
Ces résultats décrivent cet exercice, sans promettre les mêmes acceptations pour une observation réelle.
Une nouvelle fabrication vers le dossier fictif déjà présent a été refusée avec le code `1`.
Après le gel du helper, l’inspection seule a été répétée sur les mêmes copies fictives dans une nouvelle sortie.
Elle donne le même code `0` et les mêmes états.
Les deux PNG restent identiques par empreinte ; le GIF final conserve huit vues de 600 ms avec sa palette commune.
`own_checkout_imports_verified` et `all_inputs_unchanged` valent `true` dans ce rejeu.

Le SVG public est un dessin conceptuel distinct des images calculées de l’exercice.
Son XML, ses liens et ses textes sont contrôlés ; il n’incorpore aucune image d’observation.
Les deux guides conservent les mêmes commandes, nombres et limites.

**Petite vérification.** Pourquoi une référence identité n’a-t-elle pas de contrôle strict mesuré ?
**Réponse.** Elle définit le repère ; comparer la pose à elle-même ne vérifie pas un ajustement indépendant.

La vérification de l’exercice porte sur des fichiers inventés et des contrôles logiciels.
Elle ne démontre ni sensibilité réelle, identité astronomique, qualification d’horloge ou compréhension par un enfant.
