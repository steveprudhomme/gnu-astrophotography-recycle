# Préparer de nouveaux repères en gardant l’ancien plan

[English version](en/PREPARER-REPERES-COMMUNS.md).

**But.** Copier un plan fictif, ajouter une piste visuelle et décrire ses pixels sans modifier les choix précédents.
L’application reste à la version `0.17.0-alpha.7` ; aucune commande Python, méthode ou valeur de seuil ne change.
Le [plan T1-S2D-1](../ROADMAP.md#t1-s2d-1--préparer-cinq-repères-communs-sans-nouvel-estimateur) sépare cette préparation d’un futur estimateur.

Imagine une liste de sept endroits à regarder sur huit cartes.
Nous gardons la liste d’origine et ajoutons un huitième endroit dans une copie.
Ajouter un nom ne prouve pas que la même étoile existe à cet endroit sur chaque carte.
**Un plan complet décrit ses choix ; il ne confirme pas leurs identités.**

Ce parcours vise les débutants, dès 10 ans avec de l’aide pour les outils.
Cet objectif reste distinct d’un niveau scolaire vérifié, d’un essai enfant ou d’une certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.

**Exercice vérifié.** Le parcours a terminé avec le code `0` depuis les sources propres `c7595f9`, le 13 décembre 2026.
Les dépendances préparées ont été réutilisées ; seul le chemin de l’interpréteur Python a changé dans les blocs exécutés.
Aucune installation Windows vierge n’a été vérifiée.

## 1. Comprendre les mots et les limites

| Mot | Sens ici |
|---|---|
| Plan | Fichier JSON qui fixe les images, les libellés et les positions avant le diagnostic |
| JSON | Texte qui associe chaque valeur à un nom, parfois dans une liste |
| Libellé | Nom de suivi comme `U3`, sans identité stellaire confirmée |
| Repère commun | Piste que l’on cherche à reconnaître dans plusieurs poses ; cette reconnaissance reste à vérifier |
| Position approximative | Endroit choisi pour regarder, pas un centre mesuré |
| Pixel natif | Case de l’image d’origine, avant agrandissement |
| Empreinte SHA256 | Code calculé depuis les octets pour vérifier leur conservation |
| UTF-8 sans BOM | Écriture du texte sans marque ajoutée au début du fichier |
| Flux | Accès temporaire à un fichier pour écrire ses octets, puis le fermer |

Les coordonnées commencent à `0` ; `x` augmente vers la droite et `y` vers le bas.
Le choix fixe `U3` vaut `(255, 50)` dans chacune des huit poses fictives.
Il vise une étoile dessinée par le générateur près de `(256, 50)`.
Le fichier `truth.json` n’est ni lu ni utilisé pour choisir ces coordonnées.
Ces coordonnées fictives ne doivent pas être copiées dans un plan d’observations réelles.

Les noms `F1`, `F2`, `F3`, `C1` et `C2` restent hérités de la démonstration précédente.
Ils ne deviennent pas des rôles d’ajustement ou de contrôle dans ce diagnostic.
`R1` reste une région de bord ; `R2` reste une condensation saturée fictive.
À l’époque `3`, le choix `C1` reste volontairement non fourni, avec sa raison.
Ajouter `U3` ne répare pas ce choix et ne remplace aucun ancien repère.

## 2. Préparer les outils

Suivre le [guide d’installation](../INSTALL.md) et le [parcours débutant](DEMARRER-DE-ZERO.md) si Python ou PowerShell sont nouveaux.
Ouvrir PowerShell dans le dossier du projet, où se trouvent `.venv/` et `examples/`.
Garder la même session pour les quatre étapes ; les variables y conservent leurs valeurs.
Les blocs utilisent des fonctions disponibles dans Windows PowerShell 5 et PowerShell 7.
Le parcours canonique est vérifié sous PowerShell 7.6.9.
Windows PowerShell 5.1.22621.6133 a aussi réussi après préparation du chemin de modules dans son seul processus.
La première tentative PowerShell 5 ne trouvait pas `Get-FileHash` ; elle reste conservée comme essai interrompu.
Aucune configuration système n’a été modifiée.

Choisir des destinations inexistantes et conserver les essais précédents.
Les gardes S2C exigent 3 Gio disponibles plus 512 Mio de provision disque.
La mémoire disponible doit couvrir l’estimation plus 1 Gio ; l’estimation de huit plans `float64` reste sous 256 Mio.
Ne pas abaisser ces gardes pour faire passer l’exemple.

## 3. Créer l’atelier fictif

1. Exécuter le bloc de création.

```powershell
$ErrorActionPreference = 'Stop'
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-communs-demo
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Preparation failed. / Preparation refusee.' }
```

**À vérifier.** Le dossier `local/reperes-communs-demo` contient `inputs/`, `preparation/` et `plan.json`.
`$LASTEXITCODE` affiche le code précédent ; un refus interrompt le parcours avec `throw`.
La préparation fictive réutilise le détecteur historique ; le diagnostic suivant réutilise seulement le catalogue conservé.
Aucune observation Seestar ou connexion USB n’est nécessaire.

## 4. Copier le plan et ajouter U3

2. Exécuter le bloc de copie.

```powershell
$sourcePlan = '.\local\reperes-communs-demo\plan.json'
$nouveauPlan = Join-Path (Get-Location).Path 'local/reperes-communs-plan.json'
if (Test-Path -LiteralPath $nouveauPlan) { throw 'Plan exists. / Plan existant.' }
$empreinteInitiale = (Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash
$plan = Get-Content -LiteralPath $sourcePlan -Raw -Encoding UTF8 | ConvertFrom-Json
if ($plan.input_kind -ne 'synthetic') { throw 'Synthetic input required. / Donnees fictives requises.' }
if (@($plan.labels).Count -ne 7 -or @($plan.epochs).Count -ne 8 -or @($plan.labels) -contains 'U3') {
    throw 'Unexpected plan. / Plan inattendu.'
}
$plan.labels = @($plan.labels) + @('U3')
foreach ($epoque in $plan.epochs) {
    $ajout = [PSCustomObject]@{
        label = 'U3'
        position = [PSCustomObject]@{ x = 255; y = 50 }
        reason = 'Approximate synthetic guide chosen before diagnostics; not a fitted centre.'
    }
    $epoque.choices = @($epoque.choices) + @($ajout)
}
$texte = $plan | ConvertTo-Json -Depth 100
$utf8 = New-Object System.Text.UTF8Encoding($false)
$octets = $utf8.GetBytes($texte + [Environment]::NewLine)
$flux = [IO.File]::Open($nouveauPlan, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try { $flux.Write($octets, 0, $octets.Length) } finally { $flux.Dispose() }
if ((Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash -ne $empreinteInitiale) {
    throw 'Original plan changed. / Ancien plan modifie.'
}
Get-FileHash -LiteralPath $sourcePlan, $nouveauPlan -Algorithm SHA256
```

**À vérifier.** Deux empreintes apparaissent : celle de l’ancien plan et celle de la nouvelle copie.
Le nouveau fichier s’appelle `local/reperes-communs-plan.json` ; l’ancien `plan.json` reste conservé.
Le programme ajoute seulement `U3` aux huit listes de choix et à la liste des libellés.
Il conserve les sept choix précédents, y compris les positions absentes et leurs raisons.

### Comprendre les lignes de copie

`Test-Path` refuse une destination déjà présente avant l’écriture.
`ConvertFrom-Json` transforme le texte en listes et champs que PowerShell peut lire.
`foreach` répète le même ajout pour chacune des huit époques.
`ConvertTo-Json -Depth 100` garde les niveaux imbriqués lors du retour au texte.
L’encodage UTF-8 sans BOM permet au lecteur JSON strict de relire le nouveau fichier.
`CreateNew` refuse aussi une destination apparue entre le premier contrôle et l’ouverture.
`finally` ferme le flux même si l’écriture échoue.
Le dernier contrôle compare l’empreinte de l’ancien plan à sa valeur initiale.

| Écriture | Comment la lire |
|---|---|
| `$nom` | Variable : petite boîte nommée qui garde une valeur pendant la session |
| `@(...)` | Liste de valeurs |
| `@{ nom = valeur }` | Champs nommés et leurs valeurs |
| `[PSCustomObject]` | Objet qui regroupe ces champs sous des noms lisibles |
| `|` | Envoi du résultat de gauche vers l’outil suivant |
| `-LiteralPath` | Utilisation du chemin fourni comme un nom exact |

Le nouveau JSON peut présenter les mêmes valeurs avec une autre mise en page.
Cela ne permet aucun changement des anciens choix ; les octets de l’ancien fichier restent identiques.
Si `Plan exists. / Plan existant.` apparaît, conserver ce plan et choisir une nouvelle destination.
Ne pas supprimer le fichier pour contourner ce refus.

## 5. Décrire les huit libellés

3. Exécuter le diagnostic inchangé.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-communs-plan.json --output local/reperes-communs-diagnostic
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Diagnostic failed. / Diagnostic refuse.' }
```

**À vérifier.** La sortie contient `diagnostic.json`, `spots.csv`, huit vues et `contact-sheet.png`.
Huit libellés sur huit poses donnent 64 emplacements attendus, sans garantir 64 positions fournies.
Le diagnostic garde vignettes 49×49, disque de rayon 8, anneau de 16 à 24 inclus et saturation à 65000 ADU.
Il ne cherche pas de nouveau point et n’ajuste aucun centre ou mouvement.

4. Afficher les états du rapport.

```powershell
$bilan = Get-Content .\local\reperes-communs-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

Le [guide S2C](EXAMINER-REPERES-GUIDES.md) explique les comptes, le fond, les quatre parités Bayer et les distances au catalogue.
Un indicateur `false` d’invalidation ne qualifie aucun centre, identité, horloge ou position céleste.
Si `all_generated_products_invalidated` vaut `true`, garder tous les CSV et médias comme preuves invalidées.
Un code `2` avec rapport partiel signale une erreur ; sans rapport, lire aussi une éventuelle erreur de syntaxe `usage:`.

### Lire le bilan réellement obtenu

Le rapport contient 64 emplacements : 63 positions décrites, 1 choix non fourni et 0 choix indisponibles.
`status` vaut `complete` ; `diagnostic_complete`, `data_inputs_unchanged`, `all_sources_unchanged` et `all_inputs_unchanged` valent `true`.
`all_generated_products_invalidated` vaut `false` ; les indicateurs de centre, profil, recalage et mouvement restent `false`.

![Rendu fictif de l’époque 3 : U3 est ajouté après R2 ; les sept anciens emplacements et C1 non fourni restent conservés](images/reperes-communs-exemple-epoque-3.png)

**Lire sans image.** La planche montre huit emplacements nommés, dont `U3` en deuxième ligne après `R2`.
Pour `U3`, chaque vignette possède 2401 cases présentes sur 2401 attendues.
Son disque central conserve 197 valeurs finies et 0 pixel atteignant 65000 ADU dans les huit époques.
Cette figure copie sans modification un rendu du parcours fictif exécuté ; ce n’est pas une capture d’écran.
Le contraste d’affichage est réglé séparément ; la couleur blanche ne démontre pas une saturation.

| Époque | Fond médian de U3, ADU | Contraste médian central moins fond, ADU |
|---|---|---|
| 0 | 1012 | 69 |
| 1 | 1011 | 68 |
| 2 | 1012 | 63 |
| 3 | 1012 | 63 |
| 4 | 1011 | 61 |
| 5 | 1011 | 64 |
| 6 | 1011 | 62 |
| 7 | 1012 | 69 |

Ces nombres décrivent les zones choisies ; ils ne sont ni flux calibrés, rapports signal sur bruit ou mesures de centre.
Le nouveau fichier est bien UTF-8 sans BOM ; il conserve les anciennes clés et ajoute seulement `U3` dans les listes prévues.
Les sept anciens choix restent identiques ; l’empreinte de l’ancien plan reste exacte.
Lors d’un essai séparé, rejouer le seul bloc de copie refuse l’écriture avec le code `1`.
Les empreintes des deux plans restent alors identiques à leurs valeurs avant ce refus.

## 6. Résoudre un problème selon son symptôme

| Symptôme | Action et résultat à vérifier |
|---|---|
| `Plan exists. / Plan existant.` | Garder le fichier ; choisir un nom neuf et adapter les chemins suivants |
| `Unexpected plan. / Plan inattendu.` | Reprendre une démo neuve ; ne pas ajouter `U3` plusieurs fois |
| `Get-FileHash` introuvable | Utiliser le parcours PowerShell 7.6.9 vérifié ; l’environnement PowerShell 5 initial n’a pas réussi |
| Ressource insuffisante ou inconnue | Préparer l’espace ou la mémoire ; conserver le refus |
| Choix `C1` non fourni | Lire sa raison ; ne pas inventer de position pour compléter le tableau |
| Zone blanche dans une vignette | Lire le compte de saturation ; l’affichage règle séparément le contraste de chaque vignette |
| Petite distance au catalogue | Garder ce constat descriptif ; aucune identité n’est confirmée |
| Écriture interrompue | Conserver les produits partiels et choisir de nouvelles destinations avant un nouvel essai |
| Empreinte de l’ancien plan modifiée | Arrêter ; conserver les preuves sans les présenter comme une copie vérifiée |

**Petite vérification.** Ajouter `U3` suffit-il à prouver cinq étoiles communes ? Réponse : non.
Un futur estimateur exige un plan distinct, des rôles fixés et des essais adaptés avant tout ajustement.
La préparation réelle et l’exercice fictif ont des choix différents ; leurs libellés ne constituent pas des identités communes.

## 7. Retrouver les sources

GNU Astrophotography Recycle. (2026). *T1-S2D-1 — préparer cinq repères communs, sans nouvel estimateur* [Plan de travail]. [Feuille de route](../ROADMAP.md#t1-s2d-1--préparer-cinq-repères-communs-sans-nouvel-estimateur).

GNU Astrophotography Recycle. (2026). *diagnose_guided_stars.py* [Code source Python]. [Diagnostic S2C inchangé](../examples/diagnose_guided_stars.py).

Les règles de langage clair restent actives, avec la cible WCAG 2.2 AA et le critère de lecture 3.1.5 AAA.
L’objectif accompagné dès 10 ans reste distinct ; aucun essai débutant, audit global ou examen ISO formel n’est annoncé.
