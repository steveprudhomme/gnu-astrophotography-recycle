# Essayer une fonction distincte pour les petits déplacements

[English version](en/ESSAYER-FONCTION-PETITS-PAS-T1.md).

**But.** Vérifier un nouveau contrat de décalage sur l’image fictive conservée, sans modifier les anciennes fonctions.
Ce guide accompagne `0.17.0-alpha.30`, équivalent de paquet `0.17.0a30`.
Le [plan S26](../ROADMAP.md#t1-s2d-26--ajouter-une-fonction-distincte-pour-les-petits-déplacements) fixe le domaine et les limites avant code.
**État : parcours fictif complet et relu ; essais sur photos privées non autorisés.** Aucune qualification instrumentale n’est déduite.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Comprendre le blocage et le nouveau contrat

Un décalage indique un déplacement du centre imposé à un modèle, une représentation calculée de la lumière.
`dx` désigne le décalage horizontal ; `dy`, le décalage vertical.
Un pixel est une case de l’image ; un ajustement cherche les autres paramètres du modèle avec ce centre imposé.
Le domaine d’une fonction est l’ensemble des valeurs qu’elle accepte.

Le [bilan S25](VERIFIER-EXECUTEUR-PETITS-PAS-T1.md) reste bloqué et conservé, avec ses sources, erreurs et résultats.
Sa fonction historique refuse les petits décalages hors de son ancienne grille avant de chercher les paramètres.
S26 crée une fonction séparée : `small_displacement_profile.fit_profile_cell`.
Son domaine accepte exactement les vingt-cinq couples de chaque niveau S24, sans valeur arbitraire.
Le nouvel exécuteur `run_small_displacement_trial_v2.py` appelle cette fonction ; il ne relance pas le parcours S25 bloqué.
La grille `GRID`, la garde et les résultats S16 restent inchangés.
Une garde est un contrôle qui refuse une entrée hors du contrat prévu.

![Schéma conceptuel : ancien blocage conservé, nouveau domaine exact, opérations numériques vérifiées séparément, portes avant profils fictifs](images/fonction-petits-pas-t1.svg)

**Lire sans image.** L’ancien parcours bloqué reste historique et inchangé.
Une nouvelle fonction reçoit seulement les couples de décalages prévus pour chaque niveau.
Son corps numérique est comparé séparément au corps historique, après la validation du domaine.
Les portes zéro précèdent les profils ; le premier incident arrête le parcours.
Le schéma décrit le contrat et les plafonds, pas une capture d’application ou des résultats mesurés.

## 2. Distinguer domaine nouveau et calcul conservé

Le contrat conserve les opérations numériques historiques après la validation du domaine.
Le contrôle compare leur AST, une structure représentant les instructions du programme.
Une identité AST du corps ne vérifie pas le domaine ; les anciennes et nouvelles gardes doivent aussi être testées réellement.
Ce contrôle ne prouve ni précision instrumentale, minimum global ou covariance correcte.
Une covariance décrit les variations liées entre paramètres ; aucune nouvelle covariance n’est calculée ou inversée.

Les noms des fonctions historiques sont repris localement dans le nouveau module, sans remplacer leurs variables globales.
Le résidu, l’adaptateur rho, les méthodes TRF/BVLS, les tolérances, bornes et départs restent ceux du contrat conservé.
Un résidu est un écart entre données et modèle.
L’adaptateur fixe le pas numérique du paramètre rho, qui décrit une partie de la forme du profil.
Ce pas absolu vaut `0.0001` pour calculer une dérivée, le changement local d’une fonction.
Ce calcul n’est pas une nouvelle mesure du centre.
TRF et BVLS sont les méthodes conservées pour chercher les paramètres avec leurs bornes.
Chaque cellule repart des paramètres originaux, jamais d’une voisine ou d’un zéro réoptimisé.
Fonds, poids, masques, centres, guides et décisions historiques restent inchangés.

| Élément fixé avant les coûts | Contrat fictif |
|---|---|
| Niveaux, dans cet ordre | `1 / 2 / 3 / 4` |
| Facteurs correspondants | `1/2 / 1/4 / 1/8 / 1/16` |
| Pas correspondants, en pixel | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Couples admis par niveau | `25` |
| Rôles par niveau | `reference`, puis `witness` |
| Groupes par rôle | `00`, puis `01` |
| Chaque niveau et rôle | `2` zéros, puis `48` cellules si les portes passent |
| Plafond des ajustements | `400`, dont `16` zéros et `384` autres cellules |
| Plafond des décodages natifs | `16`, un par phase |
| Clés distinctes et occurrences répétées | `292 / 108` |

Un rôle distingue la référence de son témoin ; les groupes distinguent les deux références de chaque rôle.
Une clé identifie `(rôle,groupe,dx,dy)` ; une répétition n’est pas une observation indépendante.
Les décalages suivent `dx` à l’extérieur et `dy` à l’intérieur, tous deux croissants.
Une porte zéro compare un calcul sans déplacement à son coût historique, qui résume les écarts pondérés.
Les poids conservés donnent leur importance aux écarts.
La porte reste bilatérale au repère `1e-6`, égalité incluse ; une baisse excessive bloque aussi les profils.
Aucune meilleure cellule, nouvelle admission ou limite de localité n’est choisie après résultat.

## 3. Retrouver l’atelier fictif sans refaire les anciens parcours

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise les versions ci-dessous ; leur provenance doit être vérifiée pour ce nouveau parcours.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.

| Outil | Version consignée |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, pour les tests | `7.4.4` |

La provenance relie les fichiers à leurs sources, versions et empreintes vérifiées.
L’[atelier fictif S22](COMPARER-TEMOIN-ACCEPTE-T1.md) et le [protocole S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) doivent déjà exister.
Conserver toute leur filiation : rapports cités, chemins relatifs et empreintes.
Ne pas créer une nouvelle image, de nouvelles références initiales ou une ancienne réussite artificielle.
Déplacer seulement le protocole ne conserve pas sa filiation.
Les anciennes métadonnées sont relues sans exécuter une ancienne commande à version figée ou contourner sa porte.
Seule la version `26 → 30` peut être expliquée en mémoire pour comparer la source fonctionnelle.
Aucun octet normalisé n’est écrit ou exécuté ; les chemins des modules chargés sont contrôlés.

Le protocole S24 garde `execution_authorized=false` ; les nouveaux reçus autorisent uniquement le fictif.
Ils conservent `real_execution_authorized=false` et ne transforment pas l’ancien protocole.
Tout protocole réel est refusé avant empreinte ou en-tête FITS, lecture des pixels ou import numérique.
Un en-tête décrit l’image ; un import numérique charge un outil de calcul.
Aucune photo réelle, recherche de candidats ou requête de catalogue n’appartient à ce mandat.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base, avec entrées, références et sorties sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Les sources du nouvel exécuteur et son environnement restent ceux de la version actuelle.
Garder les sorties neuves, sans USB, D:, lien symbolique ou point de réanalyse.
Un lien symbolique ou point de réanalyse redirige vers un autre emplacement.

## 4. Exécuter le nouveau parcours dans des dossiers neufs

Les commandes attendent chaque fin et arrêtent la boucle au premier code d’échec.
Elles ne mesurent pas seules les ressources ; faire surveiller les vrais processus avant de commencer avec un accompagnateur.
Chaque phase garde `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Choisir une sortie distincte de S25, sans écraser ses erreurs ou résultats.

1. Fixer les chemins fictifs et l’empreinte du protocole conservé.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** L’unique image fictive et tous les JSON cités restent accessibles sous la base conservée.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.

2. Lire l’autorisation historique sans modifier le protocole.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**À vérifier.** `execution_authorized` reste faux ; l’autorisation fictive du nouveau mandat est séparée.
Un protocole complet ne prouve pas que ses calculs sont exécutés.

3. Exécuter les zéros puis les profils du nouveau contrat.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**À vérifier.** Chaque `zero` termine avant `profile` ; ses deux portes doivent passer avant les autres cellules.
Chaque rôle termine avant le suivant ; chaque niveau termine avant le suivant.
Les dossiers gardent `zero.json`, `zero-seal.json`, puis `profile.json` et `profile-seal.json`.
Un sceau relie les octets du produit à ses sources, entrées et prédécesseurs exacts.
Au premier incident, conserver les compteurs et sorties partielles ; ne pas relancer ou modifier la recette.

4. Résumer les états conservés, y compris après un arrêt.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**À vérifier.** `summary.json` et `report.md` décrivent tous les quatre cents états, sans image, modèle ou import numérique supplémentaire.
Les schémas `gar-small-displacement-v2-*` distinguent ces produits des anciens reçus.
Le code `0` décrit une sortie complète vérifiée ; le code `2` signale un parcours incomplet ou un incident.
Aucun code ne qualifie une découverte ou une précision instrumentale.
Après un échec, seule cette synthèse documentaire peut suivre ; aucun calcul supplémentaire n’est lancé.

5. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**À vérifier.** Chaque état calculé, interrompu, non traité ou bloqué garde son statut et sa raison.
Une inconnue n’est jamais remplacée par zéro ; les compteurs partiels restent distingués des totaux connus.
Une entrée ou source modifiée tardivement invalide la sortie.

## 5. Dépanner sans changer les règles

| Symptôme | Action et résultat à vérifier |
|---|---|
| Un décalage sort du domaine exact de son niveau | Conserver le refus ; ne pas élargir les grilles |
| Une porte zéro échoue | Arrêter ; ne lancer aucun profil suivant |
| Un protocole réel est proposé | Conserver le refus avant toute lecture d’image |
| Une empreinte ou bibliothèque diffère | Garder le refus de provenance ; ne pas retirer son contrôle |
| Une ressource manque | Arrêter ; conserver événements et compteurs partiels |
| Une cellule reste inconnue | Garder sa raison, sans inventer un coût nul |
| Un résultat semble favorable | Conserver toutes les cellules et leurs limites, sans choisir une nouvelle référence |

**Petite vérification.** Changer un contrat dans une fonction séparée ne modifie pas le domaine de la fonction historique.
Le domaine et le corps numérique demandent des contrôles distincts ; aucun ne remplace un essai natif complet.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette étape n’ajoute aucun candidat et n’autorise pas encore un essai sur photos privées ou une grande fouille.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan du parcours fictif du 29 décembre 2026

**Parcours complet.** Les seize phases fictives et leur synthèse terminent avec le code `0`.
Le registre conserve `complete=true` et `execution_complete=true`, avec toutes les cellules prévues calculées.
Les revues internes des reçus par deux agents sont terminées, sans blocage signalé.
Elles ne constituent pas une validation scientifique externe.

**Tests et contrat.** La copie propre passe `65` tests.
La couverture comprenait d’abord `64` cas ; un test de raccordement a porté ce total à `65` avant le gel.
Un raccordement est le lien entre l’exécuteur et la fonction réellement appelée.
Le contrôle confirme l’identité AST du corps numérique S16 après la validation du domaine.
Les domaines des anciennes et nouvelles fonctions sont testés séparément ; une identité du corps ne remplace pas ce contrôle.
La grille historique `GRID`, ses gardes, les sources S25 et son arrêt restent conservés.
Le succès de cette nouvelle fonction ne corrige pas rétroactivement le bilan S25.

Les sources `2d44b1ef4d5f8dc124b2480b9b8e9deadeadb772` sont publiées avant le parcours sélectionné.
Elles restent gelées pendant les calculs, sans retouche ou reprise pour obtenir une réussite.
Les nouveaux reçus distinguent la fonction S26 de l’ancien exécuteur bloqué.

| Résultat du parcours fictif | Nombre |
|---|---:|
| Phases terminées avec le code zéro | `16` |
| Cellules prévues et calculées : `computed` | `400` |
| Portes zéro réussies | `16` |
| Autres cellules calculées | `384` |
| Décodages natifs de l’image fictive | `16` |
| États bloqués / interrompus / non traités | `0 / 0 / 0` |
| Nouveaux candidats | `0` |

Ces nombres décrivent cette image fictive et ce contrat fixé, sans annoncer une performance générale.
Les quatre références initiales fictives étaient déjà acceptées, y compris celles du rôle `reference`.
Ce jeu ne reproduit pas les références réelles refusées.
Les répétitions restent identifiées ; elles ne deviennent pas des observations indépendantes.
Les `384` changements de coût hors zéro sont positifs ; aucune borne n’est active dans ce cas fictif.
Un changement positif indique un coût supérieur à celui de sa propre référence, sans prouver un minimum global.

**Accord local observé.** Un rapport compare le changement de coût observé à sa prévision locale Gauss–Newton.
Cette prévision est une approximation mathématique, pas une nouvelle mesure indépendante.
Un rapport proche de `1` indique ici un accord entre ces deux valeurs.

| Niveau fictif | Plus petit / plus grand rapport hors zéro |
|---|---|
| `1` | `0.95368049 / 1.01569080` |
| `2` | `0.98294930 / 1.01131369` |
| `3` | `0.99253207 / 1.00641030` |
| `4` | `0.99637515 / 1.00336245` |

Sur ces quatre références fictives, les intervalles se resserrent vers `1` lorsque les pas diminuent.
Ce constat reste descriptif ; aucun seuil, limite de localité ou précision physique n’en est déduit.
Les mesures d’optimalité restent au-dessus du critère `gtol=1e-8`.
L’optimalité décrit ici la pente locale du coût ; un arrêt numérique ne prouve pas une pente nulle.
Un code zéro vérifie le parcours et ses produits, sans prouver une précision instrumentale ou un minimum global.
Aucune covariance nouvelle, meilleure cellule, admission ou limite de localité n’est choisie.
Les références, seuils, méthodes et refus historiques restent inchangés.

**Portée.** Aucun FITS réel, support USB ou catalogue n’est utilisé par cet essai.
Le protocole S24 garde `execution_authorized=false` ; les reçus S26 gardent `real_execution_authorized=false`.
Les trois associations plausibles de satellites connus restent non confirmées, sans nouveau candidat ou nouvelle découverte.
Un essai sur photos privées exige encore un mandat, un contrat et des contrôles distincts.
Ce parcours fictif ne lance pas une fouille des archives et ne garantit pas de trouver de nouveaux objets.
