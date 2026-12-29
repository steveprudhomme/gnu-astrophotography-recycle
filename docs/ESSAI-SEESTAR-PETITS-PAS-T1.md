# Préparer un essai limité sur une copie Seestar conservée

[English version](en/ESSAI-SEESTAR-PETITS-PAS-T1.md).

**But.** Expliquer un essai autorisé sur une seule copie locale, avec une reproduction publique entièrement fictive.
Ce guide accompagne `0.17.0-alpha.31`, équivalent de paquet `0.17.0a31`.
Le [plan S27](../ROADMAP.md#t1-s2d-27--essai-limité-sur-une-copie-seestar) fixe le périmètre avant code et les essais sélectionnés.
**État : témoin fictif et essai réel borné terminés.** Les nouveaux détails réels restent privés.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Comprendre ce que le nouveau mandat autorise

Un protocole décrit les calculs prévus ; un reçu décrit leur autorisation et les fichiers exactement concernés.
Le protocole S24 garde `execution_authorized=false`, même lorsque le nouveau reçu autorise un parcours distinct.
Les refus réels de S25 et S26 restent inchangés ; aucune ancienne porte n’est contournée.
Le nouvel exécuteur est `run_real_small_displacement_trial.py`.
Il réutilise la [fonction S26](ESSAYER-FONCTION-PETITS-PAS-T1.md), sans changer son domaine ou son corps numérique.
Un domaine est l’ensemble des entrées admises par une fonction.

Le mandat réel concerne seulement la copie Seestar déjà locale, son protocole S24 et ses quatre références conservées.
Il ne crée aucune image, référence initiale, injection, covariance ou association nouvelle.
Une référence est un résultat conservé avant les déplacements ; une covariance décrit des variations liées entre paramètres.
Avant le réel, le témoin utilise l’unique image fictive conservée, avec son propre reçu et ses propres plafonds.
Le témoin fictif doit terminer avant l’essai réel limité.

![Schéma conceptuel : protocole inchangé, reçu distinct lié aux fichiers, témoin fictif préalable, portes avant profils et résultats réels privés](images/essai-seestar-petits-pas-t1.svg)

**Lire sans image.** Le protocole historique conserve son autorisation fausse.
Un reçu séparé relie son empreinte, le chemin exact de la copie et l’empreinte de cette copie.
Le témoin fictif précède l’essai réel limité ; chacun garde son budget distinct.
Les portes zéro précèdent les profils et le premier incident arrête les phases suivantes.
Les nouveaux rapports et médias réels restent privés ; le dessin ne représente aucun résultat ou écran réel.

## 2. Garder les mêmes calculs et les mêmes limites

Un pixel est une case de l’image ; un décalage déplace le centre imposé au modèle de lumière.
Un ajustement cherche les autres paramètres du modèle avec ce centre imposé.
Un décodage lit les valeurs du fichier image ; les pixels ne sont ni interpolés ni retournés.
Chaque cellule repart des paramètres originaux, jamais d’une voisine ou d’un zéro réoptimisé.
Les centres, fonds, poids, masques, guides, tolérances et méthodes restent conservés.

| Élément fixé | Contrat de chaque parcours |
|---|---|
| Niveaux | `1 / 2 / 3 / 4` |
| Pas correspondants, en pixel | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Rôles dans chaque niveau | `reference`, puis `witness` |
| Groupes dans chaque rôle | `00`, puis `01` |
| Chaque niveau et rôle | `2` zéros, puis `48` cellules si les portes passent |
| Plafond des ajustements | `400`, dont `16` zéros et `384` autres cellules |
| Plafond des décodages natifs | `16` |
| Repère bilatéral historique | `1e-6`, égalité et baisse incluses |

Une porte zéro vérifie un calcul sans déplacement contre sa propre référence historique.
Le coût résume les écarts pondérés entre données et modèle ; les poids conservés donnent leur importance aux écarts.
Une hausse ou baisse excessive du coût bloque la suite ; aucun seuil n’est modifié après résultat.
Les rôles distinguent référence et témoin ; les groupes distinguent leurs deux références.
Les décalages suivent `dx` à l’extérieur et `dy` à l’intérieur, tous deux croissants.
`dx` est horizontal ; `dy` est vertical.
Les répétitions restent identifiées ; elles ne deviennent pas des observations indépendantes.
Aucune meilleure cellule, nouvelle admission ou précision instrumentale n’est déduite d’un code de sortie.

## 3. Retrouver l’atelier fictif et préparer son reçu

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` et Pillow `13.0.0`.
Les tests utilisent pytest `7.4.4` ; vérifier la provenance de ces outils pour ce parcours.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
La provenance relie les fichiers à leurs sources, versions et empreintes vérifiées.

L’[atelier fictif S22](COMPARER-TEMOIN-ACCEPTE-T1.md) et le [protocole S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) doivent déjà exister.
Conserver leur filiation complète : rapports cités, chemins relatifs et empreintes.
Déplacer seulement le protocole ne conserve pas cette chaîne de preuves.
Ne pas relancer les anciennes commandes à version figée ou créer une nouvelle image pour obtenir une réussite.
Les contrôles du reçu, des sources et des JSON précèdent l’empreinte FITS, son en-tête et ses pixels.
Un en-tête est la partie du fichier qui décrit l’image.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouvel exécuteur et son environnement restent ceux de la version actuelle.
Les commandes publiques ci-dessous concernent seulement le fictif ; elles ne sélectionnent aucune photo privée.

1. Fixer les chemins fictifs et l’empreinte du protocole.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$atelierS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1'
$autorisation = Join-Path $atelierS27 'authorization.json'
$runs = Join-Path $atelierS27 'runs'
$synthese = Join-Path $atelierS27 'summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole et tous ses rapports restent accessibles ; le dossier de sortie doit être neuf.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.

2. Écrire le reçu fictif depuis les métadonnées conservées.

```powershell
$metadata = Get-Content $protocoleS24 -Raw | ConvertFrom-Json
if ($metadata.input_kind -ne 'synthetic') { throw 'Fictional protocol required' }
if ($metadata.execution_authorized -ne $false) { throw 'S24 authorization must stay false' }
New-Item -ItemType Directory -Path $atelierS27 -ErrorAction Stop | Out-Null
$recu = [ordered]@{
    schema = 'gar-real-small-displacement-authorization-1'
    input_kind = 'synthetic'
    protocol_sha256 = $empreinteProtocole
    frame = [ordered]@{
        local_copy = $metadata.source_manifest.frame.local_copy
        sha256 = $metadata.source_manifest.frame.sha256
    }
    scope = 'S27_fixed_400_cell_trial'
    execution_authorized = $true
    maximum_new_fits = 400
    maximum_native_decodes = 16
    protocol_execution_authorized = $false
}
[IO.File]::WriteAllText($autorisation, ($recu | ConvertTo-Json -Depth 5) + "`n", [Text.UTF8Encoding]::new($false))
$empreinteAutorisation = (Get-FileHash $autorisation -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le reçu contient uniquement les clés du contrat ; `frame` reprend exactement le chemin relatif et l’empreinte conservés.
Le code lit seulement des JSON et écrit un nouveau reçu ; il ne calcule pas une empreinte FITS.
`input_kind=synthetic` décrit les données fictives ; le type réel distinct reste réservé au mandat local exact.
Un reçu ne donne aucune autorisation générale sur les archives ou d’autres images.
Le protocole S24 reste inchangé, avec son autorisation fausse.

## 4. Exécuter le témoin fictif sous surveillance

Les commandes attendent chaque fin et arrêtent la boucle au premier code d’échec.
Elles ne mesurent pas seules les ressources ; faire surveiller les vrais processus avant de commencer avec un accompagnateur.
Chaque phase garde `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Utiliser des sorties neuves, sans USB, D:, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements ; aucune copie supplémentaire ou requête astronomique n’est nécessaire.

3. Exécuter les zéros puis les profils autorisés du témoin fictif.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**À vérifier.** Les deux portes de chaque `zero` doivent passer avant `profile`.
Chaque rôle termine avant le suivant ; chaque niveau termine avant le suivant.
Les dossiers gardent `zero.json`, `zero-seal.json`, puis `profile.json` et `profile-seal.json`.
Un sceau relie les octets du produit à ses sources, entrées et autorisation exactes.
Au premier incident, conserver les compteurs et sorties partielles ; ne pas reprendre ou modifier la recette.
Une réussite fictive ne qualifie pas automatiquement les références réelles.

4. Résumer les états, y compris après un arrêt.

```powershell
& .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --runs $runs --output $synthese
$LASTEXITCODE
```

**À vérifier.** La synthèse conserve les quatre cents états et leurs raisons, sans image, nouveau modèle ou import numérique.
`summary.json` et `report.md` gardent ce bilan ; leurs schémas `gar-real-small-displacement-*` distinguent le nouvel exécuteur.
Le code `0` indique une sortie complète vérifiée ; le code `2` signale un incident ou parcours incomplet.
Après un échec, seule cette synthèse documentaire peut suivre ; aucun profil suivant n’est lancé.
Une valeur inconnue n’est jamais remplacée par zéro ; les compteurs partiels ne deviennent pas des totaux connus.

5. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**À vérifier.** Le rapport décrit le parcours fictif et ses limites ; il ne reproduit aucun rapport privé.
Une source, entrée ou autorisation modifiée tardivement invalide la sortie.

## 5. Dépanner et préserver le périmètre

| Symptôme | Action et résultat à vérifier |
|---|---|
| Le reçu manque ou son empreinte diffère | Garder le refus avant toute lecture d’image |
| Le chemin, type ou SHA de copie ne correspond pas | Garder le refus ; ne pas substituer une autre image |
| Une porte zéro échoue | Arrêter les phases dépendantes et conserver la raison |
| Une ressource manque | Arrêter ; conserver les événements et compteurs partiels |
| Une valeur reste inconnue | Garder sa raison, sans inventer un coût nul |
| Un résultat semble favorable | Conserver toutes les cellules ; ne pas réadmettre une mesure historique |

**Petite vérification.** Un mandat distinct ne modifie ni le protocole S24, ni les refus S25/S26.
L’essai réel utilise seulement la copie explicitement sélectionnée ; ses reçus, rapports et médias restent privés.
Seul son statut général peut être publié, sans nouvelle valeur, position, date d’observation ou figure réelle.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette étape ne cherche pas de nouveaux candidats et ne lance pas une fouille des archives.
La commande expérimentale reste hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan du témoin fictif

**Parcours fictif complet.** La copie propre passe `87` tests.
Les seize phases du témoin et leur synthèse terminent avec le code `0`.
Deux revues internes des reçus sont terminées sans blocage signalé ; ce n’est pas une validation scientifique externe.

| Résultat observé sur le témoin fictif | Nombre |
|---|---:|
| Cellules calculées : `computed` | `400` |
| Portes zéro réussies | `16` |
| Décodages natifs de l’image fictive | `16` |
| Diagnostics complets | `400` |
| Appels de résidus | `10888` |
| Jacobiennes conservées | `1439` |

Un résidu est un écart entre données et modèle ; une Jacobienne décrit les changements locaux de ces écarts.
Le diagnostic garde les contrôles du calcul ; il ne confirme pas l’identité d’un objet.
Les produits S26 et S27 sont comparés sur les mêmes données fictives conservées.
Les `400` résultats, `400` diagnostics et `400` ensembles de relevés de l’adaptateur sont exactement identiques, avec `0` différence.
Cette comparaison vérifie ce témoin fixé ; elle ne prouve pas une identité générale pour toutes les images.
Le nouveau reçu change l’autorisation explicite, sans changer ici les résultats du calcul conservé.

Les quatre références initiales fictives étaient déjà acceptées, même pour le rôle `reference`.
Elles ne reproduisent pas les références réelles refusées.
Les [limites du bilan S26](ESSAYER-FONCTION-PETITS-PAS-T1.md) restent applicables : aucune précision instrumentale ou stationnarité n’est qualifiée.
La stationnarité signifie ici une pente locale du coût nulle ; un arrêt numérique ne la prouve pas.
Aucune covariance nouvelle, meilleure cellule ou nouvelle admission n’est déduite de ce témoin.

**Statut réel public : essai borné terminé.** Les anciens refus, décisions et seuils restent préservés.
Aucune qualification instrumentale ou nouvelle candidature n’est déduite de ce statut.
Les nouveaux reçus, rapports, nombres et médias réels restent privés ; ils ne sont pas ouverts pour rédiger ce guide.
Les anciens refus, seuils et résultats restent inchangés ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.
