# Mesurer les correspondances possibles avant le plafond

[English version](en/CAPACITE-AVANT-PLAFOND.md).

**But.** Vérifier si les liens écartés par le plafond pourraient augmenter le nombre de paires distinctes.
REG-07 relit les catalogues et rapports JSON locaux ; il ne lit aucun FITS.
Il accompagne `0.17.0-alpha.48`, équivalent du paquet `0.17.0a48`.
**État : diagnostic livré ; capacité avant plafond insuffisante pour les comparaisons refusées examinées.**
Aucun modèle ou objet mobile n’est recherché dans cette étape.

Le [plan REG-07 du 1er janvier 2027](../ROADMAP.md#reg-07--capacité-exacte-avant-plafond-1er-janvier-2027) précède le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu et son lien privé ne sont pas redistribués.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) accompagnent ce parcours FR/EN.
L’objectif pédagogique vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant ou niveau scolaire n’est déclaré vérifié.

## 1. Comprendre la question

Imagine deux listes de centres mesurés, une par image.
Un **centre** est une position mesurée ; il ne constitue pas une étoile identifiée.
Un **catalogue** réunit ici des mesures de centres dans un fichier **JSON**, un format de valeurs nommées.
Un lien relie deux centres que les triangles rendent compatibles.
Deux **triangles compatibles** respectent les filtres, les longueurs et l’orientation historiques.
Une **orientation** indique ici le sens de parcours des trois sommets.

Un **vote** est le soutien qu’un couple de triangles apporte à un lien de centres.
Le **plafond** limite à `1000` les correspondances de triangles qui contribuent aux votes opérationnels.
Ces votes opérationnels sont ceux utilisés par les règles d’appariement existantes.
REG-05 avait compté les centres soutenus avant ce plafond, séparément de chaque côté.
Cette **borne marginale** ignore les centres qui partagent un même partenaire.
REG-06 a établi la capacité exacte des liens retenus après le plafond.
REG-07 examine maintenant les liens possibles avant cette sélection, sans modifier la sélection elle-même.

Un **graphe** est un ensemble de points et de liens.
Un point du graphe est un **sommet** ; un lien est une **arête**.
Un **appariement injectif** choisit des liens sans réutiliser aucun centre de chaque côté.
Son **cardinal** est son nombre de liens.
La **capacité exacte** est le plus grand cardinal possible dans ce graphe.

![Schéma de principe entièrement fictif : deux paires après plafond ; davantage de liens avant plafond, mais toujours deux paires possibles](images/capacite-avant-plafond.svg)

**Lire sans image.** Après la sélection fictive, A rejoint X et C rejoint Y : deux paires sont possibles.
Avant cette sélection, B rejoint aussi X, tandis que C peut également rejoindre Z.
Les trois centres sont soutenus de chaque côté, mais A et B partagent X.
Il reste impossible de choisir trois liens sans réutiliser un centre.
Les capacités avant et après valent donc `2`, tandis que la borne marginale avant vaut `3`.
Ce dessin explique une contrainte ; ses nombres ne décrivent aucune photo ou sortie de la démonstration.

## 2. Lire le contrat et les limites

| Champ | Contrat REG-07 |
|---|---|
| Objectif | Compter les correspondances distinctes possibles avant le plafond |
| Entrées | Six JSON locaux scellés : catalogues REG-02 et preuves REG-04, REG-05, REG-06 |
| Livrable | Graphes, certificats et comparaison avant/après, avec arrêt explicite en cas d’écart |
| Critère de fin | Votes et compteurs reproduits ; témoins et couvertures vérifiés |
| Responsable | Coordinateur pour code, calcul et publication ; agent documentaire pour les cinq supports attribués |
| Exclusions | Aucun nouveau vote opérationnel, paire admise, contrôle, ajustement ou objet mobile |

Les `80` premiers centres et la référence restent identiques.
Les filtres historiques des triangles restent actifs.
La distance entre les trois longueurs reste limitée à `2` pixels, avec une orientation identique.
Le calcul compare ensemble les trois longueurs ; il ne pose pas trois limites indépendantes.
Le tas conserve toujours au plus `1000` candidats ; ce **tas** est la structure qui retient les candidats prioritaires.
Aucun nouveau plafond ou seuil scientifique n’est introduit.

Un **modèle de recalage** décrit la rotation et le déplacement permettant de superposer deux images.
L’**apprentissage** calcule le modèle ; les **contrôles** mesurent ensuite ses erreurs sans participer à son calcul.
Les exigences du recalage restent `20` apprentissages et `10` contrôles.
Les limites restent une médiane de `0,75` pixel et un percentile 95 de `1,5` pixel.
Un **percentile 95** est une valeur sous laquelle se trouvent 95 % des erreurs considérées.
Les contrôles doivent couvrir `6` cellules et `4` quadrants ; le rayon historique reste `3` pixels.
REG-07 n’applique aucun nouvel ajustement à ces exigences.

## 3. Construire une preuve sans admettre de paire

Pour chaque couple de triangles compatible, le diagnostic marque ses trois liens dans une matrice booléenne.
Une **matrice booléenne** contient seulement vrai ou faux : le lien existe ou n’existe pas.
Sa taille reste au plus `80 × 80`, soit `6400` cases.
Elle compte la présence de liens, sans créer une nouvelle matrice de votes opérationnels.

Le rejeu conserve parallèlement le tas historique des `1000` candidats.
Les votes, le nombre de candidats et l’état du plafond doivent reproduire REG-04 exactement.
Les incidences avant et après doivent reproduire REG-05.
Une **incidence** compte ici les participations d’un centre aux couples de triangles.
La capacité après plafond doit retrouver le certificat positif REG-06.
Un écart arrête le diagnostic ; aucun résultat historique n’est corrigé pour poursuivre.

Un **certificat** rassemble un appariement témoin et une couverture de sommets de même taille.
Un **témoin** est un choix de liens qui montre que cette taille est possible.
Une **couverture de sommets** touche chaque lien par au moins une extrémité.
Elle empêche tout appariement d’avoir plus de liens que sa propre taille.
L’accord des deux tailles prouve donc la capacité exacte du graphe.

Les liens du graphe après plafond doivent tous appartenir au graphe avant plafond.
Les certificats doivent respecter cette relation : capacité après ≤ capacité avant ≤ borne marginale avant.
Les témoins restent des preuves de graphe, jamais des paires stellaires admises.
Des liens individuellement compatibles ne garantissent pas un modèle géométrique commun.

## 4. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés qui souhaitent lire un diagnostic, sans ouvrir d’image astronomique.
**Prérequis.** Une copie locale du dépôt et l’environnement Python décrit dans [INSTALL.md](../INSTALL.md).
Exécuter les commandes depuis la racine du dépôt, dans PowerShell.
Le dossier de sortie doit être neuf ; les résultats précédents restent conservés.

1. Depuis la racine, lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/precap_capacity_demo.py --output local/reg07-demo
```

**Résultat attendu.** Un dossier `local/reg07-demo` contient `result.json` issu uniquement de géométries fictives.
Le code de sortie attendu est `0` pour une exécution terminée.
Une exécution terminée ne signifie pas qu’un objet physique a été retrouvé.

2. Ouvrir le résultat avec cette commande.

```powershell
Get-Content -LiteralPath local/reg07-demo/result.json
```

**Résultat attendu.** Les cas `translated` et `reflected` permettent de comparer des géométries différentes.
`translated` désigne le cas déplacé ; `reflected` désigne le cas réfléchi, comme dans un miroir.
Un miroir peut conserver les longueurs sans conserver l’orientation.
Le filtre d’orientation reste actif dans les deux cas.
Le fichier décrit des graphes et leurs preuves, sans nouveau modèle ajusté.

3. Comparer les capacités avant et après dans chaque cas.

**Résultat attendu.** La capacité après ne dépasse jamais celle d’avant.
Une capacité identique peut subsister malgré davantage de liens avant plafond.
Aucun nom de cas ne remplace la lecture des valeurs et des limites du rapport.

4. Comparer chaque témoin avec sa couverture de sommets.

**Résultat attendu.** Les tailles sont égales et chaque lien du graphe touche la couverture.
Les sommets du témoin ne sont réutilisés d’aucun côté.
Le [code de démonstration](../examples/precap_capacity_demo.py) et les [tests](../tests/test_precap_capacity.py) restent consultables.
Les mêmes commandes et résultats sont utilisés dans la version anglaise.

### Retrouver les preuves dans le JSON

Dans la démonstration, `cases` conserve les deux cas, chacun avec son `label` et son `diagnosis`.
`diagnosis.before_graph` décrit les liens avant plafond ; `1` indique un lien présent et `0` un lien absent.
`before_certificate` et `after_certificate` donnent chacun `cardinality`, `witness`, `cover_source` et `cover_reference`.
`before_marginal_bound` conserve la borne marginale ; `capacity_gain` mesure la différence de capacité.
`compatible_triangle_pairs` compte les couples compatibles ; `retained_triangle_pairs` compte ceux retenus après plafond.
`cap_hit` indique que le nombre de couples compatibles dépasse le plafond historique.

`votes_reproduced_exactly` et `incidences_reproduced_exactly` doivent être `true` pour un diagnostic terminé.
`after_graph_subset_before` vérifie l’inclusion et `certificates_checked` confirme les contrôles des preuves.
`necessary_count_possible` indique seulement si la capacité avant atteint `required_pairs`, soit `30`.
`decision` conserve `count_possible_not_admitted` ou `insufficient_same_centres_and_compatibility`.
`fit_performed`, `pairing_admitted`, `physical_identity_established` et `COM01_gate_passed` restent `false`.

Le rapport réel utilise le schéma `gar-precap-capacity-1`, avec `epochs` et leur éventuel `diagnosis`.
`not_examined_no_saved_matrix` reste un cas non examiné, pas une capacité nulle.
Les anciens résultats ne sont pas remplacés.
Le fichier `inputs.json` conserve les entrées fictives ; `truth.json` conserve séparément la réponse connue après sauvegarde du diagnostic.
La réponse connue ne sert pas à sélectionner des liens ou un modèle.

## 5. Lire la décision sans dépasser la preuve

| Capacité avant plafond | Conclusion permise |
|---|---|
| Moins de `30` | Cette compatibilité et ces mêmes centres ne suffisent pas pour `20 + 10` paires |
| Au moins `30` | La condition d’effectif reste possible dans le graphe ; aucun modèle n’est autorisé |
| Aucun graphe sauvegardé comparable | Garder le cas non examiné, sans le remplacer par zéro |
| Échec du rejeu ou du certificat | Conserver l’arrêt et son motif |

Une capacité suffisante ne démontre ni identité stellaire, répartition spatiale ou précision du recalage.
Cette étape ne choisit pas une nouvelle manière de distribuer les candidats.
Tout essai supplémentaire exige son propre contrat avant calcul.
COM-01 reste non exécuté ; aucune récupération naturelle ou nouvelle candidature n’est annoncée.

## 6. Préserver les données et les ressources

Le calcul réel utilise seulement les six JSON explicitement prévus dans le plan.
Chaque fichier est limité à `4` Mio ; le manifeste est limité à `1` Mio.
Une **empreinte** est une signature du fichier permettant de vérifier qu’il reste identique.
Les empreintes et les liens de provenance sont contrôlés avant et après le calcul.
Une provenance décrit quels fichiers et quelles sources ont produit un rapport.

Les nouvelles sorties restent privées, dans un dossier neuf sous `local/`, sans lien symbolique ou jonction.
Les graphes, indices, positions, effectifs par pose et chemins réels ne sont pas publiés.
Les anciens résultats et les originaux restent intacts.
Aucun FITS, USB ou réseau d’analyse n’est utilisé.

La garde conserve `600` secondes, un processus inférieur à `4` Gio et une RAM libre supérieure à `1` Gio.
Elle exige plus de `3` Gio de disque libre.
Un manque de ressource conserve un arrêt ; il ne justifie pas de changer le plafond.
Les données réelles ont déjà été examinées : leur bilan reste exploratoire.

## 7. Dépanner par symptôme

| Symptôme | Action et résultat vérifiable |
|---|---|
| Commande Python introuvable | Reprendre l’installation ; vérifier la présence de l’environnement local |
| Dossier de sortie déjà présent | Choisir un autre dossier neuf ; garder les résultats précédents |
| Empreinte ou provenance différente | Conserver l’arrêt ; identifier le fichier différent sans le remplacer |
| Votes ou incidences non reproduits | Garder le refus avant toute interprétation scientifique |
| Taille du témoin différente de la couverture | Conserver l’échec du certificat |
| Plus de liens mais pas plus de paires | Examiner les partenaires partagés ; garder la capacité certifiée |
| Capacité au moins `30` | Conserver la possibilité numérique ; ne pas lancer d’ajustement |
| Capacité inférieure à `30` | Clore cette piste pour les mêmes centres et règles |

## 8. Bilan et vérifications

### Vérification entièrement fictive

La démonstration utilise `35` centres déplacés, puis un triangle de `3` centres réfléchi.
Les positions sont exprimées en pixels natifs, sans image ni mesure astronomique.

| Cas | Capacité avant | Capacité après | Borne marginale avant | Triangles compatibles | Triangles retenus |
|---|---:|---:|---:|---:|---:|
| `translated` | 35 | 35 | 35 | 6374 | 1000 |
| `reflected` | 0 | 0 | 0 | 0 | 0 |

Dans `translated`, le plafond est atteint, mais la capacité ne baisse pas.
Dans `reflected`, les longueurs sont conservées, mais l’orientation interdit le couple de triangles.
Les deux cas conservent `fit_performed=false` et `pairing_admitted=false`.
Ces résultats vérifient le diagnostic fictif ; ils ne prédisent pas le résultat des photos Seestar.

### Bilan réel général

**Diagnostic terminé ; les comparaisons refusées examinées restent insuffisantes avant plafond.** Les `193` tests ciblés passent.
Le plan précède le code ; les sources sont publiées au commit `729d392` avant le calcul réel.
Les votes REG-04, incidences REG-05 et certificats après plafond REG-06 sont reproduits.
Les certificats avant plafond sont vérifiés, sans nouvelle paire admise.

Le plafond fait perdre certaines possibilités, mais une autre répartition ne suffit pas pour ces mêmes centres et règles.
Une borne marginale apparemment suffisante n’était pas réalisable, car des centres partageaient leurs partenaires.
La capacité exacte tient compte de ces collisions ; un simple comptage séparé ne suffisait pas.
Toutes les comparaisons refusées examinées restent sous les `30` paires nécessaires, même avant plafond.
Cette conclusion ferme la piste « répartir autrement les `1000` candidats » pour ces comparaisons.
Elle ne porte pas sur toutes les photos Seestar ou tous les objets présents dans le ciel.

Le graphe associé au modèle conditionnel antérieur satisfait déjà la condition d’effectif.
Aucun nouveau modèle ou contrôle n’est calculé ; les résultats historiques restent intacts.
Les six entrées restent identiques et le calcul termine sous garde.
Aucun FITS, USB ou réseau d’analyse n’est utilisé.
Les comptes précis, poses, indices, coordonnées et graphes réels restent privés.
COM-01 demeure non exécuté ; aucune nouvelle candidature ou récupération naturelle n’est qualifiée.

### Suite proposée, non exécutée

Préparer une sélection de fenêtres ou poses locales mieux pourvues en centres répartis et compatibles.
Une **fenêtre** est ici un groupe de poses proches choisi pour un essai limité.
Toute analyse supplémentaire demande un contrat distinct avant calcul, avec les seuils et plafonds conservés.
Cette sélection n’est pas exécutée dans REG-07 ; aucune paire n’est forcée pour atteindre l’effectif.

Les preuves privées resteront sous `local/`, sans redistribution d’informations d’observation.
Les contrôles logiciels ne constituent pas une validation scientifique indépendante.
Un schéma ou une traduction ne démontre pas une conformité WCAG, un audit ISO ou un essai débutant.

Le [chapitre 113 du tutoriel](TUTORIEL.md#113-mesurer-la-capacité-avant-le-plafond--reg-07) accompagne l’exercice.
Le [suivi courant](../ROADMAP.md) conserve les étapes proposées, exécutées et encore ouvertes.
