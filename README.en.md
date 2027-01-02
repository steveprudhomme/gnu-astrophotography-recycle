# GNU Astrophotography Recycle

[Version française](README.md).

GNU Astrophotography Recycle helps reuse Seestar S50 archives to explore moving objects and prepare traceable measurements.
It preserves originals and distinguishes synthetic trials from real observations.

**Free software, available at no charge — GNU GPL version 3 or later**: [full licence](COPYING), [project notice](LICENSE-NOTICE.en.md).
The GPL also permits commercial redistribution.

**Development version: [0.17.0-alpha.62](VERSION)**, Python equivalent `0.17.0a62`.
The project is experimental: no PyPI package or portable binary is published.
Scientific milestone T1 remains open; real displacement measurement and real H2 remain unqualified.
The [roadmap](ROADMAP.en.md) gives the criteria, without a promised fixed schedule.

The welcome page aims to provide an initial orientation in 30 seconds; this editorial goal has not been measured with readers.
A **frame** is an image taken during an exposure.
The **FITS** format preserves pixels and their acquisition information.
For a supported start from age 10, follow the [illustrated path](docs/en/DEMARRER-DE-ZERO.md).
This goal is neither a verified school level, a child trial nor accessibility certification.
The [writing rules](docs/en/REDACTION-ACCESSIBLE.md) guide new pages.

[Controlled registration REG-01](docs/en/RECALAGE-CONTROLE.md): separate component delivered, real trial stopped for insufficient controls.

[Local stellar selection REG-02](docs/en/SELECTION-ETOILES-LOCALES.md): measured catalogues, factor 5 retained; reference still insufficient for registration.

[Geometric pairing REG-03](docs/en/APPARIER-CATALOGUES.md): one conditional model satisfies six criteria; coverage remains insufficient.

[REG-04 vote audit](docs/en/VOTES-TRIANGLES-COMPATIBLES.md): comparison without pair gains, preserving thresholds and historical results.

[REG-05 support trace](docs/en/TRACER-BUDGET-TRIANGLES.md): votes reproduced exactly; the budget alone does not explain every miss.

[REG-06 vote feasibility](docs/en/AMBIGUITES-ET-FAISABILITE.md): retained-graph capacity certified, no new real model triggered.

[REG-07 before-cap capacity](docs/en/CAPACITE-AVANT-PLAFOND.md): examined refused comparisons remain below 30 possible pairs, even before selection. No new real model.

[REG-08 local windows](docs/en/FENETRES-LOCALES-PREPAREES.md): one eight-frame window is prepared from its saved metrics. Copies, metadata and registration still require checking.

[REG-09 replay contract](docs/en/CONTRAT-REJEU-LOCAL.md): eight copies and their headers checked; contract sealed, registration not executed.

[REG-10 registration replay](docs/en/REJEU-RECALAGE-HISTORIQUE.md): seven relative registrations accepted on eight real copies; historical models reproduced exactly. No moving-object search.

[REG-11 passage search](docs/en/RECHERCHE-PASSAGES-BORNEE.md): three historical profiles executed; previously recorded proposals reproduced, no new distinct signal established.

[REG-12 visual review](docs/en/REVUE-VISUELLE-PROPOSITIONS.md): sample inspected with eight epochs per card; unidentified trace and ambiguous associations, without an established natural mover.

[REG-13 batch review](docs/en/REVUE-PROPOSITIONS-DIFFEREES.md): deferred proposals inspected on reduced atlases; no distinct natural mover established.

[REG-14 positive control](docs/en/CONTROLE-POSITIF-COMETE.md): prerequisites checked, retained window blocked; no comet recovery evaluated.

[Closely spaced frames REG-15](docs/en/POSES-COMETE-RAPPROCHEES.md): new window tried, registrations still refused for insufficient controls; no recovery.

[REG-16 capacity](docs/en/CAPACITE-CONTROLES.md): insufficient control reserve confirmed from JSON, without new fitting.

[REG-17 protocol](docs/en/PROTOCOLE-EXTRACTION-STELLAIRE.md): future stellar experiment sealed; no additional detection or recovery demonstrated.

[REG-18 checkpoint](docs/en/ESSAI-STELLAIRE-FICTIF.md): fictional comparison without count gain; new trials suspended with incomplete historical memory evidence.

[REG-18-G monitoring](docs/en/SURVEILLANCE-PROCESSUS.md): actual Windows process checked without images; historical memory evidence still incomplete, scientific trials suspended.

[REG-19 diagnostic](docs/en/MANQUE-ETOILES-CONTROLE.md): two copies compared; control shortage begins before final filters, without threshold tuning.

[REG-20 audit](docs/en/FENETRES-COMETES-RAPPORTS.md): no eligible comet window established in selected reports; 18 identities outside coverage.

## Start with synthetic data

**Declared prerequisites.** Python **3.12 or later**, PowerShell, and installation from source on **Windows 11**.
The tested combination uses Python **3.13.6**; other combinations remain to be checked.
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

**Excerpt from real output**, version command checked on 2 January 2027 from the sources of the displayed version:

```text
0.17.0a62
```

This command returns `0` and reads no frame.
The package version corresponds to `0.17.0-alpha.62`, without a scientific result.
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

## Current capabilities and limits

| Available capability | What to keep in mind |
|---|---|
| Inventory FITS and group sessions from a local manifest | An inventory is a file list; a group does not prove a scientifically usable session |
| Examine dates, headers and WCS, a model linking pixels to the sky | A declaration or constructed model qualifies neither the clock nor celestial positions |
| Prepare verified copies, compare stars and register frames | Registration places stars in a common coordinate system; its checks remain exploratory |
| Search with experimental point, diffuse-shape and streak profiles | A search is bounded by parameters and resources; some domains may remain unavailable or partial |
| Produce local reports, records and galleries | A **candidate** is a proposal to check, rather than a discovery or confirmed identity |
| Observe eight predefined epochs from a reconciled session | The T1-S1 recipe prepares a future measurement; it does not measure a condensation's displacement |

**To develop or validate.** Real guided measurement, automatic recovery over a complete session, photometry and absolute error budgets remain goals.
Time qualification also remains to be established; no natural positive control is validated.
Historical engines, thresholds and results stay unchanged.

**Read states before counts.** An unrequested profile, unavailable processing, a partial result and a completed search are different.
Zero candidates does not demonstrate absence of an object. A GIF or target name does not confirm a comet.
The [report-reading guide](docs/en/LIRE-BILAN-PILOTE.md) explains these distinctions.

Detailed recipes and outcomes remain in the [tutorial](docs/en/TUTORIEL.md), [roadmap](ROADMAP.en.md) and [dated changes](CHANGELOG.en.md).
The [complete-session guide](docs/en/OBSERVER-SEANCE-COMPLETE.md) prepares T1 work.
The [hypothesis protocol](docs/en/PREPARER-HYPOTHESES-T1.md) distinguishes mechanisms to examine.
The [distinct smaller-displacement function](docs/en/ESSAYER-FONCTION-PETITS-PAS-T1.md) completed its 400 fictional cells and 65 tests.
The [old executor stop](docs/en/VERIFIER-EXECUTEUR-PETITS-PAS-T1.md) remains preserved; real photos require a separate trial.
The [bounded Seestar trial guide](docs/en/ESSAI-SEESTAR-PETITS-PAS-T1.md) presents the fictional control and general real status.
The real trial completed; details stay private and historical decisions remain preserved.
The historical [asymmetry reader](docs/en/ASYMETRIE-COUTS-T1.md) retains its format stop.
The [native-compatible reader](docs/en/ASYMETRIE-NATIVE-T1.md) completed fictional and real JSON analyses without new fits.
New real values stay private; historical decisions remain preserved.
The [direction and parameter tracks](docs/en/SUIVRE-DIRECTIONS-T1.md) are complete on fictional and real JSON without new fits.
New real comparisons stay private; repetitions do not become independent observations.
The [uncertainty evidence audit](docs/en/AUDITER-INCERTITUDES-T1.md) is complete on fictional and real JSON.
It separates historical declarations from available evidence; a documented value certifies no covariance.
These diagnostics qualify neither a physical cause, instrumental precision nor real admission.

The [S36 outcome and tutorial](docs/en/CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) close the accounting diagnosis after 55 clean tests.
The eight-copy real trial retains raw views, but registration blocks point and diffuse searches.
Refusals and gaps remain preserved; no natural recovery is qualified.

## Choose a resource

| Need | Where to go |
|---|---|
| Learn and reproduce modules | [Beginner missions](docs/en/DEMARRER-DE-ZERO.md) · [Reference tutorial](docs/en/TUTORIEL.md) |
| Prepare local exploration | [Local pilot](docs/en/PREPARER-PILOTE-LOCAL.md) · [Synthetic search workshop](docs/en/FOUILLE-ARCHIVES.md) · [Search contract](docs/en/CONTRAT-FOUILLE-ARCHIVES.md) |
| Find a command or format | [CLI manual: PDF, HTML, man, Info and FR/EN DITA sources](docs/en/MANUEL-CLI.md) · [Inventory contract](docs/en/CONTRAT-INVENTAIRE.md) · [Session contract](docs/en/CONTRAT-SEANCES.md) |
| Understand safeguards and refusals | [Copy provenance](docs/en/PROVENANCE-COPIES.md) · [Loading budget](docs/en/BUDGET-CHARGEMENT.md) · [Consistent gallery](docs/en/GALERIE-COHERENTE.md) |
| Solve a problem by its symptom | [Beginner-path troubleshooting](docs/en/DEMARRER-DE-ZERO.md#15-if-something-does-not-work) |
| Examine measurements and their limits | [Synthetic robustness](docs/en/ROBUSTESSE-MESURE-LIGNE.md) · [Public-measurement check](docs/en/CONTROLE-MESURES-PUBLIEES.md) · [Guided-reference feasibility](docs/en/EXAMINER-REFERENCE-GUIDEE.md) · [Pilot protocol](docs/en/VALIDATION-PILOTE.md) |
| Repeat the authorized targeted study | [Candidate journal](JOURNAL-CANDIDATS.en.md) · [Illustrated reproduction](docs/en/REPRODUIRE-SATELLITES.md) · [Manuscript and FR/EN abstracts](docs/en/article-satellites/README.md) |
| Read contracts and code in both languages | [FR/EN navigation](docs/en/LIRE-EN-DEUX-LANGUES.md) · [Glossary](docs/en/BILINGUISME.md) · [Annotated reading copies](docs/en/code-bilingue/README.md) |
| Find decisions, versions and references | [Roadmap](ROADMAP.en.md) · [History](ROADMAP-HISTORY.en.md) · [Understand the steps](docs/en/REVISION-ROADMAP.md) · [Changes and dated reviews](CHANGELOG.en.md) · [Versioning](VERSIONING.en.md) · [Sources](docs/en/SOURCES.md) |

Historical reviews and their tests remain in these documents; they are not guarantees of current performance.
The targeted study preserves three plausible matches with known satellites; the faint streak `S04-01` remains doubtful and unidentified.
Recent diagnostics check measurements; they do not search for new passages or produce new candidates.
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
