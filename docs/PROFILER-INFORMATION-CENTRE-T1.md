# Profiler l’information du centre sur quatre bases fictives

[English version](en/PROFILER-INFORMATION-CENTRE-T1.md).

**Suite distincte.** La [trace des arrêts](TRACER-ARRETS-NUISANCES-T1.md) examine les dix-neuf cas conservés et un témoin.
Elle garde les résultats de ce bilan et vérifie leur reproduction avant de lire les conditions d’arrêt.

**But.** Examiner comment la forme et le fond peuvent compenser un déplacement imposé du centre.
Ce parcours accompagne `0.17.0-alpha.20`, équivalent de paquet `0.17.0a20`.
Il examine H2 du [protocole préparé](PROTOCOLE-HYPOTHESES-T1.md#6-h2--profiler-le-centre-avec-les-nuisances-libres).
Le [plan S2D-16](../ROADMAP.md#t1-s2d-16--profiler-linformation-du-centre-sur-quatre-bases-fictives) fixe les entrées, paramètres et arrêts.
**État des exécutions : complet sur le banc fictif connu.** La section 6 distingue le bilan de la charge prévue.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer le dessin et le témoin algébrique avant les commandes.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Disposer des sorties fictives H14 conservées, avec manifeste, prédictions des conditions `0/7` et leurs sceaux intacts.
Le [guide H14](DEPARTS-NUMERIQUES-T1.md) décrit ces produits ; le lot H2 réservé réutilise son banc conservé.
Les chemins de la section 4 désignent ces sorties fictives déjà disponibles.
Une reconstruction publique H14 distincte est décrite si elles manquent ; une entrée différente reste refusée.
Aucune image réelle, FITS, USB, requête astronomique ou écriture D: n’intervient.
Les phases H2 n’ouvrent et ne hachent aucune vérité du générateur, même lors de l’assemblage final.
Aucune commande `gar` n’est ajoutée par `examples/profile_stellar_centre_information.py`.

## 1. Fixer un centre et laisser d’autres paramètres répondre

Un ajustement cherche des paramètres qui réduisent l’écart entre modèle et données.
Un profil fixe une valeur du centre, puis ajuste seulement les paramètres autorisés autour de cette valeur.
La forme et le fond sont ici des paramètres de nuisance : ils participent au modèle sans être le centre étudié.
Ils ne sont pas des erreurs à supprimer.

Imagine une marque sur une feuille souple.
Déplacer la marque et étirer la feuille peut produire des descriptions voisines.
Pour savoir ce que le déplacement change, nous le fixons et observons la compensation permise par le modèle.
Cette analogie ne représente ni un instrument ni une cause physique.

Le centre de la grille est le centre ajusté H14 déjà conservé, jamais la vérité du générateur.
Chaque axe reçoit `[-0.5,-0.25,0,0.25,0.5] pixel` autour de cette baseline.
Une baseline est le résultat de référence conservé avant ce nouveau calcul.
Une cellule fixe les deux coordonnées du centre ; aucun ajustement libre du centre n’est lancé.
Une cellule hors des bornes historiques `guide±6 pixels` reste non exécutable, sans déplacement ou remplacement.

![Schéma conceptuel fictif : centre conservé, grille de vingt-cinq cellules, nuisances locales et porte des seize zéros](images/profil-information-centre-t1.svg)

**Lire sans image.** Une grille de cinq colonnes et cinq lignes représente les décalages relatifs en pixels.
La case centrale `(0,0)` porte le centre ajusté conservé ; elle n’est pas une vérité connue.
Dans chaque case, le centre reste fixe, tandis que forme et fond sont ajustés localement.
Les seize zéros passent avant les autres cases ; un seul échec bloque les `384` autres cellules.
Les zéros sont inclus dans les `400` cellules, sans double compte.
Le dessin ne contient ni surface mesurée, photo ou capture d’application.

## 2. Conserver le problème numérique

Les quatre bases sont `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless`, dans cet ordre.
Leurs groupes natifs `00/01/10/11` forment seize problèmes, ancrés sur les résultats H14 de départ zéro scellés.
Ce banc est connu : aucune étude en aveugle ou validation indépendante des données n’est annoncée.

Guide, fenêtre native, rayon `12`, indices globaux, masque natif avant parité et pixels restent fixes.
Le fond médian et le proxy scalaire D7 sont reconstruits une seule fois par groupe sur ces pixels exacts.
Un proxy est un indicateur de bruit ; il ne doit pas être remplacé par le sigma générateur `250 ADU`.
Aucun poids, masque ou fond médian n’est recalculé par cellule.

La cellule ajuste seulement `log_sigma_x`, `log_sigma_y` et `rho` : largeur de forme et corrélation.
Leurs bornes D7 restent inchangées.
À chaque résidu, la projection linéaire résout quatre coefficients : réponse positive, constante et deux pentes du fond.
Les colonnes du fond restent `1,x-guide_x,y-guide_y`.
Le centre imposé ne devient pas une variable de cette recherche.

Chaque cellule repart de la même forme historique, sans reprendre la cellule voisine ou un meilleur résultat.
Les coefficients linéaires historiques restent conservés ; la projection les résout à nouveau, sans les utiliser comme départs du solveur non linéaire.
Le résidu est réévalué à la solution finale avant conservation des coefficients, sans cache issu d’une dérivée perturbée.

| Réglage fixé | Valeur |
|---|---|
| Solveur non linéaire / linéaire | `TRF / BVLS` D7 |
| Jacobien | Trois points ; `diff_step=1e-4` |
| Échelle / perte | `x_scale=jac` / linéaire |
| Tolérances | `1e-8` |
| Plafond des évaluations / appels résiduels | `300 / 4000` |

Le Jacobien décrit comment le modèle change quand ses paramètres changent.
TRF ajuste les trois paramètres de forme ; BVLS résout les coefficients linéaires sous contraintes.
Ces réglages définissent une recherche locale des nuisances, sans garantie de minimum global.
Sources H14, D7 et PRF, paramètres, seuils et anciens résultats restent conservés.
La PRF décrit la réponse d’un point lumineux dans les pixels.

## 3. Passer les zéros avant les autres cellules

L’objectif `Q` est la somme pondérée des carrés des résidus.
La reconstruction du modèle historique complet doit reproduire son `Q0` conservé à `1e-6` relatif.
Chaque origine profilée doit aussi reproduire ce `Q0` à `1e-6` relatif.
Une amélioration supérieure à cette tolérance constitue également un échec de porte.
Ne pas remplacer la baseline ni recentrer la grille pour faire réussir le contrôle.

La différence relative est `abs(a-b)/max(1,abs(a),abs(b))`.
Un seul zéro non reproduit bloque les `384` autres cellules.
Une augmentation finale au-delà de `1e-6` relatif face au premier résidu reste un échec explicite.
Conserver les différences signées ; une amélioration négative n’est pas ramenée artificiellement à zéro.

| Charge prévue | Nombre |
|---|---:|
| Images fictives retenues / groupes par image | `4 / 4` |
| Problèmes | `16` |
| Grille par problème | `5×5 = 25` cellules |
| Zéros inclus, exécutés en premier | `16` |
| Autres cellules par lot image | `4×24 = 96` |
| Autres cellules, quatre lots | `384` |
| Total incluant les zéros | `400` |

Conserver `Q` à nuisances fixes, `Q` après projection linéaire à forme initiale et `Q` final.
Garder convergence, bornes, comptes, paramètres, échecs et cellules non exécutables avec leurs raisons.
Ces résultats diagnostiques ne recalculent aucune admission D7.

## 4. Préparer le plan et produire les profils

**Conditions supplémentaires.** Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et l’environnement scellé prévus.
Pour reproduire H2, utiliser une copie propre du gel `53c980ed6355e2b2472bc7ad41a01906a669239f`, version `0.17.0-alpha.20`.
Publier et sceller les sources et tests avant de traiter les quatre bases choisies.
Les versions fixées restent Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des bibliothèques, de l’interpréteur et des sources, avec la configuration numérique.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; conserver les anciennes sorties.
Les trois variables demandent un fil de calcul, sans garantir son application.

Chaque phase est séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio.
Garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Ne pas commencer une phase dépendante avant la fin vérifiée de la précédente.
Les commandes ne remplacent pas cette surveillance extérieure.

**Seulement si les sorties H14 manquent.** Utiliser la source H14 figée au gel `7c241e5`, avec les dépendances ci-dessus.
Cette reconstruction distincte crée le banc complet et deux lots de prédiction complets, jamais un faux reçu partiel.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

```powershell
foreach ($condition in @(0,7)) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**À vérifier.** Les phases H14 complètes rendent `0` ; chaque prédiction possède son sceau.
La génération crée `72` bases ; les deux prédictions traitent `18` images, avec `360` clones et `16` contrôles directs.
Ces `376` ajustements H14 sont séparés des `400` cellules H2 ; H2 ne les ajoute pas à ses comptes.
La préparation H14 écrit et hache ses propres réponses, dans cette étape distincte de génération.
Les prédictions H14 `0/7` et les quatre commandes H2 ne lisent ni ne hachent ce fichier de vérité.
Ne pas exécuter `H14 compare` ni ouvrir ou hacher la vérité ; seuls les deux lots scellés sont nécessaires ici.
Reprendre ensuite avec ces sorties intactes ; ne pas écraser un ancien banc.

1. Préparer le plan depuis les seuls JSON H14 conservés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py prepare local/departs-numeriques/bank --predictions local/departs-numeriques/predict-0 local/departs-numeriques/predict-7 --output local/profil-centre/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et crée `plan.json`, sans lire les pixels ou la vérité.
Elle épingle manifeste, deux prédictions et sceaux ; aucun nouveau banc n’est généré.

2. Calculer l’empreinte du seul plan préparé.

```powershell
$empreinte = (Get-FileHash .\local\profil-centre\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** L’empreinte SHA-256 contient `64` caractères hexadécimaux liés aux octets du plan.
Ne pas ouvrir ou hacher un fichier de vérité pour cette étape.

3. Vérifier les seize origines avant tout autre profilage.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py zero local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --output local/profil-centre/zero
$LASTEXITCODE
```

**À vérifier.** Une porte complète réussie rend `0` et crée `zero.json` et `zero-seal.json`.
Un code `2`, un zéro non reproduit ou un produit incomplet arrête la suite.
Conserver l’incident ; ne pas régler la baseline pour passer la porte.

4. Profiler les quatre lots d’images dans l’ordre fixé.

```powershell
foreach ($imageIndex in 0..3) {
    $sortie = "local/profil-centre/profile-$imageIndex"
    .\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py profile local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --image-index $imageIndex --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Profilage interrompu / Profiling stopped: $imageIndex" }
}
```

**À vérifier.** Chaque lot complet rend `0` et crée `profile.json` et `profile-seal.json`.
Il conserve les `96` cellules non nulles prévues de cette image, sans double compte des zéros.
Une cellule hors bornes reste non exécutable ; aucun point n’est déplacé.

5. Assembler les profils sans accès à la vérité.

```powershell
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py compare local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --profiles $profils --output local/profil-centre/comparison
$LASTEXITCODE
```

**À vérifier.** Un assemblage complet rend `0`, avec `comparison.json`, `report.md` bilingue et `surface.svg`.
Cette phase n’importe aucun calculateur numérique et ne lit ni ne hache la vérité.
Le code `0` indique un produit complet, sans qualification scientifique implicite.

6. Lire les comptes et le rapport conservés.

```powershell
$comparaison = Get-Content .\local\profil-centre\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, zero_gate_passed, truth_opened, truth_hashed, native_modules_imported_by_compare | ConvertTo-Json
$comparaison | Select-Object new_covariance_computed, historical_decisions_changed, best_cell_selected, warm_starts_used, physical_cause_inferred, real_images_authorized, exact_nonlinear_hessian, global_nuisance_minimum_verified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 12
$comparaison.algebra_controls | Select-Object control_id, answers_match, numerical_fit_performed, physical_uncertainty_inferred | ConvertTo-Json
Get-Content .\local\profil-centre\comparison\report.md
```

**À vérifier.** Séparer `computed`, `not_executable` et `failed` : calculé, non exécutable et échoué.
Le schéma attendu est `gar-stellar-centre-information-comparison-1` ; `counts.free_centre_fits` vaut `0`.
Les absences et prédictions inconnues ne deviennent jamais zéro.

## 5. Comparer à une approximation locale

La covariance historique du centre inclut les liens avec les autres paramètres ; son bloc est marginalisé.
Aucune nouvelle covariance, intervalle de confiance ou probabilité de cause n’est calculée.
La prédiction descriptive Gauss–Newton est `I × deltaᵀ Ccentre⁻¹ delta`.
`delta` est le déplacement imposé ; `Ccentre` est le bloc centre historique.
Le facteur reste `I=max(1,Q0/(N−9))`, avec degrés de liberté historiques `N−9`, jamais `N−7`.
`N` désigne le nombre de valeurs retenues.
Un bloc absent, singulier ou non défini positif rend la prédiction inconnue, sans remplacement par zéro.

Gauss–Newton est une approximation locale, pas le Hessien non linéaire exact.
Le Hessien décrit une courbure du problème ; ces deux objets ne sont pas interchangeables.
Un désaccord ne démontre ni bogue, cause physique ou précision absolue.
Le profil des nuisances reste une solution locale, sans preuve de minimum global.

**Témoin algébrique fictif.** Avec scalaires sans unité, poser `Q=1+(x-u)^2+y²+0.01u²`.
La nuisance `u` peut compenser `x` ; son profil vaut `1+x²/101+y²`, avec bloc `diag(101,1)`.
Le témoin sans couplage est `1+x²+y²+u²`.
Ces expressions expliquent une compensation ; elles ne sont ni photos ni résultats des quatre bases.

Conserver les écarts au modèle local, les signes et les cas inconnus, sans sélectionner le meilleur centre.
Aucune admission, identité, orientation, horloge UTC, mobilité ou précision instrumentale n’est déduite.
Un futur H2 réel exige un autre plan publié ; T1 et la grande fouille restent derrière leurs portes.

**Petite vérification.** Les seize zéros font partie des quatre cents cellules.
Le centre de la grille est le centre ajusté conservé, jamais la vérité.
Une approximation locale n’est pas le Hessien exact.

## 6. Bilan observé sur les quatre bases fictives

Le gel `53c980ed6355e2b2472bc7ad41a01906a669239f` a précédé les exécutions réservées.
Le programme scientifique est resté inchangé depuis sa publication initiale `0f29751`.
Une première passe donnait `28` tests réussis et une fixture en échec.
Après correction de cette fixture, les `29` tests réussissent dans la copie propre, sans contrôle sauté.
La préparation, les zéros, les quatre profils et l’assemblage rendent tous `0`, dans cet ordre.

| Objet constaté dans `comparison.json` | Nombre |
|---|---:|
| Images / problèmes | `4 / 16` |
| Zéros inclus / autres cellules | `16 / 384` |
| Total des cellules / ajustements de nuisance | `400 / 400` |
| Cellules calculées / non exécutables / échouées | `400 / 0 / 0` |
| Ajustements libres du centre | `0` |
| Prédictions quadratiques inconnues | `0` |

Les seize origines passent la porte ; aucune cellule n’a de borne active dans ce relevé.
La revue interne en lecture seule confirme ces comptes et les témoins, sans nouvelle optimisation.
De petites différences signées sont conservées au zéro, avec contrôle réussi ; aucune cause ne leur est attribuée ici.
Les deux témoins algébriques réussissent, avec `answers_match=true` et `numerical_fit_performed=false`.
Ils vérifient leurs expressions déclarées, sans devenir une validation des images ou d’un instrument.

`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` et `zero_gate_passed` valent `true` au dernier contrôle d’intégrité.
`truth_opened`, `truth_hashed` et `native_modules_imported_by_compare` valent `false`.
Les phases H2 n’ont ni lu ni haché la vérité ; le comparateur n’a importé aucun module numérique natif.
`new_covariance_computed`, `historical_decisions_changed`, `best_cell_selected`, `warm_starts_used` et `physical_cause_inferred` valent `false`.
`real_images_authorized`, `exact_nonlinear_hessian` et `global_nuisance_minimum_verified` valent également `false`.

Ce registre conserve des profils locaux de nuisance, pas des minima globaux démontrés.
Dans `19` cellules non nulles sans bruit, `Q_final=Q_initial_projection` et la forme reste inchangée, malgré une convergence déclarée.
Ces cellules ne sont pas `19` échecs techniques supplémentaires.
Les détails expliquant pourquoi le calcul s’est arrêté n’ont pas été conservés.
Il manque notamment `optimality`, une mesure numérique liée au gradient, la variation locale de l’objectif selon les paramètres.
Le solveur l’utilise dans un critère d’arrêt ; elle ne donne ni intervalle de confiance ni garantie globale.
La cause de ces arrêts reste inconnue.
La prochaine étape doit tracer ces arrêts sur les seules données fictives, avant toute interprétation réelle de H2.
La recette de S16 reste inchangée après le réservé.
Les écarts à Gauss–Newton restent descriptifs ; ils ne vérifient pas un Hessien non linéaire exact.
Les conditions `c0/c7` changent simultanément phase, largeur et coefficient ; elles ne séparent pas ces trois effets.
Les comparaisons restent propres à chaque base, sans intervalle de confiance, précision absolue, nouvelle admission ou cause physique.
Ces résultats fictifs ne valident aucune observation réelle ; un futur H2 réel exige un plan distinct.

Les lectures PowerShell des seuls `comparison.json` et `report.md` synthétiques ont été vérifiées, sans relancer les calculs.
Les `84` chapitres précédents sont conservés octet par octet ; les huit blocs PowerShell restent identiques dans les quatre supports.
Les douze cibles locales des guides et leurs ancres ont été vérifiées.
Le SVG conceptuel reste distinct d’une surface calculée ; ses rendus locaux large et étroit ont été inspectés.
Les preuves documentaires restent dans `local/s2d16-control/docs/`, avec le résumé `local/s2d16-control/docs-source-review.json`.
Cette revue n’est ni un audit global d’accessibilité, un essai clavier du lecteur GitHub ou un essai débutant.
