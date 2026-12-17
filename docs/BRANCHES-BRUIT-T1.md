# Lire les branches de bruit sans refaire les mesures

[English version](en/BRANCHES-BRUIT-T1.md).

**But.** Lire des nombres conservés et expliquer une formule conditionnelle de covariance, sans toucher aux décisions historiques.
Le périmètre correspond à `0.17.0-alpha.17` ; son équivalent de paquet est `0.17.0a17`.
Cette étape examine G1 et l’algèbre de H3 du [protocole préparé](PROTOCOLE-HYPOTHESES-T1.md#7-h3--distinguer-proxy-et-plancher-résiduel).
Elle ne réalise pas la validation expérimentale de H3 sur des images.
Le [plan S2D-13](../ROADMAP.md#t1-s2d-13--examiner-les-branches-de-bruit-depuis-les-json-conservés) fixe le périmètre.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer le tableau avant de lire les commandes.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Utiliser PowerShell à la racine du projet, avec l’interpréteur `.venv` préparé.
L’outil séparé `examples/audit_stellar_noise_branches.py` utilise seulement la bibliothèque standard Python.
Aucune commande `gar` n’est ajoutée.
L’exercice public utilise uniquement un JSON fictif ; il ne nécessite ni FITS, NPY, pixel, USB ou catalogue.
JSON est un format texte qui organise des valeurs et des listes.
Les sources historiques et les décisions restent intactes.

## 1. Distinguer bruit, résidu et erreur formelle

Imagine une règle de calcul à deux étages.
Un premier étage dépend d’un indicateur de bruit ; un autre empêche le résultat de descendre sous un plancher.
Abaisser le premier étage ne déplace plus le résultat lorsque le plancher domine.
Cette comparaison explique une formule du logiciel, sans donner une cause physique aux écarts réels.

| Symbole | Sens dans ce guide | Unité ou limite |
|---|---|---|
| `s` | Proxy positif de bruit, un indicateur conservé | ADU, unité des valeurs numériques de l’image |
| `RSS` | Somme des carrés des résidus pondérés | Sans unité ; déjà enregistrée, jamais recalculée depuis des pixels |
| `nu` | Degrés de liberté, le nombre de valeurs disponibles après prise en compte des paramètres | Positif, sans unité |
| `r` | Ratio enregistré, comparé à `RSS/nu` | Sans unité |
| `f` | Facteur hypothétique appliqué au proxy de bruit | `0.5`, `1` ou `2` |
| Covariance | Description formelle des incertitudes et de leurs liens dans le modèle | Sa validité exige des contrôles numériques |
| Erreur type | Racine carrée d’une variance, sur la diagonale de covariance | Son facteur est la racine du facteur de covariance |

Un résidu est une différence entre le modèle et une donnée.
Le Jacobien décrit comment les prédictions du modèle changent quand ses paramètres changent.
Un optimum est un point retenu par le calcul d’ajustement ; cet outil ne le recalcule pas.
Une covariance formelle ne garantit pas une erreur absolue sur le ciel.

## 2. Lire trois branches, sans modifier le seuil

La règle conservée comporte un maximum, c’est-à-dire le plus grand de deux nombres.
Sous les conditions précisées plus bas, le facteur de covariance est :

```text
K(f,r) = max(f²,r) / max(1,r)
facteur d’erreur type = sqrt(K(f,r))
```

`sqrt` signifie racine carrée.
Ces facteurs décrivent une prédiction algébrique, sans recalculer une covariance enregistrée.

| Branche enregistrée | Lecture | Limite |
|---|---|---|
| `r<1` : `proxy` | Le proxy domine au point de départ. | Une diminution peut rencontrer le plancher. |
| `r=1` : `boundary` | Le point de départ est exactement à la frontière. | L’égalité n’utilise aucune marge de reclassement. |
| `r>1` : `residual_floor` | Le plancher résiduel domine au point de départ. | Un facteur plus grand peut changer de branche. |

L’audit vérifie séparément la cohérence du ratio enregistré.
Il exige `abs(r-RSS/nu)/max(1,abs(r),abs(RSS/nu)) <= 1e-9`.
Cette tolérance de cohérence ne sert pas à transformer une valeur proche de `1` en frontière.
Une incohérence devient un incident technique, sans correction silencieuse du nombre.

![Schéma fictif bilingue : trois ratios déclarés donnent des facteurs conditionnels différents, pour les mêmes facteurs de bruit](images/branches-bruit-t1.svg)

**Lire sans image.** Le dessin utilise les ratios fictifs déclarés `0.0625`, `1` et `4`.
Les colonnes suivent toujours les facteurs de bruit `0.5`, `1` et `2`.
Pour `r=0.0625`, les facteurs de covariance sont `0.25,1,4` et ceux d’erreur type sont `0.5,1,2`.
Pour `r=1`, ils sont respectivement `1,1,4` et `1,1,2`.
Pour `r=4`, les deux listes sont `1,1,1`.
Les cartes distinguent les branches par leur texte, sans dépendre de leur couleur.
Ces nombres proviennent de la formule déclarée ; ils ne rapportent aucun ajustement ou résultat réel.

## 3. Vérifier les conditions avant d’interpréter

La prédiction suppose les mêmes pixels, optimum, Jacobien et bornes, avec le même ensemble de bornes actives.
Le proxy est uniforme par groupe ; ses facteurs ne changent pas séparément chaque pixel.
L’audit ne prouve pas que ces conditions resteraient vraies après un nouveau calcul.

| Condition examinée séparément | Question | Si elle manque |
|---|---|---|
| Convergence | Le calcul enregistré s’est-il terminé selon sa règle ? | Conserver le statut inconnu ou non satisfait. |
| Rang | Le Jacobien contient-il assez d’informations indépendantes ? | Ne pas supposer une covariance valide. |
| Conditionnement | Le calcul respecte-t-il son contrôle de stabilité numérique ? | Garder la limite ou l’échec enregistré. |
| Présence de covariance | Le rapport contient-il une covariance ? | Une absence ne devient jamais zéro. |
| Bornes | Une limite de paramètre affecte-t-elle l’interprétation ? | Ne pas conclure à une précision physique. |

Les états sont `met` (satisfait), `not_met` (non satisfait) et `unknown` (inconnu).
Une formule calculable ne transforme pas un état inconnu en condition satisfaite.
La branche du ratio reste classée indépendamment de ces prérequis.
`prediction_applicability` distingue `recorded_prerequisites_met`, `not_met` et `unknown`.
Ces libellés concernent les conditions enregistrées, sans vérifier leur maintien sous une modification hypothétique du bruit.
Lorsque les prérequis manquent ou échouent, les facteurs restent des expressions formelles conditionnelles.
Une erreur formelle plus petite ne prouve ni mesure meilleure ni cause instrumentale.
Aucun facteur ne projette une admission future ou ne réadmet un ancien refus.
Les seuils historiques, dont `0.5 pixel`, `5` pour le proxy de résidu pondéré et `1.5 pixel`, restent conservés.

## 4. Reproduire l’exercice JSON fictif

**Conditions supplémentaires.** Choisir deux sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse.
Conserver les anciennes sorties ; ne pas écraser un essai précédent.
Les sources épinglées doivent rester intactes pendant les deux phases.
L’outil ne suit aucun chemin inscrit dans le rapport.

Une surveillance extérieure suit le vrai processus Python : limite `600` secondes et pic mémoire inférieur à `4` Gio.
Avant chaque phase, garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Les commandes seules ne remplacent pas cette surveillance.
Ces budgets ne mesurent aucune performance sur images.

1. Créer le seul rapport fictif déclaré.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py demo local/branches-bruit-demo/fixture
$LASTEXITCODE
```

**À vérifier.** Une création complète rend `0` et écrit `fixture.json`.
La recette réutilise les états fictifs D11, avec cycle déclaré `r=0.0625/1/4`, proxy `s=8 ADU` et `nu=100`.
La dimension déclarée est `9`, ou `7` pour le fond constant.
Ce JSON ne contient aucun ajustement nouvellement exécuté.

2. Calculer l’empreinte du seul fichier choisi.

```powershell
$empreinte = (Get-FileHash .\local\branches-bruit-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** L’empreinte SHA-256 contient `64` caractères hexadécimaux, liés aux octets du fichier.
Elle ne donne aucune qualité scientifique aux valeurs déclarées.

3. Auditer ce JSON dans une autre sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py audit local/branches-bruit-demo/fixture/fixture.json --expected-sha $empreinte --output local/branches-bruit-demo/audit
$LASTEXITCODE
```

**À vérifier.** Un audit complet rend `0` et écrit `audit.json`, `report.md` bilingue et `branches.svg`.
Le code `0` indique un audit complet des états, sans qualification scientifique ni admission générale.
Le code `2` signale un incident ; conserver le message et toute sortie partielle.

4. Lire les garanties déclarées et les comptes.

```powershell
$audit = Get-Content .\local\branches-bruit-demo\audit\audit.json -Raw | ConvertFrom-Json
$audit | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, recorded_decisions_authoritative, criteria_reevaluated, pixels_read, fit_performed, embedded_paths_followed, covariance_recomputed, fixed_optimum_verified | ConvertTo-Json
$audit.counts | ConvertTo-Json -Depth 8
$audit.algebra_controls | ConvertTo-Json -Depth 8
Get-Content .\local\branches-bruit-demo\audit\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-noise-branch-audit-1`.
Séparer les comptes d’audit, les branches, les décisions conservées et les prérequis numériques.
`covariance_recomputed` et `fixed_optimum_verified` doivent rester `false`.
Aucune covariance n’est recalculée ; la fixité de l’optimum n’est pas vérifiée par cet audit.
Dans les lignes, `covariance_relation_verified` reste aussi `false` : l’identité n’est pas vérifiée sur une covariance recalculée.

5. Lire les facteurs et les états qui n’en possèdent pas.

```powershell
$audit.rows | Select-Object -First 3 | ConvertTo-Json -Depth 12
$audit.rows | Where-Object audit_state -ne 'classified' | ConvertTo-Json -Depth 12
```

**À vérifier.** Les facteurs suivent l’ordre `0.5,1,2`, avec facteur de covariance et facteur d’erreur type distincts.
`missing_fields` signifie « champs manquants » ; `not_run` signifie « non exécuté ».
Ces états restent différents d’une branche calculée, sans facteur inventé ou valeur absente remplacée par zéro.

## 5. Comprendre les témoins scalaires

Le protocole S2D-12 déclare aussi un exemple à un seul paramètre : `J0=1`, `nu=1`, RSS brute `4`.
`J0` est ici le Jacobien brut ; cette RSS brute diffère de la RSS pondérée du tableau de la section 1.
Pour les facteurs `0.5,1,2`, la formule déclare les covariances `[4,4,4]` depuis le proxy de base `1`.
Depuis le proxy de base `8`, elle déclare `[16,64,256]`.
Ces valeurs expliquent le plancher et la branche proxy ; elles ne proviennent pas d’un ajustement sur une image.
Leur calcul algébrique ne valide pas les autres hypothèses ni les conditions d’un instrument.

## 6. Garder les incidents et les inconnues

| Symptôme | Action utile |
|---|---|
| Sortie déjà présente | Choisir une autre sortie neuve ; conserver l’ancienne. |
| Empreinte différente ou source modifiée | Conserver le message et arrêter l’interprétation. |
| Rapport incomplet, doublon ou nombre non fini | Garder l’incident technique ; ne pas réparer silencieusement la donnée. |
| Ratio incohérent avec `RSS/nu` | Signaler l’écart avant toute conclusion de branche. |
| Champ ou condition absent | Conserver `missing_fields` ou `unknown`, sans substituer zéro. |
| État non exécuté après un primaire refusé | Garder `not_run` ; ne pas le compter comme un nouvel ajustement échoué. |

Un audit complet conserve les `800` états historiques prévus, même lorsque certains champs manquent ou ne sont pas exécutés.
Les refus enregistrés gardent leur autorité ; la formule ne remplace aucune décision.
Les détails réels restent privés ; l’exercice et l’image publics sont fictifs.
H1, H2, H4, H5 et les essais sur pixels attendent leurs lots distincts.
T1 et la fouille générale restent ouverts.

**Petite vérification.** Une branche décrit la formule, pas une cause physique.
Un facteur d’erreur type est la racine du facteur de covariance.
Un optimum supposé fixe n’est pas un optimum vérifié fixe.

## 7. Bilan de l’exemple public, 16 décembre 2026

Le code corrigé `19be922` a été publié avant les reprises depuis une copie propre.
Après confirmation de la fin des tests, le coordinateur a repris la démo puis les audits strictement en séquence.
Une première orchestration avait fait chevaucher tests et audit ; cette séquence a été invalidée.
Les comptes ci-dessous proviennent uniquement des reprises finales.
Les deux phases rendent `0` ; l’audit porte le schéma attendu et conserve les décisions.
Les lectures PowerShell des sorties publiques ont été vérifiées, sans relancer l’audit.

| Objet constaté dans l’exemple fictif | Nombre |
|---|---:|
| États de variante | `800` |
| Branches classées / champs manquants / non exécutés | `796 / 0 / 4` |
| Branches proxy / frontière / plancher résiduel | `266 / 265 / 265` |
| Décisions conservées : admises / refusées / non exécutées après primaire | `794 / 2 / 4` |
| Conditions numériques satisfaites / non satisfaites / inconnues | `3980 / 0 / 20` |

Les conditions sont comptées séparément des états ; cinq conditions sont examinées pour chacun des `800` états.
Les `20` inconnues concernent les quatre états non exécutés, sans quatre nouveaux ajustements échoués.
Les deux témoins algébriques retrouvent `[4,4,4]` et `[16,64,256]`, avec `answers_match=true` et `fit_performed=false`.

`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` et `recorded_decisions_authoritative` valent `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed`, `embedded_paths_followed`, `covariance_recomputed` et `fixed_optimum_verified` valent `false`.
Ces états attestent la portée de cet audit JSON fictif, sans validation expérimentale de H3.

Les tests ciblés finaux donnent `28` réussites et un contrôle sauté sous Windows, faute de privilège de lien symbolique (erreur `1314`).
Un premier essai a rencontré une erreur de préparation : le garde-fou JSON a refusé un nom `.fit` fictif.
Cette préparation a été corrigée ; aucune image n’a été lue ou créée pour ces tests.
Le contrôle sauté reste distinct d’une réussite.
Le premier audit du JSON réel s’était arrêté sur des indicateurs de borne sérialisés en `0.0`.
Le correctif traite ce format sans modifier les valeurs, les décisions ou les moteurs historiques.

**Statut générique réel.** L’audit du seul JSON réel autorisé est désormais complet, sans lecture de pixels.
Ses détails restent privés ; cette lecture ne valide pas expérimentalement H3 et n’établit aucune cause physique.

Les deux tutoriels conservent leurs `81` chapitres précédents octet par octet.
Les cinq blocs PowerShell sont identiques entre langues et entre guide et tutoriel ; les dix cibles locales des guides existent.
Le SVG a été lu comme XML et rendu localement en `760×1280` pixels, puis dans une colonne de `380` pixels.
Les deux rendus ont été examinés, sans texte coupé ; la description conserve sa taille quand l’image rétrécit.
Le texte du SVG possède des contrastes calculés de `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Les preuves restent dans `local/s2d13-control/docs/`.

Les comptes d’états et prédictions publiés concernent uniquement l’exemple fictif.
La revue documentaire ne constitue ni revue du lecteur GitHub au clavier, audit global d’accessibilité, essai débutant ou résultat sur des images réelles.
