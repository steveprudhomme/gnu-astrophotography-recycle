# Apparier des catalogues, puis contrôler le modèle

[English version](en/APPARIER-CATALOGUES.md).

**But.** Choisir une référence avant les résultats, proposer des paires géométriques, puis contrôler un modèle conditionnel.
REG-03 utilise les centres déjà mesurés par REG-02, sans nouvelle lecture d’image.
Il accompagne `0.17.0-alpha.44`, équivalent de paquet `0.17.0a44`.
**État : paires conditionnelles livrées ; un modèle satisfait les six portes numériques, mais l’ensemble reste insuffisant.** COM-01 n’est pas exécuté.

Le [plan REG-03 du 1er janvier 2027](../ROADMAP.md#reg-03--référence-et-paires-mesurées-1er-janvier-2027) précède le code et l’essai réel.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Le parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité générale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables.

## 1. Comprendre les triangles et les paires

Imagine deux feuilles de points dont une a tourné et glissé.
Un triangle garde les longueurs de ses côtés pendant ce mouvement rigide.
Ces formes peuvent aider à proposer quels points correspondent, sans prouver leur identité physique.

Un **catalogue** est une liste de centres déjà mesurés dans une image.
Une **paire** associe deux centres supposés représenter la même étoile dans deux catalogues.
La **référence** est le catalogue choisi comme repère de comparaison.
Une **époque** indique la place d’une pose dans la liste fournie ; elle ne qualifie pas son heure UTC.
Un **recalage rigide** utilise une rotation et un déplacement, sans changement d’échelle.
Un **pixel natif** est une case de l’image d’origine, avant réduction ou agrandissement.

Les coordonnées viennent des mesures de chaque image ; elles ne sont pas fabriquées depuis un modèle.
Les identifiants REG-02 sont locaux ; une étiquette identique dans deux images ne prouve pas une étoile commune.
La méthode ne lit aucun nouveau FITS et ne compare pas les centres à un catalogue céleste externe.

![Schéma conceptuel : référence fixée avant résultats, votes géométriques, paires uniques, dix témoins puis modèle et contrôle conditionnels](images/apparier-catalogues.svg)

**Lire sans image.** La référence est choisie avant d’essayer les appariements.
Les triangles des centres mesurés votent pour des paires ; seuls les maxima réciproques uniques sont retenus.
Les égalités restent ambiguës et exclues des paires retenues.
Une nouvelle partition réserve dix témoins, puis l’apprentissage seul construit le modèle.
Les témoins contrôlent ce modèle, mais leurs positions ont déjà participé à l’attribution géométrique.
Le résultat reste conditionnel aux paires, sans vérité stellaire indépendante ou absence de biais démontrée.
Le dessin est fictif et conceptuel ; il ne représente ni capture d’écran ou observation réelle.

## 2. Lire le contrat avant l’essai

| Champ | Contrat REG-03 |
|---|---|
| Objectif | Proposer des correspondances géométriques explicites, puis contrôler un modèle |
| Livrable | Référence fixée, paires tentatives, ambiguïtés et modèle conditionnel ou arrêt expliqué |
| Critère de fin | Résultat reproductible, six portes conservées et limites documentées |
| Étapes | Choisir la référence, voter, conserver les paires uniques, réserver les témoins, ajuster et contrôler |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02 scellés, avec positions natives mesurées et identifiants uniques |

Le nouveau module `src/gar/catalogue_pairing.py` reste séparé des moteurs historiques.
Les seuils, détecteurs et catalogues existants ne sont pas modifiés.
La nouvelle partition de REG-03 n’efface pas la partition au quart enregistrée par REG-02.
Les anciens refus conservent leur portée ; la nouvelle référence ne les réécrit pas.

### Choisir la référence une seule fois

Un catalogue candidat doit permettre au moins `20` centres d’apprentissage et exactement `10` contrôles répartis.
La répartition exige au moins `6` cellules occupées sur la grille `3×3` et les `4` quadrants.
Parmi les candidats éligibles, le plus grand catalogue est retenu.
Une égalité d’effectif est départagée par l’ordre d’époque.
Ce choix ne regarde pas les succès d’appariement ou les résidus des modèles futurs.

Si aucune référence n’est éligible, le lot s’arrête.
Si la référence choisie conduit à un échec ultérieur, elle n’est pas remplacée pour obtenir un meilleur résultat.
Une condition d’éligibilité ne prouve ni de vraies correspondances ni un modèle contrôlé.

## 3. Voter avec les triangles, avant le modèle

Les fonctions historiques `triangles` sont réutilisées avec leurs paramètres conservés.
Au plus les `80` premiers centres de chaque catalogue sont examinés, dans l’ordre de flux déjà enregistré.
Un **sommet** est un point du triangle ; un **descripteur** résume ici ses longueurs de côtés.
Ces longueurs restent inchangées par une rotation ou un déplacement rigide.
Le descripteur range les trois longueurs dans une liste de nombres.

La distance entre les deux listes de longueurs doit rester au plus `2` pixels, avec la même orientation.
Ce nombre ne mesure pas la séparation entre les étoiles.
Cette tolérance compare les triangles ; elle n’est pas un résidu du futur recalage.
Les candidats sont triés par distance puis indices ; au plus `1000` triangles compatibles contribuent aux votes.
Ces plafonds limitent la recherche ; ils ne signifient pas que tout le catalogue a été apparié.
Chaque triangle compatible soutient ses associations de sommets.

### Garder seulement les maxima mutuels uniques

Un **vote** est un soutien apporté à une association proposée.
Pour un centre source, le meilleur centre de référence doit avoir un nombre de votes maximal unique.
Ce centre de référence doit aussi choisir uniquement ce même centre source.
« Mutuel » signifie ici que le choix est réciproque.
Une égalité dans l’un des deux sens reste une ambiguïté ; elle n’est pas tranchée après lecture des résidus.
Les indices source ambigus restent conservés dans le rapport.

Aucun modèle ajusté ne choisit ces paires.
Une ressemblance géométrique peut néanmoins produire une association incorrecte ou dépendante des choix de sélection.
La méthode conserve donc le terme « paire tentative », sans annoncer une identité confirmée.

## 4. Réserver dix témoins, puis ajuster

La partition REG-03 est construite sur les paires retenues, avant l’ajustement.
Elle réserve exactement `10` témoins lorsque les effectifs et la répartition le permettent.
Les autres paires servent à l’apprentissage, avec au moins `20` associations requises.
La règle parcourt les quadrants et privilégie les cellules pas encore visitées, selon l’ordre déterministe fixé.
Déterministe signifie que les mêmes entrées donnent le même choix.

La **grille** partage l’image en `3×3` cellules.
Les **quadrants** sont les quatre grandes zones : haut gauche, haut droit, bas gauche et bas droit.
La répartition des témoins doit encore satisfaire les portes spatiales ; dix points serrés ne contrôlent pas tout le champ.
Les groupes d’apprentissage et de contrôle restent disjoints pour le calcul du modèle.
Aucun témoin n’est retiré après son erreur et aucune variante n’est choisie grâce à son résultat.

Le groupe d’apprentissage seul fournit rotation et déplacement à `fit_controlled`, sans modifier sa recette.
Le **résidu** mesure ensuite l’écart entre deux positions associées après transformation.
La **médiane** partage les écarts triés en deux groupes égaux.
Le **P95** est une valeur que `95` % des écarts ne dépassent pas.
Tous les témoins restent dans les statistiques d’erreur, même si un écart dépasse le rayon d’association.

| Porte conservée | Limite |
|---|---|
| Associations d’apprentissage | Au moins `20` dans le rayon historique de `3` pixels |
| Associations de contrôle | Au moins `10` dans ce rayon |
| Médiane des résidus de contrôle | Au plus `0.75` pixel natif |
| P95 des résidus de contrôle | Au plus `1.5` pixel natif |
| Cellules de contrôle occupées | Au moins `6` sur la grille `3×3` |
| Quadrants de contrôle occupés | Les `4` |

Les limites de triangles et le rayon d’association ne remplacent pas les portes d’erreur.
Si une porte nécessaire échoue avant l’ajustement, aucun modèle n’est calculé pour cette époque.
La référence conserve une identité de repère ; elle n’est pas un contrôle mesuré contre elle-même.
Les métriques absentes restent inconnues, sans être remplacées par zéro.

| État d’époque | Lecture |
|---|---|
| `reference_identity_not_a_control` | Référence de repère, sans contrôle mesuré contre elle-même |
| `blocked_catalogue_count` | Effectif insuffisant avant appariement, sans modèle calculé |
| `blocked_paired_count_or_coverage` | Paires ou couverture insuffisantes avant ajustement |
| `accepted_conditional_on_pairs` | Six portes numériques satisfaites sous l’hypothèse des paires |
| `refused` | Modèle ajusté, mais contrôle refusé ; erreurs conservées |

### Comprendre la limite des témoins

Les positions des témoins ont participé à l’attribution géométrique des paires.
Elles ne participent pas à l’ajustement de la rotation et du déplacement.
Ces deux faits ne doivent pas être confondus.
Un **biais de sélection** est un effet du choix des données sur le bilan obtenu.
Cette procédure ne démontre ni vérité stellaire indépendante ni estimation sans biais de sélection.
L’acceptation reste conditionnelle aux paires fournies ; elle ne qualifie pas une précision absolue ou l’identité astronomique.

## 5. Refaire l’atelier entièrement fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
Le script fabrique des catalogues inventés, sans FITS, télescope ou catalogue externe.
Il reste un exemple, pas une sous-commande de `gar`.
Choisir une sortie neuve sous `local/` et conserver les anciens essais.

1. Fabriquer les catalogues fictifs et enregistrer les propositions.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_demo.py --output local/reg03-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et la sortie contient `predictions.json` puis `truth.json`.
`predictions.json` conserve le schéma `gar-catalogue-pairing-1`.
Les vrais identifiants fictifs ne sont pas donnés à l’apparieur ; les réponses sont conservées séparément après les propositions.
Le jeu réservé irrégulier permet une comparaison ultérieure, sans prétendre à une observation réelle.

2. Lire les propositions et leurs états.

```powershell
Get-Content -LiteralPath local/reg03-demo/predictions.json
```

**À vérifier.** Lire chaque époque ; un état global terminé ne transforme pas tous les modèles en succès.
Une sortie existante est refusée, sans suppression ou remplacement d’un ancien résultat.

| Champ | Lecture |
|---|---|
| `reference_epoch` | Référence choisie avant les appariements |
| `capacity` | Effectifs et répartition évalués avant le choix de référence |
| `epochs` | Paires, ambiguïtés, partition et état de chaque époque |
| `independent_identity_validation` | `false` : aucune vérité d’identité indépendante n’est établie |
| `controls_participate_in_assignment` | `true` : les témoins participent à l’attribution géométrique |
| `controls_participate_in_fit` | `false` : les témoins ne construisent pas le modèle ajusté |
| `COM01_gate_passed` | `false` : cette sortie ne lance ni ne qualifie une recherche de comète |

3. Comparer aux réponses seulement après conservation des propositions.

**À vérifier.** La comparaison fictive distingue bonnes paires, erreurs et ambiguïtés, sans corriger ensuite les propositions pour réussir.
Le bilan final ci-dessous conserve les résultats fictifs et la portée réelle conditionnelle.

## 6. Garder le réel exploratoire et privé

Le volet réel relit seulement les catalogues REG-02 déjà mesurés et scellés dans leurs JSON.
JSON est un format texte qui organise des données par champs.
Les empreintes avant et après lecture vérifient que le rapport reste intact.
Une empreinte identifie les octets d’un fichier pour en contrôler l’intégrité.
Les liens, sorties existantes et chemins hors périmètre sont refusés.
Aucun FITS, USB, nouveau détecteur ou catalogue externe n’est nécessaire pour cet essai.

La garde conserve `600` secondes, une mémoire de processus inférieure à `4` Gio et une RAM libre supérieure à `1` Gio.
Le disque conserve plus de `3` Gio libres.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Une ressource insuffisante ou inconnue reste un refus ; un reçu final manquant reste signalé.

Les catalogues réels ont déjà été vus : leur appariement reste exploratoire, sans qualification réservée indépendante.
Le rapport conserve les candidats ambigus, les refus, l’identité de référence et les métriques manquantes.
Les effectifs détaillés, coordonnées, paires et rapports réels restent privés ; seul le statut général sera publié après revue.
Aucun pixel n’est recalé pour fabriquer une nouvelle image dans cette mission.
Aucun trajet, mesure de comète, recherche COM-01 ou fouille générale n’est réalisé.
Les [limites REG-01](RECALAGE-CONTROLE.md) et la [partition REG-02](SELECTION-ETOILES-LOCALES.md) restent conservées.

## 7. Dépanner sans choisir le meilleur résultat

| Symptôme | Action et résultat à vérifier |
|---|---|
| Aucune référence éligible | Garder l’arrêt ; ne pas inventer une référence utilisable |
| Référence choisie puis échec | Conserver ce choix ; ne pas essayer une référence de secours après résultat |
| Maximum de votes ex æquo | Garder l’ambiguïté ; ne pas trancher grâce au futur modèle |
| Trop peu de paires ou couverture insuffisante | Garder le refus avant ajustement |
| Résidus de contrôle trop grands | Conserver le refus ; ne pas retirer les témoins défavorables |
| Identité de référence | La lire comme repère, sans contrôle indépendant contre elle-même |
| Modèle accepté conditionnellement | Conserver la limite des paires et le biais de sélection possible |
| Sortie déjà présente | Choisir un dossier neuf pour un autre exercice autorisé |
| Une métrique manque | Garder « inconnu » ; ne pas écrire zéro |

Les illustrations publiques sont fictives, avec descriptions textuelles ; aucune vue réelle nouvelle n’est publiée.
Les [règles de la feuille de route](REVISION-ROADMAP.md) distinguent livraison, essai et qualification scientifique.

## 8. Bilan du 1er janvier 2027

**Paires conditionnelles livrées ; ensemble encore insuffisant.** Les `72` tests ciblés passent.
Les sources publiées au commit `279c30c` restent figées pendant les calculs.
Les cas vérifiés couvrent notamment distracteurs, champs sans rapport, égalités de votes, absence de référence de secours et entrées invalides.
Un distracteur est un point supplémentaire qui ne correspond pas à la source attendue.

### Exemple entièrement fictif

Les propositions sont conservées dans `predictions.json` avant les réponses séparées de `truth.json`.
La comparaison retrouve `59` paires exactes sur `60` correspondances fictives attendues.
Le manque est conservé ; aucune retouche n’ajoute la paire absente pour améliorer le résultat.
Une comparaison non référentielle satisfait les six portes et porte le statut `accepted_conditional_on_pairs`.
L’identité de référence reste distincte de ce modèle contrôlé.

Ces résultats vérifient cet exemple inventé ; ils ne confirment aucune identité stellaire sur des observations réelles.
Les témoins ont participé à l’attribution géométrique, mais pas à l’ajustement du modèle.
Le contrôle reste conditionnel aux paires ; l’absence de biais de sélection n’est pas démontrée.

### Bilan réel général

La référence est choisie par la règle fixée, sans recherche d’une référence donnant le meilleur résultat.
Un modèle conditionnel entre poses satisfait les six portes numériques historiques conservées.
L’ensemble reste insuffisant ; d’autres comparaisons restent refusées pour effectifs ou paires insuffisants.
Aucune métrique manquante ou identité de référence n’est présentée comme un contrôle réussi.

Les identités physiques ne sont pas vérifiées indépendamment et les témoins participent à l’attribution, sans participer à l’ajustement.
L’acceptation numérique ne qualifie ni précision absolue, horloge, estimation sans biais ou récupération naturelle.
L’essai utilise seulement les JSON, sous garde, avec entrées et moteurs historiques préservés.
Les effectifs précis, époques, coordonnées, matrices, paires et rapports réels restent privés.
Aucun FITS, USB ou réseau d’analyse n’est utilisé.

COM-01 n’est pas exécuté et aucun trajet ou mouvement de comète n’est mesuré.
Le contrat REG-03 livre ses paires et contrôles conditionnels, avec refus et limites conservés.
Une étape scientifique distincte reste nécessaire avant toute récupération naturelle qualifiée.
