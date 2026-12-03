# Examiner une référence avant de mesurer un mouvement

[English version](en/EXAMINER-REFERENCE-GUIDEE.md).

**But.** Examiner une seule pose : voir ses valeurs, repérer les cases trop brillantes et préparer des étoiles de référence.
Cette recette expérimentale T1-S2A ne mesure ni centre de condensation, déplacement, vitesse ou identité.
Le plan `b8274e3` et sa borne de calcul `0a2d98c` précèdent le code `4ac1f1e`.

Imagine une feuille quadrillée. Chaque case contient un nombre.
Si plusieurs cases atteignent une valeur trop haute, elles peuvent cacher la forme précise d’une zone brillante.
Avant une mesure, nous gardons ce problème visible et cherchons des repères autour de cette zone.

Le parcours vise les personnes débutantes, dès 10 ans avec de l’aide pour les outils.
Ce but ne constitue ni essai enfant, niveau scolaire vérifié ou certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.

## 1. Comprendre les mots

| Mot | Sens dans cet exercice |
|---|---|
| Pose | Image individuelle obtenue pendant une exposition |
| Pixel natif | Case de l’image d’origine, avant un changement de taille pour l’affichage |
| ADU | Nombre de l’image décodée selon les conversions déclarées dans le FITS ; ce n’est pas une luminosité calibrée |
| Condensation | Zone plus brillante d’une forme diffuse ; elle ne désigne pas un noyau solide résolu |
| Ouverture | Disque de cases autour d’une position fournie dans le plan |
| Anneau | Bande circulaire entre deux rayons, utilisée ici pour décrire le fond local |
| Médiane | Valeur centrale après classement des nombres |
| Saturation signalée | Présence d’au moins une valeur atteignant le seuil fixé à 65000 ADU |
| Empreinte | Code calculé depuis les octets d’un fichier pour vérifier son intégrité |

Les coordonnées commencent à 0 : `x` augmente vers la droite et `y` vers le bas.
Le centre de la région vient du plan fourni ; le programme ne le mesure pas.
Une image redimensionnée aide à regarder. Les statistiques utilisent les pixels natifs.

## 2. Préparer l’exercice fictif

Préparer les outils selon le [parcours de démarrage](DEMARRER-DE-ZERO.md).
Ouvrir PowerShell à la racine de cette copie du projet.
Choisir un nom de sortie encore inutilisé sous `local/` ; conserver les essais précédents.

1. Créer l’image entièrement inventée.
2. Vérifier que le code affiché vaut `0`.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --make-demo local/reference-guidee
$LASTEXITCODE
```

**Résultat attendu.** Le dossier contient `reference.fit` et `plan.json`.
L’image de 512×512 pixels contient une condensation immobile et huit étoiles inventées.
La graine est `2026120302` ; aucun mobile n’est ajouté.
Le plan fixe le centre `(256, 256)` et le rayon d’exclusion de 72 pixels avant le diagnostic.

Le fichier d’origine de cet exercice reste intact pendant la lecture.
Aucun télescope, support USB ou catalogue en ligne n’est nécessaire.

## 3. Examiner la pose

1. Lancer le diagnostic avec le plan créé.
2. Vérifier le code et garder les fichiers produits.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --plan local/reference-guidee/plan.json --output local/reference-guidee-diagnostic
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` pour cet exercice.
Il signifie que le diagnostic est terminé, sans garantir une future mesure.
Les cinq produits sont `reference.json`, `stars.csv`, `apertures.csv`, `reference.png` et `apertures.png`.

Le programme vérifie le plan, les chemins, les empreintes et l’en-tête avant le décodage.
Il décode une seule pose en lecture seule, puis recontrôle les entrées.
Une donnée privée exige aussi une preuve S1 identifiée par son empreinte.
L’exemple public utilise uniquement son plan fictif.

## 4. Lire les ouvertures et le fond

![Exercice entièrement fictif : six ouvertures autour de la condensation immobile, avec un anneau extérieur pour décrire le fond](images/exemple-ouvertures-guidees.png)

**Lire sans image.** Les six disques ont des rayons de 8, 16, 24, 32, 48 et 64 pixels natifs.
L’anneau va de 80 à 120 pixels, bornes comprises.
Les traits dessinent les zones prévues ; ils ne délimitent pas une comète mesurée.
Cette image est calculée depuis le FITS fictif, sans capture d’écran ou observation réelle.

Pour chaque zone, le rapport conserve les nombres de cases finies, non finies et signalées saturées.
Il donne aussi minimum, maximum, moyenne, médiane et écart-type des valeurs finies.
Une zone tronquée par le bord, non finie ou saturée reçoit un refus explicite.
Ses statistiques et sa raison restent présentes.

Le fond est la médiane de l’anneau, sans suppression de valeurs ou adaptation après résultat.
Un anneau accepté par ces règles peut encore contenir une queue, un gradient ou une autre source.
Le programme ne calcule ni flux de condensation, centre apparent ou incertitude de position.

## 5. Comprendre les repères proposés

![Exercice entièrement fictif : étoiles repérées par lettres et indices, cercle d’exclusion et triangle pour trois futurs points d’ajustement](images/exemple-reference-guidee.png)

**Lire sans image.** Le cercle indique la région d’exclusion fixée dans le plan.
`F` indique les trois futurs points d’ajustement ; `C` indique deux futurs contrôles.
`P` désigne les autres points du catalogue ; leur état reste dans `stars.csv`.
Les lettres complètent les couleurs. Ce dessin n’est pas un modèle ajusté ou un résultat de mouvement.

Le détecteur historique reste inchangé.
Les points situés dans la région sont écartés de la sélection.
Le voisinage de rayon 8 de chaque repère doit rester fini et non saturé.
Un chevauchement de ce voisinage avec la région est signalé séparément.

Avec au moins cinq repères admissibles, le programme choisit le triangle d’aire maximale.
Il réserve ensuite la paire la plus éloignée parmi les autres points.
Les égalités suivent les indices. Aucune réponse de mouvement ne choisit les étoiles.
Une hauteur minimale de 20 pixels prépare la géométrie ; au-delà de 80 repères, cette sélection est refusée sans tronquer le catalogue.

Les positions du centre et du cercle par rapport au triangle ont deux indicateurs distincts.
Une région hors triangle impose une extrapolation dans une future mesure.
`prepared_for_guided_stellar_fit` ne signifie ni modèle ajusté, contrôles indépendants réussis ou anciens critères stricts franchis.

## 6. Comprendre les codes et les erreurs

| Situation | Sens et action |
|---|---|
| Code `0` | Diagnostic terminé ; lire aussi les refus d’ouvertures et de géométrie |
| Code `2` | Bilan partiel écrit ; conserver sa raison et ses produits disponibles |
| Code `1` | Entrée refusée ou erreur globale ; conserver le message et les éventuels produits partiels |
| Sortie déjà présente | Choisir un nom neuf ; ne pas effacer l’ancien essai pour masquer l’erreur |
| Empreinte différente | Arrêter cette lecture et vérifier la provenance de la copie |
| Ressource inconnue ou insuffisante | Préparer l’espace ou la mémoire, puis choisir un nouvel essai |
| Ouverture saturée | Conserver le refus ; ne pas lui attribuer un centre de flux validé |
| Repères insuffisants ou géométrie refusée | Conserver les points et la raison ; aucun modèle n’est fabriqué |

Avant les pixels, la recette estime huit plans float64 par pose, avec un plafond de 256 Mio.
Elle réserve 3 Gio de disque, plus une provision de 512 Mio, et la mémoire estimée plus 1 Gio.
Un Mio vaut 1 048 576 octets ; un Gio vaut 1 024 Mio.
Ces réserves ne sont ni le pic mesuré du processus ni une limite imposée par Windows.

## 7. Refaire la vérification

Lire les indicateurs sans changer les fichiers :

```powershell
$bilan = Get-Content .\local\reference-guidee-diagnostic\reference.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, all_inputs_unchanged, condensation_centroid_measured, motion_measured, stellar_model_fitted, independent_controls_validated
```

**Résultat attendu.** Dans cet exercice, `status` vaut `complete` et les deux premiers booléens affichés valent `True`.
Les quatre indicateurs de mesure et de contrôle valent `False`.
Les huit étoiles, trois rôles `F` et deux rôles `C` décrivent seulement cette image fictive.
Ils ne sont pas une performance mesurée sur une archive réelle.

Depuis la copie propre `4ac1f1e`, les deux suites S1 et S2A passent ensemble : 129 tests, dont 71 nouveaux cas.
Les commandes de création et diagnostic rendent `0`, puis une répétition vers la même sortie rend `1` sans modifier les produits.
Les dépendances préparées sont réutilisées ; aucune installation Windows vierge ou compréhension enfant n’est qualifiée.

## 8. Garder la portée scientifique

Les moteurs, seuils et anciens résultats restent conservés.
Les rapports et médias réels nouveaux restent privés.
Cette étape ne réalise aucune recherche automatique, identification, qualification UTC ou validation de contrôle positif naturel.
Le prochain contrat devra définir une mesure guidée, ses contrôles et ses erreurs avant d’examiner une réserve nouvelle.

**Petite vérification.** Un diagnostic complet avec des étoiles préparées suffit-il à confirmer un mouvement ? Réponse : non.
Il faut encore mesurer, vérifier les repères indépendants et étudier les limites de la méthode.
