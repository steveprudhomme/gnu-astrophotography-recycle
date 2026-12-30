# Lire les documents avec moins de mémoire

[English version](en/LECTURE-MEMOIRE-T1.md).

**But.** Retrouver les résultats originaux et les règles historiques, sans relancer le calcul ou ouvrir une image.
Ce guide accompagne `0.17.0-alpha.39`, équivalent de paquet `0.17.0a39`.
Le [plan S35](../ROADMAP.md#t1-s2d-35--lire-un-document-historique-à-la-fois) fixe le périmètre avant code.
**État : lectures fictive et réelle terminées et revues.** Les résultats de lecture ne créent aucun candidat.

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
Le [blocage réel S33](HISTORIQUES-NATIFS-T1.md) et l’[arrêt mémoire S34](IDENTIFIANTS-HISTORIQUES-T1.md) restent aussi conservés.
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

![Schéma conceptuel : pile de fiches de liens, lecture d’un document et limites de la mémoire](images/lecture-memoire-t1.svg)

**Lire sans image.** Le premier bloc remplace une pile de documents ouverts par des fiches de liens.
Le second ouvre un document et en extrait les liens avant de libérer son contenu.
Le troisième rappelle que le parseur conserve un document entier.
Le quatrième distingue les allocations Python de la surveillance Windows ; le dernier garde les trois sortes de preuve.
Les documents restent identifiés par empreinte ; les moteurs historiques ne sont pas exécutés.
Le dessin représente le contrat de lecture, pas une capture d’application ou un résultat astronomique.

## 2. Ouvrir un livre à la fois

JSON est un format texte qui range des données par champs.

Imagine une table où tous les livres restent ouverts en même temps.
La table se remplit, même si tu lis une seule page.
Une autre méthode garde une pile de fiches indiquant quels livres ouvrir ensuite.
Chaque fiche décrit un lien ; elle ne contient pas le livre entier.
Cette analogie représente les documents JSON, sans montrer une image du ciel.

Le lecteur garde les chemins et empreintes des documents déclarés dans des descriptions compactes.
Il ouvre un document lié, relève ses liens et ses déclarations de sources, puis libère son contenu.
Il libère aussi les rapports initiaux après extraction des quatre cas et des descriptions utiles.
Une pile de descriptions de liens remplace ainsi la pile de documents complets.
Les documents d’origine et les critères de sélection restent inchangés.
Le dernier bloc de liens ajouté est examiné en premier.
À l’extraction, un lien invalide peut être refusé plus tôt que dans v3.
Cette différence concerne l’ordre du contrôle ; l’équivalence des résultats valides doit être vérifiée avant sélection.

Le parseur transforme le texte JSON en données que le programme peut lire.
Le parseur standard conserve encore un document entier en mémoire.
Le plus grand fichier reste donc une limite ; le rapport final et les descriptions occupent aussi de la mémoire.
Cette méthode ne garantit pas une mémoire constante pour tout fichier JSON.
Le calcul des empreintes lit des blocs, sans ajouter une copie brute complète du JSON.
L’empreinte est contrôlée à nouveau après sa lecture.

### Mesurer deux choses différentes

Une allocation est une place en mémoire réservée par Python.
Le pic est la plus grande quantité de mémoire mesurée pendant l’essai.
Le banc fictif compare les allocations Python des lecteurs v3 et v4 avec `tracemalloc`.
Sa cible est un pic v4 au plus égal à `65` % du pic v3, à vérifier avant sélection.
Le lecteur v3 est exécuté seulement comme comparaison sur de petites données fictives.
Les résultats attendus doivent rester identiques, sauf le schéma de sortie et l’empreinte du nouveau lecteur.

Un processus est un programme en cours d’exécution.
La RAM est la mémoire de travail de l’ordinateur.
La mémoire du processus et la RAM libre de Windows sont surveillées séparément.
Une allocation Python mesurée ne garantit pas le respect de la réserve de RAM pendant le vrai parcours.
Une réserve insuffisante au départ interdit le lancement.
Une réserve suffisante au départ ne garantit pas toute l’exécution.
Les budgets ne sont pas abaissés pour obtenir une réussite.
Si le processus est interrompu, un reçu final manquant reste explicitement manquant.

### Garder la bonne identité

La clé dans `profiles` sélectionne la mesure avec son époque, son groupe et son cas `primary`.
Le champ `profile_id` décrit la recette ; il ne remplace jamais la clé de mesure.
Le [guide des identifiants](IDENTIFIANTS-HISTORIQUES-T1.md) explique les métadonnées présentes, absentes et invalides.
Les ambiguïtés, empreintes différentes, clés répétées et nombres non finis restent refusés.
Un nombre non fini, comme une valeur infinie, ne représente pas une mesure ordinaire utilisable ici.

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

**Parcours distinct.** Cette recette emploie le lecteur S35, sans modifier les anciens journaux.
La préparation garde le même contrat que S32 ; ses sorties sont nouvelles.
Les vérifications ci-dessous décrivent les sorties attendues ; le bilan final donne les résultats réellement obtenus.

1. Fixer le protocole fictif conservé et les nouvelles sorties.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/lecture-memoire-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/lecture-memoire-t1/recovery'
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
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v4.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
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

**À vérifier.** Le schéma est `gar-original-fit-evidence-recovery-v4-1` ; quatre références sont recherchées avec leur identité explicite.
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
| La RAM libre manque avant le lancement | Conserver le blocage ; garder la réserve prévue |
| Le processus est interrompu | Garder la trace et signaler tout reçu final manquant |
| Le pic Python diminue | Vérifier séparément le processus et la RAM libre sous Windows |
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
Le [journal public](../JOURNAL-CANDIDATS.md) conserve trois associations plausibles avec des satellites connus : KUIPER-00116, STARLINK-1301 et CENTISPACE-1 S13.
Ces associations restent non confirmées ; la trace faible `S04-01` reste non identifiée.
Cette lecture historique retrouve des preuves dans des documents ; elle ne recherche pas de nouveaux objets dans les images.
Elle ne crée aucun candidat, aucune identification ou découverte supplémentaire.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan du 30 décembre 2026

**Lecture fictive terminée.** La copie propre passe `88` tests ; la lecture sélectionnée retourne le code `0`.
Les sources publiées au commit `5f205c6` restent gelées pendant cette lecture.
Les `4` cas correspondent exactement aux références conservées ; les `14` instantanés correspondent aux empreintes déclarées.
Une revue interne séparée vérifie ce résultat fictif ; elle ne constitue pas une validation scientifique indépendante.

| Catégorie | Nombre de constats fictifs | Sens |
|---|---|---|
| `execution_recorded` | `99` | Champs conservés dans les documents de l’exercice |
| `historical_code_rule` | `165` | Règles statiques des sources identifiées |
| `not_found_in_scope` | `24` | Champs non enregistrés dans les cas originaux examinés |

Ces constats ne sont pas des objets célestes, des mesures supplémentaires ou des preuves d’exécution historique réelle.
Les champs manquants restent manquants ; une couverture complète ne remplit pas les données absentes.
Les tests d’équivalence passent sur les données fictives examinées, hors schéma de sortie et empreinte du lecteur.

### Résultat du banc de mémoire fictif

Le banc mesure la même structure de documents fictifs liés, avec `tracemalloc`.
L’unité `B` signifie octet ; ces valeurs décrivent des allocations Python.

| Lecteur | Pic d’allocations Python |
|---|---:|
| v3 | `7468174` B |
| v4 | `2213397` B |

Le pic v4 vaut environ `29.64` % du pic v3 ; la cible maximale de `65` % est respectée sur ce banc.
Cette proportion ne décrit pas la mémoire totale de Windows ou un gain garanti sur tout document réel.
Le parseur conserve un document entier ; le plus grand JSON reste une limite.
La surveillance du processus sélectionné reste distincte de ce banc fictif.

### Statut réel général

**Lecture réelle terminée et revue.** Un rapport complet et un reçu final des gardes sont disponibles.
Les gardes sont les contrôles qui surveillent les opérations autorisées.
Le moniteur consigne des ressources respectées et aucun événement interdit ; les revues internes séparées passent.
Les rapports et sources d’origine sont retrouvés avec leurs empreintes exactes.
Pour les grands documents liés sans valeur citée, la revue séparée vérifie les empreintes par blocs.
Elle ne revérifie pas le sens de leurs pointeurs de déclaration ; le lecteur a parcouru ces documents.
Ce bilan publie seulement le statut général ; les nouveaux détails réels restent privés.
Les sources, les sorties et les preuves restent conservées, sans correctif ou nouvelle tentative après sélection.

Les bilans et arrêts S32, S33 et S34 restent inchangés.
Les décisions, seuils et résultats historiques restent inchangés ; aucune mesure refusée n’est réadmise ou qualifiée.
Une règle statique ou un succès enregistré ne prouve pas une covariance valide ou les options réellement utilisées.
Les options d’exécution non enregistrées restent non retrouvées ; les règles statiques ne les remplacent pas.
Cette récupération n’établit ni incertitudes valides ni optimum atteint.
Ce parcours retrouve des documents ; il ne lance aucune fouille des archives ni nouvelle recherche d’objets dans les images.
Les trois associations plausibles du journal restent non confirmées ; aucune nouvelle découverte n’est établie.
