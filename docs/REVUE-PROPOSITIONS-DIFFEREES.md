# Examiner les propositions différées par petits lots

[English version](en/REVUE-PROPOSITIONS-DIFFEREES.md).

**But.** Poursuivre la revue visuelle des propositions encore différées, sans relancer la recherche.
Une **proposition** est un signal conservé à examiner, pas un objet identifié ou une découverte.
Une **pose** est une image prise pendant une exposition.
Un **lot** réunit ici au plus douze fiches à produire et à lire ensemble.
Ce guide accompagne `0.17.0-alpha.54`, équivalent du paquet `0.17.0a54`.
**État : exercice fictif et revue réelle par lots terminés ; portée réduite et inconnues conservées.**

Le [plan REG-13](../ROADMAP.md#reg-13--revue-des-propositions-différées-par-lots-1er-janvier-2027) a été publié avant le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu privé n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Comprendre ce qui reste à lire

REG-12 conserve toutes les propositions et les observations de son premier échantillon.
REG-13 utilise cette trace pour préparer les fiches encore différées.
**Différée** signifie que la proposition est conservée, mais que sa revue visuelle reste à faire.
Ce statut ne signifie ni absence d’objet, ni refus scientifique.

| État | Ce qu’il indique | Ce qu’il ne prouve pas |
|---|---|---|
| Proposition au registre | Le rapport la conserve | Ses images ont été examinées |
| Fiche produite | Ses médias existent | Une personne ou Codex les a lus |
| Atlas examiné | Une vue réduite a été consultée | Une inspection native pleine résolution |
| Planche détaillée examinée | La planche nommée a été consultée | Une nouvelle mesure ou une identité |
| Observation conservée | Une note est liée à un média | Une découverte ou une validation indépendante |

Un **atlas** regroupe des vues réduites de quatre fiches au maximum.
Il facilite la lecture d’ensemble ; les planches détaillées restent disponibles.

![Schéma fictif : historique vérifié, partition fixée, lots plafonnés, huit poses par fiche, atlas et observations liées](images/revue-propositions-differees.svg)

**Lire sans image.** Le programme vérifie les propositions et les observations antérieures.
Il écarte du travail restant seulement les propositions dont les observations ont une provenance vérifiée.
Il fixe tous les lots avant de lire les pixels.
Chaque lot contient au plus douze fiches et conserve les huit poses par fiche.
Les atlas montrent les vues natives sans annotation et les vues recalées marquées.
Les notes indiquent le média consulté, sa résolution et les inconnues.
Le dessin est fictif ; il ne montre aucune observation réelle.

## 2. Vérifier l’historique avant de continuer

Le programme lit quatre fichiers **JSON**, des fichiers contenant des valeurs nommées.
Ils conservent la recherche REG-11 figée, le résultat REG-12, ses observations et le contrat des copies.
Une **empreinte** résume les octets d’un fichier pour vérifier qu’il reste identique.
Les observations antérieures doivent être liées au registre et aux empreintes des planches consultées.

Une fiche simplement produite ne suffit pas pour déclarer sa revue terminée.
Un historique incomplet ou sans provenance bloque la préparation.
Les refus restent visibles ; le programme ne les remplace pas par une réussite.

Le nouveau manifeste conserve le texte exact du manifeste REG-12 et vérifie son empreinte.
Il évite ainsi un cinquième fichier externe tout en gardant le lien historique.
Le texte historique intégré participe au budget JSON cumulé.
Un **manifeste** est une liste qui fixe les entrées et les paramètres attendus.
Les modèles, positions et décisions sources restent inchangés.

## 3. Fixer tous les lots avant les images

Une **partition** répartit ici le travail restant en lots sans répétition.
Le programme conserve le classement historique : traînées par identifiant, puis soutien, résidu et identifiant.
Le **soutien** compte les poses avec une position conservée dans la proposition.
Le **résidu** décrit l’écart au modèle déjà enregistré ; il n’est pas recalculé pour ce classement.

Les observations REG-12 vérifiées déterminent seulement les propositions déjà examinées.
Toutes les autres restent dans la partition scellée.
**Scellée** signifie que les membres des lots sont fixés et leur empreinte conservée avant lecture des pixels.
Le résultat des images ne change pas la sélection du lot suivant.

Un seul mandat et un plan publié couvrent l’extension et ses lots successifs.
Aucun nouvel accord n’est demandé pour chaque opération courante déjà autorisée.
Un lot interrompu garde sa trace et son point de reprise ; aucune relance automatique n’est prévue.

## 4. Lire les vues avec leurs limites

Le moteur de galerie REG-12 reste intact.
Chaque lot lui fournit seulement les propositions prévues pour son affichage.
Le registre complet reste conservé ; ce sous-ensemble n’est pas une nouvelle recherche.

Chaque fiche représente les huit poses.
Une pose sans position conservée reste visible comme contexte.
Cela ne signifie ni absence de détection dans le catalogue, ni absence d’objet dans l’image.
Le programme ne fabrique pas de position pour remplir ce contexte.

Les planches gardent trois vues : native sans annotation, native marquée et recalée pour affichage.
Le cadrage reste fixe ; le contraste est commun aux poses d’une fiche.
L’interpolation et le contraste changent la vue, pas les mesures sources.
Le GIF garde une cadence artificielle de `700` millisecondes par pose.
Cette cadence n’indique pas une vitesse physique.

L’atlas réduit les vues pour montrer plusieurs propositions ensemble.
Il présente les huit vues natives sans annotation et les huit vues recalées marquées de chaque fiche.
Un **marqueur** indique une position conservée ; son déplacement ne prouve pas que la source lumineuse bouge.
Un détail faible peut devenir illisible dans l’atlas réduit.
Si un détail reste ambigu, ouvrir sa planche et conserver l’inconnue.

Une revue d’atlas n’est pas une inspection native pleine résolution.
Elle ne prouve pas l’absence de mobile faible et ne remplace pas une mesure astronomique.
Un partage exact de détection ou un voisin descriptif ne donne pas une identité physique.

## 5. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés qui veulent comprendre la reprise d’une revue.
**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Si la sortie existe déjà, choisir un autre dossier neuf et conserver les anciens résultats.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/review_batches_demo.py --output local/reg13-review-demo
```

**Résultat attendu.** La sortie contient `summary.json`, deux lots `B001` et `B002`, ainsi que leurs médias.
L’historique déclaré et les positions de cet exercice sont entièrement fictifs.
Ils ne sont pas des sorties de détecteur ou la preuve d’une ancienne inspection réelle.
L’exercice ne lance ni détecteur, ni ajustement de recalage.

L’exemple contient `29` propositions déclarées.
Son historique simule `12` fiches déjà examinées, avec des empreintes de planche fictives.
Ce sont des données d’essai déclarées, pas des preuves d’ancienne inspection.
Les `17` propositions restantes forment un lot de `12` fiches et un lot de `5`.
Les `26` copies d’une même proposition ponctuelle ne représentent pas autant d’objets ou de récupérations.

2. Afficher le résumé de l’exercice.

```powershell
$summary = Get-Content -LiteralPath local/reg13-review-demo/summary.json -Raw | ConvertFrom-Json
$summary.partition | Select-Object source_proposal_count, remaining_count | Format-List
$summary.batches | Select-Object batch_id, generated, status, copies_unchanged | Format-Table
```

**Résultat attendu.** Le résumé affiche `29` propositions sources et `17` propositions restantes.
Les lots `B001` et `B002` affichent respectivement `12` et `5` fiches produites, `complete` et des copies intactes.
Chaque lot décode les mêmes huit images une fois ; l’exercice effectue donc seize décodages de travail au total.
Ces fiches sont produites ; le générateur ne prétend pas les avoir examinées visuellement.

3. Afficher l’empreinte de la partition figée.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg13-review-demo/B001/batch-plan.json
```

**Résultat attendu.** `Hash` correspond à `partition_sha256` dans `B001/result.json`, sans tenir compte des majuscules.
La partition est figée avant lecture des pixels.

### Retrouver les fichiers et champs

`summary.json` utilise le schéma `gar-fictional-review-batches-summary-1`.
`declared_history_not_actual_inspection=true` rappelle la nature déclarée de l’historique fictif.
`partition` conserve `source_proposal_count`, `previous_inspected_ids`, `remaining_count` et `batches`.
Chaque lot garde `batch_id` et `proposal_ids` ; ses membres restent fixés avant pixels.

`B001/result.json` utilise le schéma `gar-review-batch-run-1` ; `B002/result.json` suit la même structure.
`batch` décrit le lot demandé ; `partition` conserve toute la répartition et `partition_sha256` son empreinte.
La partition se trouve aussi dans `B001/batch-plan.json`.
`B001/progress.json` garde les étapes enregistrées ou la dernière étape atteinte.

`gallery.gallery.generated_count` compte les fiches produites, pas les fiches examinées.
`gallery.atlases` conserve leurs fichiers, propositions et époques.
`display_crop_pixels=104` et `source_crop_pixels=208` décrivent la réduction d’affichage de l’atlas.
`full_native_resolution_inspection=false` empêche de présenter cet atlas comme une inspection native pleine résolution.

`B001/gallery/index.md` relie les planches détaillées et les GIF.
`B001/gallery/batch-gallery.json` relie aussi les atlas.
Les fichiers `card-01.png` et `card-01.gif` commencent le lot ; les numéros sont locaux à chaque lot.
Les atlas sont nommés `atlas-01.png`, puis les numéros suivants.
Une entrée d’atlas donne `file`, `proposal_ids`, `epochs` et ses deux vues.

`decoded_frames=8` s’applique à un lot.
`detector_calls=0` et `registration_fit_calls=0` indiquent l’absence de nouvelle recherche ou d’ajustement.
`copies_unchanged`, `copy_hashes_before/after` et `json_inputs_unchanged` conservent les contrôles d’intégrité.
`media_sha256` garde les empreintes des médias produits.
`coordinator_visual_review_performed=false` et `human_review_performed=false` distinguent génération et inspection.
Les observations ultérieures restent séparées des résultats figés.

Le code `0` indique les médias du lot produits avec copies intactes.
Le code `2` conserve un refus de média ou une entrée changée.
Une entrée invalide provoque un échec de code `1`.
Aucun de ces codes ne qualifie un objet ou ne prouve sa découverte.

Les [sources de démonstration](../examples/review_batches_demo.py), le [lecteur d’un lot](../examples/run_review_batch.py) et les [tests](../tests/test_review_batches.py) restent consultables.
Les mêmes commandes, exemples, unités et limites s’appliquent au parcours anglais.

## 6. Examiner un lot et conserver une note

1. Lire les identifiants du lot scellé.

**Résultat attendu.** Le lecteur connaît les fiches prévues et le plafond de douze.

2. Ouvrir chaque atlas du lot.

**Résultat attendu.** Les huit poses de chaque proposition restent visibles, avec leur statut de position conservée ou de contexte.

3. Si un détail reste ambigu, ouvrir sa planche détaillée.

**Résultat attendu.** La note distingue la vue réduite de l’atlas et la planche réellement consultée.

4. Comparer la vue sans annotation à la vue marquée.

**Résultat attendu.** Le cercle ne devient pas la seule preuve du déplacement supposé.

5. Consigner les observations et les inconnues.

**Résultat attendu.** La note nomme le média consulté et son empreinte, sans modifier la proposition source.

Une note peut décrire un voisinage compact, une confusion possible ou une limite de contraste.
Elle distingue l’observation de l’hypothèse.
Une proposition ambiguë reste ambiguë ; le programme ne la rejette pas automatiquement.

## 7. Limiter les ressources et dépanner

| Élément | Limite conservée |
|---|---:|
| Fenêtres | `1` |
| Poses par chargement | `8` |
| Fiches par lot | Au plus `12` |
| Fiches par atlas | Au plus `4` |
| JSON externes scellés | `4` |
| Manifeste d’exécution | Au plus `1` Mio |
| Taille d’un JSON | Au plus `8` Mio |
| Taille cumulée des JSON | Au plus `32` Mio |
| Taille d’une copie FITS | Au plus `32` Mio |
| Taille cumulée des copies par chargement | Au plus `256` Mio |
| Durée surveillée par lot | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Ces bornes de ressources concernent les essais surveillés ; la commande fictive seule ne fournit pas cette garde.
Les lots se succèdent ; ils ne lancent pas de calculs parallèles.
Les huit copies sont chargées une fois par lot, en lecture seule.
Les empreintes sont vérifiées avant et après ; les copies ne sont jamais réécrites.
Les nouveaux médias, coordonnées, heures et notes réels restent privés sous `local/`.
Les figures publiques sont fictives et disposent d’une description textuelle.

| Symptôme | Action et résultat vérifiable |
|---|---|
| Python introuvable | Reprendre l’installation ; vérifier l’environnement local |
| Sortie déjà présente | Choisir un dossier neuf ; conserver les anciens résultats |
| Historique sans provenance | Garder le blocage ; ne pas déclarer la fiche examinée |
| Empreinte différente | Conserver le refus avant pixels ; ne pas remplacer l’empreinte |
| Lot inconnu ou modifié | Relire la partition scellée ; ne pas choisir d’autres propositions après résultat |
| Détail illisible dans l’atlas | Ouvrir la planche ; nommer la résolution réellement consultée |
| Pose sans position conservée | Lire le contexte ; ne pas inventer une position ou une absence d’objet |
| Arrêt de ressources | Conserver la progression et le motif ; ne pas relancer automatiquement |

## 8. Bilan et portée

**Exercice fictif exécuté.** Les deux lots terminent avec des copies intactes.
Ils produisent leurs fiches et atlas sans détecteur ou ajustement.
Un atlas et une planche détaillée ont été ouverts pour vérifier la lecture.
Les GIF produits conservent tous huit poses à `700` millisecondes chacune, selon le contrôle de leurs fichiers.
Leurs structures ont été vérifiées ; aucune lecture animée complète n’est revendiquée.
L’historique antérieur reste une donnée d’essai déclarée, pas la preuve d’une ancienne inspection réelle.
Les enregistrements copiés ne représentent pas autant d’objets ou de récupérations.

**Revue réelle par lots terminée.** Toutes les propositions différées de la fenêtre retenue ont été parcourues dans les atlas.
La partition fixée est couverte une fois, sans reprendre l’échantillon REG-12 déjà examiné.
Chaque atlas consulté conserve ses liens aux propositions et aux empreintes des médias.
La portée reste une inspection interne d’atlas à résolution réduite, pas une inspection native pleine résolution.
Les planches détaillées restent disponibles ; elles ne sont pas toutes présentées comme ouvertes.

À la résolution consultée, aucun mobile naturel distinct n’est établi.
Les contextes montrent des sources compactes ou voisines persistantes, du bruit et des variations de contraste.
Des structures linéaires visibles restent non identifiées.
Aucun nouveau candidat distinct ou objet physique identifié n’est annoncé.
Ces observations ne prouvent pas l’absence de mobile faible.
Elles restent dans les notes privées du coordinateur Codex, liées aux atlas consultés.

Copies, JSON, modèles, propositions et décisions sources restent intacts.
Aucun détecteur, ajustement ou nouvelle association temporelle n’est relancé.
Seuils et plafonds restent inchangés, sans accès USB ou réseau d’analyse.
Un lancement a été refusé avant les FITS : le manifeste intégré avait perdu ses retours de ligne d’origine.
La conservation de ses octets exacts a corrigé la liaison, sans changer partition ou paramètres scientifiques.
La trace de ce refus reste conservée.

Les `574` tests ciblés et historiques passent.
Un avertissement attendu concerne un FITS fictif volontairement tronqué, pas les copies réelles.
Les contrôles logiciels ne constituent pas une validation astronomique indépendante.

Une partition complète, une galerie complète et une revue visuelle complète sont des états différents.
Même tous les atlas consultés ne deviennent pas une inspection pleine résolution ou une mesure de sensibilité.
Les observations du coordinateur Codex sont une revue interne par l’assistant.
Elles ne constituent ni une inspection humaine ni une validation scientifique indépendante.
Les propositions, leurs positions et leurs décisions sources restent conservées.

UTC désigne le temps universel coordonné ; il reste non qualifié ici.
L’**astrométrie absolue** relie des positions aux coordonnées célestes ; elle reste aussi non qualifiée.
Aucune identification externe, nouvelle recherche, modification de seuil ou exécution COM-01 n’appartient à cette étape.

**Suite proposée REG-14, non exécutée.** Préparer un contrôle positif naturel sur la fenêtre locale de comète connue.
Un **contrôle positif** vérifie si une méthode retrouve un signal connu dans ses conditions prévues.
Utiliser les preuves locales déjà autorisées pour vérifier l’admissibilité et fixer les paramètres avant l’essai.
Ne pas lancer de nouvelle requête de catalogue, d’accès USB ou de fouille générale.
Cette préparation ne déclare pas la comète récupérée ; son mandat et son plan doivent précéder l’exécution.

Le [chapitre 119 du tutoriel](TUTORIEL.md#119-poursuivre-la-revue-par-lots-sans-nouvelle-recherche--reg-13) accompagne cet exercice.
La [feuille de route actuelle](../ROADMAP.md) distingue les étapes proposées, exécutées et encore ouvertes.
Les phrases courtes et le schéma ne démontrent ni conformité WCAG, certification ISO ou compréhension enfant.
