# Tracer le soutien avant et après le plafond

[English version](en/TRACER-BUDGET-TRIANGLES.md).

**But.** Distinguer le manque de compatibilité et le soutien perdu au plafond, sans nouvelle paire ou nouveau modèle.
REG-05 relit les catalogues et résultats conservés ; il doit reproduire exactement les votes REG-04 avant toute conclusion.
Il accompagne `0.17.0-alpha.46`, équivalent de paquet `0.17.0a46`.
**État : trace exacte livrée, sans nouvelle paire ou modèle.**
Le plafond joue un rôle pour certains centres, sans expliquer tous les manques ; COM-01 reste non exécuté.

Le [plan REG-05 du 1er janvier 2027](../ROADMAP.md#reg-05--tracer-le-soutien-avant-et-après-plafond-1er-janvier-2027) précède le code et l’essai réel.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Le parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité générale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables.

## 1. Comprendre le soutien retenu

Imagine des propositions rangées avant de choisir celles qui tiennent dans une boîte limitée.
Une proposition peut être compatible, mais ne pas être conservée lorsque la boîte est pleine.
Nous suivons donc les nombres avant et après cette sélection, sans changer la taille de la boîte.

Un **catalogue** liste les centres déjà mesurés dans une image.
Une **correspondance de triangles** associe deux triangles compatibles, un dans chaque catalogue.
Un **soutien** indique qu’une telle correspondance implique un centre.
Un même centre peut recevoir plusieurs soutiens ; ces nombres ne comptent pas des étoiles distinctes.
Le **plafond** limite les correspondances de triangles conservées pour les votes.
La **trace** décrit le calcul déjà défini, sans proposer de nouvelles paires.

![Schéma entièrement fictif : suivre triangles, compatibilité, soutien avant et après plafond, puis vérifier exactement les votes conservés](images/tracer-budget-triangles.svg)

**Lire sans image.** Les centres source et référence sont suivis séparément.
Les compteurs distinguent triangles bruts, triangles valides, compatibilité des longueurs et orientation.
Le soutien compatible est compté avant le plafond ; les votes retenus donnent le soutien après plafond.
Une perte peut être complète ou partielle.
La matrice finale doit reproduire exactement REG-04 ; une différence arrête le diagnostic.
Le dessin et ses nombres sont inventés ; ils ne représentent ni observation réelle ou capture d’écran.

## 2. Lire le contrat avant la trace

| Champ | Contrat REG-05 |
|---|---|
| Objectif | Expliquer où le soutien est absent ou perdu dans le calcul fixé |
| Livrable | Compteurs par centre source et référence, votes reproduits et synthèse limitée au calcul |
| Critère de fin | Trace fictive vérifiée et reproduction exacte de REG-04, ou arrêt explicite sur écart |
| Étapes | Vérifier la provenance, tracer les étapes, comparer aux votes sauvegardés, conserver les limites |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02, résultats REG-04 et manifeste de provenance scellés |

Le module distinct `src/gar/triangle_budget_trace.py` n’effectue aucun nouveau choix d’appariement ou ajustement de modèle.
La référence, les centres mesurés, les anciennes paires, partitions et modèles restent conservés.
Les six portes numériques du contrôle restent inchangées.
Aucune transformation n’est utilisée pour fabriquer des positions ou un soutien manquant.
COM-01, les trajectoires et les pixels restent hors de cette mission.

## 3. Suivre les compteurs dans l’ordre

Les deux côtés sont examinés : chaque centre source et chaque centre de référence.
Un **sommet** est un point du triangle ; les trois longueurs de côtés forment son descripteur.
Le descripteur est ici une liste de trois nombres.
L’écart entre ces listes ne mesure pas la séparation entre étoiles ou l’erreur d’un recalage.

| Compteur | Ce qu’il décrit |
|---|---|
| Triangles bruts possibles | Triangles que les centres considérés peuvent former avant filtres |
| Triangles valides | Triangles restants après les filtres historiques |
| Voisins compatibles en longueur | Correspondances respectant l’écart des trois longueurs |
| Voisins de même orientation | Soutien compatible avant plafond |
| Soutien retenu | Sommes des votes conservés après plafond |
| Perte partielle | Soutien avant plafond moins soutien retenu, lorsque du soutien reste |
| Classe de vote sauvegardée | Décision descriptive déjà établie depuis la matrice REG-04 |

Les règles restent fixées : les `80` premiers centres, les mêmes filtres et la même orientation.
L’écart euclidien des trois longueurs reste au plus `2` pixels.
Euclidien signifie ici que les différences des trois longueurs sont combinées dans une seule distance.
Les candidats gardent le même tri par écart, puis par indices.
Au plus `1000` correspondances de triangles sont retenues au total pour une comparaison.
Ce plafond n’est pas multiplié par le nombre de centres ou de triangles sources.

Seul le soutien compatible en longueur et orientation entre dans la comparaison avant et après plafond.
La sélection conserve seulement les meilleurs candidats prévus par cette règle, au fil du calcul.
Cette mémoire bornée pour la sélection ne garantit pas une mémoire constante pour tout le programme.
La durée reste surveillée séparément.
Aucune nouvelle répartition ou augmentation du plafond n’est décidée après lecture des résultats.

## 4. Lire les causes sans les rendre physiques

Une **cause algorithmique** décrit la première étape sans soutien dans cette comparaison précise.
Elle ne prouve pas pourquoi une étoile serait absente des images ou non identifiable dans le ciel.

| Cause descriptive | Lecture |
|---|---|
| Hors plafond de centres | Centre situé au-delà des `80` positions considérées |
| Pas de triangle brut | Pas assez de centres considérés pour former un triangle impliquant ce centre |
| Tous les triangles filtrés | Triangles possibles, mais aucun ne passe les filtres historiques |
| Longueurs incompatibles | Aucun voisin compatible selon les trois longueurs |
| Orientation incompatible | Voisins compatibles en longueur, mais aucun de même orientation |
| Soutien entièrement perdu au plafond | Soutien compatible avant sélection, aucun vote retenu après |
| Soutien retenu | Des votes restent ; une perte partielle est encore possible |

La classe « soutien retenu » ne signifie pas qu’une paire est unique, mutuelle ou physiquement vraie.
Un vote peut exister sans paire retenue, par exemple lors d’une égalité.
Les [classes de votes REG-04](VOTES-TRIANGLES-COMPATIBLES.md) restent distinguées de cette trace de soutien.

### Exemple de compteurs entièrement fictif

| Centre inventé | Avant plafond | Après plafond | Perte | Lecture |
|---|---:|---:|---:|---|
| A | 4 | 0 | 4 | Perte complète du soutien |
| B | 7 | 3 | 4 | Perte partielle ; du soutien reste |

Ce tableau ne montre que deux centres inventés, pas le total d’une comparaison.
Les nombres ne modifient pas le plafond global de `1000`.
Aucun de ces centres n’est déclaré étoile absente ou identité confirmée.

## 5. Exiger une reproduction exacte

La trace reconstruit la matrice retenue avec la recette REG-04, sans sélectionner de nouvelles paires.
Elle exige une égalité exacte des votes, pas une proximité numérique approximative.
Elle vérifie aussi `compatible_edges_seen`, `triangles_used` et `cap_hit`.
Ces champs décrivent les candidats compatibles vus, les correspondances retenues et le dépassement du plafond.
Une différence arrête le diagnostic ; les anciens fichiers ne sont pas réécrits pour la masquer.

Une matrice absente reste absente.
La référence et les comparaisons refusées avant une matrice ne reçoivent pas un nouveau calcul de triangles.
Leur état inconnu ou non applicable ne devient pas une ligne de zéros.
Un centre non examiné reste séparé d’un centre examiné sans soutien.

Le traceur ne recherche ni nouvelle paire, nouvelle partition ou nouveau modèle.
Elle ne réajuste pas les anciens modèles et ne modifie ni seuil, filtre ou score historique.
Un diagnostic exact du calcul ne prouve pas l’identité physique des centres.
Les positions des anciens témoins ont participé à l’attribution géométrique ; ce biais de sélection possible n’est pas supprimé par la trace.

### Lire une borne de paires, sans apparier

Compter les centres dont `support_before_cap` est positif, séparément côté source et côté référence.
Chaque centre est compté une fois, quel que soit son nombre de soutiens.
Une paire unique ne peut pas réutiliser un centre déjà associé.
Le nombre de paires reste donc au plus égal au plus petit de ces deux effectifs.
La formule est explicative, pas une commande ni une nouvelle attribution de paires.

```text
borne_paires = min(N_source_soutenus, N_reference_soutenus)
```

Autre exemple entièrement fictif : `24` centres source et `40` centres de référence ont du soutien avant plafond.
La borne vaut `24`, donc reste sous le total nécessaire `20 + 10 = 30`.
Un autre budget ne peut pas créer le soutien absent en amont, avec ces mêmes centres et compatibilités.
Même une borne atteignant `30` ne prouve pas que trente associations sans réutilisation existent.
Les liens, ambiguïtés, identités et conditions de répartition restent à vérifier.
Cette lecture utilise les compteurs conservés ; elle ne fabrique pas des paires pour atteindre la borne.

## 6. Refaire l’atelier fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
La fabrique utilise une nouvelle géométrie inventée ; aucun FITS, télescope ou catalogue externe n’est nécessaire.
Elle prépare des paires et modèles à partir de positions inventées pour construire l’entrée de l’exercice.
Le traceur ne les ajuste pas ; il relit ces résultats fictifs.
Le script reste un exemple, pas une sous-commande de `gar`.
Choisir une destination neuve sous `local/` et conserver les anciens essais.

1. Fabriquer l’exemple et produire sa trace.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/triangle_budget_trace_demo.py --output local/reg05-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` lorsque le rapport est créé.
La sortie contient `previous.json`, puis `trace.json` au schéma `gar-triangle-budget-trace-1`.
Le premier fichier conserve l’entrée fictive ; le second décrit la trace seulement.
La démonstration vérifie des compteurs fictifs, sans nouveau résultat astronomique.
Une destination existante est refusée ; aucune sortie précédente n’est écrasée.

2. Lire le rapport de trace.

```powershell
Get-Content -LiteralPath local/reg05-demo/trace.json
```

**À vérifier.** Distinguer soutien avant plafond, soutien retenu, perte complète et perte partielle.
La comparaison exige les mêmes votes et compteurs que REG-04.
Une perte constatée n’autorise pas à augmenter le budget après résultat.
Le bilan final conserve la reproduction exacte et ses limites, sans changement de méthode.

| Champ ou état | Lecture |
|---|---|
| `not_traced_no_saved_matrix` | Ancienne matrice absente ; lire `saved_status`, sans nouveau calcul |
| `exact_replay` | Votes et compteurs REG-04 reproduits exactement |
| `trace.source`, `trace.reference` | Compteurs séparés par centre de chaque côté |
| `raw_triangle_incidence` | Nombre de triangles bruts impliquant ce centre |
| `usable_triangle_incidence` | Nombre de triangles valides impliquant ce centre |
| `length_compatible_support` | Soutien compatible en longueur avant filtre d’orientation |
| `support_before_cap`, `support_after_cap` | Soutiens comparés avant et après plafond |
| `support_lost`, `partial_loss` | Quantité perdue et présence d’une perte partielle |
| `saved_vote_class` | Classe lue depuis la matrice sauvegardée |
| `source_causes`, `reference_causes` | Synthèses des causes algorithmiques par côté |
| `pairing_performed`, `fit_performed` | `false` pour le traceur, sans nouvelle paire ou modèle |
| `COM01_gate_passed`, `physical_cause_established` | `false` : aucune récupération ou cause physique qualifiée |

Un centre `outside_centre_cap` n’a pas de compteurs inventés ; il conserve cette cause et une classe inconnue.
Une incidence compte ici les triangles qui impliquent le centre, pas des étoiles distinctes.
Le côté référence lit la matrice transposée : ses colonnes deviennent des lignes.
Transposer échange les lignes et les colonnes.
Un même centre de référence peut apparaître dans plusieurs comparaisons ; ces traces ne sont pas des étoiles distinctes à additionner.


## 7. Garder le réel local, borné et privé

Le volet réel lit seulement les trois JSON scellés : catalogue REG-02, résultat REG-04 et manifeste de provenance REG-04.
JSON est un format texte qui organise les données par champs.
La **provenance** indique quels fichiers et versions ont produit un résultat.
Le manifeste doit relier les rapports attendus, avec leurs empreintes.
Une empreinte identifie les octets d’un fichier ; elle est vérifiée avant et après lecture.
Chaque JSON reste limité à `4` Mio.

Aucun FITS, USB, autre centre, réseau d’analyse ou parcours d’archives n’est utilisé.
Les liens et sorties existantes sont refusés ; les nouveaux résultats restent sous `local/`.
La garde conserve `600` secondes et un processus inférieur à `4` Gio.
Elle exige une RAM libre supérieure à `1` Gio et plus de `3` Gio de disque libre.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Une ressource insuffisante ou inconnue reste un refus ; une preuve finale manquante reste explicitement manquante.

Les données déjà vues gardent leur portée exploratoire.
Les coordonnées, identifiants, compteurs détaillés et traces réels restent privés ; seul le statut général sera publié après revue.
Aucun appariement, ajustement, pixel, trajet ou traitement COM-01 n’est ajouté.
Les [résultats REG-04](VOTES-TRIANGLES-COMPATIBLES.md) restent conservés avec leur modèle conditionnel et leurs refus.

## 8. Dépanner sans changer les résultats

| Symptôme | Action et résultat à vérifier |
|---|---|
| Matrice absente | Garder l’état inconnu ou non applicable ; ne pas calculer un nouveau cas |
| Votes ou compteurs différents | Garder l’arrêt ; ne pas corriger l’ancienne preuve |
| Centre hors des positions considérées | Le garder comme non examiné, pas sans soutien |
| Soutien avant plafond positif, après nul | Conserver la perte complète, sans conclure à une étoile absente |
| Soutien encore positif malgré une perte | Garder le soutien retenu et la perte partielle |
| Votes retenus mais paire absente | Lire aussi la classe de vote sauvegardée |
| Provenance ou empreinte incohérente | Conserver le refus ; ne pas substituer un autre rapport |
| Sortie déjà présente | Choisir un dossier neuf pour un autre exercice autorisé |

Les illustrations publiques sont fictives et décrites en texte.
Le [suivi du projet](../ROADMAP.md) distingue livraison du diagnostic et qualification scientifique.

## 9. Bilan du 1er janvier 2027

**Trace exacte livrée, sans nouvelle paire ou modèle.** Les `120` tests ciblés passent.
Les sources publiées au commit `0c20de2` restent figées pendant le calcul.
Les tests vérifient les classes, la provenance, les votes incohérents refusés et l’absence de nouvel ajustement pendant la trace.

### Exemple entièrement fictif

La nouvelle géométrie fictive reproduit exactement les votes REG-04 et les compteurs de candidats.
Les traces distinguent soutien retenu et soutien perdu au plafond.
Un test contrôlé examine `1105` candidats en gardant le plafond `1000` inchangé.
Il conserve un cas où un centre perd tout son soutien à cette étape.
Les autres classes et pertes partielles sont aussi vérifiées par les tests.

La fabrique prépare des entrées fictives avec les anciens outils, qui peuvent calculer un modèle fictif.
Le traceur travaille ensuite sur ces entrées sans nouvel appariement ou ajustement.
`pairing_performed`, `fit_performed`, `COM01_gate_passed` et `physical_cause_established` restent `false` dans la trace.
Ces résultats ne qualifient aucune identité ou cause physique sur le ciel réel.

### Bilan réel général

Votes, nombres de candidats et indicateur de plafond reproduisent exactement REG-04.
Les entrées restent intactes et l’essai termine sous garde, sur les JSON seulement.
Les causes observées comprennent soutien entièrement perdu au plafond, longueurs incompatibles, orientation incompatible et soutien retenu.
Des pertes partielles sont également conservées.

Le plafond joue un rôle pour certains centres, mais n’explique pas tous les manques.
Un centre mesuré sans soutien retenu n’est pas une étoile absente.
La trace décrit une cause dans le calcul fixé ; elle ne démontre ni identité, absence physique ou nouvelle précision astronomique.

La lecture des centres soutenus avant plafond fournit aussi une borne nécessaire du nombre de paires possibles.
Pour certaines comparaisons, cette borne reste sous les minima d’apprentissage et de contrôle.
Réaménager seulement le budget ne suffirait donc pas avec ces mêmes centres, filtres et compatibilités.
Une borne assez grande ne prouve toujours ni paires uniques, répartition suffisante ou modèle admissible.
Les effectifs précis, époques, indices, coordonnées et traces réels restent privés.

Aucun FITS, USB, réseau d’analyse, nouveau centre, appariement ou ajustement réel n’est utilisé.
Les paires, partitions, modèles et scores précédents restent conservés.
COM-01 n’est pas exécuté et aucune récupération naturelle n’est qualifiée.

### Suite proposée, non exécutée

`REG-06` est proposé pour examiner les ambiguïtés restantes et la faisabilité des paires, sans forçage.
Aucun nouveau réglage, changement de plafond ou répartition n’est exécuté dans ce lot.
Le [suivi courant](../ROADMAP.md) conserve les prochains contrats et leurs limites.
