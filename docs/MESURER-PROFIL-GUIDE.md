# Mesurer un profil lumineux avec cinq étoiles choisies

[English version](en/MESURER-PROFIL-GUIDE.md).

**But.** Estimer où se trouve une forme lumineuse dans huit images, puis comparer ses positions aux étoiles.
Cette recette expérimentale T1-S2B reste distincte des moteurs historiques.
Elle décrit un **centre de profil**, pas automatiquement le noyau physique d’une comète.
Le [plan publié](../ROADMAP.md#reprise-du-13-décembre-2026--t1-s2b-profil-guidé-sur-huit-poses) fixe les paramètres avant le code.

Imagine huit photos d’une lampe devant des punaises fixes.
Les punaises aident à reconnaître le même endroit, même si l’appareil a un peu tourné.
La lumière peut aussi changer de forme. Son centre calculé peut alors bouger sans déplacement de la lampe.

Le parcours vise les personnes débutantes, dès 10 ans avec de l’aide pour préparer les outils.
Cet objectif ne constitue ni essai enfant, niveau scolaire vérifié ou certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.

**Vérification datée.** Le parcours fictif a été exécuté depuis une copie propre du code `dc478a0`, le 13 décembre 2026.
Les dépendances préparées ont été réutilisées ; cela ne qualifie pas une installation Windows vierge.

## 1. Comprendre les mots et les unités

| Mot | Sens dans cet exercice |
|---|---|
| Pose | Image prise pendant une exposition |
| Pixel natif | Case de l’image d’origine, avant un agrandissement pour regarder |
| ADU | Valeur numérique décodée du FITS ; ce n’est pas une luminosité calibrée |
| Condensation | Zone plus brillante dans une forme diffuse |
| Profil | Modèle mathématique de la répartition de lumière |
| Gaussienne elliptique | Forme lisse en cloche, qui peut être plus large dans une direction |
| Amplitude | Hauteur du profil au-dessus du fond, dans les valeurs de l’image |
| Bruit | Variations des valeurs autour du fond estimé |
| Largeur du modèle | Mesure de l’étalement de la cloche ; différente du rayon de la zone examinée |
| Point de départ | Position initiale servant à lancer l’ajustement, sans être le centre mesuré |
| Région guidée | Zone choisie avant l’ajustement pour limiter la recherche du point de départ |
| Fond | Valeur présente autour de la source, comprenant ciel, capteur et éventuelles structures |
| Anneau | Bande entre deux cercles, utilisée ici pour estimer le fond |
| Ajustement | Recherche des paramètres qui rapprochent le modèle des pixels valides |
| Résidu | Différence entre une valeur observée et celle prévue par le modèle |
| Contrôle | Étoile gardée hors de l’ajustement pour en examiner le résultat |
| Extrapolation | Prolongement du calcul hors de la zone entourée par les étoiles d’ajustement |
| Temps déclaré | Heure écrite dans le FITS, sans garantie indépendante de son exactitude |
| Empreinte | Code calculé depuis les octets d’un fichier pour vérifier qu’ils restent identiques |

Les coordonnées commencent à 0 : `x` augmente vers la droite et `y` vers le bas.
Les distances de mesure restent en pixels natifs.
Un pixel natif ne donne pas directement un angle dans le ciel.

## 2. Préparer les outils et les sorties

Préparer Python et les dépendances selon le [guide d’installation](../INSTALL.md).
Le [parcours débutant](DEMARRER-DE-ZERO.md) explique l’environnement et les premières commandes.
Cette recette utilise les mêmes bibliothèques scientifiques, sans nouveau catalogue ou outil propriétaire.

1. Ouvrir PowerShell à la racine de la copie du projet.
2. Choisir des noms de sorties encore inutilisés sous `local/`.
3. Conserver les dossiers des essais précédents.

Les commandes de cette recette appellent `examples/measure_guided_profile.py`.
Ce script ne constitue pas une nouvelle sous-commande de `gar`.
L’exercice public utilise uniquement des images inventées ; aucun télescope, archive personnelle ou support USB n’est nécessaire.

Avant les pixels, les gardes estiment huit plans `float64` par pose, avec un plafond de 256 Mio.
Elles demandent 3 Gio de disque disponibles plus une provision de 512 Mio.
La mémoire disponible doit couvrir l’estimation plus 1 Gio.
Un Mio vaut 1 048 576 octets ; un Gio vaut 1 024 Mio.
Ces réserves ne représentent ni un pic mémoire garanti ni une limite imposée par Windows.
Si une ressource manque ou reste inconnue, conserver le refus ; ne pas réduire la réserve pour forcer le passage.

## 3. Séparer les choix et les mesures

Le parcours comprend une préparation, un choix guidé scellé, puis une mesure.
Une préparation conserve les étoiles proposées et des vues pour choisir les correspondances.
Elle ne calcule aucun centre de profil.
Lire aussi `preparation.json` avant de choisir des points depuis ses images.
Si `all_generated_products_invalidated` vaut `true`, garder la préparation comme preuve ; ne pas l’utiliser pour une mesure admise.

Les trois étoiles `F` servent à l’ajustement du repère.
Les deux étoiles `C` servent ensuite au contrôle.
Leurs cinq identifiants doivent être distincts et choisis avant l’ajustement.
Un résultat de contrôle ne doit pas choisir les étoiles ou corriger le modèle.
Dans chaque pose, `F1` doit correspondre à la même étoile choisie, comme `F2`, `F3`, `C1` et `C2`.
Cinq points quelconques ne suffisent pas.
Si une étoile choisie n’est pas retrouvée, arrêter ce parcours pour ce jeu ; ne pas la remplacer silencieusement.
Un plan incomplet est refusé avant une nouvelle lecture des pixels.
Ce refus ne signifie pas qu’un ajustement de profil a été tenté puis a échoué.

Pour chaque époque, le plan conserve aussi la région guidée.
Une **époque** désigne ici l’une des huit poses retenues avec son heure déclarée.
Les réponses du banc fictif restent dans un fichier séparé.
La recette de mesure ne les lit pas.

### 3.1. Créer les huit poses fictives

1. Fabriquer la série avec cette commande.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-demo local/profil-guide-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0`.
Le dossier contient huit FITS inventés, `prepare-plan.json`, `demo-guidance.json` et `truth.json`.
Les images mesurent 512×512 pixels ; leurs heures fictives sont espacées de 60 secondes.
`demo-guidance.json` contient des positions stellaires approximatives et une région guidée.
`truth.json` garde les réponses séparées ; ne pas les utiliser pour corriger les choix.

### 3.2. Préparer les catalogues et les vues

2. Lancer la préparation avec le plan créé.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --prepare local/profil-guide-demo/prepare-plan.json --output local/profil-guide-preparation
$LASTEXITCODE
```

**Résultat observé.** Le code vaut `0` et `preparation.json` indique `complete`.
Les huit images sont lues ; chaque catalogue contient huit points dans cet exercice.
`all_inputs_unchanged` vaut `true` et `all_generated_products_invalidated` vaut `false`.
Les vues `frame-00.png` à `frame-07.png` et `points.csv` restent dans la sortie.

`D0`, `D1` et les autres étiquettes sont des indices du catalogue.
Ils ne donnent ni identité d’étoile ni correspondance automatique entre les poses.
Un même indice peut désigner des étoiles différentes dans deux catalogues.

### 3.3. Sceller les choix fictifs

3. Créer un nouveau plan de mesure avec l’aide réservée à la démonstration.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-measurement-plan local/profil-guide-preparation/preparation.json --guidance local/profil-guide-demo/demo-guidance.json --output local/profil-guide-plan.json
$LASTEXITCODE
```

**Résultat observé.** Le code vaut `0` et `local/profil-guide-plan.json` existe.
Chaque époque contient trois indices d’ajustement, deux indices de contrôle distincts et une région de rayon 160 pixels.
Cette aide fictive cherche exactement un point à 20 pixels au plus de chaque position stellaire approximative.
Elle refuse les absences et les ambiguïtés, sans utiliser les résidus d’un modèle ou les réponses de `truth.json`.
Elle refuse les observations réelles ; leurs choix guidés demandent un plan distinct.

### 3.4. Mesurer les profils et les contrôles

4. Lancer la mesure avec le plan scellé.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --measure local/profil-guide-plan.json --output local/profil-guide-mesure
$LASTEXITCODE
```

**Résultat observé.** Le code vaut `0` et `measurement.json` indique `complete`.
Les huit profils et les huit contrôles stellaires sont admis par ce protocole fictif.
L’intégrité reste inchangée et aucun produit n’est invalidé.
Cela ne valide ni noyau physique, mouvement réel ou contrôle positif naturel.

### 3.5. Lire le JSON avant les médias

5. Afficher les états et la tendance avec ces commandes de lecture.

```powershell
$bilan = Get-Content .\local\profil-guide-mesure\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, measurement_complete, all_inputs_unchanged, all_generated_products_invalidated, relative_profile_displacement_available, physical_nucleus_measured, motion_validated, natural_positive_validated
$bilan.summary.trend | Select-Object epochs, span_declared_seconds, slope_pixels_per_declared_second, conditional_ols_standard_error_pixels_per_declared_second
```

**Résultat attendu.** Les traitements sont complets, les déplacements exploratoires disponibles et `motion_validated` reste `false`.
La tendance utilise huit époques sur 420 secondes déclarées.
Les valeurs ci-dessous sont arrondies ; le JSON conserve les nombres détaillés.

| Grandeur de cette démonstration inventée | `x` | `y` |
|---|---:|---:|
| Dernier déplacement relatif, en pixels natifs | +3,973 | −2,027 |
| Pente, en pixels par seconde déclarée | +0,009418 | −0,004896 |
| Erreur formelle conditionnelle de la pente, même unité | 0,0001106 | 0,00005351 |

Ces erreurs formelles n’intègrent pas toutes les erreurs communes, la forme de la source ou l’horloge.
Elles ne doivent pas devenir des incertitudes physiques complètes.

![Rendu du parcours entièrement fictif : les centres E0 à E7 vont vers la droite et vers le haut dans le repère des étoiles](images/profil-guide-exemple-deplacement.png)

**Lire sans image.** Les huit positions vont de `(0, 0)` à environ `(+3,973, −2,027)` pixels natifs.
`x` augmente vers la droite ; un déplacement `y` négatif va vers le haut de l’image.
La figure montre des centres de profil admis dans l’exercice, sans barre d’incertitude physique complète.
Ce PNG est un rendu calculé depuis le vrai parcours fictif exécuté, pas une capture d’écran ou une observation astronomique.

Les vues de mesure portent `F1`, `F2`, `F3`, `C1` et `C2` pour les rôles choisis.
`S` marque le départ et `P` le profil ; le marqueur `P` peut se confondre avec le cœur blanc.
Lire les coordonnées dans le JSON ou `profiles.csv` plutôt que les estimer depuis ce marqueur.
Le cercle dessine la région choisie ; il ne délimite pas une comète mesurée.
La planche fixe garde les huit époques ; le GIF facultatif emploie une vitesse d’affichage artificielle.

Les figures publiques de ce guide sont des contenus originaux fictifs sous la [licence du projet](../LICENSE-NOTICE.md).
Les médias et rapports d’observations réelles restent privés.

## 4. Comprendre les sept calculs de profil

Le capteur utilise un motif **Bayer** : les pixels possèdent différents filtres de couleur.
La recette moyenne des blocs de 2×2 pixels, sans fabriquer une image en couleurs.
Cette moyenne reste une valeur ADU moyenne ; elle n’est pas un flux photométrique calibré.

Si un pixel est non fini ou atteint 65000 ADU, son bloc entier est exclu.
Une valeur non finie ne représente pas une mesure utilisable.
Le programme ne remplit pas les cases exclues pour fabriquer une mesure.

Dans la région guidée de rayon 160 pixels, un lissage aide à trouver un point de départ.
Ce lissage utilise une largeur de 4 pixels natifs ; il ne définit pas le centre final.
L’ajustement utilise les valeurs valides, avec un fond estimé dans l’anneau de 80 à 120 pixels natifs.

| Calcul | Rayon natif | Origine des blocs `(y, x)` | Fond |
|---|---:|---|---|
| Principal | 32 | `(0, 0)` | Plan incliné ajusté dans l’anneau |
| Comparaison de taille | 24 | `(0, 0)` | Même méthode de fond plan |
| Comparaison de taille | 48 | `(0, 0)` | Même méthode de fond plan |
| Comparaison de grille | 32 | `(1, 0)` | Même méthode de fond plan |
| Comparaison de grille | 32 | `(0, 1)` | Même méthode de fond plan |
| Comparaison de grille | 32 | `(1, 1)` | Même méthode de fond plan |
| Comparaison de fond | 32 | `(0, 0)` | Médiane constante de l’anneau |

Les trois autres origines déplacent la grille de regroupement d’un pixel natif.
Dans ces paires, le décalage vertical `y` précède le décalage horizontal `x`.
Elles ne sont pas trois nouveaux canaux de couleur.
Les sept calculs restent dans le rapport, avec leurs réussites et leurs refus.
Le programme ne choisit pas seulement le cas qui semble le meilleur.

## 5. Lire les contrôles avant un déplacement

Les trois correspondances `F` servent à estimer une rotation et une translation.
La transformation place les coordonnées courantes dans le repère de la référence.
Elle ne déforme pas une copie FITS et ne change pas ses pixels.

Après l’ajustement, les deux étoiles `C` indiquent son désaccord avec des points réservés.
Les anciens critères de recalage restent intacts.
Les nouveaux critères appartiennent seulement à cette recette exploratoire.
L’ancien moteur demande au moins 20 étoiles d’ajustement et 10 de contrôle.
Ce profil guidé essaie trois étoiles d’ajustement et deux de contrôle ; il ne franchit pas le contrôle historique.

| Contrôle fixé | Limite de ce profil expérimental |
|---|---|
| Étoiles choisies | Trois `F` et deux `C`, avec cinq indices distincts |
| Géométrie de chaque triangle | Hauteur minimale de 20 pixels natifs |
| Résidu RMS des étoiles `F` | Au plus 1,5 pixel natif |
| Résidu de chaque étoile `C` | Au plus 1,5 pixel natif |
| Époques admissibles pour une tendance | Au moins quatre |

RMS signifie moyenne quadratique : les écarts sont mis au carré, moyennés, puis ramenés à une distance.
Une position hors du triangle demande une extrapolation.
Le rapport conserve ce signalement ; un petit résidu des étoiles ne supprime pas ce risque.

La tendance éventuelle s’exprime en pixels par seconde déclarée.
Elle ne constitue ni vitesse angulaire, qualification UTC ou preuve d’identité.

## 6. Comprendre les refus de profil

| Contrôle fixé | Condition nécessaire |
|---|---|
| Fond | Au moins 500 échantillons valides |
| Profil | Au moins 100 échantillons valides |
| Couverture | Au moins 0,5 de la zone attendue |
| Recherche numérique | Au plus 3000 évaluations, tolérances `1e-8` |
| Centre ajusté | Au plus 16 pixels natifs du point de départ |
| Largeurs du modèle | Entre 1 et 32 pixels natifs ; départ à 8 |
| Corrélation du modèle | Entre −0,95 et 0,95 |
| Amplitude divisée par le bruit | Au moins 5 |
| Résidu quadratique réduit | Au plus 5 |
| Nombre de condition du Jacobien normalisé | Au plus `1e8`, avec rang suffisant |
| Comparaisons de sensibilité | Toutes abouties, strictement à moins de 2 pixels natifs du centre principal |

Le **Jacobien** décrit comment le modèle varie lorsque ses paramètres changent.
Un nombre de condition élevé indique des paramètres difficiles à distinguer.
Un **résidu quadratique réduit** compare les écarts au bruit estimé, en tenant compte du nombre de paramètres.
Une borne active signifie que l’ajustement touche une limite autorisée ; ce cas est refusé.

Ces contrôles évaluent le modèle choisi. Ils ne prouvent pas que cette forme décrit parfaitement une comète réelle.

## 7. Garder les limites scientifiques visibles

L’**erreur formelle** décrit la précision calculée sous les hypothèses du modèle.
La **covariance** décrit comment plusieurs paramètres ou mesures peuvent varier ensemble.
Les comparaisons de taille, de grille et de fond décrivent d’autres sensibilités.
Ces éléments restent séparés ; ils ne composent pas une incertitude physique complète.

Les déplacements partagent une référence et peuvent donc partager certaines erreurs.
La forme diffuse, le motif Bayer, les étoiles, le fond et l’extrapolation peuvent encore introduire des erreurs.
Un centre de profil ne localise pas automatiquement un noyau physique.
Une forme qui change peut créer un déplacement apparent de ce centre.

Le [banc fictif distinct](../examples/validate_guided_profile.py) conserve aussi des refus pour une forme asymétrique variable et un bruit de lumière.
Son cas `edge` combine bord proche et proximité d’une étoile ; il n’isole pas l’effet du seul bord.
La réussite de la démonstration simple ne promet donc pas la même acceptation dans ces autres situations.

Les huit poses déjà regardées constituent un jeu de développement guidé.
Elles ne forment pas une validation aveugle ou un contrôle positif naturel validé.
Les horaires, positions célestes et identités restent non qualifiés.
Les données, chemins et résultats réels nouveaux restent privés.

## 8. Résoudre un problème selon son symptôme

| Code | Sens et action |
|---|---|
| `0` | Les huit traitements et l’intégrité ont abouti ; lire encore les refus de profil et de contrôle |
| `2`, avec un rapport `partial` | Un bilan partiel conserve une erreur de lecture, ressource, écriture ou intégrité ; garder les produits et la raison |
| `2`, sans rapport nouveau | La syntaxe de commande peut être refusée ; lire le message `usage:` et vérifier les options |
| `1` | Entrée refusée ou erreur globale ; conserver le message et les éventuels produits partiels |

Un code `1` ne prouve pas à lui seul qu’aucun pixel n’a été lu.
Une erreur globale peut aussi survenir lors d’une écriture finale.
Le code seul ne remplace donc ni la présence du rapport ni ses états.

| Champ du rapport `measurement.json` | Ce qu’il permet de lire |
|---|---|
| `all_inputs_unchanged` | Les empreintes surveillées sont identiques après le traitement |
| `all_generated_products_invalidated` | Si `true`, tous les produits doivent être conservés comme preuves, sans interprétation admise |
| `product_interpretation_warning` | Message d’invalidation si l’intégrité échoue ; sinon `null` |
| `measurement_complete` | Les traitements et contrôles d’intégrité sont achevés ; ce n’est pas une validation physique |
| `frames[].profile.status` | `accepted` ou `refused` pour le profil, lorsqu’il existe |
| `frames[].registration.accepted` | État des critères stellaires de ce profil expérimental, lorsqu’il est disponible |
| `summary.relative_profile_displacement_available` | Déplacements exploratoires disponibles pour au moins deux époques admissibles |
| `summary.trend` | Tendance avec au moins quatre époques admissibles, ou `null` si elle manque |
| `motion_validated` | Reste `false` ; aucune preuve de mouvement physique n’est donnée par ce lot |

Les déplacements exigent aussi un profil et des contrôles acceptés dans la référence.
Si cette ancre échoue, un bon résultat isolé dans une autre image ne suffit pas.
Lire le JSON avant d’interpréter un CSV, un PNG ou un GIF.
Si l’intégrité finale échoue, le JSON désactive déplacements et tendance, même si des médias ont déjà été écrits.
Garder tous ces fichiers comme preuves ; ne pas les présenter comme des résultats admis.
Cette règle couvre aussi les fichiers conservés avec la mention `before-integrity-failure`.
Une valeur `false` pour l’invalidation ne prouve pas pour autant un mouvement physique ou une mesure réussie.

| Symptôme | Vérification et action utile |
|---|---|
| La destination existe | Garder l’essai précédent et choisir un nom neuf |
| Une empreinte ne concorde pas | Arrêter la lecture et vérifier la provenance de la copie |
| Une ressource est inconnue ou insuffisante | Préparer l’espace ou la mémoire ; conserver le refus |
| Les étoiles ne correspondent pas | Relire le plan guidé ; ne pas choisir d’autres étoiles selon le résidu final |
| Une étoile choisie manque malgré un catalogue fourni | Arrêter ce parcours ; ne pas remplacer l’identité manquante par un autre point disponible |
| Une époque possède moins de cinq points | Conserver la préparation ; le plan exige cinq indices distincts par époque avant toute nouvelle lecture des pixels |
| Un choix fictif trouve plusieurs points proches | Garder le refus d’ambiguïté ; relire les positions guidées sans fabriquer d’indice |
| Un contrôle stellaire échoue | Conserver son écart ; ne pas réajuster le modèle avec cette étoile |
| Un profil ou une comparaison est refusé | Lire sa raison ; ne pas remplacer le seuil pour faire accepter cette image |
| Un déplacement manque | Lire les états du profil et du recalage avant d’interpréter un nombre absent |
| Une tendance manque | Vérifier le nombre d’époques admissibles et les heures déclarées |

Une valeur indisponible n’est pas zéro.
Un fichier produit et une mesure admise par les contrôles sont deux états différents.
Les erreurs doivent rester visibles dans les rapports partiels.
Un catalogue vide ou trop court reste dans la préparation avec son refus.
Il n’autorise pas à créer de faux indices ou à retirer silencieusement une époque du plan de mesure.

## 9. Sources et règles de lecture

Les références techniques décrivent les outils ; les choix numériques viennent du protocole du projet.
Les pages suivantes ont été consultées par le coordinateur le 13 décembre 2026.
Leurs textes ne sont pas redistribués ici.

The Photutils Developers. (s. d.). *Centroids (photutils.centroids)* (version 3.1.1). Récupéré le 13 décembre 2026 de la [référence officielle des centroïdes](https://photutils.readthedocs.io/en/3.1.1/reference/centroids_api.html).

The Photutils Developers. (s. d.). *Background estimation (photutils.background)* (version 3.1.1). Récupéré le 13 décembre 2026 du [guide officiel du fond](https://photutils.readthedocs.io/en/3.1.1/user_guide/background.html).

The SciPy community. (s. d.). *least_squares*. Récupéré le 13 décembre 2026 de la [référence officielle des moindres carrés](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html).

Le langage clair, les étapes courtes et les images décrites suivent les règles du projet.
La cible reste WCAG 2.2 AA avec le critère de lecture 3.1.5 AAA.
L’objectif accompagné dès 10 ans reste distinct ; aucun essai débutant ou audit global n’est annoncé.

Le [chapitre 67 du tutoriel](TUTORIEL.md#67-mesurer-un-profil-fictif-et-vérifier-ses-étoiles) reprend le parcours et les fichiers de code à étudier.
