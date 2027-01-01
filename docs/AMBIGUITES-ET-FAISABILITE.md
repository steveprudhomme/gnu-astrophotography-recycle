# Comprendre les ambiguïtés et les paires possibles

[English version](en/AMBIGUITES-ET-FAISABILITE.md).

**But.** Compter les associations possibles sans réutiliser un centre, puis encadrer un essai distinct lorsque ses conditions sont réunies.
REG-06 utilise les votes sauvegardés ; il ne crée aucun nouveau vote de triangles ou centre mesuré.
Il accompagne `0.17.0-alpha.47`, équivalent de paquet `0.17.0a47`.
**État : certificats livrés ; essai conditionnel réel non déclenché.**
Les graphes conservés ne permettent aucune paire supplémentaire par simple résolution des égalités ; COM-01 reste non exécuté.

Le [plan REG-06 du 1er janvier 2027](../ROADMAP.md#reg-06--ambiguïtés-bornes-et-essai-conditionnel-1er-janvier-2027) précède le code et les essais.
Le coordinateur a relu le guide privé du projet ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Ce parcours vise les débutants dès 10 ans avec accompagnement, sans niveau scolaire vérifié ou essai enfant annoncé.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) s’appliquent aux explications et aux images.

## 1. Imaginer des liens entre deux listes

Imagine deux listes de centres mesurés, une par image.
Une ligne dessinée entre deux centres signifie que les votes autorisent cette association dans le graphe étudié.
Un **graphe** est cet ensemble de points et de liens.
Un point est un **sommet** ; un lien est une **arête**.
Les deux listes rendent ce graphe **biparti** : un lien relie toujours les deux côtés.

Un **appariement injectif** choisit des liens sans réutiliser un centre de chaque côté.
Son **cardinal** est le nombre de liens choisis.
Un appariement **maximal en cardinal** atteint le plus grand nombre possible de liens.
Il peut exister plusieurs choix de même taille.
Une **ambiguïté** signifie ici que plusieurs choix restent possibles, pas qu’un objet physique est identifié.

![Schéma entièrement fictif : trois liens possibles sans réutilisation, dont un essentiel, puis portes séparant preuve de graphe et essai conditionnel](images/ambiguite-faisabilite.svg)

**Lire sans image.** Les centres fictifs A et B peuvent chacun rejoindre X ou Y.
C ne rejoint que Z.
Deux choix de trois liens existent : A–X, B–Y, C–Z ou A–Y, B–X, C–Z.
Le lien C–Z appartient aux deux choix ; il est essentiel.
Cette preuve de graphe n’établit aucune identité d’étoile.
La seconde partie du dessin exige les conditions du profil distinct avant tout ajustement.

## 2. Lire le contrat

| Champ | Contrat REG-06 |
|---|---|
| Objectif | Établir capacité, unicité et limites des associations depuis les votes conservés |
| Livrable | Certificats vérifiables, ambiguïtés conservées, puis essai conditionnel ou arrêt expliqué |
| Critère de fin | Preuves vérifiées et essai tracé, ou refus explicite ; aucun succès exigé |
| Étapes | Reproduire la règle stricte, étudier les graphes, vérifier les conditions, conserver le bilan |
| Responsable | Coordinateur pour code, calculs et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02, votes REG-04, trace REG-05 et manifeste de provenance scellés |

La [trace REG-05](TRACER-BUDGET-TRIANGLES.md) montrait que le plafond ne suffit pas à expliquer tous les manques.
Une borne assez grande ne garantissait aucune association sans réutilisation.
Cette étape vérifie cette contrainte avec les liens réellement conservés.
Une preuve mathématique sur ces liens ne transforme pas leur origine géométrique en identification physique indépendante.

## 3. Phase A : prouver ce que permettent les graphes

La règle stricte REG-04 reste inchangée.
Une paire stricte exige un maximum réciproque unique de ligne et de colonne.
Le nouveau diagnostic doit reproduire exactement ces paires avant de poursuivre.

Deux graphes sont ensuite étudiés séparément.
Le premier conserve tous les votes positifs.
Le second conserve les liens atteignant simultanément un maximum de ligne et de colonne, y compris les égalités.
Les égalités deviennent visibles pour le diagnostic ; elles ne remplacent aucune ancienne paire admise.

Pour chaque graphe, le calcul donne un appariement de cardinal maximal et une couverture de sommets de même taille.
Une **couverture de sommets** touche chaque arête par au moins une de ses extrémités.
Ces deux éléments forment un **certificat** : une preuve que le nombre maximal annoncé est exact.
L’appariement prouve que cette taille est possible ; la couverture interdit une taille plus grande.
Le programme vérifie que chaque arête est couverte.

Dans le graphe de maxima, une arête est **essentielle** si tous les appariements de cardinal maximal la contiennent.
Pour la vérifier, le programme retire cette arête puis recalcule le cardinal possible.
Si le cardinal baisse, l’arête est essentielle.
Sinon, un autre témoin de même taille montre qu’elle peut être évitée.
Un **témoin** est un exemple de choix qui prouve une possibilité dans le graphe.
Ce témoin ne constitue pas une nouvelle paire physique admise.

### Lire la borne sans confondre possibilité et preuve

La borne REG-05 compte les centres soutenus avant plafond, séparément de chaque côté.
Le plus petit de ces deux effectifs reste une borne supérieure, pas une garantie.
Le cardinal exact considère aussi les liens et l’interdiction de réutiliser un centre.
Un cardinal suffisant ne garantit toujours ni répartition spatiale, modèle admissible ou identité vraie.
La présence d’égalités peut laisser plusieurs appariements maximaux.

## 4. Phase B : un profil distinct et conditionnel

La phase B n’est autorisée que lorsque toutes ses conditions préalables sont satisfaites.
Le graphe de maxima doit permettre au moins `30` paires et davantage de paires que l’ancienne règle stricte.
Il doit aussi contenir au moins `10` arêtes essentielles.
Un échec à cette porte reste un refus, sans fabrication de liens supplémentaires.

1. Avant tout ajustement, réserver `10` contrôles essentiels selon la règle spatiale REG-03.
2. Vérifier leur présence dans `6` cellules et `4` quadrants.
3. Énumérer les appariements maximaux, avec une limite de `1000` affectations.
4. Si l’énumération est incomplète, conserver l’arrêt sans choisir d’affectation.
5. Pour chaque affectation, ajuster seulement les paires d’apprentissage.
6. Exiger au moins `20` associations d’apprentissage dans le rayon natif de `3` pixels.
7. Comparer uniquement les erreurs d’apprentissage, puis figer l’unique meilleur choix.
8. Après ce gel, évaluer les contrôles avec `fit_controlled` inchangé.
9. Si le contrôle refuse, conserver ce refus sans essayer un autre choix.

Une **affectation** est ici un appariement maximal proposé par le graphe, pas une trajectoire d’objet mobile.
Les contrôles essentiels sont les mêmes dans toutes les affectations.
Leur position ne produit aucun score de choix ou de réglage.
Ils participaient toutefois aux votes et à l’attribution géométrique antérieure.
Cette séparation ne démontre donc ni absence de biais ou identité physique indépendante.

Le score est la **somme des carrés des résidus d’apprentissage**, ou SSE.
Un **résidu** mesure l’écart entre une position mesurée et la position donnée par le modèle.
Élever ces écarts au carré puis les additionner donne la SSE.
Une SSE plus petite indique une meilleure correspondance sur l’apprentissage, sans qualifier les contrôles.
Aucun point n’est retiré pour améliorer ce score.
Les scores sont considérés égaux avec `rtol=atol=1e-12`.
Cette tolérance comptable gère les calculs flottants ; elle n’est pas un nouveau seuil astronomique d’admission.
Une égalité de meilleur score reste un refus de choisir.

Les six portes historiques restent `20` apprentissages, `10` contrôles, médiane ≤ `0.75` pixel, p95 ≤ `1.5` pixel, `6` cellules et `4` quadrants.
La médiane partage les erreurs en deux moitiés. Le p95 situe le niveau atteint par environ `95` % des erreurs.
Le rayon d’association reste `3` pixels.
Le résultat demeure conditionnel aux associations géométriques, même lorsque toutes les portes passent.

## 5. Refaire l’exemple entièrement fictif

**Prérequis.** Utiliser la [copie locale installée](../INSTALL.md), avec son environnement Python.
Les commandes suivantes se lancent depuis la racine du dépôt dans PowerShell.
Le dossier de sortie doit être neuf, sous `local/`.
Le démonstrateur est un exemple de développement, pas une nouvelle commande publique `gar`.
Ses votes et positions sont fictifs ; ils ne constituent pas une photo ou une observation du Seestar.

1. Ouvrir PowerShell à la racine du projet.
2. Si `local/reg06-demo` n’existe pas, exécuter ce bloc.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/vote_feasibility_demo.py --output local/reg06-demo
$LASTEXITCODE
```

3. Vérifier les fichiers conservés dans le dossier neuf.

```powershell
Get-Content -LiteralPath local/reg06-demo/result.json
```

**Résultat attendu.** `result.json` contient `input_kind=synthetic`, les preuves dans `analysis` et le bilan conditionnel dans `trial`.
Le code de sortie attendu est `0` pour cet exemple terminé ; une erreur ne devient pas un succès scientifique.
`truth.json` conserve séparément la réponse fictive, après sauvegarde de `result.json`.
Le programme doit conserver les ambiguïtés et les refus, même si un dessin suggère une association.
Une sortie déjà présente doit être refusée ; ne pas supprimer les anciens résultats pour masquer un essai.
La réponse fictive sert après sauvegarde des résultats, jamais pour choisir une affectation.

### Retrouver les preuves dans le JSON

`analysis.strict_pairs` conserve les paires de la règle stricte.
`analysis.positive_graph` donne le certificat du graphe de votes positifs.
`analysis.mutual_graph.certificate` donne celui des maxima, avec `cardinality`, `witness`, `cover_source` et `cover_reference`.
`essential` conserve les arêtes essentielles et les certificats après retrait.
`alternatives` conserve des témoins qui évitent les autres arêtes du témoin initial.
`unique_maximum` indique si le maximum de ce graphe est unique.
Ces champs ne déclarent aucune identité physique.

`trial.status` conserve la conclusion du profil `training_only_tie_v1`.
`controls_used_for_selection=false` indique que les contrôles ne départagent pas les hypothèses.
`enumeration_complete`, `scores` et `selected_assignment` sont présents lorsque l’étape correspondante a été atteinte.
Un champ absent n’est pas une valeur zéro ou une étape réussie.
`COM01_gate_passed` et `physical_identity_established` restent `false`.
Le rapport réel utilise le schéma `gar-vote-feasibility-1` et conserve les anciens résultats séparément.
`not_analyzed_no_saved_matrix` signifie qu’aucune matrice sauvegardée ne permet cette analyse.
Ce statut ne prouve pas l’absence d’étoile ou de vote physique.
Un exemple accepté ne qualifie pas l’identité des centres réels.

## 6. Préserver les limites du calcul réel

Le calcul réel lit seulement les quatre JSON scellés prévus au plan.
Les empreintes, c’est-à-dire les signatures des fichiers, sont vérifiées avant et après lecture.
Les liens de provenance doivent être cohérents ; une différence arrête l’essai.
Chaque JSON reste limité à `4` Mio et les sorties privées utilisent un dossier neuf sans lien.
La garde conserve `600` secondes et un processus inférieur à `4` Gio.
Elle exige une RAM libre supérieure à `1` Gio et plus de `3` Gio de disque libre.

Les votes, positions mesurées, référence, plafonds et résultats historiques restent conservés.
Les limites `80` centres et `1000` correspondances de triangles REG-04 restent inchangées.
Le plafond `1000` des affectations est une autre limite, propre à l’énumération de phase B.
Ces deux limites portent sur des objets différents et ne s’additionnent pas.
Aucun FITS, USB, nouveau détecteur, trajet, catalogue externe ou traitement COM-01 n’entre dans ce lot.
Les données ont déjà été examinées : le résultat reste exploratoire.
Les détails réels, coordonnées, identifiants et rapports restent privés.

## 7. Dépanner sans forcer un résultat

| Symptôme | Action et résultat vérifiable |
|---|---|
| Paires strictes différentes | Conserver l’arrêt, sans corriger les votes historiques |
| Couverture ou cardinal incohérent | Garder l’échec du certificat |
| Cardinal trop petit | Conserver l’impossibilité dans ce graphe, sans fabriquer de paire |
| Arêtes essentielles insuffisantes | Garder la phase B fermée |
| Répartition des contrôles insuffisante | Conserver le refus avant ajustement |
| Énumération tronquée | Ne choisir aucune affectation |
| Meilleures SSE égales | Conserver l’ambiguïté, sans utiliser les contrôles pour départager |
| Modèle final refusé | Garder le refus, sans second essai d’affectation |
| Dossier de sortie existant | Choisir un autre dossier neuf pour un exercice autorisé |
| Étoile dessinée apparemment correspondante | Distinguer intuition visuelle et preuve d’identité indépendante |

## 8. Bilan du 1er janvier 2027

**Certificats livrés ; essai conditionnel réel non déclenché.** Les `145` tests ciblés passent.
Les sources sont publiées au commit `64656fc` avant calcul réel.
Un oracle exhaustif compare les `512` graphes possibles de taille `3 × 3`.
Les tests vérifient les certificats, l’essentialité, les contrôles exclus du choix et les refus sans autre essai.
Ils conservent aussi les arrêts sur égalité de score ou énumération incomplète.

### Exemple entièrement fictif

L’exemple conserve `29` paires strictes ; le cardinal du graphe de maxima atteint `30`.
Il contient `29` arêtes essentielles mais son appariement maximal n’est pas unique.
Les `2` affectations maximales sont entièrement énumérées avant sélection.
Le choix sur apprentissage seul retrouve la bonne arête fictive, sans recevoir la réponse.
Le modèle atteint `accepted_conditional_on_pairs` avec les contrôles fixés avant ajustement.
Ce résultat ne prouve aucune identité physique réelle ou absence de biais.
Les tests perturbent aussi les contrôles sans modifier le choix des affectations.

### Bilan réel général

Les certificats sont livrés et les paires strictes reproduites exactement.
Dans tous les graphes positifs conservés analysés, le cardinal maximal égale le nombre de paires strictes déjà retenues.
Résoudre autrement les seules égalités ne peut donc pas augmenter la capacité de ces graphes actuels.
Les graphes de maxima sont uniques au niveau du graphe ; cela n’établit aucune nouvelle identité physique.
L’ambiguïté locale précédente ne fournit aucune paire supplémentaire sans réutilisation d’un centre.

Les comparaisons refusées restent sous les minima requis, même dans le graphe positif.
Le profil distinct conserve `not_needed_or_ineligible` : aucun choix réel d’hypothèse ou nouvel ajustement n’est effectué.
Le modèle conditionnel antérieur et les refus restent conservés.
Ce bilan ne dit rien sur une étoile absente du ciel ou sur des liens non conservés.

Les quatre JSON restent intacts et l’essai termine sous garde.
Aucun FITS, USB, réseau d’analyse ou nouveau paramètre après résultat n’est utilisé.
Les effectifs réels précis, époques, indices, coordonnées et graphes restent privés.
COM-01 n’est pas exécuté et aucune récupération naturelle n’est qualifiée.

### Suite proposée, non exécutée

`REG-07` est proposé pour établir la capacité exacte du graphe compatible avant plafond.
REG-05 ne donnait à cette étape qu’une borne marginale, pas les contraintes de tous les liens.
Aucun nouvel essai, changement de plafond ou répartition n’est lancé avant cette preuve.
Le [suivi courant](../ROADMAP.md) conserve cette proposition et les critères du prochain contrat.
