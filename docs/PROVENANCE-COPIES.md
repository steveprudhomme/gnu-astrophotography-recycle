# Savoir de quelle observation vient une copie

[English version](en/PROVENANCE-COPIES.md).

**Actualisation C5.** Le [pilote complet](CONTRAT-FOUILLE-ARCHIVES.md) intègre désormais cette règle et l'option `--source-map`.
Les mentions du branchement local ci-dessous conservent l'état historique de C1 ; aucun ancien patch n'est à appliquer à `0.17`.

Ce guide explique R29-C1. Il vise les personnes débutantes, avec des explications dès 10 ans.
Il applique les [règles de rédaction du projet](REDACTION-ACCESSIBLE.md).
Aucun niveau scolaire vérifié, essai avec un enfant ou audit de conformité n'est annoncé.

## 1. Comprendre le problème

Imagine deux cahiers. Chacun contient une page appelée « dessin 1 ».
Le titre de la page ne suffit pas pour savoir de quel cahier elle vient.
Nos fichiers d'images peuvent aussi porter le même nom dans deux archives différentes.

La **provenance** indique l'origine déclarée d'un fichier.
Une **copie locale** est un fichier placé dans notre dossier de travail.
Un **manifeste** est une liste de fichiers et de renseignements associés.
L'**identifiant source** désigne l'observation dans cette liste.
Cet identifiant est une étiquette : le correctif ne va pas ouvrir ce chemin sur un disque.

![Schéma fictif : une observation attendue dans A ne peut pas être remplacée par une copie venant de B, même avec le même nom](images/schema-provenance-c1.svg)

**Lire sans image.** L'inventaire attend `archive-A/champ/pose.fit`.
Le manifeste des copies propose seulement `archive-B/champ/pose.fit`.
La fin du nom est identique. L'origine est différente : cette copie n'est pas autorisée pour l'observation attendue.
Le dessin explique une règle. Ce n'est ni une photo du Seestar ni une capture d'écran.

## 2. Appliquer trois règles simples

1. Un identifiant complet connu doit correspondre exactement à celui du manifeste des copies.
2. Un ancien chemin relatif peut correspondre à un identifiant relatif exactement identique.
3. Sinon, il faut une table explicite de provenance. Le programme ne devine pas l'archive à partir de la fin du nom.

Un **chemin relatif** commence dans un dossier déjà désigné, par exemple `champ/pose.fit`.
Il ne contient pas le nom du disque ou la racine complète de l'archive.
Une **table explicite** relie ce chemin à un identifiant déclaré :

```json
{
  "champ/pose.fit": "Z:/archive-A/champ/pose.fit"
}
```

Ces noms sont inventés. Le disque `Z:` de l'exemple n'est ni lu ni nécessaire.
La table doit venir d'une provenance connue. L'inventer au hasard reproduirait le problème.
Elle ne peut pas remplacer un identifiant complet déjà présent dans l'inventaire.

La comparaison suit la convention Windows du projet : majuscules et minuscules sont équivalentes.
Les séparateurs `/` et `\` sont aussi équivalents. Ce choix ne définit pas une règle générale pour tous les systèmes de fichiers.
Les segments `.` et `..` sont refusés pour éviter une interprétation différente du même identifiant.

## 3. Refaire l'exemple sans vraie image

Il faut une copie du dépôt et Python 3.12 ou plus récent.
Le [parcours de démarrage](DEMARRER-DE-ZERO.md) explique comment préparer ces outils.
L'exemple ci-dessous utilise seulement les outils fournis avec Python.
Il ne demande ni FITS, ni connexion astronomique, ni accès USB.

1. Ouvrir le dossier du dépôt.
2. Ouvrir PowerShell dans ce dossier.
3. Exécuter cette commande :

```powershell
python examples/check_archive_provenance.py
```

Le programme affiche trois décisions au format JSON.
Le **JSON** est un texte organisé avec des noms de champs et leurs valeurs.
Lire les champs `case`, `status`, `reason` et `source_identifier`.

| Cas fictif | Valeur de `status` attendue | Ce que cela signifie |
|---|---|---|
| `autre_archive_refusee` | `unavailable` | La copie de l'origine attendue n'est pas disponible. Celle d'une autre archive n'est pas substituée. |
| `ancien_chemin_non_devine` | `refused` | Il manque une déclaration permettant de choisir l'origine. |
| `correspondance_declaree` | `matched` | La table désigne un identifiant présent dans la liste des copies. |

Le programme termine avec le code `0` si les trois décisions sont celles attendues.
Il ne crée aucun rapport ou image. Les observations fictives sont de simples étiquettes en mémoire.
`matched` signifie seulement « identifiant déclaré trouvé ». Cela ne valide pas une observation scientifique.

**Petite vérification.** Pourquoi la première ligne ne devient-elle pas `matched`, même si le nom `pose.fit` est identique ?
Réponse attendue : le nom ne suffit pas ; la copie proposée vient de l'archive B au lieu de A.

## 4. Comprendre les erreurs

| Message ou motif | Explication | Action utile |
|---|---|---|
| Python introuvable | Le terminal ne trouve pas Python. | Suivre l'installation du parcours de démarrage, puis rouvrir PowerShell. |
| Fichier d'exemple introuvable | Le terminal n'est pas à la racine de cette copie du dépôt, ou la copie est ancienne. | Vérifier le dossier et récupérer la version contenant ce guide. |
| `complete_source_unavailable` | L'identifiant complet attendu n'est pas proposé. | Vérifier le manifeste. Ne pas renommer la copie d'une autre observation pour la faire accepter. |
| `source_mapping_required` | Le chemin relatif ne donne pas assez de provenance. | Préparer une table depuis les archives et manifestes déjà connus. |
| `source_mapping_conflicts_with_identifier` | La table tente de remplacer un identifiant déjà connu. | Corriger la déclaration. Une table ne doit pas masquer cette contradiction. |
| `mapped_source_unavailable` | L'identifiant désigné dans la table n'est pas disponible. | Conserver l'état indisponible et vérifier la liste des copies. |
| `invalid_source_identifier` | L'identifiant est vide, de mauvais type ou contient un segment interdit. | Corriger le manifeste à partir de sa provenance, sans modifier les originaux. |

Dans le format structuré, chaque chemin de fichier doit être relatif à `input_root`.
Un chemin absolu, un lecteur ajouté ou un segment `..` est refusé avant la lecture des en-têtes.
Cela empêche le fichier de remplacer la racine déclarée de l'inventaire.

## 5. Vérifier la copie en plus de son origine

Une **empreinte SHA-256** est un code calculé à partir des octets du fichier.
Elle aide à vérifier qu'une copie garde son contenu.
Deux contenus identiques peuvent avoir la même empreinte tout en portant des identifiants d'origine différents.
Le correctif garde donc deux contrôles distincts : origine déclarée et intégrité du contenu.

Dans le travail local du lot 29, le bilan garde une décision `copy_provenance` par entrée admissible.
Il indique la méthode, l'identifiant retenu et le motif d'acceptation ou de refus.
La table `source_map` est incluse dans la signature de reprise.
Changer cette table exige une nouvelle sortie : les anciens résultats ne sont pas réutilisés silencieusement.
Les anciennes sorties sont conservées. Ce correctif ne les réécrit pas.

## 6. Savoir ce qui est publié

Le composant `src/gar/archive_provenance.py`, ses tests et l'exemple sont publiés et reproductibles séparément.
Ils ne dépendent pas du détecteur de mobiles encore inachevé.
La version publique reste `0.16.0-alpha.1`, selon [VERSIONING.md](../VERSIONING.md).
La livraison complète du lot `0.17` reste l'étape C5.

Le [patch d'intégration](patches/r29-c1-integration.patch) montre les changements appliqués à `archive_survey.py` et à ses tests locaux.
Son [manifeste d'empreintes](patches/r29-c1-integration.json) identifie les fichiers de départ et d'arrivée.
Ces deux fichiers de départ ne sont pas encore dans `main` : le patch seul ne les reconstitue pas.
L'intégration est vérifiée localement ; sa reproduction publique complète attend C5.
Ne pas appliquer ce patch à une version différente. Ce n'est pas une commande d'analyse des photos.

Pour un développeur ayant déjà l'environnement de tests :

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_provenance.py -q
```

Ces tests utilisent des noms fictifs. Ils couvrent les deux origines, les tables, les entrées invalides et l'exemple isolé.
Les tests d'intégration locaux vérifient aussi qu'une mauvaise copie n'arrive jamais au traitement des pixels.
Une revue interne n'est pas une validation scientifique indépendante.
C2 à C5 et les essais réels restent à faire. Aucun seuil de détection n'est modifié par C1.
