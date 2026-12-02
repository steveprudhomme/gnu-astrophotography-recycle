# Pilot protocol and validation criteria

[Version française](../VALIDATION-PILOTE.md).

Historical milestones and planned acceptance requirements are retained below. They do not announce new capabilities or new scientific qualification.

## First moving-object pilot on eight local copies

[Batch 16](PILOTE-MOBILES-SEESTAR.md), with plan `8f5a64b` published before code, ran registration then searching on the eight frames prepared in batch 15. Seven accepted models with 64 to 77 checks, nine cells and four quadrants; check P95 between about 0.69 and 1.09 native pixel. Search completed with zero candidates, private real before/after GIF, intact copies and no new USB/network access. This validates neither sensitivity, false-alert rate, time nor scientific measurement.

The 19 new tests are synthetic: a known moving object recovered, zero control candidates, count refusal without false zero, native transformations and common domain, masks, audit/integrity, no source or truth access, read-only operation and partial outputs. The suite has **335 passing tests**. Earlier experiments remain documented below; this first real pilot does not change their results.

Authorization reaffirmed in batch 17 adds CC0 distribution of the real GIF and two illustrations to the media notice. Three additional synthetic tests check explicit real mode and metadata, giving **338 passing tests in 78.93 seconds**. This checks distribution, without a new search or scientific qualification; copies and report remain intact.

## Conditional recovery on derivatives, batch 18

Plan `9344495` published before code on a dedicated branch. With accepted registration frozen, [injections](INJECTIONS-SEESTAR.md) test three peaks, four speeds and three fixed starts: 36 series plus one control. On real background: **10/36 artificial additions recovered, 26 missed, zero unavailable**, no unmatched candidate, control identical to the natural pilot without a candidate. This conditional result tests neither astrophysical registration error, a full sensor model nor a magnitude limit; three paths on the same frames are not independent.

On the new exercise's entirely synthetic background: 12/36 recovered, 24 missed, control without a candidate, three bright nominal additions recovered and none of the too-slow additions at 0.03 recovered. Nineteen new synthetic tests bring the suite to **357 passing tests in 123.13 seconds**; figures are checked again after a display adjustment, without changing measurements. FITS, natural report and engines remain intact, without USB access. Generation, blind analysis and scoring are separate, with candidates frozen before answers are read.

## Diagnosis after scoring, batch 19

Plan `b69ca08` published before code. The [diagnostic](DIAGNOSTIC-MANQUES.md) reads frozen positions and scores without calling search functions: 26 misses reconciled, nine outside speed range and 17 with limited support from recorded detection onward. Of these 17, nine have zero frames containing a nearby point, four have two, three have three and one has four, at radii 1.5 and 3 native pixels; none reaches five frames. Field and filter restrictions remove no additional observed support in these cases. This proves neither a physical cause nor low brightness alone.

Twenty-four entirely synthetic tests bring the suite to **381 passing tests**; they also cover ambiguities, changed-input refusal, unknown/incomplete states, subsets and no engine calls. The nine speed exclusions retain their other observed losses. Recoveries, candidates, original reports, derivatives, copies, engines and thresholds remain unchanged. Drawings use pixels after diagnosis for display only, without USB reading; new public figures are synthetic.

## Trace of internal decisions, batch 20

Plan `08219f0` published before code, with three parallel agents on distinct files. The [trace](TRACE-DETECTEUR.md) uses the same detector and Photutils 3.1.1 with pinned sources; reconstructed filters must reproduce the library, then the engine and frozen native-pixel positions within 10⁻⁹. The 17 cases give 136 identical lists: at both radii, 115 images without a nearby raw maximum and 21 with a retained point, without observed nearby shape or margin rejection. Possible causes of absent maxima remain unresolved; images share backgrounds and are not independent.

The 42 new synthetic tests check known and unknown gates, integrity, divergences, no new tracks/injections and drawing without redetection. From clean commit **`f6ec207`**, the full suite gives **423 passing tests in 139.60 s**; three commands with exit codes 0 reproduce twelve synthetic images and traces and two PNGs. The 136 real traces are identical, 360 inputs and notices/media intact; guards stay at zero for association, stationary removal, injection, external/network access and FITS/NPY writes. Pixels are reread only for the authorized trace and display; this does not change batch 19's pixel-free evidence. Five CC0 media stay unchanged, new real details private. Internal review only, no instrumental or child trial, no automatic GitHub check configured.

## Absent maxima, batch 21

Plan `4a5bd4b` and the extension of the three-agent mandate are published before code. The [diagnostic](ABSENCES-MAXIMA.md) checks score, diagnostic 19, 17 individual traces and 136 pieces of batch 20 evidence before retaining the cohort of 115 absences and context 21. Global maps and seeds are calculated without imposed positions; equality to library, traces and frozen positions is required. Filters, thresholds and versions remain unchanged.

At native radius 1.5, first empty gates: local comparison 69, threshold 46; at radius 3: local comparison 47, threshold 68. Regardless of order, 105 circles have no above-threshold response at either radius, while ten have one without a nearby local maximum and with a recorded higher neighbour. Obstacles overlap; 22 first gates change between radii. No complete mask or edge exclusion in this cohort, no neighbour identity or physical cause demonstrated. The 21 contextual centres are not necessarily 21 seeds within the small circle. No new candidate or scientific success.

The 48 new synthetic tests pass in 32.61 s, including direct maps, altered protocols and caches, answer guards and figures without searching. From clean commit **`f1f159f`**, the suite gives **471 passing tests in 172.63 s**; three commands reproduce twelve synthetic images/traces and two PNGs, real replay retains 136 traces and cohorts 115/21. The 380 inputs, traces and notices/media are intact; guards stay at zero for association, stationary removal, injection, external/network access and FITS/NPY writes. The 58 earlier commands are not claimed all rerun. Internal review only, local tests and no automatic GitHub check configured; no new scientific or time qualification.

## Representative-motion domain, batch 22

Plans `082e162` and supplement `e823f6c` published before their operations, three agents and frozen thresholds. The [trial](MOBILES-REALISTES.md) converts angular scenarios using declared optics without qualifying clock or absolute scale. The current domain starts near a nominal 861″/h, above scenarios 10/30/60″/h. Two fast technical controls without trailing check the software path; sixteen angular cases per context include seven trail samples over the declared exposure. Candidates are frozen before answers are read.

On two eligible real backgrounds: A 5/18 recovered, B 4/18, with 0/12 slow and 2/2 technical controls each, 3/4 then 2/4 at 900″/h; zero unavailable on A/B, identical natural controls without candidates and zero unmatched. C is accepted for natural registration but refused before injection (139.4 s >120 s): its 18 cases are unavailable, not missed or recovered. Blocks from the same field are not independent nights. Sixteen additional copies are intact, subsequent analyses and reproduction local without the source drive. **Slow-motion suitability not satisfied**, no known natural positive control or universal scientific validation; no threshold relaxed to pass.

The 46 new synthetic tests pass in 37.02 s; full suite **517 tests in 210.82 s** from clean commit `61cac96`. Nine commands with exit codes 0 reproduce sixteen synthetic FITS, the same 152 derivatives and 19 reports per background, scores and three figures on two synthetic and two real backgrounds; C stays refused. The 379 watched inputs and older derivatives, 24 real copies and five CC0 media are preserved; no external/network access, FITS or old NPY writes during analyses/reproduction. Only initial authorized copying read sixteen source files in `rb`; before/copy/after integrity is checked and copying is not repeated. Local tests, 61 earlier commands not claimed all rerun, no automatic GitHub check or independent scientific qualification.

## Goal and scope

Qualify archives before measuring. Phases 1 and 2: inventory, then scientific checks of a session lasting 30 to more than 60 minutes, if available. Do not choose only the best frames; retain those revealing clouds, drift and interruptions. A private sample of three frames and a reference is now available as verified local copies; it does not represent the entire archive population.

## Prepare the local batch

1. Preserve the original archive intact; calculate SHA-256 hashes before processing. Make synthetic data for destructive error-resistance tests.
2. Record instrument, known firmware, mount mode, filters, export settings and earlier processing. Mark unknowns explicitly.
3. Record file/HDU count, total covered duration, cumulative exposure and interruptions. Do not confuse session duration with cumulative integration.
4. Place outputs and references outside the repository and input root; allow available space. Prevent writes to inputs.
5. Prepare authorized catalogues/calibrations locally. Preserve version, licence, hash, epoch and download date.

## Check matrix

| Test | Implementation and measurement | Acceptance |
|---|---|---|
| Integrity | Before/after hashes, read-only operation, distinct paths | 100 % of originals unchanged; every write attempt rejected |
| Completeness | Reconcile files, HDUs, images, duplicates and errors | No file ignored without explicit status |
| Formats | Synthetic: empty, truncated, multi-HDU, floating/integer, scaling, compression | Correct reading or reasoned rejection; no input repair |
| Metadata | Missing keys, ambiguous units, out-of-domain coordinates, unknown filters | Raw data preserved; unknowns not replaced by silent defaults |
| Time | Scales, mid-exposure, order, duplicates, date rollover and synthetic leap second | No time-zone confusion; convention and precision documented or export blocked |
| Geometry | Rotation, translation, edges and overlap, comparison with local reference | Transformations and residuals documented; use thresholds defined before application |
| WCS | Independent-star residuals, units and projection, RA 0/360° | No scientific coordinates if reference is insufficient |
| Pixels | Unknown Bayer, RGB, saturation, calibrations and double correction | Processing path established or limitation declared |
| Reproducibility | Two runs with identical versions, references, parameters and seeds | Same scientific inputs/outputs within declared numerical tolerances |
| Offline | Network disconnected, missing or outdated tables | No implicit network access; explicit traceable error or warning |
| Windows | Standard account, spaces/accents, access refusal, insufficient space | No privilege required, no silent loss, usable error |

Exploratory thresholds of delivered modules are fixed before their trials and results are described below. They are not universal S50 performance, and photometry remains to be developed. Define new criteria in versioned configuration before examining the final evaluation batch; do not tune thresholds to embellish its result.

For MPC astrometry, consult the published recommendation of consistency below one arcsecond and its conditions; this is neither guaranteed S50 performance nor a sufficient criterion alone. A time error `sigma_t` produces a position contribution of order `v × sigma_t` for angular speed `v`: it can dominate for a fast mover.

## Scientific trials to add in phases 3 and 4

### Moving objects

Inject sources into **synthetic or derived copies**, with a documented range of fluxes, speeds, orientations and distances from stars/edges. Separate association-only tests from tests covering the full processing chain. Compare with a no-mover batch, hot pixels, streaks, noise and registration defects.

Report recovery recall, false positives per image or area and per duration, position/speed biases, uncertainties and sensitivity domain. Repeat with multiple seeds. A candidate must be consistent over multiple frames; minimum count and time limits will be fixed before evaluation. Human checking on native images remains necessary. No candidate does not prove no object.

### Photometry

Use multiple comparison stars, an independent check star and injections of known variations. Test contamination, galaxy background, saturation, clouds, PSF changes and differences between green subarrays. Compare fluxes and errors with an independent reference method.

Report bias, check-star scatter versus flux, time correlation, residuals normalized by their errors and coverage of stated intervals. Do not artificially shrink errors until a smooth curve appears. A session shorter than an hour cannot confirm every variability period.

## Exit conditions and deliverables

- `manifest.json` and `inventory.csv`: identifiers, HDUs, metadata and statuses.
- `run.json`: versions, parameters, reference hashes and effective configuration.
- `quality.json`: time, calibration, WCS, exclusion reasons and limits.
- `report.md` and PNG: pilot results, comparison with criteria and anomalies.
- From the corresponding phases: measurement tables, uncertainty budgets, GIF, export report or refusal.

Separate verdicts: **exploration only**, **qualified astrometry**, **qualified instrumental photometry**, **qualified export**, or **insufficient data**. Phase 2 may finish with documented insufficiency; unqualified paths remain blocked.

Authorization for actual submission remains separate from local export generation. Check the AAVSO format, ADES submission schema and ALCDEF version used; record their hash. Never publish local products automatically.

## Planned automation framework

The first module now uses `pytest`: 25 synthetic cases cover inventory, preservation, extensions, compression, errors and Windows interfaces. Run `python -m pytest -q` from the root; see the [illustrated tutorial](TUTORIEL.md) and [inventory contract](CONTRAT-INVENTAIRE.md). Scientific timing, geometry and measurement tests, injection trials and portable distribution remain to be developed. Public examples are generated on demand under GPL-3.0-or-later; no personal dataset is distributed.

Indicative grouping adds 42 cases, bringing the total to 67 tests. They check thresholds, configurations, declared dates, directories, exclusions, HDU reconciliation, missing values, invalid manifests and no FITS opening. A nine-file synthetic example produces five groups, six retained HDUs and three expected exclusions. This batch's real check uses only a pre-existing local manifest: compare member identifiers, counts and manifest hash before/after, without a new read or write on external storage. These tests qualify neither time accuracy nor physical measurements.

The time diagnostic adds 33 cases, giving **100 tests** in total. The public eleven-file example gives ten candidate HDUs and six retained for cadence, with planned anomalies. The pilot is compared only through its local manifest; all identifiers are found and source SHA-256 stays identical. Even without a cadence defect, `time_validated` remains false, clock uncertainty and UTC mid-exposure remain unknown. Sources and conditions for future qualification are recorded in [CONTRAT-HORODATAGES.md](CONTRAT-HORODATAGES.md).

Future CI will run these checks without network during analysis, primarily on Windows; a second system may check core portability. It will also check allowed imports, no tracked archives, output schemas and dependency audit. Inventory can run from sources; exploratory stellar checks are described below, photometric validation remains to be developed. Local pilot verification independently compares hashes before inventory, those in the manifest and hashes recalculated afterward; the program alone does not claim this additional check.

The WCS diagnostic adds 36 tests, giving **136 tests** total, concerning declarations and limited numerical calculations, not astrometric accuracy. The public eight-file/nine-HDU case and private-manifest comparison are checked without reopening archives. All identifiers are found and the source hash stays unchanged. Uncollected context prevents claiming a validated solution; see [CONTRAT-WCS.md](CONTRAT-WCS.md).

The local-sample batch adds 11 cases, giving **147 tests**. Before any real copying, read-only operation and selection/destination/integrity refusals are checked synthetically. Selected real copies are hashed before copying, afterward and through rereading sources; only copies are then used to collect headers and build a model. Available historical hashes are compared. This proves neither a stack's exact source inputs nor WCS-model accuracy.

Star comparison adds nine cases, giving **156 tests**. Criteria are those fixed in `d349984` and `fe3b1c4`, before evaluation. The synthetic trial recovers the known bias without adjusting WCS; bad geometry, insufficient count/coverage and chance-match cases do not pass. The local-copy pilot satisfies empirical thresholds, with unchanged hash. Residuals and bootstrap interval are not a complete absolute error budget; check stars' independence from initial construction remains unknown. See [CONTRAT-ASTROMETRIE.md](CONTRAT-ASTROMETRIE.md).

Registration adds 21 cases, giving **177 tests**. Plan `6480df2` precedes code and measurements; check criteria: ≥20 fitting matches, ≥10 held out, median ≤0.75 pixel, P95 ≤1.5 pixel, ≥6 cells and all four quadrants. Held-out stars contribute neither to hypothesis selection nor fitting. Three local frames satisfy these criteria, with four hashes unchanged, without USB or network access. The model composes rotation/translation then frozen reference WCS, preserving SIP; no WCS is copied into FITS. Absolute error is inherited, radius selection and Bayer biases remain limits. See [CONTRAT-RECALAGE.md](CONTRAT-RECALAGE.md) and the tutorial's illustrated synthetic example. Time qualification and uncertainties of future measurements remain open.

Gaia frame checking adds 20 cases, giving **197 tests**. Prior plan `93c13cb`: ≥20 held-out matches, median ≤2″, P95 ≤4″, ≥6 cells and four quadrants per frame. The main check excludes fitting detections; the all-detection review is secondary. Models are frozen and the known synthetic bias remains measured. Three private frames satisfy criteria, without changed inputs or USB/download access. Shared references are listed; no statistical independence, time qualification or submission certification is inferred. See [CONTRAT-GAIA-POSES.md](CONTRAT-GAIA-POSES.md).

Time preparation adds 26 cases, giving **223 tests**. Prior plan `a157beb`: full headers read only from verified copies, without pixels or network; ambiguous dates, duplicates, units and declared errors retained. Even the metadata-rich synthetic case qualifies no time. On the pilot, the dossier and eight requirements are produced with four copies and workset unchanged; this command receives no independent measurement. A completed template is not ingested as evidence and a future trial does not retroactively certify archives. See [CONTRAT-PREUVES-TEMPS.md](CONTRAT-PREUVES-TEMPS.md) and the [preparatory protocol](PROTOCOLE-QUALIFICATION-TEMPS.md). Software-test results are not instrumental time qualification.

The operational supplement planned in `0ad755c` provides a [campaign worksheet](CAMPAGNE-TEMPORELLE.md) and five documentary templates without changing analysis code. Their structures, proposed blocks, empty log, unknown values and refusal of qualification are checked statically. No measurement or new software/instrumental validation follows from these checks; 223 tests remain those of batch 0.9. The private dossier uses only the existing local report, preserved by hash, without reopening FITS or accessing USB.

The moving-object prototype adds 18 cases, giving **241 tests**. Plan `a072ff1` and thresholds precede it. Across 18 synthetic eight-image sequences, six nominal and three intermittent injections are recovered without false candidates in the three controls. Five missed injections in the faint/slow scenario stay visible; total 16/21 does not replace scenario-level results. Positions, fictional velocities, integrity, no network and truth separation are checked. PNG/GIF come from synthetic pixels and measured candidates; no real-moving-object performance or clock accuracy is inferred. The [contract](CONTRAT-MOBILES-SYNTHETIQUES.md) describes selection and limits; the [learning path](DEMARRER-DE-ZERO.md) allows rebuilding the application from code and reproducing all modules without private data.

The [limits benchmark](LIMITES-DETECTEUR.md), plan `6f3e6c5` published before code, adds 19 cases: **260 passing software tests**. It reuses unchanged engine 0.10 on 120 sequences / 960 images, five new seeds and 110 injections. Results are descriptive without overall scientific validation: slow/faint objects and noise limit recovery, and shared alignment defects can make stars become false candidates. Drift of 0.15 pixel/s gives 200 false candidates across five sequences, its rotation combination 194; ten aligned controls give zero. Unaligned geometric cases are deliberately outside the domain, without registration run; they certify neither a general S50 defect nor real performance. The report preserves misses, match-conditional errors, rates and provenance. No USB access, instrumental measurement or real collection supplements the pilot in this batch.

The [registration/moving-object connection](RECALAGE-MOBILES-SYNTHETIQUES.md), plan `286af43` published before code, adds 17 cases: **277 passing software tests**. On 40 new synthetic sequences, overall criteria are not all satisfied: five of twenty main sequences are blocked for insufficient check coverage. Fifteen available ones recover their fifteen moving objects without false candidates. Paired comparison of seven available main drift/combination sequences gives 557 → 0 false candidates, without losing the seven moving objects; no overall reduction is inferred for three unavailable branches under these conditions. Ten accepted controls give zero afterward, five negatives stay blocked as planned, 8-degree rotation stays descriptive. Engines and FITS are unchanged; no USB or instrumental trial, no upgrade of the real pilot's scientific verdict.

[Batch 14 spatial checks](CONTROLES-SPATIAUX.md), plan `bbe9776` published before code, add twenty cases, giving **297 passing software tests**. Fifty synthetic sequences and new seeds compare both partitions with unchanged criteria: 17/20 main availability historical and 20/20 spatial on the same images, twenty moving objects recovered without false candidates, fifteen genuinely insufficient negatives blocked. Eight exploratory criteria are satisfied on this set; older refusals are not rewritten. This prepares [review of a real series](PASSAGE-AUX-IMAGES-SEESTAR.md), but validates neither Bayer, clock nor celestial budget. Preparation in this batch rereads only a local manifest and existing documents, without real FITS or USB.

[Batch 15](PREPARER-SERIE-SEESTAR.md), plans `594c19e` and `ae07304` published before their operations, prepares eight consecutive real frames as verified local copies: matching historical/source-before/copy/source-after hashes, completed local configuration audit and pixel reading. These checks validate neither common stellar field, motion nor clock; all these statuses remain false. The 19 new **entirely synthetic** tests bring the suite to **316 passing tests**. Distribution of two rendered real PNGs is explicitly authorized [CC0](images/reels/LICENCE.md); FITS, headers and reports remain private. Next batch: adapt and run an exploratory pilot on prepared copies without synthetic relabelling.
