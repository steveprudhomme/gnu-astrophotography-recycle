# Lire un bilan sans lui faire dire trop

[English version](en/LIRE-BILAN-PILOTE.md).

**But.** Distinguer un travail terminé, une pose traitée et une recherche impossible.
Ce guide utilise seulement un exemple fictif. Les rapports et images réels du pilote restent privés.
Il suit les [règles de rédaction](REDACTION-ACCESSIBLE.md) du projet, sans essai enfant ou certification revendiqué.

Un **bilan** décrit ce que le programme a fait et ce qu'il n'a pas pu faire.
Un **profil** est une méthode de recherche avec des règles fixées.
Une **fenêtre** regroupe quelques poses examinées ensemble.
Le **recalage** place les étoiles de plusieurs poses dans un repère commun.
Un **refus** conserve la raison d'une recherche impossible ou hors limites.

## 1. Lire les trois niveaux

![Schéma fictif bilingue : huit entrées comptées, dont trois analysées, trois partielles, une copie absente et un empilement exclu ; zéro proposition ne prouve pas un ciel vide](images/schema-lecture-bilan.svg)

**Description sans image.** Le registre compte huit entrées.
A, B et C forment une séance de trois poses analysées.
D, E et F forment une autre séance de trois poses partielles : les traînées sont examinées, mais le recalage est refusé.
G n'a pas de copie disponible. H est un empilement hors de ce domaine de poses individuelles.
Zéro candidat peut accompagner ce bilan incomplet. Ce dessin n'est ni une photo, ni une capture d'écran.

| Niveau | Question à poser |
|---|---|
| Exécution | Le programme a-t-il fini, été arrêté ou rencontré une erreur ? |
| Entrées | Chaque ligne est-elle analysée, partielle, indisponible ou hors domaine ? |
| Profils | Quelles recherches ont réellement terminé sur chaque pose ? |

`status: complete` signifie que le programme a fini son parcours.
`all_inventory_records_accounted_for: true` signifie que chaque ligne possède un état.
Ces deux valeurs n'impliquent pas `archive_fully_analysed: true`.
Même une analyse complète reste limitée aux hypothèses configurées.

## 2. Fabriquer un petit bilan à lire

Ouvrir PowerShell dans le dossier du projet. Cet exercice n'ouvre aucun FITS.
Le JSON ci-dessous est un **extrait fictif abrégé**, pas un rapport complet à importer dans la galerie.
Le **JSON** est un format texte qui range des valeurs sous des noms.
Choisir un dossier neuf :

```powershell
$exercise = Join-Path (Get-Location).Path 'local\lecture-bilan-01'
New-Item -ItemType Directory -Path $exercise -ErrorAction Stop
@'
{
  "status": "complete",
  "summary": {
    "inventory_records": 8,
    "inventory_states": {"analysed": 3, "partial": 3, "unavailable": 1, "unsupported": 1},
    "all_inventory_records_accounted_for": true,
    "archive_fully_analysed": false,
    "candidate_count": 0,
    "profile_frame_states": {
      "point": {"complete": 3, "unavailable": 3},
      "diffuse": {"complete": 3, "unavailable": 3},
      "streak": {"complete": 6}
    }
  }
}
'@ | Set-Content -LiteralPath (Join-Path $exercise 'bilan-fictif.json') -Encoding utf8
```

**Résultat attendu.** Le dossier contient un fichier texte JSON. Aucun candidat ou média n'est fabriqué par cet exercice.
Si le dossier existe déjà, choisir `lecture-bilan-02`. Garder les précédents résultats.

```powershell
$check = Get-Content -LiteralPath (Join-Path $exercise 'bilan-fictif.json') -Raw | ConvertFrom-Json
$check.status
$check.summary.inventory_states
$check.summary.archive_fully_analysed
$check.summary.profile_frame_states
```

**Petite vérification.** La somme des quatre états vaut `8`.
La réponse `False` indique que l'archive sélectionnée n'est pas entièrement analysée.
La recherche de traînées couvre six poses ; les points et formes diffuses en couvrent complètement trois.
G et H ne deviennent pas des poses sans mobile : elles n'ont pas été analysées dans ce domaine.

## 3. Lire un vrai rapport local

Après un essai autorisé, remplacer seulement le chemin de cet exemple :

```powershell
$surveyPath = '.\local\mon-essai\survey.json'
$survey = Get-Content -LiteralPath $surveyPath -Raw | ConvertFrom-Json
$survey.summary
$survey.windows | Select-Object window_id, status, error
$survey.summary.profile_frame_states
```

Si le fichier est absent, vérifier la sortie de l'essai et son journal.
Un arrêt peut laisser un point de reprise sans bilan final. Ne pas annoncer alors une analyse complète.
`windows/*.json` conserve les diagnostics détaillés et les refus de chaque fenêtre.
`diagnostics.point.reason` peut expliquer un recalage refusé ; les raisons des autres profils se lisent de la même façon.
Le champ `error` peut être vide pour une fenêtre partielle : lire aussi les diagnostics.

Un profil désactivé ne doit pas être compté comme essayé.
Lire les options enregistrées et le processeur choisi avant d'interpréter un état `unavailable`.
Certaines branches de refus peuvent mentionner aussi le profil collectif désactivé ; cela ne signifie pas qu'il a été lancé.
Les anciens résultats sont conservés ; cette ambiguïté de présentation doit être examinée séparément.

## 4. Comprendre zéro ou beaucoup de propositions

Un **candidat** est une proposition à examiner, pas un objet identifié.
`candidate_count` compte les fiches après regroupement.
`candidate_occurrences` compte les propositions avant ce regroupement entre fenêtres.
Un même signal peut apparaître dans plusieurs fenêtres qui se recouvrent.
Ni ces comptes, ni le score interne ne sont une probabilité de découverte.

Zéro candidat peut signifier qu'aucun signal n'a passé les règles essayées.
Il peut aussi accompagner une recherche ponctuelle impossible, une copie absente ou un passage trop court.
Le [guide des passages courts](PASSAGES-COURTS.md) explique la différence entre domaine parcouru et sensibilité.
Une comète nommée dans `OBJECT` n'est pas automatiquement retrouvée par le programme.

Un recalage refusé interdit ici certaines associations de positions entre images.
La recherche de traînées dans une pose peut cependant terminer sans ce recalage.
Ne pas abaisser les seuils pour transformer cet échec en succès.
Conserver le résultat, diagnostiquer sa cause et publier un nouveau plan avant toute modification.

## 5. Lire la galerie et les ressources

La galerie peut être créée même si aucun candidat n'est proposé.
Elle doit alors expliquer la portée limitée du résultat. Aucun GIF de candidat n'est inventé.
Lorsqu'il existe des fiches, regarder d'abord la planche fixe, puis l'animation si elle est utile.
Vérifier les heures déclarées, positions natives, raisons, profils et empreintes.
Des positions en pixels ne suffisent pas à identifier un objet céleste.

Une **mémoire résidente** est la partie du processus présente en mémoire physique.
Un **processus** est un programme en cours d'exécution.
Elle diffère de l'estimation préventive du chargement et de la mémoire totale de l'ordinateur.
Sous Windows, un lanceur Python peut créer un autre processus interpréteur.
Mesurer seulement le petit lanceur ne mesure pas le calcul.
Le suivi doit identifier le processus réel avant son départ, puis conserver la méthode et ses limites.

Les limites surveillées par échantillonnage ne sont pas des plafonds imposés par le système.
Les gardes Python contre les accès réseau ou sources complètent le confinement applicatif ; ils ne constituent pas un pare-feu système exhaustif.
Un arrêt doit garder son motif et les résultats déjà enregistrés, sans être transformé en réussite.

## 6. Décider la suite

Pour un lot partiel, commencer par les refus qui empêchent le profil souhaité.
Ne pas généraliser une recherche impossible à toute l'archive ou à tous les mobiles.
Un sous-ensemble local ne devient pas une séance complète parce que ses copies sont toutes vérifiées.
Les poses non disponibles restent un manque à documenter.

Le [contrat de fouille](CONTRAT-FOUILLE-ARCHIVES.md) définit les entrées, sorties et codes.
Le [guide de préparation](PREPARER-PILOTE-LOCAL.md) explique les contrôles avant essai.
Le jalon T1 exige encore sa couverture et son contrôle positif naturel, ou un échec de récupération explicitement documenté.
Ce guide de lecture n'annonce aucune découverte ou qualification scientifique.
