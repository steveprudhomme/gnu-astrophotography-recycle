# Chercher des passages dans ses images

[English version](en/FOUILLE-ARCHIVES.md).

**Atelier introduit en R29-C5 (`0.17.0-alpha.1`), conservé en `0.17.0-alpha.3`.**
Le [contrat FR](CONTRAT-FOUILLE-ARCHIVES.md) et sa [version EN](en/CONTRAT-FOUILLE-ARCHIVES.md) décrivent les garanties et limites.
R29-C1 exige désormais une provenance exacte ou une table explicite pour les anciens chemins relatifs.
Les anciens ateliers qui ne déclarent pas cette provenance peuvent être refusés ; ne pas rétablir le rapprochement par fin de chemin.
Le [guide de provenance](PROVENANCE-COPIES.md) et `examples/check_archive_provenance.py` permettent de refaire l'exercice autonome publié.
L'option `--source-map` reçoit une table JSON explicite. Les clés répétées sont refusées.
La recette de cet atelier déclare déjà les identifiants complets ; elle n'a pas besoin d'une table supplémentaire.

R29-C2 ajoute le contrôle avant chargement : capacités du processeur, en-têtes locaux, format et budget cumulé.
Le [guide du budget](BUDGET-CHARGEMENT.md) fournit un exercice autonome sans photo.
L'option `--maximum-load-mib` vaut 256 Mio par défaut et demande un entier positif.
La recherche contrôle le budget de chaque fenêtre ; la galerie le contrôle séparément pour chaque pose représentée.
Seules les images FITS ordinaires 2D non compressées sont admises ici.
Le modèle ne mesure pas le pic mémoire du traitement complet. Les anciennes reprises changent de signature et restent conservées.
Les panneaux conservés par une grande galerie peuvent aussi demander davantage de mémoire.

R29-C3 vérifie aussi les empreintes déclarées de toutes les copies référencées par les fiches.
Les médias différés ne lisent toujours pas les pixels ni l'empreinte réelle de leurs copies.
Les liens réutilisent les chemins absolus validés ; voir le [guide de galerie cohérente](GALERIE-COHERENTE.md).

R29-C4 ajoute le diagnostic `temporal_seed_domain` sans modifier les associations.
Le [guide FR](PASSAGES-COURTS.md) et sa [version EN](en/PASSAGES-COURTS.md) expliquent pourquoi un passage court peut rester manqué avec `search_complete=True`.

Ce guide montre comment lancer une recherche et examiner ses propositions.
Le premier atelier utilise uniquement des images inventées. Aucun télescope ni fichier personnel n'est nécessaire.

Un **FITS** est un fichier qui contient une image et des renseignements sur sa prise de vue.
Une **pose** est une image obtenue pendant une exposition.
Une **séance** regroupe des poses prises dans des conditions compatibles.
Un **candidat** est un signal que le programme propose d'examiner.
Le **tracking** relie plusieurs positions possibles d'un objet.

Nous allons créer des poses fictives, lancer une recherche, ouvrir une galerie et lire ses limites.
Une personne débutante peut suivre les explications avec un adulte pour l'installation.
L'objectif pédagogique dès 10 ans n'est pas un niveau scolaire certifié ou vérifié auprès d'enfants.

## 1. Préparer l'atelier

Il faut Windows, PowerShell et le projet installé avec ses dépendances.
Suivre d'abord [l'atelier de démarrage](DEMARRER-DE-ZERO.md), puis [les instructions d'installation](../INSTALL.md).

Ouvrir PowerShell dans le dossier principal du projet.
Ce dossier contient `pyproject.toml`, `src`, `examples` et `docs`.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$demoScript = Join-Path $projectRoot 'examples\make_archive_demo.py'
& $python -m gar --version
```

**Résultat attendu.** Le programme affiche sa version.
Les commandes suivantes appellent ce même Python, sans changer la politique de PowerShell.

**Si le chemin est introuvable.** Vérifier le dossier courant et terminer l'installation.
Ne pas remplacer ce chemin par celui d'un support contenant les observations.

Toutes les sorties de cet atelier restent dans `local/`, un dossier privé ignoré par Git.
Pour les nouvelles commandes, ce dossier est relatif au dossier courant, même avec un paquet installé.
Les commandes de recherche n'ouvrent que les copies nommées dans leurs manifestes locaux.
Elles ne parcourent pas les supports d'origine.

## 2. Créer deux séances inventées

Un **manifeste** est une liste qui nomme les fichiers et conserve leurs renseignements.
Le fichier `workset.json` décrit les copies disponibles et leurs empreintes.
Une **empreinte** est un code calculé à partir du contenu d'un fichier.
Un contenu modifié donne une empreinte différente.

Choisir un dossier neuf :

```powershell
$demoRoot = Join-Path $projectRoot 'local\atelier-fouille-01'
& $python $demoScript $demoRoot
```

**Résultat attendu.** Deux dossiers apparaissent : `development` et `reserved`.
Ils contiennent chacun 20 FITS de 400 × 400 pixels, un inventaire, un manifeste de copies et les réponses fictives.

Les images contiennent des étoiles fixes, un point mobile, une forme diffuse mobile, un objet faible et une traînée isolée.
Les deux séances emploient des graines aléatoires différentes.
Une **graine** permet de refaire exactement la même fabrication d'images.

| Fichier | Rôle |
|---|---|
| `inventory.json` | Liste des poses de la séance. |
| `workset.json` | Liste des copies et de leurs empreintes. |
| `truth.json` | Réponses inventées, conservées à part. |
| `recipe.json`, dans le dossier principal de l'atelier | Recette fixée avant l'analyse des deux séances. |

`development` sert à examiner le fonctionnement.
`reserved` sert à vérifier les mêmes choix sur d'autres images.
Le programme de recherche ne reçoit pas `truth.json`.
Les réponses servent au bilan après la recherche.

**Petite vérification.** Ouvrir les deux listes de fichiers et compter les FITS.
Trouver 20 poses dans chaque dossier `copies`.
Ne pas déplacer les fichiers : leurs chemins et empreintes servent à la reproduction.

**Si le dossier existe déjà.** Choisir `atelier-fouille-02` pour un nouvel essai.
Le générateur refuse d'écraser une expérience précédente.

## 3. Lancer une première fouille

Le **recalage** met les étoiles de plusieurs poses dans un repère commun.
Le programme conserve les coordonnées dans les images d'origine pour les positions mesurées.
Les images alignées et éclaircies servent aussi à faciliter l'examen visuel.

Préparer les chemins de la séance de développement :

```powershell
$development = Join-Path $demoRoot 'development'
$inventory = Join-Path $development 'inventory.json'
$workset = Join-Path $development 'workset.json'
$surveyOutput = Join-Path $development 'fouille-01'
$galleryOutput = Join-Path $development 'galerie-01'
& $python -m gar archive-survey $inventory --workset $workset --output $surveyOutput --gallery $galleryOutput
$LASTEXITCODE
```

**Résultat attendu.** Un bilan apparaît dans `fouille-01/survey.json`.
La galerie possède `index.html`, `index.md`, `gallery.json` et une fiche par candidat.
Le nombre de propositions dépend du profil et de la version utilisés.
Ne pas remplacer le résultat observé par un nombre attendu de découvertes.

Par défaut, la recherche utilise trois familles : points mobiles, formes diffuses et traînées.
La recherche par décalage et addition n'est pas activée par défaut.

| Code de sortie | Que faire ? |
|---|---|
| `0` | Lire le bilan : les lignes inventoriées ont été traitées dans ce domaine exploratoire. |
| `2` | Lire les refus ou traitements partiels conservés dans le bilan. |
| `1` | Lire le message d'erreur et corriger l'entrée, le chemin ou la sortie. |

Le code `0` ne certifie ni l'horloge, ni les mesures célestes, ni la fiabilité des candidats.

## 4. Regarder un mouvement sans confondre image et preuve

![Exemple entièrement fictif : vingt vignettes dans un champ fixe montrent un point entouré qui avance par rapport aux autres étoiles](images/exemple-fouille-fictive.png)

**Lire sans image.** Les vignettes se lisent de gauche à droite, puis de haut en bas.
Le cercle indique la position proposée du point mobile dans chaque pose.
Le point avance vers la droite et un peu vers le bas.
Les autres étoiles changent beaucoup moins de position.
Le champ reste fixe : le dessin ne recentre pas chaque vignette sur le point mobile.

Cette planche provient des FITS fictifs réellement générés puis analysés.
Ce n'est pas une observation du Seestar ou une capture d'écran inventée.
Le contraste est ajusté pour l'affichage ; les pixels FITS d'origine restent inchangés.
Les heures inscrites sont fictives et déclarées, sans mesure d'une horloge réelle.

[Lire le GIF fictif, équivalent animé de cette planche](images/exemple-fouille-fictive.gif).
Sa lecture emploie 0,7 seconde par pose : ce rythme ne représente pas la vitesse réelle d'un objet céleste.
La planche et ce texte permettent de comprendre le mouvement sans lancer l'animation.

Dans la galerie de son propre essai, ouvrir la page :

```powershell
Invoke-Item -LiteralPath (Join-Path $galleryOutput 'index.html')
```

Pour chaque fiche, examiner ces questions :

1. Le signal reste-t-il visible dans plusieurs poses ?
2. Se déplace-t-il par rapport aux étoiles voisines ?
3. Le trajet paraît-il cohérent ou saute-t-il entre plusieurs étoiles ?
4. Le signal est-il au bord d'une image, près d'une étoile brillante ou d'un défaut ?
5. Les coordonnées viennent-elles de centres mesurés ou de positions prédites ?

Une traînée dans une seule pose peut être un satellite, un avion ou un défaut d'image.
Un cercle sur une vignette est une proposition du programme, pas une confirmation astronomique.

## 5. Lire les mesures et les images différées

Les fiches indiquent les positions `x` et `y` dans les images d'origine.
Ces coordonnées commencent à zéro.
Le **pixel** est une case de l'image ; une vitesse en pixels par seconde déclarée n'est pas encore une vitesse céleste.

La fiche conserve les heures déclarées, les raisons d'intérêt ou de doute, le profil utilisé et les empreintes des copies.
Une vue alignée n'est fournie que si les modèles et coordonnées utilisent une référence commune.
Les modèles de fenêtres différentes ne sont pas mélangés pour fabriquer une animation alignée.

Par défaut, les médias des 12 premières propositions choisies sont produits.
Le classement utilise le nombre de positions, puis le type et l'identifiant.
Ce classement ne constitue pas une probabilité de fiabilité.
Toutes les autres propositions gardent leur fiche et leurs mesures : leur statut de média est **différé**.

Lire les nombres réellement observés :

```powershell
$galleryReport = Get-Content -LiteralPath (Join-Path $galleryOutput 'gallery.json') -Raw | ConvertFrom-Json
$galleryReport | Select-Object candidate_count, rendered_candidate_count, deferred_candidate_count
```

Pour produire les médias d'un candidat différé, copier son identifiant exact depuis sa fiche.
Remplacer `IDENTIFIANT_A_COPIER` dans cet exemple :

```powershell
$chosenCandidate = 'IDENTIFIANT_A_COPIER'
$surveyFile = Join-Path $surveyOutput 'survey.json'
$extraGallery = Join-Path $development 'galerie-candidat-01'
& $python -m gar archive-gallery $surveyFile --output $extraGallery --candidate $chosenCandidate
```

**Résultat attendu.** Le nouveau registre conserve toutes les propositions.
Seuls les médias demandés sont produits ; les autres restent différés.
Les copies doivent encore être présentes et leurs empreintes doivent correspondre.
Si une expérience privée a libéré ses copies temporaires, les recopier par son protocole vérifié avant cette étape.

Pour créer uniquement les fiches, sans ouvrir les pixels :

```powershell
$textGallery = Join-Path $development 'galerie-texte-01'
& $python -m gar archive-gallery $surveyFile --output $textGallery --media-limit 0
```

## 6. Comprendre ce qui a été couvert

Le **domaine de recherche** regroupe les formes, vitesses et conditions examinées par un profil.
La **couverture** indique aussi les fichiers, intervalles et zones d'image réellement utilisés.
Une image refusée ne doit pas disparaître silencieusement du compte.

```powershell
$surveyFile = Join-Path $surveyOutput 'survey.json'
$survey = Get-Content -LiteralPath $surveyFile -Raw | ConvertFrom-Json
$survey.summary
$survey.inventory_records | Group-Object status | Select-Object Name, Count
```

| Champ du bilan | Lecture simple |
|---|---|
| `inventory_records` | Nombre de lignes dont le programme doit rendre compte. |
| `analysed_unique_frames` | Nombre de poses distinctes analysées. |
| `partial_unique_frames` | Nombre de poses dont le traitement reste partiel. |
| `candidate_count` | Nombre de propositions conservées après regroupement des occurrences compatibles. |
| `profile_frame_states` | État des recherches, séparé par profil. |
| `all_inventory_records_accounted_for` | Chaque ligne inventoriée possède un état. |
| `archive_fully_analysed` | Les lignes de cet inventaire ont toutes l'état analysé. |

Un fichier peut rester non traité parce que sa copie manque, que son format n'est pas pris en charge ou que le recalage échoue.
Un traitement complet reste limité aux domaines et critères indiqués dans le bilan.
Un résultat sans candidat ne prouve pas l'absence de tout mobile dans les archives.

Le regroupement utilise les manifestes locaux et les en-têtes des copies.
Une heure incertaine peut encore permettre un repérage visuel ou certaines recherches de traînées.
Elle peut empêcher une association temporelle ou une identification précise.

## 7. Reprendre après un arrêt

Un **point de reprise** garde les résultats des fenêtres déjà terminées.
Une **fenêtre** est un groupe limité de poses examiné ensemble.
Le programme passe sur les séances par fenêtres qui se recouvrent ; il ne limite pas la séance entière à huit poses.

Pour reprendre le même traitement, garder son code, ses paramètres, ses copies et ses manifestes inchangés :

```powershell
& $python -m gar archive-survey $inventory --workset $workset --output $surveyOutput --resume
```

Cette commande n'ajoute pas `--gallery` : une galerie existante ne doit pas être écrasée.
Après la reprise, créer au besoin une galerie dans un nouveau dossier avec `archive-gallery`.

**Si la reprise est refusée.** Le message signale des entrées, paramètres, résultats intermédiaires ou sources différents.
Conserver le précédent dossier et choisir une nouvelle sortie pour une nouvelle expérience.
Ne pas modifier les empreintes du point de reprise pour contourner ce refus.

## 8. Choisir un autre profil sans effacer le précédent

Le mode normal exige des contrôles de recalage réservés, distincts des étoiles utilisées pour ajuster le modèle.
Le mode exploratoire permet un contrôle plus faible, décrit séparément.
Son résultat ne devient pas une qualification scientifique.
Les moteurs historiques et les refus stricts restent conservés.

Pour essayer ce mode sur les mêmes copies, choisir de nouvelles sorties :

```powershell
$exploratoryOutput = Join-Path $development 'fouille-exploratoire-01'
$exploratoryGallery = Join-Path $development 'galerie-exploratoire-01'
& $python -m gar archive-survey $inventory --workset $workset --output $exploratoryOutput --gallery $exploratoryGallery --exploratory-registration
```

L'option `--shift-stack` active une recherche collective supplémentaire, sur une grille limitée de déplacements.
Le programme décale et additionne les images selon plusieurs trajets supposés.
Une position prédite par cette méthode n'est pas un centre détecté indépendamment dans chaque pose.

```powershell
$deepOutput = Join-Path $development 'fouille-collective-01'
$deepGallery = Join-Path $development 'galerie-collective-01'
& $python -m gar archive-survey $inventory --workset $workset --output $deepOutput --gallery $deepGallery --shift-stack
```

Cette recherche peut produire beaucoup de propositions non associées aux objets injectés.
Elle n'est pas activée par défaut et sa grille ne couvre pas toutes les vitesses possibles.
Le seuil de cinq fois le bruit s'applique à des statistiques différentes selon les profils.
Des nombres identiques ne garantissent donc pas les mêmes fausses alertes.

## 9. Ce que l'essai fictif nous a appris

**Vérification C5, 2 décembre 2026.** La recette normale, sans profil collectif, analyse vingt poses sur vingt dans chaque jeu.
Elle produit 378 propositions en développement et 279 dans le jeu réservé ; trois médias sont sélectionnés par jeu.
Ces nombres ne sont ni des découvertes, ni des taux de récupération ou de fausses alertes.
Les profils, graines et seuils restent figés. Le bilan ci-dessous conserve un autre essai historique avec profil collectif.

Un essai conservé a utilisé le mode strict avec la recherche collective activée.
Ses deux séances de 20 poses avaient été fabriquées avant leur analyse.
Aucun réglage n'a ensuite été choisi pour faire disparaître un échec du jeu réservé.

| Résultat observé | Développement | Jeu réservé |
|---|---|---|
| Poses analysées | 20 sur 20 | 20 sur 20 |
| Propositions, tous profils | 3 040 | 2 850 |
| Point mobile retrouvé | 20 positions sur 20, profil point | 20 positions sur 20, profil point |
| Forme diffuse mobile retrouvée | 20 positions sur 20, profil point | 20 positions sur 20, profil point |
| Objet faible proposé collectivement | 8 positions prédites sur 8 | 12 positions prédites sur 12 |
| Traînée isolée retrouvée | Non | Non |
| Propositions sans association aux mobiles injectés selon le critère ci-dessous | 3 030 | 2 837 |

Le profil diffus lui-même n'a produit aucun candidat dans cet essai.
La forme diffuse a été récupérée par le profil point : la forme fabriquée ne garantit pas le profil qui la retrouvera.
Le trait manqué et les nombreuses propositions non associées restent dans le bilan.
Ils montrent pourquoi compter des propositions ne suffit pas à annoncer une recherche fiable.

La comparaison aux réponses exigeait au moins trois poses communes et 70 % des positions à trois pixels natifs de l'objet injecté.
Ce critère a été fixé après connaissance des comptes de propositions, mais avant leur rapprochement avec les positions des réponses.
Il ne constitue pas un critère choisi avant toute lecture des résultats.
Le rapprochement prévu pour une trace isolée utilisait un rayon de cinq pixels ; aucune n'a été proposée ici.

Ces nombres décrivent cet essai fictif conservé, avec son code et ses paramètres.
Ils ne mesurent pas les fausses alertes de l'archive réelle ou les performances générales du Seestar.
La commande normale actuelle n'active pas le profil collectif : elle ne doit pas être attendue à ces mêmes comptes.

## 10. Refaire l'atelier en une commande

Le générateur possède un raccourci qui crée les deux séances puis les analyse :

```powershell
$anotherDemo = Join-Path $projectRoot 'local\atelier-fouille-complet-01'
& $python $demoScript $anotherDemo --run --gallery-limit 12
```

Choisir un dossier neuf, même si le premier atelier existe encore.
Le raccourci utilise les trois profils normaux.
Pour un autre essai explicite, `--exploratory` sélectionne le recalage exploratoire et `--deep` active le profil collectif.
Conserver les sorties précédentes pour comparer les résultats.

## 11. Passer aux copies réelles et à l'identification

Pour les observations, utiliser un inventaire et des manifestes de copies déjà préparés par le protocole du projet.
Ne pas remplacer les chemins de copie par ceux des originaux.
Les chemins, heures, coordonnées, rapports et nouveaux médias réels restent privés.

La racine privée habituelle est `local/`.
Une autre destination doit être dédiée et explicitement autorisée dans le registre local du projet.
L'option `--local-root` ne constitue pas une autorisation d'écrire dans un support source.
La capacité du disque et la mémoire limitent la taille des lots et doivent être mesurées avant l'extension à toute l'archive.

La commande `archive-survey` peut lire des références préparées hors ligne avec `--references`.
Les candidats généraux possèdent actuellement des coordonnées en pixels, sans composition céleste qualifiée automatique.
Un fichier de références seul ne suffit donc pas à les identifier.
Elle n'envoie pas automatiquement des images, heures ou coordonnées à un service externe.
Une **éphéméride** donne la position prévue d'un objet à une date donnée.
Comparer plusieurs positions et leurs incertitudes aide à évaluer une correspondance.

Une correspondance géocentrique utilise le centre de la Terre comme observateur.
Elle peut être trop approximative pour une mesure depuis un lieu terrestre précis.
Les satellites demandent aussi des éléments orbitaux adaptés à la date des photos et une propagation contrôlée.
Le présent atelier ne réalise pas une identification certifiée de satellite.

Sans correspondance, garder le statut « non identifié ».
Ce statut n'annonce ni un nouvel astéroïde, ni une nouvelle comète, ni une découverte.
Le [tutoriel général](TUTORIEL.md) et la [feuille de route du tracking](../ROADMAP.md#tracking-des-objets-mobiles) conservent les résultats et les étapes restantes.

## 12. Vérifier avant de partager

Relire les fiches et distinguer images fictives, observations réelles et positions prédites.
Vérifier qu'une animation possède une planche fixe et une explication écrite.
Partager seulement les illustrations fictives de cet atelier, ou des éléments dont la publication est autorisée précisément.
Ne pas envoyer le dossier `local/` sur GitHub.

Ce guide et ses deux médias fictifs sont des créations du projet, sous GPL-3.0-or-later.
Les explications suivent les [règles de rédaction accessibles du projet](REDACTION-ACCESSIBLE.md).
Leur application ne remplace pas un audit WCAG complet ou un essai de compréhension avec des enfants.
