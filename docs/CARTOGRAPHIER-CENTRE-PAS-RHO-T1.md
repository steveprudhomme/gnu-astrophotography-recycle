# Cartographier un centre fictif avec le profil rho séparé

[English version](en/CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md).

**But.** Examiner seize surfaces H2 fictives avec la règle de pas `rho` S19, sans autre réglage.
Ce parcours accompagne `0.17.0-alpha.24`, équivalent de paquet `0.17.0a24`.
Le [plan S2D-20](../ROADMAP.md#t1-s2d-20--cartographier-le-centre-fictif-avec-le-profil-rho-séparé) fixe sélection, porte et limites avant les calculs.
**État des exécutions : registre fictif complet.** Les `400` cellules et la synthèse sont calculées ; la portée reste exploratoire.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer la grille et la porte avant de préparer les outils.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Disposer du plan et de la comparaison S16, de leur filiation H14 et des reçus S19 complets.
Les guides [S16](PROFILER-INFORMATION-CENTRE-T1.md) et [S19](ESSAYER-PAS-RHO-T1.md) décrivent ces préalables.
Les quatre images fictives existent déjà ; aucun générateur n’est lancé dans ce parcours.
Aucune image réelle, FITS, vérité lue ou hachée, archive USB, requête astronomique ou écriture D: n’intervient.
L’outil séparé `examples/profile_stellar_rho_information.py` n’ajoute aucune commande `gar`.

## 1. Lire une carte sans choisir une nouvelle position

Imagine une grille placée autour du centre déjà ajusté et conservé.
Chaque case impose un petit décalage du centre ; le calcul ajuste ensuite la forme et le fond.
La carte décrit comment le coût change quand ces paramètres compensent le décalage.
Le coût `Q` est la somme des carrés des écarts pondérés entre modèle et image.
Une carte moins haute n’est pas une nouvelle détection ou une précision instrumentale.

Le centre de la grille reste celui de la baseline historique, jamais une vérité du générateur.
Une baseline est le résultat de référence conservé avant cette expérience.
Les décalages `dx` et `dy` parcourent `[-0.5,-0.25,0,0.25,0.5]` en pixels.
L’ordre reste groupe, puis `dx` extérieur croissant et `dy` intérieur croissant.
Chaque cellule repart des nuisances originales de sa baseline, jamais du zéro ajusté ou d’une cellule voisine.
Les nuisances sont trois paramètres de forme dont les valeurs peuvent évoluer.
TRF, le solveur non linéaire, les ajuste avec un centre imposé.
BVLS, le solveur linéaire, résout les coefficients du fond et de la réponse.

![Schéma conceptuel fictif : seize zéros vérifiés dans les deux sens avant quatre lots de quatre-vingt-seize cellules](images/carte-centre-rho-t1.svg)

**Lire sans image.** Une grille de cinq lignes et cinq colonnes représente les décalages en pixels.
Sa case centrale `(0,0)` porte le centre historique conservé.
Seize origines doivent reproduire le coût historique, sans hausse ou baisse hors repère.
Leur sceau global précède les quatre lots de `96` cellules non nulles.
Les `16` zéros font partie des `400` ajustements maximum ; ils ne s’y ajoutent pas.
Le schéma ne montre aucune surface mesurée, meilleure position ou capture d’application.

## 2. Garder le mécanisme S19

Le [profil séparé S19](ESSAYER-PAS-RHO-T1.md) conserve un pas nominal absolu `rho` de `1e-4`.
Une log-largeur est un codage logarithmique qui garde une largeur positive.
Les deux log-largeurs gardent leurs règles relatives historiques ; les trois paramètres de forme peuvent évoluer.
Le pas de `rho` est sans unité, sans déplacement direct du centre en pixels.
Le signe SciPy et ses ajustements aux bornes restent conservés, avec six vraies évaluations résiduelles par Jacobien.
Un Jacobien décrit comment les écarts changent quand un paramètre varie.
Le cache par ajustement fournit seulement `f0`, résidu réellement calculé au même point en `float64`.
`float64` désigne des nombres sur `64` bits ; ce format permet de retrouver exactement le point numérique conservé.
Aucun appel n’est supprimé ou ajouté implicitement pour fournir cette base.

TRF, BVLS, modèle, tolérances et budgets restent ceux de S16/S19.
L’adaptateur exact `rho_absolute` S19 est fourni dans un espace de noms moteur copié à la fonction S16 inchangée.
Les sources historiques, seuils, anciens résultats et recettes restent préservés.
Le SHA-256 S19 épinglé est `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
Un mécanisme différent exigerait de nouveaux témoins avant les cellules, sans adaptation silencieuse.

## 3. Passer la porte bilatérale des seize zéros

Chaque origine vérifie deux coûts contre `Q0` historique : la reconstruction à coefficients historiques et le coût final zéro.
La porte exige `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb)) <= 1e-6`, égalité incluse.
Elle agit dans les deux sens : une baisse hors repère échoue aussi.
Le plancher `1` concerne les coûts faibles ; ce repère n’est pas une précision instrumentale.
Une amélioration ne fournit donc pas une nouvelle baseline adoptée pour faire passer la porte.

Conserver `Q0`, coût reconstruit, coût fixe, projection initiale, coût final et différences signées.
Les états, diagnostics, bornes et absences restent explicites.
Un échec ou incident bloque les `384` cellules non nulles avec leurs raisons.
Les origines terminées et non traitées restent conservées.
Les seize reproductions sont scellées avant toute cellule non nulle.
Aucun `Q0`, bloc marginal `Cc` ou facteur `I` historique n’est remplacé.

| Charge prévue | Nombre |
|---|---:|
| Images : `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless` | `4` |
| Groupes par image / surfaces | `4 / 16` |
| Grille par surface | `5×5 = 25` cellules |
| Zéros inclus, en premier | `16` |
| Autres cellules par image / total | `96 / 384` |
| Maximum d’ajustements | `400` |

Un incident réduit la charge ; ces plafonds ne sont pas des objectifs de consommation.
Un code `0` décrit un registre complet, sans garantir convergence de toutes les cellules ou validation scientifique.

## 4. Préparer, vérifier les zéros et calculer les quatre lots

**Recette exécutée sur les chemins de contrôle locaux.** Vérifier chaque résultat avant la phase suivante.
La préparation, les seize zéros, les quatre lots et la synthèse sont complets sur ces chemins.
Le premier `profile` était bloqué avant pixels et ajustements ; la reprise du 21 décembre conserve cet incident.
Les quatre lots repris et la synthèse terminent avec le code `0`, sans réglage après résultat.
**Conditions supplémentaires.** Publier et sceller code, tests et environnement avant les `400` cellules prévues.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances fixées.
Versions : Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Les variables demandent un fil de calcul, sans garantir son application.

Surveiller chaque vrai processus, avec limite de `600` secondes par phase.
Garder un pic inférieur à `4` Gio, plus de `1` Gio disponible et plus de `3` Gio libres sur C:.
Vérifier la fin d’une phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer le plan depuis les seuls JSON vérifiés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$planS19 = 'local/pas-rho/plan/plan.json'
$interventionS19 = 'local/pas-rho/intervention/intervention.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteS19 = (Get-FileHash $planS19 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention = (Get-FileHash $interventionS19 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py prepare $planS16 --expected-plan-sha $empreinteS16 --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --s19-plan $planS19 --expected-s19-plan-sha $empreinteS19 --intervention $interventionS19 --expected-intervention-sha $empreinteIntervention --output local/carte-centre-rho/plan
$LASTEXITCODE
```

**À vérifier.** La préparation complète rend `0` et écrit `plan.json`, sans pixels ou vérité.
Elle vérifie aussi les anciens `400` résultats, les vingt témoins scellés S19 et les vingt interventions avant pixels.

2. Calculer SHA-256 du seul plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\carte-centre-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 fournit `64` caractères hexadécimaux liés aux octets, sans qualification scientifique.

3. Exécuter les seize zéros avant les autres cellules.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py zero local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/carte-centre-rho/zero
$LASTEXITCODE
```

**À vérifier.** La porte réussie rend `0` et conserve `zero.json` avec `zero-seal.json`.
Une baisse hors repère bloque aussi la suite ; ne pas remplacer la baseline.

4. Calculer les `96` cellules non nulles de l’image `0`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 0 --output local/carte-centre-rho/image-0
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et écrit `profile.json` avec `profile-seal.json` dans `image-0`.

5. Calculer les `96` cellules non nulles de l’image `1`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 1 --output local/carte-centre-rho/image-1
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et garde les deux fichiers dans `image-1`.

6. Calculer les `96` cellules non nulles de l’image `2`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 2 --output local/carte-centre-rho/image-2
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et garde les deux fichiers dans `image-2`.

7. Calculer les `96` cellules non nulles de l’image `3`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 3 --output local/carte-centre-rho/image-3
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et garde les deux fichiers dans `image-3`.

8. Assembler les reçus scellés sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py summarize local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --profiles local/carte-centre-rho/image-0 local/carte-centre-rho/image-1 local/carte-centre-rho/image-2 local/carte-centre-rho/image-3 --output local/carte-centre-rho/summary
$LASTEXITCODE
```

**À vérifier.** La synthèse complète rend `0` et conserve `summary.json`, `report.md` et `surface.svg` décrit.

9. Lire les états et les comptes conservés.

```powershell
$synthese = Get-Content .\local\carte-centre-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code, zero_gate_passed | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\carte-centre-rho\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-rho-information-summary-1`.
Les autres schémas sont `gar-stellar-rho-information-plan-1`, `gar-stellar-rho-information-zero-1` et `gar-stellar-rho-information-profile-1`.

## 5. Lire la carte et traiter un arrêt

Comparer les `400` états aux mêmes identifiants S16 ; conserver toutes les différences signées.
Le coût fixe, la projection linéaire initiale et le coût final décrivent des étapes différentes.
Leur baisse ne doit pas être confondue.
La prédiction Gauss–Newton locale réutilise `I × deltaᵀ Cc⁻¹ delta`, seulement si ses prérequis historiques sont établis.
`delta` est le décalage imposé ; `Cc` est le bloc marginal centre historique.
Le facteur reste `I=max(1,Q0/(N-9))`, avec `N` valeurs retenues et les degrés de liberté historiques `N-9`.
Un bloc absent ou invalide rend la prédiction inconnue, sans zéro de remplacement.

Cette approximation locale n’est pas un Hessien non linéaire exact.
Aucune nouvelle covariance, probabilité, meilleure position, admission ou cause physique n’est calculée ou certifiée.
Les surfaces restent conditionnelles aux arrêts reçus, sans preuve de minimum global.
Les images et cas sont connus ; aucune validation indépendante ou généralisation ne découle de cette carte.
H2 réel et la grande fouille restent différés ; un nouveau domaine exige un banc déclaré avant analyse.

| Symptôme | Action et résultat à vérifier |
|---|---|
| Empreinte ou filiation refusée | Reprendre le reçu exact et ses sources ; ne pas substituer un autre résultat |
| Porte zéro échouée, même par amélioration | Garder les valeurs et raisons ; les `384` autres cellules restent bloquées |
| Échec numérique ordinaire | Conserver la cellule, son état et ses diagnostics disponibles |
| Incident de source, données, cache ou ressources | Arrêter la phase ; garder les cellules restantes avec leur raison |
| Code `2` ou produit incomplet | Garder stderr avant dossier, puis les preuves de progrès et d’incident disponibles |

Aucun retry, autre départ ou pas de secours ne remplace un cas défavorable.
Une synthèse complète peut inclure des échecs numériques déclarés ; elle ne devient pas une réussite scientifique.

**Petite vérification.** Les seize zéros sont inclus dans les quatre cents cellules.
Une baisse hors repère échoue à la porte, comme une hausse.
Le zéro ajusté ne devient pas le départ des cellules voisines.

## 6. Point historique : arrêt partiel du 17 décembre 2026

Le premier essai compte `8` tests réussis et `6` erreurs de fixture liées au champ `group_order`.
Après correction de cette fixture, les `6` tests ciblés passent, puis les `14` passent dans la copie propre.
Le code scientifique reste inchangé ; la première passe n’était pas entièrement réussie.
Le gel publié est `9ceeee5b4d20c5079b7ced18bcb496640d906678`.
L’outil conserve SHA-256 `ba3d5bf45d052b9ff31e49a1525db82c8d1625b5606c0b5805174ad5e525ee0a`.

La préparation et les seize zéros se terminent avec le code `0`.
La revue confirme la porte bilatérale `1e-6`, avec un écart relatif maximal d’environ `1,4390475e-10`.
Aucune nouvelle baseline n’est adoptée.

| Objet constaté | État ou nombre |
|---|---:|
| Zéros calculés / ajustements de nuisances | `16 / 16` |
| Résidus, préparation et réévaluation finale incluses | `256` |
| Diagnostics complets | `16` |
| Cellules non nulles calculées | `0 / 384` |
| Synthèse et surfaces assemblées | non exécutées |

Les huit origines bruitées s’arrêtent sur `ftol`, statut `2`, critère de variation du coût.
Les huit sans bruit s’arrêtent sur `xtol`, statut `3`, critère de petit pas.
Ces arrêts ne certifient aucun minimum global.

Le premier `profile` de l’image `0` rend le code `2` avant lecture des pixels ou ajustement.
La garde refuse un dossier parent que le coordinateur n’avait pas préparé ; c’est un incident de coordination conservé.
Les gardes ne sont donc pas présentées comme globalement vides.
Le coordinateur crée ensuite ce parent et prépare un lanceur privé `v2` distinct, sans modifier les anciens helpers ou élargir leurs droits.
La clarification est publiée dans `20f7ec5` ; ce lanceur `v2` n’est pas exécuté.

Le seuil de quota de `50 %` restant est observé ; aucun autre calcul scientifique n’est lancé.
Les `384` cellules et la synthèse restent non exécutées ; les `400` cellules ne sont pas déclarées calculées.
La PR reste en brouillon et `main` conserve `0.17.0-alpha.23` à cet arrêt.
Les commandes prévues ci-dessus ne constituent pas une reproduction complète vérifiée.

Aucune carte nouvelle, covariance, meilleure position, admission ou généralisation n’est déduite des seuls zéros.
H2 réel et la grande fouille restent différés ; les résultats historiques sont conservés.
La reprise exige de suivre le plan et les preuves de cet arrêt, sans réglage après résultat.

## 7. Reprise complète du registre fictif, le 21 décembre 2026

Le plan de reprise est publié dans `7a8b7ea`, avant les nouveaux calculs.
Le lanceur `v2` termine les quatre lots de `96` cellules, puis la synthèse, avec le code `0`.
Ces cinq phases n’enregistrent aucun nouvel incident de garde.
Le premier arrêt de code `2` reste conservé ; les gardes ne sont pas présentées comme toujours vides.
Les seize zéros validés et les quatorze tests propres ne sont pas rejoués pendant cette reprise.
Les sources scientifiques, paramètres, anciennes mesures et références restent inchangés.

| Objet observé dans le registre final | Nombre |
|---|---:|
| Images fictives / surfaces | `4 / 16` |
| Zéros / cellules non nulles | `16 / 384` |
| Cellules calculées / ajustements de nuisances | `400 / 400` |
| Diagnostics complets | `400` |
| Résidus totaux, avec préparation et réévaluation finale | `14548` |
| Échecs numériques / cas non exécutables | `0 / 0` |
| Ajustements libres du centre | `0` |

La synthèse conserve `summary.json`, `report.md` et `surface.svg`.
Les stencils complets restent dans les phases scellées ; leurs références sont conservées dans la synthèse.
Un stencil est l’ensemble des points voisins utilisés pour calculer une dérivée.
La figure publique ci-dessus reste un schéma conceptuel, sans représenter ces surfaces mesurées sur images fictives.

| Comparaison aux mêmes cellules S16, repère `1e-6` | Nombre |
|---|---:|
| Coût plus faible au-delà du repère | `19` |
| Accord dans le repère, égalité incluse | `381` |
| Coût plus élevé au-delà du repère | `0` |

Un coût plus faible signifie des écarts modèle-image globalement réduits, au même centre imposé.
Il ne correspond pas à un nouvel objet détecté et ne certifie pas un nouveau minimum global.
Les `384` différences de coût non nulles restent positives par rapport à `Q0` historique.
Aucune cellule gagnante ou nouvelle position n’est choisie.

La prédiction Gauss–Newton historique est disponible pour les `400` cellules.
Elle reste une approximation locale, sans nouvelle covariance ou Hessien non linéaire exact.
Les références `Q0`, `Cc` et `I` restent historiques ; leur présence ne qualifie pas une mesure réelle.
Ces quatre images et leurs cas étaient connus avant l’essai ; aucune généralisation indépendante n’est démontrée.
Les `400` valeurs `optimality` dépassent `1e-8` ; le critère de gradient `gtol` n’est donc pas atteint.
`optimality` est une mesure liée au gradient du calcul, sans unité de précision en pixels.
Les statuts d’arrêt ne prouvent pas la stationnarité ou un nouveau minimum global.
La décision d’intégration de la PR `66` suit la revue ; elle n’est pas présumée par ce bilan.
H2 réel et la grande fouille restent différés ; aucune recette corrective n’est adoptée.
