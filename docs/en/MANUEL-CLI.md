# Read and publish the CLI manual in four formats

[French source](../MANUEL-CLI.md).

**Purpose.** Find a command, understand its limits and rebuild the same manual as PDF, HTML, man and Info.
A **CLI** lets you type a command in a terminal.
The [EN](../dita/en/manual.ditamap) and [FR](../dita/fr/manual.ditamap) DITA maps are the manual’s editorial sources.
Other Markdown documents and the complete tutorial remain separate.

This guide indexes sources and repeats their publishing instructions.
Generated outputs are not sources to correct by hand.
The manual confirms no identity, motion, clock or natural positive control.
The accompanied goal from age 10 establishes neither a verified school level nor a beginner trial.

## 1. Choose an entry point

The published outputs can be read directly:

| Language | PDF | Offline HTML | man | Info |
|---|---|---|---|---|
| FR | [PDF manual](../manual-cli/fr/pdf/manual.pdf) | [HTML entry](../manual-cli/fr/html/index.html) | [gar(1)](../manual-cli/fr/man/man1/gar.1) | [GNU Info](../manual-cli/fr/info/gar.info) |
| EN | [PDF manual](../manual-cli/en/pdf/manual.pdf) | [HTML entry](../manual-cli/en/html/index.html) | [gar(1)](../manual-cli/en/man/man1/gar.1) | [GNU Info](../manual-cli/en/info/gar.info) |

To retain offline reading, keep the complete HTML folder and its subfolders.
The man and Info files need suitable readers; they are not installed automatically.

| Need | Where to go |
|---|---|
| Learn with help | [Beginner path](DEMARRER-DE-ZERO.md) and [separate complete tutorial](TUTORIEL.md) |
| Read terms and limits | [EN](../dita/en/manual-vocabulary.dita) and [FR](../dita/fr/manual-vocabulary.dita) DITA vocabulary, [loading budget](BUDGET-CHARGEMENT.md) and [timestamps](CONTRAT-HORODATAGES.md) and [archive search contract](CONTRAT-FOUILLE-ARCHIVES.md) |
| Look up a command | The twelve references below; man pages are generated from these same topics |
| Prepare examples | [Canonical synthetic workshops](../dita/en/manual-examples.dita) and [S1 guide](OBSERVER-SEANCE-COMPLETE.md) |
| Edit or rebuild | [EN](../dita/en/manual-publishing.dita) and [FR](../dita/fr/manual-publishing.dita) DITA publishing and [CONTRIBUTING](../../CONTRIBUTING.en.md) |

Diátaxis distinguishes tutorial, how-to guide, reference and explanation; troubleshooting starts from a symptom.
Links to other repository documents are supplementary resources.
In offline outputs, Markdown that is not bundled becomes an explicit optional external link.
Reading the HTML manual does not depend on Internet access.

![Bilingual conceptual diagram: canonical DITA topics to PDF2/FOP, offline HTML5, man pages and GNU Info](../images/schema-manuel-structure.svg)

**Read without the image.** The map organises concepts, tasks, references and troubleshooting.
The same validated sources produce four formats; every output then needs its own reading check.
In a terminal, captions, alternative text and descriptions convey figures.
The diagram represents no observation or scientific measurement.

## 2. Read help and the twelve references

From a [prepared installation](../../README.en.md#start-with-synthetic-data), open PowerShell at the project root.

```powershell
.\.venv\Scripts\gar.exe --help
.\.venv\Scripts\gar.exe --version
.\.venv\Scripts\gar.exe inventory --help
$LASTEXITCODE
```

**Expected result.** Help lists twelve subcommands, then `inventory` arguments; the package version is displayed.
Help and version return `0` without analysing a frame.
Current messages are not silently translated.

| Command | EN source | FR source |
|---|---|---|
| `inventory` | [EN](../dita/en/cmd-inventory.dita) | [FR](../dita/fr/cmd-inventory.dita) |
| `archive-survey` | [EN](../dita/en/cmd-archive-survey.dita) | [FR](../dita/fr/cmd-archive-survey.dita) |
| `archive-gallery` | [EN](../dita/en/cmd-archive-gallery.dita) | [FR](../dita/fr/cmd-archive-gallery.dita) |
| `sessions` | [EN](../dita/en/cmd-sessions.dita) | [FR](../dita/fr/cmd-sessions.dita) |
| `timing` | [EN](../dita/en/cmd-timing.dita) | [FR](../dita/fr/cmd-timing.dita) |
| `wcs` | [EN](../dita/en/cmd-wcs.dita) | [FR](../dita/fr/cmd-wcs.dita) |
| `workset` | [EN](../dita/en/cmd-workset.dita) | [FR](../dita/fr/cmd-workset.dita) |
| `astrometry` | [EN](../dita/en/cmd-astrometry.dita) | [FR](../dita/fr/cmd-astrometry.dita) |
| `register` | [EN](../dita/en/cmd-register.dita) | [FR](../dita/fr/cmd-register.dita) |
| `gaia-frames` | [EN](../dita/en/cmd-gaia-frames.dita) | [FR](../dita/fr/cmd-gaia-frames.dita) |
| `time-evidence` | [EN](../dita/en/cmd-time-evidence.dita) | [FR](../dita/fr/cmd-time-evidence.dita) |
| `moving-synthetic` | [EN](../dita/en/cmd-moving-synthetic.dita) | [FR](../dita/fr/cmd-moving-synthetic.dita) |

Every reference contains an example actually executed on synthetic workshops, with its observed code and report.
Shared preparation uses five unchanged public generators.
Verification used genuine calculations through the CLI parser, not help alone.
Only the new-directory prefix is adapted in the public recipe.
Some diagnostics retain code `2`; no score on a real observation is promised.

## 3. Prepare publishing tools if needed

Reading outputs does not require Java, DITA-OT or Texinfo.
To rebuild, prepare Python 3.12 or later and the `.venv` environment with the project installation guide.
These steps come from the DITA publishing topic; keep the same PowerShell window.
The local/doc-tools directory must be absent for this initial preparation.

1. If .venv is absent, create the environment with Python 3.12 or later.

```powershell
if (-not (Test-Path -LiteralPath '.venv/Scripts/python.exe')) {
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'Python environment creation failed.' }
}
```

Expected result: .venv/Scripts/python.exe exists; preserve any error before continuing.

2. Install the documentation dependency in that environment.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/docs-tested.txt
if ($LASTEXITCODE -ne 0) { throw 'Documentation dependency installation failed.' }
```

Expected result: lxml is installed in .venv; this publication needs no additional scientific dependency.

3. Download the ten locked resources into a new cache.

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

Expected result: three ZIPs, six TTF fonts and their licence are downloaded; no archive is extracted yet.

4. Check every hash before any extraction.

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

Expected result: the message confirms ten matching hashes. Otherwise stop and preserve files and errors.

5. If hashes match, extract archives and place fonts.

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

Expected result: all three tests display True. DITA-OT, JRE, grammars and fonts occupy their locked destinations.

6. With WSL Ubuntu already prepared, read GNU tool versions.

```powershell
wsl.exe -d Ubuntu --exec /usr/bin/makeinfo --version
wsl.exe -d Ubuntu --exec /usr/bin/info --version
wsl.exe -d Ubuntu --exec /usr/bin/groff --version
```

Expected result in the checked environment: makeinfo/Info 7.1 and groff 1.23.0. An error requires reviewing this prerequisite.

7. Generate the local configuration with the project configurator.

```powershell
.\.venv\Scripts\python.exe scripts/configure_manual_tools.py
$LASTEXITCODE
```

Expected result: code 0 and local/doc-tools/manual-tools.json produced. dita-java.args and fop-fonts.xml are also generated locally.

If a cache exists, preserve its files and evidence. Do not replace a hash to pass a check.
With an already checked configuration, go directly to the build in section 4.

The lock pins the portable tool profile:

- [Official DITA-OT 4.4.2, optional external resource](https://github.com/dita-ot/dita-ot/releases/tag/4.4.2), with Apache FOP included.
  Verify the ZIP SHA-256 before extraction: `9b2b2a1d883cf25eb690eb7fa2386d37c04ce4fd55f606dd853660c45d18c3a3`.
- [Portable Temurin 21 JRE, optional external resource](https://adoptium.net/temurin/releases/?version=21); DITA-OT requires Java 17 or later.
  Choose a ZIP archive and verify its official hash before extraction; no system installer is prescribed.
- Noto Sans and Noto Sans Mono fonts, with licences, in the local FOP configuration.
- GNU makeinfo/texi2any 7.1, GNU Info 7.1 and groff 1.23.0 in WSL Ubuntu 24.04.1 in the checked environment.
  Native Windows GNU Info reading is not claimed as tested.

The [configurator](../../scripts/configure_manual_tools.py) produces the local configuration from [manual-tools.lock.json](../../requirements/manual-tools.lock.json).
It writes Java arguments, FOP font configuration and manual-tools.json without downloading or installing anything.
[tools.example.json](../dita/publishing/tools.example.json) illustrates the format with fictional paths; do not copy it as a ready configuration.
Versions and hashes are recorded in local evidence; this guide does not redistribute tools.
Do not execute the 14-link kit’s script: it is not this publication pipeline.

## 4. Build both languages with one command

With prerequisites ready, choose an output that does not yet exist under `local/`.

```powershell
powershell -File .\scripts\build-cli-manual.ps1 -Output .\local\manuals-man4-01
```

The [wrapper](../../scripts/build-cli-manual.ps1) handles FR and EN from their maps.
It defaults to `.venv/Scripts/python.exe` and `local/doc-tools/manual-tools.json`.
Its `-Python` and `-ToolsConfig` options select prepared tools; they are not `gar` options.
Sources pass official offline XSD validation and graph checks before publication.
The pipeline uses **DITA-OT PDF2/FOP, HTML5, roff and GNU Texinfo**, without LaTeX for the manual.
The `.texi` is generated, never editorial. The scientific article and its LaTeX pipeline remain separate and intact.

## 5. Locate outputs and preserve refusals

Under the selected destination, expected outputs are:

| Language | Format | Relative path | Reading evidence to record |
|---|---|---|---|
| FR | PDF | `fr/pdf/manual.pdf` | Pages, accents, bookmarks, contents and cross-references |
| EN | PDF | `en/pdf/manual.pdf` | Pages, accents, bookmarks, contents and cross-references |
| FR | HTML5 | `fr/html/index.html` | Offline opening and followed local links |
| EN | HTML5 | `en/html/index.html` | Offline opening and followed local links |
| FR | man | `fr/man/man1/gar.1` and twelve `gar-commande.1` | Rendering and reading all thirteen pages |
| EN | man | `en/man/man1/gar.1` and twelve `gar-command.1` | Rendering and reading all thirteen pages |
| FR | Info | `fr/info/gar.info` | Top, menu, node and cross-reference followed in a reader |
| EN | Info | `en/info/gar.info` | Top, menu, node and cross-reference followed in a reader |

**Checks on 3 December 2026.** The single command produced all four formats in both languages.
XSD and graph checks passed; input hashes remained unchanged.

| Material | Check performed | Retained limit |
|---|---|---|
| FR/EN PDF | 33 pages per language; pages inspected in contact sheets and detailed samples; complete figure; 28 bookmarks and links checked structurally | Clicking internal cross-references still needs checking in an interactive reader |
| PDF fonts | Noto Sans and Noto Sans Mono embedded as Unicode subsets; no PDFX008W substitution warning | This check does not establish PDF/UA |
| FR/EN HTML | Offline `file://` opening; no overflow at 390 pixels; figure loaded; keyboard and visible focus checked | This limited path is not a WCAG audit |
| FR/EN man | All 26 pages render with code `0` in groff | 14 pages report `cannot adjust line` for long links; retain this warning |
| Info | Menu and cross-reference followed in GNU Info in French and English | Native Windows reading is not tested |

Evidence separates rendering, structural checks and interactions actually performed.
The beginner trial, WCAG audit, PDF/UA and formal ISO review remain open.
A failed stage retains its log; independent checks can continue, with a nonzero final code if output is incomplete.
Do not publish a partial result as a complete manual.

| Symptom | Useful action and result to check |
|---|---|
| Missing tool or configuration | Review prerequisites and paths; no implicit download is started |
| Refused hash or XSD | Preserve file and log; bypass no check |
| Output already exists | Keep earlier results and choose a new destination |
| PDF, HTML, man or Info failure | Read that format’s report; preserve results and errors from other formats too |
| Scientific command code `2` | Read its contract and report; some diagnostics remain unqualified after writing |

## 6. Edit and check without creating two sources

Edit FR/EN DITA topics and public images under `docs/images/`.
Preserve alternative text, description, caption and a text equivalent for terminals.
Local stylesheets are under [publishing/](../dita/publishing/).
Do not separately maintain man pages, HTML, PDF, `.texi` or Info.
The [writing rules](REDACTION-ACCESSIBLE.md) and [bilingual tracker](BILINGUISME.md) preserve facts, commands, units and limits.

The target remains WCAG 2.2 AA with reading criterion 3.1.5 AAA; the accompanied goal from age 10 stays separate.
Check keyboard, focus, contrast and narrow-screen reading for each material; a beginner trial stays open without evidence.
DITA or PDF2 does not automatically establish WCAG compliance, PDF/UA, formal ISO review or child comprehension.
[Data](DONNEES.md) stay protected; [project](../../LICENSE-NOTICE.en.md) and [third-party](LICENCES-TIERCES.md) licences remain separate.
The [DITA bibliography](../dita/en/manual-bibliography.dita) provides official sources.
