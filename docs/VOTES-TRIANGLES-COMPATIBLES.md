# Comprendre les votes et comparer les triangles compatibles

[English version](en/VOTES-TRIANGLES-COMPATIBLES.md).

**But.** Retrouver les décisions des votes REG-03, puis comparer une variante distincte sans forcer de correspondance.
REG-04 relit des catalogues et matrices déjà conservés ; aucun nouveau centre n’est mesuré.
Il accompagne `0.17.0-alpha.45`, équivalent de paquet `0.17.0a45`.
**État : audit exact livré ; variante sans gain, modèle conditionnel et refus conservés.** Le budget de candidats est atteint ; COM-01 n’est pas exécuté.

Le [plan REG-04 du 1er janvier 2027](../ROADMAP.md#reg-04--votes-manquants-et-triangles-compatibles-1er-janvier-2027) précède le code et l’essai.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Ce parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité globale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables.

## 1. Comprendre ce qui change

Imagine une liste de propositions avec des points de soutien, appelés votes.
Une proposition peut manquer parce qu’elle n’a aucun soutien, parce que plusieurs choix sont égaux ou parce qu’ils ne sont pas réciproques.
Nous expliquons d’abord ces décisions, sans changer l’ancien résultat.
Nous comparons ensuite une nouvelle façon de réunir les votes, dans un rapport séparé.

Un **catalogue** liste les centres mesurés dans une image.
Une **paire** relie deux centres supposés représenter la même étoile dans deux images.
Un **vote** soutient une telle association proposée.
Une **matrice de votes** est un tableau : une ligne par centre source et une colonne par centre de référence.
Un **maximum** est le plus grand nombre examiné ; « unique » signifie qu’il n’est pas partagé par plusieurs choix.
Un choix **mutuel** est réciproque : chacun des deux centres choisit uniquement l’autre.

![Schéma fictif : lire une matrice de votes, distinguer cinq décisions et comparer une variante conservant le plafond global](images/votes-triangles-compatibles.svg)

**Lire sans image.** La matrice inventée montre zéro soutien, égalité de ligne, égalité de colonne, non-réciprocité et paires retenues.
Les nombres sont des votes fictifs, pas un décompte d’étoiles observées.
L’audit conserve la règle des maxima mutuels uniques.
La variante examine tous les voisins compatibles comme candidats, puis garde au plus mille correspondances de triangles par comparaison.
Les mêmes catalogues, référence et portes sont conservés ; gains et régressions restent visibles.
Le dessin ne représente ni capture d’écran ou résultat réel.

## 2. Lire le contrat

| Champ | Contrat REG-04 |
|---|---|
| Objectif | Expliquer les paires manquantes et comparer une nouvelle règle de collecte des votes |
| Livrable | Audit exact, variante distincte, résultats complets et modèle conditionnel ou refus expliqué |
| Critère de fin | Décisions REG-03 reproduites, témoin fictif vérifié et tous les résultats conservés |
| Étapes | Auditer les matrices, tester le fictif, comparer les variantes, conserver chaque bilan |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02 et résultats REG-03 scellés, sans nouvelle lecture de pixels |

Une amélioration n’est pas exigée pour terminer l’essai.
Un gain, une régression et une indisponibilité sont tous des résultats à conserver.
Le nouveau module `src/gar/catalogue_pairing_all.py` ne remplace pas les anciens moteurs ou leurs rapports.
Aucun seuil, centre mesuré, choix de référence ou résultat historique n’est réécrit.

## 3. Auditer la matrice sauvegardée

L’audit recalcule seulement les maxima depuis les votes enregistrés.
Il doit retrouver exactement les paires et ambiguïtés REG-03, sans nouvel ajustement de l’ancien modèle.
Une différence bloque la comparaison et reste explicite ; elle ne devient pas une nouvelle interprétation favorable.

| Classe | Lecture simple |
|---|---|
| Aucun vote (`no_vote`) | Aucun soutien positif dans la ligne conservée |
| Égalité de ligne (`row_tie`) | Plusieurs colonnes partagent le maximum de cette ligne |
| Égalité de colonne (`column_tie`) | Plusieurs lignes partagent le maximum de la colonne candidate |
| Non-réciprocité (`non_mutual`) | Le centre choisi préfère uniquement un autre centre source |
| Paire retenue (`retained_pair`) | Les maxima sont positifs, uniques et réciproques |

Une matrice absente ne devient pas une ligne de zéros.
Une ligne de zéros parle seulement des votes retenus, pas de tous les triangles possibles.
La référence, un catalogue trop petit et un centre hors du plafond de `80` restent distingués.
Un centre non examiné n’est pas un centre examiné sans vote.
L’absence de soutien géométrique ne prouve pas une absence d’étoile dans le ciel.

### Lire un exemple entièrement fictif

Les lettres `A` à `D` désignent des centres de référence inventés.

| Source | A | B | C | D | Lecture |
|---|---:|---:|---:|---:|---|
| S0 | 0 | 0 | 0 | 0 | Aucun vote |
| S1 | 5 | 5 | 0 | 0 | Égalité de ligne (`row_tie`) |
| S2 | 8 | 0 | 0 | 0 | Égalité de colonne avec S3 |
| S3 | 8 | 0 | 0 | 0 | Égalité de colonne avec S2 |
| S4 | 0 | 6 | 0 | 0 | B préfère S5 : choix non réciproque |
| S5 | 0 | 9 | 0 | 0 | Paire avec B |
| S6 | 0 | 0 | 7 | 0 | Paire avec C |

Le plus grand nombre d’une ligne ne suffit donc pas.
Pour S4, le choix B paraît meilleur dans sa ligne, mais B préfère S5.
Pour S2 et S3, le maximum partagé interdit de choisir arbitrairement l’un des deux.
Ce tableau explique la règle ; il ne constitue pas une observation ou une vérité d’identité physique.

## 4. Comparer deux collectes de triangles

Un **sommet** est un point du triangle.
Le **descripteur** range les trois longueurs de côtés dans une liste de nombres.
Une rotation ou un déplacement rigide conserve ces longueurs.
La tolérance compare les deux listes de longueurs, pas la séparation entre étoiles ou les résidus d’un modèle.

| Élément | REG-03 conservé | Variante REG-04 |
|---|---|---|
| Voisins examinés | Un seul plus proche triangle de référence par triangle source | Tous les voisins compatibles comme candidats |
| Écart des trois longueurs | Au plus `2` pixels | Même limite |
| Orientation | Correspondante | Même condition |
| Centres considérés | Au plus les `80` premiers, ordre de flux conservé | Même plafond et même ordre |
| Correspondances de triangles retenues | Au plus `1000` au total par comparaison | Même plafond total |
| Choix des paires | Maxima mutuels uniques, égalités refusées | Règle inchangée |

« Tous compatibles » décrit les candidats examinés, pas un nombre illimité de votes conservés.
La variante trie par écart, puis par indices source et référence.
Elle garde les `1000` meilleurs candidats au total pour la comparaison, jamais `1000` par triangle source.
Un **tas** est ici une structure qui conserve cette sélection limitée pendant le calcul.
Lorsqu’un meilleur candidat arrive, le moins bon candidat retenu peut être remplacé selon la règle fixée.
Le programme ne construit pas la liste cartésienne complète de toutes les combinaisons.

Le tas borne cette sélection, pas toutes les allocations du programme.
La durée du calcul reste surveillée séparément.
Plus de voisins candidats ne garantit ni plus de paires correctes ni un meilleur modèle.
La référence REG-03 reste fixée ; aucun repli ne choisit celle qui donne le meilleur résultat.
Chaque profil garde son rapport complet ; aucun panachage ne fabrique après coup un lot présenté comme meilleur.

## 5. Conserver les témoins et les portes

Les paires peuvent différer entre profils ; leurs partitions et modèles sont donc sauvegardés séparément.
Les anciennes partitions REG-03 restent intactes.
La même règle réserve exactement `10` témoins spatiaux avant un seul ajustement.
Les autres paires servent à l’apprentissage, avec au moins `20` associations nécessaires.
Aucun témoin n’est retiré après examen de son résidu et aucune variante ne choisit ses témoins grâce aux erreurs.

Un **résidu** est l’écart entre deux positions associées après transformation.
La **médiane** partage les écarts triés en deux groupes égaux.
Le **P95** est une valeur que `95` % des écarts ne dépassent pas.

| Porte numérique conservée | Limite |
|---|---|
| Associations d’apprentissage | Au moins `20` dans le rayon historique de `3` pixels |
| Associations de contrôle | Au moins `10` dans ce rayon |
| Médiane des résidus de contrôle | Au plus `0.75` pixel natif |
| P95 des résidus de contrôle | Au plus `1.5` pixel natif |
| Cellules de contrôle occupées | Au moins `6` dans la grille `3×3` |
| Quadrants de contrôle occupés | Les `4` |

Le pixel natif est une case de l’image d’origine ; aucun nouveau pixel n’est lu dans ce lot.
L’apprentissage seul ajuste rotation et déplacement ; tous les témoins restent dans les statistiques d’erreur.
Les positions des témoins ont toutefois participé à l’attribution géométrique des paires.
Le contrôle reste conditionnel aux paires, sans vérité d’identité indépendante ou absence de biais démontrée.
Un **biais de sélection** est un effet du choix des données sur le bilan obtenu.
Une identité de référence ou une métrique manquante ne devient pas un contrôle réussi.
Les [limites de REG-03](APPARIER-CATALOGUES.md) restent applicables.

## 6. Refaire l’atelier fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
Le script fabrique une nouvelle géométrie fictive irrégulière, avec des points supplémentaires sans correspondance attendue.
Ces points supplémentaires sont appelés distracteurs.
Les vraies identités fictives ne sont pas fournies à l’apparieur.
Le script reste un exemple, pas une sous-commande de `gar`.
Choisir une destination neuve sous `local/` et conserver les anciens essais.

1. Fabriquer les catalogues fictifs et enregistrer les propositions.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_all_demo.py --output local/reg04-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et la sortie contient `baseline.json`, `predictions.json`, puis `truth.json`.
Le fichier de propositions suit le schéma `gar-catalogue-pairing-all-1`.
Le cas REG-03 fictif est fabriqué pour la comparaison ; il ne rejoue pas les données réelles.
Une destination existante est refusée ; aucun ancien résultat n’est écrasé.

2. Lire le rapport d’audit et de comparaison.

```powershell
Get-Content -LiteralPath local/reg04-demo/predictions.json
```

**À vérifier.** Distinguer audit des anciennes décisions, nouveau profil et comparaison aux réponses.
Les réponses sont comparées après conservation des propositions, sans modifier ensuite les paires pour réussir.
Le bilan final conserve les résultats des deux profils, y compris une absence de gain.

| Champ ou état | Lecture |
|---|---|
| `reference_epoch` | Référence REG-03 conservée, sans repli |
| `baseline_audit` | Décisions reproduites depuis les anciennes matrices |
| `matrix_not_saved` | Matrice non enregistrée ; lire `original_status`, sans inventer des zéros |
| `vote_decisions_reproduced` | Paires et ambiguïtés sauvegardées retrouvées exactement |
| `assignment.compatible_edges_seen` | Correspondances de triangles compatibles examinées |
| `assignment.triangles_used` | Correspondances retenues pour les votes, au plus `1000` |
| `assignment.cap_hit` | Plus de candidats compatibles vus que le plafond conservé |
| `comparison` | Anciens et nouveaux états, nombres de paires et possibilités d’utiliser le modèle |
| `COM01_gate_passed` | `false` : aucune recherche de comète qualifiée par ce rapport |

`triangles_used` compte des correspondances de triangles, pas des étoiles.
Un état global terminé ne transforme pas tous les modèles en succès.


## 7. Garder le réel borné et exploratoire

Le volet réel lit seulement les deux rapports JSON scellés de REG-02 et REG-03.
JSON est un format texte qui organise les données par champs.
Chaque entrée est limitée à `4` Mio ; les empreintes avant et après lecture vérifient leur intégrité.
Une empreinte identifie les octets d’un fichier.
Aucun FITS, USB, nouveau catalogue externe, nouveau centre ou réseau d’analyse n’est utilisé.
Les chemins privés, matrices, coordonnées et effectifs détaillés restent hors de GitHub.

Les sorties restent neuves sous `local/` ; les liens sont refusés.
La garde conserve `600` secondes, un processus inférieur à `4` Gio, plus de `1` Gio de RAM libre et `3` Gio de disque libre.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Une ressource insuffisante ou inconnue reste un refus ; un reçu final manquant reste explicitement manquant.

Les données réelles ont déjà été vues ; cet essai reste exploratoire, sans validation réservée indépendante.
Tous les gains, refus et régressions sont conservés, sans choisir une référence ou un résultat après coup.
Aucun recalage de pixels, trajet, mesure de comète ou traitement COM-01 n’est exécuté.
Une réussite numérique éventuelle ne devient pas une qualification d’identité, d’horloge ou d’astrométrie absolue.

## 8. Dépanner sans forcer les paires

| Symptôme | Action et résultat à vérifier |
|---|---|
| Matrice absente | Conserver l’absence ; ne pas écrire des votes nuls |
| Audit différent du résultat REG-03 | Garder l’incohérence ; ne pas remplacer l’ancienne décision |
| Centre au-delà du plafond | Le garder comme non examiné, pas sans vote |
| Égalité au maximum | Garder l’ambiguïté ; ne pas choisir arbitrairement |
| Moins de paires ou modèle refusé | Conserver la régression et ses limites |
| Plus de paires | Vérifier erreurs et portée ; ne pas annoncer une meilleure identité |
| Ressource insuffisante | Garder l’arrêt ; ne pas abaisser la réserve |
| Sortie existante | Choisir un dossier neuf pour un autre exercice autorisé |

Les illustrations publiques sont fictives, accompagnées de descriptions textuelles.
Le [suivi du projet](../ROADMAP.md) conserve la priorité scientifique et les conditions des étapes suivantes.

## 9. Bilan du 1er janvier 2027

**Audit exact livré ; variante sans gain, budget de candidats atteint.** Les `99` tests ciblés passent.
Les sources publiées au commit `1d9615b` restent figées pendant les calculs.
Les tests couvrent notamment second voisin compatible, orientation, plafond déterministe, audit incohérent refusé et régression conservée sans repli.

### Nouvelle démonstration entièrement fictive

Le jeu comporte `58` correspondances fictives attendues et `5` distracteurs par catalogue.
Les deux méthodes conservent chacune `58` paires exactes et une acceptation conditionnelle.
La comparaison porte sur le même nouveau jeu pour les deux profils.
Aucun gain fictif n’est annoncé.
Les propositions sont enregistrées avant les réponses séparées ; aucune paire n’est corrigée après comparaison pour améliorer le résultat.

Cette réussite décrit l’exercice inventé, sans vérité stellaire indépendante sur les observations réelles.
Les témoins participent à l’attribution géométrique, pas à l’ajustement du modèle.
La portée reste conditionnelle aux paires ; l’absence de biais de sélection n’est pas démontrée.

### Bilan réel général

L’audit retrouve exactement les décisions de votes REG-03 sauvegardées.
La variante ne produit aucun gain ou régression de paires et de statut.
Les mêmes paires, partitions, modèle conditionnel antérieur et refus restent conservés.
Des matrices de votes différentes peuvent conserver les mêmes maxima mutuels et donc les mêmes paires.

Le budget de candidats est atteint ; des triangles compatibles supplémentaires ne participent pas aux votes retenus.
Un centre catalogué sans vote retenu n’est pas une étoile absente.
Géométrie, filtres et budget sont des explications possibles, pas des causes démontrées ici.
Le résultat ne permet pas d’attribuer automatiquement le manque à une seule de ces hypothèses.

L’essai termine sous garde, sur les JSON seulement, avec entrées intactes.
Les effectifs précis, époques, coordonnées, matrices, paires et nouveaux rapports réels restent privés.
Aucun FITS, USB, réseau d’analyse, nouveau centre ou traitement COM-01 n’est utilisé.
Aucune nouvelle récupération naturelle, identité physique indépendante ou précision absolue n’est annoncée.

### Suite proposée, non exécutée

`REG-05` est proposé pour tracer le budget avant toute décision de changement de répartition.
Aucune nouvelle répartition, méthode supplémentaire ou augmentation de plafond n’est exécutée dans ce lot.
Le [suivi courant](../ROADMAP.md) conserve les futurs contrats et leurs critères.
