# Roadmap

[Version française](ROADMAP.md).

GNU Astrophotography Recycle reuses Seestar S50 astronomical archives to search for suspicious passages and prepare traceable measurements.
The initial scope also includes photometry, variable stars and scientific exports, which still need qualification.

**Version: `0.17.0-alpha.62` / `0.17.0a62`. Experimental project. Updated: 2 January 2027.**
Priority: obtain a verifiable natural recovery, then process a session before extending the survey.
Historical engines and thresholds remain preserved. The R37 review started no new scientific calculation.

## REG-20 — readiness from local reports, 2 January 2027

Bounded mandate: find an eligible comet window using saved evidence only.
This explicit resumption covers audit and publication; no FITS, USB, detector, fitting or replay.

- [x] REG-20-A — Publish this plan and verify its remote commit before coding; seal the selected JSON list.
- [x] REG-20-B — Coordinator: `src/gar/comet_report_audit.py`, manifest coverage, counts and six preserved gates per context.
- [x] REG-20-C — Coordinator: `examples/comet_report_audit_demo.py`, `examples/run_comet_report_audit.py`, fictional cases and bounded guarded reading.
- [x] REG-20-D — Coordinator: `tests/test_comet_report_audit.py`, refusals, unknowns, duplicates, partitions and model context.
- [x] REG-20-E — Documentation agent: `docs/FENETRES-COMETES-RAPPORTS.md`, English mirror, FR/EN chapter 127 and `docs/images/fenetres-cometes-rapports.svg`.
- [x] REG-20-F — Coordinator: publish tested sources before real audit, outcome, SemVer, review, PR and GitHub.

EX-20-1: start from the local 166-identity manifest and completed-report index, without reading the 442 MB consolidated report.
Select the 36 indexed reports whose identities all belong to the manifest; add historical REG-14 and REG-15 contexts.
Seal explicit JSON paths, hashes and exclusions; other reports and unmeasured data remain outside the conclusion.
Read at most 8 MiB per JSON and 32 MiB in total, sequentially; never follow FITS paths inside documents.
EX-20-2: reuse historical checks for six gates, strict flags and reference binding.
Check saved partitions without recreating them; distinguish index-inferred counts, measured counts and actually matched controls.
Forty source centres are necessary for ten controls under the quarter rule; they guarantee neither matching nor coverage.
Reference identity is not independent validation; exploratory output is not strict admission.
Never transfer a model, metrics or controls to another window; retain duplicates in their original contexts.
EX-20-3: read cached metadata for compatibility, ordering and declared time gaps, without qualifying UTC or physical comet presence.
Classify every window as eligible for separate preparation, blocked or unknown, with reasons and missing evidence.
Report coverage of the 166 identities, unique windows and the first eligible lexical context, if any.
T-20-1: test 39/40 centres, six gates, missing values, invalid partitions, wrong context and non-independent reference.
Keep the guard: duration ≤ 600 s, resident memory < 4 GiB, free RAM > 1 GiB, free disk > 3 GiB; no parallel computation.
Acceptance: explained inventory even without an eligible window; no natural validation or inferred absence of objects.
Google Drive guide reread; illustrated FR/EN tutorial and useful bilingual comments; planned `0.17.0-alpha.62` / `0.17.0a62`.
Real reports private, public figures fictional; engines, thresholds, caps, old outcomes and reserved lock preserved.

## REG-20: outcome and next gate

**No eligible window is established in the selected reports.**
The audit examines 38 contexts representing 37 distinct ordered selections; one duplicate stays in separate contexts.
36 contexts are blocked and two remain unknown; no preparation selection is proposed.
Reports represent 148 of the manifest's 166 identities; 18 stay outside represented windows in this scope.
140 identities have a consistent saved source partition; seven also have a measured source count in the same context.
Counts inferred from known partitions range from 5 to 36; recorded matched controls range from 0 to 8.
These are not new measurements; references, repeated occurrences and unknowns remain distinct.
41 JSON files total 3,884,323 bytes; three reports outside the manifest and one oversized report remain excluded.
The conclusion covers neither all archives, unmeasured data nor the excluded report's content.
31 tests pass; the guarded audit finishes in 1.336 s, with a 116.99 MiB observed peak, final reading and empty job.
No FITS, detector, fitting, USB or replay; engines, thresholds, caps, sources and historical reports preserved.
See the [illustrated REG-20 guide](docs/en/FENETRES-COMETES-RAPPORTS.md) and FR/EN chapter 127.

**Proposed REG-21, not executed:** prepare a documentary review of the 18 unrepresented identities.
Use local metadata and logs to explain missing reports, then fix any future bounded batch.
Do not process images, retry blocked windows or promise more stars during that preparation.
A different method or natural positive control requires a separate decision.

## REG-19 — two local-copy diagnostics, 2 January 2027

Bounded mandate: explain missing control centres with two local copies fixed before pixels.
This explicit resumption covers diagnostics and publication; no large survey or new reserved set.

- [x] REG-19-A — Publish this plan and verify its remote commit before coding; seal local selection before pixels.
- [x] REG-19-B — Coordinator: `src/gar/star_shortage.py`, unchanged-detector trace, rejection counts and descriptive background grid.
- [x] REG-19-C — Coordinator: `examples/star_shortage_demo.py`, `examples/run_star_shortage.py`, fictional example and bounded real execution.
- [x] REG-19-D — Coordinator: `tests/test_star_shortage.py`, parity, refusals, counts, mask, grid and data preservation.
- [x] REG-19-E — Documentation agent: `docs/MANQUE-ETOILES-CONTROLE.md`, English mirror, FR/EN chapter 126 and `docs/images/manque-etoiles-controle.svg`.
- [x] REG-19-F — Coordinator: publish tested sources before pixels, two private diagnostics, visual review, outcome, SemVer, PR and GitHub.

EX-19-1: choose the first refused non-reference in REG-15 replay and the first accepted non-reference in REG-10 replay.
Use saved report order; no selection from new outcomes or new pixel reads.
Frames share 10 s duration, gain 80 and geometry; different filters, fields and dates remain confounders.
Seal explicit local paths, hashes, historical centres/statistics and manifest links; do not browse source media.
EX-19-2: read only these two FITS sequentially in the REG-18-G monitored group.
Run one trace per frame of unchanged historical code; check centres and statistics against saved values.
Do not repeat registration, moving-object search, injection, FWHM comparison, session, design or reserved processing.
Keep 5 × noise, FWHM 2 reduced, 2 × 2 mean and all filters, masks, margins, isolation rules and caps.
Pin the Photutils version and internal sources used; reject incompatible traces or missing parity.
EX-19-3: count proposed peaks, finite values, centroid bounds, sharpness, roundness measures, margin and isolation.
Retain individual reasons; a proposed peak is not a confirmed star.
Measure median and dispersion on nine 3 × 3 tiles, using the same statistical clipping parameters.
Describe background variation and global/local noise ratio; feed none of these results into detection.
Keep one private real annotated view per frame; public figures and tests remain fictional.
T-19-1: check traces on fictional cases, inclusive bounds, masking, ordering and absence of fitting.
Keep the guard: duration ≤ 600 s, resident memory < 4 GiB, free RAM > 1 GiB, free disk > 3 GiB; two frames, no parallel computation.
Acceptance: two diagnostics faithful to saved centres, or explained refusal; explicit hypotheses and limits, no required success.
Google Drive guide reread; illustrated FR/EN tutorial, useful bilingual comments, planned `0.17.0-alpha.61` / `0.17.0a61`.
No USB, catalogue, reserved replay or new real-media publication; old reports and lock unchanged.

## REG-19: outcome and next gate

**Both traces exactly reproduce saved centres and statistics.**
The refused frame yields 28 proposed peaks, then 26 centres: one sharpness and one roundness rejection.
Margin and isolation remove no additional centres; no pixel is masked in this frame.
Even accepting all 28 proposals would not reach the 40 centres needed to reserve ten controls.
These peaks already passed detector threshold, separation and border rules; they do not count all real stars.
The accepted frame yields 365 proposals and 273 centres; rejections are preserved by stage.
Global/median-local noise is about 1.001 in the refused case and 1.035 in the accepted case.
At the fixed nine-tile scale, the refused case shows no strong global noise inflation.
This observation does not exclude every local problem or establish true field density or faint-source sensitivity.
Different filters, fields and dates prevent a causal attribution between frames.
27 tests pass; the monitored real diagnostic completes in 1.643 s, with a 164.41 MiB observed peak and empty job.
Two local FITS read, two diagnostic calls, no fitting, moving-object search, reserved replay or USB access.
Engines, thresholds, caps, copies and old reports preserved; real annotated views inspected and kept private.
See the [illustrated REG-19 guide](docs/en/MANQUE-ETOILES-CONTROLE.md) and FR/EN chapter 126.

**Proposed REG-20, not executed:** search already measured local reports for a comet window able to reserve controls.
Check counts and other criteria before proposing a trial; forty centres do not guarantee admission.
If no window is eligible, record that limit and decide on another natural positive control or separate method.
This proposal authorizes no threshold tuning, new image, new detector or general survey.

## REG-18-G — actual-process monitoring, 1 January 2027

New bounded mandate after the quota checkpoint: repair monitoring, without images or design/reserved replay.
The counter is already at 50% remaining; this explicit resumption covers only REG-18-G and publication.
Google Drive guide reread; preserve earlier results, the reserved lock and scientific engines.

- [x] G-A — Publish this plan and verify the remote commit before coding.
- [x] G-B — Coordinator: `src/gar/process_guard.py`, Windows group created before startup, actual-process identity and memory readings.
- [x] G-C — Coordinator: change monitoring only in `examples/stellar_experiment_demo.py`; keep new scientific trials blocked.
- [x] G-D — Coordinator: `examples/process_guard_demo.py`, `tests/test_process_guard.py`, image-free checks and full-group termination.
- [x] G-E — Documentation agent: `docs/SURVEILLANCE-PROCESSUS.md`, English mirror, FR/EN chapter 125, `docs/images/surveillance-processus.svg`.
- [x] G-F — Coordinator: outcome, affected Markdown, version `0.17.0-alpha.60` / `0.17.0a60`, review and PR 103 update.

EX-G-1: create a Windows process group that stops members on close before resuming the suspended launcher.
Identify Python through a launch-bound handshake; check group membership before any task.
Keep monitoring until a final reading, including for short tasks; reject missing or doubtful identity.
EX-G-2: keep exactly 600 s, resident memory < 4 GiB, free RAM > 1 GiB and free disk > 3 GiB.
Keep the 0.1 s interval; distinguish sampled measurements from a hard hardware limit, which is not guaranteed.
Stop the entire group on a limit, probe error or exception; verify that no process remains.
EX-G-3: test a fictional 64 MiB allocation, normal completion, an error and real termination after a simulated over-limit reading.
Simulations retain production limits; do not allocate 4 GiB to trigger refusal.
T-G-1 checks identity, observed memory growth, cleanup, refusals and historical source/report preservation.
Acceptance: correction and image-free evidence; no retroactive memory validation of the sixteen REG-18 trials.
Do not generate/read images, call a detector/fitter, replay the reserve, remove its lock or access USB.
Scientific launches remain suspended after delivery; no implicit new scientific authorization.

## REG-18-G: outcome, 2 January 2027

**Actual-process monitoring is corrected and checked without images.**
The suspended launcher enters a Windows job before startup; all descendants remain contained.
A launch-bound handshake checks the actual process PID and its job membership before the task.
A second reading follows task completion before exit permission; very short allocations remain checked.
Permissions are published atomically; an error, doubtful identity or limit stops the whole job.
16 image-free tests pass; the final demonstration passes all six checks, with empty groups after cleanup.
The real 64 MiB allocation produces an observed rise of 65.58 MiB; the process and libraries also have a cost.
A 4 GiB reading is simulated to check real termination; no 4 GiB allocation or changed cap.
Limits stay at 600 s, resident memory < 4 GiB, free RAM > 1 GiB and free disk > 3 GiB.
Readings remain sampled: this mechanism does not guarantee a hard hardware cap.
Scientific sources, three REG-17 sources, both REG-18 results and the reserved lock are preserved; no detector, fit, image or USB.
See the [illustrated REG-18-G guide](docs/en/SURVEILLANCE-PROCESSUS.md) and FR/EN chapter 125.

**Retained limit:** memory for the sixteen earlier REG-18 trials stays unqualified; no replay occurred.
The initial comparison still shows no count gain and retains the unmatched width-3 detection.
REG-18-C stays open for this incomplete historical evidence; the monitoring repair cannot reconstruct it.
**Next:** review the saved outcome and choose a testable hypothesis before authorizing another scientific trial.
Scientific launches remain blocked; this delivery grants no such authority.

## REG-18 — fictional stellar comparison, 1 January 2027

Mandate: apply the REG-17 protocol to its fictional scenes, without real FITS, USB or catalogues.
Objective: measure detections and registration with two widths, without choosing a variant after inspecting the reserved set.

- [x] REG-18-A — Publish this plan and verify its remote commit before coding.
- [x] REG-18-B — Coordinator: `src/gar/stellar_experiment.py`, deterministic generation, separate extractor and one-to-one truth matching.
- [ ] REG-18-C — Coordinator: `examples/stellar_experiment_demo.py`, bounded sequential execution, progress and new local reports.
- [x] REG-18-D — Coordinator: `tests/test_stellar_experiment.py`, historical parity, truth, refusals and resource guard.
- [x] REG-18-E — Documentation agent: `docs/ESSAI-STELLAIRE-FICTIF.md`, English mirror, FR/EN chapter 124 and `docs/images/essai-stellaire-fictif.svg`.
- [x] REG-18-F — Coordinator: publish tested sources before the reserved set, outcome, SemVer, PR and GitHub.
- [x] REG-18-G — Operational correction after review: monitor the actual Python process on Windows, rather than its launcher.
  Preserve the first sixteen trials and their incomplete memory evidence; no reserved replay or scientific tuning.
  Check the correction with image-free fictional processes before publication; this check does not repair earlier memory measurements.

EX-18-1: validate the existing REG-17 JSON and its three sources before generation; do not change that contract.
New files replace no engine; only FWHM changes from 2 to 3 reduced pixels.
Keep all historical thresholds, filters, masks, margins, isolation rules, parameters and caps.
Check FWHM 2 parity against `registration.detect`, including refusals and centre ordering.
EX-18-2: generate the four scenes, eight frames each, using REG-17 seeds and recipe.
Both widths use identical pixels; separate truth guides neither extraction nor registration.
Measure maximum-cardinality one-to-one matching, then minimum squared cost, within the descriptive radius of 3 native pixels.
Keep recoveries, unmatched detections, centroid errors, counts, capacity and six gates; retain every refusal.
EX-18-3: run the four design scenes first; publish and pin tested code before opening the reserved set.
Then run the reserved set once, without tuning, opportunistic selection, threshold changes or automatic retries.
Each scene/width pair keeps the 600 s limit, memory < 4 GiB, free RAM > 1 GiB and free disk > 3 GiB.
Keep eight frames maximum per trial and one calculation at a time; record each stop and its reason.
T-18-1: check parity, seeds, determinism, no FITS access, ambiguous matching and guards before reserved scenes.
Acceptance: a complete table or explained refusal for every trial; no required success or claimed natural recovery.
Check the quota counter between stages; save and publish at the first safe point with 50% remaining.
Google Drive guide reread; illustrated FR/EN tutorial and useful bilingual comments; planned `0.17.0-alpha.59` / `0.17.0a59`.
No tag/release, new real trial or reserved-protocol change is authorized here.

## REG-18: checkpoint, memory guard correction pending

Eight design and eight reserved comparisons ran with published code `48991e3`.
Both widths recover all fictional positions in the three fields: 512, 512 and 256 per cohort.
Each width admits seven registrations per 64-star field; the 32-star field stays refused.
Width 3 adds one unmatched detection in the reserved broad field; no count gain is established.
95 targeted and historical tests pass; these tests do not validate actual process monitoring.
**Incomplete memory evidence:** Windows launches another Python process; the guard monitored only the launcher.
The initial readings near 4 MiB therefore do not describe computation memory.
Original reports, the reserved set and its lock are preserved; no reserved replay or tuning.
Monitoring is repaired by REG-18-G above; new scientific launches remain suspended.
At alpha.59, the counter had reached 50% remaining; the explicit resumption above is limited to REG-18-G.
See the [illustrated FR/EN guide](docs/en/ESSAI-STELLAIRE-FICTIF.md) and chapter 124.
**Next:** choose a hypothesis supported by saved reports before deciding on another trial.
No real FITS, USB, catalogue, qualified natural object, tag or release.

## REG-17 — separate stellar-extraction protocol, 1 January 2027

Mandate: prepare and seal a synthetic experiment, without running a new detector or reading real FITS.
Objective: compare a different model width, without promising more stars or changing thresholds/caps.

- [x] REG-17-A — Publish this plan and verify its remote commit before coding.
- [x] REG-17-B — Coordinator: `src/gar/stellar_protocol.py`, variable/invariant contract; `tests/test_stellar_protocol.py`, permitted-change checks.
- [x] REG-17-C — Coordinator: `examples/stellar_protocol_demo.py`, new local JSON protocol with pinned sources.
- [x] REG-17-D — Documentation agent: `docs/PROTOCOLE-EXTRACTION-STELLAIRE.md`, English mirror, FR/EN chapter 123, `docs/images/protocole-extraction-stellaire.svg`.
- [x] REG-17-E — Coordinator: tests, frozen protocol, outcome, SemVer, PR and GitHub; no reserved or real trial here.

EX-17-1: preserve the historical engine; separate DAOStarFinder candidate with FWHM 3 instead of 2 reduced pixels.
Only this width may vary; keep 5 × noise, 2 × 2 averaging and saturation at 65 000 ADU.
Keep the margin at 10 native pixels, isolation at 8 native pixels and separation at 4 reduced pixels.
Retain shape filters, noise estimate, flux ordering, masks and historical registration parameters.
Filter statistics depend on width; the same noise multiplier does not imply the same false-alarm probability.
EX-17-2: fix four future fictional scenes: rich 64 sources, broad 64 sources, sparse 32 sources and noise only 0 sources.
Each uses eight 512 × 512 frames and distinct design/reserved seeds; no image is generated or consulted here.
Fix future measures: recovery and false matches with one-to-one matching to separate truth, centroid errors, counts, reserves and six gates.
Descriptive truth-match radius is 3 native pixels, matching the historical radius; this is not a new admission rule.
Retain negatives, noise-only backgrounds and refusals; no tuning after reserved scenes.
EX-17-3: seal sources, parameters, scenes, units and budgets in a new local JSON; reject changes beyond the declared width.
Unchanged guard per future trial: duration ≤ 600 s, memory < 4 GiB, free RAM > 1 GiB, free disk > 3 GiB.
Keep eight frames maximum, with no parallel computation.
T-17-1 checks invariants, prohibited variants, distinct seeds, pinned sources and no detector/fit calls.
Acceptance: reproducible validated protocol, not demonstrated scientific improvement.
Google Drive guide reread; illustrated FR/EN documentation, planned `0.17.0-alpha.58` / `0.17.0a58`, no tag/release.

## REG-17: outcome and next gate

**The protocol is sealed and validated; extractor comparison remains to be run.**
The future candidate may change only model width: three instead of two reduced pixels.
Thresholds, all six admission gates and historical caps remain identical.
The same noise multiplier does not guarantee the same false-alarm probability with a different kernel.
Four future scenes are fixed: rich field, broad sources, sparse field and noise only.
Their design and reserved seeds, recipe, measures and budgets are declared before any generation.
The JSON pins three sources and dependency versions; validation rejects any contract deviation.
76 targeted and historical tests pass. No new detector, reserved scene, real FITS, USB or catalogue is run in this preparation.
No gain in reliable centres, registration or natural recovery is established.
See the [illustrated REG-17 guide](docs/en/PROTOCOLE-EXTRACTION-STELLAIRE.md) and tutorial chapter 123.

**Proposed REG-18, not executed:** implement the separate candidate under this protocol and try the fictional design scenes.
Then retain reserved results without adjustment; keep refusals and negative results.
This next step does not yet authorize another real-image trial.

## REG-16 — saved control capacity, 1 January 2027

Mandate: local JSON only, no FITS, USB, detector, fit or new moving-object temporal association.
Objective: explain capacity limits and distinguish reserved stars, matches and coverage without changing gates.
Acceptance: each frame has a diagnosis or unknown; no readmission or recovery required.

- [x] REG-16-A — Publish this plan and verify the remote commit before coding.
- [x] REG-16-B — Coordinator: `src/gar/control_capacity.py`, partition and match audit under frozen models.
- [x] REG-16-C — Coordinator: `examples/control_capacity_demo.py`, `examples/run_control_capacity.py`, synthetic examples and sealed JSON inputs.
- [x] REG-16-D — Coordinator: `tests/test_control_capacity.py`, bounds, partitions, unknowns and no fitting.
- [x] REG-16-E — Documentation agent: `docs/CAPACITE-CONTROLES.md`, English mirror, FR/EN chapter 122, `docs/images/capacite-controles.svg`.
- [x] REG-16-F — Coordinator: publish tested sources before real audit, outcome, SemVer, PR and GitHub.

EX-16-1: seal REG-15 result, frozen replay and manifest; each≤8 MiB, total≤32 MiB. Check bindings and sources.
Never follow FITS paths in these documents; preserve selection, centres, models and old results.
EX-16-2: check valid, disjoint, exhaustive indices; compare saved reserve with `max(1,N//4)` without repartitioning.
Compute control and training ceilings; forty source centres are necessary to reserve ten controls under this rule.
This necessity is neither a new gate nor a guarantee of admission, coverage or recovery.
EX-16-3: recount matches under each frozen matrix with `mutual`, without `solve` or `rigid_fit`.
Check saved counts and possible reference-index overlap between groups, without new moving-object association.
Reference count alone does not prove a global disjoint bound: groups are matched separately.
T-16-1: synthetic cases around39/40 centres, inconsistent partitions, reused references, missing values and prohibited fitting functions.
Retained guard: duration≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; no automatic retry.
Private real reports, fictional illustrated FR/EN tutorial following reread Google Drive guide; planned `0.17.0-alpha.57` / `0.17.0a57`, no tag/release.

## REG-16: outcome and next gate

**Partition and count audit completed; reserved capacity remains insufficient.**
Source partitions are valid, disjoint and exhaustive; their sizes follow the historical rule.
Matches recounted under frozen matrices reproduce saved counts, without any fitting.
Reserving ten controls by integer quarters requires at least forty source centres; this necessity does not guarantee admission.
Counts before final filters also remain insufficient on this window; removing only those filters cannot solve the shortage.
The engine matches groups separately: reference indices can be reused, as shown in the fictional exercise.
No reference overlap is observed in examined real groups; this does not establish a general disjointness rule.
88 targeted and historical tests pass. JSON inputs, sources, models, decisions, thresholds and caps remain intact.
No FITS, USB, detector, fit, catalogue or moving-object search; no qualified natural recovery.
See the [illustrated REG-16 guide](docs/en/CAPACITE-CONTROLES.md) and chapter 122; real details private.

**REG-17 delivered above:** fictional protocol sealed, no detector comparison or recovery claimed.

## REG-15 — closely spaced comet window, 1 January 2027

Mandate: select eight closely spaced local frames, then try historical registration, without USB or catalogue.
Acceptance: selection frozen before pixels, eight detections and seven registrations or refusals retained; no required success.

- [x] REG-15-A — Publish this plan and verify the remote commit before coding.
- [x] REG-15-B — Coordinator: `src/gar/close_comet_window.py`, deterministic cached-header selection, without reading external source paths.
- [x] REG-15-C — Coordinator: `examples/run_close_comet_window.py`, `examples/close_comet_window_demo.py`, sealed input and separate replay.
- [x] REG-15-D — Coordinator: `tests/test_close_comet_window.py`, ordering, metadata, refusals, integrity and synthetic pipeline.
- [x] REG-15-E — Documentation agent: `docs/POSES-COMETE-RAPPROCHEES.md`, English mirror, FR/EN chapter 121 and `docs/images/poses-comete-rapprochees.svg`.
- [x] REG-15-F — Coordinator: publish tested sources before guarded real trial, outcome, SemVer, PR and GitHub.

EX-15-1: read only the known local comet workset, at most8 MiB; ignore external source paths.
Order entries by DATE-OBS then hash; keep first eight distinct frames without reading pixels or scores.
Require primary2D headers, common even dimensions and same instrument/target/filter/Bayer/exposure/gain/time-mode configuration.
Declared times must increase, share one date and gaps≤1800 seconds; readable time does not qualify UTC.
EX-15-2: seal explicit paths/hashes before images; copies32 MiB maximum each,256 MiB combined.
Load eight copies once through the historical loader; before/after hashes and unchanged workset source.
EX-15-3: use `gar.registration_replay.replay`, unchanged historical detector/fit, fixed first reference, no retry or supplied model.
Retain six gates20/10,0.75/1.5pixel,sixcells,fourquadrants and all historical parameters/caps.
No moving-object search, target region, injection, weak registration, catalogue or COM-01; admission is not comet recovery.
T-15-1: order-independent synthetic selection, inconsistencies and pre-pixel refusals; T-15-2: actual functions on entirely synthetic FITS.
Unchanged guard: duration≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; private real reports, no automatic retry.
Google Drive guide reread; illustrated FR/EN tutorial, planned `0.17.0-alpha.56` / `0.17.0a56`, no tag/release.

## REG-15: outcome and next gate

**The closely spaced window was selected before pixels and actually tried; registrations remain refused.**
Eight detections and seven historical trials were retained, without a new moving-object search or comet recovery.
Median and 95th-percentile errors meet limits, but counts and some spatial coverage remain insufficient.
Reserved control groups contain fewer stars than required; matched controls cannot exceed that reserve.
Reference count alone is not a proven capacity bound because the engine matches groups separately.
Copies, JSON inputs, engines, previous models, thresholds and caps stay intact; no USB or catalogue.
115 targeted and historical tests pass. Exit 2 retains scientific refusal, without a resource stop.
Real details stay private; see the [illustrated REG-15 guide](docs/en/POSES-COMETE-RAPPROCHEES.md) and chapter 121.

**REG-16 delivered above:** capacity audited from JSON, insufficient reserve confirmed, no new fitting.

## REG-14 — natural positive-control eligibility, 1 January 2027

Mandate: qualify the selected local comet window, without USB, catalogue queries or parameter changes.
Objective: decide whether a recovery control is feasible, without confusing blocked search and missed object.
Acceptance: eight copies and linked evidence checked; admissions, refusals and unknowns retained; no required recovery.

- [x] REG-14-A — Publish this plan and verify the remote commit before coding.
- [x] REG-14-B — Coordinator: `src/gar/comet_readiness.py`, eligibility from historical metrics, without fitting or detection.
- [x] REG-14-C — Coordinator: `examples/comet_readiness_demo.py`, `examples/run_comet_readiness.py`, sealed manifest and read-only copies.
- [x] REG-14-D — Coordinator: `tests/test_comet_readiness.py`, admitted, refused, incomplete synthetic cases and provenance links.
- [x] REG-14-E — Documentation agent: `docs/CONTROLE-POSITIF-COMETE.md`, English mirror, FR/EN chapter 120 and `docs/images/controle-positif-comete.svg`.
- [x] REG-14-F — Coordinator: tested sources published before real verification, outcome, SemVer, PR and GitHub.

EX-14-1: seal historical S36 plan, blind result, obstruction report and technical result; each≤8 MiB, total≤32 MiB.
Check hashes and historical sources; preserve eight identities, order, declared times and explicitly selected paths.
EX-14-2: stream-check eight local copies,32 MiB each and256 MiB combined, before/after hashes; no pixel decoding required.
EX-14-3: reread seven models against six unchanged historical gates; identity reference is not a control.
Missing metrics remain unknown; zero controls never become zero residual.
Complete strict admission is required to propose a separate trial; refusal blocks positive-control qualification.
Do not rerun a refused calculation, replace models, lower thresholds or supply a target region to an engine.
T-14-1: synthetic gate, null-value, identity and inconsistency cases, preserving inputs.
T-14-2: bounded real JSON/hash verification; no decoded FITS, detector, fit or external query.
Unchanged guard: duration≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; no automatic retry.
Real reports and details private; fictional public exercise/figure and accessible FR/EN tutorial follow the reread Google Drive guide.
Planned version `0.17.0-alpha.55` / `0.17.0a55`; no new `gar` command, tag or release.

## REG-14: outcome and next gate

**The retained window remains ineligible for a positive control under historical gates.**
Linked evidence and hashes of eight local copies were checked without decoding pixels.
Saved registration models fail strict controls; missing metrics remain unknown.
This is not a searched-and-missed comet: no recovery trial was executed.
Thresholds, caps, models and historical outcomes stay intact. No detector, fit, USB or catalogue.
85 targeted and historical tests pass. Real details stay private.
See the [illustrated REG-14 guide](docs/en/CONTROLE-POSITIF-COMETE.md) and tutorial chapter 120.

**REG-15 delivered above:** closely spaced window tried with unchanged gates; registrations refused, no recovery.

## REG-13 — deferred proposal review in batches, 1 January 2027

Mandate: continue REG-12 review on the same eight local copies, without detection, fitting, new association or USB.
Objective: examine deferred proposals while distinguishing generation, inspection, unknowns and unestablished identity.
Deliverables: sealed complete partition, batches of at most12 cards, sheets/GIFs, atlases and private observations linked to media.
Acceptance: every deferred proposal has a review observation or retained refusal, with explicit resolution and scope.
This mandate covers all successive batches; no additional approval is requested between routine authorized batches.

- [x] REG-13-A — Publish this plan and verify its remote commit before coding.
- [x] REG-13-B — Coordinator: `src/gar/review_batches.py`, review-history validation, stable partition, display adaptation and atlases.
- [x] REG-13-C — Coordinator: `tests/test_review_batches.py`, exhaustive partition, no duplicates, incomplete history, caps and view provenance.
- [x] REG-13-D — Coordinator: `examples/review_batches_demo.py`, entirely fictional declared history and multiple batches without detection or fitting.
- [x] REG-13-E — Coordinator: `examples/run_review_batch.py`, `tests/test_run_review_batch.py`, four bounded JSON inputs and one explicit batch per monitored run.
- [x] REG-13-F — Documentation agent: `docs/REVUE-PROPOSITIONS-DIFFEREES.md`, English mirror, chapter119 in both tutorials and `docs/images/revue-propositions-differees.svg`.
- [x] REG-13-G — Coordinator: publish tested sources, run batches, inspect atlases, retain notes, FR/EN outcome, SemVer, PR and GitHub.

EX-13-1: seal four JSON inputs: frozen REG-11 search, REG-12 result, REG-12 observations and copy contract; each≤8 MiB, total≤32 MiB.
The new manifest retains the exact REG-12 manifest text to check its hash binding without a fifth external file.
Check previous sources, models, parameters, identities, copies and observations actually bound to REG-12 cards.
Incomplete review history or missing provenance blocks partitioning; never convert generated cards into inspected cards.
EX-13-2: retain historical streak/identifier priority, then descending frame support, increasing residual and lexical identifier.
Exclude only proposals with REG-12 observations bound to the registry and retained sheet hashes.
Seal the entire remaining partition before pixels, in disjoint batches of at most12; no image-dependent selection.
Retain complete registry and proposal links; exact shared detections do not imply physical identity.
EX-13-3: preserve the REG-12 gallery engine; each batch supplies only its declared display subset.
Load eight copies once per batch using the historical loader; before/after hashes,32 MiB per copy,256 MiB combined per loading.
Show all eight epochs per card, even without retained positions, with fixed crop, shared contrast and artificial700ms GIF cadence.
Generate atlases of at most four cards showing all eight unmarked native and marked aligned views at reduced resolution.
Atlases are derived display views; detailed sheets remain available and no position or measurement is recomputed.
EX-13-4: inspect every atlas and record observations per proposal with viewed filename and hash.
Open a detailed sheet where useful; retain ambiguity without an absence claim, automatic rejection or identification.
Explicitly name viewed resolution; atlas review is not full native-resolution inspection or independent validation.
Retain interrupted/refused batches; no automatic retry. Check quota between batches and retain a resume point where needed.
T-13-1 checks EX-13-1/2 with fictional history, bound hashes, pre-pixel refusals and exhaustive partition independent of proposal order.
T-13-2 checks EX-13-3 with eight decodes per batch, no detector/fit, cap12, all epochs and atlases linked to sheets.
T-13-3 checks EX-13-4 with retained progress, separate generation/inspection states and actually executed fictional commands.
Unchanged guard per batch: duration≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; successive batches, no parallel calculation.
Publish tested sources before real reads; real details/media remain private in `local/`, public tests/illustrations are fictional.
No change to engines, models, thresholds, caps or old results; no catalogue, new window, shift-and-stack or COM-01.
Google Drive guide reread; linked requirements/tests and accessible illustrated FR/EN tutorial, without invented general compliance or beginner trials.
Planned version `0.17.0-alpha.54` / `0.17.0a54`; no new `gar` command, tag or release.

## REG-13: outcome and next gate

**All previously deferred proposals now have an observation linked to their atlas.**
The sealed partition was processed in successive batches of at most twelve cards, without new detection or fitting.
All eight epochs remain in each card; inspected atlases are reduced-resolution views.
No distinct natural mover is established at this resolution. Ambiguities remain retained, without automatic rejection.
This internal Codex review is neither human inspection, full native-resolution inspection nor independent validation.
Copies, models, JSON inputs, sources, parameters, thresholds and caps remain intact.
574 targeted and historical tests pass; one expected warning concerns a deliberately truncated fictional FITS.
An initial launch was refused before pixels: the embedded prior manifest had normalized line endings.
Exact text was restored without changing partition or parameters; the refusal trace remains retained.
Real observations and media stay private. No USB, catalogue, new window, shift-and-stack or COM-01.
See the [illustrated REG-13 guide](docs/en/REVUE-PROPOSITIONS-DIFFEREES.md) and tutorial chapter 119.

**REG-14 delivered above:** prerequisite check blocked, without recovery trial or missed-comet claim.

## REG-12 — bounded visual proposal review, 1 January 2027

Mandate: review frozen REG-11 proposals on eight local copies, without a detector, fit, USB or external catalogue.
Objective: provide visual evidence and limits to distinguish possible passages, misleading associations and artifacts.
Deliverables: complete registry, shared-detection records, descriptive first-frame neighbours, fixed selection and private cards.
Acceptance: every proposal retains a status; each selected card is examined or has a reasoned refusal.
No confirmed object, new signal or automatic rejection is required. Coordinator review is internal, not independent validation.

- [x] REG-12-A — Publish this plan and verify the remote commit before coding.
- [x] REG-12-B — Coordinator: `src/gar/proposal_review.py`, JSON registry, deterministic selection and display-only sheets/GIFs without new measurements.
- [x] REG-12-C — Coordinator: `tests/test_proposal_review.py`, synthetic motion, fixed source, sharing, missing poses and integrity.
- [x] REG-12-D — Coordinator: `examples/proposal_review_demo.py`, entirely synthetic demonstration with supplied positions, without detection or fitting.
- [x] REG-12-E — Coordinator: `examples/run_proposal_review.py`, `tests/test_run_proposal_review.py`, four sealed JSON inputs, eight explicit copies and integrity checks.
- [x] REG-12-F — Documentation agent: `docs/REVUE-VISUELLE-PROPOSITIONS.md`, English mirror, chapter 118 in both tutorials and `docs/images/revue-visuelle-propositions.svg`.
- [x] REG-12-G — Coordinator: publish tested sources, generate a guarded real gallery, inspect cards, FR/EN outcome, SemVer, PR and GitHub.

EX-12-1: seal the REG-11 result, frozen search, REG-11 manifest and linked REG-09 contract; each≤8 MiB, total≤32 MiB.
Check hashes, selection, order, eight identities, models and historical parameters; do not replace previous results.
Preserve previous sources and parameters; open only eight explicit read-only copies, 32 MiB each and 256 MiB combined.
Load these eight images once each using the historical loader; hash before/after and retain private evidence.
EX-12-2: retain all proposals, positions and unconfirmed status; no fit or new temporal association.
Describe shared detections using exact profile/frame/index identity, without merging proposals or inferring physical objects.
For multi-frame proposals, describe the nearest same-profile detection in the first frame, in common native pixels.
This descriptive neighbour adds no gate and proves neither a fixed star, identity nor false positive.
EX-12-3: before reading pixels, fix at most 12 cards, preserving the historical media cap.
Prioritize streaks by identifier; fill remaining slots by descending frame support, increasing residual and lexical identifier.
Keep other proposals as visually deferred; ranking is neither probability nor scientific admission.
Each card represents all eight frames, even without detection; distinguish retained detections, absent positions and context.
Show unmarked native pixels, a marked copy and a registered view; interpolation and contrast serve display only.
Use historical sampling functions and shared bounds; fix contrast from the first usable crop.
GIF playback has an artificial cadence, never a physical speed. An isolated trail stays unidentified.
EX-12-4: inspect at most twelve cards and record observations, viewed media, unknowns and cautious conclusions in `local/`.
Keep source proposals intact. No visual observation changes thresholds or becomes an identification.
Public tests and illustrations are fictional; real images, coordinates, times, reports and detailed conclusions remain private.
T-12-1 checks EX-12-1 with hash links, pre-pixel refusals, no detector/fit and source preservation.
T-12-2 checks EX-12-2/3 with synthetic oracles, order-independent selection, exact sharing, eight panels and GIFs including missing detections.
T-12-3 checks EX-12-3/4 through actual synthetic-media rendering, integrity, display checks and registry/visual-review distinction.
Unchanged guard: duration≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; no automatic retry.
Publish tested sources before real reads; no new detector, fit, profile, threshold, cap, catalogue, shift-and-stack or COM-01.
Google Drive guide reread; linked requirements/tests and accessible FR/EN writing, with no invented beginner trial or general compliance.
Planned version `0.17.0-alpha.53` / `0.17.0a53`; no new `gar` command, tag or release.

## REG-12: outcome and next gate

**The registry is retained and the selected sample has been visually inspected.**
The eight copies were decoded once each, without detection, new temporal association or fitting.
Each selected card shows eight epochs, including context without retained positions, as a static sheet and GIF.
A linear trace is visible in one frame; its origin remains unidentified.
Sampled point associations remain ambiguous near compact or neighbouring sources; no distinct natural mover is established.
Other proposals remain marked as visually deferred, without a conclusion about their contents.
The coordinator inspected PNG sheets; GIFs were checked for eight frames and artificial playback cadence.
This internal assistant review is neither human review nor independent scientific validation.
Private observations are separate from the frozen registry; no source result is rejected or replaced.
547 targeted and historical tests pass. Copies, JSON inputs, models, engines, parameters, thresholds and caps remain intact.
No USB, catalogue, new detection, fit, identification, shift-and-stack or COM-01.
Real media and detailed conclusions stay private; the [illustrated REG-12 guide](docs/en/REVUE-VISUELLE-PROPOSITIONS.md) and chapter 118 use a fictional exercise.

**REG-13 delivered above:** deferred proposals reviewed at atlas level; no identification established.

## REG-11 — bounded passage search, 1 January 2027

Mandate: use eight local copies and frozen REG-10 models; no USB, external catalogue or new window.
Objective: check common coverage, then search for proposals with historical point, diffuse and streak profiles.
Deliverables: geometric coverage, catalogues, unconfirmed proposals, explicit refusals and private progress.
Acceptance: every frame and profile has a retained outcome or refusal; no required candidate or success.
Owner: coordinator for science, review and publication; documentation agent for the five assigned supports.

- [x] REG-11-A — Publish this plan and verify its remote commit before coding.
- [x] REG-11-B — Coordinator: `src/gar/passage_search.py`, common coverage and search with frozen models, without new registration.
- [x] REG-11-C — Coordinator: `tests/test_passage_search.py`, known geometry, synthetic mover, no fit, refusals and historical parameters.
- [x] REG-11-D — Coordinator: `examples/passage_search_demo.py`, eight synthetic frames and known answers kept outside prediction.
- [x] REG-11-E — Coordinator: `examples/run_passage_search.py`, `tests/test_run_passage_search.py`, sealed inputs, historical loader and before/after checks.
- [x] REG-11-F — Documentation agent: `docs/RECHERCHE-PASSAGES-BORNEE.md`, English mirror, chapter 117 in both tutorials and `docs/images/recherche-passages-bornee.svg`.
- [x] REG-11-G — Coordinator: publish tested sources, run one guarded real trial, document outcomes and limits, SemVer, PR and GitHub.

EX-11-1: seal the REG-10 result, its frozen replay, its manifest and the linked REG-09 contract; each≤8 MiB, total≤32 MiB.
Check their SHA-256 links, eight ordered identities, first reference and seven historical admissions.
Frozen models are explicit inputs, never answers used to tune new profiles. No new stellar detection or registration fit.
Check the thirteen REG-10 sources and additional search sources, without changing engines, thresholds or caps.
Open only the eight already selected local paths; retain32 MiB per copy and256 MiB combined limits.
Hash copies before/after; use the historical loader, eight decodes and no writes to copies.
EX-11-2: use historical2×2 averaging; retain nonfinite/saturated-block masks and native centres2*x+0.5.
Reuse inverse-field intersection and native16-pixel margin from the historical pipeline, without a new coverage-fraction gate.
Empty overlap blocks multi-frame profiles; streak keeps its individual native-frame domain and refusals.
EX-11-3: call `detect_features` and `associate_tracks` with point and diffuse profiles, unchanged `PROFILES` parameters.
Keep five times noise,500 detections maximum,100000 hypotheses, three frames minimum and half-window seeding span.
Keep speeds0.0001–0.15 reduced pixel/declared second,1.5 reduced-pixel displacement and all other historical gates.
Call `detect_streaks` once per frame with unchanged `STREAK_PARAMETERS`; an isolated trail does not identify a satellite.
No prior stationary-star removal, post-result profile change, pixel interpolation or shift-and-stack activation.
Keep native centres, common coordinates, reduced/native units, declared times and counters; a mapped position is not a new measurement.
A cap or refusal means incomplete coverage; never translate it into absence of movers.
EX-11-4: keep all private proposals, including cross-profile duplicates, without counting them as distinct physical objects.
No catalogue matching, UTC/absolute-astrometry qualification, discovery claim or COM-01.
T-11-1 checks EX-11-1 using linked synthetic inputs, hashes, pre-pixel refusals and prohibited registration fits.
T-11-2 checks EX-11-2 with known transforms, edges and disjoint fields, without changing arrays or models.
T-11-3 checks EX-11-3/4 through recovery of a known synthetic mover, historical controls, cap refusals and retained negative outcomes.
Unchanged guard: duration≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; no automatic retry.
Publish tested sources before the real run; real details, manifests and reports stay in ignored `local/`.
Google Drive guide reread; apply requirement/test traceability and accessible FR/EN writing without claiming general compliance.
Planned version `0.17.0-alpha.52` / `0.17.0a52`; no new `gar` command, tag or release.

## REG-11: outcome and next gate

**All three historical searches complete on the eight verified local copies.**
The point, diffuse and streak profiles retain their outcomes, domains and limitations.
Proposals reproduce those already recorded for this window; no new distinct signal is established.
They are proposals to review, not distinct physical objects, identifications or discoveries.
Eight decodes are retained; no new stellar detection, registration fit, profile, threshold or cap was used.
Copies, frozen models and JSON inputs remain intact; real evidence and details stay private.
489 targeted and historical tests pass, including historical-pipeline compatibility on synthetic images.
Coordinates, residuals and old records were also compared from frozen JSON, without reopening FITS.
One launch was refused before the program and FITS because the guard received a relative output path.
The absolute launch path was corrected; scientific computation ran once, without parameter changes.
No USB, analysis network, catalogue, resampling, shift-and-stack or COM-01; UTC and absolute astrometry remain unqualified.
See the [illustrated REG-11 guide](docs/en/RECHERCHE-PASSAGES-BORNEE.md) and tutorial chapter 117.

**REG-12 authorized and delivered above:** registry retained and visual sample inspected; observations and unconfirmed proposals stay private.
The plan fixes the sample before images. The delivery covers neither every proposal nor external identification.

## REG-10 — bounded historical registration replay, 1 January 2027

Mandate: run one registration replay on eight REG-09 copies, no USB, new window or moving-object search. Google Drive guide reread.
Objective: measure stellar centres and check seven registrations to the first frame using unchanged historical functions.
Deliverables: input checks, detection catalogues, seven outcomes or refusals, comparison with saved models and resource evidence.
Acceptance: eight frames accounted for, every trial and refusal retained, traced comparison; no required success or post-result tuning.
Owner: coordinator; documentation agent for the five assigned supports.

- [x] REG-10-A — Publish this plan and verify its remote commit before code.
- [x] REG-10-B — Coordinator: `src/gar/registration_replay.py`, historical detection/registration, explicit refusals and comparison after freezing results.
- [x] REG-10-C — Coordinator: `tests/test_registration_replay.py`, real fictional geometry, reference, thresholds, exceptions and cache independence.
- [x] REG-10-D — Coordinator: `examples/registration_replay_demo.py`, eight synthetic stellar FITS, separate known shifts and native demonstration.
- [x] REG-10-E — Coordinator: `examples/run_registration_replay.py`, `tests/test_run_registration_replay.py`, four sealed JSON inputs, explicit copies and private outputs with progress.
- [x] REG-10-F — Documentation agent: `docs/REJEU-RECALAGE-HISTORIQUE.md`, EN mirror, chapter116 in both tutorials and `docs/images/rejeu-recalage-historique.svg`.
- [x] REG-10-G — Coordinator: tested sources published before guarded real trial, FR/EN outcome, SemVer, review, PR and GitHub synchronization.

EX-10-1: check REG-09 contract, preparation report, preparation manifest and historical report for the single selected window.
Retain hashes, eight SHA-256:HDU0 identities, paths, order, metadata and first reference; no substitution.
REG-09 contract remains `sealed_not_executed` in history: REG-10 mandate authorizes this new replay without modifying the old file.
Read at most8 MiB per JSON and32 MiB combined; regular local copies without links,32 MiB each and256 MiB combined.
Check copy hashes before/after and expected header cards before the first pixel decoding.
EX-10-2: use unchanged historical `_load_images` and its load preflight; decode each copy once.
This loader opens each header once for checks, then each FITS once for pixels; no FITS write.
Check common native dimensions and historical load budget before allocating any pixel arrays.
EX-10-3: call `gar.registration.detect` once per frame, preserving parameters and brightness order.
Retain native centres and statistics for every detection. A detection refusal blocks fitting; never retry with another profile.
If all eight detections succeed, call `gar.archive_processing.fit_registration` once for each of the seven other frames.
The first frame remains an identity reference, never a successful control. No saved model supplies the new calculation.
Seven independent trials are predeclared: keep per-frame exceptions without trying a second profile or reference.
Any resource error interrupts the mission; not-yet-executed states stay visible in progress.
Retain six gates20/10,0.75/1.5 pixels,six cells,four quadrants,3-pixel radius,80 centres and1000 hypotheses.
Never call `process_window`, moving-object detectors, external catalogues, pixel interpolation or COM-01.
EX-10-4: freeze all seven new outcomes before comparing with the saved report from this same window.
Report exact equality, maximum numerical differences and verdict changes without choosing a better result or replacing history.
Six-gate success concerns relative stellar registration; it qualifies neither UTC, absolute astrometry nor a natural object.
T-10-1 checks EX-10-1/2 through pre-pixel refusals, hashes, budgets and decode counts on fictional FITS.
T-10-2 checks EX-10-3/4 through known fictional transforms, controls excluded from historical fitting, refusals, cache independence and call counts.
Keep real progress/reports in ignored `local/`; public tests/diagram entirely fictional, documentation and comments FR/EN.
Retain guard: runtime≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; explicit stop without automatic retry.
Planned version `0.17.0-alpha.51` / `0.17.0a51`, no new public `gar` command, tag or release.

## REG-10: outcome and next gate

**Real replay completed: all seven relative registrations meet the six historical criteria.**
Eight fixed local copies were decoded once each; historical detection ran eight times and registration seven times.
The first frame remains an identity reference, not a control. All saved models are reproduced exactly after results were frozen.
Copies, JSON inputs, previous contract, parameters, thresholds and caps remain intact.
388 targeted and historical tests pass; resource monitoring completed without USB or analysis network access.
No moving-object search, pixel interpolation, external catalogue or COM-01 was run.
This result qualifies relative stellar registration in this window, not UTC, absolute astrometry or a natural object.
See the [illustrated REG-10 guide](docs/en/REJEU-RECALAGE-HISTORIQUE.md) and tutorial chapter 116.

**REG-11 authorized and delivered above:** three searches completed; proposals reproduce previously recorded signals.
The published plan fixes input models, historical profiles, masks and gates; refusals and unconfirmed proposals are retained.
The delivery covers no broad survey or external identification.

## REG-09 — verify copies and seal the replay, 1 January 2027

Mandate: local copies only, no USB, FITS writes or analysis network. Google Drive guide reread.
Objective: locate eight REG-08 copies by hash, verify their headers and prepare a reproducible registration contract.
Deliverables: identity resolution, before/after hashes, metadata comparison and sealed contract or reasoned stop.
Acceptance: eight conforming copies and checked private contract, or retained blocking reasons; no registration required.
Owner: coordinator; documentation agent for the five assigned supports below.

- [x] REG-09-A — Publish the plan and verify its remote commit before code.
- [x] REG-09-B — Coordinator: `src/gar/replay_contract.py`, identity resolution, metadata compatibility and separate contract without fitting.
- [x] REG-09-C — Coordinator: `tests/test_replay_contract.py`, fictional manifests, conflicts, references, metadata, declared times and refusals.
- [x] REG-09-D — Coordinator: `examples/replay_contract_demo.py`, eight fully fictional FITS files, header checks without pixel decoding.
- [x] REG-09-E — Coordinator: `examples/prepare_local_replay.py`, `tests/test_prepare_local_replay.py`, sealed manifest, restricted paths and bounded real verification.
- [x] REG-09-F — Documentation agent: `docs/CONTRAT-REJEU-LOCAL.md`, EN mirror, chapter115 in both tutorials and `docs/images/contrat-rejeu-local.svg`.
- [x] REG-09-G — Coordinator: sources published before real verification, guard, private evidence, SemVer, review, PR and GitHub synchronization.

EX-09-1: retain REG-08 selection, order, window and reference; no substitution after results.
Sealed JSON inputs: REG-08 result and manifest, selected checkpoint/window report, two explicitly known local worksets.
Read only these JSON files, each≤8 MiB and total≤32 MiB; no archive rescan or large survey load.
Link each SHA-256:HDU identity to workset entries whose three hashes agree; primary HDU0 only for this contract.
External source paths remain labels; never resolve, inspect or open them.
Retain local aliases of the same hash; choose by sealed workset order, then lexical local path.
The eight selected copy paths are explicit in the manifest before verification; no runtime FITS-path discovery.
EX-09-2: require regular files without links under `local/`, at most32 MiB each and256 MiB combined.
Hash before and after; open each FITS once, read-only, for its header, never `.data`.
Check primary2D HDU, standard BITPIX, positive dimensions and physically untruncated data without reading pixel values.
Compare structural fields, instrument, target, filter, Bayer, exposure, mode and declared times with cached cards.
Retain historical session configuration: identical dimensions, OBJECT, INSTRUME, FILTER, BAYERPAT, EXPTIME, EQMODE and TIMESYS.
Also compare GAIN, BSCALE/BZERO and declared date as explicit compatibility checks, without changing engines.
EX-09-3: eight DATE-OBS values must parse, strictly increase, share a declared date and have gaps≤1800 seconds.
A readable time or declared TIMESYS does not qualify UTC; retain that limit in the contract and all outcomes.
A missing required field, changed hash, inconsistent order or incompatibility blocks the contract; never change selection.
EX-09-4: seal a future single-window replay, first-frame reference, at most eight images, historical detection and registration.
Copy exact parameters, criteria and source hashes:80 triangle centres,2-pixel tolerance,1000 hypotheses,3-pixel radius.
Retain six gates20/10,0.75/1.5 pixels,six cells,four quadrants and all other historical parameters without replacing results.
The contract runs no detector, fit, pixel transform, moving-object search, external identification or COM-01.
Actual replay requires a separate next step; a ready contract is neither validated registration nor discovery.
T-09-1 checks EX-09-1 through hashes, aliases, order and foreign-path refusal before inspection.
T-09-2 checks EX-09-2/3 on synthetic FITS: intact hashes, changed metadata, truncation, ordering and forbidden `.data` access.
T-09-3 checks EX-09-4 through frozen parameters/sources, consistent contract, no fitting and retained historical outcomes.
Retain guard: runtime≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB. Real reports and details private under `local/`.
Planned version `0.17.0-alpha.50` / `0.17.0a50`, no new public `gar` command, tag or release.

## REG-09: outcome and next gate

**Eight selected local copies conform; the replay contract is sealed and unexecuted.**
Hashes before/after agree, each header was opened once read-only, and metadata match their cache.
Configuration and declared-time ordering satisfy the preparatory contract; readable times do not qualify UTC.
No pixels decoded, detector, fit or moving-object search run. Historical matrices and outcomes stay intact.
307 targeted and historical tests pass. The guarded real verification completed without USB or analysis network access.
Real paths, headers, frame identifiers and contract remain private; only fictional illustrations are published.
See the [illustrated REG-09 guide](docs/en/CONTRAT-REJEU-LOCAL.md) and tutorial chapter 115.

**REG-10 authorized and delivered above:** bounded registration replay completed; seven relative models meet historical criteria.
Use the sealed contract, unchanged historical detector/registration and first-frame reference; retain every refusal.
Admit no moving-object search, broad survey or COM-01 through this documentation alone.

## REG-08 — identify documented local windows, 1 January 2027

Mandate: already local JSON only; no FITS, USB or analysis network. Google Drive guide reread.
Objective: inventory available evidence and prepare a separate trial on a better documented window, without new image computation.
Deliverables: per-window and per-frame evidence, retained refusals and unknowns, deterministic preparatory selection or reason for no selection.
Acceptance: every selected input has its reason, evidence and limits; no new model or candidate is required.
Owner: coordinator; documentation agent for the five assigned supports.

- [x] REG-08-A — Publish this plan and verify its remote commit before code.
- [x] REG-08-B — Coordinator: `src/gar/window_readiness.py`, inventory separating measured positions, counts and historical metrics bound to their window.
- [x] REG-08-C — Coordinator: `tests/test_window_readiness.py`, fictional rich, poor, concentrated, incomplete, identity-reference and exploratory-model cases.
- [x] REG-08-D — Coordinator: `examples/window_readiness_demo.py`, checkable fictional example without fitting or images.
- [x] REG-08-E — Coordinator: `examples/run_window_readiness.py`, `tests/test_window_readiness_runner.py`, sealed manifest, bounded reads and provenance.
- [x] REG-08-F — Documentation agent: `docs/FENETRES-LOCALES-PREPAREES.md`, EN mirror, chapter 114 in both tutorials and `docs/images/fenetres-locales-preparees.svg`.
- [x] REG-08-G — Coordinator: guarded real JSON calculation after source publication, generic public outcome, SemVer, review, PR and synchronization.

EX-08-1: read existing small checkpoints for local archives v1/v2 and only their explicitly listed window reports.
Seal paths and hashes before analysis; no recursive discovery, large survey read or FITS-path following.
Limit to 512 reports, 8 MiB per report and 64 MiB combined; process one report at a time.
Retain each missing or oversized report as unread with its reason; never raise limits.
For selection, also require saved disjoint training and control indices.
REG-02 hashes concern the primary HDU; link them only to frame identities ending in `:0`.
Keep v1/v2 contexts, sessions, references and profiles separate; deduplicate an identical selection without merging metrics.
Eight distinct frames are required for preparatory selection; every other window retains its state and reason.
EX-08-2: reread six saved-model criteria, with native units and exact frame/reference/window binding.
Retain 20 training pairs, 10 controls, median≤0.75 pixel, p95≤1.5 pixels, six cells and four quadrants.
An identity reference is not a successful control; counts alone never turn an exploratory model into a strict one.
Saved metrics revalidate neither matrices, stars, clock nor absolute astrometry.
EX-08-3: reread the measured REG-02 catalogue and its manifest; link frames by hash, never assumed proximity.
With retained positions, count the first 80 centres and their distribution without selecting new pairs or an operational reference.
Without positions, keep distribution unknown; previous models retain only the scope of their saved metrics.
Never add counts across profiles or frames to reach 30.
EX-08-4: propose one deterministic window whose seven nonidentity models satisfy six recorded gates and strict flags.
Choose lexically by context then window identifier, without moving-object scores, new residuals or tuning.
This selection prepares a future contract: copy availability and metadata still require rechecking; no fitting is authorized here.
If no window has sufficient evidence, retain that absence and describe missing evidence without fabricating a selection.
REG-07 refusals remain refused; no higher cap, changed threshold, new detector, fit, COM-01 or broad search.
Retain guard: runtime≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB. Inputs unchanged, real reports private.
T-08-1 checks EX-08-1/3 through identities, hashes, refusals and reads without following observation paths.
T-08-2 checks EX-08-2/4 through six-gate boundaries, missing/nonfinite values, flags, context and deterministic selection.
Keep local evidence in `local/`; public tests and diagram fully fictional, comments and documentation FR/EN.
Planned version `0.17.0-alpha.49` / `0.17.0a49`, no new public `gar` command, tag or release.

## REG-08: outcome and next gate

**A local eight-frame window is selected for preparation from its saved evidence.**
Its seven nonidentity models satisfy the six recorded gates, strict flags, reference binding and disjoint partitions.
This is an evidence inventory: no matrix, stellar identity, clock or new registration has been validated.
Selection follows lexical context/window order, without mobile scores or mixing model contexts and catalogue profiles.
Retain every refusal and one oversized report as unread. Completeness is relative to the two sealed checkpoints, not the archive.
250 targeted and historical tests pass. Read inputs and historical sources stay intact; no FITS, USB, fit or COM-01.
See the [illustrated REG-08 guide](docs/en/FENETRES-LOCALES-PREPAREES.md) and tutorial chapter 114.

**REG-09 authorized and delivered above:** copies and headers checked, replay contract sealed without execution.
Check exact copies, hashes, HDUs and acquisition compatibility; then seal a separate bounded replay contract before image processing.
Do not reuse a cached model from another window or infer qualified UTC from declared dates.

## REG-07 — exact capacity before the cap, 1 January 2027

Mandate: local JSON reports and catalogues only, no FITS, USB or analysis network. Google Drive guide reread.
Objective: determine whether the compatible graph before the cap permits more distinct correspondences than retained votes.
Deliverables: bounded graph, exact cardinality certificate, before/after comparison and explicit decision on this path.
Acceptance: historical votes and counters reproduced, witnesses and covers checked, positive or negative outcome retained.
Owner: coordinator; documentation agent on the five assigned supports below.

- [x] REG-07-A — Publish this plan and verify its remote commit before code.
- [x] REG-07-B — Coordinator: `src/gar/precap_capacity.py`, diagnostic union of compatible correspondences and before/after certificates.
- [x] REG-07-C — Coordinator: `tests/test_precap_capacity.py`, independent oracle, inclusion, collisions, orientation, filters, cap and refusals.
- [x] REG-07-D — Coordinator: `examples/precap_capacity_demo.py`, fictional geometry, proofs and verifiable comparison.
- [x] REG-07-E — Coordinator: `examples/run_precap_capacity.py` and `tests/test_precap_capacity_runner.py`, six sealed JSON inputs, provenance, new outputs and guard.
- [x] REG-07-F — Documentation agent: `docs/CAPACITE-AVANT-PLAFOND.md`, EN mirror, chapter 113 in both tutorials and `docs/images/capacite-avant-plafond.svg`.
- [x] REG-07-G — Coordinator: private outcomes, public summary without real details, SemVer, Markdown, review, PR and GitHub synchronization.

EX-07-1: retain the first 80 centres, `triangles` filters, length difference≤2 pixels and matching orientation.
For each compatible triangle pair, add its three centre edges to a Boolean matrix of at most 80 × 80.
This union is diagnostic: it creates no new operational vote or admitted pairing and raises no cap.
Replay the historical 1000-candidate heap in parallel; require identical votes, candidate counts and cap states from REG-04.
Compare each before/after incidence with REG-05 traces and each after-cap capacity with the REG-06 positive certificate.
Compute maximum injective cardinality using unchanged `matching_certificate`; check witness edges, distinct vertices and equal-size cover.
Check after graph included in before, after capacity≤before capacity≤REG-05 marginal bound.
EX-07-2: retain the reference and order of eight catalogues; comparisons without saved matrices remain unexamined.
Before capacity<30 closes this path for that comparison and those centres; capacity≥30 permits no fit.
Spatial coverage, physical identity and residuals remain unqualified. No proof witness becomes an admitted observation.
Select no new recipe, training pair, control, model or moving object. COM-01 remains unexecuted.
First test fictional cases by independent enumeration of small graphs and triangle pairs, including vertex collisions.
The 20/10,0.75/1.5-pixel,six-cell,four-quadrant,3-pixel-radius,80-centre and 1000-candidate limits remain unchanged.
EX-07-3: read six explicitly sealed JSON inputs, each≤4 MiB, and check hashes and provenance chains before/after.
Inputs: REG-02 catalogues, REG-04 report, REG-05 trace and manifest, REG-06 result and manifest, all already local.
Publish tested sources before real calculation. Keep real graphs, indices, per-frame counts and paths in ignored `local/`.
Retain guard: runtime≤600 s, memory<4 GiB, free RAM>1 GiB, free disk>3 GiB; stop explicitly on mismatch or limit.
No new FITS, external catalogue, pixel resampling, fit or USB access; copies and previous results stay intact.
Planned version `0.17.0-alpha.48` / `0.17.0a48`, no tag/release; FR/EN documentation and fully fictional diagram.
T-07-1 checks EX-07-1 with an oracle and replay; T-07-2 checks EX-07-2 with certificates and retained absences.
T-07-3 checks EX-07-3 with pre-calculation refusals, hashes, guard and privacy review. Keep local evidence.
Internal review, software tests and graph proofs do not constitute independent scientific validation.

## REG-07: outcome and next gate

**Exact capacities certified; the examined refused comparisons remain below 30 before the cap.**
The cap loses some possibilities, but a different allocation cannot supply 20+10 distinct pairs with these same centres and rules.
The marginal bound sometimes overestimates capacity: centres share a partner.
Close this allocation path for the examined refusals. Do not extend this conclusion to every Seestar image or archive.
The graph associated with the previous conditional model meets the count condition; no new fit or model is admitted.
193 targeted and historical tests pass. Votes, incidences, sources and six JSON inputs remain intact.
No FITS, USB or analysis network was used. COM-01 remains unexecuted; no new candidate is announced.
See the [illustrated REG-07 guide](docs/en/CAPACITE-AVANT-PLAFOND.md) and tutorial chapter 113.

**REG-08 authorized and delivered above:** local evidence inventoried; a preparatory window is proposed, without new registration.
Identify windows with enough measured centres and spatial coverage, then prepare a separate registration contract.
Retain thresholds and refusals; authorize no broad analysis or fit through this documentation alone.


<a id="ast-s50"></a>

## Planned asteroid search trials with the Seestar S50

Synthetic trials can proceed during REG-07. Freeze the protocol before evaluating the held-out set. Real trials depend on registration and existing permissions. [Requirements and acceptance criteria](docs/en/DOSSIER-LANCEMENT.md#asteroid-requirements).

- [ ] AST-01 — Record the REG-07 outcome and check real-window eligibility.
- [ ] AST-02 — Test velocity coverage between grid points.
- [ ] AST-03 — Measure slow-source signal loss for both stellar references.
- [ ] AST-04 — Verify peak grouping, independent measurements and timing limits.
- [ ] AST-05 — Report recovery curves and false alerts for all four configurations.
- [ ] AST-06 — Check blind natural recovery, then report T1 coverage if the criteria are met.

<a id="com-s50"></a>

## Planned comet search trials with the Seestar S50

Synthetic trials can proceed during REG-07 and reuse AST-02 to AST-05. The real control uses only the eight selected local frames under the existing permissions. [Requirements and acceptance criteria](docs/en/DOSSIER-LANCEMENT.md#comet-requirements).

- [ ] COM-S50-01 - Freeze synthetic controls, injected values and the held-out set.
- [ ] COM-S50-02 - Compare point-source and diffuse recovery on identical stacks at comparable false-alert rates.
- [ ] COM-S50-03 - Measure coma flux retention by radius, stellar reference and channel.
- [ ] COM-S50-04 - Check the shape diagnostic against point-source and diffuse controls with matched motion blur.
- [ ] COM-S50-05 - Run the blind COM-01 control only after registration passes. Record unavailable searches and ambiguous results.

<a id="sat-s50"></a>

## Planned artificial satellite search trials with the Seestar S50

[Requirements and verification criteria](docs/en/DOSSIER-LANCEMENT.md#satellite-requirements). Start with single-frame trails. Use stacking on windows where registration and coverage permit it.

- [ ] SAT-S50-01 — Compare the three detectors blind on synthetic controls at comparable false-alert rates per frame.
- [ ] SAT-S50-02 — Check orientations and visible endpoints on native pixels, including vertical and clipped trails.
- [ ] SAT-S50-03 — Replay the four historical trails, compare distinct satellites and measure chance associations at control times.
- [ ] SAT-S50-04 — Measure grid coverage, flux loss and stacking gain on eligible sequences.
- [ ] SAT-S50-05 — Evaluate the frozen method on a held-out session with independent review. Record coverage, missed trails, false alerts and ambiguities.

## REG-06 — ambiguity, bounds and conditional trial, 1 January 2027

Mandate: retained local JSON only, no FITS, USB or analysis network; historical caps and thresholds unchanged. Drive guide reread.
Objective: establish correspondence capacity and uniqueness, then attempt a strictly separate ambiguity trial only if its conditions hold.
Deliverables: cardinality and uniqueness certificates, retained ambiguity, conditional trial or stop, comparison with historical results.
Acceptance: checked certificates and fully traced trial without post-result changes; success is not required to complete the task.
Owner: coordinator; documentation agent on five assigned supports below.

- [x] REG-06-A — Publish the plan and verify its remote commit before code.
- [x] REG-06-B — Coordinator: `src/gar/vote_feasibility.py`, feasibility graphs, uniqueness proofs and a separate training-only selection profile.
- [x] REG-06-C — Coordinator: `tests/test_vote_feasibility.py`, exhaustive small-graph oracle, certificates, ambiguity, controls excluded from selection and refusals.
- [x] REG-06-D — Coordinator: `examples/vote_feasibility_demo.py`, fictional matrix and known positions, results saved before truth comparison.
- [x] REG-06-E — Coordinator: `examples/run_vote_feasibility.py`, four sealed JSON inputs, sources published before real calculation, guard and private outcomes.
- [x] REG-06-F — Documentation agent: `docs/AMBIGUITES-ET-FAISABILITE.md`, EN mirror, chapter112 in both tutorials and `docs/images/ambiguite-faisabilite.svg`; coordinator for version and publication.

Phase A: reproduce strict REG-04 pairs from votes; change no vote, reference or threshold.
Study two graphs: all positive votes, then edges simultaneously attaining row and column maxima, with ties retained for diagnosis.
Compute maximum injective cardinality, a witness and an equal-size vertex cover; verify that every edge is covered.
Remove each witness edge to determine whether it is essential in every maximum matching; retain an alternative witness otherwise.
Graph uniqueness is not stellar identity. Proof witnesses replace no pair admitted by the strict rule.
Retain the REG-05 before-cap marginal bound: it guarantees neither pairs, spatial coverage nor a model.

Phase B, separate profile: only if the maxima graph permits at least30 pairs, more than the strict rule, and at least10 essential edges.
Reserve ten essential edges using the REG-03 spatial rule before any fit; require six cells and four quadrants.
Enumerate maximum injective matchings, at most1000 assignments; if enumeration is incomplete, stop without selection.
Controls must be identical across hypotheses. They produce no selection or tuning score.
For each assignment, fit only training pairs and require at least20 associations within the native3-pixel radius.
Select only a unique minimum training residual sum of squares, without discarding any point.
Treat floating scores as equal with rtol=atol=1e-12, an accounting tolerance, never a new astronomical admission threshold.
After freezing selection, evaluate controls once with unchanged `fit_controlled`; never try a different choice after refusal.
Retain20 training pairs,10 controls, median≤0.75 pixel, p95≤1.5 pixels, six cells, four quadrants and radius3.
Candidates remain the same measured centres and maxima edges; no predicted position manufactures a pair.
Preserve the80-centre limit, REG-04's1000-triangle cap and all its results; no new triangle voting.
Controls participate in prior geometric assignment, not fitting or hypothesis choice; no independent or unbiased identity validation.
First test controlled fictional matrices and positions: true/false solution, perturbed controls with no effect on selection, score ties and truncation refusals.
Inputs: REG-02 `local/reg02-control/real-v2/catalogues/report.json`, REG-04 `local/reg04-control/real/comparison/report.json`, REG-05 `local/reg05-control/real/trace/trace.json` and `local/reg05-control/sealed-inputs.json` for provenance.
Before/after hashes,4MiB limit per JSON, new private outputs without links; runtime≤600s, memory<4GiB, free RAM>1GiB, free disk>3GiB under guard.
No pixel resampling, new detector, track search, external catalogue or COM-01 processing; previously seen data, exploratory outcome.
Version `0.17.0-alpha.47` / `0.17.0a47`, no tag/release; FR/EN guide, review, PR and local synchronization.

## REG-06: outcome and next gate

**Certificates delivered; profile conditions permit no additional real fit.**
Exact injective capacity of retained positive graphs already equals the saved strict-pair count.
For examined refused comparisons, capacity remains below 20+10; resolving ties differently alone is insufficient.
The real conditional trial does not trigger; historical models, refusals and votes remain intact.
Graphs and witnesses are numerical proofs, not verified stellar identities. COM-01 remains unexecuted.

**REG-07 authorized and delivered above:** exact injective capacity before the cap; examined refusals remain insufficient.
REG-05 supplies only a before-cap marginal bound; it does not guarantee a matching of that size.
Change no threshold, cap or reference for this diagnosis. Propose another trial only after this proof and a separate contract.
If capacity stays insufficient, close this path and prepare suitable data rather than force pairs.

## REG-05 — trace support before and after the cap, 1 January 2027

Mandate: retained local JSON only, no FITS, USB or analysis network. Google Drive guide reread.
Objective: distinguish missing compatibility from support lost at the cap, without new pairing or models.
Deliverables: per-source and per-reference centre traces, exactly reproduced REG-04 votes, algorithmic-cause summary and limits.
Acceptance: checked fictional trace, then exactly reproduced votes, candidate counts and REG-04 selection; otherwise an explicit stop on mismatch.
Owner: coordinator; documentation agent on five assigned supports.

- [x] REG-05-A — Publish the plan and verify the remote commit before code.
- [x] REG-05-B — Coordinator: `src/gar/triangle_budget_trace.py`, support counters without new pairing decisions or fitting.
- [x] REG-05-C — Coordinator: `tests/test_triangle_budget_trace.py`, filters, compatibility, orientation, cap losses and no new fit.
- [x] REG-05-D — Coordinator: `examples/triangle_budget_trace_demo.py`, new fictional geometry and reproducible traces.
- [x] REG-05-E — Coordinator: `examples/run_triangle_budget_trace.py`, three sealed JSON inputs, sources published before real calculation, guard and private reports.
- [x] REG-05-F — Documentation agent: `docs/TRACER-BUDGET-TRIANGLES.md`, EN mirror, chapter111 in both tutorials and `docs/images/tracer-budget-triangles.svg`; coordinator for version and publication.

Preserve exactly the first80 centres, historical `triangles` filters, three-length difference≤2 pixels and matching orientation.
Preserve the same difference/index ordering and1000 retained triangle correspondences in total; bound memory with the same streaming selection.
Count per centre: possible raw triangles, filtered triangles, length-compatible neighbours, same-orientation neighbours and retained support.
Before-cap support counts every compatible correspondence with matching orientation; after-cap support equals saved vote sums.
Assign descriptive causes: outside centre cap, no raw triangle, all triangles filtered, incompatible lengths, incompatible orientation, all support lost at cap or support retained.
Also retain partial losses and saved vote classes. Categories describe calculation, not a star’s presence or identity.
Recompute the retained matrix and require exact equality with REG-04, plus compatible_edges_seen,triangles_used,cap_hit; accept no approximate replay.
Do not trace a new comparison where REG-04 saved no matrix; reference identity and count refusals remain distinct from zero votes.
Keep REG-04 reference, pairs, partitions, models, scores, cap and thresholds. No new candidate choice or refitting.
Never use transform matrices to manufacture positions or missing correspondences.
Inputs limited to `local/reg02-control/real-v2/catalogues/report.json`, `local/reg04-control/real/comparison/report.json` and `local/reg04-control/sealed-inputs.json` for provenance.
Seal hashes before reading, verify provenance links and hashes afterward; limit4MiB per JSON, new outputs under `local/` and no links.
First test new fictional geometry and controlled counters, including complete loss at cap1000 without changing that cap.
Publish sources before real calculation; runtime≤600s, memory<4GiB, free RAM>1GiB, free disk>3GiB under external guard.
Previously seen real data remains exploratory. No pixel, new centre, pairing, fit, trajectory or COM-01 processing.
Physical identities and causes remain unknown; real details and traces private, public illustrations fictional.
Version `0.17.0-alpha.46` / `0.17.0a46`, no tag/release; FR/EN guide, review, PR and local synchronization.

## REG-05: outcome and next gate

**Exact trace delivered, without a new model.**
The cap removes all support for some centres; others have no compatible same-orientation candidate before the cap.
These categories describe calculation without identifying centres or establishing a physical cause.
For several comparisons, centres supported before the cap cannot even reach the necessary 20+10 bound.
Reallocating only the budget therefore cannot resolve every refusal under current rules.
Nonzero support proves no correct pair. Previous models and results remain unchanged; COM-01 unexecuted.

**REG-06 authorized and delivered above:** examine remaining ambiguity and pairing feasibility from saved votes.
Establish bounds and uniqueness constraints before a new trial; never force pairs to reach a count.
Preserve cap, thresholds, reference and historical data. Any separate method requires its contract and a reserved control before real outcomes.
If evidence remains insufficient, retain refusal rather than declare registration qualified.

## REG-04 — missing votes and compatible triangles, 1 January 2027

Mandate: local REG-02 and REG-03 JSON only, no FITS, USB or analysis network. Google Drive guide reread.
Objective: explain missing pairs, then compare a separate voting rule without forcing identities.
Deliverables: saved-vote audit, variant fixed before calculation, complete per-frame comparison, conditional model or documented refusal.
Acceptance: exactly reproduce REG-03 vote decisions, check the reserved fictional control, then retain all real outcomes.
Improvement is not required to complete the trial; regressions and unknowns are retained.
Owner: coordinator; documentation agent on the assigned supports below.

- [x] REG-04-A — Publish the plan and verify the remote commit before code.
- [x] REG-04-B — Coordinator: `src/gar/catalogue_pairing_all.py`, saved-maxima audit and separate compatible-triangle profile.
- [x] REG-04-C — Coordinator: `tests/test_catalogue_pairing_all.py`, ambiguities, orientation, deterministic cap, new fictional control and refusals.
- [x] REG-04-D — Coordinator: `examples/catalogue_pairing_all_demo.py`, predictions before comparison with known fictional identities.
- [x] REG-04-E — Coordinator: `examples/run_catalogue_pairing_all.py`, two sealed JSON inputs, sources published before real calculation, resource guard and new private outcomes.
- [x] REG-04-F — Documentation agent: `docs/VOTES-TRIANGLES-COMPATIBLES.md`, EN mirror, chapter110 in both tutorials and `docs/images/votes-triangles-compatibles.svg`; coordinator for version and publication.

Audit: reproduce unique mutual maxima from saved matrices without refitting past models.
Classify each considered centre: no vote, tied row maximum, tied column maximum, nonreciprocity or retained pair.
Separate a missing matrix from zero votes; distinguish reference identity, insufficient counts and centres beyond the80-centre cap.
Variant: historical `triangles`, all neighbours whose Euclidean three-side-length difference≤2 pixels and orientation agrees.
Retain at most1000 triangle correspondences in total, ordered by difference then source/reference indices; do not increase this cap.
Bound memory with a streaming selection of the best1000 candidates rather than a full Cartesian list.
Keep the first80 centres, the same unique mutual maxima and tie refusal. No other filter or threshold changes.
Keep the REG-03 reference and the same measured centres. Never choose a reference by success.
Use the same ten-control spatial rule before a single fit, without residual-based selection.
Retain20 training pairs,10 controls, median≤0.75 pixel, p95≤1.5 pixels, six cells, four quadrants and radius3 pixels.
Groups may differ because proposed pairs differ; separately preserve every REG-03 partition and matrix.
Control positions participate in geometric assignment, not fitting; independent identity or unbiased assessment is not established.
First test a new irregular fictional geometry with distractors and truth withheld from the matcher.
Compare real catalogues only after passing tests; these previously seen images are not reserved validation.
Inputs: `local/reg02-control/real-v2/catalogues/report.json` and `local/reg03-control/real/pairing/report.json`, hashed before/after, limit4MiB per JSON.
Seal inputs and sources before calculation. No new centre, pixel, track or COM-01 processing; real details and matrices stay private.
Guard: runtime≤600s, memory<4GiB, free RAM>1GiB, free disk>3GiB; new outputs under `local/`, no links.
Version `0.17.0-alpha.45` / `0.17.0a45`, no tag/release; FR/EN guide, review, PR publication and local synchronization.

## REG-04: outcome and next gate

**Audit delivered; variant yields no pair or model gain on the fixed trial.**
REG-03 decisions are reproduced exactly. The conditional model, refusals and partitions remain unchanged.
Lack of retained votes dominates misses; it proves neither absence of a star nor a unique cause.
The candidate budget is reached in the tested comparisons; votes can change without changing retained pairs.
No method was tuned after results. COM-01 remains unexecuted, without FITS or USB.

**REG-05 authorized and delivered above:** trace centre support before and after the candidate cap, without a new model.
Distinguish incompatible geometry, triangle filtering and support lost during candidate selection.
Preserve thresholds, cap and REG-03/04 results. Any different budget allocation requires its contract before a trial.
Never fill a missing pair with a model-predicted position.

## REG-03 — reference and measured pairs, 1 January 2027

Mandate: local REG-02 catalogues only, no FITS, USB or external catalogue; historical thresholds unchanged. Drive guide reread.
Objective: establish explicit geometric correspondences, then test a model separating fitting and controls.
Deliverables: reference chosen without searching for best results, tentative-pair and ambiguity lists, controlled model or explained stop.
Acceptance: reproducible outcome with six retained gates and explicit limits; a geometric pair remains conditional.
Owner: coordinator; documentation agent on five assigned supports.

- [x] REG-03-A — Publish this plan and verify its remote commit before code.
- [x] REG-03-B — Coordinator: `src/gar/catalogue_pairing.py`, triangle-invariant pairing and a new fixed ten-control partition.
- [x] REG-03-C — Coordinator: `tests/test_catalogue_pairing.py`, reserved fictional recovery, distractors, ambiguities, disjoint groups and refusals.
- [x] REG-03-D — Coordinator: `examples/catalogue_pairing_demo.py`, reproducible fictional example and known pairs for comparison after calculation.
- [x] REG-03-E — Coordinator: `examples/run_catalogue_pairing.py`, bounded JSON reading of eight sealed REG-02 catalogues; private real outcomes under guard.
- [x] REG-03-F — Documentation agent: `docs/APPARIER-CATALOGUES.md`, EN mirror, chapter109 in both tutorials and `docs/images/apparier-catalogues.svg`; coordinator for version and publication.

Before calculation: choose the reference with most measured centres among catalogues supporting ten distributed controls and twenty training stars.
Break ties by epoch order without comparing pairing success. No fallback reference after failure.
New separate rule: reserve exactly ten pairs by3×3-cell/quadrant traversal after geometric assignment, before fitting.
Do not replace the REG-02 quarter partition. Never remove controls after examining residuals.
Assign pairs using triangle votes: historical `triangles`, side-distance≤2 pixels, same orientation, maximum1000 compatible triangles.
Use at most the first80 centres in recorded flux order. Sort by distance then indices without tuning on real images.
For each source/reference centre, retain only a mutual unique maximum vote; tied maxima remain ambiguous and excluded.
Votes use measured positions, never model-manufactured positions. No fit or residual selects pairs or controls.
Only training pairs produce a rigid transform through `fit_controlled`; then check controls without variants or retries.
Retain20 training pairs,10 controls, median≤0.75 pixel, p95≤1.5 pixels, six cells, four quadrants and association radius3 pixels.
Correspondences are geometric and conditional; control positions participate in assignment, not in fitting.
Claim neither independent stellar truth, absolute validation nor an assessment free of selection bias.
Separate reference identity from controlled models. Missing metrics remain unknown.
Read only `local/reg02-control/real-v2/catalogues/report.json`, hashed before/after; seal its catalogues before pairing.
Memory<4GiB, free RAM>1GiB, free disk>3GiB and runtime≤600s; external guard, new private outputs and no links.
No new detector, threshold change, archive traversal, pixel resampling, track or COM-01 processing.
Test first on a new irregular fictional case, with true identities hidden from the matcher; compare after saving predictions.
Real catalogues are previously seen: exploratory results, never reserved validation. Publish sources before real calculation.
Version `0.17.0-alpha.44` / `0.17.0a44`, no tag/release; FR/EN guide, review, PR and local synchronization.

## REG-03: outcome and next gate

**Pairing delivered; one conditional model satisfies six gates, overall coverage still insufficient.**
Geometric identities and groups are recorded before fitting; no control tunes the model.
Control positions participated in pair assignment; identity independence is not demonstrated.
Other comparisons remain refused. No new FITS, pixel resampling or COM-01 processing.

**REG-04 authorized and delivered above:** examine missing and ambiguous correspondences from retained catalogues and votes.
Prepare a separate trial only if actually measured positions can supply enough pairs under unchanged thresholds.
Fix any new rule before the trial and check it on a new reserved fictional control; never force pairs.
Preserve reference choice and REG-03 results. Geometric compatibility confirms no physical identity.

## REG-02 — separate local stellar selection, 1 January 2027

Mandate: local copies only, no USB; historical thresholds and engines unchanged. Google Drive guide reread.
Objective: measure more eligible stars under a varying sky background, using a separate method fixed before real pixels.
Deliverables: measured-centre catalogues, historical comparison, predefined spatial partition, fictional tests and illustrated FR/EN tutorial.
Acceptance: reproducible positions and an explicit count/coverage gate, or documented refusal. Eligibility proves no real pair identity.
Owner: coordinator; documentation agent for the five assigned supports below.

- [x] REG-02-A — Publish this plan and verify the remote commit before code.
- [x] REG-02-B — Coordinator: `src/gar/local_star_selection.py`, separate local-background and noise-normalization profile; no historical change.
- [x] REG-02-C — Coordinator: `tests/test_local_star_selection.py`, known fictional stars, gradient, masks, saturation, low counts and reproducibility.
- [x] REG-02-D — Coordinator: `examples/local_star_selection_demo.py`, reproducible fictional workshop; test before real images.
- [x] REG-02-E — Coordinator: `examples/run_local_star_selection.py` ; private manifest of only eight S36 paths, before/after hashes, budgets, private catalogues and per-frame outcomes.
- [x] REG-02-F — Documentation agent: `docs/SELECTION-ETOILES-LOCALES.md`, EN mirror, chapter108 in both tutorials and `docs/images/selection-etoiles-locales.svg`; coordinator for version and publication.

Fixed contract:2×2 block mean, nonfinite or≥65000 pixels masked, DAO FWHM2, separation4 reduced cells, threshold5.
The historical profile remains a comparison without tuning. The new profile subtracts Background2D and divides by its local noise.
Tiles64×64 reduced cells,3×3 median filter, sigma clipping3, five iterations, median estimator, exclusion above10% masked pixels per tile.
Nonfinite background or nonpositive noise remains masked; no repair based on results.
Retain native margin10, isolation8 and the same default DAO shape filters; native centres are2×centre+0.5.
Factor5 does not guarantee identical sensitivity: the noise statistic changes. A detected centre is not an identified star.
Partition: sort by normalized flux, then reserve one quarter, at least one centre, through a deterministic3×3-cell and four-quadrant traversal.
Controls are chosen before any model, independently per image; distinct local IDs, no invented shared identity.
Necessary gate: at least20 training stars,10 controls, six control cells and four quadrants. Preserve all six historical criteria for future registration.
No matching, real fit, external catalogue, lower threshold, real injection, track, comet recovery or UTC/astrometric qualification.
Reuse only the eight paths and SHA from `local/s2d36-control/real-comet-plan.json`; seal a manifest before pixels, with no target field sent to the detector.
At most one native plane in memory; total time≤600s, process memory<4GiB, free RAM>1GiB, free disk>3GiB,512MiB output provision.
Reject links, paths outside `local/`, existing outputs or inconsistent hashes. No archive or external-media traversal.
Publish sources before the real trial. New details, pixel positions and real media remain private; public illustrations are fictional.
Target version `0.17.0-alpha.43` / `0.17.0a43`, no tag/release. Review and publish through PR, then synchronize copies.

## REG-02: outcome and next gate

**Local catalogues delivered; matching and registration unqualified.**
The local profile increases retained counts on the fixed trial, with intact inputs and satisfied resource guards.
The reference fails the necessary gate; keep COM-01 blocked.
Measured centres are not confirmed shared stellar identities.

**REG-03 authorized and delivered above:** define a matching and reference contract using the saved catalogues.
First assess reference capacity and disjoint training/control groups while retaining the 20+10 minima.
Do not change the REG-02 partition after its result. Any different rule needs a separate contract and reserved validation.
Results on previously seen images remain exploratory. No natural-recovery success is established here.

## REG-01 — controlled registration contract, 1 January 2027

Date corrected: the initial plan heading mistakenly stated 30 December; its commit remains unchanged.
Authorized mandate: local copies only, no USB; historical engines and thresholds unchanged.
Google Drive project guide reread: objective, deliverable, acceptance, steps, assignment and limits.
Objective: prevent registration without sufficient controls from being presented as usable.
Deliverables: separate module, fictional tests, reproducible example, private JSON assessment of seven S36 models and illustrated FR/EN tutorial.
Acceptance: controlled model under the six existing criteria, or explicit stop before fitting when a necessary condition fails.
Passing a necessary condition never qualifies a model by itself.

- [x] REG-01-A — Coordinator: publish this plan and verify its remote commit before code.
- [x] REG-01-B — Coordinator: `src/gar/controlled_registration.py`, independently supplied pairs; unique source and reference identifiers, disjoint groups.
- [x] REG-01-C — Coordinator: `tests/test_controlled_registration.py`, fictional recovery, perturbed controls, counts, geometry, invalid input and leakage tests.
- [x] REG-01-D — Coordinator: `examples/controlled_registration_demo.py`, deterministic fictional example; new reports only in a fresh directory.
- [x] REG-01-E — Coordinator: assess counts from retained S36 model-index JSON, without FITS, new catalogue or new detection.
- [x] REG-01-F — Dedicated documentation agent: FR/EN `docs/RECALAGE-CONTROLE.md`, chapter 107 and fictional diagram; coordinator for version, README, CHANGELOG and publication.

Contract fixed before code: rigid rotation/translation fitted only to training pairs declared before calculation.
Controls select neither model, variant nor parameters. No control is discarded after results.
Retain `CRITERIA`: 20 training matches, 10 controls, median ≤0.75 pixel, p95 ≤1.5 pixels, six cells and four quadrants.
Preserve all detectors, brightness thresholds, masks, engines and historical data.
The new module is neither a detector, automatic matcher nor `gar` command; supplied pairs remain an assumption to verify.
Before fitting, require unique finite pairs inside both images, non-collinear geometry and spatially distributed controls.
Pairs derived from the evaluated model do not constitute independent truth.
Real reading is limited to `local/s2d36-control/comet-real/trial.json`, hashed before and after; no new FITS reading is needed.
Detection-index count bounds possible matches: fewer than 30 stars excludes any 20+10 partition.
The report separates a necessary bound, measured model and qualification; reference identity and missing metrics stay distinct.
Never reconstruct positions from the model to manufacture controls. COM-01 and the archive survey do not run.
Target version `0.17.0-alpha.42` / `0.17.0a42`; no tag or release. Review, publication through PR and local synchronization.

## REG-01: outcome and resumption condition

**Status: component delivered; real control blocked before fitting.**
Count assessment from S36 JSON excludes every partition satisfying the two unchanged minima.
The new component cannot create missing stars. COM-01 remains closed.
A successful fictional transformation qualifies no real image.

**REG-02 authorized and delivered above:** prepare an independent stellar selection with actually measured stars before a new registration contract.
Check whether enough spatially distributed pairs can be obtained while preserving historical engines and thresholds.
A model must not manufacture expected positions for its own controls.
If the images cannot supply this evidence, retain their unavailable status for this specific contract.

## 1. Read this roadmap

A **frame** is an image taken during an exposure.
**Registration** places stars from different frames at the same positions.
A **control star** is a star reserved to check this placement, without building the model.

- A checked box means that the stated deliverable exists within its documented scope.
- An open box retains a partial, blocked or pending task.
- Evidence levels distinguish implemented code, fictional trials, real trials and scientific qualification.
- A completed trial can retain a refusal. A candidate proves no discovery.

Reviewing the 69 previously open boxes gives **30 completed tasks, 8 superseded tasks and 31 still open**.
The 428 existing checks are retained without claiming to have repeated their trials.
These tasks have different sizes: their count measures no overall completion percentage.

| To find… | Open… |
|---|---|
| The reason for each reviewed status | [Register of 69 decisions](docs/roadmap/TASK-REVIEW.en.md) |
| Past plans and dated outcomes | [Complete history](ROADMAP-HISTORY.en.md) |
| An illustrated explanation with support | [Read the roadmap](docs/en/REVISION-ROADMAP.md) |
| Operations for each delivery | [Historical tutorial, chapter 106](docs/en/TUTORIEL.md#106-read-the-roadmap-and-choose-the-next-step) |
| Writing rules | [Accessible documentation](docs/en/REDACTION-ACCESSIBLE.md) |

The next milestones follow the Google Drive project guide: objective, deliverable, acceptance criterion, steps, owner and dependencies.
The private guide is consulted as a reference; it is neither redistributed nor modified.

## 2. Delivered work and remaining demonstrations

- [x] Local inventory, file provenance and original-file protections: documented components and trials.
- [x] Separate profiles for points, diffuse sources and streaks: code and fictional controls available.
- [x] Local gallery and processing resume: components available, without demonstrated coverage of the whole archive.
- [x] Targeted study of series 3 and 4: three plausible satellite matches, without confirmed identification.
- [x] FR/EN CLI manual from DITA: PDF2/FOP, HTML5, man and GNU Info produced; remaining PDF check described below.
- [x] S36: accounting diagnosis closed and bounded real trial delivered with its partial outcome.
- [ ] Qualify the registration needed for T1 point and diffuse searches.
- [ ] Demonstrate automatic recovery of the real comet.
- [ ] Process a complete session with an explicit status for each frame.
- [ ] Measure coverage and limits of an extended survey.
- [ ] Qualify timing, astrometry, photometry and exports for their scientific uses.

**Current blocker.** In real trial S36, registration controls prevent point and diffuse searches.
Their status is “unavailable”: this does not mean the images contain no moving object.
Natural comet recovery remains unproven; no new confirmed candidate is announced.
The old uncertainty diagnosis will not be reopened as the default next step.

Evidence and limits: [S36 outcome](docs/en/CLORE-DIAGNOSTIC-ESSAYER-COMETE.md), [match journal](JOURNAL-CANDIDATS.en.md), [review register](docs/roadmap/TASK-REVIEW.en.md).

## 3. Proposed next scientific milestones

**Status: REG-01 through REG-17 delivered with their limits; other milestones remain proposed, not executed.** REG-01 has its mandate above; other calculations require their own plan.
Each mission will start with a detailed plan, committed and published before code, with parameters and criteria fixed before the trial.
No new command is announced here: exact commands will be defined in those contracts.
Work will use local copies; no USB access is planned.

### REG-01 — Check registration in a sparse star field

- **Objective:** check frame placement despite the small number of usable stars.
- **Deliverable:** separate contract, transformations, independent controls, measured errors and refusal reasons.
- **Acceptance criterion:** enough reserved controls under a rule fixed before the trial, or a documented stop.
- **Steps:** examine retained evidence; define controls; check a fictional case; perform only the authorized trial.
- **Owner:** coordinator; agent assignments to be fixed in the next plan.
- **Status:** function and fictional trial delivered; real counts insufficient, COM-01 blocked.
- **Dependencies:** S36 closed. Historical criteria remain intact; a missing control cannot become success.

### COM-01 — Recover the comet without guiding the search

- **Objective:** show that an automatic search recovers a natural object actually present.
- **Deliverable:** proposals saved before comparison, visual record and recovery or failure report.
- **Acceptance criterion:** compare with planned independent references, with explicit ambiguities and limits.
- **Steps:** check registration; freeze the profile; search; retain proposals; then compare with the comet.
- **Owner:** scientific coordinator and separate internal review, if assigned.
- **Dependencies:** REG-01 accepted. An object visible in a GIF is not enough to qualify its recovery.

### SESSION-01 — Process the complete selected session

- **Objective:** move from a limited group to all eligible frames in a session.
- **Deliverable:** per-frame and per-profile register, saved progress, gallery and coverage report.
- **Acceptance criterion:** each frame has a status and reason; resume retains verifiable results.
- **Steps:** seal the manifest; check resources; process windows; check duplicates; summarize limits.
- **Owner:** coordinator; engine, pipeline and gallery under a new assignment plan.
- **Dependencies:** REG-01 and COM-01 with their acceptance gates satisfied.

### SURVEY-01 — Extend the survey to representative batches

- **Objective:** examine the archive progressively while measuring what the search covers or misses.
- **Deliverable:** batches defined before processing, global register, sensitivity limits and suspicious-passage records.
- **Acceptance criterion:** measured coverage, explained exclusions and checked resume before any generalization.
- **Steps:** select batches; fix budgets; process; check recoveries; measure misses and false positives.
- **Owner:** coordinator, with separate assignments published before code.
- **Dependencies:** SESSION-01. Combining images along a motion remains a separate trial to evaluate.

### ID-01 — Examine possible identities

- **Objective:** compare retained passages with known objects according to measurement quality.
- **Deliverable:** per-candidate record, reference provenance and explained status: plausible, unidentified or confirmed according to evidence.
- **Acceptance criterion:** reproducible comparison with suitable uncertainties, timing and geometry; retain alternatives.
- **Steps:** check times and positions; select references; compare motions; examine competing explanations.
- **Owner:** coordinator; each request remains limited to applicable authorizations.
- **Dependencies:** candidates from previous trials. Review can start before the whole archive is finished.

### PHOTO-01 — Build the photometry and variable-star branch

- **Objective:** measure brightness changes with comparison and control stars.
- **Deliverable:** separate protocol, light curve, uncertainties and trials on suitable references.
- **Acceptance criterion:** measured fidelity on controls and a known object, under documented conditions and units.
- **Steps:** qualify images and time; select controls; measure; check; distinguish variation from an artifact.
- **Owner:** coordinator; design and review to be assigned in a dedicated mission.
- **Dependencies:** instrument, timing and placement qualification; no imposed dependency on ID-01.

### EXPORT-01 — Prepare applicable scientific formats

- **Objective:** produce reusable observations with provenance and quality suitable for the recipient.
- **Deliverable:** MPC ADES, AAVSO WebObs or ALCDEF exports according to observation type, with checked examples.
- **Acceptance criterion:** format validation and relevant scientific checks; no implicit automatic submission.
- **Steps:** check requirements; define fields; generate an example; validate; document limits.
- **Owner:** coordinator and export-contract review.
- **Dependencies:** qualified astrometry and timing for ADES; PHOTO-01 and applicable domain for WebObs or ALCDEF.

![Proposed diagram: registration, comet, session, survey and identification; photometry in a separate branch.](docs/images/roadmap-prochaines-etapes.svg)

The diagram represents a plan without a new result. Each arrow gives a condition to check, except reviews that can progress together.
Photometric exports depend on their own qualification; they do not wait for a satellite identity.

## 4. Remaining documentation and technical work

Science retains priority. FR/EN documentation accompanies each delivery; general revisions remain separately planned.

- [ ] **MAN4-07:** observe an internal PDF link click and record the reader used.
- [ ] **BI-01 to BI-06 and BI-G1:** continue the complete bilingual inventory and review without confusing published mirrors with a global audit.
- [ ] **RC-BI-02 to RC-BI-04:** continue useful FR/EN comments and check behavior preservation.
- [ ] **FOLLOWUP-01 to FOLLOWUP-04:** examine destinations, errors and bounds in the old fictional examples.
- [ ] **Governance and distribution:** inventory gaps against the guide before proposing corrections, without inventing an existing channel or file.

Tasks TR-01 to TR-14 remain detailed in the [register](docs/roadmap/TASK-REVIEW.en.md) and history.
Old blocked contracts remain visible; they must not force endless repetition of a closed diagnosis.
Writing uses WCAG 2.2 AA and 3.1.5 AAA as targets, plain language, Simple French and Quebec school references.
English draws on ASD-STE100; the manual retains DITA 1.3, Diátaxis and the ISO 26514 tracking described in the rules.
No global conformity, formal ISO verification or successful beginner trial is claimed.

## 5. R37 documentation delivery

- [x] R37-01 — Consult available Google Drive guides and project scope without modifying them.
- [x] R37-02 — Inventory open boxes and their evidence with separate assignments.
- [x] R37-03 — Reconcile the 69 tasks; distinguish completion, replacement, blockers and remaining work.
- [x] R37-04 — Archive plans and preserve their text, headings, order and links with traced corrections.
- [x] R37-05 — Provide the FR/EN register, guide, chapter 106 and diagram described in text.
- [x] R37-06 — Check links, old anchors, parity and version; publish after review.

The [R37 plan published before the changes](ROADMAP-HISTORY.en.md#r37--revise-the-roadmap-using-the-project-guide) retains the detailed mandate.
Check evidence remains local. Documentation publication is not a new astronomical result.

## 6. Find links to past plans

Historical anchors remain accessible below. Each entry leads to the retained passage in the archive.

- <a id="r37--revise-the-roadmap-using-the-project-guide"></a>[R37 — revise the roadmap using the project guide](ROADMAP-HISTORY.en.md#r37--revise-the-roadmap-using-the-project-guide)
- <a id="t1-s2d-36--close-the-two-refusals-then-test-the-local-comet"></a>[T1-S2D-36 — close the two refusals then test the local comet](ROADMAP-HISTORY.en.md#t1-s2d-36--close-the-two-refusals-then-test-the-local-comet)
- <a id="a-arithmetic-closure-without-a-new-fit"></a>[A. Arithmetic closure without a new fit](ROADMAP-HISTORY.en.md#a-arithmetic-closure-without-a-new-fit)
- <a id="b-bounded-automatic-exploratory-trial-on-eight-preselected-copies"></a>[B. Bounded automatic exploratory trial on eight preselected copies](ROADMAP-HISTORY.en.md#b-bounded-automatic-exploratory-trial-on-eight-preselected-copies)
- <a id="assignments-and-completion"></a>[Assignments and completion](ROADMAP-HISTORY.en.md#assignments-and-completion)
- <a id="t1-s2d-35--read-one-historical-document-at-a-time"></a>[T1-S2D-35 — read one historical document at a time](ROADMAP-HISTORY.en.md#t1-s2d-35--read-one-historical-document-at-a-time)
- <a id="t1-s2d-34--distinguish-measurement-key-and-recipe-identifier"></a>[T1-S2D-34 — distinguish measurement key and recipe identifier](ROADMAP-HISTORY.en.md#t1-s2d-34--distinguish-measurement-key-and-recipe-identifier)
- <a id="t1-s2d-33--compatibility-with-both-native-histories"></a>[T1-S2D-33 — compatibility with both native histories](ROADMAP-HISTORY.en.md#t1-s2d-33--compatibility-with-both-native-histories)
- <a id="t1-s2d-32--recover-original-reports-and-historical-rules"></a>[T1-S2D-32 — recover original reports and historical rules](ROADMAP-HISTORY.en.md#t1-s2d-32--recover-original-reports-and-historical-rules)
- <a id="t1-s2d-31--audit-evidence-for-uncertainty-conditions"></a>[T1-S2D-31 — audit evidence for uncertainty conditions](ROADMAP-HISTORY.en.md#t1-s2d-31--audit-evidence-for-uncertainty-conditions)
- <a id="t1-s2d-30--follow-retained-directions-and-parameters"></a>[T1-S2D-30 — follow retained directions and parameters](ROADMAP-HISTORY.en.md#t1-s2d-30--follow-retained-directions-and-parameters)
- <a id="t1-s2d-29--native-numerical-indicator-compatibility"></a>[T1-S2D-29 — native numerical-indicator compatibility](ROADMAP-HISTORY.en.md#t1-s2d-29--native-numerical-indicator-compatibility)
- <a id="t1-s2d-28--examine-retained-cost-asymmetry"></a>[T1-S2D-28 — examine retained cost asymmetry](ROADMAP-HISTORY.en.md#t1-s2d-28--examine-retained-cost-asymmetry)
- <a id="t1-s2d-27--bounded-trial-on-one-seestar-copy"></a>[T1-S2D-27 — bounded trial on one Seestar copy](ROADMAP-HISTORY.en.md#t1-s2d-27--bounded-trial-on-one-seestar-copy)
- <a id="t1-s2d-26--add-a-distinct-function-for-smaller-displacements"></a>[T1-S2D-26 — add a distinct function for smaller displacements](ROADMAP-HISTORY.en.md#t1-s2d-26--add-a-distinct-function-for-smaller-displacements)
- <a id="t1-s2d-25--prepare-the-executor-using-a-fictional-image"></a>[T1-S2D-25 — prepare the executor using a fictional image](ROADMAP-HISTORY.en.md#t1-s2d-25--prepare-the-executor-using-a-fictional-image)
- <a id="t1-s2d-24--prepare-a-smaller-displacement-trial"></a>[T1-S2D-24 — prepare a smaller-displacement trial](ROADMAP-HISTORY.en.md#t1-s2d-24--prepare-a-smaller-displacement-trial)
- <a id="t1-s2d-23--describe-displacement-scales-from-reports"></a>[T1-S2D-23 — describe displacement scales from reports](ROADMAP-HISTORY.en.md#t1-s2d-23--describe-displacement-scales-from-reports)
- <a id="t1-s2d-22--compare-refusals-with-a-historically-accepted-control"></a>[T1-S2D-22 — compare refusals with a historically accepted control](ROADMAP-HISTORY.en.md#t1-s2d-22--compare-refusals-with-a-historically-accepted-control)
- <a id="t1-s2d-21--h2-trial-limited-to-the-two-historical-real-primaries"></a>[T1-S2D-21 — H2 trial limited to the two historical real primaries](ROADMAP-HISTORY.en.md#t1-s2d-21--h2-trial-limited-to-the-two-historical-real-primaries)
- <a id="t1-s2d-20--map-the-fictional-centre-with-the-separate-rho-profile"></a>[T1-S2D-20 — map the fictional centre with the separate rho profile](ROADMAP-HISTORY.en.md#t1-s2d-20--map-the-fictional-centre-with-the-separate-rho-profile)
- <a id="t1-s2d-19--change-only-the-rho-step-in-a-separate-trial"></a>[T1-S2D-19 — change only the rho step in a separate trial](ROADMAP-HISTORY.en.md#t1-s2d-19--change-only-the-rho-step-in-a-separate-trial)
- <a id="t1-s2d-18--audit-derivatives-at-twenty-fixed-points-without-trf"></a>[T1-S2D-18 — audit derivatives at twenty fixed points without TRF](ROADMAP-HISTORY.en.md#t1-s2d-18--audit-derivatives-at-twenty-fixed-points-without-trf)
- <a id="t1-s2d-17--trace-twenty-solver-stops-without-changing-the-calculation"></a>[T1-S2D-17 — trace twenty solver stops without changing the calculation](ROADMAP-HISTORY.en.md#t1-s2d-17--trace-twenty-solver-stops-without-changing-the-calculation)
- <a id="t1-s2d-16--profile-centre-information-on-four-fictional-bases"></a>[T1-S2D-16 — profile centre information on four fictional bases](ROADMAP-HISTORY.en.md#t1-s2d-16--profile-centre-information-on-four-fictional-bases)
- <a id="t1-s2d-15--check-h1-on-two-preselected-real-primary-cases"></a>[T1-S2D-15 — check H1 on two preselected real primary cases](ROADMAP-HISTORY.en.md#t1-s2d-15--check-h1-on-two-preselected-real-primary-cases)
- <a id="t1-s2d-14--compare-internal-starts-on-an-independent-synthetic-bank"></a>[T1-S2D-14 — compare internal starts on an independent synthetic bank](ROADMAP-HISTORY.en.md#t1-s2d-14--compare-internal-starts-on-an-independent-synthetic-bank)
- <a id="t1-s2d-13--inspect-noise-branches-from-retained-json-reports"></a>[T1-S2D-13 — inspect noise branches from retained JSON reports](ROADMAP-HISTORY.en.md#t1-s2d-13--inspect-noise-branches-from-retained-json-reports)
- <a id="t1-s2d-12--prepare-testable-hypotheses-without-executing-them"></a>[T1-S2D-12 — prepare testable hypotheses without executing them](ROADMAP-HISTORY.en.md#t1-s2d-12--prepare-testable-hypotheses-without-executing-them)
- <a id="t1-s2d-11--explain-recorded-refusals-without-new-measurements"></a>[T1-S2D-11 — explain recorded refusals without new measurements](ROADMAP-HISTORY.en.md#t1-s2d-11--explain-recorded-refusals-without-new-measurements)
- <a id="t1-s2d-10--limited-guided-trial-on-real-local-fits-copies"></a>[T1-S2D-10 — limited guided trial on real local FITS copies](ROADMAP-HISTORY.en.md#t1-s2d-10--limited-guided-trial-on-real-local-fits-copies)
- <a id="t1-s2d-9--complete-guided-pipeline-on-fresh-synthetic-images"></a>[T1-S2D-9 — complete guided pipeline on fresh synthetic images](ROADMAP-HISTORY.en.md#t1-s2d-9--complete-guided-pipeline-on-fresh-synthetic-images)
- <a id="t1-s2d-8--independent-group-registration-and-controls"></a>[T1-S2D-8 — independent group registration and controls](ROADMAP-HISTORY.en.md#t1-s2d-8--independent-group-registration-and-controls)
- <a id="t1-s2d-7--independent-group-centres-and-shapes-on-synthetic-inputs"></a>[T1-S2D-7 — independent group centres and shapes, on synthetic inputs](ROADMAP-HISTORY.en.md#t1-s2d-7--independent-group-centres-and-shapes-on-synthetic-inputs)
- <a id="t1-s2d-6--isolate-model-assumptions-with-synthetic-inputs"></a>[T1-S2D-6 — isolate model assumptions with synthetic inputs](ROADMAP-HISTORY.en.md#t1-s2d-6--isolate-model-assumptions-with-synthetic-inputs)
- <a id="t1-s2d-5--examine-the-declared-geometry-of-parity-groups"></a>[T1-S2D-5 — examine the declared geometry of parity groups](ROADMAP-HISTORY.en.md#t1-s2d-5--examine-the-declared-geometry-of-parity-groups)
- <a id="14-december-resume--complete-ts2d4-08-on-eight-local-copies"></a>[14 December resume — complete TS2D4-08 on eight local copies](ROADMAP-HISTORY.en.md#14-december-resume--complete-ts2d4-08-on-eight-local-copies)
- <a id="t1-s2d-4--try-a-wider-stellar-start-with-a-new-reserved-benchmark"></a>[T1-S2D-4 — try a wider stellar start with a new reserved benchmark](ROADMAP-HISTORY.en.md#t1-s2d-4--try-a-wider-stellar-start-with-a-new-reserved-benchmark)
- <a id="t1-s2d-3--measure-five-guided-references-and-check-registration"></a>[T1-S2D-3 — measure five guided references and check registration](ROADMAP-HISTORY.en.md#t1-s2d-3--measure-five-guided-references-and-check-registration)
- <a id="t1-s2d-2--qualify-pixel-integration-on-synthetic-arrays"></a>[T1-S2D-2 — qualify pixel integration on synthetic arrays](ROADMAP-HISTORY.en.md#t1-s2d-2--qualify-pixel-integration-on-synthetic-arrays)
- <a id="t1-s2d-1--prepare-five-common-references-without-a-new-estimator"></a>[T1-S2D-1 — prepare five common references without a new estimator](ROADMAP-HISTORY.en.md#t1-s2d-1--prepare-five-common-references-without-a-new-estimator)
- <a id="t1-s2c-1--diagnose-reference-points-before-a-new-estimator"></a>[T1-S2C-1 — diagnose reference points before a new estimator](ROADMAP-HISTORY.en.md#t1-s2c-1--diagnose-reference-points-before-a-new-estimator)
- <a id="resume-on-13-december-2026--t1-s2b-guided-profile-on-eight-frames"></a>[Resume on 13 December 2026 — T1-S2B, guided profile on eight frames](ROADMAP-HISTORY.en.md#resume-on-13-december-2026--t1-s2b-guided-profile-on-eight-frames)
- <a id="scientific-priority-dated-3-december-2026--autonomous-mission-to-50-"></a>[Scientific priority dated 3 December 2026 — autonomous mission to 50 %](ROADMAP-HISTORY.en.md#scientific-priority-dated-3-december-2026--autonomous-mission-to-50-)
- <a id="t1-s2a-plan--assess-the-reference-before-guided-measurement"></a>[T1-S2A plan — assess the reference before guided measurement](ROADMAP-HISTORY.en.md#t1-s2a-plan--assess-the-reference-before-guided-measurement)
- <a id="parallel-documentation-plan--dita-13-manual-and-man-reference"></a>[Parallel documentation plan — DITA 1.3 manual and man reference](ROADMAP-HISTORY.en.md#parallel-documentation-plan--dita-13-manual-and-man-reference)
- <a id="current-man4-mandate--four-format-dita-publication-without-latex"></a>[Current MAN4 mandate — four-format DITA publication without LaTeX](ROADMAP-HISTORY.en.md#current-man4-mandate--four-format-dita-publication-without-latex)
- <a id="documentation-extension--shared-rules-for-all-materials"></a>[Documentation extension — shared rules for all materials](ROADMAP-HISTORY.en.md#documentation-extension--shared-rules-for-all-materials)
- <a id="t1-s1-plan--reconciled-complete-session-and-observation-views"></a>[T1-S1 plan — reconciled complete session and observation views](ROADMAP-HISTORY.en.md#t1-s1-plan--reconciled-complete-session-and-observation-views)
- <a id="resuming-work-on-28-november-2026"></a>[Resuming work on 28 November 2026](ROADMAP-HISTORY.en.md#resuming-work-on-28-november-2026)
- <a id="restart-report-and-corrections-to-prepare"></a>[Restart report and corrections to prepare](ROADMAP-HISTORY.en.md#restart-report-and-corrections-to-prepare)
- <a id="detailed-plan-r29-c5--integrate-before-the-pilot"></a>[Detailed plan R29-C5 — integrate before the pilot](ROADMAP-HISTORY.en.md#detailed-plan-r29-c5--integrate-before-the-pilot)
- <a id="detailed-plan-r29-06--prepare-a-bounded-local-pilot"></a>[Detailed plan R29-06 — prepare a bounded local pilot](ROADMAP-HISTORY.en.md#detailed-plan-r29-06--prepare-a-bounded-local-pilot)
- <a id="plan-t1-p--operational-trial-of-the-prepared-local-batch"></a>[Plan T1-P — operational trial of the prepared local batch](ROADMAP-HISTORY.en.md#plan-t1-p--operational-trial-of-the-prepared-local-batch)
- <a id="plan-r29-d2--keep-disabled-profiles-explicitly-not-requested"></a>[Plan R29-D2 — keep disabled profiles explicitly not requested](ROADMAP-HISTORY.en.md#plan-r29-d2--keep-disabled-profiles-explicitly-not-requested)
- <a id="r29-d2-report--disabled-profile-reported-as-not-requested"></a>[R29-D2 report — disabled profile reported as not requested](ROADMAP-HISTORY.en.md#r29-d2-report--disabled-profile-reported-as-not-requested)
- <a id="plan-r29-d1--diagnose-preserved-refusals-without-new-registration"></a>[Plan R29-D1 — diagnose preserved refusals, without new registration](ROADMAP-HISTORY.en.md#plan-r29-d1--diagnose-preserved-refusals-without-new-registration)
- <a id="r29-d1-report--numerical-gates-explained-physical-causes-unresolved"></a>[R29-D1 report — numerical gates explained, physical causes unresolved](ROADMAP-HISTORY.en.md#r29-d1-report--numerical-gates-explained-physical-causes-unresolved)
- <a id="t1-p-report--limited-trial-partial-coverage"></a>[T1-P report — limited trial, partial coverage](ROADMAP-HISTORY.en.md#t1-p-report--limited-trial-partial-coverage)
- <a id="r29-06-report"></a>[R29-06 report](ROADMAP-HISTORY.en.md#r29-06-report)
- <a id="r29-c5-report"></a>[R29-C5 report](ROADMAP-HISTORY.en.md#r29-c5-report)
- <a id="detailed-plan-r29-c1--copy-provenance"></a>[Detailed plan R29-C1 — copy provenance](ROADMAP-HISTORY.en.md#detailed-plan-r29-c1--copy-provenance)
- <a id="r29-c1-report"></a>[R29-C1 report](ROADMAP-HISTORY.en.md#r29-c1-report)
- <a id="detailed-plan-r29-c2--check-before-loading"></a>[Detailed plan R29-C2 — check before loading](ROADMAP-HISTORY.en.md#detailed-plan-r29-c2--check-before-loading)
- <a id="r29-c2-report"></a>[R29-C2 report](ROADMAP-HISTORY.en.md#r29-c2-report)
- <a id="detailed-plan-r29-c3--consistency-of-gallery-inputs"></a>[Detailed plan R29-C3 — consistency of gallery inputs](ROADMAP-HISTORY.en.md#detailed-plan-r29-c3--consistency-of-gallery-inputs)
- <a id="r29-c3-report"></a>[R29-C3 report](ROADMAP-HISTORY.en.md#r29-c3-report)
- <a id="detailed-plan-r29-c4--make-temporal-limits-visible"></a>[Detailed plan R29-C4 — make temporal limits visible](ROADMAP-HISTORY.en.md#detailed-plan-r29-c4--make-temporal-limits-visible)
- <a id="bilingual-project-in-french-and-english"></a>[Bilingual project in French and English](ROADMAP-HISTORY.en.md#bilingual-project-in-french-and-english)
- <a id="bi-02-f-plan--complete-markdown-mirror-paths"></a>[BI-02 F plan — complete Markdown mirror paths](ROADMAP-HISTORY.en.md#bi-02-f-plan--complete-markdown-mirror-paths)
- <a id="bi-02-f-report--final-six-mirror-paths-completed"></a>[BI-02 F report — final six mirror paths completed](ROADMAP-HISTORY.en.md#bi-02-f-report--final-six-mirror-paths-completed)
- <a id="bi-02-e-plan--detection-guides-rights-and-explained-workshops"></a>[BI-02 E plan — detection guides, rights and explained workshops](ROADMAP-HISTORY.en.md#bi-02-e-plan--detection-guides-rights-and-explained-workshops)
- <a id="bi-02-e-report--methods-and-rights-translated-code-preserved"></a>[BI-02 E report — methods and rights translated, code preserved](ROADMAP-HISTORY.en.md#bi-02-e-report--methods-and-rights-translated-code-preserved)
- <a id="bi-02-d-plan--translated-contracts-and-explained-synthetic-examples"></a>[BI-02 D plan — translated contracts and explained synthetic examples](ROADMAP-HISTORY.en.md#bi-02-d-plan--translated-contracts-and-explained-synthetic-examples)
- <a id="bi-02-d-report--preserved-contracts-and-workshops"></a>[BI-02 D report — preserved contracts and workshops](ROADMAP-HISTORY.en.md#bi-02-d-report--preserved-contracts-and-workshops)
- <a id="rc-f6--align-a-historical-documentation-instruction"></a>[RC-F6 — align a historical documentation instruction](ROADMAP-HISTORY.en.md#rc-f6--align-a-historical-documentation-instruction)
- <a id="rc-f5--other-workshop-usage-conditions-to-examine"></a>[RC-F5 — other workshop usage conditions to examine](ROADMAP-HISTORY.en.md#rc-f5--other-workshop-usage-conditions-to-examine)
- <a id="rc-f4--synthetic-workshop-preconditions-to-examine"></a>[RC-F4 — synthetic-workshop preconditions to examine](ROADMAP-HISTORY.en.md#rc-f4--synthetic-workshop-preconditions-to-examine)
- <a id="plan-rc-f3--r29-l2--review-four-calculations-on-public-frames"></a>[Plan RC-F3 / R29-L2 — review four calculations on public frames](ROADMAP-HISTORY.en.md#plan-rc-f3--r29-l2--review-four-calculations-on-public-frames)
- <a id="rc-f3--r29-l2-report--bounded-check-reproduced"></a>[RC-F3 / R29-L2 report — bounded check reproduced](ROADMAP-HISTORY.en.md#rc-f3--r29-l2-report--bounded-check-reproduced)
- <a id="plan-rc-f3--r29-l1--observe-robustness-of-an-isolated-measurement"></a>[Plan RC-F3 / R29-L1 — observe robustness of an isolated measurement](ROADMAP-HISTORY.en.md#plan-rc-f3--r29-l1--observe-robustness-of-an-isolated-measurement)
- <a id="rc-f3--r29-l1-report--preserved-synthetic-diagnostic"></a>[RC-F3 / R29-L1 report — preserved synthetic diagnostic](ROADMAP-HISTORY.en.md#rc-f3--r29-l1-report--preserved-synthetic-diagnostic)
- <a id="plan-bi-02-batch-c--beginner-pathway-satellites-and-eight-code-readings"></a>[Plan BI-02, batch C — beginner pathway, satellites and eight code readings](ROADMAP-HISTORY.en.md#plan-bi-02-batch-c--beginner-pathway-satellites-and-eight-code-readings)
- <a id="bi-02-c-report--two-guides-and-eight-further-readings"></a>[BI-02 C report — two guides and eight further readings](ROADMAP-HISTORY.en.md#bi-02-c-report--two-guides-and-eight-further-readings)
- <a id="rc-f3--line-measurement-robustness-questions"></a>[RC-F3 — line-measurement robustness questions](ROADMAP-HISTORY.en.md#rc-f3--line-measurement-robustness-questions)
- <a id="plan-bi-02-batch-b--translate-the-main-pathways-and-rules"></a>[Plan BI-02, batch B — translate the main pathways and rules](ROADMAP-HISTORY.en.md#plan-bi-02-batch-b--translate-the-main-pathways-and-rules)
- <a id="bi-02-b-report-group-a--complete-roadmap"></a>[BI-02 B report, group A — complete roadmap](ROADMAP-HISTORY.en.md#bi-02-b-report-group-a--complete-roadmap)
- <a id="bi-02-b-report-group-b--complete-tutorial"></a>[BI-02 B report, group B — complete tutorial](ROADMAP-HISTORY.en.md#bi-02-b-report-group-b--complete-tutorial)
- <a id="bi-02-b-report-group-c--four-complete-mirrors"></a>[BI-02 B report, group C — four complete mirrors](ROADMAP-HISTORY.en.md#bi-02-b-report-group-c--four-complete-mirrors)
- <a id="plan-rc-f2--r29-o1--trace-samples-without-correcting-orbits"></a>[Plan RC-F2 / R29-O1 — trace samples, without correcting orbits](ROADMAP-HISTORY.en.md#plan-rc-f2--r29-o1--trace-samples-without-correcting-orbits)
- <a id="rc-f2--r29-o1-report--numerical-influence-on-invented-arrays"></a>[RC-F2 / R29-O1 report — numerical influence on invented arrays](ROADMAP-HISTORY.en.md#rc-f2--r29-o1-report--numerical-influence-on-invented-arrays)
- <a id="plan-rc-bi-02-batch-2--explain-eight-recipes-without-changing-their-sources"></a>[Plan RC-BI-02, batch 2 — explain eight recipes without changing their sources](ROADMAP-HISTORY.en.md#plan-rc-bi-02-batch-2--explain-eight-recipes-without-changing-their-sources)
- <a id="rc-bi-02-report-batch-2--eight-recipes-explained"></a>[RC-BI-02 report, batch 2 — eight recipes explained](ROADMAP-HISTORY.en.md#rc-bi-02-report-batch-2--eight-recipes-explained)
- <a id="plan-bi-02-batch-a--translate-the-six-entry-pages"></a>[Plan BI-02, batch A — translate the six entry pages](ROADMAP-HISTORY.en.md#plan-bi-02-batch-a--translate-the-six-entry-pages)
- <a id="bi-02-report-batch-a"></a>[BI-02 report, batch A](ROADMAP-HISTORY.en.md#bi-02-report-batch-a)
- <a id="plan-rc-f1--rc-bi-02-batch-1--correct-then-explain-the-code"></a>[Plan RC-F1 / RC-BI-02, batch 1 — correct, then explain the code](ROADMAP-HISTORY.en.md#plan-rc-f1--rc-bi-02-batch-1--correct-then-explain-the-code)
- <a id="rc-f1--rc-bi-02-report-batch-1"></a>[RC-F1 / RC-BI-02 report, batch 1](ROADMAP-HISTORY.en.md#rc-f1--rc-bi-02-report-batch-1)
- <a id="plan-bi-01--rc-bi-01--inventory-before-translating-and-commenting"></a>[Plan BI-01 / RC-BI-01 — inventory before translating and commenting](ROADMAP-HISTORY.en.md#plan-bi-01--rc-bi-01--inventory-before-translating-and-commenting)
- <a id="bi-01--rc-bi-01-report--first-inventory-and-glossary"></a>[BI-01 / RC-BI-01 report — first inventory and glossary](ROADMAP-HISTORY.en.md#bi-01--rc-bi-01-report--first-inventory-and-glossary)
- <a id="code-review-and-bilingual-teaching-comments"></a>[Code review and bilingual teaching comments](ROADMAP-HISTORY.en.md#code-review-and-bilingual-teaching-comments)
- <a id="r29-c4-report"></a>[R29-C4 report](ROADMAP-HISTORY.en.md#r29-c4-report)
- <a id="tracking-moving-objects"></a>[Tracking moving objects](ROADMAP-HISTORY.en.md#tracking-moving-objects)
- <a id="complementary-searches-to-plan"></a>[Complementary searches to plan](ROADMAP-HISTORY.en.md#complementary-searches-to-plan)
- <a id="tasks-and-completion-criteria"></a>[Tasks and completion criteria](ROADMAP-HISTORY.en.md#tasks-and-completion-criteria)
- <a id="rollout-milestones"></a>[Rollout milestones](ROADMAP-HISTORY.en.md#rollout-milestones)
- <a id="batch-29--automatic-survey-and-exploratory-results"></a>[Batch 29 — automatic survey and exploratory results](ROADMAP-HISTORY.en.md#batch-29--automatic-survey-and-exploratory-results)
- <a id="targeted-trial--streaks-in-series-3-and-4"></a>[Targeted trial — streaks in series 3 and 4](ROADMAP-HISTORY.en.md#targeted-trial--streaks-in-series-3-and-4)
- <a id="first-tasks-to-open"></a>[First tasks to open](ROADMAP-HISTORY.en.md#first-tasks-to-open)
- <a id="public-journal-and-reproducible-tutorial-for-the-three-hypotheses"></a>[Public journal and reproducible tutorial for the three hypotheses](ROADMAP-HISTORY.en.md#public-journal-and-reproducible-tutorial-for-the-three-hypotheses)
- <a id="citizen-science-research-article-added-to-the-assignment"></a>[Citizen-science research article added to the assignment](ROADMAP-HISTORY.en.md#citizen-science-research-article-added-to-the-assignment)
- <a id="amos-trial-adapted-to-series-3-and-4"></a>[AMOS trial adapted to series 3 and 4](ROADMAP-HISTORY.en.md#amos-trial-adapted-to-series-3-and-4)
- <a id="initial-project-tasks"></a>[Initial project tasks](ROADMAP-HISTORY.en.md#initial-project-tasks)
- <a id="targeted-orbital-comparison--prior-plan"></a>[Targeted orbital comparison — prior plan](ROADMAP-HISTORY.en.md#targeted-orbital-comparison--prior-plan)
- <a id="historical-tasks"></a>[Historical tasks](ROADMAP-HISTORY.en.md#historical-tasks)
- <a id="targeted-closure-of-series-3-and-4-before-the-large-survey"></a>[Targeted closure of series 3 and 4 before the large survey](ROADMAP-HISTORY.en.md#targeted-closure-of-series-3-and-4-before-the-large-survey)
- <a id="work-batch-1--executable-inventory-plan-dated-15-november-2026"></a>[Work batch 1 — executable inventory (plan dated 15 November 2026)](ROADMAP-HISTORY.en.md#work-batch-1--executable-inventory-plan-dated-15-november-2026)
- <a id="work-batch-2--indicative-session-grouping"></a>[Work batch 2 — indicative session grouping](ROADMAP-HISTORY.en.md#work-batch-2--indicative-session-grouping)
- <a id="work-batch-3--timestamp-diagnostic"></a>[Work batch 3 — timestamp diagnostic](ROADMAP-HISTORY.en.md#work-batch-3--timestamp-diagnostic)
- <a id="community-note--fits-proposals-for-the-seestar-s50"></a>[Community note — FITS proposals for the Seestar S50](ROADMAP-HISTORY.en.md#community-note--fits-proposals-for-the-seestar-s50)
- <a id="english-version-of-the-community-note"></a>[English version of the community note](ROADMAP-HISTORY.en.md#english-version-of-the-community-note)
- <a id="work-batch-4--diagnostic-of-available-wcs-information"></a>[Work batch 4 — diagnostic of available WCS information](ROADMAP-HISTORY.en.md#work-batch-4--diagnostic-of-available-wcs-information)
- <a id="work-batch-5--local-sample-and-complete-headers"></a>[Work batch 5 — local sample and complete headers](ROADMAP-HISTORY.en.md#work-batch-5--local-sample-and-complete-headers)
- <a id="work-batch-6--astrometric-comparison-on-stars"></a>[Work batch 6 — astrometric comparison on stars](ROADMAP-HISTORY.en.md#work-batch-6--astrometric-comparison-on-stars)
- <a id="work-batch-7--registration-of-the-three-local-frames"></a>[Work batch 7 — registration of the three local frames](ROADMAP-HISTORY.en.md#work-batch-7--registration-of-the-three-local-frames)
- <a id="work-batch-8--gaia-check-of-the-three-frames"></a>[Work batch 8 — Gaia check of the three frames](ROADMAP-HISTORY.en.md#work-batch-8--gaia-check-of-the-three-frames)
- <a id="documentation-and-github-update--alpha-08"></a>[Documentation and GitHub update — Alpha 0.8](ROADMAP-HISTORY.en.md#documentation-and-github-update--alpha-08)
- <a id="work-batch-9--prepare-time-qualification"></a>[Work batch 9 — prepare time qualification](ROADMAP-HISTORY.en.md#work-batch-9--prepare-time-qualification)
- <a id="preparation-batch-10--operational-sheet-for-a-future-timing-campaign"></a>[Preparation batch 10 — operational sheet for a future timing campaign](ROADMAP-HISTORY.en.md#preparation-batch-10--operational-sheet-for-a-future-timing-campaign)
- <a id="work-batch-11--fully-synthetic-moving-object-prototype-and-beginner-pathway"></a>[Work batch 11 — fully synthetic moving-object prototype and beginner pathway](ROADMAP-HISTORY.en.md#work-batch-11--fully-synthetic-moving-object-prototype-and-beginner-pathway)
- <a id="work-batch-12--limits-of-the-frozen-detector-independent-synthetic-set"></a>[Work batch 12 — limits of the frozen detector, independent synthetic set](ROADMAP-HISTORY.en.md#work-batch-12--limits-of-the-frozen-detector-independent-synthetic-set)
- <a id="work-batch-13--position-registration-then-synthetic-moving-object-search"></a>[Work batch 13 — position registration, then synthetic moving-object search](ROADMAP-HISTORY.en.md#work-batch-13--position-registration-then-synthetic-moving-object-search)
- <a id="work-batch-14--hold-out-spatially-distributed-checks"></a>[Work batch 14 — hold out spatially distributed checks](ROADMAP-HISTORY.en.md#work-batch-14--hold-out-spatially-distributed-checks)
- <a id="work-batch-15--prepare-at-least-eight-real-seestar-frames"></a>[Work batch 15 — prepare at least eight real Seestar frames](ROADMAP-HISTORY.en.md#work-batch-15--prepare-at-least-eight-real-seestar-frames)
- <a id="authorized-addendum--real-images-distributed-under-cc0"></a>[Authorized addendum — real images distributed under CC0](ROADMAP-HISTORY.en.md#authorized-addendum--real-images-distributed-under-cc0)
- <a id="batch-16--first-exploratory-moving-object-pilot-on-the-eight-real-copies"></a>[Batch 16 — first exploratory moving-object pilot on the eight real copies](ROADMAP-HISTORY.en.md#batch-16--first-exploratory-moving-object-pilot-on-the-eight-real-copies)
- <a id="batch-17--distribute-authorized-real-gif-and-illustrations-under-cc0"></a>[Batch 17 — distribute authorized real GIF and illustrations under CC0](ROADMAP-HISTORY.en.md#batch-17--distribute-authorized-real-gif-and-illustrations-under-cc0)
- <a id="batch-18--injections-and-recovery-on-the-seestar-copy-background"></a>[Batch 18 — injections and recovery on the Seestar-copy background](ROADMAP-HISTORY.en.md#batch-18--injections-and-recovery-on-the-seestar-copy-background)
- <a id="batch-19--diagnose-misses-without-changing-search"></a>[Batch 19 — diagnose misses without changing search](ROADMAP-HISTORY.en.md#batch-19--diagnose-misses-without-changing-search)
- <a id="batch-20--trace-internal-detector-decisions-for-the-17-misses"></a>[Batch 20 — trace internal detector decisions for the 17 misses](ROADMAP-HISTORY.en.md#batch-20--trace-internal-detector-decisions-for-the-17-misses)
- <a id="batch-21--diagnose-the-115-absent-maxima-without-changing-thresholds"></a>[Batch 21 — diagnose the 115 absent maxima without changing thresholds](ROADMAP-HISTORY.en.md#batch-21--diagnose-the-115-absent-maxima-without-changing-thresholds)
- <a id="batch-22--test-detection-on-representative-astronomical-motions"></a>[Batch 22 — test detection on representative astronomical motions](ROADMAP-HISTORY.en.md#batch-22--test-detection-on-representative-astronomical-motions)
- <a id="preparation-addendum--context-outside-injection-contract"></a>[Preparation addendum — context outside injection contract](ROADMAP-HISTORY.en.md#preparation-addendum--context-outside-injection-contract)
- <a id="requested-addendum--adopt-semver"></a>[Requested addendum — adopt SemVer](ROADMAP-HISTORY.en.md#requested-addendum--adopt-semver)
- <a id="batch-23--experimental-profile-for-slow-moving-objects"></a>[Batch 23 — experimental profile for slow moving objects](ROADMAP-HISTORY.en.md#batch-23--experimental-profile-for-slow-moving-objects)
- <a id="batch-24--understand-three-bright-misses-and-check-orientation"></a>[Batch 24 — understand three bright misses and check orientation](ROADMAP-HISTORY.en.md#batch-24--understand-three-bright-misses-and-check-orientation)
- <a id="batch-25--follow-detector-decisions-on-six-initial-absences"></a>[Batch 25 — follow detector decisions on six initial absences](ROADMAP-HISTORY.en.md#batch-25--follow-detector-decisions-on-six-initial-absences)
- <a id="batch-26--compare-a-reduced-neighbourhood-profile"></a>[Batch 26 — compare a reduced-neighbourhood profile](ROADMAP-HISTORY.en.md#batch-26--compare-a-reduced-neighbourhood-profile)
- <a id="batch-27--expanded-trial-on-local-seestar-series"></a>[Batch 27 — expanded trial on local Seestar series](ROADMAP-HISTORY.en.md#batch-27--expanded-trial-on-local-seestar-series)
- <a id="batch-28--prepare-a-real-positive-control-with-a-comet"></a>[Batch 28 — prepare a real positive control with a comet](ROADMAP-HISTORY.en.md#batch-28--prepare-a-real-positive-control-with-a-comet)
