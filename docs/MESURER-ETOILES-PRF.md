# Mesurer cinq étoiles guidées et vérifier leur recalage

[English version](en/MESURER-ETOILES-PRF.md).

**But.** Estimer cinq centres de profils stellaires, puis vérifier un recalage avec deux contrôles conservés à part.
Le [plan T1-S2D-3](../ROADMAP.md#t1-s2d-3--mesurer-cinq-repères-guidés-et-vérifier-le-recalage) fixe les rôles, variantes et refus avant calcul.
Le parcours public utilise des images entièrement fictives ; aucune photo Seestar n’est nécessaire.
**Un centre admis reste conditionnel au modèle ; il ne confirme pas une identité ou un mouvement de comète.**

Imagine cinq points sur une feuille transparente et les mêmes points sur une autre feuille.
Trois points servent à poser la seconde feuille ; deux autres vérifient ensuite sa position.
Les deux contrôles ne déplacent pas la feuille pour rendre leur propre résultat meilleur.
La première feuille sert de référence ; la comparer à elle-même ne constitue pas un essai indépendant.

Le parcours vise les débutants, dès 10 ans avec de l’aide pour les outils.
Cet objectif reste distinct d’un essai enfant, d’un niveau scolaire vérifié ou d’une certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.

**Parcours ouvert vérifié.** L’export propre `a78c181` termine les deux commandes avec deux codes `0`, le 13 décembre 2026.
Les dépendances préparées sont réutilisées ; aucune installation Windows vierge n’a été vérifiée.
Cette reproduction ouverte reste séparée du reçu réservé nécessaire avant les mesures réelles.

**Décision après le réservé : qualification refusée.** Le profil récupère 118 centres nominaux sur les 120 requis.
Il admet 14 recalages non référentiels sur les 21 requis.
Les sources et données sont intactes ; ces échecs sont conservés sans modifier les critères.
**Aucune image réelle ne sera mesurée avec ce profil.** Le succès ouvert décrit plus bas ne lève pas ce blocage.

## 1. Comprendre les mots

| Terme | Sens dans cet exercice |
|---|---|
| Guide | Position approximative fixée avant le calcul, sans recherche d’un nouveau pic |
| Centre ajusté | Position choisie par le modèle pour décrire les pixels disponibles |
| PRF | Modèle qui intègre la lumière sur toute la surface d’un pixel |
| ADU | Valeur numérique décodée du FITS, sans luminosité physique calibrée |
| Parité Bayer | Groupe de pixels défini par les indices pairs ou impairs des lignes et colonnes |
| Réponse par parité | Coefficient du modèle pour un groupe de pixels, sans calibration photométrique |
| Calibration photométrique | Conversion des nombres de l’image en mesure de luminosité avec des références fiables |
| Fond | Valeur de l’arrière-plan et éventuelle pente sous la source |
| MAD | Médiane des distances absolues des valeurs à leur médiane |
| Proxy | Indicateur pratique qui ne remplace pas un modèle physique complet |
| Résidu | Différence entre les données et le modèle, ou entre deux positions comparées |
| RSS | Somme des carrés des résidus pondérés |
| Degrés de liberté | Nombre d’échantillons utilisés moins nombre de paramètres du modèle |
| Recalage rigide | Rotation et translation qui superposent des points sans changer l’échelle |
| Covariance conditionnelle | Matrice d’incertitudes calculée en gardant certaines hypothèses fixées |
| Sensibilité | Variante qui montre comment le centre change sous une autre règle fixée |
| Extrapolation | Vérification d’un point situé hors du triangle qui construit le recalage |
| Reçu de qualification | Preuve liée aux sources et paramètres, requise avant l’essai réel autorisé |
| UTC | Échelle de temps internationale pour dater ; elle n’est pas qualifiée ici |
| Astrométrie absolue | Mesure de coordonnées célestes rattachées à une référence du ciel |

Les coordonnées commencent à `0` ; `x` augmente vers la droite et `y` vers le bas.
Les distances, rayons et centres utilisent les pixels natifs, avant agrandissement d’affichage.
Le [guide de qualification PRF](QUALIFIER-PRF.md) explique surface de pixel, flux unitaire et covariance de forme.
Cette covariance de forme est distincte de l’incertitude conditionnelle d’un centre ajusté.

## 2. Garder les rôles et la filiation des libellés

Les guides restent figés avant ajustement ; un mauvais résultat ne permet pas de les remplacer après coup.
Le nouveau protocole sépare trois étoiles d’ajustement `F` et deux étoiles de contrôle `C`.
Les noms historiques restent des libellés de provenance, même si leur lettre ressemble à un ancien rôle.
Dans le plan réel, les rôles fixés sont `F={U3,F2,C2}` et `C={U1,C1}`.
Ainsi, le nom historique `C2` appartient au groupe d’ajustement dans ce nouveau protocole seulement.
L’exercice fictif utilise exactement `F={F1,F2,F3}` et `C={C1,C2}`.
Ses cinq guides sont fournis aux huit époques, y compris `C1`.
Cette nouvelle démo ne réécrit pas les anciens plans qui conservaient un choix non fourni.

Les contrôles ne construisent ni ne corrigent le recalage.
Dans le plan réel, les contrôles sont extérieurs au triangle d’ajustement ; le rapport garde cette extrapolation visible.
La référence `E0` est une identité par définition : elle se superpose à elle-même.
Ses résidus nuls ne sont donc pas deux contrôles indépendants réussis.
Une référence refusée rend les comparaisons qui en dépendent indisponibles.

## 3. Comprendre les pixels et les poids fixés

Chaque vignette possède 49×49 pixels natifs autour de l’entier `floor(coordonnée + 0.5)`.
Cet arrondi place la vignette ; les disques restent centrés sur le guide fractionnaire fourni.
`floor` désigne l’entier inférieur ou égal ; un demi-entier va ici vers l’entier supérieur.
Le programme masque les valeurs non finies et les valeurs atteignant 65000 ADU.
Le terme Bayer renvoie aux filtres colorés du capteur ; ici, les quatre parités restent simplement séparées.
Une variante dilate ce masque combiné par un carré 3×3, une seule fois.
Dilater signifie aussi exclure les cases voisines ; aucun pixel absent n’est remplacé par interpolation.

L’anneau de fond va de 16 à 24 pixels et exige au moins 100 valeurs utilisables par parité.
Pour chaque parité, le proxy est calculé une fois : `max(1 ADU, 1.4826×MAD)`.
Ces poids restent fixes dans toutes les variantes du même profil.
L’ancienne MAD brute du diagnostic S2C reste inchangée ; cette recette possède son propre proxy déclaré.
L’[explication Astropy de la MAD](https://docs.astropy.org/en/stable/api/astropy.stats.mad_std.html) relie ce facteur à une approximation gaussienne.
Ici, le proxy ne décrit pas complètement le bruit photonique, le bruit corrélé ou les défauts du capteur.

Le garde `RSS pondéré / degrés de liberté ≤ 5` appartient à ce nouveau profil.
Il ne constitue pas un χ² calibré ; le proxy n’est pas un modèle complet du bruit.
Un refus de modèle ne prouve pas qu’une étoile est absente.

## 4. Retrouver l’ajustement et ses neuf variantes

Le départ unique est le guide fourni, avec `sigma_x = sigma_y = 2` et `rho = 0`.
Le modèle ajuste cinq paramètres extérieurs : deux décalages, deux logarithmes de largeur et `rho`.
Les bornes sont ±6 pixels par coordonnée, largeurs de 0.5 à 4 pixels et `rho` de -0.8 à +0.8.
À chaque essai, un calcul intérieur résout les réponses et fonds Bayer avec les bornes prévues.
Les quatre réponses sont positives ou nulles ; les fonds et pentes restent libres.
Un échec intérieur conserve un refus ; aucun nouveau départ ou pic ne sert de remplacement.

| Variante | Règle et paramètres complets |
|---|---|
| Primaire | Rayon 12 ; quatre réponses, quatre fonds, deux pentes communes et cinq paramètres extérieurs : 15 |
| Petit disque | Rayon 10 ; même modèle à 15 paramètres |
| Grand disque | Rayon 14 ; même modèle à 15 paramètres |
| Masque dilaté | Rayon 12 ; même modèle à 15 paramètres, masque élargi |
| Fonds constants | Rayon 12 ; quatre réponses, quatre fonds et cinq paramètres extérieurs : 13 |
| Parités séparées, quatre variantes | Forme primaire fixée ; centre, réponse, fond et deux pentes libres : 6 par parité |

Les quatre variantes de parité partent du centre primaire et gardent sa forme fixée.
Elles dépendent donc du primaire et ne constituent pas quatre expériences indépendantes.
Les autres variantes repartent du guide fourni.
Les neuf états restent visibles ; aucune sélection du seul cas favorable n’est faite.
Si le primaire est refusé, les huit autres états portent `not_run_primary_refused`.

Le calcul intérieur utilise [`lsq_linear`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.lsq_linear.html), méthode BVLS dense exacte.
Le calcul extérieur utilise [`least_squares`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html), méthode TRF avec perte linéaire.
Ces noms décrivent les outils ; les paramètres et critères restent ceux du protocole publié.

| Limite de calcul | Valeur fixée |
|---|---|
| Tolérance intérieure et maximum d’itérations | `1e-10`, 100 |
| Jacobien extérieur | Trois points, `diff_step=1e-4`, colonnes mises à l’échelle |
| Tolérances extérieures | `1e-8` |
| Évaluations extérieures au plus | 300 par variante |
| Appels effectifs du résidu au plus, Jacobien inclus | 4000 par variante |

Le Jacobien regroupe les variations des résidus quand chaque paramètre change légèrement.
Un nombre d’itérations épuisé reste un refus ; il ne déclenche pas une recherche plus large.

## 5. Lire les refus et la covariance conditionnelle

La vignette doit rester entièrement dans l’image ; les pixels masqués restent exclus.
Chaque parité concernée doit garder au moins 25 pixels d’ajustement.
Les degrés de liberté doivent rester positifs.
Une réponse nulle, une borne active ou une non-convergence entraîne un refus.
Le Jacobien normalisé doit avoir son rang complet et une condition au plus `1e8`.
Une mauvaise condition signifie que certains changements de paramètres sont difficiles à distinguer dans les pixels.
Le pic du modèle dans chaque parité valide doit atteindre cinq fois son proxy de fond.

La covariance utilise le Jacobien complet des 15, 13 ou 6 paramètres, selon la variante.
Une décomposition SVD sépare les directions numériques du problème avant le retour aux unités des paramètres.
SVD désigne ici cette décomposition de matrice, pas un autre modèle d’étoile.
L’inflation est `max(1, RSS/degrés de liberté)`.
La covariance doit rester finie et positive ; sa plus grande dispersion de centre doit être au plus 0.5 pixel.
Cette dispersion est `sqrt(lambda_max(Ccentre))`, selon la covariance du centre à deux coordonnées.
Chaque variante doit réussir et rester à distance euclidienne au plus 0.5 pixel du centre primaire.

Ces incertitudes restent conditionnelles au profil, aux pixels retenus, aux poids et aux hypothèses fixées.
Elles n’incluent pas automatiquement les erreurs de modèle, l’horloge, la calibration ou une identité stellaire erronée.
Un centre précis dans le modèle peut donc rester biaisé dans une vraie image.

## 6. Refaire l’exercice fictif

Préparer Python selon le [guide d’installation](../INSTALL.md) et le [parcours débutant](DEMARRER-DE-ZERO.md).
Ouvrir PowerShell dans le dossier du projet, où se trouvent `.venv/` et `examples/`.
Choisir des sorties inexistantes ; conserver les essais précédents.
Les gardes demandent 3 Gio de disque plus 512 Mio et la mémoire estimée plus 1 Gio.
L’estimation inclut le travail d’ajustement sous 256 Mio ; une seule pose reste résidente.
Une ressource insuffisante ou inconnue conserve son refus, sans abaisser la garde.

1. Créer un atelier fictif neuf.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --make-demo local/etoiles-prf-demo
$LASTEXITCODE
```

**À vérifier.** L’atelier contient `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` et `plan.json`.
Tous les guides de cet exercice sont fournis ; le fichier de réponses ne choisit aucune position.

2. Mesurer les étoiles guidées du plan fictif.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --plan local/etoiles-prf-demo/plan.json --output local/etoiles-prf-mesures
$LASTEXITCODE
```

**À vérifier.** La sortie contient `measurement.json`, `stars.csv`, `registrations.csv`, huit vues et `registration.png`.
Les états intermédiaires `progress-00.json` à `progress-07.json` conservent la progression après chaque pose.
Le bilan final reste nécessaire pour lire les contrôles d’intégrité après tous les produits.
Ces états portent `interpretation_authorized=false` ; ils ne constituent pas encore un bilan admis.

3. Afficher les états du bilan avant les images.

```powershell
$bilan = Get-Content .\local\etoiles-prf-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
```

| Champ | Sens à vérifier |
|---|---|
| `execution_complete` | Les huit lectures, traitements, produits et contrôles requis ont terminé |
| `accepted_star_count` | Nombre de profils admis, parmi les 40 profils demandés |
| `accepted_nonreference_registration_count` | Nombre de comparaisons admises hors identité de référence |
| `reference_identity_accepted` | État de la référence comparée à elle-même, séparé des autres contrôles |
| `all_inputs_unchanged` | Intégrité finale des entrées et sources contrôlées |
| `all_generated_products_invalidated` | Invalidation globale des produits après rupture d’intégrité |
| `qualification_admitted` | Présence d’un reçu réservé admis ; l’exercice ouvert peut fonctionner sans ce reçu |

Le code `0` décrit une exécution bornée complète, même si certains profils sont refusés.
Il ne garantit pas 40 centres admis ; lire les comptes et chaque cause.
Le plan possède huit époques : au plus 7 comparaisons hors `E0`, avec l’identité de référence séparée.
Le code `2` conserve un résultat partiel ; le code `1` signale un refus ou une erreur globale.
Un code `2` sans nouveau rapport peut aussi signaler une erreur de syntaxe ; lire `usage:`.
Le code seul ne garantit pas qu’un rapport ait pu être écrit.
Si l’intégrité échoue, conserver tous les CSV, PNG et fichiers de progression comme preuves invalidées.
Leurs anciens nombres ne deviennent pas des résultats admis parce qu’ils avaient été écrits avant le contrôle final.
Un centre peut aussi être conservé pour diagnostiquer un profil refusé ; lire son état avant de l’utiliser.

### Lire le résultat du parcours ouvert

Le rapport admet 40 profils sur 40, avec leurs 360 variantes, et sept recalages hors référence.
L’identité `E0` est admise séparément ; ses deux résidus nuls restent définis par construction.
Les données et sources contrôlées restent inchangées ; aucun produit n’est invalidé.
`qualification_admitted` vaut `false` dans ce plan ouvert, qui ne présente aucun reçu réservé.
Les indicateurs de comète, mouvement, identité, horloge et astrométrie restent `false`.

| Quantité de cet exercice fictif | Maximum observé arrondi | Limite |
|---|---|---|
| Dispersion formelle du centre, toutes variantes | `0.002800` pixel | `0.5` pixel |
| RMS des trois étoiles hors référence | `0.001543` pixel | `1.5` pixel |
| Résidu des deux contrôles hors référence | `0.004238` pixel | `1.5` pixel |

Ces petits nombres décrivent l’exercice ouvert et ses hypothèses ; ils ne mesurent pas une précision physique du Seestar.

![Cinq vignettes entièrement fictives à E0 : croix du guide et cercle du centre conditionnel admis pour F1, F2, F3, C1 et C2](images/etoiles-prf-exemple-epoque-0.png)

**Lire sans image.** Les cinq profils de la première pose portent chacun un cercle d’admission autour du centre conditionnel.
Une croix jaune repère le guide fourni ; un centre refusé serait marqué par une croix rose.
La forme et le texte portent l’état ; la couleur le complète.
Chaque vignette agrandit ses pixels par voisin proche et règle son contraste séparément.
Une zone blanche ne suffit donc pas à démontrer une saturation.
Cette image copie sans modification un rendu du parcours fictif exécuté ; ce n’est pas une capture d’écran.

La création prend environ `2.964` secondes et la mesure `17.511` secondes dans l’environnement préparé.
Ces durées arrondies dépendent de la machine et ne prédisent pas un traitement d’archives.
L’estimation de tableaux vaut 48 Mio dans cet exercice ; elle ne constitue pas un pic mémoire mesuré.

### Retrouver les rôles dans le code

| Fichier | Rôle à examiner |
|---|---|
| [guided_stellar_prf.py](../examples/guided_stellar_prf.py) | Ajuster les profils, conserver les neuf variantes et contrôler le recalage |
| [measure_guided_stars.py](../examples/measure_guided_stars.py) | Vérifier les preuves et copies, lire les poses et écrire progression et bilan |
| [validate_stellar_prf.py](../examples/validate_stellar_prf.py) | Séparer la génération réservée, les prédictions scellées et la comparaison aux réponses |

## 7. Distinguer un recalage contrôlé d’une mesure de mobile

Les cinq profils de référence et les cinq profils courants doivent être admis.
La fonction rigide historique utilise seulement les trois correspondances d’ajustement.
La hauteur minimale des triangles reste 20 pixels.
Le RMS des trois points et chaque résidu de contrôle doivent rester au plus 1.5 pixel.
Le RMS résume les distances de recalage par leur moyenne quadratique.
La covariance formelle du recalage n’est pas calculée dans cette étape.
Les covariances individuelles ne constituent donc pas un budget d’erreur complet de la transformation.

![Contrôles stellaires calculés sur huit poses fictives : carrés E0 d’identité et cercles admis E1 à E7 sous la limite 1.5 pixel](images/etoiles-prf-exemple-controles.png)

**Lire sans image.** Chaque époque possède deux résidus de contrôle ; `E0` utilise des carrés pour son identité par définition.
Les sept autres époques portent des cercles admis ; une croix indiquerait un refus.
Le résidu maximal hors référence vaut environ `0.004238` pixel, sous la limite de `1.5` pixel.
L’affichage plafonne les valeurs au-delà de 4 pixels ; le JSON conserve les valeurs exactes.
Le bilan confirme ici deux contrôles fictifs extérieurs au triangle, avec un coefficient barycentrique négatif pour chacun.
Ces coefficients situent un point par rapport aux trois sommets ; un coefficient négatif indique une extrapolation.
Cette figure est un rendu du parcours fictif, pas une capture d’écran ou une preuve de mouvement.

Les deux contrôles restent à part et ne réajustent jamais le modèle.
Tous les refus et toutes les époques restent conservés, même si une comparaison est indisponible.
Cette étape ne produit aucune tendance temporelle, vitesse céleste ou mesure de comète.
Les identités, l’horloge UTC et l’astrométrie absolue restent non confirmées.

## 8. Séparer l’exercice ouvert du banc réservé

L’exercice public sert au développement et à la reproduction ; ses résultats ne remplacent pas ceux du réservé.
Le banc réservé utilise de nouvelles scènes et une intégration indépendante par sous-pixels, séparée de la PRF de production.
Spécification, graines, guides, rôles et critères sont scellés avant génération.
Les prédictions complètes sont ensuite enregistrées et hachées avant lecture des réponses.
Les nouveaux résultats réels restent interdits si les critères requis du réservé échouent.

Les cas nominaux exigent 120 récupérations sur 120, erreur maximale du centre au plus 0.5 pixel.
La norme du biais médian vectoriel doit rester au plus 0.15 pixel.
Une récupération demande un centre admis assez proche de la réponse ; un refus compte comme non-récupération.
Les 64 témoins sans étoile doivent donner zéro centre accepté.
Les 21 recalages nominaux hors référence doivent réussir ; l’identité de référence n’entre pas dans ce compte.
Ces comptes décrivent ce banc précis, pas un taux général de faux positifs dans les archives.
Les stress gardent biais, admissions et refus, sans élargir automatiquement le domaine qualifié.

### Retrouver les commandes génériques du banc

Cette référence décrit les étapes réellement utilisées, avec des chemins d’exemple sous `local/`.
Le bloc complet est vérifié syntaxiquement sous PowerShell 7.6.9 ; il n’a pas été rejoué après lecture des réponses.
Les commandes historiques ont été exécutées sous moniteurs privés, avec des chemins locaux conservés hors Git.
Ce bloc direct ne reproduit pas ces moniteurs de durée, mémoire résidente et engagement Windows.

Avant tout rendu, prévoir au moins `3.5` Gio disponibles, soit 3 Gio plus 512 Mio, et la réserve mémoire exigée.
Utiliser une destination neuve, les sources gelées et une installation préparée ; conserver la même session PowerShell.
Les prérequis Windows et chemins de configuration doivent fonctionner avant lancement ; aucune installation Windows vierge n’est démontrée.
Les essais intégrés signalent un avertissement Astropy : `XDG_CONFIG_HOME` n’est pas pris en charge sous Windows.
L’environnement préparé reste réutilisé ; ces blocs ne remplacent pas une vérification de configuration.
Conserver les dossiers interrompus ; une sortie partielle ne doit pas être écrasée.
Les étapes ci-dessous sont une trace de reproductibilité ; aucun rejeu de validation n’est autorisé ici sur les réponses déjà révélées.

1. Sceller la spécification avant de produire les tableaux.

```powershell
$ErrorActionPreference = 'Stop'
$python = '.\.venv\Scripts\python.exe'
$base = 'local/etoiles-prf-reserve'
if (Test-Path -LiteralPath $base) { throw 'Output exists. / Sortie existante.' }
New-Item -ItemType Directory -Path $base -ErrorAction Stop | Out-Null
& $python examples/validate_stellar_prf.py --prepare-reserved --seal-only --output "$base/spec"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Seal failed. / Arret apres echec du sceau.' }
```

**À vérifier.** `specification.json` et `specification-seal.json` sont écrits dans le sous-dossier `spec/`.

2. Rendre les tableaux depuis la spécification scellée.

```powershell
& $python examples/validate_stellar_prf.py --render-reserved "$base/spec/specification.json" --output "$base/rendered"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Render failed. / Arret apres echec du rendu.' }
```

**À vérifier.** `rendered/manifest.json`, les tableaux et le fichier de réponses sont créés ; ne pas ouvrir les réponses.

3. Prédire les neuf lots séquentiellement, sans consulter leurs réponses.

```powershell
$scenes = @('A1','A2','A3','S1','S2','S3','S4','S5','negatives')
foreach ($scene in $scenes) {
    & $python examples/validate_stellar_prf.py --predict "$base/rendered/manifest.json" --scene $scene --output "$base/predictions-$scene"
    $LASTEXITCODE
    if ($LASTEXITCODE -ne 0) { throw "Prediction failed: $scene / Prediction interrompue." }
}
```

**À vérifier.** Chaque dossier possède `predictions.json` et `predictions-seal.json`.
La boucle attend chaque processus avant le suivant ; elle ne lance aucun calcul en parallèle.
Pendant les prédictions, ne pas ouvrir `answers.json` ou `specification.json` pour choisir ou corriger un centre.

4. Comparer après avoir conservé les neuf fichiers de prédictions.

```powershell
$predictions = @($scenes | ForEach-Object { "$base/predictions-$_/predictions.json" })
& $python examples/validate_stellar_prf.py --compare "$base/rendered/manifest.json" --predictions $predictions --output "$base/comparison"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Stop: read comparison receipt. / Arret : lire le recu de comparaison.' }
```

**À vérifier.** Le dossier `comparison/` conserve `qualification-receipt.json` et `verdicts.json`.
La comparaison scelle aussi l’ensemble des prédictions avant de lire les réponses.
Le code `0` signifie l’étape terminée avec ses critères requis ; une prédiction complète peut conserver des profils refusés.
Le code `2` conserve une qualification refusée ou un état incomplet ; le code `1` indique un refus ou une erreur globale.
Tout code non nul arrête ces blocs ; garder les preuves et lire le bilan avant toute autre action.
Dans le verdict présent, la comparaison rend `2` ; l’arrêt volontaire du bloc conserve le reçu d’échec.
Une erreur de syntaxe peut aussi rendre `2` avant tout rapport ; lire `usage:`.

**État du réservé à consigner séparément.** Une première génération est interrompue après sept tableaux de la scène `A1`.
Une allocation de 2 Mio échoue ; sa cause n’est pas établie à ce point de contrôle.
Ce rendu interrompu n’a produit aucune prédiction ; aucune réponse n’a été ouverte.
Ce premier essai et ses preuves restent conservés.

Une relance séquentielle utilise la même spécification et le même générateur, avec critères inchangés.
Elle termine le rendu avec le code `0`, en environ `288.788` secondes.
Les 128 tableaux NPY comprennent 64 images de scènes et 64 témoins sans étoile.
NPY est ici le format de tableaux numériques NumPy, lu sans objet sérialisé `pickle`.
L’écart maximal des intégrations indépendantes 64×64 et 128×128 vaut environ `2.548e-5` par flux unitaire, sous `1e-4`.
Cette réussite de rendu permet les prédictions ; elle ne constitue pas la qualification du profil.

Les neuf lots de prédictions sont complets, enregistrés et scellés avant ouverture des réponses pour comparaison.
Les données et sources restent intactes pendant ces étapes.
Le reçu final conserve `qualification_passed=false`.

### Lire le verdict réservé

| Scène nominale | Centres récupérés | Recalages hors référence admis |
|---|---|---|
| A1 | `40/40` | `7/7` |
| A2 | `38/40` | `0/7` |
| A3 | `40/40` | `7/7` |
| Total | `118/120` | `14/21` |

Deux profils de `A2` sont refusés ; ils comptent comme non-récupérations.
La référence `A2` refusée bloque les sept comparaisons qui en dépendent.
Le maximum d’erreur parmi les 118 centres nominaux admis vaut environ `0.045114` pixel, sous `0.5` pixel.
La norme du biais médian vectoriel, calculée sur ces centres admis, vaut environ `0.000151` pixel, sous `0.15` pixel.
Ces nombres ne compensent pas les deux refus ; le critère exige 120 récupérations sur 120.
Les témoins donnent zéro centre accepté sur 64 ; cela ne constitue pas un taux général de faux positifs.
Les blocages exigés pour les incohérences `S5` et la référence refusée `S4` sont vérifiés.

### Garder aussi les admissions dangereuses

Dans `S5`, deux centres sont admis sur une mauvaise étoile, à environ 20 pixels du centre attendu.
Ils concernent `C2` à l’époque `2` et `F2` à l’époque `3`.
Leurs comparaisons sont refusées ; l’admission du profil seule n’établit donc pas la bonne correspondance.
Les autres stress conservent leurs biais, admissions et refus, sans qualifier un domaine supplémentaire.

**Suite autorisée.** Conserver ce verdict et les sources figées, sans réglage ou rejeu sur les mêmes réponses réservées.
Un prochain profil exige un contrat distinct ; ce profil ne sera pas lancé sur les images réelles.

## 9. Dépanner selon le symptôme

| Symptôme | Action et résultat à vérifier |
|---|---|
| Destination existante | Conserver l’essai et choisir un nouveau nom |
| Fond insuffisant pour une parité | Lire les effectifs ; ne pas inventer de pixels ou modifier les guides |
| Primaire refusé | Lire sa cause ; les huit sensibilités non lancées restent explicites |
| `RSS/degrés de liberté` élevé | Garder le refus ; ce garde n’est pas un χ² calibré |
| Parités en désaccord | Garder chaque centre et le refus de sensibilité |
| Référence refusée | Conserver les comparaisons dépendantes comme indisponibles |
| Résidus de contrôle élevés | Conserver le refus ; les contrôles ne corrigent pas le recalage |
| Pixels saturés ou non finis | Lire le masque ; aucun remplacement ou interpolation n’est effectué |
| Source ou entrée modifiée | Garder tous les produits comme preuves invalidées |

**Petite vérification.** Les résidus nuls de `E0` prouvent-ils une validation indépendante du recalage ? Réponse : non.
`E0` est la référence comparée à elle-même ; les autres époques portent les contrôles utiles.

## 10. Retrouver les sources

SciPy Developers. (s. d.). *lsq_linear — SciPy v1.18.0 Manual* [Documentation d’API]. Consulté le 13 décembre 2026, sur [le calcul linéaire borné](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.lsq_linear.html).

SciPy Developers. (s. d.). *least_squares — SciPy v1.18.0 Manual* [Documentation d’API]. Consulté le 13 décembre 2026, sur [les moindres carrés non linéaires](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html).

Astropy Developers. (s. d.). *mad_std — Astropy v8.0.3* [Documentation d’API]. Consulté le 13 décembre 2026, sur [la MAD et l’approximation gaussienne](https://docs.astropy.org/en/stable/api/astropy.stats.mad_std.html).

Les versions affichées de ces pages sont des références explicatives ; le rapport conserve les versions locales réellement utilisées.
Les critères, variantes et budgets viennent du protocole du projet, pas d’une certification de ces bibliothèques.
La cible reste WCAG 2.2 AA avec le critère de lecture 3.1.5 AAA.
Aucun essai débutant, audit global ou revue ISO formelle n’est annoncé.
