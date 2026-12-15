# Diagnostiquer l’hypothèse de centre commun entre parités

[English version](en/DIAGNOSTIQUER-CENTRE-PARITES.md).

**But.** Comprendre ce qui change lorsque quatre groupes de pixels ne partagent plus le même centre ou la même largeur.
Le [plan S2D-6](../ROADMAP.md#t1-s2d-6--isoler-les-hypothèses-du-modèle-sur-du-fictif) fixe la recette avant les calculs.
Les images de cet atelier sont entièrement fictives.
Aucune image réelle, archive USB ou requête astronomique n’intervient.
La version de cette livraison est `0.17.0-alpha.11`, écrite `0.17.0a11` pour Python.
L’outil expérimental reste distinct des moteurs historiques et ne change aucune commande `gar`.
Les anciens paramètres, critères et résultats restent conservés.

Le parcours vise un débutant, dès 10 ans avec une aide pour préparer les outils.
Ce but ne constitue pas un essai enfant ou un niveau scolaire vérifié.
Pour commencer, imagine quatre groupes de petits carreaux sur un même cahier.
Peut-on décrire leurs quatre taches lumineuses avec un seul point central ?
Cet atelier pose cette question dans des conditions inventées et connues.

## 1. Comprendre les mots et la question

| Terme | Sens dans cet atelier |
|---|---|
| Parité | Groupe défini par les indices pairs ou impairs d’une ligne et d’une colonne |
| Centre | Position utilisée pour décrire le milieu d’un profil de lumière |
| Profil | Modèle décrivant la répartition de la lumière autour d’un centre |
| Gaussien | Décrit ici une forme douce en cloche |
| Admission | État où tous les critères du profil sont satisfaits |
| Réservé | Jeu d’évaluation distinct, avec réponses cachées jusqu’au gel des prédictions |
| Largeur `sigma` | Paramètre d’étalement d’un profil gaussien, exprimé en pixels |
| Facteur | Propriété dont on compare plusieurs états fixés à l’avance |
| Bruit | Variation ajoutée aux valeurs de l’image selon une règle connue |
| Réalisation | Un tirage particulier de ce bruit |
| ADU | Unité numérique de l’image ; elle ne représente pas directement un nombre de photons |
| Manifeste | Fichier décrivant les entrées et leur provenance |
| Empreinte | Code calculé sur les octets pour contrôler leur conservation |
| Sceau | Liste d’empreintes liant les prédictions aux fichiers qu’elles décrivent |
| Résidu | Différence entre une valeur de l’image et sa valeur prédite par le modèle |

Les indices commencent à zéro.
Les groupes `p00`, `p01`, `p10`, `p11` utilisent `(ligne modulo 2, colonne modulo 2)`.
Modulo `2` désigne le reste de la division par deux : `0` pour pair, `1` pour impair.
Ces noms ne représentent aucune couleur physique démontrée.
Le [guide des déclarations géométriques](EXAMINER-GEOMETRIE-PARITES.md) explique cette limite.

`c0` est le point utilisé comme guide avant l’ajustement.
Pour `C0`, les quatre profils partagent ce centre.
Pour `C1`, ils possèdent quatre centres déclarés, répartis sur deux positions horizontales.
Dans `C1`, `c0` reste seulement leur moyenne conventionnelle.
Une distance à cette moyenne n’est pas une erreur physique envers un vrai centre commun.

## 2. Lire la recette avant les résultats

Les 32 tableaux mesurent chacun `81 × 81` pixels.
Une seule source isolée est construite dans chaque tableau.
L’atelier croise `2` états de centre, `2` états de forme, `2` positions et `4` réalisations de bruit.
Le produit `2 × 2 × 2 × 4` donne `32` cas.
Un tel croisement est un plan factoriel : chaque combinaison prévue possède son cas.

| Facteur | Premier état | Second état |
|---|---|---|
| Centre `C` | `C0` : quatre centres égaux à `c0` | `C1` : `−1` pixel horizontal pour `p00/p11`, `+1` pour `p01/p10` |
| Forme `F` | `F0` : `sigma_x=sigma_y=2` partout | `F1` : sigmas circulaires `1,2,3,2` dans l’ordre des quatre groupes |
| Position `P` | `P0` : `c0=(40,40)` | `P1` : `c0=(41,41)` |

Les coordonnées sont écrites `(x,y)` ; `x` repère la colonne et `y` la ligne.
Tous les profils sont circulaires, sans corrélation entre les deux coordonnées.
Le fond constant vaut `8000` ADU.
Le coefficient de flux intégré vaut `200000` ADU pour chaque groupe.
Ce coefficient n’est pas la somme des seuls pixels échantillonnés de ce groupe.
Il ne faut donc pas comparer ces deux quantités comme si elles étaient identiques.
Aucune pente, saturation, valeur manquante ou coupure n’est ajoutée.

`N0` ne reçoit aucun bruit ajouté.
`N1`, `N2` et `N3` reçoivent un bruit gaussien d’écart type `250` ADU.
L’écart type décrit l’étalement des variations autour de leur moyenne.
Pour chaque couple `P/N`, le même tableau de bruit sert aux quatre combinaisons `C/F`.
Ce bruit apparié facilite leur comparaison ; il ne représente pas quatre tirages indépendants.
Pour `N=1..3`, la graine vaut `2026121406 + 10 × P + N`.
Une graine est le nombre qui permet de reproduire le tirage.
Le lot contient donc huit cas sans bruit et 24 cas bruités.

![Schéma fictif du centre commun C0 et des quatre centres déclarés C1, avec les largeurs F0 et F1](images/diagnostic-centre-parites.svg)

**Lire sans image.** Dans `C0`, les quatre repères se placent sur la verticale du guide `c0`.
Dans `C1`, `p00/p11` sont un pixel à gauche ; `p01/p10` sont un pixel à droite.
Le trait central de `C1` représente une moyenne conventionnelle et non un cinquième centre mesuré.
Les largeurs valent toutes `2` dans `F0` et `1,2,3,2` dans `F1`.
Les textes et les formes portent l’information ; aucune couleur physique n’est attribuée.
Le schéma décrit la recette, pas une image du capteur ni une capture d’application.

## 3. Séparer préparation, prédiction et comparaison

La préparation écrit les tableaux NPY, leur manifeste et les réponses dans des fichiers distincts.
NPY est un format de tableau NumPy ; ce lot ne produit pas des observations FITS.
Une intégration additionne le modèle sur la surface de chaque pixel.
Gauss–Legendre est ici une méthode numérique d’intégration.
Le générateur indépendant compare ses ordres `32` et `64`.
L’écart maximal autorisé est `0.0001` ADU par pixel après multiplication par le flux.
L’ordre `64` fournit les tableaux conservés.
Ce contrôle d’intégration ne constitue pas une validation du capteur.

La prédiction appelle une fois `fit_star` inchangé pour chaque image.
`fit_star` est une fonction interne, pas une commande `gar`.
Une variante est un ajustement de vérification prévu à l’avance.
Ses neuf variantes, refus et états non exécutés restent visibles.
Un état non exécuté n’est pas une mesure égale à zéro.
Toutes les prédictions sont scellées avant la comparaison aux réponses.
Une entrée ou source modifiée produit un échec ; un lot incomplet ne devient pas un bilan normal.
L’essai conserve les échecs partiels et ne remplace aucune sortie existante.
Il ne change aucun seuil après lecture des résultats.

### Refaire les trois opérations séparément

**Prérequis.** Utiliser les dépendances de [l’installation](../INSTALL.md) et la version livrée avec ce diagnostic.
Ouvrir PowerShell à la racine du projet.
Vérifier les ressources disponibles avant les calculs ; le temps nécessaire dépend de l’ordinateur.
La passe surveillée garde dix minutes, un pic inférieur à `4` Gio et plus de `1` Gio de mémoire disponible.
Les commandes seules ne remplacent pas cette surveillance extérieure.
Choisir une arborescence neuve sous `local/` ; conserver tout essai antérieur.
Ne pas changer les sources ou dépendances entre les trois opérations.
Si une étape rend `2`, arrêter l’atelier et conserver son message avant la suite.

1. Déclarer la racine autorisée de cet atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Cette variable ne vaut que pour la session PowerShell et ses processus enfants.
Les sorties suivantes restent dans le sous-dossier `local/` de cette racine.

2. Préparer les tableaux fictifs dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py prepare local/parites-centre-demo/inputs
$LASTEXITCODE
```

**À vérifier.** La préparation réussie produit `manifest.json`, `truth.json` et les tableaux dans `arrays/`.
Les réponses restent séparées du manifeste lu pour prédire.

3. Produire les prédictions sans ouvrir les réponses.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py predict local/parites-centre-demo/inputs/manifest.json --output local/parites-centre-demo/predictions
$LASTEXITCODE
```

**À vérifier.** Une passe complète produit `predictions.json` et `prediction-seal.json`.
Le sceau doit exister avant la comparaison.

4. Comparer les prédictions scellées aux réponses.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py compare local/parites-centre-demo/inputs/manifest.json --predictions local/parites-centre-demo/predictions/predictions.json --output local/parites-centre-demo/comparison
$LASTEXITCODE
```

**À vérifier.** La comparaison réussie produit `comparison.json` et rend `0`.
Un refus scientifique peut appartenir à une exécution complète de code `0`.
Un lot incomplet ou une intégrité refusée rend `2` ; conserver son message et ses fichiers.

5. Lire les états du bilan fictif.

```powershell
$comparaison = Get-Content .\local\parites-centre-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, case_count, accepted, reserved_validation, real_physical_cause_demonstrated | ConvertTo-Json
$comparaison.aligned_noiseless_controls | Select-Object case_id, accepted, common_centre_error_pixels | ConvertTo-Json -Depth 4
```

**À vérifier.** Lire les admissions séparément de l’état d’exécution complète.
Les deux témoins correspondent à `C0/F0/N0`, aux deux positions.
Leur admission ne qualifie aucune image réelle.


### Résultat fictif reproduit le 15 décembre 2026

L’export propre reprend les sources figées au commit `7e9ad2f`.
Ses `754` contenus Git sont vérifiés ; les `16` FITS publics sont exclus de cet export.
Les `166` contrôles ciblés réussissent : `43` pour le nouvel outil et `123` pour le profil conservé.
L’interpréteur préparé et ses dépendances sont réutilisés, sans installation neuve dans l’export.
Les trois phases surveillées se terminent avec le code `0` ; sources et entrées restent intactes.
La surveillance du benchmark suit le processus réel de calcul, pas seulement son lanceur.
Les commandes ci-dessus montrent l’interpréteur habituel dans `.venv` ; l’export utilise le chemin de l’interpréteur préparé.
Les mêmes phases et arguments ont été exercés avec ce chemin adapté.

| Cas fictifs | Admis sans bruit, sur 2 | Admis avec bruit, sur 6 | Refusés, sur 8 |
|---|---:|---:|---:|
| `C0/F0` | 2 | 6 | 0 |
| `C1/F0` | 0 | 0 | 8 |
| `C0/F1` | 0 | 0 | 8 |
| `C1/F1` | 0 | 0 | 8 |

Les deux témoins `C0/F0/N0` sont admis.
Le bruit seul n’empêche pas l’admission des six cas `C0/F0` bruités de ce lot.
Les cas à centres séparés ou largeurs différentes sont refusés dans cette recette.
L’erreur maximale envers le centre commun vaut `0.065499` pixel parmi les huit cas `C0/F0` admis.
Cette valeur est conditionnelle à leur admission ; elle ne décrit pas les cas refusés ou `C1`.
Dans `C1`, `common_centre_error_pixels` reste `null` : aucun vrai centre commun n’est défini.

Les `288` états comprennent `120` états admis, `48` refusés et `120` états `not_run_primary_refused`.
Un état de variante admis ne signifie pas que le profil complet est admis.
Le lot conserve `56` contrastes appariés descriptifs, sans indépendance statistique supposée.
Un contraste est ici la différence entre deux cas reliés par un facteur prévu.
Il ne fournit pas une nouvelle preuve physique.
`reserved_validation=false` et `real_physical_cause_demonstrated=false` restent explicites.
Aucun taux de refus n’était imposé ; ces résultats ne relâchent aucun critère.



## 4. Lire les différences sans inventer une cause

| Comparaison | Question posée |
|---|---|
| `C0/F0/N0`, aux deux positions | Le modèle décrit-il les témoins alignés et sans bruit ? |
| `C0/F0/N1..3` | Que change le bruit seul ? |
| `C1/F0` face à `C0/F0` | Que change la séparation des centres ? |
| `C0/F1` face à `C0/F0` | Que changent les largeurs différentes ? |
| `C1/F1` face aux autres états | Que change la combinaison des deux facteurs ? |

Un optimiseur peut converger tout en échouant aux critères d’admission.
Converger signifie que sa recherche numérique s’arrête selon ses règles.
Les refus et les résultats inattendus restent nécessaires pour comprendre le modèle.
Les statistiques des centres admis sont conditionnelles à cette admission ; elles ne décrivent pas les cas refusés.
L’atelier n’impose aucun taux de refus attendu.
Si les deux témoins alignés sans bruit échouent, examiner la génération et les conventions avant toute interprétation.
Ne pas régler les critères pour faire passer ces témoins.

## 5. Dépanner selon le symptôme

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Conserver l’essai ; choisir une sortie neuve |
| Fichier ou empreinte modifié | Conserver l’incident ; ne pas interpréter la comparaison |
| Prédictions incomplètes | Lire le message ; ne pas lancer la comparaison |
| Profil refusé | Lire sa cause et les états des variantes |
| Variante non exécutée | Garder son état ; ne pas inventer de centre |
| Distance à `c0` dans `C1` | La nommer écart conventionnel, sans erreur physique commune |

Cet essai est ouvert : ses facteurs et réponses sont connus.
Il ne constitue ni un nouveau réservé, une calibration ou un taux de faux positifs.
Une calibration relie une mesure à une référence connue.
Un faux positif est un signal signalé à tort ; cet essai ne mesure pas sa fréquence.
Il ne recherche aucun astéroïde, satellite ou autre mobile.
Une sensibilité observée sur ces images inventées ne démontre aucune cause dans les observations réelles.
Le jalon `T1` reste ouvert.
Un nouveau profil exige un plan et une qualification distincts avant toute image réelle.

**Petite vérification.** Dans `C1`, tous les groupes possèdent-ils un vrai centre commun ? Réponse : non.
Le point `c0` est seulement une moyenne conventionnelle dans cet état.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Aucun essai débutant, audit d’accessibilité ou certificat de conformité n’est annoncé.
