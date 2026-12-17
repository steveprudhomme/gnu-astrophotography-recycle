# Essayer un autre pas de rho dans un profil séparé

[English version](en/ESSAYER-PAS-RHO-T1.md).

**But.** Comparer vingt témoins d’adaptateur à vingt interventions sur le seul pas de `rho`.
Ce parcours accompagne `0.17.0-alpha.23`, équivalent de paquet `0.17.0a23`.
Le [plan S2D-19](../ROADMAP.md#t1-s2d-19--changer-seulement-le-pas-de-rho-dans-un-essai-séparé) fixe le domaine avant les calculs.
**État des exécutions : complet sur les vingt cas fictifs connus.** Le bilan observé reste distinct de la charge prévue.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer les deux départs identiques avant de préparer les outils.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Disposer du plan et de l’audit S18 complets, de leur filiation S17/S16/H14 et des trois images fictives déjà conservées.
Le [guide S18](AUDITER-DERIVEES-NUISANCES-T1.md) décrit ce parcours préalable.
Aucune génération, image réelle, FITS, vérité, archive USB, requête astronomique ou écriture D: n’intervient.
L’outil séparé `examples/probe_stellar_rho_step.py` n’ajoute aucune commande `gar`.

## 1. Repartir de la même ligne

Pour comparer deux façons de calculer, elles doivent partir de la même ligne.
Ici, les deux variantes reprennent les nuisances initiales originales S16 pour chacun des vingt cas.
Elles ne reprennent ni le résultat du témoin, ni le point final `x` reçu par S17.
Aucun résultat favorable ne fournit un meilleur départ au second calcul.

Les nuisances sont trois paramètres de forme : les deux log-largeurs et `rho`.
Leur ajustement garde le centre imposé, les pixels, poids, masque, guide, fond et modèle historiques.
Le pas d’une dérivée indique comment le calcul examine des valeurs voisines.
Changer ce pas ne déplace pas directement le centre en pixels.
Pendant TRF, les trois paramètres de forme peuvent évoluer.
Seule la règle du pas de dérivation de `rho` change ; les valeurs finales des log-largeurs peuvent donc différer.

![Schéma conceptuel fictif : deux variantes repartent des nuisances initiales S16, après une porte globale de vingt témoins](images/pas-rho-t1.svg)

**Lire sans image.** Vingt cas connus utilisent trois images fictives existantes.
Vingt témoins d’adaptateur doivent d’abord reproduire entièrement les résultats S16.
Leur porte globale est scellée avant vingt interventions.
Les deux branches repartent des mêmes nuisances initiales S16.
L’intervention fixe seulement le pas nominal de `rho` à `1e-4` ; les règles des log-largeurs restent historiques.
Les quarante ajustements au maximum sont prévus, sans résultat mesuré dans le dessin.

## 2. Vérifier le relais avant l’intervention

Les sources S16, S17, S18, H14, D7 et PRF restent inchangées et épinglées.
Un espace de noms moteur copié reçoit un relais local de `least_squares`.
Ce relais appelle le véritable solveur non linéaire TRF, avec un Jacobien callable séparé.
Le Jacobien décrit la variation des résidus, écarts pondérés entre modèle et données retenues.
Ici, « callable » désigne une fonction que le solveur appelle pour obtenir ce Jacobien.
BVLS, le solveur linéaire historique, reste utilisé pour les coefficients à chaque résidu.

Le relais garde seulement les résidus réellement évalués, sans les modifier ou supprimer un appel.
Ce cache neuf pour chaque ajustement fournit uniquement `f0`, le résidu déjà calculé au même point float64 exact.
Un `f0` absent, non fini ou associé à un autre point arrête le calcul.
Aucun appel supplémentaire ne le remplace ; les six points du stencil sont toujours de vraies évaluations.
Un stencil est l’ensemble des points voisins employés pour approcher une dérivée.
La préparation et la réévaluation finale habituelles S16 restent conservées.

Le témoin utilise le même calcul historique à trois points, avec pas relatif `1e-4`, base réelle et bornes identiques.
Chaque Jacobien exige six nouveaux résidus, sans appel caché pour recalculer `f0`.
Les vingt dictionnaires complets S16 doivent être reproduits avant toute intervention.
Pour les flottants finis, la porte exige `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, égalité incluse.
Structures, types, compteurs, raisons, statuts et absences restent exacts.
Un seul désaccord conserve sa preuve et bloque les vingt interventions.

## 3. Changer seulement une règle de pas

L’intervention fixe une magnitude nominale absolue de `1e-4` pour `rho`.
Le pas de `rho` est sans unité ; ce n’est pas une distance en pixels.
Cette taille reprend celle des dérivées centrées historiques ; elle n’est pas un meilleur pas sélectionné dans S18.
Les deux log-largeurs gardent exactement leur règle relative historique, au même point de chaque nouveau Jacobien.
Le SciPy `1.18.1` épinglé calcule les pas historiques ; seule la magnitude de la composante `rho` est remplacée.
Son signe historique reste conservé, avec la convention SciPy à zéro.

Le vecteur mixte passe au même calcul à trois points, avec `f0` réel et bornes historiques.
SciPy garde son ajustement aux bornes, central ou unilatéral.
Les points et séparations réellement employés restent enregistrés.
Aucun clipping manuel, autre taille de secours, modèle différent ou nouveau départ n’est ajouté.
Un ancien Jacobien absent sur la nouvelle trajectoire n’est pas inventé pour comparer les colonnes.

| Paramètre conservé | Valeur |
|---|---|
| Solveur / échelle / perte | `trf / jac / linear` |
| Tolérances / maximum `nfev` | `1e-8 / 300` |
| Budget de résidus par ajustement | `4000` |
| Nouveau pas nominal de `rho` | `1e-4` |
| Départs communs aux deux variantes | nuisances initiales originales S16 |

Le `diff_step` historique transmis au TRF reste enregistré ; le callable définit la règle mixte du nouveau profil.
Les deux variantes conservent les résultats disponibles, échecs, bornes et raisons des cas non traités.
Le contrôle des comptes vérifie `residual_calls=2+nfev+6*njev` lorsque ces champs existent.
Code `0` signifie registre complet, sans garantir convergence de tous les cas ou validation scientifique.

## 4. Préparer, contrôler, intervenir et résumer

**Conditions supplémentaires.** Publier et sceller le code, les tests et l’environnement avant les quarante ajustements prévus.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances fixées.
Versions : Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des sources, bibliothèques et interpréteur, avec la configuration numérique.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Les variables demandent un fil de calcul, sans garantir son application.

Surveiller chaque vrai processus, avec limite de `600` secondes par phase.
Garder un pic inférieur à `4` Gio, plus de `1` Gio disponible et plus de `3` Gio libres sur C:.
Vérifier la fin d’une phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer le plan depuis les seuls JSON S18.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS18 = 'local/derivees-nuisances/plan/plan.json'
$auditS18 = 'local/derivees-nuisances/audit/audit.json'
$empreinteS18 = (Get-FileHash $planS18 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit = (Get-FileHash $auditS18 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py prepare $planS18 --expected-plan-sha $empreinteS18 --audit $auditS18 --expected-audit-sha $empreinteAudit --output local/pas-rho/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et écrit `plan.json`, sans pixels ou vérité.

2. Calculer SHA-256 du seul plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\pas-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 fournit `64` caractères hexadécimaux liés aux octets, sans qualification scientifique.

3. Exécuter les vingt témoins avant toute intervention.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py controls local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/pas-rho/controls
$LASTEXITCODE
```

**À vérifier.** Une porte complète rend `0` et conserve `controls.json` avec `controls-seal.json`.

4. Exécuter les interventions après vérification du sceau des témoins.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py intervene local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --controls local/pas-rho/controls --output local/pas-rho/intervention
$LASTEXITCODE
```

**À vérifier.** Le registre complet rend `0` et conserve `intervention.json`, même avec des échecs numériques déclarés.

5. Calculer SHA-256 du seul registre final.

```powershell
$empreinteIntervention = (Get-FileHash .\local\pas-rho\intervention\intervention.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention
```

**À vérifier.** Une empreinte calculable ne rend pas un registre incomplet interprétable.

6. Résumer sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py summarize local/pas-rho/intervention/intervention.json --expected-intervention-sha $empreinteIntervention --output local/pas-rho/summary
$LASTEXITCODE
```

**À vérifier.** La synthèse complète rend `0` et écrit `summary.json`, `report.md` et `rho-step.svg` décrit.

7. Lire les comptes et le rapport conservés.

```powershell
$synthese = Get-Content .\local\pas-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\pas-rho\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-rho-step-summary-1`.
Les autres schémas sont `gar-stellar-rho-step-plan-1`, `gar-stellar-rho-step-controls-1` et `gar-stellar-rho-step-intervention-1`.
Code `2` signale une porte échouée, un incident ou un produit incomplet.
Garder stderr avant création du dossier, puis les preuves d’incident, progrès et cas bloqués disponibles.
Aucun nouvel essai réglé ne remplace un refus.

## 5. Comparer les coûts sans adopter une recette

Le coût `Q` est la somme des carrés des résidus pondérés, avec le même centre et les mêmes données.
Le résumé conserve vingt paires, leurs différences signées, statuts, bornes et diagnostics disponibles.
La distance relative des coûts utilise `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
Le repère H1 déjà déclaré `1e-6`, égalité incluse, distingue accord, baisse au-delà du repère et hausse.
Il reste distinct de la porte de reproduction `1e-10` et des seuils historiques d’admission.
Les échecs et champs absents restent distincts et inconnus, sans remplacement par zéro.

Un coût inférieur au même centre serait un contre-exemple au minimum global ancien dans ce modèle.
Il ne qualifierait ni un instrument, une précision absolue ou une cause physique.
Aucun meilleur pas, nouveau centre, covariance ou réadmission n’est choisi.
Les vingt cas sont connus et exploratoires, sans aveugle ou nouveau banc de validation indépendant.
La généralisation exige un banc nouveau déclaré avant analyse.
H2 réel et la grande fouille restent différés ; aucune recette corrective n’est adoptée automatiquement.

**Petite vérification.** Les deux variantes repartent de S16 initial, jamais du résultat du témoin.
Le cache ne remplace aucune des six évaluations du Jacobien.
Le repère `1e-10` reproduit ; le repère `1e-6` compare les coûts, sans admission.

## 6. Bilan observé le 17 décembre 2026

La première passe et la copie propre passent chacune `37` tests.
Les phases `prepare`, `controls`, `intervene` et `summarize` se terminent avec le code `0`.
Les sources et entrées restent inchangées ; la synthèse n’importe aucun moteur numérique.
Le gel publié est `e1cbed41740ca2fdfe5cb385b700bf00b901d7a3`.
L’outil conserve SHA-256 `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
Ce gel précède les quarante ajustements, sans changement de recette après leur début.

Les vingt témoins reproduisent les dictionnaires complets S16 avant le sceau global et les vingt interventions.
Les deux branches repartent des nuisances initiales S16 ; les centres imposés restent identiques.
Les quarante diagnostics sont complets ; aucun échec numérique ou borne active n’est enregistré.

| Compte observé | Témoins | Interventions |
|---|---:|---:|
| Ajustements TRF | `20` | `20` |
| Résidus totaux, avec préparation et réévaluation finale S16 | `439` | `663` |
| Jacobiennes callables | `24` | `89` |
| Diagnostics complets | `20` | `20` |

Le total atteint `40` appels TRF ; chaque Jacobien conserve ses six évaluations résiduelles.

| Comparaison des coûts au repère `1e-6` | Nombre |
|---|---:|
| Baisse au-delà du repère | `19` |
| Accord dans le repère, égalité incluse | `1` |
| Hausse au-delà du repère | `0` |
| Échec / coût absent | `0 / 0` |

Les vingt interventions s’arrêtent sur `ftol`, critère de variation du coût, avec le statut `2`.
Le nombre `optimality` est une mesure numérique liée au gradient, utilisée par le solveur pour son arrêt.
Il dépasse `1e-8` pour les vingt interventions ; ce n’est ni une erreur de centre ni une précision en pixels.
Ces arrêts ne prouvent aucun nouveau minimum global.
Les critères de variation du coût et de gradient sont distincts ; un arrêt `ftol` ne garantit pas un petit gradient.

Les baisses sont observées dans les dix-neuf cas connus ; elles ne valident pas un nouveau banc indépendant.
Ces contre-exemples numériques montrent que les dix-neuf anciennes solutions ne sont pas globales dans ce modèle.
Les anciens reçus indiquaient déjà `global_nuisance_minimum_verified=false` ; ils ne certifiaient aucun minimum global.
La revue confirme ces baisses et l’accord, sans certifier de nouveau minimum.
Un coût plus faible signifie des écarts modèle-image globalement réduits au même centre imposé.
Il ne correspond pas à un objet nouvellement détecté et ne démontre aucune cause physique ou qualification réelle.
Le prochain contrôle recommandé concerne la carte H2 fictive avec ce profil séparé, sans autre réglage.
Il n’est pas exécuté dans ce lot.
Aucun meilleur pas, nouveau centre, covariance, réadmission ou réglage correctif n’est adopté.
H2 réel et la grande fouille restent différés.
