# Vérifier un modèle de lumière intégré sur chaque pixel

[English version](en/QUALIFIER-PRF.md).

**But.** Comparer deux calculs d’un même modèle mathématique sur des tableaux fictifs ouverts.
Le [plan T1-S2D-2](../ROADMAP.md#t1-s2d-2--qualifier-le-modèle-intégré-au-pixel-sur-tableaux-fictifs) fixe les cas et critères avant calcul.
Cette étape prépare un futur estimateur ; aucun FITS n’est ouvert et aucun centre stellaire n’est estimé.
**Une erreur numérique faible qualifie ce calcul dans les cas testés ; elle ne valide pas un instrument.**

Imagine de la pluie qui tombe sur un sol quadrillé.
Une case recueille la pluie sur toute sa surface, même si l’intensité varie dans cette case.
La PRF joue ce rôle pour un modèle de lumière : elle additionne la contribution sur chaque pixel.
Une valeur au seul milieu de la case décrit une autre quantité.
Le [modèle officiel GaussianPRF](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.GaussianPRF.html) explique cette intégration et sa normalisation.

Le parcours vise les débutants, dès 10 ans avec de l’aide pour préparer les outils.
Cet objectif reste distinct d’un essai enfant, d’un niveau scolaire vérifié ou d’une certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.

**Exercice vérifié.** L’export propre `908b0be` termine la qualification avec le code `0`, le 13 décembre 2026.
Les 72 tests ont réussi avant cette qualification ; un premier lancement technique local avait précédé l’export propre.
Les critères sont restés inchangés et les essais sont conservés.
Les dépendances préparées ont été réutilisées ; aucune installation Windows vierge n’a été vérifiée.

## 1. Comprendre les mots

| Terme | Sens dans cet exercice |
|---|---|
| Pixel | Case carrée de surface unitaire dans notre modèle |
| PRF | Modèle de lumière accumulée sur la surface du pixel |
| Primitive numérique | Fonction de calcul réutilisable, vérifiée avant de construire un estimateur |
| Estimateur | Outil qui calculera une valeur inconnue à partir de données, dans une étape future |
| Gaussienne | Forme lumineuse régulière, décrite ici par un centre et un étalement |
| Flux unitaire | Quantité totale fixée à `1` pour comparer les calculs |
| Phase | Partie fractionnaire de la position dans le quadrillage |
| Covariance | Matrice qui décrit l’étalement et l’inclinaison de la forme mathématique |
| Référence indépendante | Autre calcul de la même intégrale, qui n’appelle pas la primitive comparée |
| Quadrature | Méthode qui approche une intégrale avec des points et des poids choisis |
| Dérivée | Variation du résultat quand un paramètre change légèrement |
| Erreur absolue | Distance numérique entre deux valeurs, sans division par une valeur presque nulle |
| Masque géométrique | Choix de coordonnées à évaluer selon une forme fixée |
| Banc ouvert | Cas publiés et connus pendant le développement, sans validation aveugle |

Le flux `1` sert d’unité de comparaison ; il ne représente pas un photon ou une mesure ADU calibrée.
Une fenêtre finie laisse une partie des ailes de la gaussienne dehors.
Sa somme tronquée n’est donc pas automatiquement le flux total du plan entier.

## 2. Comprendre la covariance et les deux calculs

Les paramètres `sigma_x` et `sigma_y` décrivent l’étalement dans les directions du quadrillage, en pixels natifs.
Le paramètre `rho` décrit le lien entre ces directions.
`rho` est sans unité ; les termes de covariance sont en pixels carrés.
La matrice de covariance possède les termes diagonaux `sigma_x²`, `sigma_y²` et le terme croisé `rho*sigma_x*sigma_y`.
Elle décrit ici une forme, pas l’incertitude d’un centre mesuré.

Imagine une tache ronde qui devient ovale et s’incline.
L’adaptateur traduit cette description vers les largeurs principales et l’angle demandés par `GaussianPRF`.
Il conserve le même modèle mathématique au lieu de choisir une nouvelle forme après comparaison.
Les entrées doivent rester finies, avec un flux strictement positif.
La covariance doit être définie positive : `sigma_x > 0`, `sigma_y > 0` et `abs(rho) < 1`.
`abs` désigne la distance à zéro ; un `rho` négatif reste donc autorisé.
Le domaine accepté par le code peut dépasser les valeurs testées ; seuls les cas publiés portent cette qualification.

La primitive de production appelle `GaussianPRF` de Photutils `3.1.1`.
La référence indépendante intègre directement la densité gaussienne avec Gauss–Legendre `32×32`, puis `64×64`, dans chaque pixel.
Elle n’appelle ni l’adaptateur ni la fonction cumulative de `GaussianPRF`.
Une comparaison réussie exige d’abord que les deux précisions de la référence soient assez proches.
Cette indépendance concerne les méthodes numériques ; la vérification reste interne au projet.

## 3. Retrouver les cas et critères fixés

Huit formes sont croisées avec quatre phases : cela donne 32 cas ouverts.
Les 32 cas et leurs erreurs doivent rester publiés, y compris les refus.

| `sigma_x` | `sigma_y` | `rho` |
|---|---|---|
| 0.5 | 0.5 | 0 |
| 4 | 4 | 0 |
| 0.5 | 4 | 0.8 |
| 4 | 0.5 | -0.8 |
| 1.1 | 2.3 | 0.35 |
| 2.3 | 1.1 | -0.35 |
| 1.5 | 1.5 | 1e-10 |
| 1.5 | 1.5 | -1e-10 |

Les phases sont `(0,0)`, `(0.13,0.71)`, `(0.49,0.51)` et `(0.83,0.27)`.
Les formes presque circulaires vérifient aussi la conversion d’angle quand son orientation devient peu déterminée.
La grille de comparaison possède 15×15 coordonnées ; le contrôle de somme et de positivité utilise 81×81 coordonnées.

| Contrôle | Limite fixée |
|---|---|
| Différence des références `32×32` et `64×64`, valeurs et dérivées | Au plus `5e-11` par flux unitaire |
| Valeurs intégrées, primitive contre référence | Erreur absolue au plus `5e-10` par flux unitaire |
| Dérivées numériques | Erreur absolue au plus `5e-7` |
| Somme sur 81×81 | Écart au flux `1` au plus `5e-10` |
| Plus petite valeur | Au moins `-5e-13`, sans effacer les valeurs négatives |
| Grille entière contre coordonnées masquées | Écart au plus `5e-12` |

La notation `5e-10` signifie cinq fois dix à la puissance moins dix, soit `0.0000000005`.
Les dérivées utilisent les deux pas `1e-4` et `5e-5`.
Les noms du calcul sont `x_0`, `y_0`, `log_sigma_x`, `log_sigma_y` et `rho`.
Les deux noms `log_sigma` désignent les logarithmes des largeurs.
Une différence centrée compare une petite variation positive et une petite variation négative du même paramètre.
Le logarithme des largeurs permet de comparer leurs variations relatives ; cela ne produit aucune incertitude physique.
Pour un pas `h`, les largeurs sont multipliées par `exp(h)` et `exp(-h)`.
La fonction exponentielle `exp` fournit ici les facteurs positifs de cette variation relative.
Les dérivées des positions sont par pixel ; celles des logarithmes et de `rho` sont par unité sans dimension.
Chaque valeur et dérivée est normalisée au flux unitaire avant comparaison.

## 4. Refaire la qualification ouverte

Préparer les outils avec le [guide d’installation](../INSTALL.md) et le [parcours débutant](DEMARRER-DE-ZERO.md).
Ouvrir PowerShell dans le dossier du projet, où se trouvent `.venv/` et `examples/`.
Choisir une destination inexistante ; conserver les précédents essais.
Les gardes demandent 3 Gio de disque plus 512 Mio, et la mémoire estimée plus 1 Gio.
L’estimation des tableaux reste sous 256 Mio ; une ressource inconnue conserve son refus.

1. Exécuter la recette de qualification.

```powershell
.\.venv\Scripts\python.exe examples/qualify_pixel_integrated_prf.py --output local/prf-qualification
$LASTEXITCODE
```

**À vérifier.** La sortie contient `qualification.json`, `cases.csv`, `derivatives.csv`, `benchmark.csv` et `qualification.png`.
Le tableau des cas possède 32 lignes ; celui des dérivées possède `32×5×2 = 320` lignes.
Le tableau de chronométrage possède trois lignes, une par répétition.
Le code `0` exige le traitement complet, les critères satisfaits, le budget respecté et les sources intactes.
Un critère échoué doit rester visible ; les limites ne sont pas ajustées après lecture des résultats.

2. Afficher les états avant de lire la figure.

```powershell
$bilan = Get-Content .\local\prf-qualification\qualification.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, execution_complete, numerical_passed, timing_passed, qualification_passed, all_sources_unchanged, all_generated_products_invalidated, fits_files_opened, stellar_fit_run, measured_centroid_available, physical_model_validated, reserved_benchmark, exit_code
$bilan.benchmark | Select-Object evaluation_count, durations_seconds, total_duration_seconds, masked_grid_max_abs_error, fitted_centres
```

| Champ | Question à laquelle il répond |
|---|---|
| `execution_complete` | Les calculs et produits attendus ont-ils tous terminé ? |
| `numerical_passed` | Les critères numériques des cas et coordonnées masquées sont-ils satisfaits ? |
| `timing_passed` | Les 2160 évaluations restent-elles dans le budget de 120 secondes ? |
| `qualification_passed` | Tous ces contrôles et l’intégrité des sources sont-ils satisfaits ensemble ? |
| `all_generated_products_invalidated` | Une rupture d’intégrité a-t-elle invalidé tous les produits ? |

Un traitement `complete` peut conserver un critère échoué : lire aussi `qualification_passed` et `exit_code`.
Les sources contrôlées sont listées dans `source_profile` ; les versions des bibliothèques accompagnent leur provenance.
Un échec numérique ou temporel reste un résultat exploitable comme échec si les sources sont intactes.
Une rupture d’intégrité impose de garder tous les CSV et médias comme preuves invalidées, sans interprétation admise.
Le code `2` conserve un critère échoué ou un traitement partiel ; le code `1` signale un refus ou une erreur globale.
Un code `2` sans rapport peut aussi venir d’une erreur de syntaxe ; lire `usage:`.
Le code seul ne garantit pas qu’un rapport ait pu être écrit.

### Retrouver les trois rôles dans le code

| Fichier | Rôle à examiner |
|---|---|
| [pixel_integrated_prf.py](../examples/pixel_integrated_prf.py) | Vérifier les entrées, convertir la covariance et appeler la primitive officielle |
| [reference_pixel_integrals.py](../examples/reference_pixel_integrals.py) | Intégrer directement la densité gaussienne par une autre méthode numérique |
| [qualify_pixel_integrated_prf.py](../examples/qualify_pixel_integrated_prf.py) | Parcourir les cas fixés, comparer, chronométrer et conserver chaque résultat |

Le centre est fourni aux deux calculs ; ces fichiers ne contiennent pas encore un estimateur de centre stellaire.

### Lire le bilan observé sur les tableaux ouverts

Les 32 cas et les 320 comparaisons de dérivées satisfont les critères publiés.
`execution_complete`, `numerical_passed`, `timing_passed`, `qualification_passed` et `all_sources_unchanged` valent `true`.
`all_generated_products_invalidated` vaut `false` ; `fits_files_opened` vaut `0`.
Les indicateurs de centre estimé, ajustement stellaire, modèle physique et banc réservé restent `false`.

| Contrôle | Maximum observé arrondi, sauf minimum | Limite fixée | Résultat |
|---|---|---|---|
| Convergence GL32/64 des valeurs | `7.216e-16` | `5e-11` | Admis |
| Convergence GL32/64 des dérivées | `2.331e-11` | `5e-11` | Admis |
| Erreur des valeurs intégrées | `5.551e-16` | `5e-10` | Admis |
| Erreur des dérivées | `2.109e-11` | `5e-7` | Admis |
| Écart de somme sur 81×81 au flux unitaire | `5.196e-14` | `5e-10` | Admis |
| Minimum sur 81×81 | `0` | Au moins `-5e-13` | Admis |
| Écart grille entière/coordonnées masquées | `0` | `5e-12` | Admis |

![Erreurs calculées pour les 32 cas fictifs ouverts : tous les cercles sont admis et restent sous la limite des valeurs intégrées](images/prf-qualification-ouverte.png)

**Lire sans image.** Le graphique représente l’erreur des valeurs intégrées, par flux unitaire, pour les cas numérotés de 0 à 31.
Le maximum vaut environ `5.551e-16`, sous la ligne de limite `5e-10`.
Un cercle signifie tous les critères du cas admis ; une croix signalerait au moins un refus.
La forme porte le statut ; la couleur le complète.
L’axe vertical logarithmique affiche de `1e-16` à `1e-6`, avec les erreurs inférieures regroupées à sa borne basse.
Cette échelle compare des puissances de dix ; les valeurs exactes restent dans le JSON et les CSV.
Les dérivées, coordonnées masquées et durées possèdent leurs propres contrôles dans le bilan.
La figure copie sans modification un rendu du parcours fictif exécuté ; ce n’est pas une capture d’écran.

## 5. Lire le chronométrage avec sa portée

Le chronométrage utilise 40 positions fictives sur une grille 49×49 et neuf masques géométriques fixes.
Ces positions distinctes réutilisent les 32 cas avec des origines entières différentes.
Les masques sont trois disques de rayons 10, 12 et 14, puis les quatre parités du disque 12.
Deux autres masques retirent un cœur de rayon 2, puis 3, du disque 12.
Chaque masque est évalué sur grille entière et sur coordonnées masquées, avec trois répétitions.
Le total est `40×9×2×3 = 2160` évaluations chronométrées.
Le budget de ces évaluations est 120 secondes ; son dépassement reste distinct des erreurs numériques.
La durée dépend de la machine et de son activité ; le rapport conserve ces informations.
Les durées incluent les boucles et comparaisons ; l’initialisation du module est chronométrée séparément.

| Mesure observée | Durée arrondie, secondes |
|---|---|
| Répétition 0, 720 évaluations | `0.409` |
| Répétition 1, 720 évaluations | `0.384` |
| Répétition 2, 720 évaluations | `0.382` |
| Total des 2160 évaluations | `1.176` |
| Exécution complète du lanceur, hors initialisation du module | `11.917` |
| Initialisation du module, séparée | `0.986` |

Les durées sont arrondies ; le JSON garde les nombres exacts.
Le total chronométré respecte le budget de 120 secondes sur cette machine seulement.
La provenance déclare Windows AMD64, 32 processeurs logiques et Python `3.13.6`.
L’estimation des tableaux vaut 96 Mio, sous le plafond de 256 Mio ; ce n’est pas le pic mémoire mesuré.

Ces évaluations ne sont pas 40 ajustements convergés ou une analyse d’archives.
Aucun optimiseur ne cherche un centre et aucun FITS n’est ouvert.
Les fonds, amplitudes par couleur Bayer et modèles de bruit attendent un futur contrat stellaire.
Une recette appliquée à ces tableaux ouverts ne mesure pas la récupération d’un objet naturel.

## 6. Résoudre un problème selon son symptôme

| Symptôme | Action et résultat à vérifier |
|---|---|
| Destination existante | Garder l’essai et choisir un nouveau nom |
| Version Photutils incompatible | Préparer la version demandée ; conserver le refus |
| Référence non convergée | Garder l’échec ; ne pas déclarer la comparaison réussie |
| Critère numérique échoué | Lire le cas et le critère ; garder les seuils fixés |
| Budget de temps dépassé | Distinguer ce dépassement des contrôles numériques |
| Source modifiée pendant le calcul | Garder tous les produits comme preuves invalidées |
| Somme d’une petite fenêtre inférieure à `1` | Lire la taille de fenêtre ; sa somme ne couvre pas tout le plan |

**Petite vérification.** Une erreur numérique assez faible prouve-t-elle que la forme décrit les étoiles réelles du Seestar ? Réponse : non.
Un futur estimateur exige son propre contrat, ses rôles et ses cas réservés avant mesure.
Aucun contrôle positif naturel, mouvement, identité, horloge ou position céleste n’est qualifié par cette étape.

## 7. Retrouver les sources

Photutils Developers. (s. d.). *GaussianPRF — photutils 3.1.1* [Documentation d’API]. Consulté le 13 décembre 2026, sur [la documentation officielle de GaussianPRF](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.GaussianPRF.html).

GNU Astrophotography Recycle. (2026). *T1-S2D-2 — qualifier le modèle intégré au pixel, sur tableaux fictifs* [Protocole numérique]. [Feuille de route](../ROADMAP.md#t1-s2d-2--qualifier-le-modèle-intégré-au-pixel-sur-tableaux-fictifs).

Les références expliquent les outils ; les cas, critères et budgets viennent du protocole du projet.
La cible reste WCAG 2.2 AA avec le critère de lecture 3.1.5 AAA.
Aucun essai débutant, audit global ou revue ISO formelle n’est annoncé.
