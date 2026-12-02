# Comprendre les profils non demandés

[English version](en/PROFILS-NON-DEMANDES.md).

**But.** Distinguer une recherche non demandée d’une recherche demandée mais impossible.
Vous comparerez deux appels sur de petites images calculées, sans FITS ni support externe.

**À préparer.** Le projet installé et son environnement Python `.venv`.
Suivre d’abord [l’installation](../INSTALL.md).
Cet exercice vise **0.17.0-alpha.3**, écrit `0.17.0a3` dans Python.
Le parcours vise les débutants dès 10 ans, avec une aide pour installer les outils.
Cet objectif n’est ni un niveau scolaire vérifié ni une certification d’accessibilité.

## 1. Comprendre les quatre états

Une **pose** est une image obtenue pendant une exposition.
Une **fenêtre** est un groupe de poses examiné ensemble.
Un **profil** est une recherche particulière, avec ses propres règles.
Le profil `point` cherche des points mobiles. Le profil `diffuse` cherche des formes étendues mobiles.
Le profil `streak` cherche des traînées : des formes allongées dans une pose.

Le profil `shift_stack` décale et additionne des images suivant une petite liste de déplacements.
Cette recherche séparée demande une activation explicite.
Dans la commande de fouille, l’option est `--shift-stack`.
Dans l’appel Python de cet exercice, elle devient `enable_shift_stack=True`.

| État exact | Explication simple | Conclusion à éviter |
|---|---|---|
| `not_requested` | Ce profil n’a pas été demandé. | « Le logiciel a essayé et échoué. » |
| `unavailable` | Le profil demandé ne peut pas être exécuté ; lire sa raison. | « Aucun objet n’est présent. » |
| `partial` | Une partie du travail ou du domaine prévu reste incomplète ; lire les détails. | « Toute la recherche prévue est terminée. » |
| `complete` | Le travail prévu par ce profil est terminé dans son domaine annoncé. | « Tous les objets possibles sont détectables. » |

Le **domaine** indique ce qui a réellement été cherché, avec ses limites.
Une fenêtre et un profil peuvent avoir des états différents.
Une fenêtre `partial` peut contenir une recherche de traînées `complete`.
Un profil terminé peut produire zéro candidat.
Un **candidat** est une proposition à examiner, pas une découverte confirmée.

![Schéma fictif bilingue : sans temps, le profil séparé reste non demandé s’il est désactivé ; activé, il est indisponible](images/schema-profils-demandes.svg)

**Description sans image.** Deux appels reçoivent les mêmes trois images fictives, sans temps déclarés.
Dans les deux cas, les recherches ponctuelle et diffuse sont indisponibles.
La recherche de traînées peut terminer, car elle n’exige pas de suivi entre les poses.
Sans activation, `shift_stack` reste `not_requested`.
Avec activation, `shift_stack` devient `unavailable` avec une raison liée aux temps.
Le dessin explique des états ; il ne montre aucune observation.

## 2. Comprendre la correction

Certains contrôles arrêtent le traitement avant les recherches entre poses.
Par exemple, des temps manquent ou le **recalage** est refusé.
Le recalage place les images dans un repère commun à partir des étoiles.

Avant cette correction, ces sorties précoces pouvaient annoncer `shift_stack: unavailable`, même sans demande.
La correction conserve `not_requested` en l’absence de demande dans ces branches.
Si la recherche est demandée, elle reste `unavailable` et conserve la raison du refus.
Les profils ponctuel et diffus conservent leurs refus.

La correction porte sur l’état annoncé.
Elle ne change aucun seuil, calcul de détection, modèle historique ou ancien candidat.
Elle n’ajoute aucun objet dans les images et ne transforme aucun refus en réussite.

## 3. Créer un exercice sans photo

Ouvrir PowerShell dans le dossier du projet, qui contient `pyproject.toml` et `src`.
Exécuter les quatre blocs dans la même fenêtre PowerShell.
Une **variable** conserve une valeur, comme le chemin d’un dossier.
Un fichier **JSON** est un texte structuré que le programme et une personne peuvent relire.

Créer un nouveau dossier local, sans résultats précédents.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$exercise = Join-Path $projectRoot 'local\atelier-profils-01'
New-Item -ItemType Directory -Path $exercise -ErrorAction Stop
$script = Join-Path $exercise 'exercise.py'
```

**Résultat attendu.** Le dossier `local\atelier-profils-01` apparaît.
S’il existe déjà, choisir `atelier-profils-02` dans ce premier bloc, puis reprendre depuis ce bloc.
Ne pas supprimer les anciens résultats.
Si `.venv` manque, terminer l’installation avant de continuer.

Créer le programme de l’exercice.
La première ligne `@'` ouvre un texte PowerShell ; la ligne `'@` le ferme.
Copier tout le bloc, y compris ces deux lignes.

```powershell
@'
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Comparer deux demandes sur des tableaux fictifs, sans observation.
EN: Compare two requests on fictional arrays, without observations.
"""
from pathlib import Path
import json
import numpy as np
import gar
from gar.archive_processing import process_window

if gar.__version__ != "0.17.0a3":
    raise RuntimeError("Expected project version 0.17.0a3")

# FR : La graine fixe reproduit les nombres ; aucune horloge réelle n’est fournie.
# EN: The fixed seed reproduces numbers; no real observation clock is supplied.
rng = np.random.default_rng(20261202)
images = [1000.0 + rng.normal(0.0, 2.0, (64, 64)) for _ in range(3)]
frame_ids = ["demo-0", "demo-1", "demo-2"]
results = {}
for requested, name in [(False, "disabled"), (True, "enabled")]:
    result = process_window(images, None, frame_ids,
                            enable_shift_stack=requested)
    states = {key: value["status"]
              for key, value in result["diagnostics"].items()}
    expected = {"streak": "complete", "point": "unavailable",
                "diffuse": "unavailable",
                "shift_stack": "unavailable" if requested else "not_requested"}
    if (states != expected or result["status"] != "partial"
            or result["candidates"] or result["frames_models"]):
        raise RuntimeError(f"Unexpected fictional result: {name}: {states}")
    results[name] = result

for name, result in results.items():
    destination = Path(__file__).resolve().parent / f"{name}.json"
    # FR : Le mode x conserve tout résultat existant. EN: Mode x preserves existing results.
    with destination.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, ensure_ascii=False, allow_nan=False)
    print(name, result["status"], len(result["candidates"]))
'@ | Set-Content -LiteralPath $script -Encoding utf8
```

**Ce que le programme prépare.** Il crée trois tableaux de 64 lignes et 64 colonnes.
Un **tableau** range des nombres ; chaque nombre joue ici le rôle d’un pixel.
Le fond vaut environ 1000 unités numériques. Un petit bruit calculé varie autour de ce fond.
Ce ne sont ni des mesures de capteur ni une luminosité étalonnée.
La graine `20261202` fixe le tirage pour refaire le même exemple dans l’environnement prévu.
Aucune étoile, traînée ou trajectoire n’est ajoutée.

L’argument `None` signifie « aucun temps fourni ».
Le programme appelle la même fonction deux fois sur les mêmes tableaux.
Il active seulement le profil séparé au second appel.
Faute de temps utilisables, il n’atteint pas le calcul du recalage.
La recherche de traînées s’exécute néanmoins sur ces tableaux fictifs.
Cet exercice fait donc un petit calcul ; il ne relit pas seulement d’anciens états.

Le programme vérifie les résultats attendus avant d’écrire deux rapports JSON.
Il refuse de remplacer un JSON existant.
Si sa version attendue manque, revenir à la version du projet prévue pour cet exercice.
Ne pas retirer ce contrôle pour faire passer une ancienne version.

## 4. Exécuter puis lire

Lancer le programme et afficher son code de sortie.
Un **code de sortie** est un nombre qui indique si le programme s’est terminé normalement.

```powershell
& $python $script
$LASTEXITCODE
```

**Résultat attendu.** Les lignes indiquent `disabled partial 0`, puis `enabled partial 0`.
Le dernier nombre affiché est le code `0`.
Les noms signifient « désactivé » et « activé ».
Chaque ligne donne ensuite l’état de la fenêtre et son nombre de candidats.
Ce code `0` valide les vérifications de cet exercice ; il n’accepte pas les profils indisponibles.

Lire les états et leurs raisons dans les deux rapports.

```powershell
foreach ($name in @('disabled', 'enabled')) {
    $path = Join-Path $exercise ($name + '.json')
    $report = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
    Write-Output $name
    $report.diagnostics.PSObject.Properties | ForEach-Object {
        [pscustomobject]@{
            profile = $_.Name
            status = $_.Value.status
            reason = $_.Value.reason
        }
    } | Format-Table -Wrap -AutoSize
}
```

| Profil | `disabled.json` | `enabled.json` |
|---|---|---|
| `streak` | `complete` | `complete` |
| `point` | `unavailable` | `unavailable` |
| `diffuse` | `unavailable` | `unavailable` |
| `shift_stack` | `not_requested` | `unavailable` |

Dans le premier rapport, la raison de `shift_stack` demande une activation explicite.
Dans le second, sa raison indique qu’il faut au moins trois temps déclarés utilisables.
Les profils ponctuel et diffus donnent aussi cette raison temporelle.
Les raisons de l’application peuvent rester en français dans le guide anglais.
Une raison vide pour un profil terminé n’est pas un résultat manquant à inventer.

**Petite vérification.** Expliquer avec vos mots pourquoi les deux fenêtres restent `partial`.
Réponse : les traînées sont traitées, mais les recherches entre poses manquent de temps utilisables.
Le profil séparé n’a été demandé que dans le second appel.

## 5. Résoudre un problème sans effacer les preuves

| Problème | Action utile |
|---|---|
| Python ou un module manque. | Vérifier `.venv` et reprendre le guide d’installation. |
| `Expected project version 0.17.0a3` apparaît. | Vérifier la version installée et celle du projet utilisé. |
| `Unexpected fictional result` apparaît. | Conserver le message ; vérifier la version et transmettre l’écart au mainteneur. |
| Un JSON existe déjà. | Refaire les quatre blocs avec un nouveau dossier local. |
| Le code de sortie n’est pas `0`. | Lire l’erreur avant de lire les rapports ; des fichiers peuvent être absents. |

Ne pas modifier les états, les raisons ou les paramètres pour obtenir la table attendue.
Une erreur d’écriture peut laisser un seul rapport ; ne pas le présenter comme un exercice complet.

## 6. Garder les limites et les anciens rapports

Ce petit exemple vérifie une branche sans temps, pas toutes les situations de recalage refusé.
Les branches de recalage refusé demandent des tests séparés ; cet exercice ne les remplace pas.
Aucun résultat sur un vrai objet ou une image Seestar n’est établi ici.
Zéro candidat sur du bruit fictif ne mesure pas la capacité à retrouver un objet mobile.
Les règles d’horloge, d’astrométrie et de confirmation scientifique restent distinctes.

Ne pas réécrire les anciens rapports pour y changer `unavailable` en `not_requested`.
Une **reprise** réutilise des résultats dont les entrées, paramètres et sources correspondent.
La correction modifie les sources : une ancienne signature de reprise peut donc être refusée.
Garder les anciens rapports avec leur code et leurs preuves ; utiliser une nouvelle sortie pour la version corrigée.

Lire aussi [le bilan du pilote](LIRE-BILAN-PILOTE.md), [les refus de recalage](DIAGNOSTIC-RECALAGE-ARCHIVES.md)
et [le tutoriel général](TUTORIEL.md).
