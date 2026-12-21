# Préparer un essai réel du profil rho avec un exemple fictif

[English version](en/ESSAYER-PROFIL-RHO-REEL-T1.md).

**But.** Apprendre le parcours sur une image inventée, avant un essai limité sur des copies réelles privées.
Ce guide accompagne `0.17.0-alpha.25`, équivalent de paquet `0.17.0a25`.
Le [plan S21](../ROADMAP.md#t1-s2d-21--essai-h2-limité-aux-deux-primaires-réels-historiques) précède le code et fixe les limites.
**État : démonstration fictive et essai limité complets.** Leurs exécutions restent distinctes de la qualification scientifique des mesures.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Un adulte peut aider à lire les commandes et les messages.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Comprendre les deux portes

Une référence initiale est un résultat conservé avant les petits décalages du centre ; les fichiers utilisent aussi le mot `baseline`.
Le coût `Q` additionne les carrés des écarts pondérés entre modèle et image.
Pondérer signifie appliquer à chaque écart un poids conservé pendant la comparaison.
`Q0` est le coût historique de la référence.

Le zéro impose le centre initial, sans décalage.
Les deux groupes restent dans l’ordre `00`, puis `01`, avec leurs fonds respectifs inchangés.
Une première porte vérifie le coût reconstruit avec les anciens coefficients.
Une seconde vérifie le coût du zéro après ajustement de la forme et du fond.
Les deux comparaisons exigent `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, égalité incluse.
Une baisse hors repère bloque aussi la suite ; elle ne crée pas une nouvelle référence adoptée.
Le plancher `1` concerne les coûts faibles ; ce repère ne mesure pas une précision instrumentale.

![Schéma conceptuel fictif : deux zéros vérifiés avant les autres cellules, avec branche de blocage conservée](images/profil-rho-reel-t1.svg)

**Lire sans image.** La démonstration invente une image et calcule réellement ses références.
Elle vérifie deux zéros, inclus dans les cinquante cellules maximum.
Si les portes passent, quarante-huit cellules supplémentaires peuvent être calculées.
Si une porte échoue, ces cellules restent bloquées, avec leur raison.
La synthèse conserve les états calculés, restants et bloqués, sans inventer une convergence.
Le dessin montre le parcours prévu, sans image Seestar ou résultat observé.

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

## 3. Exécuter uniquement le parcours fictif public

**Conditions.** Utiliser les sources de cette version et l’interpréteur `.venv` à la racine du projet.
Le [parcours fictif S20](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) fournit son plan, sa synthèse et leur filiation.
Ces JSON sont des prérequis de cet atelier ; aucun rapport réel ne les remplace.
Un interpréteur exécute les instructions Python, le langage de ce projet.
Le dossier `.venv` contient cet outil et les bibliothèques propres au projet.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.
Gio est une unité de taille pour la mémoire ou les fichiers.
Publier et sceller code, tests et environnement avant les essais sélectionnés.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Préparer leurs parents avant le processus surveillé, sans élargir les droits du calcul.

Surveiller le vrai processus : `600` secondes par phase, pic inférieur à `4` Gio, RAM libre supérieure à `1` Gio.
Garder plus de `3` Gio libres sur C:, puis vérifier chaque fin avant la phase suivante.
Les commandes ne remplacent pas cette surveillance extérieure.
Le FITS de l’atelier est inventé ; aucune étape publique ne lit une photo Seestar privée.

1. Créer l’image et ses références fictives.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py demo --output local/atelier-rho-reel
$LASTEXITCODE
```

**À vérifier.** `demo` crée seulement `demo.fit`, `synthetic-receipt.json` et le manifeste `plan.json` avec ses références réellement calculées.
Il n’exécute aucune des cellules de la grille ; les phases suivantes sont séparées.

2. Lire les deux documents fictifs créés.

```powershell
Get-Content .\local\atelier-rho-reel\synthetic-receipt.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
Get-Content .\local\atelier-rho-reel\plan.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
```

**À vérifier.** Le reçu déclare `gar-real-rho-synthetic-receipt-1`.
Le premier `plan.json` est un manifeste fictif, pas le plan préparé de l’essai.
Aucun faux reçu D10 ou résultat Seestar n’est créé.

3. Préparer le plan depuis les preuves fictives.

```powershell
$manifeste = 'local/atelier-rho-reel/plan.json'
$recu = 'local/atelier-rho-reel/synthetic-receipt.json'
$planS20 = 'local/carte-centre-rho/plan/plan.json'
$syntheseS20 = 'local/carte-centre-rho/summary/summary.json'
$hManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
$hRecu = (Get-FileHash $recu -Algorithm SHA256).Hash.ToLowerInvariant()
$hPlanS20 = (Get-FileHash $planS20 -Algorithm SHA256).Hash.ToLowerInvariant()
$hSyntheseS20 = (Get-FileHash $syntheseS20 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py prepare $manifeste --expected-manifest-sha $hManifeste --s15 $recu --expected-s15-sha $hRecu --s20-plan $planS20 --expected-s20-plan-sha $hPlanS20 --s20-summary $syntheseS20 --expected-s20-summary-sha $hSyntheseS20 --output local/atelier-rho-reel/prepare
$LASTEXITCODE
```

**À vérifier.** La préparation complète écrit `prepare/plan.json`, sans accès aux pixels.
Les huit options nommées identifient les quatre entrées et leurs empreintes.
Le nom `--s15` reste exact ; dans cet atelier, il reçoit le reçu fictif, sans rapport réel.

4. Calculer l’empreinte du plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-rho-reel\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 identifie ses octets par `64` caractères hexadécimaux ; ce n’est pas une qualification scientifique.

5. Exécuter la vérification des deux zéros.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py zero local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --output local/atelier-rho-reel/zero
$codeZero = $LASTEXITCODE
$codeZero
```

**À vérifier.** Une porte passée écrit `zero.json` et `zero-seal.json`, avec le code `0`.
Si la porte échoue, conserver les états et passer directement à l’étape 7.
Ne pas lancer les autres cellules pour chercher un meilleur résultat.

6. Si les deux portes passent, calculer les autres cellules.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py profile local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero --output local/atelier-rho-reel/profile
$LASTEXITCODE
```

**À vérifier.** Un registre complet conserve `profile.json` et `profile-seal.json`.
Les échecs numériques restent des états ; ils ne sont pas effacés.
Après un incident de source ou de ressources, arrêter et conserver les journaux.

7. Assembler les états disponibles.

```powershell
$profilArgs = @()
if (Test-Path .\local\atelier-rho-reel\profile\profile.json) {
    $profilArgs = @('--profile', 'local/atelier-rho-reel/profile')
}
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py summarize local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero @profilArgs --output local/atelier-rho-reel/summary
$LASTEXITCODE
```

**À vérifier.** `$profilArgs` est une liste d’arguments ; elle reste vide si aucun fichier de profil n’existe.
La synthèse peut donc conserver une frontière après la porte bloquée, sans profil inventé.
`execution_complete` faux et le code `2` signifient que tous les calculs ne sont pas exécutés.
Un registre complet d’états n’est pas une exécution complète ou une réussite scientifique.

8. Lire le bilan fictif conservé.

```powershell
Get-Content .\local\atelier-rho-reel\summary\summary.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content .\local\atelier-rho-reel\summary\report.md
```

**À vérifier.** Le bilan garde `summary.json`, `report.md` et la figure décrite `surface.svg`.
Les phases fictives ont été vérifiées dans l’atelier contrôlé ; vérifier aussi chaque sortie lors d’une nouvelle reproduction.

## 4. Comprendre les phases sans utiliser les données privées

| Phase | Rôle et résultat à vérifier |
|---|---|
| `prepare` | Vérifier les preuves JSON et fixer les deux problèmes avant pixels |
| `zero` | Vérifier et sceller les deux reproductions, dans l’ordre conservé |
| `profile` | Exiger ce sceau avant les quarante-huit autres cellules |
| `summarize` | Lire les reçus sans moteur numérique, avec états manquants ou bloqués explicites |

Les cellules suivent une grille de cinq lignes et cinq colonnes par problème.
La grille utilise `[-0.5,-0.25,0,0.25,0.5]` pixels ; les zéros font partie des cinquante cellules.
Le centre reste imposé pendant l’ajustement ; aucune meilleure position n’est choisie.
Le facteur historique `I=max(1,Q0/(N-9))` et le bloc de covariance marginale `Cc` restent inchangés.
`N` compte les valeurs retenues ; une covariance est un tableau décrivant les variations liées des paramètres.
La prédiction locale Gauss–Newton reste inconnue si ses prérequis manquent, sans zéro ou tableau inventé.
Elle ne devient pas un Hessien non linéaire exact, tableau de courbure complet du coût.

Une preuve de provenance vérifie le code et les bibliothèques réellement utilisés.
L’explication du seul littéral de version reste une comparaison en mémoire ; les octets normalisés ne sont jamais exécutés.
Les anciens reçus gardent leur date et leur portée, sans nouvelle qualification.
Pour un essai réel, seule la copie locale autorisée est lue, sans USB, catalogue ou réseau astronomique.
Les rapports, valeurs et médias réels nouveaux restent privés ; seul l’état général et ses limites peuvent être publiés.

## 5. Traiter une difficulté

| Symptôme | Action et résultat à vérifier |
|---|---|
| Le dossier de sortie existe déjà | Choisir un dossier neuf ; garder les anciens journaux |
| Une empreinte ou preuve de version échoue | Garder la raison ; aucun accès aux pixels ne doit précéder ces portes |
| Le coût zéro diffère trop, même vers le bas | Conserver la frontière ; les cellules suivantes restent bloquées |
| Une donnée diagnostique manque | Conserver son absence et sa raison ; ne pas écrire zéro à sa place |
| Un incident de source, données, cache ou ressources survient | Arrêter la phase et conserver les cellules restantes avec leurs raisons |
| Le code vaut `2` | Lire les états conservés ; ne pas annoncer cinquante calculs réussis |

Un échec de porte termine cet essai, sans nouveau pas, autre fichier, départ de secours ou répétition des ajustements.
Ces surfaces exploratoires ne prouvent ni une position exacte, un déplacement, un minimum global ou une cause physique.
Aucun ancien refus n’est réadmis automatiquement ; aucun candidat ou satellite n’est identifié par cette expérience.
Les commandes expérimentales restent séparées de `gar` ; le manuel DITA ne reçoit aucune nouvelle commande applicative.

**Petite vérification.** Une baisse hors repère bloque aussi la suite.
Un résultat fictif calculé reste fictif ; un registre complet peut décrire des cellules bloquées.

## 6. Bilan du 21 décembre 2026

**Tests et démonstration fictive.** La copie propre passe `28` tests.
Une fixture, exemple de test, et trois traitements de publication ont été corrigés avant le gel du code S21.
Les anciens moteurs et seuils restent intacts ; les erreurs initiales ne sont pas présentées comme des tests réussis.
Le gel publié est `de6b7ed5fafc5ed9e71492d15e83fb5b12b95f6b`.
Le SHA-256 de l’outil est `6f4397ee9c16903f9f8bd842b46692b9a5d35ea1acd5f93e3260c8d3878897b8`.
Les phases fictives séparées terminent avec le code `0`, sans incident de garde.

| Objet observé dans la démonstration fictive | Nombre |
|---|---:|
| Références initiales réellement calculées | `2` |
| Cellules calculées / diagnostics complets | `50 / 50` |
| Résidus | `1487` |
| Jacobiennes | `198` |
| Échecs numériques | `0` |
| Arrêt `gtol` / `ftol` / `xtol` | `1 / 47 / 2` |

`gtol` concerne une mesure numérique liée au gradient ; `ftol` concerne la variation du coût et `xtol` la taille du pas.
Le gradient décrit comment le coût varie localement.
Dans `49` cas fictifs, `optimality` reste supérieur à `1e-8` ; le critère `gtol` n’est pas atteint.
`optimality` est une mesure du calcul, pas une erreur de centre en pixels.
Aucun de ces arrêts ne certifie un minimum global ou une précision instrumentale.
Ces nombres décrivent exclusivement l’atelier fictif, sans observation Seestar nouvelle.

**Statut de l’essai réel privé : complet.** Les portes préalables sont franchies, puis le registre limité est exécuté jusqu’à sa synthèse.
Les contrôles d’intégrité sont conservés, sans incident de ressources ou de garde dans ces phases.
Aucun chiffre, chemin, coordonnée, horaire ou média réel nouveau n’est publié dans ce guide.
Ce statut est fourni par le coordinateur ; les rapports réels restent privés.

**Portée.** Les sources, seuils, anciennes références et mesures refusées restent conservés.
L’essai n’adopte aucune nouvelle covariance, position, précision, réadmission ou recette corrective.
Il ne prouve ni un nouveau minimum global, un déplacement, une cause physique ou une identification.
La grande fouille reste soumise aux critères du projet ; cet essai limité ne l’autorise pas automatiquement.
