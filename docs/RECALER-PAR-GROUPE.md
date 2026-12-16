# Recaler et contrôler chaque groupe séparément

[English version](en/RECALER-PAR-GROUPE.md).

Version : `0.17.0-alpha.13`, écrite `0.17.0a13` pour Python.

**But.** Calculer quatre transformations distinctes à partir de coordonnées déclarées, puis les contrôler avec d’autres points.
Le [plan S2D-8](../ROADMAP.md#t1-s2d-8--recalage-et-contrôles-séparés-par-groupe) fixe les rôles, critères et scénarios avant le code.
Cette étape ne charge aucun pixel ou FITS et ne mesure aucune étoile.
Elle ne qualifie pas la chaîne qui extrait des centres depuis des images.
Les moteurs, seuils et résultats historiques restent conservés.
Aucune commande `gar` ne change.

Le parcours vise un débutant, dès 10 ans avec de l’aide pour préparer les outils.
Ce but ne constitue pas un essai enfant ou un niveau scolaire vérifié.
Imagine deux feuilles transparentes portant cinq points nommés.
Trois points aident à déplacer et tourner une feuille ; les deux autres vérifient ce déplacement.
Il faut garder les deux rôles séparés pour que la vérification apporte une autre information.

## 1. Comprendre les mots et les rôles

| Terme | Sens dans ce guide |
|---|---|
| Coordonnée native | Position dans le repère numérique d’entrée, en pixels |
| Groupe de parité | Groupe d’indices de lignes et colonnes pairs ou impairs |
| Époque | Un ensemble de mesures à comparer à la référence |
| Repère F | Point utilisé pour calculer une transformation |
| Contrôle C | Point utilisé pour vérifier cette transformation, sans participer au calcul |
| Recalage rigide | Rotation et déplacement, sans changer la taille ou la forme |
| Rotation `R` | Matrice de quatre nombres décrivant une rotation dans le plan |
| Translation `T` | Vecteur de deux nombres décrivant un déplacement dans le plan |
| Résidu | Distance entre un point transformé et sa position de référence |
| RMS | Racine de la moyenne des carrés des résidus des repères |
| Extrapolation | Vérification d’un point situé hors du triangle des repères |
| Géométrie dégénérée | Repères trop proches d’un alignement pour fournir le triangle requis |
| Identité | Transformation qui laisse les coordonnées inchangées |
| Empreinte | Code calculé sur les octets pour contrôler la conservation d’un fichier |
| Sceau | Liste d’empreintes liant les prédictions aux fichiers qu’elles décrivent |

Les quatre groupes sont `parity_00`, `parity_01`, `parity_10`, `parity_11`.
Leurs indices utilisent `(ligne modulo 2, colonne modulo 2)`, en commençant à zéro.
Modulo `2` donne le reste de la division par deux : `0` pour pair, `1` pour impair.
Ces noms ne démontrent aucune couleur physique ou identité stellaire.
Le [guide des centres indépendants](MESURER-PARITES-INDEPENDANTES.md) conserve cette distinction.

Dans chaque groupe, `F1`, `F2`, `F3` calculent la transformation.
`C1` et `C2` la vérifient ensuite ; ils ne doivent jamais modifier ce calcul.
Ces étiquettes et ces rôles sont fixés avant l’analyse.
Aucune recherche d’association ou substitution de point n’est effectuée.
Une étiquette indique un rôle déclaré ; elle ne confirme pas l’identité d’un objet réel.

![Schéma fictif : trois repères forment un triangle, C1 est intérieur, C2 est extérieur ; quatre transformations restent séparées](images/recalage-par-groupe.svg)

**Lire sans image.** Les trois carrés `F1/F2/F3` forment le triangle de calcul.
Le cercle `C1` est à l’intérieur ; le losange `C2` est à l’extérieur.
Les contrôles servent à vérifier le résultat, sans rejoindre les repères du calcul.
Quatre cadres portent ensuite leur propre `R` et leur propre `T`, sans moyenne entre groupes.
Les positions du dessin sont illustratives ; ce ne sont ni les entrées réservées ni des observations.
Ce schéma ne représente aucune mesure réussie ou capture d’application.

## 2. Lire le contrat de transformation

Le [module de recalage](../examples/register_stellar_parities.py) porte l’identifiant `stellar_parity_registration_v1`.
Le [pilote du banc](../examples/validate_stellar_parity_registration.py) sépare préparation, prédiction et comparaison.
La formule appliquée est `référence = R × courant + T`.
Elle transforme les coordonnées courantes vers le repère de référence.
La rotation conserve un déterminant `+1` ; aucun reflet, changement d’échelle ou cisaillement n’est ajouté.
Un reflet inverse une orientation ; un cisaillement déforme les angles.
La méthode SVD décompose une matrice pour calculer cette rotation.
Elle utilise le centroïde des trois repères de chaque groupe, côté courant et référence.
Un centroïde est ici la moyenne des coordonnées de ces trois points.
Cette moyenne interne ne mélange pas les groupes et ne crée aucune position globale.
Le nouveau code reprend explicitement la petite formule historique, sans modifier son parent.

| Contrôle fixe | Condition |
|---|---|
| Rôles | Trois repères distincts et deux contrôles distincts |
| Mesures déclarées | Cinq admises dans le courant et cinq dans la référence, pour chaque groupe |
| Triangle de repères, courant et référence | Hauteur minimale `20` pixels chacun |
| RMS des repères | `<=1.5` pixel |
| Chaque contrôle | Résidu `<=1.5` pixel |
| Époque complète | Quatre groupes admis |
| Point extérieur au triangle | Marqueur descriptif d’extrapolation ; aucun nouveau seuil |

Une mesure est dite admise lorsque son champ `accepted` vaut `true` dans les coordonnées fournies.
Le présent banc ne démontre pas que cette déclaration vient d’un ajustement de pixels valide.
L’adaptateur extrait les groupes du format S2D-7 vérifié, sans recalculer un centre.
Il conserve l’admission propre du groupe, même si son profil complet est refusé.
Un refus bloque le groupe concerné ; les autres restent examinés.
Une référence refusée bloque ce groupe à toutes les époques, sans repère de secours.
Un groupe `unavailable` ne possède aucun `R/T` utilisable.
Un groupe `refused` après résidu excessif conserve ses `R/T` diagnostiques, sans être admis.
Une donnée absente ou non finie n’est jamais remplacée par zéro.
Non finie signifie ici indéfinie ou infinie.

Le marqueur situe le contrôle par rapport au triangle des repères de référence.
Le marqueur de `C2` indique une extrapolation ; il ne provoque pas automatiquement un refus.
Un résidu excessif ou une autre condition du contrat peut provoquer ce refus.
Les distances de contrôle doivent rester séparées des résidus utilisés pour calculer `R/T`.
Aucune covariance de recalage ou entre groupes n’est produite.
Aucun couple `R/T` global n’est produit.
Les quatre couples `R/T` ne sont jamais moyennés.

### Comprendre le cas particulier E0

`E0` est la référence comparée à elle-même.
Lorsque `is_reference=true`, le programme exige d’abord des mesures courantes identiques à la référence.
Il impose ensuite l’identité pour les groupes admissibles.
Cette construction ne fournit pas un contrôle indépendant de précision.
Des résidus nuls à `E0` ne valident donc pas les autres époques.
Une référence refusée ou une géométrie invalide ne devient pas admise grâce à cette identité.

## 3. Distinguer le réservé de coordonnées et les images

Le banc est réservé à une étape interne : ses coordonnées sont générées après gel et publication des sources stabilisées.
Les paramètres de fabrication sont connus et fixés dans la feuille de route.
Cela ne constitue ni une certification externe ni une cécité du générateur.
Les prédictions sont scellées avant comparaison avec les réponses séparées.
Aucune entrée de ce banc n’est générée pendant le développement.

Il comporte quatre scénarios, huit époques chacun et quatre groupes : `32` époques et `128` états.
Ces `128` états sont des recalages de coordonnées, pas les `128` centres du chapitre 76.
Aucun tableau de pixels ou ajustement d’étoile n’est réutilisé ou calculé.
Un bruit gaussien d’écart type `0.03` pixel est ajouté aux coordonnées selon la recette fixée.
Gaussien décrit une répartition en cloche ; l’écart type décrit l’étalement des variations.
Les positions vraies, transformations attendues et états attendus restent dans les réponses séparées.
Les mouvements entre groupes sont inventés pour tester le logiciel, sans modèle physique du Seestar.

| Scénario fixé | Situation testée | Résultat attendu, sans succès présumé |
|---|---|---|
| `A` | Coordonnées nominales | `28/28` recalages et `7/7` époques admis hors `E0` ; erreur de transformation `<=0.5` pixel |
| `B` | `C2` décalé de `(+6,−4)` pixels à `parity_01/E3`, encore déclaré admis | Contrôle refusé ; trois autres groupes admis ; époque `E3` refusée |
| `C` | `F2` de référence refusé dans `parity_10` | Groupe indisponible aux huit époques, sans `R/T` ; autres groupes conservés |
| `D` | Repères de référence presque alignés dans `parity_11` | Même blocage local pour la géométrie défectueuse |

L’erreur de transformation compare les points vrais transformés aux points vrais de référence.
Elle est mesurée sur cinq positions par groupe nominal hors `E0`.
Ce n’est pas un résidu de pixel ou une erreur astrométrique du ciel.
La recette détaillée de positions, graines et mouvements reste consultable dans le plan.
Une graine est un nombre permettant de reproduire un tirage de bruit.

### Refaire les trois phases, puis lire leurs états

**Prérequis.** Utiliser les dépendances de [l’installation](../INSTALL.md) et les sources de cette livraison.
Ouvrir PowerShell à la racine du projet.
Choisir une sortie neuve sous `local/` ; conserver tout essai précédent.
Ne pas changer les sources ou dépendances entre les phases.
La génération du banc suit la publication du gel des sources, pas le développement.

La surveillance garde dix minutes, un pic inférieur à `4` Gio et plus de `1` Gio de mémoire disponible.
Elle conserve plus de `3` Gio de disque et suit le processus réel de calcul.
Les commandes seules ne remplacent pas cette surveillance extérieure.
Si `prepare` ou `predict` rend `2`, arrêter l’atelier.
Conserver le message et les fichiers partiels.
Pour `compare`, distinguer un objectif échoué d’un incident technique grâce aux champs et au message.

1. Déclarer la racine autorisée de cet atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Cette variable concerne la session et ses processus enfants ; les sorties restent dans son sous-dossier `local/`.

2. Préparer les seules coordonnées dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py prepare local/recalage-groupes-demo/inputs
$LASTEXITCODE
```

**À vérifier.** Une préparation réussie rend `0` et produit `manifest.json`, les réponses séparées et les entrées dans `cases/`.
Aucun NPY ou FITS n’est généré.

3. Prédire les états sans ouvrir les réponses.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py predict local/recalage-groupes-demo/inputs/manifest.json --output local/recalage-groupes-demo/predictions
$LASTEXITCODE
```

**À vérifier.** Une passe complète rend `0` et conserve `predictions.json`, `prediction-seal.json` et ses fichiers de progression.
Le sceau doit exister avant comparaison aux réponses.

4. Comparer les prédictions scellées aux réponses.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py compare local/recalage-groupes-demo/inputs/manifest.json --predictions local/recalage-groupes-demo/predictions/predictions.json --output local/recalage-groupes-demo/comparison
$LASTEXITCODE
```

**À vérifier.** Lire `comparison.json` avant d’interpréter le code de retour.
Un bilan complet peut rendre `2` si les cibles de coordonnées échouent.
Si ce fichier manque, conserver le message et les fichiers partiels avant toute lecture.

5. Lire l’état complet, les cibles et les limites.

```powershell
$comparaison = Get-Content .\local\recalage-groupes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, coordinate_targets_passed, case_count, group_state_count | ConvertTo-Json
$comparaison | Select-Object A_nonreference_accepted_groups, A_nonreference_accepted_epochs, A_true_probe_count, A_maximum_true_probe_error_pixels | ConvertTo-Json
$comparaison | Select-Object coordinate_contract_only, pixel_pipeline_qualified, real_images_authorized, global_transform_defined | ConvertTo-Json
```

**À vérifier.** Les comptes concernent des époques et des états de groupe, pas des centres mesurés ou des images qualifiées.
`coordinate_contract_only=true` reste distinct des autorisations de pixels ou d’images réelles.

6. Lire les quatre transformations séparées de A-E1.

```powershell
$epoque = $comparaison.results | Where-Object case_id -eq 'A-E1'
$epoque.groups | Select-Object group_id, accepted, R, T | ConvertTo-Json -Depth 5
[pscustomobject]@{R_global_present=($epoque.PSObject.Properties.Name -contains 'R'); T_global_present=($epoque.PSObject.Properties.Name -contains 'T')} | ConvertTo-Json
```

**À vérifier.** Chaque groupe conserve son propre `R/T`.
Les deux champs `R_global_present` et `T_global_present` rendent `false` ; aucun couple global n’est produit.

7. Vérifier les marqueurs E0 et les contrôles de A-E1.

```powershell
$reference = $comparaison.results | Where-Object case_id -eq 'A-E0'
$reference.groups | Select-Object group_id, reference_identity_by_definition, independent_control_test_performed | ConvertTo-Json
$epoque.groups[0].controls | Select-Object label, extrapolated, independent_test, residual_pixels | ConvertTo-Json
```

**À vérifier.** Les identités admises de `A-E0` sont construites et non indépendantes.
Dans `A-E1`, le contrôle `C1` est intérieur et `C2` extrapolé.
Un marqueur d’extrapolation ne remplace pas la lecture du résidu.



### Résultat du banc de coordonnées reproduit le 16 décembre 2026

L’export propre reprend les sources figées au commit `6e629e15`.
Ses `768` contenus Git sont vérifiés ; les `16` FITS publics sont exclus de cet export.
Les `60` contrôles ciblés réussissent avant la génération du réservé de coordonnées.
L’interpréteur préparé et ses dépendances sont réutilisés, sans installation neuve dans l’export.
Les trois phases surveillées conservent sources et entrées intactes.
Le suivi vise le processus réel de calcul, pas seulement le lanceur Windows.
Les commandes montrent l’interpréteur habituel dans `.venv` ; l’export utilise le chemin de l’interpréteur préparé.
Les mêmes phases et arguments ont été exercés avec ce chemin adapté.

| Scénario | Époques admises | Groupes admis | Groupes refusés avec diagnostic | Groupes indisponibles |
|---|---:|---:|---:|---:|
| `A` | 8 / 8 | 32 / 32 | 0 | 0 |
| `B` | 7 / 8 | 31 / 32 | 1 | 0 |
| `C` | 0 / 8 | 24 / 32 | 0 | 8 |
| `D` | 0 / 8 | 24 / 32 | 0 | 8 |

Le bilan conserve `complete=true`, `coordinate_targets_passed=true` et `exit_code=0`.
Une cible de refus attendu peut être satisfaite ; réussir ce banc ne signifie pas admettre tous les états.
Pour `A`, hors `E0`, `28` groupes sur `28` et `7` époques sur `7` sont admis.
L’erreur maximale de transformation vaut `0.087358` pixel sur `140` positions vraies inventées.
Ces positions appartiennent aux cinq points de chaque groupe nominal hors référence.
Cette erreur ne mesure ni une précision de ciel, ni un centrage depuis des pixels.

Le bilan conserve `111` états admis, `1` refusé et `16` indisponibles.
Ces comptes décrivent des défauts imposés ; ils ne constituent pas un taux de performance sur images.
Les `14` identités `E0` admises restent construites et non indépendantes.
À `B-E3`, `parity_01` est refusé ; le résidu de `C2` vaut `7.178130` pixels, au-dessus de `1.5`.
Ses `R/T` diagnostiques restent conservés ; les trois autres groupes sont admis.
Dans `C`, `parity_10` est indisponible aux huit époques à cause de sa référence refusée.
Dans `D`, `parity_11` est indisponible aux huit époques à cause du triangle de référence défectueux.
Les états indisponibles ne possèdent aucun `R/T`, y compris à `E0`.
Les transformations diagnostiques d’un groupe refusé ne sont pas des transformations admises.
Les contrôles extérieurs conservent leur marqueur descriptif, sans nouveau seuil de rejet.
`pixel_pipeline_qualified=false`, `real_images_authorized=false` et `global_transform_defined=false` restent explicites.
Aucun reçu autorisant le réel n’est produit.
Une reproduction de ce banc maintenant connu n’est pas une nouvelle réserve indépendante.



## 4. Dépanner et garder la portée du résultat

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Conserver l’essai ; choisir une sortie neuve |
| Empreinte différente ou liste incomplète | Conserver l’incident ; ne pas interpréter un bilan normal |
| Référence d’un groupe refusée | Garder ses huit états indisponibles ; lire les autres groupes |
| Contrôle extérieur | Lire son résidu et son marqueur, sans inventer un nouveau seuil |
| E0 semble parfait | Garder le marqueur d’identité non indépendante |
| Code `2` de comparaison | Lire `complete`, `coordinate_targets_passed` et le message |

`prepare` et `predict` rendent `0` si leur phase est complète et intègre, sinon `2`.
`compare` peut conserver `complete=true` et rendre `2` si les cibles de coordonnées échouent.
Un code `2` ne signifie donc pas toujours une interruption.
Aucun échec ne déclenche un réglage du générateur ou des critères.
Le champ `pixel_pipeline_qualified` reste `false`, quelle que soit la réussite du banc de coordonnées.
`real_images_authorized=false` reste également conservé ; aucun reçu réel n’est émis.

Le jalon `T1` reste ouvert.
Un nouveau réservé sur images doit encore vérifier toute la chaîne de mesure et recalage avant le réel.
Les repères et contrôles devront y être fixés avant analyse.
Aucune récupération d’étoile, précision astrométrique, identité, trajectoire de mobile ou cause réelle n’est qualifiée ici.
Aucun USB, FITS, catalogue ou réseau astronomique n’intervient.

**Petite vérification.** Un `C2` extérieur est-il automatiquement refusé ? Réponse : non.
L’extrapolation est un marqueur descriptif ; les critères de résidu et les autres contrôles restent applicables.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucun audit d’accessibilité, essai débutant ou certificat de conformité n’est annoncé.
