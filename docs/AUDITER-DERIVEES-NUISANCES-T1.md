# Auditer des dérivées sans déplacer le point ajusté

[English version](en/AUDITER-DERIVEES-NUISANCES-T1.md).

**Suite distincte.** L’[essai du pas de rho](ESSAYER-PAS-RHO-T1.md) teste une intervention après des témoins de reproduction.
Les résultats de cet audit restent conservés ; aucune recette n’est adoptée ici.

**But.** Comparer plusieurs pas de différence finie aux vingt points exacts conservés par S17.
Ce parcours accompagne `0.17.0-alpha.22`, équivalent de paquet `0.17.0a22`.
Le [plan S2D-18](../ROADMAP.md#t1-s2d-18--auditer-les-dérivées-aux-vingt-points-fixes-sans-trf) fixe les appels et les portes.
**État des exécutions : complet sur les vingt cas fictifs retenus.** Le bilan observé reste distinct de la charge prévue.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer le dessin et les témoins algébriques avant les commandes.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Disposer du plan et de la trace complète S17, avec leur filiation S16/H14 et leurs empreintes intactes.
Le [guide S17](TRACER-ARRETS-NUISANCES-T1.md) décrit ces produits ; leur reconstruction reste un parcours séparé.
Le lot réutilise vingt identifiants et trois images fictives conservées, sans génération ou nouvelle sélection.
Aucune image réelle, FITS, vérité, archive USB, requête astronomique ou écriture D: n’intervient.
L’outil séparé `examples/audit_stellar_nuisance_derivatives.py` n’ajoute aucune commande `gar`.

## 1. Comprendre une petite variation

Pour estimer une pente, on compare des valeurs proches.
Ici, les petites variations portent sur trois paramètres de forme, pas sur une nouvelle position d’étoile.
Ce sont les log-largeurs et `rho` ; leurs pas ne sont pas des déplacements du centre en pixels.
Une colonne du Jacobien décrit comment les résidus changent lorsqu’un seul de ces paramètres change.
Un résidu est un écart pondéré entre le modèle et les données retenues.

La différence centrale utilise deux points voisins du point fixe.
Un stencil est l’ensemble des points employés pour cette approximation.
Pour une coordonnée, son principe est `(r(x+h)-r(x-h))/(2h)`.
`h` représente le pas et `r` le vecteur des résidus.
Un pas relatif dépend de la valeur du paramètre ; un pas absolu fixe directement sa taille dans ces coordonnées.
Les points réellement évalués et leurs séparations flottantes restent enregistrés.
Un pas demandé ne garantit pas une différence exactement représentée par l’ordinateur.

Les vingt points sont les vecteurs exacts `x` reçus par S17, y compris le point final du témoin.
Ils ne sont ni déplacés ni réajustés.
Les évaluations voisines sont diagnostiques ; aucun nouveau point ajusté n’est adopté.
Le diagnostic compare les pas sans choisir un meilleur pas ou corriger les réglages historiques.
Cette sélection connue reste exploratoire, sans aveugle ou mesure de performance générale.

![Schéma conceptuel fictif : points fixes, répétition des bases et reproduction relative avant quatre pas absolus](images/derivees-nuisances-t1.svg)

**Lire sans image.** Vingt points conservés utilisent trois images fictives existantes.
Le résidu S16 est capturé sans lancer TRF ; BVLS reste utilisé pour ses coefficients linéaires.
Deux bases répétées et trois colonnes relatives sont vérifiées pour chaque point.
Les vingt portes précèdent les pas absolus `1e-8`, `1e-6`, `1e-4`, `1e-3`.
La charge complète prévoit `660` résidus/BVLS et `20` PRF fixes, soit `680` appels PRF.
Le dessin ne contient ni dérivée mesurée, résultat de stabilité ou capture d’application.

## 2. Capturer le résidu historique, sans TRF

Les sources S16, S17, H14, D7 et PRF restent inchangées et épinglées.
La PRF décrit la réponse d’un point lumineux dans les pixels.
Centre imposé, guide, rayon, masque, pixels, médiane, proxy, bornes et paramètres historiques restent fixes.
Le témoin utilise son `x` final reçu, sans retour à une ancienne initialisation.

S16 reçoit un espace de noms moteur copié ; seule l’entrée `least_squares` est interceptée.
L’interception garde la fonction résiduelle et son contexte, puis interrompt cet appel avant l’optimiseur original.
Elle emploie une exception privée distincte des classes interceptées par S16.
Aucun faux résultat de solveur, succès ou reçu historique n’est fabriqué.
Une fermeture absente ou différente arrête le lot, sans implémentation parallèle du résidu.

S16 a déjà calculé une PRF à coefficients fixes et un résidu initial avec projection linéaire avant cette capture.
Ce premier résidu est compté, mais son vecteur n’était pas retenu par S16.
Seuls ses point, objectif, coefficients, bornes et compteur disponibles sont conservés, avec la raison de l’absence du vecteur.
Aucune nouvelle évaluation ou instrumentation ne comble cette absence.

Après capture, le même résidu résout une réponse positive et trois termes du fond par le même BVLS.
BVLS est le solveur linéaire conservé ; il reste utilisé à chaque évaluation résiduelle.
TRF, le solveur non linéaire, n’est jamais lancé dans cet audit.
Ne pas présenter ce diagnostic comme un calcul sans aucun solveur.

## 3. Passer vingt portes avant les pas absolus

Au point reçu, le résidu est évalué deux fois.
Les deux vecteurs float64, coefficients et bornes doivent être identiques bit par bit.
Les bits sont les `0` et `1` utilisés pour représenter les nombres dans l’ordinateur.
Cette répétition vérifie le déterminisme de la base, pas la stabilité des dérivées.

Résidu, coût et coefficients sont aussi comparés aux champs S17, avec `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Types, structures, compteurs et absences restent exacts ; aucune valeur absente ou non finie ne devient zéro.
Un désaccord de base n’est pas attribué à un pas numérique.

Le Jacobien relatif reproduit les trois colonnes S17 avec le pas relatif `1e-4` et les mêmes bornes.
L’outil réutilise `scipy.optimize._numdiff.approx_derivative` de SciPy `1.18.1`, avec la base calculée fournie comme `f0`.
Le calcul historique du pas, ses remplacements non représentables et ses ajustements aux bornes restent conservés.
Six nouveaux appels sont requis, sans nouvel appel implicite de `f0`.
Tous les éléments du Jacobien doivent correspondre à S17 selon le même repère relatif `1e-10`, égalité incluse.

Un seul échec conserve sa preuve et bloque les `80` Jacobiennes absolues prévues.
Le reçu `relative-gate.json` est écrit et scellé seulement après les vingt reproductions.
Les vingt fermetures restent en mémoire pour les contrastes, sans seconde préparation.

Les pas absolus sont parcourus dans l’ordre `[1e-8,1e-6,1e-4,1e-3]`.
Pour chaque pas, les colonnes suivent log-largeur x, log-largeur y, puis `rho`.
Chaque Jacobien utilise six appels, avec le même `f0` et `abs_step=h`.
Un stencil central exige ses deux points dans les bornes originales.
S’il ne tient pas, garder un refus non exécutable, sans déplacement, clipping ou remplacement unilatéral absolu.
Conserver tous les points, vecteurs, coefficients et bornes linéaires, même lorsque la contrainte change.
Une contrainte différente rend l’interprétation d’une dérivée lisse indécidable, sans suppression des données.

## 4. Compter les évaluations et les données disponibles

| Par cas, si les quatre pas sont exécutables | Résidus / BVLS |
|---|---:|
| Préparation S16 avant capture | `1` |
| Deux bases au point reçu | `2` |
| Trois colonnes relatives | `6` |
| Quatre Jacobiennes absolues | `24` |
| Total par cas | `33` |

| Charge totale prévue pour vingt cas | Nombre |
|---|---:|
| Résidus / projections BVLS | `660 / 660` |
| PRF à coefficients fixes | `20` |
| Total des appels PRF | `680` |
| Appels TRF / nouveaux centres libres | `0 / 0` |
| Résidus avant la porte globale / après, au maximum | `180 / 480` |
| Vecteurs nouveaux conservés après capture | `640` |
| Préparations initiales sans vecteur retenu | `20` |

Les `640` vecteurs ne sont pas `660` vecteurs stockés : vingt préparations gardent une absence explicite.
Un incident ou un stencil refusé réduit la charge ; ces plafonds ne sont pas des objectifs de consommation.
Les anciens résultats restent distincts des nouvelles évaluations diagnostiques.

## 5. Préparer, auditer et résumer

**Conditions supplémentaires.** Publier et sceller le code, les tests et l’environnement avant les vingt calculs réservés.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances numériques fixées.
Les versions sont Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des sources, bibliothèques et interpréteur, avec la configuration numérique.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; conserver les anciennes sorties.
Les variables demandent un fil de calcul, sans garantir son application.

Chaque phase est séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio.
Garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Vérifier la fin de chaque phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer le plan depuis les JSON S17 conservés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS17 = 'local/arrets-nuisances/plan/plan.json'
$traceS17 = 'local/arrets-nuisances/trace/trace.json'
$empreinteS17 = (Get-FileHash $planS17 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace = (Get-FileHash $traceS17 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py prepare $planS17 --expected-plan-sha $empreinteS17 --trace $traceS17 --expected-trace-sha $empreinteTrace --output local/derivees-nuisances/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et crée `plan.json`, depuis les seuls JSON.
Elle épingle les vingt points et leur filiation, sans pixels ou vérité.

2. Calculer l’empreinte du seul plan d’audit préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\derivees-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 fournit `64` caractères hexadécimaux liés aux octets, sans qualification scientifique.

3. Auditer les points fixes, puis les pas absolus après la porte globale.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py audit local/derivees-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/derivees-nuisances/audit
$LASTEXITCODE
```

**À vérifier.** Un audit complet rend `0` et conserve `audit.json`, `relative-gate.json`, son sceau et `progress.jsonl`.
Les pas absolus commencent dans ce même processus, après les vingt portes réussies seulement.
Un code `2` garde l’incident, les résultats partiels et les évaluations non exécutées, sans nouvel essai réglé.

4. Calculer l’empreinte du seul reçu d’audit final.

```powershell
$empreinteAudit = (Get-FileHash .\local\derivees-nuisances\audit\audit.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit
```

**À vérifier.** Un fichier incomplet ne devient pas interprétable parce que son empreinte est calculable.

5. Résumer sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py summarize local/derivees-nuisances/audit/audit.json --expected-audit-sha $empreinteAudit --output local/derivees-nuisances/summary
$LASTEXITCODE
```

**À vérifier.** Une synthèse complète rend `0` et écrit `summary.json`, `report.md` bilingue et `derivatives.svg` décrit.
Elle utilise seulement la bibliothèque standard et le reçu final, sans vérité ou nouveau calcul du modèle.

6. Lire les comptes et le rapport conservés.

```powershell
$synthese = Get-Content .\local\derivees-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\derivees-nuisances\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-nuisance-derivative-summary-1`.
Les schémas du plan et de l’audit sont `gar-stellar-nuisance-derivative-plan-1` et `gar-stellar-nuisance-derivative-audit-1`.
Les absences et refus restent explicites, sans vecteur inventé ou valeur remplacée par zéro.

## 6. Lire les différences sans choisir un meilleur pas

Chaque cas présente un Jacobien relatif et quatre Jacobiennes absolues.
Les différences de colonnes sont normalisées par `max(1,norme(a),norme(b))`.
La norme est ici la longueur euclidienne du vecteur.
Les six paires entre pas absolus et leurs quatre comparaisons au relatif restent conservées pour chaque colonne.
Aucun seuil binaire de stabilité ou choix du meilleur pas n’est ajouté.
La répétition binaire de la base est une porte de reproduction distincte, sans classement stable/instable des dérivées.

Un accord entre pas ne fournit pas une dérivée exacte.
Un désaccord ne sépare pas les effets de PRF, conversion, arithmétique et BVLS.
Les témoins analytiques `r(u)=u` et `r(u)=1000+u`, au point `(0.37,-0.21,1e-11)`, ont pour Jacobien exact l’identité.
Ils examinent représentation et stencil ; ils ne calibrent pas une PRF ou un instrument.

Ne recalculer aucun gradient global, covariance, nouveau minimum ou précision instrumentale.
Aucun ancien reçu n’est requalifié ; aucun nouveau point, pas ou résultat n’est adopté.
H2 réel et la réadmission restent différés ; aucune cause physique ou validation réelle n’est déduite.
Garder les incidents, contraintes, champs absents et preuves de porte, sans régler la recette après le début de l’audit.

**Petite vérification.** Zéro TRF ne signifie pas zéro solveur : BVLS reste utilisé.
Le point fixé reste celui reçu par S17, même quand le pas change.
Les préparations sans vecteur gardent leur absence, sans appel pour la combler.

## 7. Bilan observé le 17 décembre 2026

La copie propre passe `34` tests ; les phases `prepare`, `audit` et `summarize` se terminent avec le code `0`.
Les sources et entrées restent inchangées ; la synthèse n’importe aucun moteur numérique.
Le gel publié est `e2f8a01d85bae8a2b6dba457c6c95a23a8b859d5`.
L’outil conserve SHA-256 `e848c177aa184752cb21bda8d562c1d548eb5e5a1e56b41f14c0595717df8452`.
Ce gel précède les calculs réservés ; la recette et les seuils restent ceux déclarés.

Les `20` bases répétées sont identiques bit par bit et les `20` Jacobiennes relatives reproduisent S17.
La porte globale est scellée avant les `80` Jacobiennes absolues, toutes calculées.
Aucune contrainte linéaire ne change dans les comparaisons conservées.

| Compte observé | Nombre |
|---|---:|
| Résidus / projections BVLS | `660 / 660` |
| PRF fixes / total PRF | `20 / 680` |
| Appels TRF / nouveaux centres libres | `0 / 0` |
| Vecteurs après capture / préparations sans vecteur | `640 / 20` |
| Comparaisons de colonnes | `600` |
| Jacobiennes absolues non exécutables | `0` |

Les vingt absences initiales restent déclarées ; aucun appel ne les comble.
Les différences numériques sont conservées sans meilleur pas choisi ou seuil binaire de stabilité.
Les colonnes absolues restent proches dans ce lot ; la colonne `rho` relative diffère pour les dix-neuf cas connus.

| Comparaison descriptive | Distance normalisée, sans unité |
|---|---:|
| Entre pas absolus, toutes colonnes | au plus `1,684e-6` |
| Relatif/absolus, `rho`, dix-neuf cas connus | environ `0,823` à `1,033` |
| Relatif/absolus, log-largeurs, dix-neuf cas connus | au plus `1,55e-6` |
| Relatif/absolus, `rho`, témoin unique | environ `4,90e-9` à `6,63e-7` |

Ces distances ne sont ni probabilités, seuils d’admission ou erreurs de centre en pixels.
Aucun pas exact ou meilleur n’est établi ; la recette historique reste inchangée.
Ce contraste ne démontre aucune cause physique ou lien causal avec `xtol`, l’arrêt sur un petit pas.
La suite exige un nouveau plan pour une intervention distincte sur le seul pas de `rho`.
Ce bilan ne valide ni dérivée exacte, minimum global, covariance, précision instrumentale ou H2 réel.
Aucun résultat historique ou point ajusté n’est remplacé.
