# GNU Astrophotography Recycle

The [new complete-session observation](docs/en/OBSERVER-SEANCE-COMPLETE.md) reconciles copies and shows eight fixed epochs with strict stellar checks. This stage prepares motion measurement; its new real views stay private.

[Version française / French version](README.md).

The [bounded check of public measurements](docs/en/CONTROLE-MESURES-PUBLIEES.md) revisits the four previously selected lines through read-only access and local reports. Method and limits are bilingual; new real results stay private.

The [measurement robustness diagnostic](docs/en/ROBUSTESSE-MESURE-LIGNE.md) observes four entirely synthetic arrays with the historical calculation intact. It separates finite coordinates, signals, status and JSON writing; no defect in real observations is established.

The [beginner missions](docs/en/DEMARRER-DE-ZERO.md) and [plausible-passage reproduction](docs/en/REPRODUIRE-SATELLITES.md) are now available in both languages. [Code reading copies](docs/en/code-bilingue/README.md) add FR/EN explanations alongside preserved originals.

**Give Seestar S50 archives a second scientific life.**

**Development version: [0.17.0-alpha.4](VERSION)**. See the [SemVer rules](VERSIONING.en.md) and [changelog](CHANGELOG.en.md). The Python package uses the equivalent number `0.17.0a4`. This update does not create a release.

New pages and revised sections follow the [accessible writing guide](docs/en/REDACTION-ACCESSIBLE.md). It gathers the references requested by the maintainer and the checks to perform. Full conformance and comprehension from age 10 still need to be assessed with readers.

[Public repository and project tracking](https://github.com/steveprudhomme/gnu-astrophotography-recycle).

A **free software project, distributed at no charge**, under **GNU GPL version 3 or later** ([full text](COPYING), [application to this project](LICENSE-NOTICE.en.md)). The GPL also allows commercial redistribution.

The [five original media files (French)](docs/images/reels/LICENCE.md), the [sixteen FITS from series 3 and 4 and their headers (French)](examples/data/seestar-series34/README.md), and the [associated figures (French)](docs/images/satellites/LICENCE.md) are authorised under **CC0-1.0**.
The additional permission of 18 November 2026 makes the dates and site recorded in these sixteen frames public.
Other archives remain private. The code retains GPL-3.0-or-later.

**Status: experimental development, 0.17.0-alpha.4.** The application includes inventory, stellar checks, time-evidence preparation and local window-based archive searches. Provenance, loading, gallery and temporal-coverage checks C1–C4 are integrated. The clock, scientific performance on real moving objects, photometry and portable distribution still need qualification or development.

**Getting started?** Follow [Build the application, step by step](docs/en/DEMARRER-DE-ZERO.md), an illustrated learning path intended for ages 10 and up. It covers installation, obtaining all the code, rebuilding the application and reproducing each module on synthetic images. Commands, expected results and solutions to errors are explained.

The [candidate journal](JOURNAL-CANDIDATS.en.md) preserves three plausible matches with known satellites and one faint unidentified streak.
The [illustrated tutorial from scratch](docs/en/REPRODUIRE-SATELLITES.md) reproduces the study on the sixteen authorised real frames.
The [LaTeX/PDF scientific manuscript (French)](docs/article-satellites/README.md) includes photographs, plots, French and English abstracts, and UQAM-APA references.
No identity or clock is confirmed. The [review and its fictional example (French)](docs/REVUE-TRACES-CIBLEE.md) remain available.
**The project was reactivated on 28 November 2026 at the maintainer's request.**
Work resumed with a review of the unfinished `0.17` archive-search package.
The [resume plan](ROADMAP.en.md#resuming-work-on-28-november-2026) describes checks before the next local trial.
R29-C5 integrates the experimental `archive-survey` and `archive-gallery` commands.
The contract is available in [French](docs/CONTRAT-FOUILLE-ARCHIVES.md) and [English](docs/en/CONTRAT-FOUILLE-ARCHIVES.md).
The [illustrated guide](docs/en/FOUILLE-ARCHIVES.md) provides a synthetic workshop, commands, refusals and limitations.
Preparation for the next pilot also has a [French guide](docs/PREPARER-PILOTE-LOCAL.md) / [English guide](docs/en/PREPARER-PILOTE-LOCAL.md), with a synthetic recipe and checks before searching.
A first local operational trial is recorded with its partial coverage; the full T1 milestone remains unfinished.
The guide to reading a pilot report is available in [French](docs/LIRE-BILAN-PILOTE.md) / [English](docs/en/LIRE-BILAN-PILOTE.md). No new real candidate is published here.

The [illustrated copy-provenance guide (French)](docs/PROVENANCE-COPIES.md) accompanies preparatory fix R29-C1.
It uses an executable synthetic example to explain why a matching filename does not authorise using a copy from another archive.

The [illustrated loading-budget guide (French)](docs/BUDGET-CHARGEMENT.md) accompanies R29-C2.
The synthetic example shows checks before pixel access and distinguishes estimated loading from actual peak memory.

The [consistent-gallery guide (French)](docs/GALERIE-COHERENTE.md) explains R29-C3: valid local links and compatible declared hashes before media creation.

The short-passage diagnostic is explained in [French](docs/PASSAGES-COURTS.md) and [English](docs/en/PASSAGES-COURTS.md).
Translation of the whole project and bilingual code comments are tracked in [ROADMAP.md](ROADMAP.en.md#bilingual-project-in-french-and-english).
The bilingualism guide in [French](docs/BILINGUISME.md) / [English](docs/en/BILINGUISME.md) defines paths, the glossary and checks.
Its inventory prepares the work; it does not declare every document translated or all code reviewed.
The first code-review package in [French](docs/REVUE-CODE-BILINGUE.md) / [English](docs/en/REVUE-CODE-BILINGUE.md) adds explanations and fixes private-registry validation.
Four frozen engines remain byte-identical; their [bilingual reading copies](docs/en/code-bilingue/README.md) preserve their historical hashes.

The [Gaia checks on individual frames (French)](docs/CONTRAT-GAIA-POSES.md) were delivered in [commit `9bcf431`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/9bcf4318fc1fd1f5ffe2afe4ef72d7c364626f6e). Application package 0.8 passed **197 tests**; this result certifies neither the clock nor a complete absolute error budget.

Alpha 0.9 adds [time-evidence preparation (French)](docs/CONTRAT-PREUVES-TEMPS.md) and an [illustrated protocol for future measurements (French)](docs/PROTOCOLE-QUALIFICATION-TEMPS.md). **223 tests** pass; no instrumental measurement or clock qualification is claimed.

The [operational campaign worksheet (French)](docs/CAMPAGNE-TEMPORELLE.md) supplements this protocol with five templates: configuration, planned blocks, an empty measurement log, a budget to fill in, and review. Unspecified reference equipment and versions still need confirmation. The software neither performs nor approves an acquisition.

![Synthetic example: three frames compared with a fictional catalogue, retaining a known bias](docs/images/exemple-gaia-poses.png)

*Results actually computed from synthetic data, without personal observations. The [Gaia-comparison tutorial](docs/en/TUTORIEL.md#13-compare-the-three-frames-with-gaia-without-refitting-the-models) provides commands, criteria and an explanation of this figure. The [publication procedure](docs/en/TUTORIEL.md#14-update-github-and-verify-publication) explains checks before and after uploading.*

The [stored-registration diagnostic](docs/en/DIAGNOSTIC-RECALAGE-ARCHIVES.md) explains frozen decisions from existing reports, with a fictional observation-free exercise. It does not refit models or create candidates.

The [profile-state guide](docs/en/PROFILS-NON-DEMANDES.md) explains the alpha3 correction: disabled is explicitly not requested, while an enabled profile can remain unavailable. Its fictional exercise preserves all scientific limits.

The [orbital-sample diagnostic](docs/en/ECHANTILLONS-ORBITAUX.md) traces eleven invented cases, with separate ranking, interpolation and direction dependencies. It changes no historical calculation or match.

## Mission

Enable amateur astronomers to re-examine their individual ZWO Seestar S50 FITS frames for moving objects and stellar variations. Each measurement must be traceable, accompanied by uncertainties and reproducible. Originals will remain intact; scientific processing will run locally on Windows 11.

The project is independent. It claims no official affiliation with the GNU project, ZWO, AAVSO or the Minor Planet Center.

## Planned features

| Stage | Expected result | Status |
|---|---|---|
| FITS inventory | SHA-256, every HDU, anomalies, CSV/JSON and Markdown/SVG summary | First version available, phase 1 |
| Candidate sessions | Grouping from a local manifest, exclusions and CSV/JSON/SVG summaries | First version available, phase 1 |
| Timestamp diagnostic | Date format, declarations, cadence and anomalies from a local manifest | Available; does not certify the clock, phase 2 |
| Time-evidence preparation | Complete copy headers, unknowns, evidence templates and protocol | Available; no instrumental trial or qualified time export |
| WCS diagnostic | Observed axes and parameters, limited numerical checks and missing context | Available; does not certify astrometry, phase 2 |
| Local sample | Copy selected files, SHA-256 and collect all headers | Available, sources preserved; no scientific measurement |
| Stellar checks | Compare the original WCS with local references, residuals and coverage | Available; exploratory criteria, without submission certification |
| Relative registration | Rotation/translation towards a frozen reference WCS, checked with held-out check stars | Available; exploratory sky-coordinate composition, unqualified times |
| Gaia on individual frames | Compare composed positions with a local catalogue, with frozen models | Available; verdict on held-out check stars, incomplete absolute budget |
| Complete scientific qualification | Absolute error budget and verified timestamps | Further work required, phase 2 |
| Moving-object prototype | Tracks, errors, false candidates and GIFs from synthetic data | Available for research; real-data performance not validated, phase 3 |
| Detector limits | New set of 120 synthetic sequences covering brightness/speed/noise/geometry | Descriptive report available; engine unchanged, unaligned cases kept separate |
| Registration then moving-object search | Compare the same positions before/after on 40 synthetic sequences | Experimental: benefit on available sequences, not all overall criteria met |
| Spatial checks | Compare two partitions on 50 new synthetic sequences | Experimental: 20/20 primary sequences available, fifteen negative controls refused; normal behaviour unchanged |
| Real Seestar series | Verified copies, then checked registration, search and local GIFs | First pilot completed: seven registrations accepted, zero candidates; real-data performance unqualified |
| Injections on a Seestar background | Artificial points in intensity derivatives, frozen registration and separate answers | Conditional report: 10/36 injections recovered on the real background, 26 missed; no discovery |
| Missed-injection diagnostic | Follow already recorded positions through three stages, without a new search | All 26 accounted for: nine outside the speed range, 17 with limited support from the detections onward; physical causes not established |
| Internal detector trace | Replay compared with frozen positions, with maxima and filters explained | 17 cases examined: among 136 images, 115 have no nearby raw maximum and 21 retain a point; thresholds unchanged |
| Creation of maxima | Convolution and numerical decision checks before proposed seeds | Among the 115 absences: 105 circles have no response exceeding the threshold; ten have a response above it but no local maximum; cumulative obstacles retained |
| Representative motions | Angular scenarios and exposure streaks on two synthetic backgrounds and real copies | Negative slow-motion suitability: 0/12 slow injections recovered per admissible real context; fast technical controls 2/2, no threshold changed |
| Differential photometry | Light curves and uncertainty budget | Research, phase 4 |
| Scientific gateways | Locally validated AAVSO, MPC ADES and ALCDEF exports | Phase 5 |

## Limitations

The [first Seestar pilot (French)](docs/PILOTE-MOBILES-SEESTAR.md), planned publicly before coding, adds 19 synthetic tests, bringing that work package to **335 passing tests**. The [new illustrated exercise intended for ages 10 and up](docs/en/DEMARRER-DE-ZERO.md#new-mission-align-stars-and-search-for-a-moving-object) reproduces the moving object, control and refusal in nine commands. The maintainer's reaffirmed permission now also allows publication of the real GIF and illustrations under CC0. Three additional publication tests bring the suite to **338 passing tests**. Zero candidates in eight frames does not prove the absence of a moving object.

![Eight real Seestar frames, original views on the left and registered display views on the right, under CC0](docs/images/reels/seestar-pilote-cc0.gif)

*Real observations, unlike the synthetic exercises. Artificial playback cadence of 0.6 seconds per frame; interpolation for display only. No moving object was detected in this trial. [Provenance and CC0 licence (French)](docs/images/reels/LICENCE.md).*

The [conditional-injection report (French)](docs/INJECTIONS-SEESTAR.md) adds 19 synthetic tests, bringing the suite to **357 passing tests**. In derivatives of the real background, 10/36 artificial points are recovered and 26 are missed. The control retains exactly the natural pilot's zero candidates. Registration is frozen; this result does not qualify universal Seestar sensitivity. The [new illustrated exercise](docs/en/DEMARRER-DE-ZERO.md#new-mission-recover-deliberately-added-points) can be reproduced in five commands on a fully synthetic background.

The [post-scoring diagnostic (French)](docs/DIAGNOSTIC-MANQUES.md) adds 24 synthetic tests, bringing the suite to **381 passing tests**. With thresholds unchanged, it accounts for all 26 missed injections: nine outside the speed range and 17 with fewer than five images containing a nearby point from the recorded detection positions onward, for both neighbourhoods. This does not prove that brightness alone is responsible. The [illustrated tutorial](docs/en/DEMARRER-DE-ZERO.md#new-mission-understand-missed-points) adds two commands using existing results; there is no USB access or new search.

A detection is not a confirmed discovery. A GIF is not a scientific measurement. Archive, calibration, timestamp and catalogue quality determine possible uses. Bayer green is not automatically a Johnson V measurement. No export format or acceptance by an organisation is guaranteed at this stage. No automatic submission is planned.

The [internal detector trace (French)](docs/TRACE-DETECTEUR.md) examines the 17 missed cases further. It replays pixels only from local derivatives and requires equality with recorded positions. The 115 absences of a nearby maximum do not distinguish threshold, neighbourhood, separation, mask or edge effects. No nearby shape or margin rejection is observed in these cases. Both radii give the same findings, without a new track or changed threshold. A new independent set of twelve synthetic images and three educational commands illustrates the decision checks. Three agents worked in parallel, with internal integration and review; no independent scientific validation is claimed.

This work package adds 42 synthetic tests: **423 passing tests in 139.60 s**, from clean commit `f6ec207`. The three commands, twelve synthetic images and traces, two figures and 136 real traces were reproduced. Scores, candidates, copies and five CC0 media files remain intact. Version and engines are unchanged. Trials are local, without new USB access or new injections on real images.

The [missing-maxima diagnostic (French)](docs/ABSENCES-MAXIMA.md) then follows convolution, local comparison, mask, edge, strict threshold and plateaux/ties, without changing the rules. In 105 of the 115 situations, no nearby sampled response exceeds the threshold at either radius. In the other ten, a response exceeds it, but a higher neighbour is recorded and no nearby local maximum is proposed. This describes numerical obstacles without proving a single physical cause. The first empty decision checks change in 22 situations when the circle expands; both readings remain visible. Three agents worked on a new synthetic dataset, tests and the illustrated tutorial; real reports remain private.

This addition brings 48 synthetic tests, for **471 passing tests in 172.63 s**. Reproduction from clean commit `f1f159f`: three commands with exit code 0, twelve identical synthetic images and traces and two identical PNGs, the same 136 real traces and the same 115/21 groups. The 380 monitored entries and traces and five CC0 media files remain intact, without USB access or new injections on real images. No engine, threshold or score is changed.

The [representative-motion trial (French)](docs/MOBILES-REALISTES.md) shows the historical engine's limitation. Its nominal minimum speed is about 861 arcseconds per hour. Slow scenarios at 10, 30 and 60 are excluded. Each real background yields zero slow injections recovered out of twelve and two technical controls recovered out of two. At 900 arcseconds per hour, results are 3/4, then 2/4. The third context remains refused: its 139.4 seconds exceed the historical injection contract's 120 seconds.

The [new slow-motion profile (French)](docs/MOBILES-LENTS.md) preserves this engine and its earlier results. It uses eight frames spanning about 35 minutes. On two new real backgrounds, it recovers **6 then 9 slow injections out of 12**, including all six bright cases on each background. Controls remain without natural candidates. The two held-out synthetic backgrounds each yield 5/12; the planned criterion for bright cases fails. A registration ambiguity is also observed on one synthetic background's grid.

These results are conditional on the retained registration. Real-data experiments use only verified local copies; no new real image is published. Scientific suitability still needs to be established with a known natural object, controlled times and other contexts. Artificial injections are not discoveries.

The [diagnostic of the three missed bright cases (French)](docs/DIAGNOSTIC-MOBILES-LENTS.md) follows already recorded positions. Nearby support remains insufficient in count or duration. A new synthetic dataset without a regular grid checks orientation before injections. It recovers 5/12, then 6/12 injections, including 5/6 bright ones on each background, with controls producing no candidates. Both criteria remain unmet despite orientation consistent with image construction. No engine, threshold or earlier result is changed; no new injection on real images is performed.

The [slow-detector trace (French)](docs/TRACE-MOBILES-LENTS.md) explains an additional stage on these same synthetic derivatives. The first six absences have no proposed nearby local maximum. Yet the best response in the main circle exceeds the threshold, with a higher neighbouring sample in every case. From the fourth image onward, a nearby maximum is proposed and retained. All 32 replays, including controls, reproduce every recorded position. No threshold, score or candidate changes.

This work package adds 46 synthetic tests: **517 passing tests in 210.82 s**. Reproduction from clean `61cac96`: nine commands with exit code 0, the same data, candidates, scores and figures on two synthetic and two real backgrounds, and the third context's refusal preserved. The 24 real copies, earlier results and five CC0 media files remain intact. There is no access to the source device during reproduction. Passing tests do not cancel the negative slow-motion result.

The [reduced-neighbourhood profile (French)](docs/VOISINAGE-REDUIT.md) compares neighbourhoods of three reduced-grid cells versus five, using the same pixels and models. The brightness threshold and historical engines are unchanged. On two new held-out synthetic backgrounds, it recovers all six bright injections on each, with no false candidate or loss of recovery. Totals increase from 4/12 to 6/12, then from 3/12 to 8/12. On the two local Seestar backgrounds, results remain 6/12 and 9/12; no new natural candidate appears. The guide provides nine commands and four described synthetic media files.

The [expanded Seestar trial (French)](docs/ESSAI-SEESTAR-ELARGI.md) prepares four windows from the existing manifest, then compares the profiles without changing thresholds. The 32 distinct frames from two sessions of the same field produce zero candidates in every series and profile. The new synthetic learning path proposes one candidate per series. Its images remain distinct from private real observations. No known natural moving object has yet served as a positive control.

[Positive-control preparation (French)](docs/CONTROLE-POSITIF-REEL.md) examines a comet series chosen from the local exploratory inventory. Eight copies are intact, but their group is refused by the configuration contract. The conditional geocentric reference also indicates a speed outside the slow-motion profile. These refusals are preserved, with no threshold or header changes. No natural positive control is validated; no new detection or association call is made. The guide provides an illustrated synthetic exercise and keeps missing references unknown.

## Getting started

The documents can be read immediately. The inventory was tested with Python 3.13.6, Astropy 7.2.0 and NumPy 2.4.1 on Windows. The `scripts/gar-inventory.bat` launcher uses your Python or the project's `.venv` environment; see [INSTALL.en.md](INSTALL.en.md). It is not yet standalone.

1. Read the [launch dossier (French)](docs/DOSSIER-LANCEMENT.md).
2. Follow the [roadmap](ROADMAP.en.md) and [pilot protocol (French)](docs/VALIDATION-PILOTE.md).
3. Read [INSTALL.en.md](INSTALL.en.md) and [CONTRIBUTING.en.md](CONTRIBUTING.en.md).
4. Follow the [illustrated tutorial](docs/en/TUTORIEL.md) to produce a synthetic example and read the reports.

From PowerShell at the project root, with dependencies installed:

```powershell
.\scripts\gar-inventory.bat "D:\ArchivesFITS" --output ".\local\premier-inventaire"
```

Choose a new output directory outside the archives. SHA-256 hashing reads every file and may take time. Reports may contain private information; they stay local. See the [output and exit-code contract (French)](docs/CONTRAT-INVENTAIRE.md).

To group a manifest already on the computer without reopening FITS files:

```powershell
.\scripts\gar-sessions.bat ".\local\premier-inventaire\manifest.json" --output ".\local\seances-01"
```

Declared dates and configurations stay separate; gaps longer than 30 minutes split a group by default. Copies, stacks and unusable dates are explained in the exclusions. The [session contract (French)](docs/CONTRAT-SEANCES.md) details limitations and exit code `2`, which can indicate expected exclusions. No file is moved. Use the stated local destination so nothing is written to the external observation device.

To diagnose timestamps in the same manifest without reopening observations:

```powershell
.\scripts\gar-timing.bat ".\local\premier-inventaire\manifest.json" --output ".\local\horodatages-01"
```

The [timestamp diagnostic (French)](docs/CONTRAT-HORODATAGES.md) distinguishes written resolution from accuracy. It calculates no mid-exposure time; times remain unqualified without independent evidence. Exit code `2` after report generation states this limitation even if cadence shows no anomaly.

To examine the WCS information available in the same manifest:

```powershell
.\scripts\gar-wcs.bat ".\local\premier-inventaire\manifest.json" --output ".\local\wcs-01"
```

The [WCS diagnostic (French)](docs/CONTRAT-WCS.md) does not reopen FITS files or calculate sky positions. Because the manifest is partial, exit code `2` after report generation states that no astrometric solution is certified.

Personal FITS files, observing coordinates and local settings must not accompany public contributions. See the [data policy (French)](docs/DONNEES.md).

To prepare working copies in `local/`, follow the [local-sample contract (French)](docs/CONTRAT-WORKSET.md) and [illustrated tutorial](docs/en/TUTORIEL.md). Sources are read only; complete headers and constructed models stay private and do not certify sky positions.

The [astrometry command (French)](docs/CONTRAT-ASTROMETRIE.md) then provides an offline comparison against stars without refitting the WCS. Criteria must be fixed before evaluation. Obtaining a catalogue over the network, if needed, is a separate, explicitly authorised step.

To register frames already copied without accessing the historical sources:

```powershell
.\.venv\Scripts\python.exe -m gar register ".\local\lot\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\recalage-01"
```

The [registration contract (French)](docs/CONTRAT-RECALAGE.md) explains held-out check stars, criteria, composition with the reference WCS and inherited error. No FITS is changed; this command accesses no external device or online catalogue. The [tutorial](docs/en/TUTORIEL.md#12-register-three-local-frames-with-held-out-checks) provides a fully synthetic illustrated example.

To check the composed coordinates against the local catalogue without refitting the models:

```powershell
.\.venv\Scripts\python.exe -m gar gaia-frames ".\local\lot\workset.json" --registration ".\local\recalage-01\registration.json" --catalog ".\local\references\catalog.csv" --output ".\local\gaia-poses-01"
```

The [Gaia frame contract (French)](docs/CONTRAT-GAIA-POSES.md) distinguishes the verdict based on held-out check stars from the secondary summary of all detections. The catalogue must have its `provenance.json` with SHA-256. Everything is local, without USB access or downloads; times and the absolute error budget remain unqualified.

To prepare time evidence from existing local copies without accessing originals:

```powershell
.\.venv\Scripts\python.exe -m gar time-evidence ".\local\lot\workset.json" --output ".\local\preuves-temps-01"
```

Exit code **2** means the evidence package was produced while time remains unqualified. The [illustrated tutorial](docs/en/TUTORIEL.md#15-prepare-timestamp-qualification-on-local-copies) explains the six outputs, synthetic case and evidence still required. No UTC mid-exposure timestamp is calculated.

To try moving-object searches without real observations or USB access:

```powershell
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\gar.exe moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

The [prototype contract (French)](docs/CONTRAT-MOBILES-SYNTHETIQUES.md) explains criteria and retained failures. At work package 19, 381 software tests pass across the benchmarks, pilot, injections and their diagnostic. The initial synthetic suite recovers six nominal moving objects and three intermittent ones. Five faint or very slow injections are missed. This exercise qualifies no real result or instrument timestamp.

![Animation computed from the prototype's synthetic images, with measured tracks](docs/images/exemple-mobiles-animation.gif)

*Fully synthetic images; lines connect measured candidates. The [beginner's path](docs/en/DEMARRER-DE-ZERO.md#13-mission-find-moving-points) and [reference tutorial](docs/en/TUTORIEL.md) explain how to reproduce the animation.*

## Explore the limits

The [new limits benchmark (French)](docs/LIMITES-DETECTEUR.md) measures the unchanged engine on **120 sequences / 960 synthetic images**. Very slow moving objects are missed; higher noise reduces recovery. Outside the aligned-image assumption, field drift produces many false candidates among stars. Controls and failures remain visible; no real-data performance is inferred. The [mission intended for ages 10 and up](docs/en/DEMARRER-DE-ZERO.md#13-bis-mission-find-the-search-tools-limits) reproduces maps and animation without USB access.

![Recovery map actually computed from the new synthetic images](docs/images/limites-detecteur-grille.png)

## Register before searching

The [registration-then-search pipeline (French)](docs/RECALAGE-MOBILES-SYNTHETIQUES.md) compares 40 new synthetic sequences without changing engines or FITS pixels. Overall criteria are **not all met**: only 15/20 primary sequences are usable after registration. Their 15 moving objects are recovered without false candidates; the other five sequences are blocked by insufficient check-star coverage. On seven comparable drift/combined sequences, 557 false candidates drop to zero, without extrapolating to blocked sequences. The [mission intended for ages 10 and up](docs/en/DEMARRER-DE-ZERO.md#13-ter-mission-stabilize-positions-before-searching) also explains expected exit code 2, refusals and coordinate overlays on a fixed background.

## Distribute check stars and prepare the Seestar pilot

[Spatial check-star allocation (French)](docs/CONTROLES-SPATIAUX.md) is compared with the earlier partition on **50 new synthetic sequences**: 20/20 primary sequences are available, versus 17/20 on the same images. Twenty moving objects are recovered without false candidates; fifteen negative controls remain refused. Criteria are unchanged and the normal registration command is not replaced. Earlier results are preserved. The [illustrated educational mission](docs/en/DEMARRER-DE-ZERO.md#13-quater-mission-distribute-check-stars) reproduces the trial.

**Seestar images are now being used:** [eight real frames prepared as verified local copies (French)](docs/PREPARER-SERIE-SEESTAR.md) were used for the natural pilot, then for a trial on derivatives with artificial injections. FITS files stay intact; the natural control retains zero candidates. The [tutorial intended for ages 10 and up](docs/en/DEMARRER-DE-ZERO.md#new-mission-recover-deliberately-added-points) reproduces the new steps on a synthetic background without a USB drive. Scientific timestamps, sensor modelling and end-to-end performance remain to be qualified.

![Eight real Seestar frames, an authorised CC0 example](docs/images/reels/seestar-serie-cc0.png)

*Real images shared under [CC0 1.0 (French)](docs/images/reels/LICENCE.md) with the maintainer's explicit permission. 2×2 averaging and display stretching; no FITS rewritten and no scientific detection validated. The code retains its GPL-3.0-or-later licence.*

## Contribute and verify

Propose a goal, produce a limited change, open a pull request, wait for review, and iterate. Scientific changes must state their assumptions, references and validation criteria. Decisions are recorded publicly; private data stay local.

See [governance](GOVERNANCE.en.md), [third-party licences (French)](docs/LICENCES-TIERCES.md) and [sources (French)](docs/SOURCES.md).

A [note proposing Seestar S50 metadata improvements (French)](docs/PROPOSITIONS-SEESTAR-S50.md) gathers clarification requests and improvements for discussion with the community. It separates limited findings from recommendations.

[English version — Seestar S50 FITS recommendations](docs/SEESTAR-S50-FITS-RECOMMENDATIONS.en.md), including the translated illustration and references.

The [data rules in both languages](docs/en/LIRE-EN-DEUX-LANGUES.md#6-read-the-data-rules) and [illustrated chapter 61](docs/en/TUTORIEL.md#61-understand-the-rules-and-read-a-synthetic-workshop) help relate contracts to explained synthetic workshops.

The [FR/EN trial and rights guides](docs/en/LIRE-EN-DEUX-LANGUES.md#7-read-trials-and-rights) and [chapter 62](docs/en/TUTORIEL.md#62-read-a-detection-trial-and-check-its-limits) explain how to read historical results and annotated workshops.

The [FR/EN syntheses and contribution templates](docs/en/LIRE-EN-DEUX-LANGUES.md#8-read-syntheses-and-prepare-a-contribution) are introduced in [illustrated chapter 63](docs/en/TUTORIEL.md#63-read-the-syntheses-and-choose-a-contribution-template).
