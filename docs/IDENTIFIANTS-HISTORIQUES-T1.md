# Distinguer la mesure et sa recette

[English version](en/IDENTIFIANTS-HISTORIQUES-T1.md).

**But.** Retrouver les résultats originaux et les règles historiques, sans relancer le calcul ou ouvrir une image.
Ce guide accompagne `0.17.0-alpha.38`, équivalent de paquet `0.17.0a38`.
Le [plan S34](../ROADMAP.md#t1-s2d-34--distinguer-clé-de-mesure-et-identifiant-de-recette) fixe le périmètre avant code.
**État : lecture fictive terminée ; lecture réelle interrompue par manque de mémoire libre.** Le bilan reste partiel.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer les formats et trois sortes de preuve

Un format décrit les champs attendus dans un document.
Un schéma donne ici le nom exact de ce format.
Un reçu fictif décrit un exercice ; un rapport réel conserve le résultat d’un calcul sur des copies locales.
Le lecteur distingue ces deux documents, sans réécrire leur contenu.

| Type déclaré | Schéma natif attendu | Portée |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Exercice fictif seulement |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Rapport réel local, sous les limites de ses enregistrements |

Chaque type exige son propre schéma ; un couple croisé ou inconnu est refusé.
Les champs du reçu fictif ne deviennent jamais une preuve d’exécution historique réelle.
Le [blocage S32](RETROUVER-CALCUL-ORIGINAL-T1.md) reste conservé, sans correction ou nouvelle tentative de cet ancien lecteur.
Le [blocage réel S33](HISTORIQUES-NATIFS-T1.md) reste aussi conservé.
Ce guide décrit un lecteur distinct, préparé après publication de son propre plan.

### Reconnaître les sortes de preuve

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

![Schéma conceptuel : clés de mesures distinctes, recette commune et sélection par identité explicite](images/identifiants-historiques-t1.svg)

**Lire sans image.** Le premier bloc distingue deux clés de mesure.
Le second montre une recette commune, conservée comme métadonnée.
Le troisième rappelle les quatre éléments de l’identité sélectionnée.
Le quatrième conserve les documents et leurs empreintes ; le dernier distingue les trois sortes de preuve.
Le lecteur suit seulement les liens déclarés entre documents.
Une preuve enregistrée cite son JSON et son champ ; une règle cite une source identifiée et ses lignes.
Un constat manquant garde son périmètre, sans devenir une hypothèse favorable.
Le dessin représente le contrat de lecture, pas une capture d’application ou un résultat astronomique.

## 2. Distinguer l’étiquette de la mesure et la recette

Deux gâteaux peuvent suivre la même recette.
Leurs étiquettes distinguent les gâteaux ; le nom de recette explique seulement comment ils sont préparés.
Dans cet exemple fictif, `mesure-A` et `mesure-B` peuvent partager `recette-commune`.
Cette analogie explique les identifiants ; elle ne représente pas un résultat de calcul.

La clé est le nom qui repère une entrée dans un document.
Dans `profiles`, la clé distingue la mesure.
Le champ `profile_id` désigne sa recette ; plusieurs mesures peuvent partager cette recette.
Ce champ est une métadonnée : une information qui décrit le résultat sans choisir son identité.

Le lecteur sélectionne exactement l’époque, la clé déclarée, le groupe et le cas `primary`.
Il ne choisit pas une mesure avec `profile_id` ou avec la proximité de ses nombres.
Si `profile_id` existe, sa valeur doit être une chaîne de texte non vide.
Un espace seul reste une chaîne non vide ; il ne devient jamais une clé de mesure.
Le rapport original conserve ses octets exacts, sans normalisation ou réécriture.
Si ce champ manque, aucune valeur n’est inventée.
La présence d’une recette commune ne supprime pas un refus d’ambiguïté sur les mesures.

### Suivre les liens conservés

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

**Parcours distinct.** Cette recette emploie le lecteur S34, sans modifier les anciens journaux.
La préparation garde le même contrat que S32 ; ses sorties sont nouvelles.
Les vérifications ci-dessous décrivent les sorties attendues ; le bilan final donne les résultats réellement obtenus.

1. Fixer le protocole fictif conservé et les nouvelles sorties.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/identifiants-historiques-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/identifiants-historiques-t1/recovery'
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
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v3.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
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

**À vérifier.** Le schéma est `gar-original-fit-evidence-recovery-v3-1` ; quatre références sont recherchées avec leur identité explicite.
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
| Plusieurs mesures partagent une recette | Garder leurs clés distinctes ; vérifier l’identité explicite |
| `profile_id` manque | Conserver cette absence ; ne pas inventer une recette |
| `profile_id` est vide ou mal typé | Conserver le refus de métadonnée invalide |
| Le type et le schéma diffèrent | Conserver le refus ; ne pas convertir le rapport |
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

## 6. Bilan partiel du 30 décembre 2026

**Lecture fictive terminée.** La copie propre passe `63` tests ; la lecture sélectionnée retourne le code `0`.
Les sources publiées au commit `b90c5cd` restent gelées pendant cette lecture.
Les `4` cas correspondent exactement aux références conservées ; les `14` instantanés correspondent aux empreintes déclarées.
Une revue interne séparée vérifie ce résultat fictif ; elle ne constitue pas une validation scientifique indépendante.

| Catégorie | Nombre de constats fictifs | Sens |
|---|---|---|
| `execution_recorded` | `99` | Champs conservés dans les documents de l’exercice |
| `historical_code_rule` | `165` | Règles statiques des sources identifiées |
| `not_found_in_scope` | `24` | Champs non enregistrés dans les cas originaux examinés |

Ces constats ne sont pas des objets célestes, des mesures supplémentaires ou des preuves d’exécution historique réelle.
Les champs manquants restent manquants ; une couverture complète ne remplit pas les données absentes.
Le défaut trouvé dans le code ne prouve toujours pas quel argument a servi.
Aucune stationnarité, covariance valide ou précision instrumentale n’est établie par ce bilan.

**Statut réel public : interruption par manque de mémoire libre.** Le moniteur arrête le processus avant un rapport complet de récupération.
La réserve requise reste supérieure à `1` Gio de RAM libre ; elle n’est pas abaissée pour terminer le parcours.
Le code `1` consigné provient du moniteur de ressources.
Les gardes sont les contrôles qui surveillent les opérations autorisées.
Le reçu final des gardes manque, car le processus a été interrompu.
Les étapes internes atteintes restent inconnues ; cet arrêt ne fournit pas une attestation complète du respect des gardes.
Le relevé ne permet pas d’attribuer la baisse mémoire au seul lecteur.
Aucun résultat réel complet de récupération n’est donc annoncé.
La source et la trace d’arrêt restent conservées, sans correctif ou nouvelle tentative après sélection.
Les nouveaux détails réels restent privés ; ce guide ne les reproduit pas.

Les bilans et arrêts S32 et S33 restent inchangés ; le parcours S34 conserve aussi son propre arrêt.
Les décisions, seuils et résultats historiques restent inchangés ; aucune référence n’est réadmise ou qualifiée.
Le contrat de cette lecture exclut FITS, chemins d’image, USB et nouveaux ajustements.
Une reprise distincte devra vérifier les ressources avant toute nouvelle lecture sélectionnée.
