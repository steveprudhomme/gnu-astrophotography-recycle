# Ajouter des explications FR/EN au code

[English version](en/REVUE-CODE-BILINGUE.md).

**But.** Comprendre les explications ajoutées et les vérifications qui protègent les calculs.
Cette étape utilise des sources publiques et des tests fictifs. Elle n'analyse aucune nouvelle observation.
Le [glossaire bilingue](BILINGUISME.md) et le [guide de rédaction](REDACTION-ACCESSIBLE.md) restent les références du projet.
L'objectif dès 10 ans guide les explications ; aucun niveau scolaire ou essai enfant n'est certifié.

## 1. Distinguer texte et instructions

Une **instruction** demande une action à Python, par exemple calculer un nombre.
Un **commentaire** commence par `#` et explique le code.
Une **docstring** est un texte placé au début d'un module, d'une classe ou d'une fonction.
Python et les outils peuvent afficher cette docstring.

```python
def double(nombre):
    """FR : Doubler un nombre. EN: Double a number."""
    # FR : Conserver la multiplication originale.
    # EN: Keep the original multiplication.
    return 2 * nombre
```

**Lire l'exemple.** Le calcul est `2 * nombre`. Les deux langues décrivent la même action.
Cet exemple est fictif ; il n'est pas un nouveau détecteur ou un test scientifique.
Une bonne explication donne aussi les unités, les hypothèses et les erreurs possibles lorsqu'elles sont utiles.

![Schéma fictif bilingue : mêmes instructions après comparaison, mais empreinte différente et ancienne reprise à conserver](images/schema-revue-code-bilingue.svg)

**Description sans image.** Les sources sont sauvegardées avant le travail.
Après ajout des commentaires, on compare leurs instructions et on relit les textes.
L'empreinte du fichier change malgré des instructions conservées.
La correction du registre et la version sont vérifiées séparément : ce sont des changements intentionnels.
Ce dessin n'est ni une capture d'écran, ni une observation.

## 2. Conserver une preuve de structure

Un **AST** est l'arbre des instructions reconnu par l'analyseur de Python.
Il permet de comparer les instructions malgré des commentaires ou une présentation différents.
Pour ce lot, la comparaison retire seulement les docstrings.
Elle garde imports, conditions, appels, constantes, messages affichés et ordre des opérations.

| Changement | Vérification |
|---|---|
| Commentaires et docstrings seuls | AST identiques après retrait des docstrings, puis relecture FR/EN. |
| Version du paquet | Changement déclaré dans VERSION, pyproject.toml et gar.__version__. |
| Validation du registre | Tests rouges avant correction, puis tests réussis ; changement distinct. |

Un AST égal ne prouve pas toute équivalence observable.
`__doc__`, l'aide construite depuis une docstring et les empreintes peuvent changer.
Les tests et la relecture complètent la comparaison. Ils ne certifient pas une performance astronomique.
Le [relevé structurel du lot](i18n/review-code-lot1.json) donne les fichiers et empreintes, sans donnée d'observation.

## 3. Retrouver les explications dans le projet

| Famille | Ce que les explications précisent |
|---|---|
| Inventaire et copies | Lecture d'octets, en-têtes, sélection explicite, empreintes et originaux préservés. |
| Temps et WCS | Déclarations, unités, inconnues, contrôles numériques et absence de qualification implicite. |
| Recalage et étoiles | Repères natifs, transformations, étoiles réservées, résidus et limites. |
| Recherche de mobiles | Détection, hypothèses de trajet, domaine de vitesse, plafonds et critères figés. |
| Rapports et galerie | Mesures conservées, contraste pour affichage, coordonnées, échappement du texte et médias différés. |
| CLI et helpers | Choix de commande, entrées refusées, budgets en octets et provenance exacte. |

Les chaînes affichées restent inchangées dans le lot de commentaires.
La traduction de toute l'interface et des anciens tutoriels est un chantier distinct.
Les exemples et tests devront aussi être expliqués progressivement : ce lot ne les déclare pas tous révisés.

### Quatre moteurs conservés à l'octet près

Des recettes vérifient aussi les octets de `registration.py`, `moving.py`, `moving_reports.py` et `slow_moving.py`.
La première suite a refusé leurs nouvelles empreintes, même avec des instructions identiques.
Les originaux sont donc conservés exactement ; les empreintes des recettes ne sont pas remplacées.
Leurs [copies de lecture bilingues](code-bilingue/README.md) expliquent le code sans être importées par l'application.
Ne pas exécuter ces copies ou les replacer sur les originaux. L'index conserve les preuves de correspondance.
Les autres fichiers attribués reçoivent leurs explications directement, avec comparaison de structure.

## 4. Comprendre le correctif du registre

Le **registre privé** est un JSON qui nomme les racines supplémentaires choisies par le mainteneur.
La version précédente supposait que ce JSON était un objet.
Une liste comme `[]` ou une valeur `null` pouvait provoquer une erreur Python non maîtrisée.

La préversion `0.17.0-alpha.2` exige un objet et une liste de chemins non vides.
Elle accepte UTF-8 avec ou sans **BOM**, un repère d'encodage placé au début de certains fichiers.
Une liste contenant une entrée invalide est refusée entièrement.
Les destinations et la résolution relative existantes restent conservées ; aucun registre utilisateur n'est réécrit.
Préférer des chemins absolus explicites pour éviter une interprétation relative au dossier courant.

## 5. Refaire l'erreur sur un exemple isolé

Suivre d'abord [l'installation](../INSTALL.md) de cette préversion.
Ouvrir PowerShell dans le dossier principal du projet :

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
& $python -m gar --version
```

**Résultat attendu.** `0.17.0a2` ou `0.17.0a3` pour cet exercice. La correction du registre est conservée dans les deux préversions. Si une version plus ancienne apparaît, terminer sa mise à jour.
Le programme n'ouvre aucune observation pour afficher la version.

Créer un nouveau dossier d'exercice. Son petit registre fictif ne remplace pas celui du projet :

```powershell
$exercise = Join-Path $projectRoot 'local\atelier-registre-01'
New-Item -ItemType Directory -Path (Join-Path $exercise 'local') -ErrorAction Stop
$fakeRegistry = Join-Path $exercise 'local\private-workspaces.json'
'[]' | Set-Content -LiteralPath $fakeRegistry -Encoding utf8
$extra = Join-Path $exercise 'extra'
```

Si ce dossier existe, choisir `atelier-registre-02`. Conserver les anciens résultats.
La liste vide est volontairement du mauvais type : le registre demande un objet JSON.

```powershell
Push-Location -LiteralPath $exercise
try {
    & $python -m gar archive-gallery (Join-Path $extra 'survey.json') --output (Join-Path $extra 'gallery') --local-root $extra
    $LASTEXITCODE
} finally {
    Pop-Location
}
```

**Résultat attendu.** Un message indique que le registre doit être un objet JSON. Le code est `1`.
Il n'y a pas de trace Python non maîtrisée. Le refus intervient avant la lecture du rapport inexistant.
Aucun FITS ou fichier d'observation n'est nécessaire à cet exercice.

Un objet du bon format ressemble à ceci :

```json
{"private_workspace_roots": ["D:/dossier-prive-dedie"]}
```

Cet exemple de format ne crée aucun dossier et ne donne aucune nouvelle autorisation.
L'exercice s'arrête au refus attendu ; ne pas remplacer le vrai registre pour le faire réussir.

## 6. Garder les anciennes reprises

Les écritures `0.17.0-alpha.2` et `0.17.0a2` désignent la même préversion.
L'ancienne `alpha.1` et ses commits restent disponibles dans Git.
Les sources de `src/gar/` participent à la signature des recherches reprises.
Un commentaire modifié peut donc faire refuser une reprise, même si les calculs sont conservés.

Pour un ancien essai, conserver son code exact, ses copies et ses résultats.
Pour utiliser la nouvelle version, choisir une nouvelle sortie plutôt que modifier le point de reprise.
Ne jamais remplacer les anciennes empreintes dans les rapports.
Les calculs et critères historiques restent préservés ; cette livraison n'annonce aucune nouvelle récupération de mobile.

## 7. Bilan vérifié de ce lot

Depuis le commit propre `67ad1d1`, 1 079 tests passent en 349,85 s. Quatre avertissements viennent de FITS fictifs volontairement tronqués pour tester les refus.
Le paquet installé hors ligne et les trois blocs PowerShell ci-dessus sont vérifiés dans un nouveau dossier d’exercice.
Les 35 sources Python du paquet correspondent aux sources vérifiées ; les quatre copies de lecture restent hors du paquet exécuté.
Trois revues internes couvrent la conservation du code, le registre et le guide bilingue. Elles ne sont ni une validation scientifique indépendante ni un essai de compréhension enfant.
La revue des exemples/tests et la traduction complète de l’interface restent à faire.

## 8. Lire huit recettes sans les changer

Une **recette** est un programme qui enchaîne des étapes. Le [tableau des copies](code-bilingue/README.md) relie chaque original conservé à sa copie expliquée.
Ce deuxième lot couvre la préparation, un pilote, un atelier fictif et la reproduction satellitaire ciblée.
Il conserve toutes les sources Python exécutées. L’inventaire et la première revue gardent leurs propres commits et comptes.

![Schéma explicatif bilingue : conserver un original, lire ses explications, puis comparer les instructions sans importer la copie](images/schema-recettes-commentees.svg)

**Description sans image.** L’original garde ses instructions et son empreinte. Un second fichier explique son rôle, ses entrées, unités, contrôles et limites.
Un test lit les deux comme du texte Python. Il n’importe ni n’exécute la copie expliquée.
Le dessin ne contient aucune observation ou capture.

1. Ouvrir le tableau et choisir une recette à comprendre.
2. Ouvrir son original et sa copie côte à côte dans l’éditeur ou GitHub.
3. Repérer l’explication du module, puis une fonction.
4. Lire ses explications françaises et anglaises avant de suivre ses branches.
5. Utiliser le guide de la recette originale pour toute exécution autorisée ; la copie de lecture n’est pas un lanceur.

**Petite vérification.** Dans `reproduce_series34.py`, repérer les choix de `phase`.
Quelle branche appelle `prepare` ? Réponse : celle où `args.phase` vaut `prepare`.
Cet exercice est une lecture : ne pas lancer la copie ou télécharger ses références.
La recette originale garde ses conditions distinctes de données et de téléchargements.

Pour vérifier la fidélité depuis le dossier principal après installation :

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Résultat attendu.** 36 paires passent : quatre moteurs et 32 exemples. Ce contrôle compare empreintes et instructions après retrait des docstrings pour la comparaison.
Si une paire échoue, conserver le message et vérifier le commit du dépôt. Ne pas changer les empreintes pour masquer la différence.
Une empreinte est un code calculé depuis les octets d’un fichier. L’AST est la structure des instructions reconnue par Python, expliquée plus haut.
L’index donne le commit source de chaque nouvelle recette, distinct du commit initial des quatre moteurs.
Cette preuve contrôle la fidélité du code écrit. Elle ne démontre ni justesse scientifique, traduction complète de l’interface ou compréhension du lecteur.

## Observer la robustesse de la mesure historique

Le [diagnostic RC-F3/R29-L1](ROBUSTESSE-MESURE-LIGNE.md) isole seulement `line_fit`, après contrôle des octets et de l’AST.
Quatre tableaux fictifs restent fixés. Bruit, statut d’optimisation, coordonnées, signaux et sérialisation sont observés séparément.
Les cas nul et `NaN` ont ici des coordonnées finies, mais des signaux non finis refusés par l’écriture historique stricte.
Le retour contrôlé fini avec `success=False` ne lance pas Powell ; il ne démontre pas un échec réel de cet optimiseur.
Les vingt copies précédentes restent intactes. Les nouvelles explications et tests sont aussi FR/EN ; aucune recette historique ou mesure réelle modifiée.

## Contrôler les poses publiques avec la même fonction

Le [parcours L2](CONTROLE-MESURES-PUBLIEES.md) explique le contrôle des quatre lignes déjà choisies dans les copies publiques autorisées.
Leurs points sont conservés, y compris hors cadre. Les tests restent fictifs et les nouvelles valeurs réelles restent locales.
La lecture Astropy, la fabrique L1 et la fonction historique sont contrôlées ; aucun moteur ou seuil n’est modifié.
Une réussite d’optimisation ne confirme ni objet, identité, horloge ou qualité scientifique.

## Lire les petits ateliers de départ

Huit nouvelles copies FR/EN expliquent comment fabriquer les exemples d’inventaire, séances, copies de travail, WCS, astrométrie, recalage, comparaison Gaia et dates.
Le [tableau des copies](code-bilingue/README.md) relie leurs originaux. Les commentaires distinguent les nombres inventés, les choix de fabrication et les limites.
Le [chapitre 61](TUTORIEL.md#61-comprendre-les-règles-et-lire-un-atelier-fictif) guide la lecture de deux ateliers et le contrôle des 28 paires.
Les copies ne sont ni des modules applicatifs ni des lanceurs. Leur fidélité est contrôlée comme du texte Python, sans exécution.
Les autres exemples et tests poursuivront leur revue par étapes ; aucune promesse de commentaire intégral ou de validité scientifique n’est faite.

## Distinguer fabrication et analyse dans les ateliers

Huit autres copies expliquent les preuves de temps fictives, séries, pilote, mobiles, fonds lents et traces du détecteur.
Les unités, temps déclarés et réponses de fabrication sont décrits avec leurs limites. Certains générateurs de fonds lents appellent aussi une préparation de recalage/recherche : leur copie ne doit pas être lancée pour un simple exercice de lecture.
Le [tableau des 36 paires](code-bilingue/README.md) et le [chapitre 62](TUTORIEL.md#62-lire-un-essai-de-détection-et-vérifier-ses-limites) relient commentaires, guide et contrôle de fidélité.
Les anciens moteurs, exemples, tests et 28 copies précédentes restent intacts. Les questions trouvées gardent une tâche distincte avant toute correction.
