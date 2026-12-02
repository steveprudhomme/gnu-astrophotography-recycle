# Comprendre les passages courts

[English version](en/PASSAGES-COURTS.md)

**Actualisation C5.** Le diagnostic est maintenant intégré au [pilote complet](CONTRAT-FOUILLE-ARCHIVES.md).
Les mentions du patch et de la version préparatoire ci-dessous conservent l'historique C4.

Ce guide R29-C4 explique une limite conservée du profil expérimental. Il vise les personnes débutantes, dès 10 ans.
Il suit les [règles de rédaction accessible](REDACTION-ACCESSIBLE.md), sans niveau scolaire certifié, essai avec un enfant ou conformité complète revendiquée.

## 1. Comprendre le cas

Une **fenêtre** regroupe plusieurs poses. Une **pose** est une image d'exposition.
Une **détection** est une position repérée dans une image. Elle peut aussi être du bruit ou une étoile.
Une **amorce** est une paire de positions utilisée pour proposer un mouvement.
Le profil exige ensuite d'autres contrôles. Une amorce n'est pas une identification.

Notre exemple fictif contient six poses aux temps 0, 10, 20, 30, 40 et 100 secondes.
Un point apparaît seulement dans les trois premières poses. Il se déplace de deux pixels en vingt secondes.
Un **pixel** est une case de l'image. Ces secondes sont déclarées, sans qualification d'une horloge réelle.

![Schéma bilingue fictif : détections à 0, 10 et 20 secondes dans une fenêtre de 100 secondes ; la paire minimale exige 50 secondes](images/schema-passages-courts.svg)

**Lire sans image.** La fenêtre dure 100 secondes. La règle figée exige une paire séparée d'au moins la moitié : 50 secondes.
Les trois détections couvrent seulement 20 secondes. Aucune paire ne respecte cette règle.
Le moteur ne propose donc aucune hypothèse dans ce cas, même si trois positions existent.
Le dessin explique des temps fictifs ; ce n'est ni une photographie ni une capture d'écran.

## 2. Lire le résultat sans le surestimer

`search_complete=True` signifie que les hypothèses du domaine configuré ont été parcourues.
Cela ne signifie pas que tous les mobiles possibles ont été cherchés ou retrouvés.
Le nouveau champ `temporal_seed_domain` rend cette limite visible.

| Champ | Lecture |
|---|---|
| `minimum_seed_span_seconds` | Durée minimale entre les deux poses d'amorçage. |
| `admissible_seed_frame_pairs` | Paires de poses non vides autorisées par la seule règle temporelle. |
| `temporally_excluded_pairs` | Nombre de ces paires exclues par cette règle. |
| `geometric_hypotheses_not_counted` | Ce diagnostic ne compte pas les combinaisons de positions réellement testées. |

Une paire de poses autorisée peut encore être refusée pour vitesse, forme, nombre de points ou qualité d'ajustement.
Plusieurs détections dans une pose ne deviennent pas plusieurs paires de poses.
Le diagnostic ne mesure ni une probabilité de découverte ni une sensibilité réelle.

## 3. Refaire l'exemple public

Il faut Python 3.12 ou plus récent et une copie du dépôt.
Le [parcours de démarrage](DEMARRER-DE-ZERO.md) explique la préparation.
Cet exercice utilise seulement les outils fournis avec Python, sans FITS, réseau ou USB.

1. Ouvrir le dossier du dépôt.
2. Ouvrir PowerShell dans ce dossier.
3. Exécuter :

```powershell
python examples/check_short_passage_coverage.py
```

Le programme affiche deux diagnostics JSON : un texte avec des champs nommés.

| Cas fictif | Paires permises | Paires exclues |
|---|---|---|
| Passage court : 0, 10, 20 s | `[]` | 3 |
| Cas à la limite : 0, 25, 50 s | `[[0, 2]]` | 2 |

Dans le second cas, la fenêtre dure toujours 100 secondes.
La paire entre les premières et troisièmes poses atteint exactement 50 secondes : elle est permise.
Les indices commencent à zéro. `[0, 2]` désigne la première et la troisième pose.
Le programme termine avec le code `0` si les diagnostics sont attendus.
Il ne recherche pas de positions. Les tests d'intégration locaux exercent séparément le vrai moteur.

**Petite vérification.** Pourquoi le passage court peut-il être manqué alors qu'il apparaît sur trois poses ?
Réponse attendue : aucune paire de ses positions ne couvre les 50 secondes requises.

## 4. Comprendre les erreurs et les limites

Si Python est introuvable, revoir l'installation puis rouvrir PowerShell.
Si l'exemple est introuvable, vérifier le dossier courant et la version du dépôt.
Les temps doivent être finis et strictement croissants. Les effectifs doivent être des entiers positifs ou nuls.
Une entrée invalide provoque un refus explicite, sans observation ou requête externe.

C4 conserve le manque : il ne réduit aucun seuil et n'ajoute pas de nouvelle association.
Un autre fenêtrage ou profil devra avoir son propre plan et sa comparaison.
Le passage court et le cas à la limite sont testés dans les profils point et diffus, avec temps décalés aussi.
Les candidats, scores et nombres d'hypothèses antérieurs sont comparés sur des catalogues fictifs réservés à ce contrôle.
Cette revue interne ne constitue pas une validation scientifique indépendante.

## 5. Portée de la publication

Le diagnostic autonome, ses tests et son exemple sont publics.
Le [patch local](patches/r29-c4-integration.patch) et son [manifeste d'empreintes](patches/r29-c4-integration.json) décrivent deux fichiers du moteur inachevé.
Les fichiers complets de départ ne sont pas encore publics ; la reproduction complète du branchement reste C5.
La version publique reste `0.16.0-alpha.1` et les profils restent gelés.
Les commentaires du nouveau diagnostic sont fournis en français et en anglais ; la généralisation bilingue du projet est planifiée séparément.

Pour une personne ayant déjà préparé l'environnement de tests :

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_time_coverage.py -q
```

La structure, les mots définis, le texte de remplacement et la description de figure suivent les repères du projet.
Le critère WCAG 3.1.5 est AAA ; l'objectif dès 10 ans reste distinct. Le guide conserve CAN-ASC-3.1:2025, les repères québécois en vigueur et actualisés 2027–2028, et Simple French.
