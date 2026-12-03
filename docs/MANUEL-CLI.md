# Lire et publier le manuel CLI en quatre formats

[English version](en/MANUEL-CLI.md).

**But.** Trouver une commande, comprendre ses limites et reconstruire le même manuel en PDF, HTML, man et Info.
Une **CLI** permet d’écrire une commande dans un terminal.
Les [maps DITA FR](dita/fr/manual.ditamap) et [EN](dita/en/manual.ditamap) sont les sources éditoriales du manuel.
Les autres Markdown et le tutoriel complet restent distincts.

Ce guide indexe les sources et reprend leurs consignes de publication.
Les sorties générées ne sont pas des sources à corriger à la main.
Le manuel ne confirme ni identité, mouvement, horloge ou contrôle positif naturel.
L’objectif accompagné dès 10 ans ne constitue pas un niveau scolaire vérifié ou un essai débutant.

## 1. Choisir un accès

Les produits publiés se lisent directement :

| Langue | PDF | HTML hors ligne | man | Info |
|---|---|---|---|---|
| FR | [Manuel PDF](manual-cli/fr/pdf/manual.pdf) | [Entrée HTML](manual-cli/fr/html/index.html) | [gar(1)](manual-cli/fr/man/man1/gar.1) | [GNU Info](manual-cli/fr/info/gar.info) |
| EN | [PDF manual](manual-cli/en/pdf/manual.pdf) | [HTML entry](manual-cli/en/html/index.html) | [gar(1)](manual-cli/en/man/man1/gar.1) | [GNU Info](manual-cli/en/info/gar.info) |

Pour conserver la lecture hors ligne, garder tout le dossier HTML, avec ses sous-dossiers.
Les fichiers man et Info demandent un lecteur adapté ; leur installation n’est pas automatique.

| Besoin | Où aller |
|---|---|
| Apprendre avec de l’aide | [Parcours débutant](DEMARRER-DE-ZERO.md) et [tutoriel complet distinct](TUTORIEL.md) |
| Lire les termes et limites | [Vocabulaire DITA FR](dita/fr/manual-vocabulary.dita), [EN](dita/en/manual-vocabulary.dita), [budget de chargement](BUDGET-CHARGEMENT.md) et [horodatages](CONTRAT-HORODATAGES.md) et [contrat de fouille](CONTRAT-FOUILLE-ARCHIVES.md) |
| Consulter une commande | Les douze références ci-dessous ; les pages man sont générées depuis ces mêmes sujets |
| Préparer les exemples | [Ateliers fictifs canoniques](dita/fr/manual-examples.dita) et [guide S1](OBSERVER-SEANCE-COMPLETE.md) |
| Modifier ou reconstruire | [Publication DITA FR](dita/fr/manual-publishing.dita), [EN](dita/en/manual-publishing.dita) et [CONTRIBUTING](../CONTRIBUTING.md) |

Diátaxis distingue tutoriel, guide pratique, référence et explication ; le dépannage part du symptôme.
Les liens vers d’autres documents du dépôt sont des ressources complémentaires.
Dans les produits hors ligne, un Markdown non embarqué devient un lien externe explicite et facultatif.
La lecture du manuel HTML ne dépend pas d’Internet.

![Schéma conceptuel bilingue : sujets DITA canoniques vers PDF2/FOP, HTML5 hors ligne, pages man et GNU Info](images/schema-manuel-structure.svg)

**Lire sans image.** La map organise concepts, tâches, références et dépannage.
Les mêmes sources validées produisent quatre formats, puis chaque produit demande son contrôle de lecture.
En terminal, légende, texte de remplacement et description restituent les figures.
Le schéma ne représente aucune observation ou mesure scientifique.

## 2. Consulter l’aide et les douze références

Depuis une [installation préparée](../README.md#démarrer-avec-des-données-fictives), ouvrir PowerShell à la racine du projet.

```powershell
.\.venv\Scripts\gar.exe --help
.\.venv\Scripts\gar.exe --version
.\.venv\Scripts\gar.exe inventory --help
$LASTEXITCODE
```

**Résultat attendu.** L’aide énumère douze sous-commandes, puis les arguments de `inventory` ; la version du paquet s’affiche.
L’aide et la version rendent `0`, sans analyser de pose.
Leurs messages actuels ne sont pas traduits silencieusement.

| Commande | Source FR | Source EN |
|---|---|---|
| `inventory` | [FR](dita/fr/cmd-inventory.dita) | [EN](dita/en/cmd-inventory.dita) |
| `archive-survey` | [FR](dita/fr/cmd-archive-survey.dita) | [EN](dita/en/cmd-archive-survey.dita) |
| `archive-gallery` | [FR](dita/fr/cmd-archive-gallery.dita) | [EN](dita/en/cmd-archive-gallery.dita) |
| `sessions` | [FR](dita/fr/cmd-sessions.dita) | [EN](dita/en/cmd-sessions.dita) |
| `timing` | [FR](dita/fr/cmd-timing.dita) | [EN](dita/en/cmd-timing.dita) |
| `wcs` | [FR](dita/fr/cmd-wcs.dita) | [EN](dita/en/cmd-wcs.dita) |
| `workset` | [FR](dita/fr/cmd-workset.dita) | [EN](dita/en/cmd-workset.dita) |
| `astrometry` | [FR](dita/fr/cmd-astrometry.dita) | [EN](dita/en/cmd-astrometry.dita) |
| `register` | [FR](dita/fr/cmd-register.dita) | [EN](dita/en/cmd-register.dita) |
| `gaia-frames` | [FR](dita/fr/cmd-gaia-frames.dita) | [EN](dita/en/cmd-gaia-frames.dita) |
| `time-evidence` | [FR](dita/fr/cmd-time-evidence.dita) | [EN](dita/en/cmd-time-evidence.dita) |
| `moving-synthetic` | [FR](dita/fr/cmd-moving-synthetic.dita) | [EN](dita/en/cmd-moving-synthetic.dita) |

Chaque référence contient un exemple réellement exécuté sur des ateliers fictifs, avec son code et son rapport observés.
La préparation commune emploie cinq générateurs publics inchangés.
La vérification a utilisé les vrais calculs via le parseur CLI, pas les seules aides.
Seul le préfixe du dossier neuf est adapté dans la recette publique.
Les codes `2` de certains diagnostics sont conservés ; aucun score sur une observation réelle n’est promis.

## 3. Préparer les outils de publication, si nécessaire

Lire les produits ne demande pas Java, DITA-OT ou Texinfo.
Pour reconstruire, préparer Python 3.12 ou plus récent et l’environnement `.venv` selon l’installation du projet.
Les étapes suivantes viennent du sujet DITA de publication ; conserver la même fenêtre PowerShell.
Le dossier local/doc-tools doit être absent pour cette première préparation.

1. Si .venv est absent, créer l’environnement avec Python 3.12 ou plus récent.

```powershell
if (-not (Test-Path -LiteralPath '.venv/Scripts/python.exe')) {
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'Python environment creation failed.' }
}
```

Résultat attendu : .venv/Scripts/python.exe existe ; conserver toute erreur avant de continuer.

2. Installer la dépendance documentaire dans cet environnement.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/docs-tested.txt
if ($LASTEXITCODE -ne 0) { throw 'Documentation dependency installation failed.' }
```

Résultat attendu : lxml est installé dans .venv ; aucune dépendance scientifique supplémentaire n’est nécessaire pour cette publication.

3. Télécharger les dix ressources du verrou vers un cache neuf.

```powershell
$ErrorActionPreference = 'Stop'
$manualLock = Get-Content -LiteralPath 'requirements/manual-tools.lock.json' -Raw | ConvertFrom-Json
if (@($manualLock.resources).Count -ne 10) {
    throw 'Unexpected manual resource list; preserve the lock file.'
}
$manualCache = 'local/doc-tools'
if (Test-Path -LiteralPath $manualCache) {
    throw 'Documentation cache already exists; preserve its files and evidence.'
}
$manualDownloads = Join-Path $manualCache 'tool-downloads'
New-Item -ItemType Directory -Path $manualDownloads -Force | Out-Null
foreach ($resource in $manualLock.resources) {
    $downloadedFile = Join-Path $manualDownloads $resource.filename
    Invoke-WebRequest -Uri $resource.url -OutFile $downloadedFile -ErrorAction Stop
}
```

Résultat attendu : trois ZIP, six polices TTF et leur licence sont téléchargés ; aucune archive n’est encore extraite.

4. Vérifier toutes les empreintes avant toute extraction.

```powershell
foreach ($resource in $manualLock.resources) {
    $downloadedFile = Join-Path $manualDownloads $resource.filename
    $resourceSha = (Get-FileHash -LiteralPath $downloadedFile -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($resourceSha -ne $resource.sha256) {
        throw ('SHA-256 mismatch; stop before extraction: ' + $resource.filename)
    }
}
'All 10 resource hashes match the lock.'
```

Résultat attendu : le message confirme dix empreintes conformes. Sinon, arrêter et conserver fichiers et erreurs.

5. Si les empreintes concordent, extraire les archives et placer les polices.

```powershell
foreach ($resource in $manualLock.resources) {
    $downloadedFile = Join-Path $manualDownloads $resource.filename
    $resourceSha = (Get-FileHash -LiteralPath $downloadedFile -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($resourceSha -ne $resource.sha256) {
        throw ('Resource changed; stop before extraction: ' + $resource.filename)
    }
    if ($resource.PSObject.Properties.Name -contains 'extract_to') {
        Expand-Archive -LiteralPath $downloadedFile -DestinationPath $resource.extract_to -ErrorAction Stop
    } else {
        New-Item -ItemType Directory -Path $resource.destination -Force | Out-Null
        $installedResource = Join-Path $resource.destination $resource.filename
        if (Test-Path -LiteralPath $installedResource) {
            throw ('Destination already exists; preserve it: ' + $installedResource)
        }
        Copy-Item -LiteralPath $downloadedFile -Destination $installedResource -ErrorAction Stop
    }
}
Test-Path -LiteralPath 'local/doc-tools/dita-ot-4.4.2/bin/dita.bat'
Test-Path -LiteralPath 'local/doc-tools/dita-1.3/tech-content-grammars/catalog.xml'
Test-Path -LiteralPath 'local/doc-tools/fonts/NotoSans-Regular.ttf'
```

Résultat attendu : les trois tests affichent True. DITA-OT, JRE, grammaires et polices occupent les destinations du verrou.

6. Avec WSL Ubuntu déjà préparé, lire les versions des outils GNU.

```powershell
wsl.exe -d Ubuntu --exec /usr/bin/makeinfo --version
wsl.exe -d Ubuntu --exec /usr/bin/info --version
wsl.exe -d Ubuntu --exec /usr/bin/groff --version
```

Résultat attendu dans l’environnement vérifié : makeinfo/Info 7.1 et groff 1.23.0. Une erreur nécessite de revoir ce prérequis.

7. Générer la configuration locale avec le configurateur du projet.

```powershell
.\.venv\Scripts\python.exe scripts/configure_manual_tools.py
$LASTEXITCODE
```

Résultat attendu : code 0 et local/doc-tools/manual-tools.json produit. dita-java.args et fop-fonts.xml sont aussi générés localement.

Si un cache existe, conserver ses fichiers et preuves. Ne pas remplacer une empreinte pour faire passer un contrôle.
Avec une configuration déjà vérifiée, passer directement à la construction en section 4.

Le verrou fixe le profil des outils portables :

- [DITA-OT 4.4.2 officiel, ressource externe facultative](https://github.com/dita-ot/dita-ot/releases/tag/4.4.2), avec Apache FOP inclus.
  Vérifier le SHA-256 du ZIP avant extraction : `9b2b2a1d883cf25eb690eb7fa2386d37c04ce4fd55f606dd853660c45d18c3a3`.
- [JRE Temurin 21 portable, ressource externe facultative](https://adoptium.net/temurin/releases/?version=21) ; DITA-OT demande Java 17 ou plus récent.
  Choisir une archive ZIP et vérifier son empreinte officielle avant extraction ; aucun installateur système n’est prescrit.
- Polices Noto Sans et Noto Sans Mono, avec leurs licences, dans la configuration FOP locale.
- GNU makeinfo/texi2any 7.1, GNU Info 7.1 et groff 1.23.0 sous WSL Ubuntu 24.04.1 dans l’environnement vérifié.
  La lecture GNU Info native sous Windows n’est pas annoncée comme testée.

Le [configurateur](../scripts/configure_manual_tools.py) produit la configuration locale depuis [manual-tools.lock.json](../requirements/manual-tools.lock.json).
Il écrit les arguments Java, la configuration des polices FOP et manual-tools.json sans téléchargement ni installation.
[tools.example.json](dita/publishing/tools.example.json) illustre le format avec des chemins fictifs ; ne pas le copier comme configuration prête.
Les versions et empreintes sont consignées dans les preuves locales ; les outils ne sont pas redistribués par ce guide.
Ne pas exécuter le script du kit de 14 liens : il n’est pas cette chaîne de publication.

## 4. Construire les deux langues avec une commande

Avec les prérequis prêts, choisir une destination encore inexistante sous `local/`.

```powershell
powershell -File .\scripts\build-cli-manual.ps1 -Output .\local\manuals-man4-01
```

Le [wrapper](../scripts/build-cli-manual.ps1) traite FR et EN depuis leurs maps.
Par défaut, il utilise `.venv/Scripts/python.exe` et `local/doc-tools/manual-tools.json`.
Ses options `-Python` et `-ToolsConfig` choisissent des outils déjà préparés ; ce ne sont pas des options `gar`.
Les sources passent la validation XSD officielle hors réseau et les contrôles de graphe avant publication.
La chaîne utilise **DITA-OT PDF2/FOP, HTML5, roff et GNU Texinfo**, sans LaTeX pour le manuel.
Le `.texi` est généré, jamais éditorial. L’article scientifique et sa chaîne LaTeX restent distincts et intacts.

## 5. Repérer les produits et garder les refus

Sous la destination choisie, les sorties attendues sont :

| Langue | Format | Chemin relatif | État de lecture à consigner |
|---|---|---|---|
| FR | PDF | `fr/pdf/manual.pdf` | Pages, accents, signets, sommaire et renvois |
| EN | PDF | `en/pdf/manual.pdf` | Pages, accents, signets, sommaire et renvois |
| FR | HTML5 | `fr/html/index.html` | Ouverture hors ligne et liens locaux suivis |
| EN | HTML5 | `en/html/index.html` | Ouverture hors ligne et liens locaux suivis |
| FR | man | `fr/man/man1/gar.1` et douze `gar-commande.1` | Rendu et lecture des treize pages |
| EN | man | `en/man/man1/gar.1` et douze `gar-command.1` | Rendu et lecture des treize pages |
| FR | Info | `fr/info/gar.info` | Top, menu, nœud et renvoi suivis dans un lecteur |
| EN | Info | `en/info/gar.info` | Top, menu, nœud et renvoi suivis dans un lecteur |

**Vérifications du 3 décembre 2026.** La commande unique a produit les quatre formats dans les deux langues.
Les contrôles XSD et de graphe ont réussi ; les empreintes des entrées sont restées identiques.

| Support | Contrôle réalisé | Limite conservée |
|---|---|---|
| PDF FR/EN | 33 pages par langue ; pages inspectées en planches et échantillons détaillés ; figure entière ; 28 signets et liens contrôlés structurellement | Les clics sur les renvois internes restent à vérifier dans un lecteur interactif |
| Polices PDF | Noto Sans et Noto Sans Mono intégrées en sous-ensembles Unicode ; aucune alerte de substitution PDFX008W | Ce contrôle ne démontre pas PDF/UA |
| HTML FR/EN | Ouverture `file://` hors réseau ; largeur de 390 pixels sans débordement ; figure chargée ; clavier et focus visible contrôlés | Ce parcours limité ne constitue pas un audit WCAG |
| man FR/EN | Les 26 pages rendent avec un code `0` dans groff | 14 pages signalent `cannot adjust line` pour des liens longs ; garder cet avertissement |
| Info | Menu et renvoi suivis dans GNU Info en français et en anglais | La lecture native Windows n’est pas testée |

Les preuves distinguent le rendu, les contrôles structurels et les interactions réellement effectuées.
L’essai débutant, l’audit WCAG, PDF/UA et la revue ISO formelle restent ouverts.
Une étape en échec conserve son journal ; les contrôles indépendants peuvent continuer, avec un code final non nul si la sortie est incomplète.
Ne pas publier une partie comme un manuel complet.

| Symptôme | Action utile et résultat à vérifier |
|---|---|
| Outil ou configuration absent | Revoir les prérequis et les chemins ; aucun téléchargement implicite n’est lancé |
| Empreinte ou XSD refusé | Conserver le fichier et le journal ; ne pas contourner le contrôle |
| Sortie déjà présente | Garder les résultats précédents et choisir une destination neuve |
| PDF, HTML, man ou Info en échec | Lire le rapport de ce format ; conserver aussi les résultats et erreurs des autres formats |
| Code `2` d’une commande scientifique | Lire son contrat et son rapport ; certains diagnostics restent non qualifiés après écriture |

## 6. Modifier et vérifier sans créer deux sources

Modifier les sujets DITA FR/EN et les images publiques sous `docs/images/`.
Conserver texte de remplacement, description, légende et équivalent en texte pour le terminal.
Les feuilles de style locales sont sous [publishing/](dita/publishing/).
Ne pas maintenir séparément les pages man, HTML, PDF, `.texi` ou Info.
Les règles [de rédaction](REDACTION-ACCESSIBLE.md) et le [suivi bilingue](BILINGUISME.md) conservent faits, commandes, unités et limites.

La cible reste WCAG 2.2 AA avec le critère de lecture 3.1.5 AAA ; l’objectif dès 10 ans accompagné reste distinct.
Vérifier clavier, focus, contraste et écran étroit selon le support ; un essai débutant reste ouvert sans preuve.
DITA ou PDF2 ne démontrent pas automatiquement conformité WCAG, PDF/UA, revue ISO formelle ou compréhension par un enfant.
Les [données](DONNEES.md) restent protégées ; les licences [du projet](../LICENSE-NOTICE.md) et [des tiers](LICENCES-TIERCES.md) restent distinctes.
La [bibliographie DITA](dita/fr/manual-bibliography.dita) fournit les sources officielles.
