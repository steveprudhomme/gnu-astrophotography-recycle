# Chercher une fenêtre de comète dans les rapports

[English version](en/FENETRES-COMETES-RAPPORTS.md).

**But.** Repérer une fenêtre dont les preuves conservées permettent de préparer un essai distinct.
Une **fenêtre** regroupe ici huit poses ; une **pose** est une image prise pendant une exposition.
REG-20 relit uniquement des rapports JSON locaux ; il n’ouvre aucune image, même son en-tête.
Ce guide accompagne `0.17.0-alpha.62`, équivalent Python `0.17.0a62`.

Le [plan REG-20](../ROADMAP.md#reg-20--admissibilité-depuis-les-rapports-locaux-2-janvier-2027) relie exigences, opérations et vérifications.
Le coordinateur a relu le guide privé Google Drive ; son contenu n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant ou niveau scolaire vérifié n’est annoncé.

## 1. Comprendre la question

REG-19 a montré trop peu de centres dans une pose refusée.
Les filtres finaux ne suffisaient pas à expliquer ce manque.
REG-20 examine maintenant les fenêtres déjà décrites, sans relancer leur analyse.
Une fenêtre favorable devra encore passer une préparation séparée avant tout nouvel essai scientifique.

Un **rapport** conserve un ancien résultat et son contexte.
Un fichier **JSON** contient des valeurs nommées que le programme peut relire.
Un **manifeste** liste les fichiers ou identités autorisés.
Une **empreinte** résume les octets d’un fichier pour vérifier qu’il reste identique.
Un **contexte** relie un résultat à sa fenêtre, son profil et sa référence.

![Schéma conceptuel fictif : rapports liés au manifeste, contextes conservés, effectifs distincts puis six critères et trois issues possibles](images/fenetres-cometes-rapports.svg)

**Lire sans image.** Le manifeste définit les identités examinées.
Chaque rapport conserve sa fenêtre et sa référence ; ses métriques ne passent pas dans une autre fenêtre.
Le comptage de centres, la capacité de réserve et les contrôles appariés sont des preuves différentes.
Les six critères et les preuves de contexte conduisent à une préparation possible, un blocage ou une inconnue.
Aucun de ces chemins ne déclenche une analyse d’image.
Ce schéma explique la méthode ; il ne représente ni photo, découverte ou mesure réelle.

## 2. Délimiter les rapports examinés

La sélection réelle est scellée avant l’audit.
Elle comprend 41 JSON, soit environ 3,70 Mio, déjà disponibles localement.
Le manifeste décrit 166 identités de poses ; cette liste n’est pas un comptage d’objets astronomiques.
L’index référence 40 rapports de fenêtres terminées.
La sélection retient les 36 rapports dont toutes les identités appartiennent au manifeste de comète.
Elle ajoute les deux contextes historiques REG-14 et REG-15, avec leurs documents nécessaires.

Trois rapports restent hors du manifeste de comète.
Un rapport trop volumineux n’est pas examiné ; cette exclusion ne devient pas une preuve négative.
Le gros rapport consolidé d’environ 442 Mo n’est pas relu.
Les rapports sélectionnés, les exclusions et les empreintes restent consignés dans la préparation privée.
Les données non mesurées et les documents exclus restent hors de la conclusion.

Les chemins FITS présents dans les JSON restent de simples renseignements.
Le programme ne les résout pas, ne les suit pas et ne vérifie pas les copies physiques.
Il ne parcourt aucun support USB.
Une étiquette de comète dans des métadonnées ne confirme pas sa présence physique dans chaque pose.

## 3. Séparer les effectifs et les contrôles

Un **centre** est une position mesurée ; il n’est pas une étoile identifiée.
Les centres d’**apprentissage** servent à calculer un modèle.
Les centres de **contrôle** sont réservés pour vérifier ce modèle après son calcul.
Un **appariement** relie un centre source à un centre de référence.
REG-20 ne crée aucun nouvel appariement ou partage de centres.

| Preuve | Signification | Limite |
|---|---|---|
| Effectif mesuré conservé | Un ancien résultat donne le nombre de centres | Leur identité et leur aptitude scientifique restent à vérifier |
| Effectif inféré des indices | Le programme déduit un effectif des listes enregistrées | Ce n’est pas une nouvelle mesure des pixels |
| Capacité de réserve | Le partage enregistré peut contenir assez de contrôles | Ces contrôles ne sont pas nécessairement appariés |
| Contrôles appariés | Des correspondances et leurs erreurs sont enregistrées | Les cinq autres critères et le contexte restent nécessaires |

La règle historique réserve environ un quart des centres source.
Avec cette règle, dix contrôles réservés demandent au moins quarante centres source.
Quarante centres constituent une nécessité de comptage, sans garantie d’admission.
Les indices source d’apprentissage et de contrôle doivent rester disjoints dans leur partition enregistrée.
Une valeur absente reste inconnue ; elle ne devient pas zéro.

Une **référence** définit le repère d’une fenêtre.
Sa transformation identité conserve ce repère ; elle ne constitue pas un contrôle indépendant réussi.
Un modèle **exploratoire** reste distinct d’un modèle admis par les critères stricts.
Deux rapports peuvent décrire les mêmes poses dans des contextes différents.
Le programme conserve ces contextes et signale les doublons ; il ne fusionne pas leurs métriques.

## 4. Relire les six critères historiques

| Critère enregistré | Limite conservée |
|---|---:|
| Correspondances d’apprentissage | Au moins 20 |
| Correspondances de contrôle | Au moins 10 |
| Erreur médiane des contrôles | Au plus 0,75 pixel natif |
| Percentile 95 des erreurs | Au plus 1,5 pixel natif |
| Cellules occupées par les contrôles | Au moins 6 |
| Quadrants occupés par les contrôles | 4 |

La **médiane** sépare les valeurs en deux moitiés.
Le **percentile 95** est la valeur sous laquelle se trouvent 95 % des erreurs considérées.
Un **pixel natif** appartient à l’image d’origine, avant réduction.
Une **cellule** est une case de grille ; un **quadrant** est un quart du champ.

La préparation demande huit identités distinctes et sept modèles non identité avec des preuves strictes valables.
Les indicateurs d’admission, la référence et les partitions doivent aussi être cohérents.
Un nombre favorable isolé ne suffit pas.
Un contrôle provenant d’une autre fenêtre ne complète pas un groupe insuffisant.

Le programme relit aussi les métadonnées conservées pour la compatibilité, l’ordre et les écarts de temps déclarés.
Une heure **déclarée** est celle du document ; sa lecture ne prouve pas sa justesse en UTC.
Les copies physiques, les matrices, l’horloge et l’astrométrie absolue ne sont pas revalidées par cet audit.
L’**astrométrie absolue** relie les positions aux coordonnées du ciel.

## 5. Faire l’exercice fictif

**Prérequis.** Utiliser une copie locale du dépôt et son environnement Python installé.
Le [guide d’installation](../INSTALL.md) décrit les prérequis vérifiés.
Ouvrir PowerShell à la racine du dépôt.
Les fichiers de cet exercice sont fictifs ; aucun rapport d’observation personnel n’est nécessaire.
Il ne s’agit pas d’une nouvelle commande publique `gar`.

1. Vérifie que le dossier de sortie n’existe pas.

```powershell
Test-Path local/reg20-demo
```

   Résultat attendu : `False` pour une première exécution.
2. Lance la démonstration fictive.

```powershell
.venv/Scripts/python.exe -B examples/comet_report_audit_demo.py --output local/reg20-demo
```

   Résultat attendu : un rapport `audit.json` dans ce dossier neuf.
3. Ouvre le rapport comme texte.

```powershell
Get-Content local/reg20-demo/audit.json
```

   Résultat attendu : des fenêtres fictives, leurs preuves et les raisons de leur classement.

Le [programme de démonstration](../examples/comet_report_audit_demo.py) utilise uniquement des valeurs inventées.
Le [lecteur des rapports sélectionnés](../examples/run_comet_report_audit.py) traite les JSON privés explicitement autorisés.
Le rapport utilise le schéma `gar-comet-report-audit-1`.
Les [règles de l’audit](../src/gar/comet_report_audit.py) conservent les critères et les contextes.

| Champ | Comment le lire |
|---|---|
| `status` | `audit_complete` décrit un audit terminé, pas une récupération |
| `windows` | Preuves et raisons conservées pour chaque contexte |
| `classifications` | Nombres de préparations possibles, blocages et inconnues |
| `coverage` | Identités du manifeste représentées et preuves de comptage disponibles |
| `unique_ordered_selections` | Sélections ordonnées distinctes, sans fusion des modèles |
| `duplicate_contexts` | Contextes supplémentaires décrivant des sélections déjà rencontrées |
| `proposed_selection` | Premier contexte admissible, ou `null` si aucun n’est retenu |
| `images_read`, `detector_calls`, `fit_calls` | `0` : aucun traitement d’image |

`null` indique ici l’absence de sélection proposée ; ce n’est pas une mesure nulle.
Le diagnostic réel produit aussi `audit.json` ; la garde écrit `guard.json`.
Ces fichiers réels et les chemins d’observation restent privés.


### Garder les limites et les refus

La lecture reste limitée à 8 Mio par JSON et 32 Mio cumulés.
Un **Mio** vaut 1 048 576 octets ; un **Gio** vaut 1 024 Mio.
La [garde REG-18-G](SURVEILLANCE-PROCESSUS.md) surveille le vrai processus Windows.
Elle conserve 600 secondes, mémoire résidente inférieure à 4 Gio, RAM libre supérieure à 1 Gio et disque libre supérieur à 3 Gio.
Les lectures sont séquentielles ; les mesures mémoire échantillonnées ne garantissent pas un plafond matériel strict.

| Symptôme | Action | Résultat à conserver |
|---|---|---|
| Dossier déjà présent | Choisir un autre dossier neuf | Ancien résultat intact |
| Empreinte ou source différente | Arrêter et examiner la provenance | Refus expliqué |
| JSON trop grand ou absent | Conserver la raison et la portée exclue | Aucune mesure inventée |
| Valeur de contrôle absente | Conserver l’inconnue | Aucune admission par défaut |
| Modèle lié à une autre référence | Garder son contexte initial | Aucun transfert de métriques |
| Aucune fenêtre admissible | Lire couverture et causes | Aucune absence d’objet déduite |

## 6. Lire le bilan et sa portée

**Démonstration fictive vérifiée.** Trois contextes inventés utilisent les mêmes huit identités ; leurs modèles restent séparés.

| Cas fictif | Classement vérifié | Lecture |
|---|---|---|
| 39 centres déclarés | `blocked` | Neuf contrôles réservés, sous les dix requis |
| 40 centres déclarés | `ready_for_separate_preparation` | Six critères et contexte fictifs satisfaits |
| Un modèle absent | `unknown` | Preuve manquante conservée |

L’exercice donne une sélection ordonnée unique et deux contextes supplémentaires ; il ne représente pas vingt-quatre poses distinctes.
Les effectifs fictifs proviennent des indices déclarés, pas de nouvelles mesures de pixels.
La sélection proposée est `fiction-40` ; elle demande encore une vérification des copies et métadonnées avant un autre contrat.
Les champs `images_read`, `detector_calls` et `fit_calls` valent `0` ; `reserved_replayed` vaut `false`.
**31 tests ciblés passent.** Ils vérifient l’audit et la garde de processus, sans valider une récupération naturelle.

**Audit réel terminé.** Les 41 JSON sélectionnés totalisent 3 884 323 octets ; ils sont inchangés après lecture.
Le [code publié avant l’audit](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/ac44e31d379255cb4c7a6b123e9687d5dd7bf528) fixe la méthode exécutée.

| Résultat dans le périmètre retenu | Nombre |
|---|---:|
| Contextes examinés | 38 |
| Sélections ordonnées distinctes | 37 |
| Contexte supplémentaire pour une sélection déjà rencontrée | 1 |
| Préparations admissibles établies | 0 |
| Contextes bloqués | 36 |
| Contextes inconnus | 2 |
| Identités du manifeste | 166 |
| Identités représentées dans les rapports retenus | 148 |
| Identités avec partition source cohérente | 140 |
| Identités avec effectif source mesuré dans le même contexte | 7 |
| Identités non représentées dans ces fenêtres | 18 |

La sélection proposée vaut `null` : aucune fenêtre admissible n’est établie par ces rapports.
Les effectifs inférés des partitions connues vont de 5 à 36 ; aucun n’atteint quarante.
Ces effectifs sont déduits d’indices enregistrés ; ce ne sont pas de nouvelles mesures de centres.
Les contrôles appariés enregistrés vont de 0 à 8, sous les dix requis.
Les valeurs absentes restent inconnues et les autres critères conservent leurs propres états.
Les occurrences de poses dans plusieurs fenêtres ne sont pas additionnées comme des objets distincts.
Le contexte en double reste conservé, sans fusion de modèles ou de métriques.

Les trois rapports hors manifeste et le rapport volumineux non examiné restent exclus.
La conclusion porte sur les entrées déclarées ; elle ne couvre pas toutes les archives ou toutes les images locales.
Les 18 identités non représentées restent une lacune de couverture, sans résultat de détection déduit.

La garde confirme le vrai processus, la mesure finale et le nettoyage du groupe.
L’audit réel dure environ 1,34 seconde, avec une pointe mémoire observée d’environ 117 Mio.
Les mesures restent échantillonnées et ne garantissent pas un plafond matériel strict.
Les champs `images_read`, `detector_calls` et `fit_calls` valent `0` ; aucun USB ou rejeu n’est utilisé.
Les 95 anciens tests avec images fictives n’ont pas été rejoués pour ce mandat.
Le bilan privé reste dans `local/reg20-real/audit.json` ; les sources, anciens résultats et verrou réservé sont conservés.

**Ce qui est établi.** Aucun contexte retenu n’apporte toutes les preuves nécessaires à une préparation stricte.
**Ce qui reste inconnu.** Les données hors couverture et la présence ou récupération physique de la comète ne sont pas évaluées.
**Suite proposée.** Préparer l’examen des 18 identités non représentées depuis les métadonnées et journaux existants.
Identifier les causes d’absence documentaire et fixer un éventuel lot futur, sans l’exécuter.
Cette proposition ne modifie aucun seuil et ne promet pas davantage d’étoiles.



Une issue favorable prépare seulement un prochain contrat.
Une issue bloquée indique les preuves insuffisantes ou les critères refusés.
Une issue inconnue conserve ce qui manque pour décider.
Ces états ne déclenchent aucune lecture d’image ou recherche de mobile.
L’absence de fenêtre admissible ne prouve pas l’absence d’une comète, d’un astéroïde ou d’un satellite.
L’essai débutant, la revue scientifique indépendante et la conformité globale d’accessibilité restent distincts.
Le [chapitre 127 du tutoriel](TUTORIEL.md#127-chercher-une-fenêtre-de-comète-dans-les-rapports) reprend le parcours court.
