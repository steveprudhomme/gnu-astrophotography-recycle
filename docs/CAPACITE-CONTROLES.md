# Comprendre la capacité des étoiles de contrôle

[English version](en/CAPACITE-CONTROLES.md).

**But.** Vérifier si les groupes conservés peuvent fournir assez de contrôles, sans refaire le calcul des modèles.
Une **étoile de contrôle** est une source réservée pour vérifier un modèle après son ajustement.
Ce guide accompagne `0.17.0-alpha.57`, équivalent Python `0.17.0a57`.
**État : exercice fictif et audit réel terminés ; réserve réelle insuffisante, sans nouveau fit.**

Le [plan REG-16](../ROADMAP.md#reg-16--capacité-des-contrôles-enregistrés-1er-janvier-2027) a été publié avant le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Séparer trois questions

REG-15 a essayé une fenêtre de comète plus rapprochée.
Les modèles conservés restent refusés, même lorsque leurs erreurs de position respectent les limites.
REG-16 relit les centres, partitions et modèles déjà enregistrés.
Il ne lit aucun FITS et ne cherche aucun nouvel objet.

| Question | Ce que le rapport décrit | Ce que cela ne prouve pas |
|---|---|---|
| Réserve | Nombre de sources mises de côté | Toutes seront retrouvées |
| Correspondances | Sources rapprochées sous le modèle figé | Ces sources identifient un astre |
| Couverture | Répartition des contrôles dans le champ | Le modèle est toujours admissible |

Un **centre** est la position conservée d’une source dans l’image.
Une **partition** sépare les indices des sources d’ajustement et de contrôle.
Les **indices** sont leurs numéros dans le catalogue enregistré.
Un groupe **disjoint** ne partage aucun indice avec l’autre groupe.
Une partition **exhaustive** classe chaque indice une fois.

![Schéma fictif : centres conservés, réserve d’un quart, correspondances sous modèle figé et capacité distincte de réussite](images/capacite-controles.svg)

**Lire sans image.** Le programme relit le nombre de centres et les indices conservés.
Il vérifie la réserve historique, puis recompte les correspondances sous la même matrice.
Une réserve trop petite peut rendre un critère impossible à satisfaire.
Une réserve suffisante ne garantit ni correspondances, ni couverture, ni récupération de comète.
Le schéma est fictif ; il ne montre aucune donnée d’observation réelle.

## 2. Lire la règle du quart

La règle historique réserve `max(1, N//4)` centres, où `N` est le nombre de centres source.
`N//4` désigne la division entière : garder seulement la partie entière du résultat.
La règle garde au moins un centre ; elle ne choisit pas une nouvelle partition pendant cet audit.

| Exemple entièrement fictif | Réserve selon la règle | Dix contrôles possibles par le seul effectif ? |
|---|---:|---|
| `N = 39` | `9` | Non : au plus neuf sources sont disponibles |
| `N = 40` | `10` | Oui en capacité ; leur correspondance reste à vérifier |

Avec cette règle, quarante centres source sont nécessaires pour réserver dix contrôles.
Ce nombre est une conséquence arithmétique, pas un nouveau seuil du détecteur.
Il ne suffit pas à faire accepter un modèle.
Le critère historique exige toujours au moins vingt correspondances d’ajustement et dix de contrôle.
Les limites d’erreur et de couverture restent aussi nécessaires.

Une réserve contient des sources disponibles, pas des correspondances garanties.
Un contrôle peut ne pas retrouver de source compatible dans la référence.
Un bon écart médian ne compense pas un effectif trop faible.
Une valeur absente reste inconnue ; elle ne devient pas un écart nul.

## 3. Relire les modèles sans les ajuster

Le programme reçoit les modèles figés de REG-15.
Une **matrice** décrit ici la rotation conservée ; un vecteur décrit le déplacement.
Le programme ne change ni cette rotation, ni ce déplacement.

Il utilise `mutual` pour recompter les correspondances sous ces modèles.
Ce recomptage ne lance ni `solve`, ni `rigid_fit`, ni une détection.
Il ne relie pas de nouvelles trajectoires de mobiles.
Les comptages conservés et recomptés restent distincts pour signaler une incohérence.

La première pose est une référence identité, pas un contrôle indépendant réussi.
Les groupes source restent disjoints.
Le moteur rapproche toutefois chaque groupe séparément avec les indices de référence.
Une même référence peut donc apparaître dans les deux groupes.
Un nombre de références ne prouve pas, à lui seul, une borne globale disjointe.
Le rapport examine ce recouvrement sans annoncer une identité physique.

## 4. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés qui souhaitent comprendre un refus sans ouvrir les photographies de l’utilisateur.
**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/control_capacity_demo.py --output local/reg16-capacity-demo
```

**Résultat attendu.** Le dossier neuf contient `39.json`, `40.json` et `reused-reference.json`.
Les centres et modèles sont déclarés pour cet exercice ; ils ne proviennent pas d’observations astronomiques.
Aucun FITS n’est lu et aucun ajustement n’est effectué.

2. Comparer les deux capacités.

```powershell
$cases = '39', '40' | ForEach-Object { Get-Content -LiteralPath ('local/reg16-capacity-demo/' + $_ + '.json') -Raw | ConvertFrom-Json }
$cases | Select-Object status, all_recorded_capacity_bounds_allow_counts, minimum_source_centres_for_ten_reserved_controls
```

**Résultat attendu.** Les deux états valent `audit_complete` ; les capacités valent `False`, puis `True`.
Le nombre minimal calculé vaut `40` dans les deux cas.
Ces états décrivent le comptage, pas une admission ou une récupération.

3. Lire le cas de références réutilisées.

```powershell
$reuse = Get-Content -LiteralPath local/reg16-capacity-demo/reused-reference.json -Raw | ConvertFrom-Json
$reuse.frames[1] | Select-Object reference_indices_shared_between_groups, reference_union_count, reference_capacity_alone_is_not_global_bound | Format-List
```

**Résultat attendu.** La liste des références partagées n’est pas vide ; l’union contient `30` indices.
`reference_capacity_alone_is_not_global_bound` vaut `True`.
Ce cas répète volontairement des coordonnées entre groupes source ; il n’imite pas un vrai champ d’étoiles.
Il illustre seulement le comportement des rapprochements séparés.

Les fichiers utilisent le schéma `gar-control-capacity-1`.
`frames[0]` décrit la référence identité, sans contrôle indépendant.
Les autres lignes séparent `reserved_control`, `recomputed_matches`, `recorded_matches` et `counts_verified`.
`maximum_possible_control_matches` donne la borne permise par la réserve.
`count_capacity_possible` reste une condition nécessaire, pas une garantie d’admission.
`new_fit_performed=false`, `new_partition_created=false` et `recovery_trial_executed=false` conservent la portée limitée.

Les données de cet exercice sont entièrement fictives.
Elles illustrent une capacité de comptage, pas une sensibilité astronomique.
Les [sources de démonstration](../examples/control_capacity_demo.py) et les [tests](../tests/test_control_capacity.py) restent consultables.
Les mêmes commandes, unités, exemples et limites s’appliquent au parcours anglais.

## 5. Limiter la lecture et dépanner

Le [lecteur REG-16](../examples/run_control_capacity.py) vérifie des JSON scellés.
Un fichier **JSON** conserve ici des champs nommés, des listes et des valeurs.
Une **empreinte** résume les octets d’un fichier pour contrôler qu’il reste identique.
Le lecteur vérifie les liens entre le résultat REG-15, son rejeu figé et son manifeste.
Les chemins FITS présents dans les documents ne sont pas suivis.

| Élément | Limite conservée |
|---|---:|
| JSON d’entrée | `3` |
| Taille par JSON | Au plus `8` Mio |
| Taille cumulée | Au plus `32` Mio |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

| Symptôme | Action et résultat vérifiable |
|---|---|
| Empreinte ou source différente | Garder le refus ; ne pas remplacer l’empreinte |
| Indices hors catalogue ou partagés | Conserver l’incohérence de partition |
| Modèle ou valeur absent | Garder l’état inconnu ; ne pas inventer zéro |
| Réserve insuffisante | Conserver la borne ; ne pas relancer un ajustement identique |
| Réserve suffisante | Lire aussi correspondances, couverture et autres critères |
| Comptages différents | Conserver les deux valeurs et vérifier leur provenance |
| Arrêt de ressources | Garder la trace ; ne pas relancer automatiquement |

## 6. Bilan et limites

**Exercice fictif exécuté.** Les cas `39` et `40` donnent les capacités attendues ; le cas répété confirme des références partagées.
Aucun fit, nouvelle partition ou essai de récupération n’est effectué.

**Audit réel terminé.** Les partitions conservées sont valides, disjointes et exhaustives pour les indices source.
Leur réserve correspond à la règle historique.
Les comptages recalculés sous les modèles figés correspondent exactement aux comptages enregistrés.
La réserve de contrôles reste insuffisante pour satisfaire le critère historique.
L’état `audit_complete` décrit un audit terminé, pas un recalage accepté.
Le code de sortie `2` conserve ici cette capacité insuffisante ; la garde ne signale aucun dépassement.
Le code `0` indique seulement une capacité suffisante par les effectifs, jamais une admission ou une récupération.
Une provenance invalide provoque un échec de code `1`.

Le moteur peut réutiliser des références entre groupes, comme le montre l’exercice fictif.
Ce comportement possible ne doit pas devenir une affirmation de recouvrement dans chaque dossier réel.
Le nombre de références seul n’est donc pas une preuve générale de capacité disjointe.

Les statistiques de détection conservées ont aussi été relues.
Pour cette fenêtre, retirer seulement les filtres finaux ne fournirait pas assez de centres pour réserver les contrôles nécessaires.
Cette borne ne détermine pas la cause physique du manque de sources.
Elle ne mesure pas non plus la sensibilité à une comète.
Aucun seuil ou filtre n’a été changé pour cet audit.

Les `88` tests ciblés et historiques passent.
Ils vérifient le logiciel et la provenance, pas une récupération astronomique.
Les entrées, centres, partitions, modèles et décisions restent intacts.
Aucun FITS, détecteur ou ajustement n’a été ouvert ou exécuté pendant l’audit réel.
Aucun USB ou réseau d’analyse n’a été utilisé.

L’audit ne modifie aucun centre, indice, modèle, seuil, plafond ou ancien résultat.
Il ne relance aucune détection, aucun fit, aucune recherche de mobile ou récupération de comète.
Les données, chemins, heures, coordonnées et résultats détaillés réels restent privés.
Aucun USB, catalogue externe, nouvelle sélection ou COM-01 n’appartient à cette étape.
UTC et l’astrométrie absolue restent non qualifiés.
L’**astrométrie absolue** relie les positions aux coordonnées célestes.
La vérification logicielle et la revue interne ne constituent pas une validation scientifique indépendante.

**Suite proposée REG-17, non exécutée.** Préparer une expérience séparée d’extraction stellaire, avec le seuil de luminosité de cinq fois le bruit.
Conserver les six critères d’admission et le moteur historique.
Fixer les paramètres avant une validation synthétique réservée ; aucune nouvelle expérience réelle n’est lancée ici.
Obtenir plus de centres fiables ne signifie pas changer leurs étiquettes ou réutiliser les sources d’ajustement comme contrôles.
Une autre fenêtre locale plus riche demande aussi une sélection fixée avant essai, sans réessai aveugle.
Aucune option ne promet de fournir davantage d’étoiles.
Le mandat et le plan de REG-17 doivent précéder son exécution.

Le [chapitre 122 du tutoriel](TUTORIEL.md#122-comprendre-la-capacité-des-contrôles--reg-16) accompagne l’exercice.
La [feuille de route](../ROADMAP.md) distingue essais exécutés, propositions et inconnues.
Les phrases courtes et le schéma ne démontrent ni conformité WCAG, certification ISO ou compréhension enfant.
