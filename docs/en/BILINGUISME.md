# Organise French and English versions

[Version française](../BILINGUISME.md).

**Goal.** Make the project readable and reproducible in both languages.
This guide organises the work. It does not claim the entire project is already bilingual or fully reviewed.
The [writing guide](../REDACTION-ACCESSIBLE.md) applies to both versions, preserving the same results and limitations.
The educational aim from age 10 remains separate from certification or testing with children.

## 1. See what exists

An **inventory** lists materials requiring review.
An **English mirror** is a document's English version with a link back to French.
A **snapshot** describes files at a particular commit. A commit is a state recorded in Git.

![Bilingual fictional diagram: inventory, review, translate or comment, then verify; a mirror's presence does not establish equivalence](../images/schema-bilinguisme.svg)

**Description without the image.** The inventory provides a worklist.
A person or agent reviews context. Translation or comments follow in a published work package.
Links, commands, units, results and limitations are checked before integration.
This explanatory drawing contains neither screenshots nor observation data.

The initial manual inventory describes commit `8584e0e`:

| Material | Observed state in that snapshot |
|---|---|
| Markdown | 73 files, including three GitHub templates. |
| Existing FR/EN pairs | Six pairs; presence alone cannot certify equivalence. |
| French documents without English mirrors | 61; translation remains to be done. |
| Visual materials, manuscript and legal reference | 124 identified materials, including 32 SVG, 76 PNG and 12 GIF files. |

Files added after that snapshot appear in the [automatic inventory](../i18n/inventory.json).
It names its observed commit. Do not mix its counts with the older manual snapshot.
The tool does not certify a clean Git working tree; hashes describe the public text read and paths come from the index.
A [new snapshot after batch B](../i18n/inventory-after-b-2026-12-02.json) describes commit `6f820d5`, before batch C.
It lists 454 tracked materials: 99 Markdown files, including 74 sources with 25 detected mirrors; 49 sources still lack a tracked mirror path.
These counts describe paths, not translation quality or completeness. The 169 Python files include 157 existing sources and 12 reading copies.
FITS and binary media are listed without reading their contents. Earlier inventories remain available with their commits.

The targeted [core](../i18n/review-core.json), [pipeline](../i18n/review-pipeline.json) and [document](../i18n/review-documents.json) reviews state their scope and limits.
These internal reviews are neither scientific validation nor exhaustive audits.
Task tracking remains in [ROADMAP](../../ROADMAP.en.md#bilingual-project-in-french-and-english).

## 2. Keep paths stable

| Preserved source | English destination |
|---|---|
| `README.md` | `README.en.md` |
| Other root Markdown | Same name with `.en.md`, for example `INSTALL.en.md`. |
| `docs/UN-GUIDE.md` | `docs/en/UN-GUIDE.md` |
| Example Markdown | Neighbouring file with `.en.md`. |
| Existing Seestar recommendations | Preserve `PROPOSITIONS-SEESTAR-S50.md` and `SEESTAR-S50-FITS-RECOMMENDATIONS.en.md`. |

Every pair receives reciprocal language links.
French paths remain valid. Illustrations can be shared with descriptions in both languages.
Never rename data files to translate them.
Preserve the official `COPYING` text. Translate the project's explanations separately.
Keep official bibliographic titles, proper names, licences and scientific identifiers.

## 3. Use consistent terms

This glossary fixes project terminology. The French version preserves the same distinctions.

| Français | English | Meaning to preserve |
|---|---|---|
| pose | frame | An individual image obtained during an exposure. |
| exposition | exposure | Acquisition or its duration; not the file itself. |
| pixel | pixel | An image cell; specify reference system and origin. |
| séance | session | Frames grouped by configuration and declared-time rules. |
| fenêtre | window | A subset of frames examined together. |
| recouvrement | overlap | Frames shared by two windows; tail closure can change it. |
| inventaire | inventory | A list of entries and their states. |
| manifeste | manifest | Explicit description of files, identifiers and retained evidence. |
| copie | copy | A local analysis file; the original stays intact. |
| empreinte SHA-256 | SHA-256 hash | A code calculated from a file's bytes. |
| provenance déclarée | declared provenance | Recorded origin; a hash alone cannot establish that origin. |
| recalage | registration | Placement in a common reference system using stars. |
| empilement | stack | An image combining several frames. |
| traînée | streak | An elongated shape within one frame; its cause needs review. |
| objet mobile | moving object | An object whose position can vary between frames. |
| forme diffuse | diffuse source | Extended signal; shape alone does not identify its nature. |
| candidat | candidate | A retained proposal requiring review, not a confirmed discovery. |
| correspondance plausible | plausible match | A possible association with limitations and evidence requiring review. |
| non identifié | unidentified | Without supported identification; not necessarily a new object. |
| heure déclarée | declared time | A recorded time without implied clock qualification. |
| horloge qualifiée | qualified clock | A clock evaluated under a documented protocol and error budget. |
| éphéméride | ephemeris | Predicted position at a stated time and observer geometry. |
| étoiles de contrôle réservées | held-out check stars | Stars excluded from fitting and used for checking; not an independent study. |
| bruit | noise | Variations measured with a stated statistic. |
| seuil | threshold | A decision boundary; preserve its value, unit and domain. |
| mémoire résidente | resident memory | A process's physical memory, separate from estimated loading budgets. |
| reprise | resume | Reuse of results with matching inputs, parameters and sources. |
| fictif | synthetic / fictional | A calculated image or invented example, distinct from an observation. |

Keep FITS keywords, commands, Python names, JSON keys, CSV columns and status codes unchanged.
Explain their meaning in each language. Translating the application's displayed text requires a separate contract.
A fully English interface is not yet delivered: some help and messages remain French.

## 4. Comment code precisely

A **comment** explains an instruction without becoming a Python instruction.
A **docstring** is text associated with a module, class or function; tools can display it.
Explain purpose, stages, units, assumptions, refusals and limitations in both languages.
Do not mechanically restate every line.

For a comments-only work package:

1. Save sources and their hashes before work.
2. Publish the plan and file assignments.
3. Add FR/EN explanations without changing calculations or constants.
4. Compare Python structure while removing only docstrings.
5. Review explanations and run appropriate checks.
6. Publish limitations and preserve historical results.

Python structure, called an **AST**, describes instructions recognised by its parser.
Equal structure does not prove every observable behavior identical: `__doc__`, help and hashes can change.
In the survey, editing a comment anywhere in `src/gar/` changes the resume signature.
An earlier checkpoint can therefore be rejected despite unchanged calculations. Preserve its code version and evidence.
Never rewrite an old report to substitute new hashes.

## 5. Reproduce the static inventory

Open PowerShell in the project. Python and Git must be installed.
First follow [installation](../../INSTALL.md) to create the `.venv` environment.
The script examines only Git-tracked files. It never executes Python source contents.
Private folders remain excluded even if a file there was force-tracked.
It does not read FITS, binary images or scientific tables.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$output = Join-Path $projectRoot 'local\inventaire-bilingue-01.json'
& $python .\examples\audit_bilingual_inventory.py --root $projectRoot --output $output
```

**Expected result.** The script prints counts and creates private JSON with relative paths for each material.
Counts depend on the commit. Existing output files and paths outside the repository are rejected.
If output exists, choose `inventaire-bilingue-02.json`. If Git is missing, complete its installation.

```powershell
$inventory = Get-Content -LiteralPath $output -Raw | ConvertFrom-Json
$inventory.source_revision
$inventory.summary
$inventory.all_project_bilingual_verified
```

**Small check.** The final value remains `False`.
`FR:` and `EN:` markers or a mirror file cannot establish translation quality.
Unreadable files, symbolic links and syntax errors retain explicit states.
The inventory excludes its own JSON to avoid recursively hashing itself.

## 6. Continue in small work packages

Priorities: project access and installation, the from-zero learning path, contracts, scientific guides, then other materials.
For code, start with provenance, checks, units and refusals, then extend explanations to engines and reports.
Plan changes to displayed messages or options separately.
Defects found during review retain their own tasks and tests; never hide fixes within a translation.
Real images retain their bytes. Adapt captions and descriptions without fabricating screenshots.
Verify versions against the same facts and limitations before claiming the entire effort complete.

## Six English entry pages

The entry-page batch adds complete English mirrors for README, INSTALL, CONTRIBUTING, GOVERNANCE, VERSIONING and LICENSE-NOTICE.
The [language walkthrough](LIRE-EN-DEUX-LANGUES.md) links all six pairs and explains how to return to French.
The application stays at `0.17.0-alpha.2` / `0.17.0a2`. Current-version notices in INSTALL and GOVERNANCE are updated in both languages; historical version references remain.
The earlier inventories keep their original commit and counts. They are snapshots, not a live translation certificate.
The complete ROADMAP, tutorial and remaining guides continue in separate translation batches. Four rules/journal mirrors are listed below.
Command blocks remain identical, including French comments inside them. The surrounding English text explains their meaning.

## Eight recipe reading copies

The second code-reading batch adds eight recipe copies under `docs/code-bilingue/examples/`.
The [correspondence table](code-bilingue/README.md) lists their preserved originals and roles.
French and English explanations cover provenance, units, checks, refusals and scientific limits.
The sources used by the application, recipes and tests remain intact. At the end of that earlier batch, the index checked twelve pairs, including the four earlier engines.
This does not complete review of all examples or tests. The application stays at `0.17.0-alpha.3`.
A separate possible orbital-sample issue is queued in ROADMAP; no historical calculation or result is changed by these explanations.

## Four complete rules and journal mirrors

Working rules, the changelog, the candidate journal and the writing guide now have complete English mirrors.
They preserve mandates, rights, declared observations, uncertainty and historical results. AGENTS remains an informative translation of the operational source.
The [language walkthrough, chapter 57](TUTORIEL.md#57-read-project-rules-and-journals-in-both-languages) lists the pairs and checks to make.
At the end of batch B, the long tutorial has a complete English mirror: 57 chapters, with commands and figures preserved. The complete roadmap also has its English mirror, including tasks and dated reports.
Existing figures are preserved; English alternatives and descriptions accompany translated prose. Graphic relabelling and interface translation remain separate work.
When a mirrored page changes, check both languages. The original dated inventories retain their commits and counts.

## Eight further reviewed examples

Batch C adds eight reading copies with 24 FR/EN docstrings. The table now links twenty pairs: four engines and sixteen examples.
Checks verify hashes and written instructions. All 157 existing sources are preserved; no scientific recipe rerun.
[Tutorial chapter 58](TUTORIEL.md#58-choose-a-pathway-and-read-examples-in-both-languages) explains choosing a guide and a short code-reading exercise.
The two RC-F3 questions remain separate diagnostic leads, with no established real-data impact.

## Two further complete pathways

The [beginner pathway](DEMARRER-DE-ZERO.md) and [satellite reproduction](REPRODUIRE-SATELLITES.md) have complete English mirrors.
They preserve 34 and 14 command blocks, plus 51 and nine image references, with translated descriptions.
Review clarifies historical version and test notices, slow-profile prerequisites and field quadrants.
The satellite guide distinguishes the earlier pause from the resumption; it also explains epoch filtering before or after observation.
The tutorial reaches 58 translated chapters. Earlier commands are not all rerun with the current version.
Other guides, the interface, GitHub templates and graphic labels remain on the programme.

## A new diagnostic explained in both languages

The RC-F3 review adds an [isolated-measurement guide](ROBUSTESSE-MESURE-LIGNE.md), its mirror and a bilingual diagram.
The helper and tests contain FR/EN explanations. Tutorial chapter 59 presents four synthetic cases and their limits.
The twenty earlier reading copies and their originals remain preserved. This step does not complete the other translations.

## A local check explained in both languages

The [guide to four public measurements](CONTROLE-MESURES-PUBLIEES.md) and its mirror describe method and limits.
The new program and tests have FR/EN comments. Tests use exclusively synthetic files.
Chapter 60 reuses an authorised historical figure with French and English descriptions. No new real media is published.
Other guides and the interface still need translation under ROADMAP’s open tasks.

## Fourteen rule guides and eight explained workshops

Batch D adds fourteen complete mirrors: contracts for inventory, sessions, copies, WCS, astrometry, registration and Gaia comparison; then declared time, evidence, campaign, protocol, provenance, budget and gallery.
The [guide selection](LIRE-EN-DEUX-LANGUES.md#6-read-the-data-rules) links each pair.
Commands remain literal. Translation does not turn declarations, refusals and uncertainties into validations.
Eight additional copies explain the related synthetic workshops; the index reaches 28 pairs.
[Chapter 61](TUTORIEL.md#61-understand-the-rules-and-read-a-synthetic-workshop) offers illustrated reading without running these copies.
Originals and the twenty earlier copies stay intact. Other guides, messages, templates and graphic labels remain to be addressed.

## Trial guides, rights and additional workshops

A [snapshot after batch D](../i18n/inventory-after-d-2026-12-02.json) describes `f3f39cf`, before batch E: 496 items, 119 Markdown files, 76 sources including 43 with tracked mirrors. At that point 33 sources lack mirrors. The 189 Python files include 161 sources and 28 reading copies; text is read, FITS and binary media are only listed. Earlier reports are not replaced.

Batch E adds 27 mirrors for methods, data, rights and worksheets. The [trial and rights selection](LIRE-EN-DEUX-LANGUES.md#7-read-trials-and-rights) links these pages.
Eight additional FR/EN annotated copies bring the index to 36 pairs. [Chapter 62](TUTORIEL.md#62-read-a-detection-trial-and-check-its-limits) distinguishes recovery from false candidates using an earlier synthetic figure.
Dated results and limits remain preserved, without new astronomical processing or private-archive publication.
The six Markdown sources still without mirrors in this scope are SOURCES, DOSSIER-LANCEMENT, VALIDATION-PILOTE and three GitHub templates. Software messages, scripts, complete manuscript and figure labels remain to be examined separately.
A present mirror path proves neither perfect translation, child comprehension nor wholly bilingual software.

## Syntheses and GitHub templates

A [snapshot after batch E](../i18n/inventory-after-e-2026-12-02.json) describes `1b97f11` before F: 532 items, 146 Markdown files, 76 sources including 70 with mirrors, 197 Python files including 36 reading copies. These are path/text counts, with no FITS or binary-media reading by the inventory; earlier reports remain preserved.
Batch F adds the three remaining syntheses and three English GitHub templates. [Chapter 63](TUTORIEL.md#63-read-the-syntheses-and-choose-a-contribution-template) links these pairs, with a diagram and reading steps.
Issue choices have distinct names; the English PR companion is copied manually, with the French default preserved. No issue is submitted to test this walkthrough.
After this batch, all 76 Markdown sources have expected mirror paths. Their presence certifies neither perfect quality nor wholly bilingual software.
Interface, scripts, complete manuscript, graphic labels and further code review remain open. All 36 reading copies and their originals remain preserved.
