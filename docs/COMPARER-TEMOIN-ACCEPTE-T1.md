# Comparer des profils avec un témoin, sur deux zones fictives

[English version](en/COMPARER-TEMOIN-ACCEPTE-T1.md).

**But.** Comparer deux zones inventées avec les mêmes règles, sans confondre leurs références.
Ce guide accompagne `0.17.0-alpha.26`, équivalent de paquet `0.17.0a26`.
Le [plan S22](../ROADMAP.md#t1-s2d-22--comparer-les-refus-à-un-témoin-historique-accepté) précède le code et fixe les limites.
**État : en attente.** Aucun résultat fictif ou réel n’est présumé ici.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Comprendre les deux rôles

Un témoin est un point de comparaison ; il ne donne pas automatiquement la réponse vraie.
Dans l’essai réel privé, le témoin est accepté par les anciennes règles dans les groupes `00` et `01`.
Il est choisi dans l’ordre historique avant de regarder les nouveaux résultats, sans classement selon leur luminosité.
Accepté par ces règles ne signifie pas position vraie ou précision instrumentale vérifiée.
Le [lot S21](ESSAYER-PROFIL-RHO-REEL-T1.md) garde ses refus et leurs résultats ; ils ne sont pas renommés acceptés.

Dans l’atelier fictif public, deux zones portent les rôles `reference` et `witness`.
Ces noms sont des étiquettes de parcours, pas des vérités astronomiques.
Le programme calcule réellement quatre références initiales, appelées aussi `baselines`, sans forcer de décision acceptée/refusée.
Chaque zone garde ses propres pixels, guide, masque, fond et poids.
Le guide est le centre autour duquel les pixels sont retenus ; le masque indique les pixels exclus.

![Schéma conceptuel fictif : deux zones gardent leurs références avant une comparaison par groupe et décalage](images/temoin-accepte-t1.svg)

**Lire sans image.** Une image inventée contient deux zones et quatre références initiales calculées.
Chaque rôle vérifie ses deux zéros avant les autres cellules.
Les deux rôles peuvent produire cent cellules fictives maximum, en plus des quatre calculs initiaux.
La comparaison associe les mêmes groupes et décalages, sans mélanger leurs références ou remplacer les inconnues par zéro.
Le dessin explique le parcours, sans montrer des pixels mesurés ou une capture de l’application.

Le coût `Q` additionne les carrés des écarts pondérés entre modèle et image.
Pondérer signifie appliquer à chaque écart un poids conservé pendant la comparaison.
Chaque référence garde son propre coût historique `Q0`.
Le zéro impose son centre initial, sans décalage.
Les coûts reconstruits et zéro sont comparés à leur `Q0` : `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, égalité incluse.
Une baisse hors repère bloque aussi la suite ; elle ne crée pas une nouvelle référence adoptée.
Le repère n’est pas une précision instrumentale.
Chaque groupe suit une grille `5 × 5`, avec `[-0.5,-0.25,0,0.25,0.5]` pixels par axe.
L’ordre reste `00`, puis `01`, avec décalage horizontal extérieur et vertical intérieur croissants.

## 2. Garder le même calcul

Le [profil fictif précédent](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) explique la règle séparée de `rho`.
`rho` décrit un paramètre de forme ; son pas nominal `1e-4` est sans unité, sans déplacement direct du centre.
Les deux log-largeurs gardent leurs règles historiques.
Une log-largeur code une largeur par son logarithme ; cette représentation garde la largeur positive.
TRF, le solveur non linéaire, ajuste la forme au centre imposé.
BVLS, le solveur linéaire, résout les coefficients de fond et de réponse à chaque résidu.
Un résidu est un écart pondéré entre modèle et donnée.

SciPy est la bibliothèque de calcul utilisée ici.
Le Jacobien décrit comment les résidus varient quand un paramètre change.
Chaque Jacobien garde six véritables appels de résidu, avec les ajustements SciPy aux bornes.
Le cache, mémoire temporaire du calcul, fournit seulement `f0`, résidu déjà calculé au même point exact.
Les nombres utilisent `float64`, un codage sur 64 bits permettant de retrouver ce point numérique.
Aucun appel caché ne remplace une base absente.
Chaque cellule repart de sa référence originale, jamais d’un zéro ajusté ou d’une voisine.

Les sources S16 et S19, moteurs, seuils, masques, poids et références historiques restent conservés.
FITS est un format de fichier qui garde une image avec ses informations.
Le lecteur natif applique `BSCALE` et `BZERO` une seule fois : ces balises FITS décrivent l’échelle et le décalage des valeurs.
Il ne dématrice, retourne ou rééchantillonne pas l’image.
Les coordonnées gardent leur origine native ; aucun autre fichier n’est choisi pour faire passer une porte.

## 3. Exécuter seulement l’atelier fictif

Utiliser les sources de cette version et l’interpréteur `.venv` à la racine du projet.
Un interpréteur exécute les instructions Python ; `.venv` contient cet outil et les bibliothèques propres au projet.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Préparer leurs parents avant le processus surveillé, sans élargir les droits du calcul.
Surveiller le vrai processus : `600` secondes par phase et pic inférieur à `4` Gio.
Garder une RAM libre supérieure à `1` Gio.
Garder plus de `3` Gio libres sur C: ; vérifier chaque fin avant la phase suivante.
Gio est une unité de taille pour la mémoire ou les fichiers.
Ces commandes ne remplacent pas une surveillance extérieure.
Publier et sceller code, tests et environnement avant les essais sélectionnés.

1. Créer l’image et ses références fictives.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py demo --output local/atelier-temoin
$LASTEXITCODE
```

**À vérifier.** `demo` crée seulement `demo.fit`, `synthetic-receipt.json` et le manifeste `plan.json`, avec quatre références réellement calculées.
Aucune cellule de grille n’est exécutée dans cette première commande.

2. Préparer le plan des deux rôles depuis le manifeste fictif.

```powershell
$manifeste = 'local/atelier-temoin/plan.json'
$empreinteManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py prepare $manifeste --expected-manifest-sha $empreinteManifeste --output local/atelier-temoin/prepare
$LASTEXITCODE
```

**À vérifier.** La préparation complète écrit `prepare/plan.json`, sans ouvrir les pixels.
Les options S21 sont absentes pour la démonstration ; aucun rapport réel ne doit les remplacer.

3. Calculer l’empreinte du plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-temoin\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** L’empreinte identifie les octets du plan ; ce n’est pas une qualification scientifique.

4. Vérifier les deux zéros fictifs du rôle `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --output local/atelier-temoin/reference-zero
$LASTEXITCODE
```

**À vérifier.** Une porte passée garde `zero.json` et `zero-seal.json`.
Si la porte échoue, garder la frontière et passer directement à l’étape 6.

5. Si la porte passe, calculer les autres cellules du rôle `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero --output local/atelier-temoin/reference-profile
$LASTEXITCODE
```

**À vérifier.** Le registre conserve `profile.json` et `profile-seal.json`, avec les échecs explicites.
En cas d’incident de source ou de ressources, arrêter et conserver les journaux.

6. Assembler les états du rôle `reference`.

```powershell
$profilReferenceArgs = @()
if (Test-Path 'local/atelier-temoin/reference-profile/profile.json') {
    $profilReferenceArgs = @('--profile', 'local/atelier-temoin/reference-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero @profilReferenceArgs --output local/atelier-temoin/reference-summary
$LASTEXITCODE
```

**À vérifier.** La liste d’arguments reste vide si aucun profil n’existe ; aucune convergence n’est inventée.
La synthèse garde `summary.json`, `report.md` et `surface.svg`.

7. Vérifier les deux zéros fictifs du rôle `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --output local/atelier-temoin/witness-zero
$LASTEXITCODE
```

**À vérifier.** Les mêmes portes s’appliquent, y compris après une baisse hors repère.
Si la porte échoue, garder la frontière et passer directement à l’étape 9.

8. Si la porte passe, calculer les autres cellules du rôle `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero --output local/atelier-temoin/witness-profile
$LASTEXITCODE
```

**À vérifier.** Chaque cellule repart de sa référence originale, jamais d’un zéro ajusté ou d’une voisine.

9. Assembler les états du rôle `witness`.

```powershell
$profilTemoinArgs = @()
if (Test-Path 'local/atelier-temoin/witness-profile/profile.json') {
    $profilTemoinArgs = @('--profile', 'local/atelier-temoin/witness-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero @profilTemoinArgs --output local/atelier-temoin/witness-summary
$LASTEXITCODE
```

**À vérifier.** Le registre conserve les états calculés, restants et bloqués, sans les confondre.

10. Comparer les deux synthèses fictives.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py compare local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --reference local/atelier-temoin/reference-summary --witness local/atelier-temoin/witness-summary --output local/atelier-temoin/comparison
$LASTEXITCODE
```

**À vérifier.** La comparaison lit seulement les JSON et vérifie leurs empreintes, rôles, plans et sceaux.
Elle écrit `comparison.json`, `report.md` et `comparison.svg`.

11. Lire le bilan fictif conservé.

```powershell
Get-Content 'local/atelier-temoin/comparison/comparison.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content 'local/atelier-temoin/comparison/report.md'
```

**À vérifier.** Les mêmes groupes et décalages sont appariés ; une paire absente reste inconnue, sans zéro de remplacement.

12. Si elles sont disponibles, examiner les données des vues fictives.

```powershell
if (Test-Path 'local/atelier-temoin/witness-zero/fixed-views.json') {
    Get-Content 'local/atelier-temoin/witness-zero/fixed-views.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
}
```

**À vérifier.** `fixed-views.json` et `fixed-views.svg` décrivent les quatre références dans le dossier du zéro témoin.
Leur rendu ne relit pas le FITS et ne lance aucun nouvel ajustement.

## 4. Lire les vues sans confondre affichage et calcul

Les données sont les valeurs retenues dans l’image.
Le modèle fixe est une prédiction calculée avec les paramètres initiaux, sans les réajuster.
Le résidu montre l’écart entre données et modèle ; le calcul conserve sa pondération historique.
Une évaluation PRF calcule la lumière prédite par le modèle ; elle n’est pas un nouvel ajustement.
Les vues utilisent au maximum quatre évaluations PRF fixes supplémentaires, sans changer les pixels analysés.
Les mêmes échelles d’affichage déterministes servent entre cas comparés, avec masque et parité indiqués.
Une échelle d’affichage transforme les valeurs en niveaux visibles, sans remplacer les données du calcul.
La parité indique le groupe des pixels dans la trame native.
Aucune interpolation, valeur intermédiaire fabriquée, ne change ces pixels d’analyse.

Les coûts absolus ne sont pas comparables comme si luminosités, fonds et bruits étaient identiques.
Chaque référence garde son propre `Q0`, ses poids et le bloc marginal de covariance `Cc`.
Une covariance est un tableau décrivant les variations liées des paramètres.
La prédiction locale Gauss–Newton est utilisée seulement si ses prérequis existent ; sinon elle reste inconnue.
Aucune nouvelle covariance, précision en pixels, probabilité ou identité n’est calculée.

## 5. Garder les différences de l’essai réel explicites

Le rôle `reference` relit seulement les résultats S21 déjà conservés, sans rejouer leurs ajustements.
Sur données réelles, les commandes `zero` et `profile` avec ce rôle sont refusées avant pixels.
Sa synthèse exige l’ancien dossier `zero` S21 et vérifie aussi l’ancien `profile` si cette option est fournie.
Seul le rôle `witness` lance les nouveaux calculs limités après la sélection et la preuve de provenance.
Une preuve de provenance vérifie les sources et bibliothèques réellement chargées.
Le seul écart de littéral de version est expliqué en mémoire ; les octets normalisés ne sont jamais écrits ou exécutés.
Les anciens reçus gardent leur date et leur portée, sans requalification.

Les données réelles proviennent de la même copie locale déjà sélectionnée, sans USB, catalogue ou réseau astronomique.
Les vues réelles, chemins, horaires, coordonnées et nouveaux nombres restent privés.
Ce guide ne publie que des exemples fictifs ; seul l’état général et les limites de la comparaison réelle peuvent être annoncés.
Un comportement partagé ou différent aide à orienter les vérifications ; il ne désigne pas une cause unique.
Aucun refus ancien n’est réadmis et aucun objet n’est identifié par cette comparaison.

## 6. Traiter une difficulté

| Symptôme | Action et résultat à vérifier |
|---|---|
| Un dossier existe déjà | Choisir un dossier neuf ; conserver les anciens journaux |
| Une empreinte, un rôle ou une provenance diffère | Garder la raison ; aucun pixel ne doit précéder ces portes |
| Le coût zéro diffère trop, même vers le bas | Conserver la frontière ; ne pas remplacer sa référence |
| Un diagnostic ou une paire manque | Garder l’état inconnu ; ne pas inventer zéro |
| Un incident de source, données, cache ou ressources survient | Arrêter la phase ; conserver les états restants et leurs raisons |
| Une image paraît différente à l’écran | Vérifier unités et échelles conservées, sans changer les pixels analysés |

Une porte échouée ferme cet essai sans autre pas, nouveau départ, source de secours ou répétition des ajustements.
Un registre complet peut décrire des états bloqués ; cela ne rend pas leur exécution complète.
Le code `2` signale une frontière ou sortie incomplète ; le code `0` ne certifie pas une réussite scientifique.
Les résultats ne prouvent ni une position vraie, un minimum global, une cause unique ou une performance générale.
Les commandes expérimentales restent séparées de `gar` ; le manuel DITA conserve sa portée existante.

**Petite vérification.** Une ancienne acceptation ne signifie pas position vraie.
Les deux rôles gardent leurs références propres ; une absence de résultat ne devient pas zéro.

## 7. État du lot

Les tests, la démonstration et la comparaison réelle restent en attente.
Aucun nombre réel nouveau ou résultat favorable n’est présumé.
Le bilan public sera limité à l’état général et aux limites autorisés après revue du coordinateur.
