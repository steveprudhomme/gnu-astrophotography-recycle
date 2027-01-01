# Mesurer des centres avec un fond de ciel local

[English version](en/SELECTION-ETOILES-LOCALES.md).

**But.** Mesurer des centres séparément dans chaque image, puis réserver des témoins avant tout modèle.
Le profil REG-02 utilise un fond et un bruit locaux, avec une comparaison historique conservée.
Il accompagne `0.17.0-alpha.43`, équivalent de paquet `0.17.0a43`.
**État : catalogues mesurés livrés ; référence insuffisante et recalage non qualifié.** Aucun appariement ou mouvement de comète n’est annoncé.

Le [plan REG-02 du 1er janvier 2027](../ROADMAP.md#reg-02--sélection-stellaire-locale-distincte-1er-janvier-2027) précède le code et les pixels réels.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Ce tutoriel vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité générale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) guident les deux langues.

## 1. Comprendre la nouvelle étape

Imagine une feuille dont un côté est plus éclairé que l’autre.
Un petit point se distingue différemment selon la lumière autour de lui.
Nous estimons donc le fond près de chaque région, avant de chercher les points.
Cela ne transforme pas automatiquement un point trouvé en étoile reconnue.

| Mot | Sens dans ce parcours |
|---|---|
| Pose | Image prise pendant une exposition |
| Pixel natif | Case de l’image d’origine, avant réduction ou agrandissement |
| Fond | Valeur estimée autour des sources lumineuses |
| Bruit | Variations utilisées pour mesurer le contraste d’un signal |
| Masque | Liste des cases exclues du calcul |
| Centre détecté | Position estimée pour une forme lumineuse ; son identité reste à établir |
| Catalogue | Liste des centres mesurés dans une image |
| Témoin | Centre réservé pour un futur contrôle, sans construire le futur modèle |

Une **paire** relie deux positions supposées représenter la même étoile dans deux images.
Cette étape produit des catalogues, pas de telles paires.
Un même indice peut désigner des étoiles différentes d’une image à l’autre.
Les positions ne sont pas fabriquées en transformant celles d’un ancien modèle.

![Schéma conceptuel du profil distinct : pixels masqués, fond et bruit locaux, détection au facteur conservé, centres natifs et témoins réservés](images/selection-etoiles-locales.svg)

**Lire sans image.** Chaque image est traitée séparément.
Les blocs de pixels sont réduits ; les cases invalides ou saturées sont exclues.
Le fond local est soustrait, puis le signal est divisé par le bruit local avant la détection.
Les centres reviennent en coordonnées natives ; un quart réparti est réservé avant tout modèle.
Les effectifs et la répartition donnent seulement une porte nécessaire pour la suite.
Le dessin est fictif et conceptuel ; il ne représente ni photo Seestar ou résultat réel.

## 2. Lire le contrat et ses limites

| Champ | Contrat REG-02 |
|---|---|
| Objectif | Mesurer des centres admissibles lorsque le fond varie |
| Livrable | Catalogues, comparaison historique, partition spatiale et bilan reproductible |
| Critère de fin | Positions reproductibles et porte d’effectif/répartition explicite, ou refus documenté |
| Étapes | Masquer, réduire, estimer fond et bruit, détecter, convertir les centres, réserver les témoins |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Copies sélectionnées et vérifiées ; paramètres fixés avant les pixels réels |

Le nouveau module `src/gar/local_star_selection.py` reste séparé du détecteur historique.
L’ancien profil est exécuté comme comparaison, sans modification ou réglage après résultat.
Le facteur de seuil `5` reste conservé.
La statistique du bruit change : ce même facteur ne garantit pas une sensibilité identique.
Une hausse du nombre de centres ne prouve ni de meilleures identités ni des paires utilisables.

Cette étape ne réalise aucun appariement automatique, recalage, trajet ou recherche de comète.
Elle ne qualifie ni l’heure UTC, l’astrométrie ou la photométrie.
L’astrométrie mesure les positions dans le ciel ; la photométrie mesure la luminosité.
Les catalogues et coordonnées réels restent privés.

## 3. Suivre la recette fixée

### Réduire et masquer

La moyenne de chaque bloc natif `2×2` donne une case réduite.
Un bloc est entièrement masqué dès qu’un de ses pixels est non fini ou atteint `65000`.
Le plan doit être `2D`, avec des côtés pairs d’au moins `128` pixels et au plus `20000000` pixels au total.
Une valeur non finie est infinie ou indéfinie ; elle ne devient pas un pixel valable grâce à une correction inventée.
Une case masquée ne compte pas comme une mesure nulle.

### Estimer le fond et le bruit locaux

`Background2D` estime un fond sur des mailles de `64×64` cases réduites.
Une maille est une région de calcul ; elle ne représente pas une nouvelle photo.
L’estimateur médian utilise le milieu des valeurs triées.
Un filtre médian `3×3` lisse les valeurs voisines de cette estimation.
Le sigma-clipping exclut les valeurs extrêmes de l’estimation : facteur `3`, avec au plus `5` passes.
Les mailles ayant plus de `10` % de cases masquées sont exclues selon la recette.
Une estimation non finie ou un bruit non positif reste masqué.
Ces opérations ne réécrivent pas le FITS d’origine.

La normalisation compare le signal au bruit autour de lui.
Cette formule explique le calcul ; elle n’est pas une commande du logiciel.

```text
signal_normalise = (image_reduite - fond_local) / bruit_local
```

Le détecteur DAO utilise ensuite le seuil `5` sur cette image normalisée.
DAO désigne ici le détecteur de sources ponctuelles utilisé par le projet.
Le contraste local ainsi mesuré ne constitue pas une luminosité physique calibrée.

### Garder les autres paramètres

| Paramètre | Valeur conservée |
|---|---|
| Réduction | Moyenne de blocs `2×2` |
| Saturation native | `65000` |
| FWHM initiale DAO | `2` cases réduites |
| Séparation de détection | `4` cases réduites |
| Marge | `10` pixels natifs |
| Isolement | `8` pixels natifs |
| Filtres de forme DAO | Mêmes valeurs par défaut |

La **FWHM** décrit la largeur d’une forme à la moitié de sa hauteur.
La conversion du centre réduit vers le centre natif suit `2×centre + 0.5` pour chaque axe.
Les unités et la réduction restent explicites ; un centre réduit n’est pas directement une coordonnée native.

## 4. Réserver les témoins avant le modèle

Les centres sont triés par flux normalisé, puis parcourus selon une règle déterministe de répartition spatiale.
Déterministe signifie que les mêmes entrées donnent le même choix.
Le flux normalisé sert au classement ; il ne constitue pas une magnitude calibrée.
Une magnitude est une manière d’exprimer la luminosité sur une échelle définie.

Pour un catalogue non vide, la règle réserve un quart des centres, arrondi vers le bas, avec au moins `1` centre.
Arrondir vers le bas garde seulement la partie entière ; un catalogue vide garde `0` témoin.
La réserve est fixée avant tout ajustement.
Elle parcourt les cellules d’une grille `3×3` et les quatre quadrants selon l’ordre fixé.
Les autres centres forment le groupe d’apprentissage potentiel.
Les identifiants et les rôles sont locaux à chaque image.
La sélection de deux catalogues ne prouve aucune correspondance entre leurs centres.

| Porte nécessaire | Limite conservée |
|---|---|
| Centres d’apprentissage | Au moins `20` |
| Centres de contrôle | Au moins `10` |
| Cases de contrôle occupées | Au moins `6` sur la grille `3×3` |
| Quadrants de contrôle occupés | Les `4` |

La borne totale `20 + 10 = 30` reste nécessaire.
La partition fixe au quart doit aussi atteindre ses propres effectifs d’apprentissage et de contrôle.
Disposer de `30` centres ne garantit donc pas `10` témoins réservés.
Même si ces portes passent, il reste à établir les paires et à contrôler un futur modèle.
Les six critères du [recalage contrôlé](RECALAGE-CONTROLE.md) restent inchangés.
Aucun témoin n’est choisi après les erreurs d’un modèle ou retiré pour améliorer ses résultats.

## 5. Refaire la démonstration fictive

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
Les données de cette démonstration sont inventées ; elles ne proviennent pas des photos personnelles.
Le script reste un exemple, pas une sous-commande de `gar`.
Choisir une destination neuve sous `local/` et conserver les anciens dossiers.

1. Fabriquer et mesurer l’exemple fictif.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/local_star_selection_demo.py --output local/reg02-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et la sortie contient `report.json`.
Le rapport conserve les catalogues, leurs effectifs et leur partition.
Il permet de comparer le profil historique et la nouvelle méthode locale, sans garantir une hausse du nombre de centres.
Le rapport global indique `input_kind: synthetic`.
Le résultat `local` suit le schéma `gar-local-star-selection-1` ; `historical_selected` conserve la comparaison historique.
`historical_selected: null` signifie comparaison indisponible, pas zéro centre.
Les réponses `injected_truth_native` sont inventées ; elles ne sont pas données au sélecteur pendant la détection.

2. Lire le rapport de démonstration.

```powershell
Get-Content -LiteralPath local/reg02-demo/report.json
```

**À vérifier.** Distinguer centres mesurés, rôles réservés et porte nécessaire.
Une éligibilité ne signifie pas que des paires physiques sont prouvées ou qu’un recalage est déjà réussi.
Les résultats fictifs ne qualifient pas les copies réelles.

| Champ du résultat `local` | Sens |
|---|---|
| `detected` | Centres signalés avant les filtres de finitude, marge et isolement |
| `selected` | Centres conservés après ces filtres |
| `catalogue` | Identifiants locaux, positions natives et flux normalisés |
| `partition` | Indices d’apprentissage, indices de contrôle, couverture et portes |
| `partition.eligible_for_pairing` | Porte nécessaire d’effectif et de répartition |
| `partition.pair_identity_verified` | `false` : aucune identité commune entre images n’est vérifiée |
| `partition.registration_qualified` | `false` : aucun recalage n’est qualifié |


3. Conserver la sortie obtenue.

**À vérifier.** Une destination existante est refusée ; aucune sortie précédente n’est écrasée.
Utiliser un autre nom seulement pour un nouvel exercice autorisé, sans régler la méthode selon le meilleur résultat.

## 6. Comprendre le volet des copies locales

Seules les huit copies S36 déjà sélectionnées peuvent alimenter le volet réel.
Le manifeste conserve les chemins autorisés et les empreintes avant les pixels.
Une empreinte identifie les octets d’un fichier ; elle sert à vérifier son intégrité.
Les empreintes sont recontrôlées après traitement, sans modification des copies.
Aucun USB, autre FITS, parcours d’archives ou catalogue externe n’est utilisé.
Le nom de cible et la région de la comète ne sont pas fournis au détecteur.

Le chargement garde au plus un plan natif à la fois.
Le moniteur conserve le budget : `600` secondes, processus inférieur à `4` Gio et RAM libre supérieure à `1` Gio.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Le disque garde plus de `3` Gio libres, avec une provision de `512` Mio.
Une ressource insuffisante ou inconnue reste un refus ; la réserve n’est pas abaissée pour terminer.
Les sorties restent neuves sous `local/` ; les liens redirigeant vers d’autres emplacements sont refusés.
Si un traitement est interrompu, conserver le résultat partiel et toute preuve finale manquante.

Les catalogues privés sont mesurés indépendamment dans chaque image.
Cela ne démontre pas que leurs identifiants désignent les mêmes étoiles d’une pose à l’autre.
Aucune position n’est obtenue en transformant celle d’un modèle pour fabriquer sa propre vérité.
COM-01 et le traitement de toute l’archive ne sont pas exécutés par ce lot.

## 7. Dépanner sans changer la méthode

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Choisir une destination neuve ; conserver l’ancienne |
| Copie modifiée ou empreinte différente | Garder le refus ; ne pas remplacer l’empreinte attendue |
| Fond ou bruit invalide | Garder le masque ; ne pas inventer une estimation favorable |
| Maille trop masquée | Conserver son exclusion et le motif |
| Peu de témoins ou couverture insuffisante | Garder la porte refusée, même avec un catalogue plus grand |
| Plus de centres détectés | Vérifier la qualité et la portée ; ne pas conclure à une sensibilité identique |
| Identifiants similaires dans deux images | Garder les catalogues distincts ; ne pas inventer leur association |
| Ressource insuffisante | Garder l’arrêt et ses preuves ; ne pas abaisser la réserve |

Le [suivi du projet](../ROADMAP.md) sépare la livraison d’un composant et la qualification scientifique.
Le [bilan REG-01](RECALAGE-CONTROLE.md) conserve sa borne historique, sans la transformer en réussite réelle.
Les illustrations publiques sont fictives ; nouveaux détails et médias réels restent privés.

## 8. Bilan du 1er janvier 2027

**Catalogues mesurés livrés ; recalage non qualifié.** Les `72` tests ciblés passent.
Les moteurs historiques et les paramètres de la méthode restent inchangés pendant l’essai.
Le facteur `5` est conservé ; la statistique locale différente ne garantit pas une sensibilité identique au profil historique.

### Exemple entièrement fictif

`report.json` indique `input_kind: synthetic`.
La démonstration forte conserve `64` centres mesurés sur le fond inventé.
Sa partition contient `48` centres d’apprentissage et `16` témoins, avec `9` cellules et `4` quadrants occupés.
La porte nécessaire passe ; `pair_identity_verified` et `registration_qualified` restent `false`.
Aucune paire entre images ou transformation n’est déduite de cette éligibilité.

Dans ce cas, `historical_selected` vaut `null` parce que le profil global ne fournit pas de sélection admise.
Cette valeur conserve un refus ; elle ne signifie jamais zéro centre effectivement mesuré.
Un test négatif distinct avec des sources fictives plus faibles conserve sa porte insuffisante.
Les paramètres de la méthode réelle ne sont pas réglés pour transformer ce cas faible en réussite.
Ces résultats décrivent des données inventées, sans qualification de sensibilité ou identité sur le ciel réel.

### Bilan réel général

Les catalogues des copies autorisées sont mesurés et livrés en privé.
Le profil local retient davantage de centres dans chaque pose examinée ; la référence demeure insuffisante.
L’ensemble ne satisfait donc pas encore la porte nécessaire prévue pour la suite.
Une hausse des effectifs ne garantit ni de vraies associations ni les contrôles d’un modèle.

L’essai autorisé termine sous garde, avec intégrité des copies conservée.
Une erreur initiale de chemin du lanceur est conservée ; sa correction ne change aucun paramètre de la méthode.
Les effectifs précis, coordonnées, chemins, catalogues et nouvelles preuves réelles restent privés.
Aucun appariement, nouveau modèle de recalage, trajet ou récupération de comète n’est réalisé.
COM-01 n’est pas exécuté ; aucun contrôle positif naturel ou nouvelle découverte n’est annoncé.

Le contrat REG-02 livre la mesure et sa porte explicite, avec l’insuffisance conservée.
Une étape distincte devra établir assez de paires réellement vérifiées et contrôler leur modèle avant une recherche de comète qualifiée.
Cette étape future n’est pas exécutée par ce guide.
