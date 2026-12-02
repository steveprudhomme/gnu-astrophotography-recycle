# Comprendre pourquoi un recalage est refusé

[English version](en/DIAGNOSTIC-RECALAGE-ARCHIVES.md).

**But.** Relire les contrôles déjà enregistrés, sans chercher un autre recalage.
Ce guide utilise seulement des nombres inventés. Il n'ouvre aucun FITS et ne cherche aucun objet.
Les nouveaux diagnostics d'observations restent privés.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) et le [glossaire](BILINGUISME.md) s'appliquent.
L'objectif pédagogique dès 10 ans n'est ni un niveau scolaire certifié ni un essai réalisé avec des enfants.

## 1. Apprendre les mots avec une grille

Une **pose** est une image individuelle. La **référence** est la pose choisie pour comparer les positions.
Le **recalage** décrit une rotation et un déplacement qui placent les étoiles dans un repère commun.
Un **modèle** conserve cette transformation et ses contrôles.

Les **étoiles d'ajustement** servent à calculer le modèle.
Les **étoiles de contrôle réservées** sont mises de côté avant cet ajustement.
Elles servent à vérifier son résultat, sans le régler pour les faire mieux correspondre.
Cette séparation ne constitue pas une étude scientifique indépendante.

Une **cellule** est une case de la grille 3 × 3 qui découpe l'image en neuf zones.
Une cellule est comptée ici lorsqu'elle contient un contrôle associé.
Un **quadrant** est un des quatre quarts de l'image.
Les neuf cellules et les quatre quadrants sont deux découpages différents.
Ils servent à vérifier que les contrôles ne restent pas tous dans un petit coin.

Un **résidu** est la distance entre la position transformée d'une étoile et sa position associée dans la référence.
Il est exprimé ici en **pixels natifs**, les cases de l'image avant réduction pour certains calculs.
Un centre mesuré peut avoir une position entre deux cases ; une distance peut donc être inférieure à un pixel.
Une petite distance relative ne prouve pas une position céleste exacte.

La **médiane** est la valeur centrale des distances classées.
Le **P95** est leur 95e centile : environ 95 % des distances se trouvent en dessous.
Ce n'est pas la distance maximale ni une probabilité de réussite du recalage.

Une **porte** est une comparaison avec une limite fixée.

![Exemple entièrement fictif bilingue : cinq portes passent ; la couverture de cinq cellules sur neuf échoue car six sont requises](images/schema-portes-recalage.svg)

**Description sans image.** Le modèle inventé possède 25 étoiles d'ajustement et 12 de contrôle.
La médiane vaut 0,40 pixel natif et le P95 vaut 0,90.
Quatre quadrants sont couverts, mais seulement cinq cellules sur neuf. Il en faut au moins six.
La porte des cellules échoue. Les cinq autres portes réussissent.
Les X du dessin représentent des cellules occupées, pas des étoiles mesurées ou une photo.

## 2. Lire les six portes conservées

Un **refus** garde la raison pour laquelle le modèle ne passe pas ces contrôles.
Le diagnostic reprend les valeurs de `CRITERIA` dans `src/gar/registration.py`.
Il ne les abaisse pas pour faire réussir un résultat.

| Porte | Règle gelée | Valeur fictive | Lecture |
|---|---|---|---|
| Étoiles d'ajustement associées | Au moins 20 | 25 | Réussie |
| Étoiles de contrôle associées | Au moins 10 | 12 | Réussie |
| Médiane des résidus de contrôle | Au plus 0,75 pixel natif | 0,40 | Réussie |
| P95 des résidus de contrôle | Au plus 1,5 pixel natif | 0,90 | Réussie |
| Cellules occupées par les contrôles | Au moins 6 sur 9 | 5 | Échouée |
| Quadrants occupés par les contrôles | Exactement 4 sur 4 | 4 | Réussie |

Les bornes sont inclusives : 20, 10, 0,75, 1,5, 6 et 4 passent leurs portes respectives.
Toutes les portes doivent réussir pour restituer un passage strict.
Une donnée manquante reste inconnue. Une valeur invalide n'est pas remplacée par zéro.

Le champ `units: native_pixels` déclare l'unité des résidus.
Sans unité exploitable, les portes de distance restent inconnues ou mal formées.
Le diagnostic ne convertit pas des pixels réduits en pixels natifs.

Le bilan compare aussi les empreintes historiques déclarées de `registration.py` et `archive_processing.py` aux sources relues. Une divergence déclarée rend le diagnostic partiel. Des empreintes absentes restent explicitement inconnues : l’exercice fictif peut terminer sans prouver une équivalence historique des sources.

La pose de référence est traitée séparément.
Sa transformation identité sert de repère ; elle ne devient pas un étalonnage indépendant ou six contrôles réussis.

## 3. Préparer un exercice sans image

Suivre d'abord [l'installation](../INSTALL.md) du projet et de son environnement Python.
Ouvrir PowerShell dans le dossier principal du dépôt.
Choisir un dossier neuf :

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$exercise = Join-Path $projectRoot 'local\atelier-recalage-diagnostic-01'
New-Item -ItemType Directory -Path $exercise -ErrorAction Stop
$windowPath = Join-Path $exercise 'window.json'
$surveyPath = Join-Path $exercise 'survey.json'
$output = Join-Path $exercise 'diagnostic'
```

**Si le dossier existe déjà.** Choisir `atelier-recalage-diagnostic-02` et conserver le précédent.
L'exercice crée seulement de petits JSON. Les positions, dates et fichiers d'observation ne sont pas nécessaires.

Le fichier de fenêtre suivant décrit trois modèles fictifs.
`f0` est la référence. `f1` échoue seulement sur les cellules. `f2` possède six cellules et passe les six portes.
Ces JSON sont des entrées d'apprentissage pour ce diagnostic, pas un lot d'images à relancer ou à importer dans la galerie.

```powershell
@'
{
  "window_id": "W-demo",
  "session_id": "S-demo",
  "frame_ids": ["f0", "f1", "f2"],
  "status": "partial",
  "candidates": [],
  "diagnostics": {
    "point": {"status": "unavailable", "reason": "Synthetic registration refusal"}
  },
  "load_preflight": {"status": "accepted"},
  "elapsed_seconds": 0,
  "frames_models": {
    "f0": {"reference_identity": true, "model_usable": true, "units": "native_pixels"},
    "f1": {
      "units": "native_pixels",
      "strict_criteria_passed": false,
      "model_usable": false,
      "metrics": {
        "training": {"matches": 25},
        "control": {
          "matches": 12,
          "median_pixels": 0.4,
          "p95_pixels": 0.9,
          "grid_cells_occupied": 5,
          "quadrants_occupied": 4
        }
      }
    },
    "f2": {
      "units": "native_pixels",
      "strict_criteria_passed": true,
      "model_usable": true,
      "metrics": {
        "training": {"matches": 25},
        "control": {
          "matches": 12,
          "median_pixels": 0.4,
          "p95_pixels": 0.9,
          "grid_cells_occupied": 6,
          "quadrants_occupied": 4
        }
      }
    }
  }
}
'@ | Set-Content -LiteralPath $windowPath -Encoding utf8
$survey = [ordered]@{
    windows = @([ordered]@{
        window_id = 'W-demo'
        session_id = 'S-demo'
        frame_ids = @('f0', 'f1', 'f2')
        result_path = $windowPath
        status = 'partial'
    })
}
$survey | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $surveyPath -Encoding utf8
```

**Résultat attendu.** `survey.json` nomme exactement le fichier `window.json` dans ce même dossier privé.
Le texte anglais dans `reason` est une étiquette fictive conservée dans les deux versions du guide.
Ne pas remplacer ces chemins par des chemins vers un support d'observations.

## 4. Refaire les comparaisons, sans refaire le recalage

```powershell
& $python .\examples\diagnose_archive_registration.py $surveyPath --output $output
$LASTEXITCODE
```

Le premier argument est le chemin du JSON, pas le mot littéral `survey`.
La racine autorisée par défaut est le dossier `local/` du dossier courant.
L'option `--local-root` permet de nommer une racine locale explicitement autorisée ; elle ne permet pas d'ouvrir les originaux.

**Résultat attendu pour cet exercice.** Le programme crée `diagnostic/diagnostic.json` et retourne le code `0`.
Ce zéro signifie que la relecture est complète. Il ne transforme pas le modèle refusé en modèle accepté.
Il n'annonce ni nouveau recalage, ni détection, ni qualification scientifique.

```powershell
$report = Get-Content -LiteralPath (Join-Path $output 'diagnostic.json') -Raw | ConvertFrom-Json
$report | Select-Object diagnostic_complete, inputs_unchanged
$models = $report.windows[0].models
$models | Select-Object frame_id, model_state, computed_strict_criteria_passed, verdict_consistency
$refused = $models | Where-Object frame_id -eq 'f1'
$refused.gates.min_grid_cells
```

**Petite vérification.** Les deux premières valeurs valent `True`.
Pour `f1`, la décision stricte recalculée vaut `False` ; la porte `min_grid_cells` indique `fail`, avec 5 observé et 6 requis.
Pour `f2`, la décision stricte recalculée vaut `True`.
La référence `f0` reste séparée, sans lui inventer des résidus.
Les booléens du fichier d'origine sont comparés au diagnostic, pas corrigés.

| Code | Ce qu'il faut lire |
|---|---|
| `0` | Diagnostic complet ; des modèles peuvent pourtant rester refusés. |
| `2` | Diagnostic partiel ou incohérent : regarder les données absentes et les contradictions conservées. |
| `1` | Erreur globale : lire le message et corriger le chemin ou le format avant un nouvel essai. |

Une sortie déjà présente est refusée. Choisir une nouvelle sortie, sans supprimer l'ancienne.
Un JSON corrompu, un chemin hors de la racine ou un fichier devenu illisible ne prouvent pas une mauvaise image.
Ne pas modifier les métriques ou empreintes pour faire disparaître un refus.

## 5. Comprendre ce que le bilan permet de dire

Le diagnostic refait les comparaisons des six portes à partir des nombres conservés.
Il ne recalcule ni étoiles, ni associations, ni rotation, ni translation, ni candidats.
Une porte échouée explique une décision numérique. Elle n'explique pas automatiquement sa cause physique.
Une porte inconnue signale une preuve manquante, pas une réussite ou un échec inventé.
Un verdict stocké contradictoire reste visible pour une revue logicielle séparée.

Dans le pilote, un modèle refusé peut empêcher les profils ponctuel et diffus de toute la fenêtre.
Cela ne signifie pas que toutes les poses de cette fenêtre sont mauvaises.
Des images peuvent encore servir à un autre usage, comme la recherche de traînées, selon ses règles.
Le modèle `f2` accepté ne suffit donc pas à rendre toute notre fenêtre fictive acceptable.

Les en-têtes, l'horloge, la géométrie céleste absolue et la sensibilité sur de vrais objets restent des questions distinctes.
Pour un vrai essai, utiliser seulement les rapports locaux déjà autorisés et préserver leurs empreintes.
Les noms, dates, coordonnées et nouveaux diagnostics réels restent dans `local/`, hors publication.

Lire aussi [le bilan du pilote](LIRE-BILAN-PILOTE.md), le [contrat de fouille](CONTRAT-FOUILLE-ARCHIVES.md) et le [tutoriel général](TUTORIEL.md).
Ce lot ne modifie aucun seuil ou moteur. Une nouvelle recherche ou un changement de méthode demande son propre plan.
