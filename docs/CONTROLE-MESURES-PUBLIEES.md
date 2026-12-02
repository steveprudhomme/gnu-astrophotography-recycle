# Contrôler les mesures de quatre poses déjà publiques

[English version](en/CONTROLE-MESURES-PUBLIEES.md).

**But.** Comprendre comment relire un calcul guidé sans changer la mesure historique.
Le contrôle porte sur le bruit, le statut d’optimisation et la finitude des nombres.
Il ne cherche aucun nouvel objet et ne confirme aucune identité.
Le parcours vise les personnes débutantes, dès 10 ans, avec de l’aide pour préparer les outils.
Aucun essai avec un enfant, niveau scolaire vérifié ou audit complet d’accessibilité n’est revendiqué.

Les plans `9929b49` et `976543c2fbde812c8cb2013ee1d7796ad1308709` fixent le cadre avant toute lecture de pixels.
Dans ce lot, le coordinateur réalise le contrôle réel après les tests fictifs et les vérifications de ressources.
Ce guide publie la méthode, pas les nouveaux résultats du contrôle.

![Illustration historique S03-08 : ancien extrait réel seul en haut, ancienne mesure guidée et ancienne prévision orbitale superposées en bas](images/satellites/S03-08-comparison.png)

**Lire sans image.** La partie haute montre l’extrait réel publié auparavant.
La partie basse reprend l’ancienne ligne mesurée en pointillés et l’ancienne prévision orbitale en trait continu.
Ces superpositions appartiennent à l’étude historique. Elles ne proviennent pas du nouveau contrôle numérique.
La figure n’est ni une nouvelle observation ni une capture d’écran.
L’image complète cette explication ; elle ne permet pas de prévoir le statut de l’optimiseur.

Cette figure est déjà publiée sous **CC0-1.0**, selon la [notice des figures](images/satellites/LICENCE.md).
Les trois associations historiques restent plausibles et non confirmées.
`S04-01` reste douteuse et non identifiée. Une convergence numérique ne confirme pas un objet.

## 1. Comprendre les mots

| Mot | Sens ici |
|---|---|
| Pose | Une image individuelle obtenue pendant une exposition |
| Sélection guidée | Des traces et points de départ déjà choisis, avant ce contrôle |
| Pixel natif | Une case de l’image avant réduction ; les coordonnées commencent à zéro |
| Bruit | Des variations d’intensité dont la fonction estime une valeur pour son calcul |
| Optimiseur | Un outil qui cherche les paramètres d’une ligne proche des points de départ |
| Statut | Une information sur l’arrêt de cet outil, à lire avec son message |
| Valeur finie | Un nombre qui n’est ni infini ni `NaN` ; cela ne garantit pas sa justesse |
| Empreinte SHA-256 | Un code calculé depuis les octets d’un fichier, utile pour comparer son contenu |
| JSON et CSV | Deux formats de fichiers pour conserver les valeurs et leurs descriptions |

Une coordonnée finie ne garantit pas que tous les signaux calculés soient finis.
Un résultat fini ou facile à écrire ne garantit pas la réussite de l’optimisation.
Le [guide fictif L1](ROBUSTESSE-MESURE-LIGNE.md) explique ces distinctions avec quatre tableaux inventés.
Ses cas fictifs ne prédisent pas le résultat des quatre poses publiques.

## 2. Préparer uniquement les entrées prévues

Ouvrir PowerShell à la racine de cette copie du projet.
Un environnement `.venv` déjà préparé est nécessaire ; voir [l’installation](../INSTALL.md).
Les outils utilisés sont NumPy **2.4.1**, SciPy **1.18.1** et Astropy **7.2.0**.
Ce lot ne rejoue pas leur téléchargement ni une installation sur ordinateur vierge.
Le nouveau fichier [audit_published_line_measurements.py](../examples/audit_published_line_measurements.py) doit être présent.

Le contrôle utilise seulement les quatre copies locales publiques suivantes, dans cet ordre :

1. `S03-03`.
2. `S03-08`.
3. `S04-01`.
4. `S04-04`.

Ces poses appartiennent au [manifeste public des seize FITS](../examples/data/seestar-series34/manifest.json).
Les points de départ restent ceux de [review-selection.json](../examples/data/seestar-series34/review-selection.json).
Ils ne sont pas déplacés après lecture des résultats. Ce n’est pas une recherche aveugle.
Des points de départ peuvent se trouver hors du cadre : ils définissent une ligne, pas des pixels effectivement observés.
Les conserver sans les ramener dans l’image.
Il n’est pas nécessaire de recopier leurs coordonnées dans le guide.

Les [droits du jeu public](../examples/data/seestar-series34/README.md#droits-et-autorisation) limitent l’autorisation à ces données publiées.
Ils ne rendent pas publiques les autres archives du mainteneur.
Le code reste sous GPL-3.0-or-later ; la figure et les données autorisées conservent leur dédicace CC0-1.0.
Aucun nouveau média réel n’est créé pour ce guide.

## 3. Comprendre les vérifications avant calcul

Le programme vérifie le manifeste, la sélection, les quatre chemins exacts, les tailles et les empreintes avant les pixels.
Il refuse les liens, jonctions et chemins incompatibles. Il ne remplace pas une pose par un fichier ressemblant.
Les quatre en-têtes doivent annoncer des images ordinaires 2D, de forme **1920 × 1080** au format **hauteur × largeur**.
Cet ordre décrit le tableau ; il ne change pas le format x/y des points de départ.

La lecture utilise `readonly` et `memmap=False`, une pose à la fois.
`readonly` demande une ouverture en lecture seule.
`memmap=False` indique que le chargement n’utilise pas un tableau mappé directement sur le fichier.
Les sources ne sont pas réécrites.
La documentation distingue ces options de lecture (The Astropy Developers, 2026).
Le décodage standard des valeurs stockées doit être conservé, avec `uint`, `BSCALE` et `BZERO`.
Sa comparaison à `fits.getdata` est vérifiée sur des FITS fictifs dans l’environnement installé.

Le budget compte huit plans de calcul `float64` pour une pose, soit **132710400 octets**.
`float64` décrit ici des nombres stockés sur huit octets.
Cette estimation doit rester sous **256 Mio**. Elle ne signifie pas que huit poses sont chargées ensemble.
Elle ne mesure pas le pic mémoire du processus.
Le coordinateur vérifie aussi la mémoire disponible et une réserve disque de **3 Gio** avant le calcul.
Les ressources réellement disponibles varient ; leurs mesures restent dans la preuve locale séparée.

Le programme reprend seulement la fabrique d’extraction de `line_fit` fournie par L1, après vérification de son empreinte.
Il ne lance pas le diagnostic fictif L1 et n’importe pas la recette complète.
Les instructions historiques et les arguments des appels observés restent inchangés.
Ici, aucune réponse d’optimiseur n’est simulée.
Les statuts, avertissements ou exceptions éventuels sont conservés, sans imposer une réponse favorable.

## 4. Lire la commande

Cette étape réelle vient après les tests fictifs et les contrôles de ressources.
Choisir un dossier de sortie neuf sous `local/` :

```powershell
.\.venv\Scripts\python.exe examples/audit_published_line_measurements.py --output local/controle-mesures-01
$LASTEXITCODE
```

**Résultat structurel attendu.** Une exécution achevée écrit `audit.json`, `summary.csv` et `resources.json` dans la sortie locale.
Le code **0** signifie que le contrôle borné est écrit. Il ne valide ni convergence, ni objet, ni mesure scientifique.
Le code **2** indique un arrêt global à examiner.
Une erreur d’arguments peut également donner 2 avant toute lecture de pixels.
Le programme ne propose pas d’option pour choisir d’autres FITS ou forcer le passage des contrôles.

## 5. Repérer les fichiers et leurs champs

Conserver les trois fichiers dans `local/`, ignoré par Git.
Ne pas les copier dans la documentation ni les joindre à une publication.
Les nouveaux comptes de convergence, valeurs et détails réels restent locaux, même si les quatre entrées sont déjà publiques.

| Fichier | Rôle | Limite de lecture |
|---|---|---|
| `audit.json` | Fiches numériques des quatre poses, profils de source, versions et politique de chargement | Ne contient pas une validation astronomique |
| `summary.csv` | Tableau de lecture des fiches | Un compte ou statut numérique ne devient pas une identité |
| `resources.json` | Informations variables sur les ressources | Une estimation de chargement n’est pas un pic mémoire mesuré |

Les clés de `audit.json` décrivent le cadre du contrôle :

| Clé | Ce qu’elle désigne |
|---|---|
| `schema_version` | `1.0` : version de la structure du rapport, distincte de la version applicative |
| `input_kind` | `public_real_frames` : observations réelles publiques, pas images fictives |
| `scientific_status` | `not_assessed` : l’aptitude scientifique n’est pas évaluée |
| `identities_confirmed` | `False` : aucune identité n’est confirmée par cet outil |
| `frame_ids` | Les quatre identifiants, dans l’ordre fixé |
| `records` | Une fiche par pose, avec `frame_id` |
| `source_profile` | Les sources et paramètres conservés pour ce contrôle |
| `historical_function` | La vérification des instructions et de l’empreinte de la fonction conservée |
| `versions` | Les versions des outils utilisés |
| `loading_policy` | La règle de chargement annoncée |
| `all_inputs_unchanged` | Le bilan des contrôles d’intégrité des entrées |
| `limitations` | Les limites à conserver avec les fiches |

Ces champs de portée ne préannoncent aucun statut de convergence.
Pour vérifier seulement les identifiants et ce cadre :

```powershell
$audit = Get-Content -LiteralPath '.\local\controle-mesures-01\audit.json' -Raw | ConvertFrom-Json
$audit.frame_ids
$audit.input_kind
$audit.scientific_status
$audit.identities_confirmed
```

**Vérification personnelle.** Retrouver les quatre identifiants dans l’ordre de la section 2.
Lire les déclarations de portée sans les confondre avec les résultats des calculs.
Le guide ne donne aucun nouveau bruit ou statut attendu pour une pose.

Pour retrouver seulement les identifiants dans le CSV :

```powershell
Import-Csv -LiteralPath '.\local\controle-mesures-01\summary.csv' | Select-Object frame_id
```

Chaque fiche possède `input_integrity`, avec `before_sha256`, `after_sha256` et `status`.
Les empreintes avant et après doivent concorder ; conserver tout refus d’intégrité.
La partie `measurement` conserve les observations suivantes :

| Partie de `measurement` | Lecture utile |
|---|---|
| `execution` | Retour de la fonction, avertissements et exception éventuelle |
| `statistic` | Estimation du bruit et informations sur sa finitude |
| `optimizer` | Appels observés, paramètres renvoyés, statut et message |
| `historical_result` | Valeurs rendues par la fonction historique |
| `result_finiteness` | `native_endpoints_finite` concerne les extrémités ; `all_numeric_finite` concerne les champs numériques de `historical_result` |
| `historical_serialization` | Possibilité d’écrire la mesure inchangée en JSON strict |
| `nonfinite_values` | Chemins et types des valeurs non finies dans la fiche de mesure, y compris les informations d’optimiseur |

Si un appel a renvoyé un résultat dans `optimizer.calls`, lire `result.success`, `result.status` et `result.message` ensemble.
Aucune de leurs valeurs réelles n’est annoncée ici.

Un `null` de restitution n’est ni zéro ni une valeur devenue valide.
Les valeurs non finies de la mesure et celles de toute la fiche peuvent avoir des comptes différents.
Le guide L1 explique cette distinction ; ne pas transformer ces comptes en nombres de pixels ou d’objets.

## 6. Faire une petite vérification de sens

1. Un optimiseur annonce une fin favorable. Cela identifie-t-il le satellite ? **Non : il décrit le calcul, pas l’identité.**
2. Les extrémités sont finies. Tous les signaux le sont-ils forcément ? **Non : lire aussi les autres champs.**
3. La figure ancienne montre une prévision. Est-ce un nouveau résultat de ce contrôle ? **Non : c’est l’illustration historique.**
4. Les entrées sont CC0. Peut-on publier les nouveaux rapports de ce lot ? **Non : ils restent locaux dans ce mandat.**

## 7. Comprendre les erreurs et les arrêts

| Situation | Action utile |
|---|---|
| Python ou le programme est introuvable | Vérifier le dossier courant et la copie du projet contenant le nouveau fichier |
| `ModuleNotFoundError` | Vérifier les outils dans le même environnement `.venv` |
| Manifeste, sélection ou source incompatible | Retrouver la version exacte ; ne pas remplacer une empreinte attendue |
| Copie absente, taille ou empreinte différente | Conserver le refus ; ne pas chercher un autre fichier sur l’USB ou dans une archive privée |
| Format ou dimensions refusés | Conserver les fichiers exacts ; ne pas les réécrire pour passer le contrôle |
| Budget ou réserve insuffisants | Arrêter, conserver le message et revoir les ressources avant un nouvel essai |
| Sortie existante, liée ou hors de `local/` | Garder l’essai et choisir un nouveau dossier ordinaire sous `local/` |
| Avertissement, exception ou statut défavorable dans une fiche | Le lire et le conserver ; ne pas l’effacer pour annoncer une réussite |

Après un arrêt, copier le message dans un journal privé et conserver les produits éventuellement présents.
Le programme affiche l’erreur. Il ne crée pas de journal automatique pour un arrêt global.
Ne pas annoncer une analyse terminée à partir d’un dossier partiel.
Choisir une nouvelle sortie après résolution de la cause ; ne pas contourner les contrôles.

## 8. Garder la portée exacte

Les quatre traces et leurs points sont une sélection humaine déjà connue.
Le contrôle ne reprend ni détection, association, recalage, calcul orbital ou grande fouille.
Il ne lit pas les pixels des douze autres poses.
TLE, catalogues, WCS, grille géodésique, rapports orbitaux, USB et archives privées restent hors du contrôle.
Aucune connexion astronomique, nouvelle garde scientifique ou correction historique n’est ajoutée.

Une convergence n’établit ni précision instrumentale, ni qualité photométrique, ni heure UTC qualifiée.
Les trois associations restent plausibles ; `S04-01` reste douteuse et non identifiée.
Les nouveaux résultats et bilans restent locaux. Aucune valeur réelle supplémentaire n’est annoncée ici.
La version reste `0.17.0-alpha.3`, sans nouvelle commande `gar`, tag ou release.

Pour les mots et les références techniques déjà vérifiées, lire le [guide L1](ROBUSTESSE-MESURE-LIGNE.md#9-références-et-versions-du-manuel).
Il distingue le manuel SciPy **1.18.0** de la dépendance exécutée **1.18.1**.
Le coordinateur a aussi consulté la documentation Astropy le **2 décembre 2026**.
Cette page affiche le manuel **8.0.3** ; l’environnement utilise **7.2.0**.
Le lien versionné 7.2.0 n’était pas accessible lors de cette consultation. Aucune équivalence automatique entre versions n’est annoncée.
La date bibliographique reprend la dernière mise à jour affichée, le 18 novembre 2026. L’organisme crédité est The Astropy Developers.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) précisent l’objectif pédagogique et ses limites.

- The Astropy Developers. (2026, 18 novembre). *File Handling and Convenience Functions*. Dans *Astropy v8.0.3*. Consulté le 2 décembre 2026, à l’adresse [documentation officielle de lecture des fichiers](https://docs.astropy.org/en/stable/io/fits/api/files.html).
