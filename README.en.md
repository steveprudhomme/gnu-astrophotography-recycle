# GNU Astrophotography Recycle

[Version française](README.md).

GNU Astrophotography Recycle helps reuse Seestar S50 archives to explore moving objects and prepare traceable measurements.
It preserves originals and distinguishes synthetic trials from real observations.

**Free software, available at no charge — GNU GPL version 3 or later**: [full licence](COPYING), [project notice](LICENSE-NOTICE.en.md).
The GPL also permits commercial redistribution.

A **frame** is an image taken during an exposure. The **FITS** format preserves pixels and their acquisition information.
The welcome page aims to provide an initial orientation in 30 seconds; this editorial goal has not been measured with readers.

Beginners can follow an [illustrated path from age 10](docs/en/DEMARRER-DE-ZERO.md), with help preparing the tools.
This goal is neither a verified school level, a child trial nor accessibility certification.
New pages follow the [accessible writing rules](docs/en/REDACTION-ACCESSIBLE.md).

## Current capabilities and limits

**Development version: [0.17.0-alpha.21](VERSION)**, Python equivalent `0.17.0a21`.
The project is experimental: no PyPI package or portable binary is published.
Releases follow the [roadmap](ROADMAP.en.md) criteria, without a promised fixed schedule.

| Available capability | What to keep in mind |
|---|---|
| Inventory FITS and group sessions from a local manifest | An inventory is a file list; a group does not prove a scientifically usable session |
| Examine dates, headers and WCS, a model linking pixels to the sky | A declaration or constructed model qualifies neither the clock nor celestial positions |
| Prepare verified copies, compare stars and register frames | Registration places stars in a common coordinate system; its checks remain exploratory |
| Search with experimental point, diffuse-shape and streak profiles | A search is bounded by parameters and resources; some domains may remain unavailable or partial |
| Produce local reports, records and galleries | A **candidate** is a proposal to check, rather than a discovery or confirmed identity |
| Observe eight predefined epochs from a reconciled session | The T1-S1 recipe prepares a future measurement; it does not measure a condensation's displacement |

The [complete-session guide](docs/en/OBSERVER-SEANCE-COMPLETE.md) provides the recipe and its synthetic exercise.
Scientific criteria have not been met and milestone T1 remains open.
The [illustrated guided profile](docs/en/MESURER-PROFIL-GUIDE.md) measures relative displacement in a synthetic exercise.
Its real application still requires stellar correspondences; it establishes no qualified real displacement.
The [reference diagnostic](docs/en/EXAMINER-REPERES-GUIDES.md) describes edges, saturation and background without measuring a centre.
The [reference preparation guide](docs/en/PREPARER-REPERES-COMMUNS.md) explains copying a plan while retaining earlier choices.
The [earlier stellar profile](docs/en/MESURER-ETOILES-PRF.md) retains its reserved result of 118 centres out of 120.
The [wider stellar start](docs/en/ESSAYER-DEPART-STELLAIRE-LARGE.md) passes a fresh synthetic benchmark: 120/120 centres and 21/21 registrations.
The planned local pass is complete, but stellar acceptance criteria are not met; milestone T1 remains open.
The [parity guide](docs/en/EXAMINER-GEOMETRIE-PARITES.md) distinguishes pixel indices, metadata and unknown geometry.
The [synthetic common-centre diagnostic](docs/en/DIAGNOSTIQUER-CENTRE-PARITES.md) separates centre, width and noise effects.
It accepts the eight aligned equal-width cases and refuses the 24 perturbed cases; this alone explains no real image.
The [per-group model](docs/en/MESURER-PARITES-INDEPENDANTES.md) accepts 32 profiles and 128 centres in a fresh open exercise.
Its four centres stay distinct.
[Per-group registration](docs/en/RECALER-PAR-GROUPE.md) passes an internal coordinate-only exercise: 28 nominal nonreference registrations out of 28.
Planned faults are blocked; this does not qualify the image-processing pipeline.
The [guided synthetic-image pipeline](docs/en/VALIDER-CHAINE-PAR-GROUPE.md) meets its targets on 24 fresh images.
All 56 nominal nonreference registrations pass; FITS reading and real images remain unqualified.
The [guided FITS connection](docs/en/ESSAI-FITS-PAR-GROUPE.md) is checked on synthetic files.
A limited real-copy trial is complete; its new results remain private and scientifically unqualified.
The [recorded-refusal diagnosis](docs/en/EXPLIQUER-REFUS-PAR-GROUPE.md) explains blocks from JSON reports only.
It preserves decisions and establishes no physical cause.
The [T1 hypothesis protocol](docs/en/PREPARER-HYPOTHESES-T1.md) prepares five mechanisms to distinguish.
The [H1 start-point outcome](docs/en/DEPARTS-NUMERIQUES-T1.md) checks 2880 agreements on the prepared synthetic bank.
Other prepared trials remain unexecuted; historical thresholds and decisions stay unchanged.
A [limited real H1 trial](docs/en/DEPARTS-REELS-LIMITES-T1.md) is complete; its details stay private.
The public guide reproduces a separate synthetic workshop without new admission.
The [H2 centre profile](docs/en/PROFILER-INFORMATION-CENTRE-T1.md) explores shape/background compensation on four retained fictional images.
This local profile qualifies neither a real cause nor a new measurement.
The [H2 stopping trace](docs/en/TRACER-ARRETS-NUISANCES-T1.md) checks twenty identical replays before reading their stopping conditions.
It retains prior results and changes no settings.
The [noise-branch audit](docs/en/BRANCHES-BRUIT-T1.md) reads JSON reports and checks conditional algebraic factors.
Fictional and real audits are complete without new measurement, readmission or experimental H3 validation.
**To develop or validate.** Real guided displacement measurement, automatic recovery over a complete session, photometry, absolute error budgets and time qualification remain goals.
The [roadmap](ROADMAP.en.md) gives stages and acceptance criteria; listing them does not announce success.
No natural positive control is validated at this stage.

**Read states before counts.** An unrequested profile, unavailable processing, a partial result and a completed search are different.
Zero candidates does not demonstrate absence of an object. A GIF or target name does not confirm a comet.
The [report-reading guide](docs/en/LIRE-BILAN-PILOTE.md) explains these distinctions.

## Start with synthetic data

**Prerequisites.** Python **3.12 or later**, PowerShell, and installation from source on **Windows 11**.
Follow the [installation guide](INSTALL.en.md) to prepare dependencies.
Disk and memory needs depend on images, profile and output; the [loading budget](docs/en/BUDGET-CHARGEMENT.md) describes their checks.
These estimates define neither a universal hardware minimum nor a guaranteed peak memory.

1. Obtain a complete copy of the [public repository](https://github.com/steveprudhomme/gnu-astrophotography-recycle).
2. Follow [Windows installation](INSTALL.en.md), then open PowerShell at the project root.
3. Begin with the example below, without a telescope, personal archive or USB drive.

With Python installed, prepare the environment:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/dev-tested.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
```

Installation may need Internet or packages prepared beforehand; the described analyses are local.
Tested direct versions are listed in `requirements/dev-tested.txt`; this file is not a complete dependency lock.
Check the version:

```powershell
.\.venv\Scripts\gar.exe --version
```

**Excerpt from real output**, version command checked on 17 December 2026 from the sources of the displayed version:

```text
0.17.0a21
```

This command returns `0` and reads no frame. The package version in Python format corresponds to `0.17.0-alpha.21`; it is not a scientific result.
If Python or a dependency is missing, return to the installation guide's steps and troubleshooting.

## An illustrated example: finding invented points

Choose unused output names under `local/`, then run:

```powershell
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\gar.exe moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

The first command makes images and a separate answer file.
The second freezes candidates before comparing their positions with the answers.
Read `moving.json`, `candidates.csv` and `report.md` in the output: recoveries, misses and false candidates remain visible.
The [prototype contract](docs/en/CONTRAT-MOBILES-SYNTHETIQUES.md) explains criteria, exit codes and limits.
Preserve an interrupted or refused trial; choose a new output after correction.

![Entirely synthetic example: two sequences of candidate positions on the last of eight images, with x and y axes in pixels](docs/images/exemple-mobiles-image.png)

**Read without the image.** The background and sources are invented. Two point sequences connect measured positions in eight images.
The final view indicates a synthetic relative time of 70 seconds; coordinates are in pixels.
One sequence is at the lower left, the other higher on the right.
This calculated image summarizes candidate displacement; it is neither a screenshot nor an astronomical discovery.
The [optional animation](docs/images/exemple-mobiles-animation.gif) and [beginner's path](docs/en/DEMARRER-DE-ZERO.md) supplement this static reading.

## Choose a resource

| Need | Where to go |
|---|---|
| Learn and reproduce modules | [Beginner missions](docs/en/DEMARRER-DE-ZERO.md) · [Reference tutorial](docs/en/TUTORIEL.md) |
| Prepare local exploration | [Local pilot](docs/en/PREPARER-PILOTE-LOCAL.md) · [Synthetic search workshop](docs/en/FOUILLE-ARCHIVES.md) · [Search contract](docs/en/CONTRAT-FOUILLE-ARCHIVES.md) |
| Find a command or format | [CLI manual: PDF, HTML, man, Info and DITA sources](docs/en/MANUEL-CLI.md) · [English PDF](docs/manual-cli/en/pdf/manual.pdf) · [offline English HTML](docs/manual-cli/en/html/index.html) · [English man](docs/manual-cli/en/man/man1/gar.1) · [English Info](docs/manual-cli/en/info/gar.info) · [French formats](docs/MANUEL-CLI.md#1-choisir-un-accès) · [Inventory contract](docs/en/CONTRAT-INVENTAIRE.md) · [Session contract](docs/en/CONTRAT-SEANCES.md) |
| Understand safeguards and refusals | [Copy provenance](docs/en/PROVENANCE-COPIES.md) · [Loading budget](docs/en/BUDGET-CHARGEMENT.md) · [Consistent gallery](docs/en/GALERIE-COHERENTE.md) |
| Solve a problem by its symptom | [Beginner-path troubleshooting](docs/en/DEMARRER-DE-ZERO.md#15-if-something-does-not-work) |
| Examine measurements and their limits | [Synthetic robustness](docs/en/ROBUSTESSE-MESURE-LIGNE.md) · [Public-measurement check](docs/en/CONTROLE-MESURES-PUBLIEES.md) · [Guided-reference feasibility](docs/en/EXAMINER-REFERENCE-GUIDEE.md) · [Pilot protocol](docs/en/VALIDATION-PILOTE.md) |
| Repeat the authorized targeted study | [Candidate journal](JOURNAL-CANDIDATS.en.md) · [Illustrated reproduction](docs/en/REPRODUIRE-SATELLITES.md) · [Manuscript and FR/EN abstracts](docs/en/article-satellites/README.md) |
| Read contracts and code in both languages | [FR/EN navigation](docs/en/LIRE-EN-DEUX-LANGUES.md) · [Glossary](docs/en/BILINGUISME.md) · [Annotated reading copies](docs/en/code-bilingue/README.md) |
| Find decisions, versions and references | [Roadmap](ROADMAP.en.md) · [Changes and dated reviews](CHANGELOG.en.md) · [Versioning](VERSIONING.en.md) · [Sources](docs/en/SOURCES.md) |

Historical reviews and their tests remain in these documents; they are not guarantees of current performance.
The targeted study preserves three plausible matches with known satellites; the faint streak `S04-01` remains doubtful and unidentified.
The manuscript has not been peer reviewed. No identity or clock is confirmed.

## Contribute, protect data and respect licences

Propose a limited objective, explain assumptions, produce a change, then request review.
The [CONTRIBUTING](CONTRIBUTING.en.md) and [GOVERNANCE](GOVERNANCE.en.md) guides explain the process.
Use the [public issue tracker](https://github.com/steveprudhomme/gnu-astrophotography-recycle/issues) to report a problem or discuss a proposal.
Read the [changelog](CHANGELOG.en.md) for releases.
No separate code-of-conduct file is tracked as of 3 December 2026; a dedicated policy remains to be defined in a future batch.
Do not attach private data or paths to contributions; follow the [data policy](docs/en/DONNEES.md).
Originals and source drives remain preserved; reports and new real media remain local.

[Third-party licences](docs/en/LICENCES-TIERCES.md) and catalogue rights remain separate from the project’s GPL.

**CC0-1.0** authorization covers precisely the [five original media](docs/en/images/reels/LICENCE.md), the [sixteen public FITS and their headers](examples/data/seestar-series34/README.en.md), and their [authorized figures](docs/en/images/satellites/LICENCE.md).
It makes dates and the site recorded in these sixteen frames public without opening other archives.
Code retains GPL-3.0-or-later.
The project is independent, claiming no official affiliation with GNU, ZWO, AAVSO or the Minor Planet Center.
