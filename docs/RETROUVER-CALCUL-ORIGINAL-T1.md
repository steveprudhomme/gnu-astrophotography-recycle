# Retrouver le calcul original et ses règles

[English version](en/RETROUVER-CALCUL-ORIGINAL-T1.md).

**But.** Retrouver les résultats originaux et les règles historiques, sans relancer le calcul ou ouvrir une image.
Ce guide accompagne `0.17.0-alpha.36`, équivalent de paquet `0.17.0a36`.
Le [plan S32](../ROADMAP.md#t1-s2d-32--retrouver-les-rapports-originaux-et-les-règles-historiques) fixe le périmètre avant code.
**État : lecture fictive bloquée avant le rapport de récupération.** La lecture réelle n’a pas été lancée.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer trois sortes de preuve

Un rapport est un document conservé par le programme après son calcul.
Une source est le texte qui décrit le programme ; la lire ne signifie pas l’exécuter.
Un carnet peut noter un résultat ; un plan peut décrire une règle.
Le plan ne prouve pas, à lui seul, quel réglage a servi.

| Catégorie | Ce que le lecteur peut affirmer |
|---|---|
| `execution_recorded` | Une valeur est enregistrée dans le cas original identifié |
| `historical_code_rule` | Une règle ou une valeur par défaut figure dans une source historique identifiée |
| `not_found_in_scope` | L’information n’est pas retrouvée dans les documents effectivement examinés |

Une valeur par défaut est le réglage prévu si aucun autre argument n’est fourni.
Elle ne prouve pas quel argument a réellement servi pendant le calcul.
Une information non retrouvée n’est pas déclarée absente de toutes les archives.
Chaque constat garde sa raison et sa portée, donc la limite de ce qu’il permet d’affirmer.

![Schéma conceptuel : filiation explicite, résultat enregistré, règle historique et information non retrouvée dans le périmètre](images/retrouver-calcul-original-t1.svg)

**Lire sans image.** Le lecteur suit seulement les liens déclarés entre documents.
Une preuve enregistrée cite son JSON et son champ ; une règle cite une source identifiée et ses lignes.
Un constat manquant garde son périmètre, sans devenir une hypothèse favorable.
Le dessin représente le contrat de lecture, pas une capture d’application ou un résultat astronomique.

## 2. Suivre la filiation sans choisir une mesure voisine

La filiation relie un résultat à ses documents parents.
Un chemin indique le fichier ; une empreinte SHA-256 identifie ses octets.
Un pointeur JSON indique où retrouver un champ dans ce document.
Les lignes de source indiquent où lire la règle dans le texte Python.

Le protocole S24 conserve un lien `source_manifest.history`, avec chemin et empreinte.
La recherche suit ce rapport parent et les autres liens JSON explicitement déclarés.
Les identifiants d’époque, d’étiquette, de groupe et du cas `primary` permettent de retrouver les références.
Le lecteur ne choisit jamais une mesure parce que ses nombres paraissent proches.
Si plusieurs cas correspondent, il refuse l’ambiguïté plutôt que choisir un résultat favorable.

Les valeurs extraites sont comparées à leur propre enregistrement original.
Le statut, le message d’arrêt, les paramètres et les compteurs restent ceux du document.
Les tolérances, bornes ou indicateurs manquants ne sont pas inventés.
Un diagnostic ultérieur à centre fixé ne remplace pas le diagnostic original complet.

## 3. Lire la règle historique sans lancer le moteur

Un instantané est une copie exacte d’une version de fichier.
L’index liste les instantanés autorisés, leur chemin d’origine et leur empreinte.
Le préparateur utilise seulement les chemins Python et empreintes déclarés dans la filiation.
Il peut consulter les objets Git locaux pour retrouver les octets exacts.
Git conserve ici les versions du projet ; cette préparation ne télécharge aucune source.
La recherche Git examine au plus `512` versions locales par chemin déclaré.
Le journal précise ce qui a été examiné ; les liens hors périmètre sont consignés sans inspection de leur emplacement.
Une source actuelle différente ne remplace pas silencieusement la version recherchée.
Une version non retrouvée reste signalée avec sa raison.

Le lecteur d’analyse lit les instantanés comme du texte et comme une structure de syntaxe, appelée AST.
Il ne lance ni ancien module, Git, processus secondaire, `exec` ou `eval`.
Il recherche notamment `centre_uncertainty_exceeded`, le motif historique de refus lié à l’incertitude du centre.
Il conserve les règles, constantes, défauts et arguments explicites présents dans le texte identifié.
Une expression non résolue reste limitée à ce que le texte montre ; aucune règle n’est exécutée pour la compléter.
Le seuil n’est jamais déduit des quatre valeurs de mesure.

Un succès enregistré ou une règle retrouvée ne démontre ni stationnarité, covariance valide ou précision instrumentale.
La stationnarité signifie ici une pente locale nulle ; aucun gradient n’est calculé pour l’établir.
Une covariance est un tableau décrivant des variations liées ; aucune matrice n’est reconstruite ou inversée.
Les décisions, paramètres et seuils historiques restent inchangés.

## 4. Refaire la lecture sur l’atelier fictif conservé

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6`, sa bibliothèque standard et Git local pour la préparation.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
L’analyse n’a pas besoin de Git pour lire l’index préparé.

Le [protocole fictif S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) et tous ses documents parents doivent déjà exister.
Ils restent conservés avec leurs chemins et empreintes, sans relancer une ancienne commande de calcul.
Si un atelier manque, suivre son guide dans une copie distincte de sa version et de son environnement.
La nouvelle préparation et le nouveau lecteur restent ceux de la version actuelle.

La base contient l’atelier sur C: ; par défaut, c’est la racine du dépôt courant.
`GAR_BENCHMARK_BASE` désigne cette base ; les nouvelles sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la définition de `$baseAtelier` par son chemin absolu.
Choisir deux dossiers neufs, sans lien symbolique, point de réanalyse, USB ou D:.
Ces liens peuvent rediriger vers d’autres emplacements.
La lecture reste limitée aux références déclarées ; aucun disque ou dossier d’images n’est parcouru.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur.
Les commandes seules ne mesurent pas toutes les ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison, sans modifier ou relancer la recette pour obtenir une réussite.

**Arrêt conservé.** Cette recette documente les commandes du parcours S32 bloqué.
Le témoin sélectionné retourne le code `2` avant toute sortie de récupération.
Ne pas relancer cette version ou modifier les anciens journaux pour contourner cet arrêt.
Un lecteur distinct devra suivre son propre plan publié et ses vérifications.

1. Fixer le protocole fictif conservé et les nouvelles sorties.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/retrouver-calcul-original-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/retrouver-calcul-original-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole et ses parents restent accessibles ; les dossiers de préparation et de résultat n’existent pas encore.

2. Préparer l’index des seules sources historiques déclarées.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le dossier contient `index.json`, les instantanés disponibles sous `snapshots/` et le journal `preparation.json`.
L’index utilise `gar-original-fit-source-index-1` et garde le lien `history` du protocole.
Chaque entrée conserve `original_path`, `sha256`, `snapshot_path`, `status` et `reason`.
Une source disponible doit correspondre exactement à l’empreinte déclarée.
Une source non retrouvée ne reçoit pas une copie actuelle différente.
Cette préparation peut lire Git local ; elle ne lance aucune source historique.

3. Lire les rapports originaux et les sources indexées.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `recovery.json` et le rapport bilingue `report.md` si la lecture termine.
Le code `0` décrit une couverture complète vérifiée, qui peut contenir des informations non retrouvées.
Le code `2` signale une preuve invalide, incohérente ou ambiguë ; conserver son message.
Un refus peut précéder la création du dossier.

4. Lire les compteurs conservés.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-original-fit-evidence-recovery-1` ; quatre références sont recherchées avec leur identité explicite.
Les appariements exacts et les raisons d’absence restent distingués.

5. Lire les preuves et leurs limites.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Chaque constat cite son origine ; résultats enregistrés, règles statiques et informations non retrouvées restent séparés.
Le code retrouvé ne devient pas une preuve d’options réellement utilisées.

## 5. Dépanner sans reconstruire une preuve

| Symptôme | Action et résultat à vérifier |
|---|---|
| Une empreinte diffère | Conserver le refus ; ne pas remplacer la source |
| Un fichier Python historique manque | Garder la raison de non-récupération dans le périmètre |
| Plusieurs cas correspondent | Conserver l’ambiguïté ; ne pas choisir selon les nombres |
| Un champ original manque | Garder l’absence ; ne pas copier un diagnostic ultérieur |
| Un défaut de fonction existe | Le lire comme règle statique, sans preuve automatique de l’appel réel |
| Un seuil paraît déductible | Retrouver sa source explicite ; ne pas l’estimer depuis les résultats |

**Petite vérification.** Une règle présente dans un plan n’est pas le journal de ce qui s’est réellement passé.
Le [bilan S31](AUDITER-INCERTITUDES-T1.md) conserve ses limites ; cette lecture ne réadmet aucune mesure.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Ce travail ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan fictif du 30 décembre 2026

**Lecture fictive bloquée.** La copie propre passe `39` tests ; le parcours sélectionné retourne ensuite le code `2`.
Le message conservé est `Rapport original invalide. / Invalid original report.`
Les sources `60d4e2f4525c543e1b09fce473a45d4bcab43fab` sont publiées avant la lecture et restent gelées pendant celle-ci.

Le lecteur attendait un format inadapté au reçu fictif natif `gar-accepted-witness-synthetic-receipt-1`.
Les jeux de test avaient repris cette mauvaise hypothèse de format.
Les tests réussis ne couvraient donc pas cette différence du document natif sélectionné.
Le refus intervient avant la création de `recovery.json` ou `report.md`.
Les `4` références restent des références recherchées, sans résultat de récupération produit par ce parcours.
Aucune nouvelle classification de règle ou preuve d’exécution n’est obtenue.

Ce blocage concerne le contrat logiciel de lecture ; il ne constitue pas un échec instrumental ou une donnée invalide.
Le source, l’erreur et les preuves sont conservés, sans correctif ou nouvelle tentative après sélection.
Une étape distincte de compatibilité reste à planifier ; elle n’est pas exécutée par ce guide.

**Statut réel public : lecture non lancée.** Aucun FITS, chemin d’image, USB ou nouveau calcul d’ajustement n’est utilisé.
Les décisions, seuils et résultats historiques restent inchangés ; aucune référence n’est réadmise ou qualifiée.
Les nouveaux rapports et détails réels restent privés.
