# Mesurer séparément les quatre groupes de parité

[English version](en/MESURER-PARITES-INDEPENDANTES.md).

Version de cette livraison : `0.17.0-alpha.12`, écrite `0.17.0a12` pour Python.

**But.** Ajuster un centre et une forme pour chacun des quatre groupes de pixels, dans un exercice entièrement fictif.
Le [plan S2D-7](../ROADMAP.md#t1-s2d-7--un-centre-et-une-forme-par-groupe-sur-du-fictif) fixe ce contrat avant les calculs.
Le nouveau modèle est séparé ; les anciens calculs, critères, sources et résultats restent conservés.
Ce contrat n’est pas l’ancien profil déclaré corrigé.
Il ne fournit aucun centre global, moyenne des centres ou recalage.
Aucune commande `gar` n’est modifiée.

Le parcours vise un débutant, dès 10 ans avec de l’aide pour préparer les outils.
Ce but ne constitue pas un essai enfant ou un niveau scolaire vérifié.
Imagine quatre groupes de carreaux, chacun avec sa propre petite tache lumineuse.
Cet atelier décrit chaque tache séparément avant de chercher un usage commun ultérieur.

## 1. Comprendre les quatre résultats

| Terme | Sens dans ce guide |
|---|---|
| Indice | Numéro d’une ligne ou d’une colonne, commençant ici à zéro |
| Parité | Groupe défini par les indices pairs ou impairs de ligne et de colonne |
| Centre | Position décrivant le milieu d’un profil lumineux |
| Profil | Modèle décrivant la répartition de la lumière |
| Sigma | Paramètre d’étalement du profil, exprimé en pixels |
| Forme | Largeurs et orientation décrivant cet étalement |
| Variante | Ajustement de vérification prévu à l’avance |
| Admission | État où tous les critères requis sont satisfaits |
| Résidu | Différence entre une valeur de l’image et celle du modèle |
| Poids | Importance donnée à un pixel dans l’ajustement |
| Degrés de liberté | Nombre de pixels utiles moins le nombre de paramètres ajustés |
| Covariance | Tableau décrivant des incertitudes et leurs relations dans le modèle |
| ADU | Unité numérique de l’image, sans conversion directe en photons |
| Fond | Niveau de l’image en dehors du signal modélisé |
| Anneau | Zone entourant le guide pour estimer ce fond |
| Masque | Ensemble des pixels exclus du calcul |
| Empreinte | Code calculé sur les octets pour contrôler leur conservation |
| Sceau | Liste d’empreintes reliant les prédictions à leurs entrées |
| Réservé | Jeu d’évaluation distinct, avec réponses cachées jusqu’au gel des prédictions |

Les groupes `p00`, `p01`, `p10`, `p11` utilisent `(ligne modulo 2, colonne modulo 2)`.
Modulo `2` donne le reste de la division par deux : `0` pour pair, `1` pour impair.
`x` repère la colonne ; `y` repère la ligne.
Ces noms ne démontrent aucune couleur physique ou identité stellaire.
Le [guide des déclarations géométriques](EXAMINER-GEOMETRIE-PARITES.md) explique cette limite.

![Schéma fictif : quatre cadres séparés portent chacun un centre, une forme et cinq emplacements de variante](images/parites-independantes.svg)

**Lire sans image.** Chaque cadre représente un groupe, avec son centre et sa forme propres.
Les cadres sont séparés pour la lecture ; leurs positions ne représentent pas celles de pixels observés.
Chaque groupe possède cinq emplacements : primaire, rayons `10` et `14`, masque dilaté et fond constant.
Le schéma ne marque aucune admission ; il décrit la structure prévue des résultats.
Aucun point central ne rassemble les quatre groupes.
Il s’agit d’un schéma fictif, pas d’une capture d’application ou d’une observation.

Chaque groupe est admis seulement si ses cinq variantes passent.
Le profil complet est admis seulement si ses quatre groupes passent.
Un primaire refusé bloque les quatre autres variantes de son groupe.
Les autres groupes restent examinés.
Chaque profil retourné conserve vingt emplacements ; un état non exécuté n’est pas une mesure nulle.
Les distances entre groupes restent descriptives, sans erreur envers un centre commun inexistant.
Aucune covariance entre groupes n’est produite.

## 2. Lire le nouveau contrat numérique

Le [modèle expérimental](../examples/guided_stellar_prf_by_parity.py) porte l’identifiant `guided_stellar_prf_by_parity_v1`.
Le [pilote de l’atelier](../examples/validate_stellar_prf_by_parity_open.py) sépare préparation, prédiction et comparaison.
Ce modèle laisse le centre et la forme libres dans chacune de ses cinq variantes.
L’ancien profil conserve ses neuf variantes et ses calculs historiques.
Comparer leurs nombres ne suffit pas pour déclarer une amélioration validée.
Le [diagnostic précédent](DIAGNOSTIQUER-CENTRE-PARITES.md) reste conservé avec ses résultats.
Les tableaux neufs empêchent de traiter leurs comptes d’admission comme une comparaison sur les mêmes entrées.

| Élément du nouveau contrat | Valeur fixée |
|---|---|
| Fenêtre native | `49 × 49` pixels ; aucun retournement ou rééchantillonnage |
| Fond | Anneau de rayons `16–24` pixels ; au moins `100` pixels par groupe |
| Pixels d’ajustement | Au moins `25` par groupe |
| Masque | Valeurs non finies ou `>=65000` ; variante dilatée par carré `3 × 3` |
| Proxy de bruit | `max(1 ADU, 1.4826 × MAD)` par groupe ; poids fixes entre variantes |
| Départ unique | Guide fourni, `sigma_x=sigma_y=3.5`, `rho=0` |
| Bornes | Décalage au guide `±6` pixels ; sigma `0.5–4` ; rho `−0.8–0.8` |
| Paramètres complets | `9` par groupe ; `7` avec fond constant |
| Variantes | Primaire rayon `12`, rayons `10/14`, masque dilaté, fond constant |
| Distance au primaire du même groupe | `<=0.5` pixel pour chaque variante requise |
| Somme des carrés des résidus pondérés / degrés de liberté | `<=5`, sans l’appeler chi carré calibré |
| Pic sur pixel valide / bruit | `>=5` |
| Rang et condition | Rang plein ; condition normalisée `<=1e8` |
| Incertitude formelle maximale du centre | `<=0.5` pixel, conditionnelle au modèle |
| Recherche numérique | BVLS/TRF conservés ; `300` évaluations et `4000` appels maximum par variante |

Dilater un masque élargit la zone exclue autour des pixels concernés.
Une valeur non finie est indéfinie ou infinie ; le calcul ne l’utilise pas.
MAD décrit ici l’écart absolu médian autour de la médiane.
Le proxy est une approximation du bruit, pas un modèle physique complet du capteur.
Entre deux images, ce proxy et les poids peuvent changer.
Un résidu pondéré plus faible ne prouve donc pas, seul, un meilleur modèle.
Le score additionne les carrés des différences pondérées, puis divise par les degrés de liberté.
Ce score n’est pas une mesure physique calibrée.
`rho` décrit une corrélation entre les deux coordonnées de la forme.
BVLS et TRF sont les méthodes numériques utilisées pour chercher les paramètres dans leurs bornes.
Le calcul emploie les logarithmes des largeurs ; les résultats restent exprimés en pixels.
Une pente décrit une variation progressive du fond dans une direction.
La covariance reste conditionnelle aux données, poids et hypothèses du groupe concerné.
Elle ne qualifie aucune incertitude physique complète ou position céleste.

## 3. Préparer un exercice ouvert neuf

L’exercice contient exactement `32` tableaux de `81 × 81` pixels, avec un signal isolé chacun.
Il croise `2` états de centre, `2` états de forme, `2` positions et `4` réalisations de bruit.
Un tel croisement est un plan factoriel : chaque combinaison prévue possède son cas.
Les tableaux précédents ne sont pas réutilisés.

| Facteur | Premier état | Second état |
|---|---|---|
| Centre `C` | `C0` : centres tous au guide `c0` | `C1` : x−1 pour `p00/p11`, x+1 pour `p01/p10` |
| Forme `F` | `F0` : sigmas circulaires `2` partout | `F1` : sigmas `1,2,3,2` pour `p00,p01,p10,p11` |
| Position `P` | `P0` : guide `(40.25,40.75)` | `P1` : guide `(41.60,41.10)` |

Les coordonnées sont écrites `(x,y)` ; le point est le séparateur décimal dans ces exemples.
Le guide sert au départ ; il ne devient pas un centre global du résultat.
Tous les profils générés sont circulaires, avec `rho=0`.
Le fond constant vaut `8000` ADU.
Le coefficient de flux intégré vaut `200000` ADU par groupe, distinct de la somme des seuls pixels échantillonnés.

`N0` ne reçoit aucun bruit ajouté.
`N1`, `N2`, `N3` reçoivent un bruit gaussien d’écart type `250` ADU.
Gaussien décrit ici une répartition en cloche ; l’écart type décrit son étalement.
Une réalisation est un tirage particulier de ce bruit.
La graine `2026121507 + 10 × P + N` permet de reproduire chaque tirage bruité.
Le même tableau de bruit sert aux quatre combinaisons `C/F` de chaque couple `P/N`.
Ce bruit apparié ne représente pas quatre tirages indépendants.
Le lot contient huit cas sans bruit et 24 bruités.

Le générateur intègre la lumière sur la surface de chaque pixel par une méthode indépendante.
Il compare les ordres `32` et `64` de Gauss–Legendre, une méthode numérique d’intégration.
L’ordre `64` est conservé si l’écart maximal reste `<=0.0001` ADU par pixel après multiplication par le flux.
Les tableaux NPY sont des fichiers de nombres NumPy ; ce ne sont pas des observations FITS.
Les réponses restent séparées du manifeste lu pour prédire.
Un manifeste décrit les entrées, leurs facteurs et leur provenance.
Toutes les prédictions sont scellées avant la comparaison aux réponses.
Une entrée modifiée ou un lot incomplet produit un échec, jamais un bilan normal.

### Refaire les trois phases séparément

**Prérequis.** Utiliser les dépendances de [l’installation](../INSTALL.md) et les sources de cette livraison.
Ouvrir PowerShell à la racine du projet.
Choisir une arborescence neuve sous `local/` ; conserver tout essai antérieur.
Ne pas changer les sources ou dépendances entre les phases.
Si `prepare` ou `predict` rend `2`, arrêter l’atelier.
Conserver le message et les fichiers de cet incident.
Si `compare` rend `2`, lire ses champs et son message pour distinguer un objectif échoué d’un incident technique.

La passe surveillée garde dix minutes, un pic inférieur à `4` Gio et plus de `1` Gio de mémoire disponible.
Elle conserve aussi plus de `3` Gio d’espace disque.
Les commandes seules ne remplacent pas cette surveillance extérieure du processus réel de calcul.

1. Déclarer la racine autorisée de cet atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Cette variable concerne la session PowerShell et ses processus enfants.
Les sorties suivantes restent dans le sous-dossier `local/` de cette racine.

2. Préparer les tableaux fictifs dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py prepare local/parites-independantes-demo/inputs
$LASTEXITCODE
```

**À vérifier.** La préparation réussie rend `0` et crée `specification.json`, `manifest.json`, `truth.json` et les tableaux dans `arrays/`.

3. Produire les prédictions sans ouvrir les réponses.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py predict local/parites-independantes-demo/inputs/manifest.json --output local/parites-independantes-demo/predictions
$LASTEXITCODE
```

**À vérifier.** Une passe complète rend `0` et conserve `predictions.json`, `prediction-seal.json` et ses fichiers de progression.
Les refus scientifiques restent dans ces fichiers ; ils ne deviennent pas des exécutions manquantes.

4. Comparer les prédictions scellées aux réponses de chaque groupe.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py compare local/parites-independantes-demo/inputs/manifest.json --predictions local/parites-independantes-demo/predictions/predictions.json --output local/parites-independantes-demo/comparison
$LASTEXITCODE
```

**À vérifier.** Lire `comparison.json` avant de conclure à partir du code de retour.
Un bilan complet peut rendre `2` lorsque `open_targets_passed=false`.
Si `comparison.json` manque, conserver le message et les fichiers partiels avant toute lecture du bilan.

5. Lire les états d’exécution, les objectifs et les limites.

```powershell
$comparaison = Get-Content .\local\parites-independantes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, open_targets_passed, case_count, group_count, variant_state_count | ConvertTo-Json
$comparaison | Select-Object accepted, accepted_centres, maximum_accepted_centre_error_pixels, median_accepted_centre_bias_pixels, median_accepted_centre_bias_norm_pixels | ConvertTo-Json
$comparaison | Select-Object common_centre_defined, intergroup_covariance_available, reserved_validation, real_images_authorized | ConvertTo-Json
```

**À vérifier.** Comparer les admissions aux objectifs, sans confondre nombre de profils, de groupes et d’états.
Les valeurs de limite ne changent pas si un objectif échoue.

6. Lire les quatre centres fictifs du premier profil.

```powershell
$predictions = Get-Content .\local\parites-independantes-demo\predictions\predictions.json -Raw | ConvertFrom-Json
$profil = $predictions.results[0].profile
$profil.groups | Select-Object group_id, accepted, centre_native_pixels | ConvertTo-Json -Depth 4
($profil.PSObject.Properties.Name -contains 'centre_native_pixels') | ConvertTo-Json
```

**À vérifier.** Les identifiants JSON `parity_00`, `parity_01`, `parity_10`, `parity_11` correspondent aux groupes pédagogiques `p00`, `p01`, `p10`, `p11`.
Les coordonnées de chaque groupe sont dans l’ordre `(x,y)`, en pixels natifs.
Le dernier test rend `false` : aucun champ `centre_native_pixels` n’existe au niveau global du profil.
Une valeur de groupe refusée ou absente ne doit pas être remplacée par zéro.


### Résultat de l’exercice reproduit le 15 décembre 2026

L’export propre reprend les sources figées au commit `e0c33658`.
Ses `761` contenus Git sont vérifiés ; les `16` FITS publics sont exclus de cet export.
Les `191` contrôles ciblés réussissent : `68` nouveaux et `123` du profil historique conservé.
L’interpréteur préparé et ses dépendances sont réutilisés, sans installation neuve dans l’export.
Les trois phases surveillées conservent sources et entrées intactes.
La surveillance suit le processus réel de calcul, pas seulement le lanceur Windows.
Les commandes montrent l’interpréteur habituel dans `.venv` ; l’export utilise le chemin de l’interpréteur préparé.
Les mêmes phases et arguments ont été exercés avec ce chemin adapté.

| Cas fictifs | Profils admis | Groupes admis |
|---|---:|---:|
| `C0/F0` | 8 / 8 | 32 / 32 |
| `C1/F0` | 8 / 8 | 32 / 32 |
| `C0/F1` | 8 / 8 | 32 / 32 |
| `C1/F1` | 8 / 8 | 32 / 32 |

Le bilan conserve `complete=true`, `open_targets_passed=true` et `exit_code=0`.
Il compte `32` profils admis sur `32` et `128` centres admis sur `128`.
L’erreur maximale des groupes admis vaut `0.313180` pixel.
La norme de leur biais médian vaut `4.001489e-11` pixel.
Si une statistique vaut `null`, aucune valeur numérique n’est disponible ; elle ne vaut pas zéro.
La notation `e-11` signifie multiplier par dix à la puissance moins onze.
Elle écrit un nombre très petit sans aligner beaucoup de zéros.
Le biais agrégé mélange `32` centres sans bruit et `96` centres bruités dans cet exercice.
Sa petite valeur ne signifie pas un biais physique nul et peut masquer des variations entre facteurs.
Ces résumés portent sur les groupes admis, y compris ceux d’un profil complet refusé.
Ils ne remplacent pas les états des groupes refusés et ne créent aucune position globale.

Les `640` états comprennent `640` admissions, `0` refus et `0` états `not_run_primary_refused`.
Une variante admise ne signifie pas que le groupe ou le profil complet est admis.
Les positions des groupes restent séparées ; aucune moyenne n’est fabriquée pour l’ancien recalage.
`common_centre_defined=false`, `intergroup_covariance_available=false` et `real_images_authorized=false` restent explicites.
Les cibles ouvertes sont lues séparément de l’état complet ; aucun critère ne change après le résultat.
Cet exercice ne constitue aucune qualification réservée ou démonstration de cause réelle.



## 4. Interpréter les objectifs sans présumer leur réussite

Les cibles de cet exercice ouvert sont fixées avant calcul : `32` profils et `128` centres admis.
Chaque centre doit rester à `<=0.5` pixel de la réponse de son propre groupe.
La norme du biais médian doit rester à `<=0.15` pixel.
Le biais médian réunit les médianes des erreurs `x` et `y` parmi les groupes admis.
Cette statistique descriptive ne transforme pas les groupes en expériences indépendantes.
Résumer leurs erreurs ne crée aucune position globale d’étoile.
Une norme donne la longueur du vecteur de décalage.
Ces objectifs ne sont pas des résultats présumés.
Tout échec reste conservé ; aucun réglage ne sert à faire passer ces données déjà connues.
`prepare` et `predict` rendent `0` quand leur phase est complète et intègre, sinon `2`.
`compare` peut conserver `complete=true` et rendre `2` si les cibles ouvertes ne sont pas satisfaites.
Lire aussi `open_targets_passed`, les champs du bilan et le message ; le code `2` ne signifie pas toujours une interruption.

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Garder l’essai ; choisir une sortie neuve |
| Empreinte différente | Garder l’incident ; ne pas interpréter le bilan |
| Comparaison de code `2` | Lire `complete`, `open_targets_passed` et le message pour distinguer les causes |
| Primaire d’un groupe refusé | Garder les quatre états bloqués ; lire les autres groupes |
| Variante non exécutée | Garder son état ; ne pas inventer un centre |
| Groupes éloignés | Décrire la distance ; ne pas fabriquer un centre commun |
| Moyenne souhaitée pour un recalage | Arrêter cette interprétation ; aucun point global n’est fourni |

Un exercice ouvert n’est pas un nouveau réservé et ne produit aucun reçu autorisant les images réelles.
Une récupération fictive ne confirme ni identité, astrométrie, cause réelle ou performance de recherche de mobiles.
L’astrométrie relie des positions d’image aux coordonnées du ciel.
Le jalon `T1` reste ouvert.
Un futur recalage par groupe nécessite ses propres repères, contrôles et qualification distincte.
Aucun FITS réel, accès USB, catalogue ou réseau astronomique n’intervient ici.

**Petite vérification.** Quatre centres admis autorisent-ils leur moyenne pour l’ancien recalage ? Réponse : non.
Ce contrat ne produit aucun centre global ou transformation de recalage.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucun audit d’accessibilité, essai débutant ou certificat de conformité n’est annoncé.
