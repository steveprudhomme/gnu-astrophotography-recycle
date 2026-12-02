# Préparer un petit essai sur ses copies

[English version](en/PREPARER-PILOTE-LOCAL.md).

**But.** Vérifier les copies et les ressources avant une nouvelle recherche.
Un **pilote** est un essai limité qui précède un traitement plus grand.
Cette recette expérimentale prépare les entrées. Elle ne cherche aucun objet.
Le premier exercice utilise seulement les images fictives de l'atelier C5.

Il faut Windows, PowerShell et le [projet installé](../INSTALL.md).
Les commandes partent du dossier principal du projet. Une personne débutante peut demander de l'aide pour l'installation.
La [règle de rédaction](REDACTION-ACCESSIBLE.md) vise une explication dès 10 ans, sans niveau scolaire certifié ou essai enfant revendiqué.

## 1. Comprendre les contrôles

Une **empreinte** est un code calculé depuis le contenu d'un fichier.
Un **manifeste** nomme les copies et leurs empreintes.
Un **en-tête FITS** contient les renseignements placés avant les pixels.
Vérifier l'empreinte lit tous les octets en petites portions. Cela ne décode pas l'image en tableau de pixels.

La recette nomme d'abord un rapport déjà local et conserve son empreinte.
Elle sélectionne une séance complète, avec sa liste exacte de poses et leur ordre.
Chaque pose pointe vers une entrée précise d'un manifeste de copies.
Le programme contrôle cette entrée, le chemin exact de la copie et son empreinte.
Le chemin source reste une étiquette ; il n'est pas ouvert ou recherché.

![Exemple fictif bilingue : dix-huit poses donnent quatre fenêtres de huit ; la dernière partage six poses avec la précédente](images/schema-preparation-pilote.svg)

**Description sans image.** Les fenêtres utilisent les poses 1 à 8, 5 à 12, 9 à 16 et 11 à 18.
Elles démarrent aux indices 0, 4, 8 et 10, car le premier indice vaut zéro.
Le recouvrement courant est de quatre poses. La dernière fenêtre en partage six pour couvrir la fin.
C'est la règle existante, sans nouveau réglage. Ce dessin ne représente aucune observation.
L'atelier ci-dessous contient vingt poses et produit aussi quatre fenêtres ; ses débuts sont 0, 4, 8 et 12.

## 2. Créer un exercice fictif

Le [guide de fouille](FOUILLE-ARCHIVES.md) explique comment les images sont fabriquées.
Choisir un nouveau dossier. Les scripts refusent d'effacer une expérience précédente.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$exercise = Join-Path $projectRoot 'local\atelier-preparation-01'
& $python .\examples\make_archive_demo.py $exercise --run --gallery-limit 1
```

**Résultat attendu.** Deux jeux fictifs apparaissent. Chacun contient vingt FITS, un manifeste et un rapport de fouille.
Cette recherche prépare seulement les données fictives de cet exercice.
Pour les observations, utiliser un rapport et des copies déjà présents ; ne pas lancer une fouille pour préparer cette étape.
Si le dossier existe déjà, choisir `atelier-preparation-02` et conserver l'ancien.

## 3. Figer la sélection avant la préparation

Le fichier de sélection contient le chemin du rapport, son empreinte, le numéro de séance et les identifiants des poses.
**Figer** signifie enregistrer ces choix avant l'essai, pour ne pas les remplacer selon son résultat.
Ici, nous retenons la première séance du jeu de développement fictif :

```powershell
$reportPath = Join-Path $exercise 'development\analysis\survey.json'
$oldReport = Get-Content -LiteralPath $reportPath -Raw | ConvertFrom-Json
$reportHash = (Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$selectionPath = Join-Path $exercise 'selection.json'
$selection = [ordered]@{
    survey_path = $reportPath
    survey_sha256 = $reportHash
    session_ordinal = 1
    frame_ids = @($oldReport.sessions[0].frame_ids)
}
$selection | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $selectionPath -Encoding utf8
```

**Résultat attendu.** `selection.json` possède vingt identifiants, dans l'ordre du rapport.
Le numéro de séance commence à 1. Le tableau PowerShell commence à l'indice 0.
Ne pas remplacer les identifiants par des noms de fichiers qui se ressemblent.

**Petite vérification.** Compter les choix :

```powershell
$selection.frame_ids.Count
```

La réponse attendue est `20`. Le programme refusera une liste raccourcie, inversée ou répétée.

## 4. Préparer sans détecter

```powershell
$prepared = Join-Path $exercise 'prepared'
& $python .\examples\prepare_archive_pilot.py $selectionPath --output $prepared
$LASTEXITCODE
```

La recette vérifie les copies sélectionnées, interprète leurs en-têtes et prépare les fenêtres.
Les FITS restent à leur place ; aucune copie supplémentaire n'est créée.
Les originaux ne sont pas ouverts. Aucune requête astronomique n'est envoyée.

| Fichier créé | Contenu |
|---|---|
| `inventory.json` | Sélection explicite, avec les identifiants source des manifestes. |
| `workset.json` | Références aux copies existantes et à leurs empreintes. |
| `preparation.json` | Décision par pose, contrôles par fenêtre, ressources, intégrité et limites. |

La sélection ne prétend pas constituer un inventaire complet de toutes les archives.
Une empreinte reprise d'une copie ne devient pas une preuve historique indépendante sur l'original.

## 5. Lire les ressources et les refus

Un **Mio** vaut 1 048 576 octets. Un **Gio** vaut 1 073 741 824 octets.
La politique utilise le profil normal, sans recalage faible ou recherche collective.
Les moteurs, paramètres et seuils historiques restent intacts.

| Contrôle fixé | Valeur et limite |
|---|---|
| Fenêtre | Huit poses au maximum ; recouvrement courant de quatre, avec fermeture finale. |
| Chargement estimé | Budget de 256 Mio ; même modèle que C2. |
| Disque de destination | Au moins 3 Gio libres après une provision de sortie de 512 Mio. |
| Mémoire disponible | Au moins le plus grand chargement estimé et 1 Gio supplémentaire. |
| Mesure de mémoire inconnue | Le passage est refusé ; aucune valeur n'est inventée. |

La mesure de mémoire disponible est implémentée ici pour Windows.
Sur un autre système, elle reste inconnue et la recette refuse le passage.
Ces réserves ne mesurent pas le pic mémoire du futur traitement. Elles ne réservent aucune mémoire du système.
Les ressources peuvent changer après la préparation ; il faut les vérifier de nouveau avant l'essai.

```powershell
$check = Get-Content -LiteralPath (Join-Path $prepared 'preparation.json') -Raw | ConvertFrom-Json
$check | Select-Object selected_count, verified_count, session_count, ready_for_separate_pilot_plan
$check.windows.Count
$check.resources
```

**Résultat attendu dans cet exercice.** Vingt choix et vingt copies vérifiées, une séance et quatre fenêtres.
`ready_for_separate_pilot_plan` vaut `true` seulement si les ressources et tous les contrôles passent.
`pixel_arrays_decoded` et `detector_run` restent `false`.

| Code | Action utile |
|---|---|
| `0` | Préparation prête ; lire ses limites, puis planifier séparément l'essai. |
| `2` | Lire `decisions`, `windows`, `input_integrity` et les contrôles de ressources. Conserver les refus. |
| `1` | Corriger la configuration ou le chemin indiqué. Garder l'ancienne sortie et choisir une sortie neuve. |

Une modification tardive d'en-tête ou une copie devenue illisible conserve un refus dans le bilan.
Une coupure système peut encore empêcher son écriture : vérifier que `preparation.json` existe et se lit.
Si le rapport ou un manifeste a changé, ne pas modifier l'empreinte pour contourner le refus.
Examiner la cause et figer une nouvelle sélection justifiée avant de recommencer.

## 6. Passer à la recherche réelle

Une préparation prête autorise seulement la rédaction du prochain plan de pilote.
Elle n'annonce ni candidat, ni sensibilité, ni horloge qualifiée.
Les heures restent déclarées. Les coordonnées en pixels ne suffisent pas à identifier un objet céleste.
Lire le [contrat de fouille](CONTRAT-FOUILLE-ARCHIVES.md) avant tout nouvel essai.

Le bilan réel de R29-06 reste privé, avec sa sélection et ses détails d'observation.
Le projet publie la recette, ses tests fictifs et ce schéma explicatif.
Ne pas publier `local/` ou enregistrer des fichiers sur un support d'origine.
