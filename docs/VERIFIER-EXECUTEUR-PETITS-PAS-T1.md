# Vérifier l’exécuteur sur une image fictive conservée

[English version](en/VERIFIER-EXECUTEUR-PETITS-PAS-T1.md).

**But.** Vérifier le parcours de calcul sur l’image fictive déjà conservée, sans utiliser les photos privées.
Ce guide accompagne `0.17.0-alpha.29`, équivalent de paquet `0.17.0a29`.
Le [plan S25](../ROADMAP.md#t1-s2d-25--préparer-lexécuteur-sur-une-image-fictive) fixe le mandat avant code et les essais sélectionnés.
**État : exécuteur bloqué sur l’image fictive, pas prêt pour les photos.** Le parcours de quatre cents calculs n’est pas validé.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Comprendre ce qui sera vérifié

Un exécuteur est le programme qui applique les fiches d’un protocole.
Le [protocole S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) décrit des décalages proposés, sans les exécuter.
Un décalage déplace le centre imposé d’un modèle, une représentation calculée de la lumière.
Un ajustement cherche les autres paramètres du modèle, avec ce centre imposé.
Un pixel est une case de l’image ; un décodage lit les valeurs conservées dans le fichier image.

Le protocole garde `execution_authorized=false`, qui signifie « exécution non autorisée » dans son mandat de préparation.
S25 ajoute un reçu distinct : `fictional_execution_authorized=true` et `real_execution_authorized=false`.
Ce reçu décrit seulement l’autorisation du parcours fictif ; il ne transforme pas le protocole S24.
Tout protocole réel est refusé avant empreinte d’image, en-tête, lecture des pixels ou import numérique.
L’en-tête est la partie du fichier qui décrit l’image.
Un import numérique charge un outil de calcul ; cette barrière précède même ce chargement.

![Schéma conceptuel : protocole conservé, mandat fictif séparé, deux portes zéro avant chaque profil, arrêt au premier échec](images/executeur-petits-pas-t1.svg)

**Lire sans image.** L’image fictive conservée et le protocole inchangé passent d’abord les contrôles de provenance.
Un reçu séparé limite l’autorisation aux données fictives.
Pour chaque niveau et rôle, deux contrôles zéro doivent réussir avant les quarante-huit autres calculs.
L’ordre reste fixé ; le premier échec arrête la suite et conserve les inconnues.
Le dessin décrit un parcours et ses plafonds, pas une capture d’application ou des résultats mesurés.

## 2. Garder les mêmes problèmes et les mêmes règles

Un rôle distingue `reference` de `witness`, le témoin déjà accepté dans l’étude précédente.
Un groupe distingue les références `00` et `01` de chaque rôle.
Une porte zéro vérifie un calcul sans déplacement par rapport à sa référence historique.
Les contrôles restent bilatéraux : une hausse ou une baisse excessive du coût bloque la suite.
Le coût résume les écarts pondérés entre données et modèle ; les poids conservés donnent leur importance aux écarts.
La comparaison garde le repère historique `1e-6`, égalité incluse.

Chaque cellule repart des paramètres originaux de sa référence, jamais d’une cellule voisine ou d’un zéro réoptimisé.
Les paramètres ajustés avec un centre imposé sont appelés paramètres de nuisance ; ils décrivent notamment la forme et le fond.
Fonds, poids, masques, centres, bornes, tolérances et décisions historiques restent inchangés.
Une covariance décrit des variations liées entre paramètres ; aucune nouvelle covariance n’est calculée ou inversée.

| Élément fixé avant les nouveaux coûts | Contrat fictif |
|---|---|
| Niveaux, dans cet ordre | `1 / 2 / 3 / 4` |
| Rôles par niveau | `reference`, puis `witness` |
| Groupes par rôle | `00`, puis `01` |
| Pas par niveau, en pixel | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Chaque niveau et rôle | `2` zéros, puis `48` cellules si les portes passent |
| Plafond des ajustements | `400`, dont `16` zéros et `384` autres cellules |
| Plafond des décodages natifs | `16`, un par phase |
| Clés distinctes et répétitions conservées | `292 / 108` |

Une clé est l’étiquette `(rôle,groupe,dx,dy)` ; `dx` et `dy` indiquent les décalages horizontal et vertical.
Les clés répétées restent des répétitions ; elles ne deviennent pas des observations indépendantes.
L’ordre utilise `dx` à l’extérieur et `dy` à l’intérieur, tous deux croissants.
Le lecteur natif conserve les pixels, sans interpolation, dématriçage ou retournement.
L’interpolation calcule des valeurs entre cases ; le dématriçage reconstruit des couleurs depuis le motif du capteur.
Aucune meilleure cellule ou nouvelle limite d’admission n’est choisie après les résultats.

## 3. Retrouver les entrées fictives et l’environnement

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette observée emploie les versions ci-dessous ; le minimum Python `3.12` ne remplace pas cette recette précise.

| Outil | Version observée |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, pour les tests | `7.4.4` |

Ces outils lisent les images, calculent les modèles ou vérifient le programme.
Une autre version n’est pas présumée compatible ; conserver un refus de provenance différente.
La provenance relie un fichier à ses sources, versions et empreintes vérifiées.

L’[atelier fictif S22](COMPARER-TEMOIN-ACCEPTE-T1.md) et le protocole S24 doivent déjà exister avec toute leur filiation.
La filiation est la chaîne des rapports cités, avec leurs chemins relatifs et empreintes.
Ne pas recréer l’image, déplacer seulement le protocole ou relancer une ancienne commande à version figée.
Les métadonnées anciennes sont relues ; les anciennes portes applicatives ne sont pas exécutées ou contournées.
Le contrôle explique un littéral de version `26 → 29` uniquement en mémoire, pour vérifier la source fonctionnelle.
Les octets ainsi comparés ne sont ni écrits ni exécutés ; les chemins des modules effectivement chargés sont contrôlés.
Une normalisation en mémoire est une comparaison temporaire, pas une autorisation de modifier un ancien pilote.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base, avec entrées, références et sorties sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau pilote et son environnement restent ceux de la version actuelle.
Ne pas utiliser USB, D:, catalogue ou réseau d’analyse.

Les commandes suivantes attendent chaque processus et arrêtent la boucle au premier code d’échec.
Avec cette version, elles reproduisent un diagnostic bloqué au premier profil, pas un parcours complet réussi.
Elles ne mesurent pas seules la mémoire, le disque ou la durée.
Faire surveiller chaque vrai processus avant de lancer ce parcours avec un accompagnateur.
Chaque phase garde `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C:.
Gio est une unité de taille des fichiers ou de la mémoire.
Au premier incident, conserver les sorties et ne lancer aucune phase suivante.

## 4. Exécuter les phases dans leur ordre fixé

Si une sortie existe déjà, choisir un autre dossier neuf ; ne pas écraser ou supprimer l’essai précédent.
Les dossiers restent sans lien symbolique ou point de réanalyse, des renvois vers d’autres emplacements.

1. Fixer les chemins fictifs et l’empreinte du protocole conservé.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole, les rapports cités et l’unique image fictive restent accessibles sous la base conservée.
Une empreinte SHA-256 est un identifiant calculé depuis les octets d’un fichier.

2. Lire l’autorisation historique sans modifier le protocole.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**À vérifier.** `execution_authorized` reste faux ; l’autorisation fictive S25 sera décrite dans les nouveaux reçus.
La lecture d’un protocole complet ne prouve pas que ses propositions ont été calculées.

3. Exécuter les zéros puis les profils, sous surveillance des ressources.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**À vérifier.** Chaque commande `zero` termine avant sa commande `profile` ; les deux portes doivent passer.
Les deux rôles terminent avant le niveau suivant ; aucun calcul de référence initiale supplémentaire n’est demandé.
Chaque dossier `zero` garde `zero.json`, `zero-seal.json` et `progress.jsonl`.
Chaque dossier `profile` garde `profile.json`, `profile-seal.json` et `progress.jsonl`.
Un sceau relie les octets d’un produit à ses entrées ; `progress.jsonl` garde les événements ligne par ligne.
Si une phase échoue, conserver `failure.json` et les compteurs partiels ; aucun sceau valide ne remplace cet incident.
Ne pas relancer un ajustement pour obtenir une réussite ou changer les sources après le début du parcours sélectionné.

4. Résumer les états conservés, y compris après un arrêt.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**À vérifier.** `summary.json` et `report.md` décrivent les états présents, sans image, nouveau modèle ou paquet numérique.
Le code `0` indique une sortie complète et vérifiée ; le code `2` signale une frontière ou sortie incomplète.
Ce code ne qualifie aucune précision scientifique.
La synthèse conserve les quatre cents états prévus, même si le parcours s’arrête.
Après un échec, lancer seulement cette synthèse documentaire, sans poursuivre les calculs.

5. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**À vérifier.** Les états `computed`, `blocked`, `interrupted` et `unprocessed` distinguent calcul, blocage, interruption et absence de traitement.
Chaque état non calculé conserve sa raison ; une valeur inconnue n’est jamais remplacée par zéro.
Une sortie devient invalide si une entrée ou source change après le parcours.

## 5. Résoudre un problème sans modifier l’expérience

| Symptôme | Action et résultat à vérifier |
|---|---|
| Le protocole décrit des données réelles | Conserver le refus ; ne lire aucune image réelle |
| Un rapport manque ou son empreinte diffère | Conserver le refus de provenance, sans substituer un autre rapport |
| Une porte zéro échoue | Arrêter ; les cellules suivantes restent bloquées avec leur raison |
| Une limite de ressource est franchie | Arrêter ; conserver événements, compteurs et sortie partielle |
| Une valeur est inconnue | Lire sa raison ; ne pas la transformer en résultat nul |
| Le résultat semble prometteur | Garder toutes les cellules ; ne pas choisir une meilleure référence |
| Une bibliothèque diffère | Garder le refus de provenance ; ne pas retirer le contrôle |
| La grille historique refuse un petit pas | Conserver l’arrêt ; ne pas modifier la grille ou relancer le profil |

**Petite vérification.** Le protocole reste non autorisant ; le reçu S25 autorise uniquement l’image fictive conservée.
Une porte passée vérifie un prérequis local ; elle ne prouve ni minimum global, covariance correcte ou précision instrumentale.

## 6. Situer ce travail dans la recherche de mobiles

S21 et S22 ont déjà utilisé des copies locales de vraies photos ; leurs nouveaux détails restent privés.
S23 et S24 ont décrit des rapports et préparé un protocole, sans produire de nouveaux candidats.
S25 vérifie un exécuteur fictif ; cette étape ne lance pas une fouille des archives.
Le [journal public](../JOURNAL-CANDIDATS.md) conserve trois associations plausibles avec des satellites connus, sans identité confirmée ou nouvelle découverte.
Le [README](../README.md) présente les parcours déjà disponibles et leurs limites.
Trouver un nouvel astéroïde, une comète ou un satellite n’est pas garanti.
L’essai sur photos privées demandera encore son mandat, son contrat et des contrôles distincts.
La commande reste expérimentale hors `gar` ; son manuel DITA n’est pas modifié par ce parcours.

## 7. Bilan négatif vérifié du 23 décembre 2026

**Exécuteur bloqué.** Le premier profil fictif rencontre une limite d’intégration ; cet exécuteur n’est pas prêt pour les photos.
La sélection reste arrêtée ; aucun niveau ou rôle suivant n’est lancé.
Aucun ajustement n’est relancé.
Ce blocage logiciel ne démontre pas un échec physique du Seestar S50.

**Portée des tests.** La suite de `44` tests passe ; la copie propre passe les mêmes `44` tests.
Ces tests emploient des doubles d’entrées-sorties, sans ajustement natif de l’image sélectionnée.
Un double remplace une fonction réelle par un comportement contrôlé pour vérifier une partie du programme.
Ces doubles n’ont pas reproduit la garde de grille historique ; leur réussite ne valide donc pas cette intégration native.

**Cause observée.** Les deux portes zéro du premier niveau, rôle `reference`, passent avec le code `0`.
Le profil correspondant s’arrête avec le code `2` : `Cellule non prévue. / Unregistered profile cell.`
La fonction S16 conservée accepte seulement la grille `[-0.5,-0.25,0,0.25,0.5]`.
Elle refuse le décalage `[-0.25,-0.125]` avant l’optimiseur, le calcul qui cherche les paramètres du modèle.
Les petits déplacements préparés ne respectent donc pas le contrat de cette ancienne fonction.
Aucune garde n’est contournée et aucune source n’est modifiée après ce constat.

Les sources `b0a404fba7d63e1f233f1715d09f526889e27b87` ont été publiées avant la sélection et restent gelées pendant celle-ci.
Le protocole S24 garde `execution_authorized=false` ; le reçu S25 conserve `real_execution_authorized=false`.
La synthèse termine avec le code `2`, en gardant un registre valide de tous les états prévus.
`complete=true` décrit ce registre ; `execution_complete=false` indique que les calculs prévus ne sont pas terminés.

| Registre fictif observé | Nombre ou état |
|---|---:|
| États prévus et enregistrés | `400` |
| Calculés : `computed` | `3` |
| Interrompu : `interrupted` | `1` |
| Non traités : `unprocessed` | `46` |
| Bloqués : `blocked` | `350` |
| Tentatives enregistrées, dont une refusée avant l’optimiseur | `4` |
| Ajustements revenus avec un résultat calculé | `3` |
| Décodages natifs | `2` |
| Appels de résidus connus / total | `62 / inconnu` |
| Nouveaux candidats | `0` |

Un résidu est un écart entre données et modèle ; le total d’appels reste inconnu pour la tentative interrompue.
Les tentatives enregistrées ne sont pas toutes des optimisations exécutées.
Les inconnues ne sont pas des coûts nuls ; les plafonds ne sont pas des calculs réalisés.
Le bilan conserve les seuils, moteurs, références et refus historiques, sans nouvelle admission ou qualification de précision.
Les trois associations plausibles du journal restent inchangées, avec des satellites connus et aucune identité confirmée.
Aucune photo réelle n’est lue ; aucune détection supplémentaire ou fouille des archives n’est réalisée.

**Suite à planifier.** Un nouveau contrat de fonction doit accepter les déplacements préparés sans modifier la grille historique.
Cette suite demandera un plan publié avant code, puis des tests qui exercent réellement la garde rencontrée.
Ni cette fonction nouvelle, ni un essai sur photos privées ne sont implémentés ou autorisés par ce bilan.
