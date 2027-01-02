# Examiner les propositions sans relancer la recherche

[English version](en/REVUE-VISUELLE-PROPOSITIONS.md).

**But.** Lire les propositions conservées par REG-11 et examiner un échantillon visuel fixé avant lecture des images.
Une **proposition** est un signal à examiner, pas un objet identifié ou une découverte.
Une **pose** est une image prise pendant une exposition.
Ce guide accompagne `0.17.0-alpha.53`, équivalent du paquet `0.17.0a53`.
**État : exercice fictif et revue réelle limitée terminés ; propositions non confirmées et fiches différées conservées.**

Le [plan REG-12](../ROADMAP.md#reg-12--revue-visuelle-bornée-des-propositions-1er-janvier-2027) a été publié avant le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu privé n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Comprendre ce que la revue peut montrer

REG-11 a recherché des passages dans huit poses locales.
Ses propositions reproduisent les signaux déjà enregistrés pour cette fenêtre.
REG-12 conserve ces propositions et leurs modèles, puis prépare leur lecture.
Un **modèle figé** est une rotation et un déplacement déjà enregistrés ; la revue ne le recalcule pas.

| Élément | Ce qu’il montre | Ce qu’il ne prouve pas seul |
|---|---|---|
| Registre complet | Toutes les propositions conservées | Toutes les images examinées visuellement |
| Détection partagée | Un même indice enregistré utilisé par plusieurs propositions | Un même objet physique |
| Voisin de première pose | La détection du même profil la plus proche | Une étoile fixe ou une identité |
| Planche fixe | Les huit poses dans un cadrage commun | Une nouvelle mesure |
| GIF | La même succession de vues | Une vitesse physique réelle |

Une **détection** désigne ici une position déjà fournie par le rapport.
Un **profil** est une méthode de recherche et ses paramètres conservés.
Un **artefact** est un signal produit par l’image ou le traitement.
Une association trompeuse peut relier des sources différentes et donner une impression de mouvement.
La revue conserve les observations et les inconnues ; elle ne rejette pas automatiquement une proposition.

![Schéma fictif : registre complet, sélection de douze fiches au maximum, huit poses par fiche et revue prudente](images/revue-visuelle-propositions.svg)

**Lire sans image.** Le programme relit les propositions figées.
Il conserve le registre entier, décrit les détections partagées et fixe un échantillon de douze fiches au maximum.
Chaque fiche montre les huit poses, même sans position conservée pour cette proposition.
L’image native sans annotation accompagne la copie marquée et la vue recalée.
Le coordinateur examine les fiches et note ce qui reste inconnu.
Le dessin explique la démarche ; il ne montre aucune photographie ou conclusion réelle.

## 2. Conserver les entrées

Le lecteur vérifie quatre fichiers **JSON**, des fichiers contenant des valeurs nommées.
Il relie le résultat REG-11, sa recherche figée, son manifeste et le contrat REG-09.
Une **empreinte** résume les octets d’un fichier pour vérifier qu’il reste identique.
Les liens entre empreintes fixent les entrées attendues.

L’ordre des huit copies, leurs identités et les modèles restent inchangés.
Le programme utilise seulement les huit chemins locaux déjà choisis.
Il ne parcourt pas d’archive et ne suit pas les anciens chemins source externes.
Chaque copie est lue, jamais modifiée ; aucun accès USB n’est utilisé.

Le chargeur historique vérifie les en-têtes puis décode chaque copie une fois.
**Décoder** signifie transformer les octets du FITS en valeurs utilisables pour l’affichage.
Les empreintes des copies sont vérifiées avant et après.
La revue ne lance aucun détecteur, ajustement stellaire, nouvelle association temporelle ou requête de catalogue.

## 3. Lire les descriptions sans créer un nouveau seuil

### Détections partagées

L’identité d’une détection combine le profil, la pose et l’indice enregistré.
Si deux propositions utilisent cette même identité, le registre conserve leur partage.
Le programme ne les fusionne pas en un objet.
Les indices de profils différents ne sont pas confondus.

### Voisin dans la première pose

Pour une proposition multipose, le programme décrit la détection du même profil la plus proche dans la première pose.
Les distances utilisent le repère commun, en **pixels natifs**.
Un pixel natif appartient au repère de l’image d’origine.
Le **repère commun** permet de comparer des positions entre les poses avec les modèles conservés.

Cette description n’ajoute aucun seuil de distance ou règle d’admission.
Un voisin proche ne prouve pas que la proposition vient d’une étoile fixe.
Des voisins différents peuvent signaler une association à examiner, sans établir seuls un faux positif.
Les positions sources restent intactes.

## 4. Comprendre la sélection et l’affichage

La sélection est fixée avant lecture des pixels, avec un maximum de `12` fiches.
Le plafond historique des médias reste inchangé.

1. Classer les traînées par identifiant.
2. Compléter avec les propositions appuyées par le plus de poses.
3. Départager les égalités par résidu croissant, puis identifiant lexical.

Un **résidu** est l’écart au trajet déjà calculé ; la revue ne le réajuste pas.
L’ordre lexical suit les caractères de l’identifiant.
Le classement ne représente ni une probabilité, ni une admission scientifique.
Les autres propositions restent dans le registre, avec une revue visuelle différée.

Chaque fiche contient les huit poses, y compris celles sans position conservée pour cette proposition.
Une absence de position conservée ne signifie pas que le catalogue de détection est vide.
Elle n’établit pas une absence d’objet dans les pixels.
Les libellés distinguent la position conservée et le contexte sans position conservée.

| Vue | Utilité | Limite |
|---|---|---|
| Native sans annotation | Voir le signal sans cercle superposé | Cadrage rééchantillonné pour l’affichage |
| Native annotée | Retrouver les positions fournies | Cercles sans valeur d’incertitude |
| Recalée | Comparer les mêmes régions du champ | Interpolation d’affichage, pas nouvelle mesure |

Le **cadrage** est la région montrée autour de la proposition.
Il reste commun aux poses ; chaque image n’est pas recentrée sur le point proposé.
Le **contraste** rend les intensités plus lisibles ; il reste fixé depuis la première vignette exploitable.
L’**interpolation** calcule des valeurs pour dessiner une vue ; elle ne modifie pas le FITS ou les mesures.
Le GIF utilise une cadence artificielle de `700` millisecondes par pose.
Cette cadence n’est ni l’intervalle réel entre poses, ni une vitesse physique.

## 5. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés souhaitant apprendre à lire une fiche sans ouvrir les photographies de l’utilisateur.
**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf ; conserver les anciens résultats.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/proposal_review_demo.py --output local/reg12-review-demo
```

**Résultat attendu.** L’exercice fournit des images et positions entièrement fictives.
Il ne cherche pas de nouvelle détection et ne recalcule pas de modèle.
La sortie reste dans `local/reg12-review-demo`.

2. Afficher un résumé du résultat.

```powershell
$result = Get-Content -LiteralPath local/reg12-review-demo/review/result.json -Raw | ConvertFrom-Json
$result | Select-Object status, decoded_frames, detector_calls, registration_fit_calls | Format-List
$result.registry | Select-Object proposal_count, selected_proposal_ids, deferred_count | Format-List
$result.gallery | Select-Object generated_count | Format-List
```

**Résultat attendu.** Le programme affiche `complete`, huit décodages, zéro détecteur et zéro ajustement.
Le registre contient `3` propositions, sélectionnées dans l’ordre `P0003`, `P0002`, `P0001` ; aucune n’est différée dans cet exercice.
La galerie contient `3` fiches produites.
Ces positions sont fournies par l’exemple ; elles ne sont pas des sorties de détecteur.

3. Afficher l’empreinte du registre figé.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg12-review-demo/review/review.json
```

**Résultat attendu.** Le champ `Hash` correspond à `registry_sha256` dans le résultat complet, sans tenir compte des majuscules.
Le registre est figé avant lecture des pixels.
Le fichier `review/progress.json` garde les étapes enregistrées.

Les [sources de démonstration](../examples/proposal_review_demo.py) et les [tests](../tests/test_proposal_review.py) restent consultables.
Les mêmes commandes, exemples, unités et limites s’appliquent au parcours anglais.

### Retrouver les rapports et champs

`review/result.json` utilise le schéma `gar-bounded-proposal-review-run-1`.
Son champ `registry` contient le registre figé, aussi conservé dans `review/review.json`.
`registry_sha256` conserve son empreinte.
`registry.proposals` garde toutes les propositions, y compris celles dont la revue visuelle est différée.
`selected_proposal_ids` donne l’échantillon fixé ; `deferred_count` garde le nombre restant visible.
Chaque ligne conserve `recorded_epochs`, `context_only_epochs`, `reference_neighbours` et `other_proposals_sharing_detections`.
Les indices d’époque commencent à zéro ; le numéro de pose affiché commence à un.

`gallery.generated_count` compte les fiches produites, pas les fiches examinées.
`review/gallery/index.md` relie les planches et GIF.
`review/gallery/gallery.json` conserve les chemins des médias et les réglages d’affichage de chaque fiche.
Chaque entrée contient `represented_epochs`, `epoch_contexts`, `playback_milliseconds`, `display_resampled` et `native_measurements_recomputed`.
Dans `epoch_contexts`, `retained_position_count=0` signifie qu’aucune position source de proposition n’a été fournie pour cette époque.

`detector_calls=0` et `registration_fit_calls=0` confirment que cette revue ne produit ni nouvelle détection, ni ajustement de recalage.
`human_review_performed=false` signifie que le générateur ne prétend pas avoir effectué une inspection humaine.
Les notes visuelles ultérieures du coordinateur restent séparées du registre figé.

Le code de sortie `0` indique que les médias sélectionnés sont produits et les copies intactes.
Le code `2` conserve un refus de média ou une entrée changée.
Une entrée invalide provoque un échec de code `1`.
Aucun de ces codes n’identifie un objet.

## 6. Examiner une fiche avec prudence

1. Lire la proposition et ses positions enregistrées.

**Résultat attendu.** Les poses avec et sans position conservée sont distinguées.

2. Ouvrir la planche fixe.

**Résultat attendu.** Les huit poses sont disponibles, avec leurs vues natives et recalées.

3. Comparer la vue sans annotation à la vue marquée.

**Résultat attendu.** Le cercle ne masque pas la seule preuve consultée.

4. Lire le GIF après la planche fixe.

**Résultat attendu.** Le lecteur connaît sa cadence artificielle et les poses sans position conservée.

5. Consigner les observations et les inconnues.

**Résultat attendu.** La note nomme les médias consultés et ne change aucune position source.

Une note peut décrire une forme visible, une confusion entre sources ou une limite de contraste.
Elle doit distinguer ce qui est observé de l’hypothèse proposée.
Une traînée seule peut venir d’un satellite, d’un avion ou d’un artefact.
Une lecture interne ne confirme pas son identité.

## 7. Limiter les ressources et dépanner

| Élément | Limite conservée |
|---|---:|
| Fenêtres | `1` |
| Poses | `8` |
| Fiches visuelles | Au plus `12` |
| JSON scellés | `4` |
| Taille d’un JSON | Au plus `8` Mio |
| Taille cumulée des JSON | Au plus `32` Mio |
| Taille d’une copie FITS | Au plus `32` Mio |
| Taille cumulée des copies | Au plus `256` Mio |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Le [lecteur REG-12](../examples/run_proposal_review.py) utilise une sortie locale neuve.
Les seuils et plafonds des recherches historiques restent inchangés ; aucune recherche n’est relancée.
Les médias et conclusions détaillées réels restent privés sous `local/`.
Les illustrations publiques sont fictives et disposent d’une description textuelle.

| Symptôme | Action et résultat vérifiable |
|---|---|
| Python introuvable | Reprendre l’installation ; vérifier l’environnement local |
| Sortie déjà présente | Choisir un autre dossier neuf ; conserver les anciens résultats |
| Empreinte ou source différente | Garder le refus avant pixels ; ne pas remplacer l’empreinte |
| Fiche différée | Lire son registre ; ne pas prétendre avoir examiné ses images |
| Pose sans position | Lire le contexte ; ne pas inventer une détection |
| Cercle gênant | Lire la vue native sans annotation |
| Mouvement apparent dans le GIF | Vérifier cadrage, recalage, contraste et contextes sans position conservée sur la planche fixe |
| Arrêt de ressources | Conserver la trace et le motif ; ne pas relancer automatiquement |

## 8. Bilan et limites

**Exercice fictif exécuté.** Les trois planches ont été ouvertes et examinées.
`P0003` montre la traînée synthétique dans la quatrième pose, avec les autres poses conservées comme contexte.
`P0002` montre une source brillante fixe tandis que les marqueurs fournis dérivent.
`P0001` montre le point gaussien mobile ; les poses trois et six restent visibles sans position conservée.
Les trois fichiers GIF contiennent huit poses à `700` millisecondes chacune.
Leurs nombres de poses et durées ont été vérifiés depuis les fichiers.
Cela montre la lecture d’affichage, pas une récupération par détecteur ou une sensibilité astronomique mesurée.

**Revue réelle limitée terminée.** Le registre conserve toutes les propositions sources.
Les médias de l’échantillon sélectionné ont été produits, puis les planches ont été examinées par le coordinateur Codex.
Les huit poses sont représentées, y compris les contextes sans position enregistrée.
Une trace linéaire isolée est visible dans une pose ; elle reste non identifiée.
Les associations ponctuelles examinées restent ambiguës près de sources compactes ou voisines.
Aucun mobile naturel distinct n’est établi par cette revue.
Les autres propositions restent en revue visuelle différée.

Les copies, JSON, modèles et propositions sources restent intacts ; aucun détecteur ou ajustement n’est relancé.
Les seuils et plafonds restent inchangés, sans accès USB ou réseau d’analyse.
Les notes visuelles du coordinateur restent dans un fichier privé séparé du registre figé.
Elles décrivent une inspection interne par Codex, pas une inspection humaine ou une validation indépendante.
Le générateur conserve `human_review_performed=false`.
Les fichiers GIF font l’objet de contrôles de structure et de cadence ; aucune lecture animée complète n’est revendiquée.
Les `547` tests logiciels passent.
Un avertissement attendu vient d’un test de FITS fictif tronqué, pas d’une erreur sur les copies réelles.

Une fiche produite, une fiche ouverte et une proposition comprise sont des états différents.
Le registre complet ne constitue pas une revue visuelle complète.
Un voisin descriptif ne qualifie pas une étoile fixe ou une identité.
La revue interne ne constitue pas une validation scientifique indépendante.

UTC désigne le temps universel coordonné ; il reste non qualifié ici.
L’**astrométrie absolue** relie des positions aux coordonnées célestes ; elle reste aussi non qualifiée.
Aucune identification externe, nouvelle recherche, modification de seuil ou exécution COM-01 n’appartient à cette étape.

**Suite proposée REG-13, non exécutée.** Étendre la revue visuelle aux propositions différées, par lots successifs de douze fiches au maximum.
Fixer les membres de chaque lot avant lecture, sans relancer les détecteurs ou changer les seuils et plafonds.
Conserver les inconnues. Cette extension demande son mandat et son plan publiés.

Le [chapitre 118 du tutoriel](TUTORIEL.md#118-examiner-les-propositions-sans-relancer-la-recherche--reg-12) accompagne cet exercice.
La [feuille de route actuelle](../ROADMAP.md) distingue les étapes proposées, exécutées et encore ouvertes.
Les phrases courtes et le schéma ne démontrent ni conformité WCAG, certification ISO ou compréhension enfant.
