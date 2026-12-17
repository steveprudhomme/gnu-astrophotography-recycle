# Comparer cinq départs numériques sur un banc fictif

[English version](en/DEPARTS-NUMERIQUES-T1.md).

**But.** Comparer cinq départs internes du même calcul, en conservant tous leurs résultats.
Ce parcours accompagne `0.17.0-alpha.18`, équivalent de paquet `0.17.0a18`.
Cette étape examine H1 du [protocole préparé](PROTOCOLE-HYPOTHESES-T1.md#5-h1--changer-le-départ-interne-seulement).
Le [plan S2D-14](../ROADMAP.md#t1-s2d-14--comparer-les-départs-internes-sur-un-banc-fictif-indépendant) fixe le domaine et les arrêts.
La section 3 décrit la charge prévue ; la section 7 distingue les résultats réellement observés.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer le schéma avant de lire les commandes.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Utiliser PowerShell à la racine du projet, avec l’interpréteur `.venv` et l’environnement scellé prévus.
L’outil séparé `examples/probe_stellar_start_points.py` ne crée aucune commande `gar`.
L’exercice utilise seulement des images fictives NPY ; NPY est un format de tableau numérique.
Aucune observation réelle, FITS, USB ou requête astronomique n’est nécessaire.
Les archives, moteurs, seuils et résultats historiques restent conservés.

## 1. Changer un départ, sans déplacer le guide

Un ajustement cherche des paramètres qui réduisent l’écart entre un modèle et des données.
Son départ interne est une première valeur donnée au calcul, avant cette recherche.
Le guide reste le repère fixé pour choisir la même fenêtre de données.
Changer le départ ne déplace ni ce guide ni les pixels de cette fenêtre.

Imagine cinq personnes qui commencent une recherche à cinq endroits d’une même carte.
Nous conservons leurs cinq réponses, même si elles diffèrent ou si certaines personnes n’aboutissent pas.
Cette comparaison ne démontre pas qu’elles ont trouvé le meilleur endroit de toute la carte.

Les cinq décalages internes sont `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` et `(0,1)` pixels, dans cet ordre.
Guide, fenêtre, masque, pixels retenus, poids, proxy de bruit, médiane, bornes, forme initiale et solveur restent fixes.
Le solveur est la méthode numérique qui cherche les paramètres.
Une borne est une limite imposée à un paramètre.
Un masque indique les pixels exclus.

![Schéma conceptuel bilingue : un guide fixe, cinq départs internes, cinq résultats conservés et dix paires comparées](images/departs-numeriques-t1.svg)

**Lire sans image.** Le guide et les données sont dans une même case fixe.
Cinq cartes portent les décalages `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` et `(0,1)` pixels.
Leurs cinq résultats restent disponibles ; les dix paires non ordonnées sont comparées.
Accord, désaccord, échec et limite de borne restent distincts.
Le schéma ne contient ni observation, capture d’application, centre mesuré ou résultat choisi.

## 2. Contrôler le changement de code

Le calcul parent D7 et son adaptateur PRF sont épinglés par leurs empreintes.
D7 désigne un calcul historique conservé ; la PRF décrit la réponse d’un point lumineux dans les pixels.
Une empreinte SHA-256 identifie les octets d’un fichier, sans lui donner une qualité scientifique.
L’outil construit un clone diagnostique de `_fit_case`, à partir de son arbre syntaxique.
Cet arbre représente la structure du code, indépendamment de sa présentation.

Une seule affectation initiale à cinq composantes est attendue.
Seules les deux constantes initiales du centre passent de `0.0` au décalage prévu.
Les trois autres composantes restent identiques.
Après restauration des deux constantes, tout l’arbre doit être identique au parent, hors positions du texte.
Chaque clone utilise une copie séparée du dictionnaire global ; aucun objet partagé ne doit être modifié.
Le parent, ses paramètres, ses sources et les tableaux sont contrôlés avant et après.
Un désaccord arrête l’interprétation.

Les contrôles directs appellent aussi le parent D7, pour `c=0` puis `7`, réalisation `r=0` puis sans bruit, et quatre groupes.
Ces `16` résultats sont comparés aux résultats de départ zéro déjà conservés, sans nouvel appel du clone.
Structures, statuts, raisons et comptes entiers doivent correspondre exactement.
Les nombres finis utilisent `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Un contrôle direct incohérent bloque son lot et les suivants, avec ses raisons conservées.

## 3. Prévoir le banc et compter le travail

Le générateur utilise des intégrales gaussiennes séparables avec `math.erf`, indépendamment de la PRF de production.
La conception est publique et connue ; ce parcours n’est pas une étude en aveugle.
La séparation des réponses sert à empêcher leur utilisation pendant les prédictions.
Elle ne transforme pas un plan connu en essai aveugle ou en qualification instrumentale.

| Élément fixé | Valeur |
|---|---|
| Bases synthétiques | `72`, tableaux float64 de `81×81` pixels |
| Fond | `8000 ADU` |
| Phases de centre | `(40.25,40.75)` et `(40.65,40.10)` pixels |
| Largeurs | `1.6` et `2.8` pixels |
| Coefficients par groupe | `80000` et `200000 ADU`, sans facteur quatre ajouté |
| Décalages des groupes `00/01/10/11` | `(-0.2,0.1)`, `(0.3,-0.2)`, `(0.1,0.4)`, `(-0.3,-0.1)` pixels |
| Bruit normal | sigma `250 ADU` |
| Ordre des conditions | `c=4*p+2*w+f`, indices `p,w,f` de `0` à `1` |
| Graines PCG64 | `2026121612+100*c+r`, avec `c=0..7`, `r=0..7` |
| Guide | `floor(phase+0.5)`, avant décalages de groupe |

ADU est l’unité des valeurs numériques de l’image ; `floor` prend l’entier inférieur.
Chaque condition possède huit réalisations bruitées, puis un témoin sans bruit.
Le centre vrai est propre à chaque groupe ; il n’est pas un centre commun entre groupes.
Aucun dérivé H4 n’est ajouté à ces bases.

| Travail prévu | Nombre |
|---|---:|
| Lots, ordre `c=0..7` | `8` |
| Problèmes, une base et un groupe | `72×4 = 288` |
| Ajustements primaires par lot | `9×4×5 = 180` |
| Ajustements primaires par clones | `1440` |
| Contrôles directs du parent | `16` |
| Total des ajustements réservés | `1456` |
| Paires par problème | `10` |
| Total des paires | `2880` |

Il s’agit de cas primaires, sans les cinq variantes d’un profil D7 complet.
Toutes les bases, tous les départs et toutes les paires doivent rester comptés.
Les tests fictifs ciblés et les témoins du comparateur sont séparés de cette charge réservée.

## 4. Préparer, prédire, sceller, puis comparer

**Conditions supplémentaires.** Publier le code et sceller l’environnement avant le premier lot réservé.
Les versions fixées sont Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Photutils `3.1.1` et Astropy `7.2.0`.
Les empreintes de l’interpréteur, des exécutables des distributions et la configuration BLAS font partie des preuves.
BLAS fournit des calculs numériques de bas niveau.
Une demande d’un seul fil par variable d’environnement n’en garantit pas l’application.

Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse.
Garder les sorties précédentes et les sources fixes entre les huit lots.
Chaque phase est séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio, plus de `1` Gio disponibles et plus de `3` Gio libres sur C:.
Les commandes ci-dessous ne remplacent pas cette surveillance extérieure.

1. Préparer le banc fictif dans une sortie neuve.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et crée `manifest.json`, `generation.json`, `truth.json` et `72` fichiers `images/*.npy`.
Le manifeste décrit les entrées ; `truth.json` conserve les réponses séparément.
Ne pas ouvrir ni hacher la vérité pendant les prédictions.
Son empreinte déclarée suffit avant le scellement des résultats.

2. Prédire les huit lots dans leur ordre fixé.

```powershell
foreach ($condition in 0..7) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**À vérifier.** Chaque lot complet crée `predictions.json`, `prediction-seal.json` et `progress.jsonl`, puis rend `0`.
Le scellement lie le contenu de la prédiction à son empreinte avant accès aux réponses.
Chaque lot lit seulement le manifeste et ses neuf NPY explicitement choisis, sans lire ou hacher la vérité.
Un code `2` ou une interruption arrête la suite ; conserver les messages et les produits partiels.

3. Comparer les huit prédictions scellées avant d’interpréter les réponses.

```powershell
$predictions = @(0..7 | ForEach-Object { "local/departs-numeriques/predict-$_" })
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py compare local/departs-numeriques/bank --predictions $predictions --output local/departs-numeriques/comparison
$LASTEXITCODE
```

**À vérifier.** Le comparateur vérifie les huit sceaux avant d’ouvrir la vérité.
Une comparaison complète rend `0` et crée `comparison.json`, `report.md` bilingue et `starts.svg`.
Le code `0` signifie registre techniquement complet ; H1 peut rester indécidable.

4. Lire les comptes et les limites de la comparaison.

```powershell
$comparaison = Get-Content .\local\departs-numeriques\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, truth_opened, truth_opened_after_eight_verified_seals, native_modules_imported_by_compare, blind_study, best_start_selected, mean_centre_computed, historical_decisions_changed, instrumental_precision_qualified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 8
$comparaison.comparator_controls | Select-Object control_id, expected_categories, observed_categories, answers_match, solver_called | ConvertTo-Json -Depth 8
$comparaison.problems | Select-Object -First 1 | ConvertTo-Json -Depth 12
Get-Content .\local\departs-numeriques\comparison\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-start-comparison-1`.
`blind_study`, `best_start_selected`, `mean_centre_computed` et `historical_decisions_changed` restent `false`.
Un champ absent reste absent, jamais zéro.
Le schéma du banc est `gar-stellar-start-bank-1` ; celui des prédictions est `gar-stellar-start-prediction-1`.

## 5. Interpréter les paires sans choisir une réponse

Les centres utilisent une distance euclidienne, avec tolérance `1e-3 pixel`.
Les objectifs utilisent `weighted_rss`, avec différence relative `abs(a-b)/max(1,abs(a),abs(b))` et tolérance `1e-6`.
L’égalité à une tolérance reste dans l’accord.
Le ratio `RSS/nu` ne remplace pas cet objectif.
Ces tolérances diagnostiques ne modifient aucun seuil historique d’admission.

| Libellé exact | Lecture |
|---|---|
| `agreement` | Centre et objectif sont dans les tolérances. |
| `centre_and_objective_disagreement` | Centre et objectif diffèrent au-delà des tolérances. |
| `equivalent_objective_different_centres` | L’objectif reste équivalent, avec centres différents. |
| `centre_equivalent_objective_disagreement` | Les centres sont équivalents, avec objectifs différents. |
| `start_dependent_failure` | La convergence échoue pour un des deux départs. |
| `both_failed` | Les deux départs échouent ; leur différence de centre n’est pas interprétée. |
| `missing_fields` | Les champs nécessaires manquent ; aucune valeur n’est inventée. |

`active_bounds_present` reste séparé de ces catégories.
Une borne active, un échec ou un motif mixte peut limiter l’interprétation et laisser H1 indécidable.
Un résultat convergé mais refusé reste comparé si ses champs requis sont présents.
Son refus historique reste conservé, sans réadmission.

Le témoin négatif déclare cinq centres `(0,0)` et cinq objectifs `1`.
Le positif déclare quatre centres `(0,0)`, un centre `(0.01,0)`, quatre objectifs `1` et un objectif `2`.
Ces témoins parcourent les dix paires et contrôlent le classement ; ils ne démontrent pas plusieurs minima du solveur.

Les distances à la vérité sont descriptives, pour chaque départ séparément, sans nouveau seuil d’admission.
Aucun meilleur départ, centre moyen, optimum global, unicité, probabilité ou précision instrumentale n’est déduit.
Un accord sur cette grille ne qualifie aucune image réelle, identité, orientation, horloge ou mobilité.
H2, H3 expérimental, H4 et H5 restent des travaux distincts ; T1 et la fouille générale restent ouverts.

## 6. Conserver les incidents

| Symptôme | Action utile |
|---|---|
| Source, tableau ou parent modifié | Arrêter l’interprétation ; conserver la différence. |
| Contrôle direct incohérent | Garder ses raisons et arrêter ce lot, puis les suivants. |
| Sceau absent ou différent | Refuser la comparaison avant lecture de la vérité. |
| Temps dépassé, interruption ou produit incomplet | Conserver le code `2`, les messages et les produits partiels. |
| Sortie déjà présente | Choisir une autre sortie neuve ; ne pas effacer l’ancienne. |
| Champs manquants, bornes ou échecs | Conserver les états et leurs limites ; ne pas choisir un résultat favorable. |

Tout correctif technique après le début du réservé exige un incident documenté, un nouveau gel et des limites explicites.
Les réponses ne servent jamais à modifier les paramètres, la sélection ou les seuils.

**Petite vérification.** Cinq départs produisent dix paires, sans désigner un gagnant.
Un résultat refusé ne devient pas admis parce qu’un autre départ semble meilleur.
Un accord local ne démontre pas l’optimum global.

## 7. Résultats observés sur le banc fictif

Le gel `7c241e5` a été publié avant la préparation et les prédictions réservées.
Un premier passage des tests donnait `31` réussites et un échec.
Le test attendait l’omission des catégories à zéro ; seule cette attente a été corrigée, sans modifier le programme.
Après publication, les `32` tests ciblés passent, sans contrôle sauté.

La préparation a créé `72` NPY fictifs, avec code `0`.
Les huit prédictions séquentielles et la comparaison finale rendent toutes `0`.
Les `16` contrôles directs correspondent au parent selon le critère fixé.
Les huit prédictions ont été scellées avant ouverture de la vérité.

| Objet constaté dans `comparison.json` | Nombre |
|---|---:|
| Ajustements primaires par clones | `1440` |
| Contrôles directs du parent | `16` |
| Problèmes | `288` |
| Paires comparées | `2880` |
| Paires en accord | `2880` |
| Chacune des six autres catégories de paire | `0` |
| Décisions des cas primaires : admises / refusées | `1425 / 15` |
| Paires avec borne active / interprétation limitée | `0 / 0` |
| Écart maximal entre centres d’une paire | environ `1.25959639e-4 pixel` |
| Différence relative maximale d’objectif d’une paire | environ `1.52839404e-9` |

La revue interne a confirmé ces comptes et les `16` contrôles, sans refaire les ajustements.
Les `15` refus sont conservés parmi les cas comparés ; l’accord ne les réadmet pas.
Ils portent tous `weak_valid_pixel_peak_in_parity`, soit un pic valide trop faible selon le critère du groupe.
Les `1440` cas convergent, avec rang `9` et covariance présente ; ces constats ne qualifient pas une précision absolue.
Les témoins déclarés du comparateur retrouvent leurs catégories, avec `answers_match=true` et `solver_called=false`.
Le négatif produit dix accords ; le positif produit six accords et quatre désaccords de centre et d’objectif.
Ces témoins vérifient le comparateur, pas plusieurs minima du solveur.

`complete`, `products_valid`, `sources_unchanged` et `inputs_unchanged` valent `true` au dernier contrôle d’intégrité.
`truth_opened_after_eight_verified_seals` vaut `true` et `native_modules_imported_by_compare` vaut `false`.
Le comparateur utilise la bibliothèque standard ; les calculs numériques natifs restent limités aux tests, préparation et prédictions.
`blind_study`, `best_start_selected`, `mean_centre_computed`, `historical_decisions_changed` et `instrumental_precision_qualified` valent `false`.

Ces accords affaiblissent H1 dans cette grille fictive, pour ces cinq départs et les tolérances fixées.
Ils ne réfutent pas H1 dans un autre domaine et n’expliquent pas les blocages réels de T1.
Ils ne démontrent ni optimum global, unicité, précision instrumentale ou cause physique.

**Distance descriptive.** Pour `c0-r0/parity_00`, le départ `(0,0)` est à environ `0.186355 pixel` du centre vrai fictif.
Le maximum enregistré parmi les `1440` cas primaires, admis ou refusés, est d’environ `0.778286 pixel`.
Cette distance à la vérité n’est pas l’incertitude formelle utilisée pour l’admission.
Cette distance enregistrée illustre une autre question que l’accord entre départs ; elle n’ajoute aucun seuil ou qualification de précision.

Les lectures PowerShell des sorties synthétiques ont été vérifiées, sans relancer les calculs.
Les `82` chapitres précédents sont conservés octet par octet ; les quatre blocs PowerShell sont identiques dans les quatre supports.
Les dix cibles locales des guides existent ; les ancres H1 et S2D-14 correspondent aux titres.
Le SVG est un XML bien formé ; ses rendus locaux de `760×1160` pixels et dans une colonne de `380` pixels ont été examinés.
Le texte n’est pas coupé ; la description conserve sa taille lorsque l’image rétrécit.
Les contrastes du texte valent `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Les preuves restent dans `local/s2d14-control/docs/`.
Cette revue documentaire ne constitue ni essai clavier du lecteur GitHub, audit global d’accessibilité ou essai débutant.
