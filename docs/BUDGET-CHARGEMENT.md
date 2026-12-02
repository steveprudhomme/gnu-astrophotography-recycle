# Prévoir la place avant de charger des images

[English version](en/BUDGET-CHARGEMENT.md).

**Actualisation C5.** Le [pilote complet](CONTRAT-FOUILLE-ARCHIVES.md) intègre ce contrôle et l'option `--maximum-load-mib`.
Les mentions du branchement local ci-dessous décrivent C2 avant cette livraison ; les patchs restent des preuves historiques.

Ce guide explique R29-C2 avec des nombres inventés. Il vise les personnes débutantes, dès 10 ans.
Il suit les [règles de rédaction accessible](REDACTION-ACCESSIBLE.md) du projet.
Aucun essai avec un enfant, niveau scolaire certifié ou conformité complète n'est annoncé.

## 1. Comprendre le besoin

Imagine un cartable. Avant de le remplir, on vérifie le nombre de cahiers et la place prévue.
L'ordinateur doit aussi préparer de la place avant de charger des images.
Une **fenêtre** regroupe les poses traitées ensemble. Une **pose** est une image d'exposition.
La **mémoire vive** garde les données pendant le calcul. Elle est différente de l'espace libre du disque.
Un **pixel** est une case de l'image. Un **octet** est une unité de quantité de données.
Un **Mio**, ou mébioctet, vaut 1 048 576 octets. Les Mio servent ici à exprimer le budget.

![Schéma fictif : lire les en-têtes locaux, vérifier les capacités, estimer le chargement, puis accepter ou conserver un refus](images/schema-budget-c2.svg)

**Lire sans image.** Le programme lit d'abord les en-têtes des copies locales.
Un **en-tête** contient des renseignements, dont les dimensions et le format des pixels.
Le programme contrôle ces renseignements et estime la place du chargement.
Il accepte ou refuse avant de demander les tableaux de pixels. Un refus conserve sa raison.
Le dessin est un schéma de méthode. Ce n'est ni une capture d'écran ni une observation du Seestar.

## 2. Connaître les limites fixées

Le processeur natif accepte au plus huit poses et 20 000 000 pixels par pose.
Il demande deux dimensions paires, avec au moins 64 pixels par côté, et une forme commune dans la fenêtre.
Ces limites existaient déjà. C2 les vérifie plus tôt ; il ne change pas les seuils de détection.
Un processeur d'essai peut déclarer des besoins différents. Ses capacités sont enregistrées avec les paramètres.

Le budget de chargement par défaut est **256 Mio**.
Le calcul prévoit huit octets par pixel décodé, même si le fichier utilise moins d'octets pour son stockage.
**Décoder** signifie ici obtenir les valeurs de pixels utilisables par le programme.
Une mise à l'échelle FITS peut agrandir leur représentation en mémoire.
Le calcul ajoute une copie temporaire de la plus grande pose et une réserve de **16 Mio**.
Une **réserve** est une quantité ajoutée pour ne pas compter au plus juste.

```text
estimation = 8 × somme des pixels des poses
           + 8 × pixels de la plus grande pose
           + 16 × 1 048 576 octets
```

Cette formule décrit notre modèle préventif du chargement. Ce n'est pas une mesure du pic réel de mémoire.
Le **pic mémoire** est la plus grande quantité utilisée pendant une exécution.
Un **processus** est un programme pendant son exécution.
Les **bibliothèques** sont des ensembles d'outils utilisés par le programme.
Python, les bibliothèques, la recherche et le système peuvent demander de la mémoire supplémentaire.
Un résultat accepté ne garantit donc pas l'absence de tout manque de mémoire.
Le budget ne représente pas non plus la mémoire actuellement libre sur votre ordinateur.

La limite par pose et le budget cumulé sont deux contrôles distincts.
Une pose sous la limite de pixels peut encore dépasser le budget de chargement.

## 3. Refaire l'exemple sans photo

Il faut Python 3.12 ou plus récent et une copie du dépôt contenant ce guide.
Le [parcours de démarrage](DEMARRER-DE-ZERO.md) explique l'installation et la récupération du projet.
L'exemple utilise seulement les outils fournis avec Python.
Il ne crée ni grande image, ni FITS, ni tableau de pixels.

1. Ouvrir le dossier du dépôt.
2. Ouvrir PowerShell dans ce dossier.
3. Exécuter :

```powershell
python examples/check_archive_load_budget.py
```

Le programme affiche des décisions au format JSON : un texte avec des champs nommés.
Lire `case`, `status`, `reason`, `maximum_load_bytes` et `estimated_loading_bytes`.
Les quantités sont exprimées en octets.

| Cas fictif | Résultat attendu | Pourquoi ? |
|---|---|---|
| `huit_poses` | `accepted` | Huit descriptions de 1 080 × 1 920 pixels donnent environ 158,4 Mio prévus. |
| `neuf_poses` | `refused` | La capacité par défaut est de huit poses. |
| `trop_de_pixels` | `refused` | La pose décrite dépasse 20 000 000 pixels. |
| `budget_cumule` | `refused` | Les poses sont admissibles séparément, mais leur chargement cumulé dépasse 256 Mio. |

Un calcul non terminé peut afficher `null` pour l'estimation.
Cela signifie « estimation non fournie après un premier refus », pas « aucune mémoire nécessaire ».
Le programme termine avec le code `0` si les quatre décisions sont celles attendues.
`accepted` n'indique aucune réussite scientifique : les images n'existent pas dans cet exercice.

**Petite vérification.** Pourquoi peut-on refuser huit poses qui respectent chacune la limite de pixels ?
Réponse attendue : leur place cumulée, la copie temporaire et la réserve peuvent dépasser le budget.

## 4. Lire un refus et agir

| Motif | Explication | Action utile |
|---|---|---|
| `processor_frame_capacity` | Trop de poses pour la capacité déclarée. | Préparer des fenêtres compatibles. Ne pas supprimer silencieusement des poses du bilan. |
| `processor_geometry` | Taille trop petite ou dimensions impaires pour ce processeur. | Conserver le refus et vérifier le choix du processeur. |
| `processor_common_shape` | Les poses n'ont pas la même forme. | Revoir leur regroupement. Ne pas réécrire les FITS pour masquer l'écart. |
| `frame_pixel_limit` | Trop de pixels dans une pose. | Conserver le refus ; une autre méthode exige un plan distinct. |
| `loading_budget_exceeded` | L'estimation dépasse le budget déclaré. | Revoir la taille des fenêtres ou le budget dans un nouvel essai planifié. |
| `unsupported_storage` | Le format déclaré n'appartient pas au modèle. | Conserver le refus. Ne pas le remplacer par une taille supposée. |
| `unsupported_compression` | Le descripteur annonce une compression non couverte. | Préparer séparément un format local pris en charge, après planification. |
| `invalid_descriptor` | Les dimensions ou un renseignement sont invalides. | Revoir le manifeste et les en-têtes, sans modifier les originaux. |

Si Python est introuvable, suivre le parcours d'installation puis rouvrir PowerShell.
Si le fichier d'exemple est introuvable, vérifier le dossier courant et la version du dépôt.
Ne pas augmenter un budget au hasard pour faire disparaître un refus.
La mesure des ressources du traitement complet reste une étape distincte avant généralisation.

## 5. Comprendre le branchement dans le pilote local

Le pilote vérifie d'abord que la fenêtre demandée respecte la capacité du processeur.
Il utilise les copies locales vérifiées. Les chemins des supports originaux ne sont pas ouverts.
Les empreintes lisent les octets des copies en flux ; ce n'est pas un décodage des tableaux de pixels.
Tous les en-têtes d'une fenêtre sont relus avant le premier tableau de pixels.
Le format est revérifié juste avant la lecture de chaque tableau.
La géométrie est aussi vérifiée avant la conversion des tableaux natifs en nombres flottants.

Ce modèle prend en charge les images FITS 2D standard non compressées.
Les enveloppes compressées, les images compressées en tables et les groupes aléatoires ne sont pas décodés par ce chemin.
Un groupe aléatoire est un autre rangement FITS ; ses dimensions ne suffisent pas à estimer son stockage avec cette formule.
Un refus de format pendant la préparation reste une entrée refusée, avec son erreur.
Il ne devient pas une recherche réussie sans candidat.

Le bilan privé garde `load_preflight` : estimation, budget, capacités et motif.
Changer le budget ou les capacités change la signature de reprise.
Cette **signature** est un code calculé à partir des entrées, du programme et des paramètres.
Il faut alors une nouvelle sortie ; les anciens rapports restent conservés.
Les copies doivent rester stables pendant le traitement. Les contrôles d'intégrité existants restent en place.
Une interruption par manque de mémoire reste possible et doit être conservée comme interruption.

## 6. Savoir ce qui est reproductible publiquement

Le composant `src/gar/archive_load_budget.py`, ses tests et l'exemple sont publiés séparément.
Leur reproduction n'exige pas le moteur de fouille inachevé.
Pour une personne ayant déjà préparé l'environnement de tests :

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_load_budget.py -q
```

Le [patch d'intégration C2](patches/r29-c2-integration.patch) montre les changements de quatre fichiers locaux.
Le [manifeste d'empreintes](patches/r29-c2-integration.json) permet d'identifier leurs états de départ et d'arrivée.
Les fichiers complets de départ ne sont pas encore dans `main` : le patch seul ne les reconstitue pas.
Le branchement est vérifié localement ; sa reproduction publique complète reste C5.
Le budget interne `maximum_load_bytes` n'est pas encore une option livrée dans la CLI générale.

La version publique reste `0.16.0-alpha.1`, selon [VERSIONING.md](../VERSIONING.md).
C2 ne change aucune commande ou contrat déjà livré. La cible locale `0.17` reste inachevée.
Aucun nouveau résultat réel, seuil modifié ou accès USB ne fait partie de cette correction.

## 7. Rédaction et vérification

Les termes sont définis avant emploi. Les étapes sont courtes et les résultats attendus sont fournis en texte et en tableau.
Le schéma possède un texte de remplacement et une description voisine.
Ces choix suivent WCAG 2.2, les explications du critère 3.1.5 et CAN-ASC-3.1:2025, selon le guide du projet.
Le critère 3.1.5 est AAA ; l'objectif dès 10 ans reste distinct.
Les repères québécois en vigueur et les versions actualisées 2027–2028 restent distingués dans le guide de rédaction.
Le vocabulaire stable et les phrases actives suivent aussi les principes de Simple French.
Cette revue rédactionnelle ne constitue pas un audit complet ni un essai avec le public cible.
