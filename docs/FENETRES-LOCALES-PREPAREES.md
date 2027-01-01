# Repérer une fenêtre locale pour préparer un essai

[English version](en/FENETRES-LOCALES-PREPAREES.md).

**But.** Trouver une fenêtre dont les preuves conservées permettent de préparer un prochain essai de recalage.
Une **fenêtre** réunit ici huit poses proches, déjà décrites dans des rapports locaux.
Une **pose** est une image prise pendant une exposition.
REG-08 lit seulement des fichiers JSON ; aucun FITS n’est ouvert.
Il accompagne `0.17.0-alpha.49`, équivalent du paquet `0.17.0a49`.
**État : préparation terminée ; une fenêtre locale proposée, sans nouvel essai de recalage.**

Le [plan REG-08](../ROADMAP.md#reg-08--repérer-des-fenêtres-locales-documentées-1er-janvier-2027) précède le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu et son lien privé ne sont pas redistribués.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) accompagnent ce parcours français et anglais.
L’objectif pédagogique vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant ou niveau scolaire n’est déclaré vérifié.

## 1. Comprendre les trois niveaux de preuve

Un fichier **JSON** contient des valeurs nommées que le programme peut relire.
Un **catalogue** réunit ici des mesures de centres dans une image.
Un **centre** est une position mesurée ; il ne constitue pas une étoile identifiée.

| Preuve conservée | Ce qu’elle permet de dire | Ce qui reste inconnu |
|---|---|---|
| Nombre de centres seulement | Un comptage a été enregistré pour une pose et un profil | Leur répartition, leurs correspondances et le recalage |
| Positions mesurées | Leur nombre et leur répartition peuvent être examinés | L’identité des étoiles, les paires et les erreurs de contrôle |
| Métriques d’un ancien modèle | Les six critères enregistrés peuvent être relus dans leur fenêtre | La validité actuelle des matrices, des copies, de l’horloge et de l’astrométrie |

Une **métrique** est une valeur qui décrit un résultat, par exemple une erreur de position.
Un **profil** désigne une méthode et ses paramètres.
Les nombres de profils ou de poses différents ne sont pas additionnés pour atteindre `30`.
Avec les positions conservées, REG-08 examine au plus les `80` premiers centres.
Sans positions, leur répartition reste inconnue.
Des centres bien répartis ne sont pas encore des étoiles de contrôle appariées.

![Schéma entièrement fictif : comptages, positions et métriques restent distincts avant la préparation d’une fenêtre de huit poses](images/fenetres-locales-preparees.svg)

**Lire sans image.** Une boîte de comptage conserve un nombre, mais aucune position.
Une boîte de positions permet de voir où se trouvent les centres, sans prouver leurs correspondances.
Une boîte de métriques décrit un ancien modèle lié à sa fenêtre et à sa référence.
La sélection demande huit poses et sept modèles non identité satisfaisant les six critères enregistrés.
Elle prépare un contrat futur ; elle ne déclenche aucun calcul sur image.
Ce schéma explique les règles ; il ne représente aucune photo ou sortie réelle.

## 2. Suivre les preuves sans ouvrir les images

Un **checkpoint**, ou fichier de reprise, conserve les références de travaux déjà enregistrés.
REG-08 lit les petits checkpoints des deux archives locales, puis leurs seuls rapports de fenêtres explicitement listés.
Il ne lit pas les grandes synthèses et ne cherche pas d’autres fichiers par parcours récursif.
Un **manifeste** liste les fichiers autorisés et leurs empreintes attendues.
Une **empreinte** est un résumé calculé du fichier ; elle permet de vérifier que ses octets restent identiques.
Les chemins et les empreintes sont fixés avant le calcul.
Les chemins vers des FITS restent des renseignements ; ils ne sont pas suivis.

Les archives, sessions, profils et références gardent leurs contextes distincts.
Une **référence** est l’image qui fournit le repère du recalage.
REG-08 ne mélange pas les métriques de modèles appartenant à des fenêtres différentes.
Une sélection identique peut être signalée plusieurs fois, mais ses preuves ne sont pas fusionnées.

Le catalogue REG-02 est relié à son manifeste par les empreintes de poses.
Une ressemblance de position, d’heure ou de nom ne suffit pas pour relier deux poses.
Une absence de preuve reste inconnue ; elle ne devient pas une mesure nulle.
Les comparaisons refusées de REG-07 restent refusées.

## 3. Relire les critères enregistrés

Le **recalage** cherche une rotation et un déplacement pour superposer deux images.
Les paires d’**apprentissage** calculent le modèle ; les paires de **contrôle** mesurent ensuite ses erreurs.
REG-08 ne recalcule aucune paire ni aucun modèle.

| Critère historique | Limite conservée |
|---|---:|
| Paires d’apprentissage | Au moins `20` |
| Paires de contrôle | Au moins `10` |
| Erreur médiane des contrôles | Au plus `0,75` pixel natif |
| Percentile 95 des erreurs | Au plus `1,5` pixel natif |
| Cellules occupées par les contrôles | Au moins `6` |
| Quadrants occupés par les contrôles | `4` |

La **médiane** sépare les erreurs en deux moitiés.
Le **percentile 95** est une valeur sous laquelle se trouvent 95 % des erreurs considérées.
Une **cellule** est une case de la grille spatiale ; un **quadrant** est un quart de l’image.
Les erreurs doivent employer les unités natives, celles des pixels de l’image d’origine.
Le rayon historique de `3` pixels, le plafond de `1000` candidats et les autres seuils restent inchangés.

Une référence **identité** garde son propre repère ; elle n’est pas un contrôle réussi.
Un modèle **exploratoire** reste insuffisant pour une sélection stricte, même si certains nombres semblent favorables.
Les valeurs absentes, non finies ou incohérentes conservent leur motif de refus ou d’incertitude.
Relire les critères ne revalide ni la matrice du modèle, les étoiles, l’heure ou les coordonnées célestes.

## 4. Comprendre la sélection préparatoire

La fenêtre proposée doit contenir huit poses distinctes.
Sa référence identité reste séparée des sept autres modèles.
Ces sept modèles doivent satisfaire les six critères enregistrés, avec les drapeaux stricts et les associations de contexte attendus.
Un **drapeau** est un champ qui annonce un état, par exemple un résultat strict ou exploratoire.
Le programme vérifie aussi la liaison de chaque modèle avec sa pose, sa référence et sa fenêtre.
Les indices enregistrés d’apprentissage et de contrôle doivent former deux groupes distincts, sans doublons.
Ils ne sont pas choisis de nouveau.

Parmi les fenêtres admissibles à cette préparation, le choix suit l’ordre lexical du contexte, puis de l’identifiant de fenêtre.
Cet ordre compare les textes selon une règle fixe ; il ne classe pas des objets astronomiques.
Aucun score de mobile, nouveau résidu ou ajustement de seuil ne choisit la fenêtre.
Si aucune fenêtre ne possède les preuves nécessaires, le résultat conserve l’absence de sélection et ses raisons.

**Résultat possible.** Une sélection préparatoire désigne une fenêtre pour un prochain contrat.
La présence actuelle des copies et leurs métadonnées restent à revérifier.
Ce résultat n’autorise ni ajustement, nouvelle détection ou analyse générale.
COM-01 reste non exécuté dans REG-08.

## 5. Refaire l’exercice entièrement fictif

Les positions et métriques de modèles sont des entrées fictives déclarées, pas des sorties de détecteur ou d’ajustement.
Les comptages et répartitions de centres sont calculés depuis ces positions fictives.


**Public.** Débutants accompagnés qui souhaitent comprendre la préparation d’un essai.
**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python décrit dans [INSTALL.md](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf ; conserver les résultats précédents.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/window_readiness_demo.py --output local/reg08-demo
```

**Résultat attendu.** Le dossier `local/reg08-demo` contient les entrées fictives et leur résultat JSON.
Le code de sortie attendu est `0` si l’exercice termine.
Ce code n’atteste aucune récupération astronomique.

2. Ouvrir le résultat sauvegardé.

```powershell
Get-Content -LiteralPath local/reg08-demo/result.json
```

**Résultat attendu.** `W-rich`, `W-concentrated` et `W-incomplete` distinguent les preuves suffisantes, insuffisantes et manquantes.
`W-rich` est préparée ; les deux autres fenêtres conservent `not_prepared`.
L’exemple ne lit aucune photographie et ne calcule aucun modèle.

3. Comparer les motifs conservés pour les fenêtres fictives.

**Résultat attendu.** Un comptage favorable ne remplace pas des contrôles répartis.
Un modèle exploratoire ou incomplet ne devient pas strict par omission de son motif.

4. Vérifier les limites de la sélection préparatoire.

**Résultat attendu.** Le résultat prépare un prochain contrat sans lancer de traitement sur image.
Le [code de démonstration](../examples/window_readiness_demo.py) et les [tests](../tests/test_window_readiness.py) restent consultables.
La version anglaise utilise les mêmes commandes, unités et limites.

### Retrouver les preuves dans le JSON

`windows` conserve les fenêtres examinées, avec leur `context`, leur `window_id` et leur état.
Dans chaque fenêtre, `frames` distingue `catalogue` et `saved_model`.
`catalogue.status=positions_retained` indique que les positions du catalogue sont conservées.
`measured_count` compte ces positions ; `considered_count` respecte la limite des premiers centres.
`grid_cells` et `quadrants` décrivent les centres du catalogue, jamais des contrôles appariés.
`count_and_spread_possible` est une possibilité de nombre et de répartition ; `controls_qualified` reste `false`.
Sans positions, `positions_not_retained_in_selected_reports` conserve cette absence.

`saved_model.gates` conserve les six critères et leurs états : `pass`, `fail`, `unknown` ou `malformed`.
Ces états signifient réussi, refusé, inconnu ou mal formé.
`saved_partition_valid` indique la vérification des groupes enregistrés, pas une nouvelle répartition.
`reference_identity` reste séparé de `saved_strict_evidence`, la preuve de critères stricts enregistrés.
`eligible_for_preparation` concerne seulement la préparation.

`proposed_selection` conserve une sélection préparatoire ou `null` en son absence.
`next_contract_required` et `copy_and_metadata_recheck_required` rappellent les vérifications à venir.
`selection_rule` conserve `lexical_context_then_window_id`, l’ordre fixe de choix.
`fit_performed`, `new_candidate_search` et `COM01_executed` restent `false`.

Pour le résultat réel, `complete_relative_to_checkpoint_entries` décrit seulement la prise en compte des entrées sélectionnées.
`read_inputs_unchanged` concerne les fichiers lus ; `unread_reports` compte les rapports non lus.
`unread_contents_verified=false` empêche de déclarer leurs contenus vérifiés.
`no_observation_path_followed=true` indique qu’aucun chemin d’observation n’a été suivi.

## 6. Retrouver le contrat de lecture

| Élément | Limite REG-08 |
|---|---:|
| Rapports de fenêtres | Au plus `512` |
| Taille d’un rapport | Au plus `8` Mio |
| Taille cumulée | Au plus `64` Mio |
| Traitement | Un rapport à la fois |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Le lecteur [REG-08](../examples/run_window_readiness.py) contrôle les chemins et les empreintes des fichiers lus avant et après le calcul.
Les rapports absents ou trop volumineux gardent un état non lu.
Leur contenu et leur empreinte ne sont pas déclarés vérifiés.
Le bilan est complet pour les entrées des checkpoints sélectionnés, pas pour toute l’archive.
Les nouvelles sorties restent privées sous `local/`, dans un dossier neuf sans lien symbolique ou jonction.
Les positions, indices, effectifs par pose, identifiants et chemins réels ne sont pas publiés.
Les données déjà examinées fournissent un bilan exploratoire, pas un essai indépendant à l’aveugle.
Un arrêt sur ressource ou provenance reste conservé ; aucun plafond n’est relevé pour le contourner.

## 7. Dépanner par symptôme

| Symptôme | Action et résultat vérifiable |
|---|---|
| Commande Python introuvable | Reprendre l’installation ; vérifier la présence de l’environnement local |
| Dossier de sortie déjà présent | Choisir un autre dossier neuf ; garder les résultats précédents |
| Empreinte ou provenance différente | Conserver l’arrêt ; identifier le fichier différent sans le remplacer |
| Nombre connu, positions absentes | Conserver le comptage ; garder la répartition inconnue |
| Référence identité | La garder séparée ; ne pas compter ses critères comme réussis |
| Modèle exploratoire | Conserver ce statut ; ne pas le convertir en modèle strict |
| Critère absent ou valeur invalide | Conserver le motif ; ne pas le remplacer par zéro |
| Aucune fenêtre sélectionnée | Lire les preuves manquantes ; préparer leur obtention dans un contrat distinct |
| Fenêtre proposée | Vérifier son contexte ; attendre le prochain contrat avant tout calcul d’image |

## 8. Bilan et vérifications

### Vérification entièrement fictive

La démonstration a été exécutée avec succès sur des JSON déclarés, sans image ou ajustement.
Chaque fenêtre fictive contient huit poses et une référence identité déclarée.

| Cas | Centres du catalogue conservés | Cellules / quadrants des centres | Preuve des modèles enregistrés | État de fenêtre |
|---|---:|---:|---|---|
| `W-rich` | 40 | 9 / 4 | Sept modèles déclarés satisfont les critères enregistrés | `prepared_evidence` |
| `W-concentrated` | 40 | 1 / 1 | Les contrôles déclarés occupent une seule cellule et un quadrant | `not_prepared` |
| `W-incomplete` | 40 | 9 / 4 | Un modèle manque | `not_prepared` |

Le refus `W-concentrated` vient des métriques déclarées des contrôles, pas d’un classement de densité du catalogue.
`W-incomplete` montre que des centres de catalogue répartis ne remplacent pas un modèle absent.
`proposed_selection.window_id` vaut `W-rich` ; les deux drapeaux de vérification future restent `true`.
`fit_performed`, `new_candidate_search`, `COM01_executed` et `observations_requalified` restent `false`.
Ces contrôles exercent les règles de préparation, pas la détection astronomique ou la précision du recalage.

### Bilan réel général


L’essai JSON surveillé est terminé ; le coordinateur rapporte `250` tests ciblés et historiques réussis.
Une fenêtre locale de huit poses est retenue pour préparer le prochain essai.
Ses sept modèles non identité satisfont les six métriques enregistrées, les drapeaux, la référence et les vérifications de partition.
D’autres preuves favorables sont conservées ; le premier contexte et identifiant en ordre lexical déterminent la sélection proposée.

Un rapport trop volumineux reste explicitement non lu, avec un contenu inconnu ; aucune limite n’a été relevée.
Les entrées lues restent identiques et les détails d’observation réels restent privés.
Les refus REG-07 restent inchangés ; les profils du catalogue REG-02 et des anciens modèles restent distincts.
Aucun FITS, USB, réseau d’analyse, ajustement ou nouvelle recherche de candidat n’a été utilisé.
Aucune matrice, horloge, identité stellaire ou recalage n’a été revalidé.
Les copies et métadonnées restent à revérifier ; COM-01 reste non exécuté.

**Suite proposée REG-09, non exécutée.** Retrouver les copies sélectionnées par les manifestes locaux et leurs empreintes.
Vérifier leurs métadonnées, puis sceller un contrat de rejeu borné pour cette fenêtre.
Cette préparation seule n’autorise aucun traitement d’image ou analyse générale.
Les contrôles logiciels ne constituent pas une validation scientifique indépendante.
Un schéma ou une traduction ne démontre pas une conformité WCAG, un audit ISO ou un essai débutant.

Le [chapitre 114 du tutoriel](TUTORIEL.md#114-préparer-une-fenêtre-locale--reg-08) accompagne l’exercice.
Le [suivi courant](../ROADMAP.md) conserve les étapes proposées, exécutées et encore ouvertes.
