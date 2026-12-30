# Roadmap

[French source](ROADMAP-HISTORY.md). Source commit: `f6053ce96cfc45ba123f31c8d8d0bdcc0ab3b149`.

**Dated plan archive, reviewed on 30 December 2026.** The headings, order and task wording are retained.
Documented checkbox corrections and replacement notes link to the [review register](docs/roadmap/TASK-REVIEW.en.md).
Use the [active roadmap](ROADMAP.en.md) to choose future work. A past stop remains a dated outcome.
The [snapshot before R37](https://github.com/steveprudhomme/gnu-astrophotography-recycle/blob/20ea4b5efbbee9cd7d774d738d57fed5a196e51b/ROADMAP.en.md) remains available.

**Translation scope: complete roadmap.** The initial translation covers all 1 687 source lines at `f6053ce96cfc45ba123f31c8d8d0bdcc0ab3b149`; later reports and task states are synchronized after PRs #32 and #33. Dated plans retain their original scope and limitations.

The phases follow their dependencies and completion criteria, without invented deadlines.

## R37 — revise the roadmap using the project guide

30 December 2026 mandate: organize both roadmaps, reconcile completed tasks and explain the next steps.
Consulted references: the maintainer’s private “Start an open source project” FR/EN guide and its French PDF on Google Drive.
Give each milestone an objective, deliverable, acceptance criterion, steps, owner and evidence level.
The guide provides adaptable templates; its LaTeX form example does not replace the software manual’s DITA pipeline.
This is documentation work: no FITS, USB, D:, new scientific computation, astronomy request or threshold change.

- [x] R37-01 — Coordinator: publish this plan before reorganization; retain both starting snapshots and private source references.
- [x] R37-02 — Coordinator: replace the long journal with an operational view, objectives, T1 blocker, dependent milestones and verifiable criteria.
- [x] R37-03 — Engine/verification agents: reconcile the 69 historically open boxes against outcomes, sources and deliveries; distinguish completed, partial, blocked, superseded, pending and unverified.
- [x] R37-04 — Coordinator: archive plans in `ROADMAP-HISTORY.md` and `ROADMAP-HISTORY.en.md`, preserving headings, order, wording and links; permit only documented checkbox corrections, language links and an archive note.
- [x] R37-05 — Documentation agent: `docs/REVISION-ROADMAP.md`, EN mirror, chapter 106 and `docs/images/roadmap-prochaines-etapes.svg`; coordinator owns the paired decision register under `docs/roadmap/`.
- [x] R37-06 — Coordinator: retain old anchors from the active view, check links/parity, publish SemVer alpha.41 / 0.17.0a41, update Markdown and GitHub.

Checkbox rule: a task delivered with a documented refusal can be complete; a refused scientific qualification does not become successful.
A superseded task leaves active work with a replacement link, without being claimed complete under its old contract.
The register must justify each correction with public evidence or state the limit of private evidence, without publishing observations.
Do not claim fresh validation of every old checkbox: distinguish recovered documentary evidence from a rerun trial.
Do not compute overall progress from heterogeneous checkboxes.
Keep the initial scope: inventory, registration/astrometry, moving objects, gallery/identification, photometry/variables and scientific exports requiring qualification.
Next priority: propose a separate sparse-field registration contract, then demonstrate comet recovery before complete-session and general archive searches.
Those future milestones remain proposed, not executed or authorized by this review; do not invent commands or success.
Track bilingual docs, accessibility, governance and distribution without invented global compliance.
Preserve the first 105 tutorial chapters, data, evidence and scientific sources; only version metadata may change.
Completion: readable active roadmaps, accessible history, a complete 69-box register, no lost task, resolved links and explained next steps.
Publish through a PR and verify remote/local copies; no tag/release or modification/redistribution of the Drive guide.

## T1-S2D-36 — close the two refusals then test the local comet

30 December 2026 mandate: close the diagnosis then test the comet on local FITS copies, without USB or threshold changes.
Publish the plan before code and sources before selected computations. Deliver both parts rather than an open-ended diagnostic series.
Preserve all engines, parameters, thresholds, scores, candidates and past trials, including S32–S34 stops and S35 evidence.

### A. Arithmetic closure without a new fit

Use the pinned original report and S35 evidence to follow four exact cases: two refusals and two accepted witnesses.
Check dimensions, finite values, identity of the centre block with the full recorded covariance block, and recorded symmetry.
Recover only the error scalar from the recorded centre block, using the analytic largest-eigenvalue formula for a 2×2 matrix.
Use the lower triangle as the historical routine does, without silent symmetrization or correction.
Fix accounting tolerances before computation: relative `1e-10`, absolute `1e-12`; these do not change a scientific threshold.
Compare with the recorded error and explicitly sourced historical rule `error > .5`; preserve each original decision.
Read historical code as text/AST: the nine-column order, native units and normalization remain static descriptions.
No new Jacobian, SVD, inverse, covariance, profile or fit; no original computation replay.
Close with an established/coherent/not-recovered/not-demonstrated receipt. Accounting coherence does not validate covariance, optimality or physical cause.
Unrecorded runtime options and termination diagnostics remain unknown; no readmission.

### B. Bounded automatic exploratory trial on eight preselected copies

Reuse the eight T1-S1 epochs fixed before their images: indices 0,19,39,58,78,97,117,136 from the historical C: manifest.
These differ from the eight CP28 frames; do not substitute dates from the old Horizons cache. No catalogue or astronomy network.
Seal local paths, hashes, identifiers and declared times from existing JSON only before new pixels. No other FITS or archive traversal.
Allow one native read of each selected frame, integrity checks before/after, and fresh outputs only under `local/`.
Use existing `gar.archive_processing.process_window_exploratory` without changing its code or constants: point and diffuse profiles, retained streaks, shift-and-stack disabled.
This mode retains strict registration criteria and enables its existing weak branch. Never present that branch as passed strict control.
The seven T1-S1 strict refusals are already documented; this trial neither replaces them nor readmits old PRF profiles.
Fix all parameters before the trial; no lower threshold, new profile, real injection, variant search or best-result selection.
Give the engine no target name, expected position, region, ephemeris or target header; only pixels, identifiers and declared seconds.
Save unguided proposals before comparison. This previously viewed development set remains exploratory, not blind validation.
The historical first-frame region (S2A plan, native radius 160) is used only after the search.
For a track covering the first frame, compare its native centre to this region. For other tracks, any initial-time extrapolation is predicted rather than measured.
List distances, overlaps and ambiguities without shrinking that radius after results; region compatibility confirms neither identity nor qualified natural recovery.
Do not invent eight independent position truths from one region; no qualified angular speed, UTC, astrometry or physical accuracy.
Produce a raw sheet and GIF for all eight epochs, with aligned views only where the existing model permits, showing strict/weak status.
Fixed display: per-frame percentiles 5 and 99.5 for visibility, artificial 700 ms cadence; rendering never changes engine input pixels.
Keep outside-region candidates, possible false positives, unavailable profiles and every ceiling; unavailable never becomes zero detections.
A registration refusal is a result: show raw views and its reason without forcing motion or retuning thresholds.

### Assignments and completion

- [x] TS2D36-01 — Coordinator: published plan, manifests and historical hashes sealed before pixels.
- [x] TS2D36-02 — Engine agent: new `examples/close_stellar_diagnosis.py` and `examples/run_local_comet_trial.py`, distinct schemas, FR/EN CLI and GPL.
- [x] TS2D36-03 — Verification agent: `tests/test_close_stellar_diagnosis.py`, `tests/test_local_comet_trial.py`, fictional sets and separate internal reviews.
- [x] TS2D36-04 — Documentation agent: paired `CLORE-DIAGNOSTIC-ESSAYER-COMETE.md` guides, chapter 105 and described diagram.
- [x] TS2D36-05 — Coordinator: alpha.40 / 0.17.0a40, published sources, clean tests, real closure then monitored real trial.
- [x] TS2D36-06 — Coordinator: finite outcome, accessible private media, bilingual Markdown, PR, GitHub and local copies verified.

Recipes must provide a separate fictional factory, verifiable closure and complete trial, with motion answers kept separate from the engine.
Fictional checks cover arithmetic and units, inconsistent matrices, unchanged historical threshold, retained refusals, integrity/paths, read-only input, no region leak to engine, partial results and refusal views.
Fixed checks distinguish proposed recovery, region compatibility and scientific qualification. No new candidate is guaranteed.
Completion means a closure receipt, trial report, sheet/GIF or explained refusal and resource/integrity evidence; no post-result adjustment.
Preserve the previous 104 chapters. Accessible FR/EN documentation, fully fictional public illustrations, new real details private.
Per-launch budget: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB plus 512 MiB provision; eight float64 planes estimated <=256 MiB before pixels.
C: only, eight named copies read only; no USB, D:, other FITS, analysis network or new real-data publication.
No tag/release. Check quota between stages and stop safely at 50% remaining without artificial consumption.

**S36 outcome, 30 December 2026:** sources published at `ccb0b3a`; 55 clean tests and fictional workflows pass. The accounting diagnosis is closed, with original refusals and scientific gaps preserved. The real eight-frame trial completes under guards, but point/diffuse searches remain unavailable due to registration control. Raw private media preserve every epoch; this trial does not establish whether those profiles can recover the comet. No qualified natural recovery. Illustrated chapter 105 preserves the previous 104 chapters. Inputs, historical engines and thresholds remain unchanged; no retry or post-result adjustment.

## T1-S2D-35 — read one historical document at a time

30 December 2026 mandate: recover evidence with less memory, without new fits, FITS or USB.
The journal keeps three plausible known-satellite associations and one weak unidentified trace; no additional discovery is established.
Preserve S32, S33 and S34, their sources, tests, errors and memory stop.
Publish the plan before code and sources before selected reading.
Add a separate v4 reader with schema `gar-original-fit-evidence-recovery-v4-1`, the same arguments and S24 selections/S32 indexes.
Replace the queue of full documents with compact descriptions of declared links.
Inspect one child at a time, collect its links and source declarations, then release its JSON body.
Release initial reports after extracting the four cases and compact descriptions.
Hash in blocks; read JSON without retaining an additional raw copy, then recheck its hash.
The standard parser retains a whole document: memory still depends on the largest document, not just a small block.
Do not promise constant memory for an arbitrary individual JSON file.
Keep duplicate-key and nonfinite-number refusal, native types, hashes, allowed paths and final integrity checks.
Keep exact selection, separate measurement/recipe identifiers, ambiguity refusal, field evidence and nonexecuted rule AST.
Keep link and declaration order where possible; explain any representation difference without presenting it as a scientific result.
Test complete equivalence on fictional data against v3, except reader schema and SHA.
Measure the same branching fictional archive with tracemalloc: target v4 peak at most 65% of v3 peak.
This test compares Python allocations, not global Windows memory; separately measure the selected process.
Test cycles, duplicate links, excluded links, conflicting hashes, missing files and changes during reading.
The coordinator keeps memory guards and budgets, distinguishing resource interruption from reader failure.
Logs can remain incomplete when the process is killed; never invent their final receipt.
Read fictional data, obtain a separate internal review, then read real data once after checking resources.
Stop at the first incident of this reader; no v4 correction or retry after selection.

- [x] TS2D35-01 — Coordinator: published plan, historical hashes and journal unchanged.
- [x] TS2D35-02 — Engine agent: `examples/recover_original_fit_evidence_v4.py`, useful FR/EN comments/docstrings and GPL.
- [x] TS2D35-03 — Verification agent: `tests/test_original_fit_evidence_v4.py`, equivalence, Python allocations and private review.
- [x] TS2D35-04 — Documentation agent: paired `LECTURE-MEMOIRE-T1.md` guides, chapter 104 and described diagram.
- [x] TS2D35-05 — Coordinator: alpha.39 / 0.17.0a39, published source, clean copy, budgets and monitored readings.
- [x] TS2D35-06 — Coordinator: cautious scientific outcome, paired Markdown, GitHub and local copies checked.

Preserve the previous 103 chapters. Per-reading budget: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB.
Insufficient initial memory blocks launch; meeting the initial reserve cannot guarantee the entire execution.
C: only; explicitly declared JSON and snapshots read only, with no archive traversal, FITS, image paths, USB, D: or analysis network.
No historical engine execution, new model, fit, gradient, Hessian, inversion, covariance, threshold, score or candidate.
An older reader may serve as an oracle only on small fictional data; no old scientific computation is launched.
New real details private; public examples fictional with general real status only.
A static rule does not prove runtime options; preserve gaps and refusals.
Keep FR/EN writing rules; no tag/release. Stop safely at 50% remaining without artificial consumption.

**S35 outcome, 30 December 2026:** sources published at `5f205c6`; 88 clean tests pass. Fictional recovery and the fixed allocation target pass: 29.64% of v3 Python peak, below 65%. Real JSON recovery completes with final guard receipts and separate internal reviews; new real details remain private. Runtime gaps and historical refusals remain unchanged. No new candidate or scientific validation. Illustrated chapter 104 preserves the previous 103 chapters. The standard parser still retains one whole document; no constant-memory guarantee.

## T1-S2D-34 — distinguish measurement key and recipe identifier

Continue the recovery mandate without an additional scientific computation.
Preserve S32, S33, their sources, tests, errors and results.
Publish this plan before code, then sources before any selected reading.
The `profiles` key identifies the measurement; `profile_id` identifies the recipe, not that key.
Still select the exact epoch, declared key, group and `primary` case.
Do not use `profile_id` to choose a measurement or infer it from numerical values.
A present recipe identifier must be a nonempty string; preserve its bytes in the pinned original report.
Do not invent a missing value; keep this metadata separate from case identity.
Keep refusals for crossed schemas, invalid hashes, ambiguity and changed extracts.
Add a separate v3 reader with schema `gar-original-fit-evidence-recovery-v3-1`.
Make no other change to evidence, JSON links or static rule analysis.
Reuse unchanged S32 snapshots and indexes, with the same S24 protocols and selections.
Test a recipe shared by several measurements, present/absent forms, invalid types and every ambiguity.
Compare evidence and rule-function AST with S33; review only identity changes.
The 46 S33 tests and results remain historical; new tests keep separate evidence.
Read fictional data first, obtain an independent review, then read real data. Stop at the first incident without patch or retry of v3.

- [x] TS2D34-01 — Coordinator: published plan and preserved hashes.
- [x] TS2D34-02 — Engine agent: `examples/recover_original_fit_evidence_v3.py`, GPL and FR/EN comments.
- [x] TS2D34-03 — Verification agent: `tests/test_original_fit_evidence_v3.py`, evidence and private independent review.
- [x] TS2D34-04 — Documentation agent: paired `IDENTIFIANTS-HISTORIQUES-T1.md` guides, chapter 103 and described diagram.
- [x] TS2D34-05 — Coordinator: alpha.38 / 0.17.0a38, published source, clean tests and monitored readings.
- [x] TS2D34-06 — Coordinator: outcome, bilingual Markdown, GitHub and local copies checked.

Preserve the previous 102 chapters. Per-reading budget: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB.
C: only, explicitly linked files read only; no FITS or image path, USB, D: or analysis network.
No historical engine execution, new model, fit, gradient, Hessian, matrix, covariance, threshold or score.
New real details private; public examples fictional, with general real status only.
Static rules remain distinct from execution evidence; no inferred readmission, discovery or scientific validity.
Keep FR/EN writing rules; no tag/release. Stop safely at 50% remaining without artificial consumption.

**S34 outcome, 30 December 2026:** source published at `b90c5cd`; 63 clean tests and fictional recovery pass. Real reading was interrupted by the unchanged free-memory guard before report production. Interruption preserved without retry; no complete real recovery or scientific validation. Illustrated chapter 103 preserves the previous 102 chapters.

## T1-S2D-33 — compatibility with both native histories

Continue the mandate of 30 December 2026 without new fits or image access.
Preserve the S32 reader, tests, error and stop published in PR 78.
Publish the contract before code and new sources before selected reading.
Add only `examples/recover_original_fit_evidence_v2.py` and `tests/test_original_fit_evidence_v2.py`.
Keep the S32 index preparer and exact snapshots unchanged.
Recognize only synthetic with gar-accepted-witness-synthetic-receipt-1 and private_local_copy with gar-stellar-parity-fits-measurement-1.
Reject crossed pairs or unknown schemas; retain completeness, SHA, identity and extract-equality checks.
The synthetic receipt remains a fictional exercise, never proof of real historical execution.
Retain static rule extraction and the three S32 categories without new thresholds, causes, gradients or scientific validity.
Statically identified defaults and calls never become proof of execution options.
Distinct output schema gar-original-fit-evidence-recovery-v2-1; same arguments, recovery.json and report.md.
Test both native structures, crossed pairs and preserved S32 refusal before freezing.
Use AST checks to preserve case selection, original evidence and rule-extraction logic.
Read the same frozen protocols and indexes, fictional then real; stop on this new workflow's first incident without post-selection edits.

- [x] TS2D33-01 — Coordinator: published plan and preserved original hashes.
- [x] TS2D33-02 — Science agent: new compatible reader only, GPL and FR/EN comments.
- [x] TS2D33-03 — Verification agent: native tests, AST checks and independent JSON reviews.
- [x] TS2D33-04 — Documentation agent: HISTORIQUES-NATIFS-T1 guide FR/EN, chapter 102 and described diagram.
- [x] TS2D33-05 — Coordinator: SemVer alpha.37 / 0.17.0a37, published source, clean tests and monitored readings.
- [x] TS2D33-06 — Coordinator: outcomes, audits, illustrated FR/EN tutorial and verified GitHub.

Preserve the previous 101 chapters. Per reading: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB.
C: copies only; no FITS or image-path inspection, USB, D:, analysis network or archive traversal.
No historical engine, model, fit, matrix, covariance, inversion, Hessian or gradient execution/recalculation.
New real details stay private; publish fictional examples and generic real status only.
Maintain FR/EN writing rules; no tag/release, new rule, readmission or candidate.
Stop at the first safe point at 50% remaining without artificial consumption.

**S33 outcome, 30 December 2026:** sources published at `d341593`, 46 clean tests pass. Fictional recovery matches four cases and fourteen snapshots. The real reader stops at an identity check before report production. Source and error preserved; no retry, historical readmission or scientific validation. Illustrated chapter 102 preserves the previous 101 chapters.

## T1-S2D-32 — recover original reports and historical rules

Mandate of 30 December 2026. Publish the plan before code and sources before selected reading.
Add `examples/recover_original_fit_evidence.py`, a standard-library JSON and Python-text reader.
Preserve S27–S31 reports, sources, rules, thresholds and decisions without running historical engines.
Follow only explicitly declared local paths and hashes; do not traverse disks or archives.
Start from S24 protocols and four retained references, then source_manifest.history and declared JSON links.
Match full original records by explicit identifiers, labels and groups; refuse ambiguous matches.
Do not match measurements by numerical proximity or select favorable results.
Link extracts to their full records and check their own values without rerunning fits.

**Evidence contract.** Three categories: execution-recorded / defined in an identified historical source / not found within scope.
Each finding cites file, SHA and JSON pointer or source lines, with scope and reason.
Seek original status, stopping message, success, optimality, tolerances, bounds, active mask, parameters and counts.
Seek the exact centre_uncertainty_exceeded definition and associated conditions in SHA-identified sources.
Read source text/AST only: no imports, exec, eval or historical module execution.
A function default or code constant is not proof of the option actually used at execution.
Keep static rules, explicit call arguments when documented and original recorded results separate.
Do not reconstruct a threshold from the four reference values.
Unrecorded fields stay not found; never substitute fixed-centre nuisance diagnostics.
A not-found finding describes only examined scope, not absence from every archive.
Infer no stationarity, valid covariance or new cause from a rule or recorded success alone.

**Allowed sources.** An explicit local index lists historical source snapshots, original paths and SHA values.
The coordinator may extract only declared project files from the worktree or local Git objects after SHA checks.
Missing or out-of-scope files remain reported; no downloads or substitution of current sources.
The selected reader starts neither Git nor child processes; it reads frozen indexed snapshots.
New reports and snapshots stay under local/; never write original files.

**Reproducible preparation.** The coordinator adds `scripts/prepare-original-source-index.py`.
This separate command may read local Git for declared paths only, without network or source execution.
It writes index.json and exact snapshots in a fresh directory with a scope log; missing versions remain reported.
The analysis command still starts neither Git nor child processes. Tests cover path refusal and stage separation.

**Interface.** `analyze PROTOCOL --expected-protocol-sha HEX --source-index INDEX --expected-source-index-sha HEX --output OUT`.
Write recovery.json and FR/EN report.md in a fresh directory; code 2 for invalid, inconsistent or ambiguous evidence.
An actually unrecorded item is not software failure: coverage can be complete with explicit evidence gaps.
Test synthetic JSON and static rules before freezing; fictional then real reading, stop on first incident without workflow edits.

- [x] TS2D32-01 — Coordinator: published plan, JSON selection and explicit historical source index.
- [x] TS2D32-02 — Science agent: lineage and rule reader only, GPL and FR/EN comments.
- [x] TS2D32-03 — Verification agent: tests/test_original_fit_evidence.py, identities, categories, exact sources, ambiguity and integrity.
- [x] TS2D32-04 — Documentation agent: RETROUVER-CALCUL-ORIGINAL-T1 guide FR/EN, chapter 101 and described diagram.
- [x] TS2D32-05 — Coordinator: SemVer alpha.36 / 0.17.0a36, published sources, clean tests and monitored readings.
- [x] TS2D32-06 — Coordinator: reviews, audit, outcome, illustrated FR/EN tutorial and verified GitHub.

Preserve the previous 100 chapters. Per reading: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB.
Read original data and sources only: no FITS, image-path inspection, USB, D:, analysis network or general search.
No fit, model, gradient, covariance, matrix, inversion, Hessian or threshold recalculation.
New real details stay private; publish synthetic examples and generic real status only.
Maintain FR/EN writing rules without invented conformity or external validation.
Keep DITA manual and gar unchanged; no tag/release, candidate, new rule or readmission.
Monitor quota; stop at the first safe point at 50% remaining without artificial consumption.

**S32 outcome, 30 December 2026: blocked.** Sources published and frozen at `60d4e2f4` before selection; 39 clean tests pass.
The control uses a synthetic-receipt schema distinct from the real report; reader and fixtures assumed the same schema.
Code 2 occurs before case matching or rule reading; no recovery result is produced.
Separate exact-snapshot preparation is preserved; no fit, FITS or real reader run.
Sources, error and evidence remain in `local/s2d32-control/`, without a frozen-reader fix or retry.
The [illustrated guide](docs/en/RETROUVER-CALCUL-ORIGINAL-T1.md) and chapter 101 explain the stop; 100 chapters remain intact.
A separate continuation must recognize both exact native kind/schema pairs without changing rules or thresholds.

## T1-S2D-31 — audit evidence for uncertainty conditions

Mandate of 29 December 2026. Publish the plan before code, then sources before selected analyses.
Add `examples/audit_uncertainty_evidence.py` using standard-library JSON only.
Preserve S27–S30 sources, results, thresholds, references and decisions; execute no historical engine.
Validate retained S27 summaries, S24 protocols, authorizations, S29 analyses and S30 track lineage.
Same coverage: four references, 48 four-level tracks, 384 signed cells and sixteen separate zeros.
No FITS or image-path inspection, pixels, model, numerical package, new fit, gradient or covariance calculation.
No inversion, Hessian, recalculated matrix, fitted slope, zero correction or readmission.

**Evidence contract.** Link each cited value to a JSON file, its SHA and a field pointer.
Keep historical met/not_met/unknown declarations separate from available supporting evidence.
Use documented / not established / unknown states with explicit reasons and scope; no state certifies covariance.
A value and its source may be documented without establishing scientific validity.
Never turn a historical met flag or success=true into proof of stationarity or precision.
Keep original and final parameters, native masks and recorded stopping diagnostics.
Read bounds and tolerances from adapter_records[0].original_options; introduce no new bound or tolerance.
Give signed bound distances in the recorded optimization coordinates.
For the two widths only, exp of recorded log bounds gives an explicit unit conversion; retain native values too.
Give physical width and rho distances without a proximity threshold or new admission test.
Keep numerical proximity, active masks and validity of a regular interior interpretation distinct.
Compare recorded optimality with recorded gtol without a new gradient; an ftol stop remains its own observation.
Keep recorded rank and parameter count; numerical equality is not a new rank estimate.
Keep historical conditioning, scale and matrices without new decomposition or covariance computation.
If JSON lacks a criterion or justification, mark unknown or not established without inventing a threshold.
Cover all directions, sides, levels and zeros; select no favorable case or extreme.
A complete software audit does not establish instrumental qualification or a demonstrated cause.

**Interface.** `analyze SUMMARY --expected-summary-sha HEX --protocol PROTOCOL --expected-protocol-sha HEX --authorization AUTH --expected-authorization-sha HEX --asymmetry ANALYSIS --expected-asymmetry-sha HEX --tracks TRACKS --expected-tracks-sha HEX --output OUT`.
Write audit.json and FR/EN report.md in a fresh directory; code 2 for incomplete analysis or invalid evidence.
Freeze sources/tests before fictional then real analyses; stop on the first incident without selected-workflow edits.

- [x] TS2D31-01 — Coordinator: published plan, selection and historical hashes.
- [x] TS2D31-02 — Science agent: new reader and provenance table only, GPL and FR/EN comments.
- [x] TS2D31-03 — Verification agent: tests/test_uncertainty_evidence.py, states, log/physical bounds, missing evidence and integrity.
- [x] TS2D31-04 — Documentation agent: AUDITER-INCERTITUDES-T1 guide FR/EN, chapter 100 and described diagram.
- [x] TS2D31-05 — Coordinator: SemVer alpha.35 / 0.17.0a35, published sources, clean tests and monitored analyses.
- [x] TS2D31-06 — Coordinator: reviews, audit, outcome, illustrated FR/EN tutorial and verified GitHub.

Preserve the previous 99 chapters. Per analysis: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB.
Monitor the actual process; Python guards differ from system isolation.
C: copies only; no USB, D:, analysis network or general search; new real details stay private.
Publish synthetic examples and generic real status only; invent no conformity or external validation.
Keep DITA manual and gar unchanged; no new tag/release, candidate, threshold or readmission.
Check quota between stages; stop safely at 50% remaining without artificial consumption.

**S31 outcome, 29 December 2026.** Plan published at `2726f0a8`; sources frozen and published at `89e0eb35` before selected analysis.
All 90 clean tests pass; fictional auditing covers four references, 400 cells, 48 tracks and sixteen separate zeros.
Raw values have JSON pointers and hashes; derived values retain formulas and input sources.
Real auditing is complete; new findings, values and interpretations stay private in `local/s2d31-control/`.
Historical declarations remain unchanged without new covariance or stationarity validation.
Original-fit parameters stay separate from fixed-centre nuisance diagnostics and their recorded bounds.
No FITS inspection, historical scientific engine execution, new fit, gradient, covariance, inversion or Hessian computation.
Internal reviews check evidence; they are not external scientific validation.
The [illustrated FR/EN guide](docs/en/AUDITER-INCERTITUDES-T1.md) and chapter 100 accompany this delivery; 99 chapters remain intact.

**Next.** Examine identified provenance gaps before any separate experiment or uncertainty reinterpretation.
Infer no admission rule, cause, candidate or general search from this audit.

## T1-S2D-30 — follow retained directions and parameters

Mandate of 29 December 2026. Publish the plan before code and sources before selected analysis.
Add `examples/trace_recorded_directions.py` using standard-library JSON only.
Preserve S27/S28/S29 sources, errors, results, thresholds and historical decisions.
Read the same S27 summaries, S24 protocols and authorizations with retained S29 analyses.
Validate schemas, hashes, lineage, cells, pairs and zeros before comparisons.
No historical module execution, FITS inspection, pixels, model, numerical package, gradient, covariance or new fit.

**Fixed contract.** Follow twelve positive nominal grid directions for each role and group across four levels.
The nominal identifier is positive displacement divided by the exact S24 factor; do not merge collinear directions.
Retain 48 four-level tracks: 192 pairs and 384 nonzero cells, with sixteen separate zeros.
Associate exact + and − sides; select no direction or extreme after reading.
Retain S29 O/E/D and conditional ratios, checked with the same formulas, without fitting slopes or new gradients.
Keep final sigma_x/sigma_y/rho shapes, four coefficients and their own initial values.
Coefficients remain historical model parameters; do not turn them into calibrated photometry.
Keep exact native int/float bound indicators, stop diagnostics, optimality and recorded counts.
Describe signed differences between sides, from the own reference and across levels of one track.
Define no jump threshold, score, branch change or causal classification.
Retain repeated-position occurrences and exact comparisons of recorded values per problem and displacement.
A repeat difference is a retained observation, not a rejection gate or new independent observation.
Keep raw zeros: no subtraction, correction or cost recentering.
Missing fields or impossible divisions retain reasons; invent no zero or replacement data.
Parameter comparison may guide a hypothesis; it proves no cause or instrumental precision.

**Interface.** `analyze SUMMARY --expected-summary-sha HEX --protocol PROTOCOL --expected-protocol-sha HEX --authorization AUTH --expected-authorization-sha HEX --asymmetry ANALYSIS --expected-asymmetry-sha HEX --output OUT`.
Write JSON and FR/EN Markdown reports in a fresh directory; code 2 for incomplete analysis or invalid evidence.
Analyze the existing fictional data before real data, with sources/tests frozen; stop on first incident without workflow edits.

- [x] TS2D30-01 — Coordinator: published plan, exact selection and historical evidence.
- [x] TS2D30-02 — Science agent: new reader only, GPL and FR/EN comments, preserved arithmetic.
- [x] TS2D30-03 — Verification agent: tests/test_recorded_directions.py, nominal directions, signs, repeats, parameters and integrity.
- [x] TS2D30-04 — Documentation agent: SUIVRE-DIRECTIONS-T1 guide FR/EN, chapter 99 and described diagram.
- [x] TS2D30-05 — Coordinator: SemVer alpha.34 / 0.17.0a34, published sources, clean tests and monitored analyses.
- [x] TS2D30-06 — Coordinator: reviews, audit, outcome, illustrated FR/EN tutorial and verified GitHub.

Preserve the previous 98 chapters. Per analysis: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB.
Monitor the actual process; Python guards are not system isolation.
C: copies only; no USB, D:, analysis network or general search; new real details stay private.
Publish synthetic examples and generic real status only; invent no conformity or external validation.
Keep DITA manual and gar unchanged; no tag/release, candidate, readmission or new threshold.
Check quota between stages; stop safely at 50% remaining without artificial consumption.

**S30 outcome, 29 December 2026.** Plan published at `ec5a67d3`; sources frozen and published at `fe944f7f` before selected analysis.
All 69 clean tests pass; fictional JSON describes 48 four-level tracks, 192 pairs and sixteen separate zeros.
The twelve nominal vectors per role and group remain distinct, including collinear vectors.
Real tracks are complete; new parameter comparisons, values and interpretations stay private.
Differences are signed, repeats descriptive and unknowns explicit.
S29 formulas, references, masks, thresholds and historical results remain preserved.
No FITS inspection, historical scientific engine execution, new model, fit, gradient or covariance.
Internal reviews check evidence; they are not independent scientific validation.
The [illustrated FR/EN guide](docs/en/SUIVRE-DIRECTIONS-T1.md) and chapter 99 accompany this delivery; 98 chapters remain intact.
Private evidence stays in `local/s2d30-control/`; infer no cause, branch, preferred direction or new admission.

**Next.** Use descriptive observations to propose a separate diagnostic without an implied new experiment.

## T1-S2D-29 — native numerical-indicator compatibility

Continue the JSON-asymmetry mandate of 29 December 2026 without new fits or image reading.
Preserve the S28 reader, tests, error and stop published in PR 74 in full.
Publish this distinct contract before code, then new sources before any selected analysis.
Add only `examples/inspect_cost_asymmetry_v2.py` and `tests/test_cost_asymmetry_v2.py`.
Preserve S28 formulas and pair association; check their AST identity separately.
The only domain change concerns bound-indicator representation, not physical bounds.
For each historically sized list, accept only finite int or float values exactly equal to -1, 0 or 1.
Refuse booleans, strings, nonfinite and near-but-unequal values; never convert, round or rewrite an indicator.
The historical reader remains strict and blocked; no old module or threshold changes.
Test both native representations, preserved historical refusal and negative cases before freezing.
Distinct schema `gar-cost-asymmetry-v2-analysis-1`; retain interface and analysis.json/report.md outputs.
Read the same selected S27 JSON: fictional then real, checking sources and 143 linked hashes.
Keep the fixed S28 analysis: 192 pairs, sixteen separate zeros, raw O/E components and directional quotient.
Subtract no zero, fit no slope or covariance, choose no direction or new boundary.
No FITS, image-path inspection, numerical package, historical module, model, gradient or new fit.
Stop this new workflow on its first incident without post-selection edits; preserve unknowns and reasons.

- [x] TS2D29-01 — Coordinator: published contract and preserved hashes before code.
- [x] TS2D29-02 — Science agent: new reader only, identical arithmetic and exact native validation.
- [x] TS2D29-03 — Verification agent: native tests, AST proof and independent JSON review.
- [x] TS2D29-04 — Documentation agent: ASYMETRIE-NATIVE-T1 guide FR/EN, chapter 98 and described diagram.
- [x] TS2D29-05 — Coordinator: SemVer alpha.33 / 0.17.0a33, published sources, clean tests and monitored analyses.
- [x] TS2D29-06 — Coordinator: outcomes, audit, bilingual documentation and verified GitHub.

Per analysis: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB; monitor the actual process.
Preserve the previous 97 chapters. C: copies only; no USB, D:, analysis network or general search.
New real details stay private; publish synthetic examples and generic real status only.
Apply FR/EN writing rules; infer no global conformity, beginner test, discovery or readmission.
Keep DITA manual and gar unchanged; no tag/release. Stop safely at 50% remaining without artificial consumption.

**S29 outcome, 29 December 2026.** Plan published at `2299d712`; sources frozen and published at `ac7b97e6` before selected analysis.
All 52 clean tests pass, including native representations and preserved historical S28 refusal.
Fictional analysis checks 192 pairs and sixteen separate zeros; real JSON analysis is complete with private details.
Formulas and pair association retain AST identity; no zero cost or ledger is corrected.
No new fit, FITS inspection, measured gradient, covariance or changed threshold.
Internal reviews check arithmetic and hashes without external scientific validation.
Evidence stays in `local/s2d29-control/`; useful images in the [bilingual guide](docs/en/ASYMETRIE-NATIVE-T1.md) are synthetic.
The previous 97 chapters are preserved; chapter 98 explains compatibility and limits.

**Next.** Examine the scope of retained components before proposing another distinct diagnostic.
Infer no readmission, physical cause, new candidate or general archive search from this analysis.

## T1-S2D-28 — examine retained cost asymmetry

Mandate of 29 December 2026. Publish the plan before code and sources before selected analysis.
Read retained S27 JSON only, fictional then real, with protocols and authorization receipts.
Add `examples/inspect_cost_asymmetry.py` using the standard library only.
No FITS, pixels, historical module, numerical import, model, gradient, covariance or new fit.
Preserve historical thresholds, references, costs, zeros, nuisance parameters, statuses and sources.

**Fixed mathematical contract.** Pair exactly opposite offsets within each level, role and group.
Choose the positive side by dx>0, or dx=0 and dy>0; retain twelve pairs per problem.
The 192 pairs cover 384 nonzero cells; sixteen zeros remain separate.
Retain repeated positions across levels and their lineage; do not treat them as independent observations.
Use recorded raw cost changes relative to their own Qref.
Odd component O=(ΔQ(+h)−ΔQ(−h))/2; even component E=(ΔQ(+h)+ΔQ(−h))/2.
Keep zero costs separate; do not subtract them or recenter results.
Give the directional quotient O/||h|| without naming it a measured gradient or fitting a slope.
Compare E with the retained quadratic prediction when available and symmetric; retain the reason otherwise.
Give |O|/|E| when E is nonzero; an impossible division stays unknown, never an invented zero.
The relative 1e-10 tolerance checks evidence consistency only, not scientific admission.
Set no asymmetry threshold, best direction, locality domain or new qualification.
An odd component may motivate a hypothesis; it proves no physical or numerical cause.

**Interface.** `analyze SUMMARY --expected-summary-sha HEX --protocol PROTOCOL --expected-protocol-sha HEX --authorization AUTH --expected-authorization-sha HEX --output OUT`.
Validate schemas, hash closure, authorization, identities, four grids and own references before quotients.
Refuse missing pairs, duplicates, nonfinite values or changed evidence; retain reasons without forcing favorable results.
Write JSON and FR/EN Markdown reports in a fresh directory; code 2 for incomplete analysis.
Compare problems separately; never subtract absolute costs from different references.

- [x] TS2D28-01 — Coordinator: published plan, exact JSON selection, hashes and budget.
- [x] TS2D28-02 — Science agent: new Python reader only, GPL and FR/EN comments.
- [x] TS2D28-03 — Verification agent: tests/test_cost_asymmetry.py, synthetic algebra proofs and independent JSON review.
- [x] TS2D28-04 — Documentation agent: ASYMETRIE-COUTS-T1 guide FR/EN, chapter 97 and described conceptual diagram.
- [x] TS2D28-05 — Coordinator: SemVer alpha.32 / 0.17.0a32, published sources, clean tests and retained fictional stop; real analysis not started.
- [x] TS2D28-06 — Coordinator: bounded interpretation, audit, FR/EN documentation, verified PR and GitHub.

Preserve the previous 96 chapters. Freeze sources/tests before selected analyses; stop on first incident without scientific edits.
Per analysis: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB; monitor the actual process.
C: copies only; no USB, D:, analysis network or general processing.
New real reports and details stay private in local/; publish synthetic illustrations and generic real status only.
Apply FR/EN writing rules without invented global conformity or beginner testing.
Keep DITA manual and gar unchanged; no implied tag, release, candidate or readmission.
Check quota between stages; stop safely at 50% remaining without artificial consumption.

**S28 outcome, 29 December 2026: blocked.** Plan published at `f9d2cfe0`; final freeze published at `40c19961` before selected analysis.
All 26 clean tests pass; the fictional JSON control returns code 2 before any pair or report creation.
The reader requires integer linear-bound indicators; S27 legitimately also serializes them as floats.
Fixtures used integers; tests had not covered this native representation.
This software stop is neither instrumental failure nor an asymmetry result.
No selected pair computed, real report analyzed, FITS inspected or new fit.
Sources, error and evidence remain in `local/s2d28-control/`; no post-selection fix or retry.
The [illustrated guide](docs/en/ASYMETRIE-COUTS-T1.md) and chapter 97 explain this outcome and test limitations.

- [x] TS2D28-07 — Prepare a separate reader compatible with native numerical categories without changing historical bounds.

## T1-S2D-27 — bounded trial on one Seestar copy

Mandate of 29 December 2026. Publish the plan before code and sources before selection.
Preserve S16, S25, S26, their thresholds, grids, errors and results.
Add a separate executor: `examples/run_real_small_displacement_trial.py`.
Reuse the unchanged S26 primitive and four-grid S24 contract.
Use only the existing real S24 protocol, its single local copy and four retained baselines.
Create no baseline, image, covariance, injection, association or best cell.
A separate local receipt binds the mandate to the protocol SHA and selected copy path and SHA.
This receipt changes neither S24 execution_authorized=false nor S25/S26 refusals.
Check receipt, JSON lineage and sources before FITS hashing, headers or pixels.
Keep contexts, centres, masks, weights, starts, S19 rho adapter, TRF/BVLS and tolerances.
Levels 1 to 4, reference then witness, two bilateral zeros then 48 cells per pair.
Retain Q0 reconstruction and bilateral 1e-6 marker, including decreases and equality.
At most 400 real fits and sixteen decodes; the first incident stops all dependent phases.
Before real data, run synthetic tests and the complete existing fictional-image workflow.
This separate control has its own cap of 400 fits and sixteen decodes.
No post-selection edit, scientific retry or alternate witness to obtain success.
Each phase: 600 s, peak <4 GiB, free RAM >1 GiB, free C: >3 GiB; monitor the actual process.
JSON-only summary retains 400 states and reasons even after a stop; code 2 if incomplete.
Existing C: copies only; no USB, D:, analysis network or general archive search.
New real reports, receipts and media stay private in local/; public examples remain synthetic.

- [x] TS2D27-01 — Coordinator: published plan, historical hashes, JSON selection and budget.
- [x] TS2D27-02 — Science agent: new executor only, GPL and FR/EN comments; separate authorization contract.
- [x] TS2D27-03 — Verification agent: tests/test_real_small_displacement_trial.py; guard and receipt review without pixels.
- [x] TS2D27-04 — Documentation agent: ESSAI-SEESTAR-PETITS-PAS-T1 guide in FR/EN, chapter 96 and described diagram.
- [x] TS2D27-05 — Coordinator: SemVer alpha.31 / 0.17.0a31, published sources, monitored fictional then real trial.
- [x] TS2D27-06 — Coordinator: honest outcome, audit, FR/EN documentation, verified PR and GitHub.

Preserve the previous 95 chapters. Keep the DITA manual and gar command unchanged.
Apply project writing rules without invented conformity or beginner testing.
Internal reviews are not independent scientific validation.
A retained failure is an outcome; readmit no historical measurement and announce no new candidate.
No automatic tag or release. Check quota between stages; stop safely at 50% remaining.

**S27 outcome, 29 December 2026.** Sources frozen and published at `7f251684` before selection.
All 87 clean tests and the complete fictional control pass: 400 cells, sixteen zero gates and sixteen decodes.
Bounded real trial completed; new measurements, receipts and details stay private in `local/s2d27-control/`.
Internal reviews check retained logs without new computation or external scientific validation.
Historical thresholds, sources and 95 chapters remain preserved; chapter 96 accompanies this change.
The [illustrated guide](docs/en/ESSAI-SEESTAR-PETITS-PAS-T1.md) explains fictional reproduction and limits.
Python monitoring follows the actual process; it is not system isolation.
No historical measurement readmitted, instrumental uncertainty qualified or new candidate.

**Next.** Examine private evidence before proposing a separate experiment.
No implied scientific retry, threshold change or general archive search.

## T1-S2D-26 — add a distinct function for smaller displacements

**Mandate of 26 December 2026.** Implement TS2D25-07; preserve S25 source, errors and stop.
Publish and verify this plan before code, then sources before the new selected workflow.

**Separate contract.** Add `examples/small_displacement_profile.py` and `examples/run_small_displacement_trial_v2.py`.
The new primitive accepts only the four S24 grids by level 1 to 4 with factors 1/2, 1/4, 1/8, 1/16.
Steps are 0.125, 0.0625, 0.03125 and 0.015625 pixel; admit no arbitrary value.
Do not change S16, its GRID constant, its guard, S25 or historical results.
Retain the S16 numerical body after domain validation with the same operations, parameters and checks.
Historical primitive aliases stay local to the new module; replace no historical global.
Check numerical-body AST identity and the true domains of both old and new functions separately.
Preserve S16 residuals, the S19 rho adapter, TRF/BVLS, tolerances, bounds, budgets and original starts.
Derive the new executor from S25 with distinct receipts, source and primitive, without calling the blocked workflow.
Check S24 protocol, S23/S22 lineage, contexts and hashes before pixels; bypass no version gate.
Explain only version 26 → 30 in memory; write or execute no normalized bytes.

**Fictional trial only.** Reuse the S24 fictional protocol and its single existing local image, without a new image or initial reference.
The protocol retains false authorization; S26 receipts authorize fictional data only, never real photos.
Reject real data before FITS hashing/headers, pixel reads or numerical import.
Levels 1 to 4, reference then witness role, groups 00 then 01, increasing outer dx and inner dy order.
Two bilateral zeros precede 48 cells for each level/role; unchanged 1e-6 marker includes equality and decreases.
At most 400 fits and 16 fictional decodes; preserve masks, backgrounds, weights, guides, centres and covariances.
Stop on the first incident or failed gate; no selected-workflow edit or retry to obtain success.
Retain partial calls and unknowns; no selected best cell, new covariance or locality boundary.

**Interface.**
`zero PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --output OUT`.
`profile PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --zero ZERO --output OUT`.
`summarize PROTOCOL --expected-protocol-sha HEX --runs RUNS --output OUT`.
Fresh directories `RUNS/level-N/ROLE/zero` and `profile`; JSON-only summary without images, models or numerical imports.
Seals link exact sources, level, role, protocol, zeros and predecessors; invalidate late changes.
Retain all 400 computed, interrupted, unprocessed or blocked states with reasons; code 2 for any incomplete workflow.
Code 0 describes a complete verified ledger, not instrumental precision or discovery.

**Assignments and completion criteria.**

- [x] TS2D26-01 — Coordinator: published plan, fictional selection, hashes, resources and historical evidence.
- [x] TS2D26-02 — Science agent: only the two new Python files, GPL notice, FR/EN comments and docstrings.
- [x] TS2D26-03 — Verification agent: `tests/test_distinct_small_domain.py`, true domain, numerical AST, orchestration and receipt review.
- [x] TS2D26-04 — Documentation agent: `docs/ESSAYER-FONCTION-PETITS-PAS-T1.md`, English mirror, FR/EN chapter 95 and described SVG.
- [x] TS2D26-05 — Coordinator: SemVer 0.17.0-alpha.30 / 0.17.0a30, clean tests, published code and monitored fictional workflow.
- [x] TS2D26-06 — Coordinator: positive or negative outcomes, illustrated FR/EN MD/tutorial, privacy, verified GitHub and PR.

Preserve 94 chapters. No implied new candidate, real trial, catalogue, general search, `gar` command, tag or release.
Local C: copies only, no USB or D:; new real details private. DITA manual unchanged if installed CLI stays unchanged.
Each phase: 600 seconds, peak < 4 GiB, free RAM > 1 GiB, free C: > 3 GiB; monitor the actual process.
Wait for each completion before dependent phases; apply writing standards without invented conformity or beginner tests.
Check quota between stages, stopping at the first safe point at 50% remaining without artificial consumption.

**S26 outcome, 29 December 2026.** Plan published at `4b52a808`; sources frozen and published at `2d44b1ef` before selection.
All 65 clean tests pass; sixteen phases and the summary finish with code 0.
The ledger retains 400 computed cells, including sixteen zeros and 384 other cells, with sixteen fictional decodes.
No interrupted, blocked or unprocessed cell; no new initial fit or real trial.
The numerical body retains AST identity with S16; the historical grid and stop remain intact.
The [illustrated guide](docs/en/ESSAYER-FONCTION-PETITS-PAS-T1.md) and chapter 95 accompany this step.
Internal reviews check receipts; they are not independent scientific validation.
Evidence stays in `local/s2d26-control/`; Python monitoring is not system isolation.

**Proposed next step.** Plan a separate bounded real trial; retain historical refusals and thresholds.
Do not start the general search or announce a new candidate from this fictional trial.

## T1-S2D-25 — prepare the executor using a fictional image

**Mandate of 23 December 2026.** Continue trial preparation without repeating S24 or starting an archive search.
PR #70 contains the protocol; now prepare a separate executor and check its fictional workflow.
Publish this plan before code, then sources before selected trials.

**Scope.** This stage authorizes computations only on the single local fictional image previously created for S22.
Use its retained S24 protocol, two regions, four initial references and four fixed levels.
Generate no additional image, false historical proof or forced decision.
Reject any real protocol before FITS hashing, headers, pixel reads or numerical import.
The S24 protocol retains `execution_authorized=false`; never modify it into an authorization.
A separate S25 receipt describes the fictional mandate and retains `real_execution_authorized=false`.
Future execution on private photos requires a separate mandate and contract; no USB access.

**New driver.** `examples/run_small_displacement_trial.py`, separate from all historical engines and version gates.
Verify S24/S21 sources, protocol, S23/S22 lineage and JSON closure before pixels.
Recompose proposals and check contexts, repetitions, forecasts and unknowns without running an old application workflow.
Pinned metadata readers and numerical primitives may be reused; bypass no historical version gate.
Verify functional sources and Pillow; explain only the 26 → 29 version literal in memory.
Never write or execute normalized bytes; check actual loaded module paths.

**Frozen calculation.** Same S16 residual, S19 rho adapter, TRF/BVLS, steps, bounds, tolerances and historical budgets.
Restart each cell from original reference nuisance values, never a neighbour or refitted zero.
Levels 1 to 4, reference then witness role, groups 00 then 01; increasing outer dx and inner dy order.
For each level and role: two bilateral zeros, then 48 cells after both checks pass.
Reconstruct Q0 and compare zero costs at the historical 1e-6 marker, including equality and decreases.
Keep repetitions identified by S24; they are not new independent observations.
At most 400 fictional fits and 16 native decodes, one per phase; no extra initial or real fit.
The native S1 reader remains unchanged, without demosaicing, flipping, interpolation or pixel changes.
Preserve backgrounds, weights, masks, guides, centres, parameters, covariances and historical decisions.
No new covariance, selected best cell, fitted correlation or locality boundary.

**Fixed interface.**
`zero PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --output OUT`.
`profile PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --zero ZERO --output OUT`.
`summarize PROTOCOL --expected-protocol-sha HEX --runs RUNS --output OUT`.
Phases use fresh directories `RUNS/level-N/ROLE/zero`, then `profile`.
JSON products and seals link the exact level, role, protocol, sources, zeros and cells.
Summary reads JSON only, with no numerical package, image or new model.
Retain all 400 states: computed, blocked, interrupted or unprocessed with reasons; never invent zero.
Stop the selected workflow on the first gate failure or incident; launch no following phases.
Code 0 means verified complete output; code 2 signals a boundary or incomplete output, without implied scientific qualification.
Retain partial calls, unknowns and errors; invalidate any output after late input or source changes.
Do not change sources or recipe after the selected workflow begins to obtain a success.

**Assignments and completion criteria.**

- [x] TS2D25-01 — Coordinator: published bilingual plan, fixed fictional selection and measured resources, unchanged hashes and protocol.
- [x] TS2D25-02 — Science agent: only `examples/run_small_displacement_trial.py`, GPL notice and FR/EN comments/docstrings.
- [x] TS2D25-03 — Verification agent: only `tests/test_small_displacement_executor.py`, fictional tests, real-data barriers and private JSON reviews.
- [x] TS2D25-04 — Documentation agent: `docs/VERIFIER-EXECUTEUR-PETITS-PAS-T1.md`, English mirror, FR/EN chapter 94, described SVG.
- [x] TS2D25-05 — Coordinator: version 0.17.0-alpha.29 / 0.17.0a29, published source, clean copy and monitored fictional phases.
- [x] TS2D25-06 — Coordinator: verified outcome, candidate answer, illustrated FR/EN MD, privacy, publication and PR.

**Scientific status.** The journal retains three plausible associations with known satellites, unconfirmed; no new discovery announced.
S23/S24 searched for no new passage; these diagnostics create no additional candidates.
This stage approaches a limited photo trial without guaranteeing new asteroids, comets or satellites.
A complete search still requires its own passage criteria, checkable results and measurement qualification.

Local C: copies only; no USB, D:, catalogue or analysis network; protocols and new real details private.
Preserve all 93 chapters and historical sources, thresholds, results and refusals.
Each phase: 600 seconds, peak < 4 GiB, free RAM > 1 GiB and free C: > 3 GiB, monitored on the actual process.
Collect each completion before its dependent phase; alter no historical report or tag, create no release.
The command stays experimental outside `gar`; DITA manual unchanged if the installed interface stays identical.
Apply writing standards without invented conformity, comprehension or beginner trials.
Check quota between phases; stop at the first safe point at 50% remaining without artificial consumption.

**Outcome of 23 December 2026 — S25 BLOCKED, `0.17.0-alpha.29`.**
Plans `d36dcf4` / `528ef29`, then sources `b0a404f`, published and verified before dependent stages.
The clean copy contains 857 Git files; 16 public FITS are excluded before reading their contents.
All 44 tests with doubles pass; they had not exercised the native S16 grid domain.
Both first-role zeros pass; the first profile stops on an offset outside that primitive's domain.
The verified ledger retains 400 states: three computed, one interrupted, 46 unprocessed and 350 blocked.
Four fit calls are attempted; one is refused before residuals and optimization. Two fictional decodes are retained.
The known subtotal is 62 residual calls; the producer total remains unknown, never replaced by zero.
Profile and summary exit code 2 are retained; a complete summary does not complete execution.
S16's domain is fixed at [-0.5,-0.25,0,0.25,0.5]; the new value -0.125 is refused.
This is an integration incompatibility, without evidence of physical failure of the Seestar S50 or smaller offsets.
No following phase, source edit, retry, GRID change or gate bypass occurred.
Both internal reviews confirm the stop and limits; no external scientific validation is claimed.
The executor is not ready for photos; the 400-fit fictional workflow is not validated.
The guide and chapter 94 are illustrated in FR/EN; all 93 preceding chapters are preserved.
Historical thresholds, engines, references, protocol and refusals remain unchanged; no new candidate is produced.
The journal retains its three plausible associations with known satellites, unconfirmed.

- [x] TS2D25-07 — Future stage: define a primitive for the smaller-offset domain using the same mathematics and a new contract.
  R37 review : [R37-H001 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h001).
  Publish its plan before code; add a true-domain test and preserve S25 files and its stop.
  Do not change the historical S16 grid or gate; start no real photo trial without a separate mandate.

## T1-S2D-24 — prepare a smaller-displacement trial

**Mandate of 23 December 2026.** Prepare a protocol from local reports without executing another image trial.
Publish and verify this plan before code; publish sources before selected preparation runs.

**Testable hypothesis.** Later examine how profiles approach, or fail to approach, their local reference as offsets decrease.
A descriptive difference establishes no cause of refusals, correct covariance or instrumental precision.
Retain all four S22/S23 problems, groups, references, centres, backgrounds, weights, masks, bounds and historical decisions.

**Grids fixed before new costs.** Scale all S22 offsets by 1/2, 1/4, 1/8 and 1/16, in that order.
Steps become 0.125, 0.0625, 0.03125 and 0.015625 pixel; retain five positions per axis and all signs.
Each level contains 100 states: two roles, two groups and 25 cells each.
The protocol describes 400 future states, including 16 zeros and 384 nonzeros; none is executed now.
Explicitly identify positions repeated across levels without calling them independent or new observations.
Select no direction or value based on agreement with GN.

**JSON-only preparation.** New standard-library reader `examples/prepare_small_displacement_trial.py`.
Command `prepare ANALYSIS --expected-analysis-sha HEX --output OUT` uses complete S23 analysis and its pinned JSON inputs.
Validate schema, integrity, provenance, 100 states, roles, groups, grid and classes; read JSON references, never their images.
Load no historical driver, engine, FITS reader or numerical library.
Retain unknowns and historical prerequisites; reject substitutions and incomplete ledgers.
Compute only proposed offsets and inherited descriptors, scaled by the declared factor.
Scale GN prediction by the squared factor; this is an algebraic forecast, not a new measurement.
All new observed values and observed/predicted ratios remain unknown with reason `not_executed`.
No covariance inversion, optimization, PRF evaluation, gradient, correlation or new locality threshold.

**Contract for a separate future trial, not authorized by this preparation.**
Restart from original nuisance parameters for each cell, without neighbouring starts or a refitted zero.
Retain S16 residuals, the S19 rho adapter, TRF/BVLS, tolerances, budgets and historical parameters.
Plan a two-group zero phase for each level and role, then 48 other cells after successful gates.
Reconstruct Q0 and check both zeros bilaterally at the historical 1e-6 marker, including equality.
A decrease outside that marker also blocks further cells; retain reasons without tuning, another witness or scientific retry.
Plan at most 400 new fits and 16 native decodes, one per phase, if a future mandate authorizes them.
This budget retains repetitions to check execution; it does not claim 400 distinct positions.
Historical drivers retain their restrictions; a separate future executor requires a new published plan before code.
Forecasts do not establish measurement qualification or success of this future trial.

**Products and limits.** `protocol.json`, FR/EN `report.md` and `grids.svg`, in a new directory.
`execution_authorized` stays false; all fit, decode, PRF and gradient counters stay zero.
Code 0 means a complete verified protocol; code 2 means an error or incomplete output.
Check inputs and source after publication; invalidate output after a late change.
A future outcome must retain all states, individual relative costs, prerequisites, stopping conditions and bounds without selecting a best cell.
An unknown ratio stays unknown; S24 defines no new quadratic domain or admission threshold.

**Assignments and completion criteria.**

- [x] TS2D24-01 — Coordinator: published FR/EN plan, fixed JSON selection and private hashes.
- [x] TS2D24-02 — Science agent: only `examples/prepare_small_displacement_trial.py`, GPL notice and FR/EN comments/docstrings.
- [x] TS2D24-03 — Verification agent: only `tests/test_small_displacement_trial.py`, fictional cases, unknowns, duplicates, late integrity and private reviews.
- [x] TS2D24-04 — Documentation agent: `docs/PREPARER-PETITS-DEPLACEMENTS-T1.md`, English mirror, FR/EN chapter 93, described `docs/images/petits-deplacements-t1.svg`.
- [x] TS2D24-05 — Coordinator: clean tests, published source, monitored fictional then real preparation, outcome and SemVer 0.17.0-alpha.28 / 0.17.0a28.
- [x] TS2D24-06 — Coordinator: reviews, privacy, MD and illustrated FR/EN tutorial, publication and PR integration.

Preserve 92 chapters and all historical sources/measurements; publish no new real data.
Local C: copies only; no USB, D:, catalogue or analysis network; new real details and protocols stay private.
Per-phase budget: 600 seconds, peak < 4 GiB, free RAM > 1 GiB, free C: > 3 GiB; monitor the actual process.
Collect each completion before its dependent phase. No image analysis, general search, new `gar` command, tag or release.
Apply writing rules; claim no overall conformity, measured comprehension or beginner trial.
Check quota between stages; stop at the first safe point at 50% remaining without artificial consumption.

**Verified outcome of 23 December 2026 — `0.17.0-alpha.28`.**
Plan `e8c70c1`, then sources `bf079a7`, published and verified before their dependent stages.
The clean copy contains 852 Git files; 16 public FITS are excluded before reading their contents.
All 36 clean tests pass after coverage and checks were strengthened before selected preparation.
Reading does not retain all large JSON objects at once; hashes remain checked.
The fictional case proposes 400 future states: 16 zeros and 384 other cells.
It contains 292 distinct keys (role, group, dx, dy), 73 per problem, and 108 repeated occurrences.
These are neither 292 observed celestial positions nor independent observations.
New observed values and their ratios remain unknown with reason `not_executed`.
Fictional and real protocols are prepared; their future execution remains unauthorized.
New real protocols, forecasts and details stay private; internal reviews report no blocker.
Those reviews do not constitute external scientific validation.
No new fit, decode, PRF, gradient or covariance; no image or numerical library loaded.
The guide and chapter 93 are illustrated in FR/EN; all 92 earlier chapters retain their bytes.
Historical sources, thresholds, centres, references and refusals remain preserved.
A further mandate and a new separate executor would be needed to run the prepared trial.

## T1-S2D-23 — describe displacement scales from reports

**Continuation mandate of 23 December 2026.** Prepare the locality hypothesis after S22 without another image read.
Publish this plan before code, then publish and verify sources before selected analysis.

**Question.** Does the fixed grid represent the same distances relative to each of the four problems' own references?
This known exploratory comparison does not establish a cause of refusals.

**JSON-only contract.** Read S22 fictional then real plans and comparisons with explicit expected hashes.
Check schemas, states, roles, groups, grid, shared sources and retained JSON hashes before computation.
Check cited summaries and their cells against pairs; reject substitution or incomplete output.
Load no historical driver or engine; bypass no historical version gate.
Retain all 50 pairs and 100 states in each comparison without favourable ranking or selection.
For each state, retain offsets, individual relative cost, bounds, diagnostics and historical prerequisites.
Describe three scales: native distance; displacement relative to axis widths; formal distance sqrt(prediction_GN/I).
The last uses only the retained prediction and inflation I; compute or invert no covariance.
If data are missing or prerequisites fail, retain an unknown with its reason, never an invented zero.
Observed/predicted ratio stays unknown at the centre or when prediction is not strictly positive.
Describe the same grid-fixed squared radii: 0, 0.0625, 0.125, 0.25, 0.3125, 0.5 square pixels.
No new locality cutoff, fitted correlation, new grid, selected centre, fit, gradient or PRF evaluation.
A formal distance is neither a probability nor validated instrumental uncertainty.

**Outputs.** `analysis.json`, FR/EN `report.md` and `scales.svg`, in a new directory.
Separate command `analyze PLAN --expected-plan-sha HEX --comparison FILE --expected-comparison-sha HEX --output OUT`.
Code 0: complete verified ledger; code 2: error or incomplete output, never implied scientific success.
Recheck inputs and driver after publication; invalidate output after a late change.

**Assignments and completion criteria.**

- [x] TS2D23-01 — Coordinator: bilingual plan, verified publication and private hashes before analysis.
- [x] TS2D23-02 — Science agent: `examples/describe_stellar_locality.py`, standard library, GPL notice and FR/EN comments.
- [x] TS2D23-03 — Verification agent: `tests/test_stellar_locality.py`, fictional inputs, errors, unknowns, late integrity and private JSON review.
- [x] TS2D23-04 — Documentation agent: `docs/DECRIRE-ECHELLES-T1.md`, English mirror, FR/EN chapter 92, described SVG diagram.
- [x] TS2D23-05 — Coordinator: clean tests, sources published before fictional and real analyses, no FITS read or numerical import.
- [x] TS2D23-06 — Coordinator: private outcome, generic public real status, SemVer 0.17.0-alpha.27 / 0.17.0a27, verified MD and PR.

Preserve all 91 preceding chapters, historical engines, parameters, thresholds, results, covariances and refusals.
Local C: copies only; no USB, D:, catalogue or analysis network. New real outcomes stay private.
Monitor each process: 600 seconds, peak below 4 GiB, free RAM above 1 GiB, free C: above 3 GiB.
Collect each phase's completion before its dependent phase. This preparation authorizes no new image analysis or general search.
Publish only fictional examples, generic real status and limits; invent no conformity or beginner trial.
Check quota between phases; stop at the first safe point at 50% remaining, without artificial consumption.

**Verified outcome of 23 December 2026 — `0.17.0-alpha.27`.**
Plan `13bbdc8`, then sources `d4e573d`, published and verified before their dependent stages.
The clean copy contains 847 Git files; 16 public FITS are excluded before reading their contents.
All 43 tests pass on the first run and in the clean copy.
The fictional example retains 100 states, 50 pairs and 24 predeclared classes.
It retains 96 known ratios and four unknown central ratios, with explicit reasons.
Fictional and real analyses are complete; new real details remain private.
Internal reviews report no software blocker; they do not constitute external scientific validation.
No new fit, pixel, gradient, PRF or covariance; no historical engine execution or numerical import.
The guide and chapter 92 are illustrated in FR/EN; all 91 preceding chapters are preserved.
Historical sources, parameters, thresholds, covariances and decisions remain unchanged.
This descriptive preparation establishes no single cause or instrumental precision.
Any smaller-displacement trial requires a separate prior protocol; no general processing is started.

## T1-S2D-22 — compare refusals with a historically accepted control

**Mandate of 22 December 2026.** Compare within the same local copy, without USB; publish and verify this plan before code.
Start from PR #67, version 0.17.0-alpha.25; preserve refusals and S21 results.

**Selection before computation.** Read D10 profiles in recorded order, without new ranking by brightness or outcome.
Choose the first whose primaries have `accepted=True` / `status accepted` in groups 00 and 01.
The private manifest fixes this control, its guide and both baselines before any new FITS access or optimization.
Retain the two S21 refusals as references without rerunning them or renaming them accepted.
Same frame, copy, groups and grid; each source retains its own historical pixels, guide, mask, background and weights.
Accepted means admitted by historical rules, not a true position or instrumental qualification.

**New contract.** Add `examples/compare_accepted_stellar_witness.py`, without changing S15/S16/S19/S20/S21 or functional `gar` code.
Reuse only compatible numerical primitives and metadata readers; do not bypass S21 gates restricted to refused cases.
No change to parent globals, historical status, threshold, bound, step, covariance, weighting or pixel selection.
Explain current functional proof 26 and historical versions 15 / 25 only in memory through `S15._version_proof`.
Never write or execute normalized bytes; check actual loaded `gar` / Pillow paths.
Verify S21 source and JSON, D10 inventory, copy reference and control selection before pixels.
Old receipts retain their dates and scope without requalification; fixed-version sources are not modified.

**Bounded real trial.** Two bilateral zeros, then 48 control cells: maximum 50 new fits.
Grid 5 × 5: [-0.5,-0.25,0,0.25,0.5] pixels, order 00 then 01, increasing outer dx then inner dy.
Restart from each baseline's original nuisance parameters; no neighbour start, reoptimized zero or best position selected.
Same S16 residual and S19 rho adapter: absolute rho step 1e-4, historical log rules, SciPy sign/bounds and six actual calls/Jacobian.
TRF/BVLS, tolerances, budgets, model and historical degrees of freedom remain unchanged.
Reconstruct Q0, then check zero cost: abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6, equality included, in both directions.
A decrease beyond the marker also blocks 48 cells; retain boundary, diagnostics and reasons without another setting or retry.
One native copy decode per real phase, two in total; no other FITS, archive, query or D: write.

**Private explanatory views.** During control-zero decoding, retain native values for four baselines: two refused and two control baselines.
Produce data/fixed-model/residual views from these baselines, with at most four additional fixed PRF evaluations and no new fit.
Use historical PRF/design primitives and each source's own backgrounds/proxies; retain parity, mask and native coordinates.
No demosaicing, flipping, interpolation or change to analysis pixels.
Render only these retained values without rereading FITS; use identical deterministic display scales across compared cases.
Distinguish display transformations from scientific computation; unavailable information stays explicit.
Real views, numerical details and reports remain private; no new real image is published.

**Compare without an early conclusion.** Reuse fifty refused S21 states and new control states, paired by group/offset.
Keep Q0 and Cc specific to each baseline; separate fixed Q, initial projection and refitted shape.
Compare profiles, residuals, active bounds, diagnostics and local GN only where prerequisites exist.
Do not compare absolute costs directly as though brightness, backgrounds and noise were identical.
Shared behaviour would suggest a common limitation; a difference would suggest these sources, without establishing a single cause.
No new covariance, absolute precision, probability, identity, readmission or performance generalization.
A failed gate retains unknown pairs, never fabricated zeros or concealed partial validation.

**Demonstration and phases.** Generate a separate fictional image with two regions, four actually computed baselines and its own receipt.
Do not fabricate historical D10/S21 receipts or force accepted/refused decisions in the demonstration.
Compare two fictional regions without claiming to reproduce real refusals; maximum 100 fictional cells plus four initial fits.
JSON-only preparation; zero/profile/summarize phases separated by role, followed by pure JSON comparison.
On real data, the reference role runs no fit: it requires already retained S21 receipts.
Incomplete results or a boundary return code `2` with computed/pending/blocked states; code `0` means complete ledger, not qualification.
Off-selection fictional tests: deterministic choice, no real FITS before gates, provenance 26 → 15 / 25, unchanged roles/statuses.
Test seals, improved boundaries, missing diagnostics, invalidated late publication, maximum two decodes and views without another fit.
Publish/seal source, tests and environment before trials; no adaptation after reserved execution starts.

**Assignments.**

- [x] TS2D22-01 — Coordinator: private selection, FR/EN plan, hashes, resources and verified publication.
- [x] TS2D22-02 — Scientific agent: only `examples/compare_accepted_stellar_witness.py`, GPL notice and useful FR/EN explanations.
- [x] TS2D22-03 — Verification agent: only `tests/test_accepted_stellar_witness.py`, fictional fixtures, reviews and private evidence.
- [x] TS2D22-04 — Documentation agent: `docs/COMPARER-TEMOIN-ACCEPTE-T1.md`, English mirror, chapter 91 FR/EN, described `docs/images/temoin-accepte-t1.svg`.
- [x] TS2D22-05 — Coordinator: SemVer `0.17.0-alpha.26` / `0.17.0a26`, clean copy without FITS, sequentially monitored demonstration then real trial.
- [x] TS2D22-06 — Coordinator: private comparative outcome, generic public status, illustrated FR/EN MD/tutorial, publication and PR after review.

Preserve 90 chapters; follow writing rules and keep public examples entirely fictional.
Monitor the actual PID: 600 seconds per phase, with peak < 4 GiB.
Keep free RAM > 1 GiB and free C: > 3 GiB; prepare parents before launch.
Only general real-comparison status and limits may be published; no new real numerical detail or medium.
No new gar command, tag or release; DITA manual stays unchanged if gar CLI stays unchanged.
Check quota between steps and stop at a safe point with 50% remaining, without artificial consumption.

**Planned interface before code.**
`demo --output OUT`.
`prepare MANIFEST --expected-manifest-sha HEX [--s21-plan PLAN --expected-s21-plan-sha HEX --s21-summary SUMMARY --expected-s21-summary-sha HEX] --output OUT`.
The four S21 options are required for real data and absent for the demonstration.
`zero PLAN --expected-plan-sha HEX --role reference|witness --output OUT`.
`profile PLAN --expected-plan-sha HEX --role reference|witness --zero ZERO --output OUT`.
`summarize PLAN --expected-plan-sha HEX --role reference|witness --zero ZERO [--profile PROFILE] --output OUT`.
`compare PLAN --expected-plan-sha HEX --reference SUMMARY --witness SUMMARY --output OUT`.
For real data, reference zero/profile commands are refused before pixels; reference summarize only reads existing S21 receipts.
Comparison checks hashes, plans, roles, references and sealed phases of both summaries before comparing.
Choose no new option or setting based on results.

**Verified report of 22 December 2026 — `0.17.0-alpha.26`.**
Plan `461981e` and sources `ac17aee` were published and verified before their dependent stages.
The clean copy contains 842 Git files; 16 public FITS were excluded before reading their contents.
All 28 clean tests pass; three initial fixture errors and their pre-trial corrections remain recorded.
The demonstration computes four initial references and one hundred fictional cells, matched in fifty pairs.
Its four references are accepted without forced status; it does not reproduce the real refusals.
Its four gates pass, without active bounds; the 96 nonzero differences are positive.
A fictional summary started before final profile collection; both outputs are valid and their seals were checked again.
The log retains this incident; no extra fit, decode or scientific trial was started.
The bounded real comparison is complete; old refusals and new real details remain preserved and private.
Two internal receipt reviews find no software blocker; they do not constitute independent scientific validation.
The phases meet observed budgets; Python guards do not provide complete operating-system isolation.
The FR/EN guide and chapter 91 are illustrated; all 90 earlier chapters retain their bytes.
No absolute precision, single cause, real admission or general performance is qualified.
The next stage requires a testable hypothesis and a new plan; no general processing is started.

## T1-S2D-21 — H2 trial limited to the two historical real primaries

**Mandate of 21 December 2026.** Explicitly authorized trial on local copies only, without USB.
Publish and verify this plan before any code; start from PR #66, version 0.17.0-alpha.24.

**Selection.** Reuse exactly the private S15 manifest and its two primaries, their D10 baselines and their single local FITS copy.
No other file, group, variant, guide or session; no archive traversal, catalogue, astronomical network or D: write.
Verify manifest, S15 report, D10 history, copy and source through hashes; keep real paths and numerical details private.
Preparation reads JSON only; no FITS opening or hashing before its gates.
Preserve historical engines, thresholds, results, centres, weights, masks, medians, proxies and covariance.

**Computation.** Add driver `examples/profile_real_stellar_rho.py`, without changing S15/S16/S19/S20, D7 or PRF.
Reuse the exact pinned S16 residual and S19 rho adapter in a copied engine namespace.
Same nominal rho step 1e-4, historical log rules, SciPy sign and bound adjustments, six actual residual calls per Jacobian.
Original baseline start for every cell; never a fitted zero or neighbouring cell.
Two bilateral zeros precede 48 cells.
Each primary uses grid 5 × 5 [-0.5,-0.25,0,0.25,0.5] pixels; maximum 50 real fits.
Compare reconstructed Q and zero Q with historical Q0: abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6, equality included.
A decrease beyond the marker also blocks all 48 cells; retain signed costs, diagnostics, reasons and unprocessed states.
Do not replace Q0, Cc or I=max(1,Q0/(N-9)), or readmit historical refused measurements.
A gate failure closes this trial without scientific correction, another step or repeated fits.
Retain ordinary numerical failures; a data, source, cache or resource incident stops the phase.
Reuse GN only where historical prerequisites are established; otherwise unknown, without fabricated zero or covariance.
These exploratory surfaces certify neither a minimum, exact position, displacement nor physical cause.

**Reader and version.** Reuse unchanged native S1 primitives and S15 context: BSCALE/BZERO once, global native coordinates.
No demosaicing, flipping or resampling. At most one FITS decompression/decoding per real phase, two in total.
Do not call historical D10 or S15 gates frozen to an older version by bypassing them.
Build a current functional-provenance proof; explain only the version literal through the pure S15 function.
Never write or execute normalized bytes; verify effective module paths, libraries and pinned additional imports.
Old receipts keep their dates and are not requalified; any other functional change blocks before pixels.

**Phases.** `prepare` fixes the two problems and checks S15/S20 evidence and their JSON lineage.
`zero` reads one authorized copy, runs and seals both reproductions. `profile` requires that seal before 48 other cells.
`summarize` reads receipts using standard libraries only; retain fifty states or the blocking boundary.
Incomplete output returns `2` and retains reasons; code `0` means a complete ledger, not scientific qualification.
`demo` provides a separate fictional experiment with actual computed baselines, without a fabricated D10 receipt or public real image.
Fictional tests and demonstration precede real trials: reader, provenance/version, seals, bilateral gate and ordering before pixels.
Tests cover failures/missing diagnostics, improved zero beyond marker, 48 blocked cells, incomplete outputs and summary without an engine.
Publish/seal source and tests before any selected trial; no adaptation after it starts.

**Assignments.**

- [x] TS2D21-01 — Coordinator: plan, private JSON selection, pins, resources and verified publication.
- [x] TS2D21-02 — Scientific agent: only `examples/profile_real_stellar_rho.py`, GPL and useful FR/EN comments/docstrings.
- [x] TS2D21-03 — Verification agent: only `tests/test_real_stellar_rho.py`, fictional fixtures and private evidence.
- [x] TS2D21-04 — Documentation agent: `docs/ESSAYER-PROFIL-RHO-REEL-T1.md`, English mirror, chapter 90 FR/EN, described conceptual `docs/images/profil-rho-reel-t1.svg`.
- [x] TS2D21-05 — Coordinator: SemVer `0.17.0-alpha.25` / `0.17.0a25`, sealed environment/source, clean copy, sequential monitored phases.
- [x] TS2D21-06 — Coordinator: review, private outcome, illustrated FR/EN MD/tutorial, publication and PR; no automatic tag or release.

Reserve 600 seconds per phase, with peak memory below 4 GiB.
Keep free RAM above 1 GiB and free C: above 3 GiB; monitor the actual PID.
Prepare output parents before the protected process without widening computation permissions.
Preserve 89 chapters; follow project writing rules and explicit limits. Only fictional tests and illustrations are public.
No new real numerical result or medium is public; public outcomes state only trial status and limits.
The DITA manual stays unchanged if no public gar command changes. Check quota between phases, safe stop at 50% remaining.

**Clarifications before code.** Require the exact historical order: groups 00 then 01, including the synthetic demonstration.
The S15 context retains its two backgrounds in that order; never recompute or assign a background to another group.
The summary also accepts a failed zero gate, distinguishing computed cells, a pending zero and 48 blocked cells.

**Planned interface.**
`prepare MANIFEST --expected-manifest-sha HEX --s15 REPORT --expected-s15-sha HEX --s20-plan PLAN --expected-s20-plan-sha HEX --s20-summary SUMMARY --expected-s20-summary-sha HEX --output OUT`.
`demo --output OUT` ; `zero PLAN --expected-plan-sha HEX --output OUT` ; `profile PLAN --expected-plan-sha HEX --zero ZERO --output OUT`.
`summarize PLAN --expected-plan-sha HEX --zero ZERO --profile PROFILE --output OUT`.
The profile can remain absent if the gate fails; fabricate no computed output or convergence.

**Synthetic generation clarification.** The demo command creates only the fictional FITS, receipt, manifest and two fitted baselines. The fifty fictional cells run later, once, through separately monitored prepare, zero, profile and summarize phases. Generation reads no selected S20 JSON.

**Outcome on 21 December 2026.** Plan published as `dbd16e0`, clarification `0390b79`, then source/tests frozen as `de6b7ed` before trials.
The clean copy passes 28 tests after fixture and JSON-publisher corrections, before reading any selected real image.
The fictional demonstration retains 50 computed cells, 50 complete diagnostics, 1,487 residuals and 198 Jacobians.
Its two references are actually fitted; no fake D10 report or true centre supplies the answer.
The limited real trial is complete after its prerequisite gates; new real reports, numbers, images and paths stay private.
Phases respect guards and budgets; source, thresholds, centres, initial coefficients and historical results remain preserved.
This diagnostic readmits no measurement and qualifies no global minimum, covariance, motion, identity or instrumental precision.
Illustrated FR/EN tutorial90 preserves 89 chapters; version 0.17.0-alpha.25 / 0.17.0a25, reviewed and integrated through a PR.
No USB, catalogue, new gar command, tag or release. Public fictional data and limitations remain explicit.

## T1-S2D-20 — map the fictional centre with the separate rho profile

**Outcome on 21 December 2026 — computations complete.** Four batches and the summary finish with code 0.
The retained 16 zeros plus 384 other cells produce 400 computed states, 400 complete diagnostics and 14,548 residual calls.
New phases use launcher v2 without triggering guards; the historical first stop stays separately preserved.
Paired S16 comparison: 19 lower costs beyond the marker, 381 agreements, no increase or failure.
All 384 nonzero Q−Q0 differences remain positive; sixteen central differences stay within the two-sided marker.
All 400 Gauss–Newton predictions are available as local references, without an exact Hessian or certified new minimum.
The frozen code retains its 14 clean tests after completing one fixture; historical thresholds and engines remain unchanged.
Illustrated FR/EN tutorials are updated; review then integrate PR #66, without tag or release.
This known fictional domain does not qualify real measurements; no FITS, USB, truth or catalogue accessed.

Baseline: PR #65, commit `eeaa38d`, version `0.17.0-alpha.23`.
**Purpose.** Examine the sixteen fictional H2 surfaces with the S19 rho rule, without another setting change.
S19 shows that nineteen old solutions are not global within this model.
Historical warnings remain retained; the new solutions are not certified minima.
This stage reuses the known S16 domain. It is neither a fresh bank nor a generalization.
Priority: understand H2 limits before any real-data preparation; no real data are involved here.

**Frozen selection.** Reuse the S16 plan and comparison, their H14 lineage and the complete S19 receipts.
Retain the four local fictional images: c0-r0, c0-noiseless, c7-r0, c7-noiseless.
Retain sixteen baselines, groups, guides, native pixels, mask, median, proxy, weights, window and radius.
Retain grid [-0.5,-0.25,0,0.25,0.5] in pixels, ordered by group, then increasing outer dx and increasing inner dy.
The sixteen zeros precede four batches of 96 nonzero cells; they are included in the maximum 400 fits.
Each cell restarts from its baseline's original nuisance parameters, never from the fitted zero or a neighbouring cell.
No new image, generation, truth read or hash, FITS, USB, astronomical query or D: write.

**Retained mechanism.** Add `examples/profile_stellar_rho_information.py`, without modifying S16 or S19 sources.
Pin S19 SHA b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0 and its full lineage.
Use its exact rho_absolute adapter in a copied engine namespace supplied to the unchanged S16 function.
No parent global, historical argument, threshold, old result, recipe or covariance changes.
Keep both historical log rules, rho magnitude 1e-4, SciPy sign, bounds and six real calls per Jacobian.
The per-fit cache supplies only f0 actually evaluated at the same float64 point; no call is implicitly removed or added.
TRF, BVLS, model, tolerances and budgets stay as in S16/S19.
Retain available diagnostics, including nonconvergence, missing fields, bounds and reasons; invent no success.
A mechanism change requires new controls before the 400 cells, never a silent adaptation.

**Two-sided gate for sixteen zeros.** Check reconstructed Q at historical coefficients and final zero Q against historical Q0.
Use abs(Qa-Qb)/max(1,abs(Qa),abs(Qb)) <= 1e-6, including equality, in both directions.
The floor of 1 concerns low costs; this marker is not instrumental precision.
Retain Q0, reconstructed Q, fixed Q, initial projection Q, final Q, signed differences, states and diagnostics.
A decrease beyond the marker also fails the gate; retain its value without adopting a new baseline.
A failure or incident blocks all 384 cells with reasons; retain completed and untreated zeros.
Seal all sixteen reproductions before any nonzero cell; substitute neither Q0, Cc nor factor I.

**Separate phases.** Prepare from pinned JSON only, after checking sources, selection, all 400 old results and S19 evidence.
`zero` runs the gate; `profile` accepts one image index 0..3 and requires the global seal.
`summarize` rereads only sealed receipts, without a numerical engine or pixels.
Use a fresh folder for every output; an incomplete product returns a failure code and retains its evidence.
Retain ordinary numerical failures; a source, data, cache or resource incident stops the phase.
Remaining cells retain their reason, without retry, another start, fallback step or favourable-case selection.

**Descriptive outcome.** Retain all 400 states and differences paired with S16, using the same identifiers.
Distinguish fixed Q, initial linear projection and final Q; do not confuse their decreases.
Reuse only the local S16 Gauss–Newton prediction where its prerequisites are established; otherwise, mark unknown.
Keep historical Q0, marginal block Cc and I=max(1,Q0/(N-9)), without a new covariance or probability.
Surfaces remain conditional on recorded stopping conditions; no global minimum, best position, admission or physical cause is certified.
Real H2 and the broad search remain deferred; any generalization requires a new bank declared before analysis.

**Assignments and criteria.** Publish and verify this plan before code.

- [x] TS2D20-01 — Coordinator: JSON selection, pins, budgets, plan publication and verification.
- [x] TS2D20-02 — Scientific agent: only `examples/profile_stellar_rho_information.py`, GPL and useful FR/EN explanations.
- [x] TS2D20-03 — Verification agent: only `tests/test_stellar_rho_information.py`, fixtures outside selection, two-sided gate and retained failures.
- [x] TS2D20-04 — Documentation agent: `docs/CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md`, English mirror, chapter 89 FR/EN and described `docs/images/carte-centre-rho-t1.svg`.
- [x] TS2D20-05 — Coordinator: published freeze, clean copy without FITS, tests then sequential phases, review and private evidence.
- [x] TS2D20-06 — Coordinator: FR/EN MD, version 0.17.0-alpha.24 / 0.17.0a24, publication and PR after review.

Preserve the previous 88 chapters; follow writing rules and distinguish conceptual illustration from measured results.
Add no gar command, tag or release; the DITA manual stays unchanged if the public CLI stays identical.
Monitor the real process: 600 seconds per phase, peak below 4 GiB, free RAM above 1 GiB.
Keep over 3 GiB free on C:; check each phase ends before the next.
Check quota between stages; stop at the first safe point with 50% remaining, without artificial consumption.

**Fixed experimental interface.**
`prepare S16_PLAN --expected-plan-sha HEX --comparison S16_COMPARISON --expected-comparison-sha HEX --s19-plan S19_PLAN --expected-s19-plan-sha HEX --intervention S19_INTERVENTION --expected-intervention-sha HEX --output OUT`.
`zero PLAN --expected-plan-sha HEX --output OUT`.
`profile PLAN --expected-plan-sha HEX --zero ZERO --image-index 0..3 --output OUT`.
`summarize PLAN --expected-plan-sha HEX --zero ZERO --profiles I0 I1 I2 I3 --output OUT`.
Also verify the S19 plan, twenty sealed controls, twenty interventions and their lineage before pixels.
A complete summary returns 0 even with declared numerical failures; an incomplete gate or publication returns 2.
No old unvalidated result silently becomes a reference.

**Orchestration clarification before profiles.** All 16 zeros are complete and sealed.
The first `profile-i0` launch stops before pixels or fits: the guard refuses an unprepared output parent directory.
Keep that log, exit code 2 and its single write refusal; no nonzero cell was computed.
The coordinator prepares only the explicitly planned local output parent, without widening worker write permissions.
A separate private launcher and published freeze revision will use fresh logs; old execution helpers remain unchanged.
Source, settings, inputs, budgets and sixteen zeros stay unchanged; no scientific fit is repeated.
Check quota before resuming; if the limit is reached, publish this checkpoint without starting the 384 cells.

**S20 checkpoint, 17 December 2026.** Source and tests are frozen at commit `9ceeee5`.
The clean copy passes 14 tests after adding a missing fixture field, without changing scientific code.
The initial pass had eight passes and six errors from one fixture; the six targeted tests then pass.
Preparation and sixteen zeros finish with code 0: 256 residuals, sixteen complete diagnostics and two-sided agreement.
The largest normalized zero difference is about `1.4390475e-10`, below the `1e-6` marker.
The first batch stops with code 2 before pixels or fits while creating its unprepared output parent.
This coordination error and its log remain preserved; no nonzero cell was computed or repeated.
The parent is prepared and a separate private launcher is sealed after clarification `20f7ec5`, without widening worker permissions.
The corrected launcher was not executed: the counter reached 50% remaining at this safe point.
The 384 cells and summary remain unexecuted; each cell retains its reason in the private recovery ledger.
The [illustrated guide](docs/en/CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) separates verified operations from commands still planned.
Version `0.17.0-alpha.24` remains on a working branch with a draft pull request; `main` retains `0.17.0-alpha.23`.
Tasks 05 and 06 stay open; no complete map, generalization, new covariance or real qualification is claimed.

**Resumption on 21 December 2026.** Resume four batches and summary with the already sealed v2 launcher. Verify source, environment and evidence before launch. Preserve sixteen zeros and the first guard stop. Publish FR/EN outcomes after review; no new scientific rule or real data.

## T1-S2D-19 — change only the rho step in a separate trial

Continue useful autonomous work to the first safe point at 50% remaining quota.
Baseline: PR #64 (`c5b7c16`), version `0.17.0-alpha.22`. Publish/check this plan before code.
S18 reproduces historical derivatives and shows a rho-step contrast in nineteen known fictional cases.
That does not establish the stopping cause. Test a bounded intervention without changing historical sources or recipes.
Keep S17/S18's twenty IDs, order and three local fictional images; select no new point.
This explains known cases; it is not independent reserved validation or a general-performance measurement.

**Scope.** Twenty adapter controls followed by twenty interventions: at most forty nuisance fits.
Both variants start from original S16 nuisances, never the control result or final S17 x.
Held centre, guide, window, radius, mask, parity, pixels, median, proxy, model, BVLS, bounds and tolerances stay fixed.
No free centre, best-point start, new covariance, threshold, readmission or historical-engine change.
No generation, new image, truth read/hash, FITS, real data, USB, catalogue or D: write.
Preserve historical measurements, 400 S16 cells, twenty S17 traces and S18 audit.

**Separate new profile.** Add only `examples/probe_stellar_rho_step.py`; preserve S16/H14/D7/PRF, S17 and S18.
Pin S16 `610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37`, S17 `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae` and S18 `e848c177aa184752cb21bda8d562c1d548eb5e5a1e56b41f14c0595717df8452`.
Pass unchanged S16 `_fit_profile_cell` a copied engine namespace; change no parent global.
Its `least_squares` relay forwards to the real original TRF with a separate callable Jacobian.
Wrap the TRF residual only to retain actually computed values, without changing values or suppressing calls.
Use a fresh cache per fit, only to supply a Jacobian's f0 at the exact same float64 point.
Missing/nonfinite/wrong-point f0 causes an incident; no implicit replacement evaluation.
Six stencil evaluations are real calls to the same residual; never substitute cached values for them.
Keep S16's usual initial preparation and final reevaluation unchanged.

**Adapter control.** Its callable uses three-point `approx_derivative`, relative step `1e-4`, real supplied f0 and historical bounds.
TRF arguments stay identical apart from callable form of the same Jacobian calculation and the read-only residual relay.
Verify six residual calls per Jacobian without another f0 calculation.
Reproduce twenty complete original S16 phase dictionaries: finite floats at `1e-10` relative tolerance, equality included.
Structure, types, integer counts, reasons, statuses and absences stay exact; no silent projection.
Write/seal the twenty-control global gate before intervention; mismatch blocks twenty interventions with its reason.
Keep control stopping traces separate; replace no historical field.

**Rho-only intervention.** Fix nominal absolute rho step to `1e-4` for this new test only.
This reuses the size already used by historical centred derivatives on rho; it is not a best step selected in S18.
Both log-width columns keep their exact historical relative-step rule.
Reuse pinned SciPy `1.18.1` to compute original relative steps; replace only rho's magnitude.
Preserve historical rho-step sign; at zero, keep pinned SciPy's sign convention.
Pass this mixed vector to three-point `approx_derivative`, with already-computed f0 and unchanged bounds.
Keep SciPy's central/one-sided bound adjustment and record actual points/floating separations.
No manual clipping, alternate size, outcome-based choice, different start or different model.
Keep `method=trf`, `x_scale=jac`, linear loss, `1e-8` tolerances, `max_nfev=300` and 4000-residual budget.
Record historical `diff_step` forwarded to TRF; the explicit callable defines the new mixed rule.
For each Jacobian, record point, used f0, requested/effective steps, six evaluated points and unchanged log-column rules.
Off-selection numerical comparisons must verify both historical columns at identical points.
Do not claim comparison with an unrecorded old Jacobian on a new trajectory.

**Commands and gates.** `prepare S18_PLAN --expected-plan-sha HEX --audit AUDIT --expected-audit-sha HEX --output OUT` reads JSON only.
Check S18 plan, complete audit, twenty reproduced bases/Jacobians, 80 absolute matrices and available S17/S16/H14 provenance.
Pin twenty problems, original results, original starts and three descriptors before pixels; no substitution.
`controls PLAN --expected-plan-sha HEX --output OUT` runs twenty controls and seals their complete reproduction.
`intervene PLAN --expected-plan-sha HEX --controls CONTROLS --output OUT` checks that seal before twenty interventions.
Both commands create fresh directories and retain twenty requested rows, failures and unprocessed reasons.
Do not discard treatment failures or replace them with another step; missing diagnostics stay explicit.
Keep available TRF results, including non-convergence, active bounds and evaluation limits; fabricate no success.
Check `residual_calls=2+nfev+6*njev` when fields exist, plus calls actually observed through the relay.
Stop on source/data/cache/resource incidents rather than continue from an uncertain state.

`summarize INTERVENTION --expected-intervention-sha HEX --output OUT` reads the final receipt only, using standard libraries.
Keep twenty pairs, costs, signed differences, bounds, statuses and available diagnostics without selecting a new position.
For finite costs, use H1's already-declared `1e-6` relative marker, equality included, separate from admission limits.
Classify decrease beyond marker, agreement within marker or increase; failures/missing fields stay separate and unknown.
Report all cases without probability, absolute accuracy, global minimum, new covariance or identification.
A lower cost at the same centre would counterexample the old global minimum in this model, not qualify an instrument.
Evidence remains conditional on a known-case intervention; generalization requires a new bank declared before analysis.
Defer real H2/general survey; adopt no corrective recipe automatically.

**Off-selection tests.** Use distinct fixtures/parameters; no selected fit before source/tests are published/frozen.
Test real f0 caching without hidden calls, missing/wrong-point refusals, log-column rules, rho signs/zero and bounds.
Check six calls/Jacobian, a small independent native control, unchanged parent, twentieth-case gate and retained failures.
Test nonconverged/missing diagnostics without replacing them with zero, and the two separate numerical markers.

- [x] TS2D19-01 — Coordinator: publish/check plan, JSON selection, pins and budgets.
- [x] TS2D19-02 — Scientific agent: only `examples/probe_stellar_rho_step.py`, GPL, useful FR/EN comments/docstrings and separate experimental contract.
- [x] TS2D19-03 — Verification agent: only `tests/test_stellar_rho_step.py`, off-selection controls and private evidence.
- [x] TS2D19-04 — Documentation agent: `docs/ESSAYER-PAS-RHO-T1.md`, `docs/en/` mirror, chapter 88 FR/EN and described `docs/images/pas-rho-t1.svg`. Preserve 87 chapters/writing rules and concise README.
- [x] TS2D19-05 — Coordinator: publish/freeze source/environment; clean copy without FITS, sequential tests/preparation/controls/intervention/summary. No tuning after reserved start.
- [x] TS2D19-06 — Coordinator: FR/EN outcomes/Markdown, SemVer `0.17.0-alpha.23` / `0.17.0a23`, review/publication/PR/clean copies. No added `gar` command, admission, tag or release.

Each phase: 600 seconds, peak memory below 4 GiB, free RAM above 1 GiB and free C: above 3 GiB.
Monitor the actual process; verify each completion before a dependent phase.
Code 0 means complete ledger, not every case converged or scientific validation; code 2 means failed gate/incident/incomplete output.
Preserve stderr before directories, then progress/failure and blocked work.
Additional nonlinear optimizer calls are only the forty planned maximum; no retry to consume quota or obtain improvement.

**S19 outcome, 17 December 2026.** Plan published as `5077441`, then source/tests frozen as `e1cbed4` before forty fits.
All 37 tests pass first, then in the clean source copy; no correction after testing.
Twenty fully identical historical results precede twenty interventions: 40 TRF calls and 1102 residual/BVLS calls.
Controls total 439 residuals and 24 Jacobians; treatments total 663 residuals and 89 Jacobians.
Nineteen known cases have lower costs beyond the `1e-6` relative marker; the control agrees within that marker.
No increase, failure, active bound or missing diagnostic; held centres and original starts stay unchanged.
All nineteen shape points move; twenty treatments stop through `ftol`, with `gtol` unmet.
The nineteen old solutions therefore are not global minima at their held centres.
This establishes neither new global minima nor a physical cause.
Five monitored phases finish with code 0 and no guard incident; no FITS, USB or truth read.
The [illustrated bilingual guide](docs/en/ESSAYER-PAS-RHO-T1.md) and chapter 88 preserve the limits and preceding 87 chapters.
Generalization requires a new bank declared before analysis; no real-data recipe or readmission is adopted.

## T1-S2D-18 — audit derivatives at twenty fixed points without TRF

Continue useful autonomous work to the first safe point at 50% remaining quota.
Baseline: PR #63 (`fa08b4c`), version `0.17.0-alpha.21`. Publish/check this plan before code.
Twenty S17 replays exactly match S16; nineteen stop through `xtol` without an accepted decrease.
Their nominal relative rho step is near `1e-15`; this observation establishes no cause.
Test derivative sensitivity without changing historical models, steps, solvers, thresholds or results.

**Fixed domain.** Retain S17's twenty IDs/order and three existing fictional bases.
Use each exact S17 `x`, including the control's final point.
Held centre, guide, radius, mask, sample selection, median, proxy, BVLS and historical parameters stay unchanged.
No nonlinear optimization, free centre, best-step selection, covariance, readmission or repaired recipe.
No generation, new image, truth read/hash, FITS, real data, USB, catalogue or D: write.
This known-case diagnostic is neither blind nor a general-performance measurement.

**Exact residual source.** Add `examples/audit_stellar_nuisance_derivatives.py`; preserve S16/H14/D7/PRF and S17.
Pin S16 SHA `610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37` and S17 SHA `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae`.
Pass S16 a copied engine namespace; only `least_squares` becomes a local interception.
It retains the residual closure/arguments and raises a private exception derived directly from `Exception`.
It is distinct from S16's four caught classes; the original optimizer is never called.
Fabricate no `OptimizeResult`, success, converged case or historical receipt.
S16 has already evaluated one fixed-coefficient PRF and one projected residual before interception.
Check arguments, bounds, initial nuisances and preparation objectives against retained fields without adding reevaluation.
Read but do not change pinned closure cells to retain coefficients, active bounds and counts.
A missing/changed closure stops the stage; no parallel residual implementation or fallback.
Prior clarification: S16 does not retain the first residual vector, already evaluated before interception.
For that call only, keep point, Q, coefficients, active bounds and count; declare the unretained vector with its reason.
The 32 post-capture calls provide their vectors; do not replay the first call or add PRF/BVLS instrumentation.

**Commands.** `prepare S17_PLAN --expected-plan-sha HEX --trace TRACE --expected-trace-sha HEX --output OUT` reads JSON only.
Check S17 plan, complete trace, twenty references and available S16/H14 provenance with hashes.
Pin twenty points, `fun` residuals, `jac` matrices, coefficients, contexts, three descriptors and parameters before pixels.
Preserve missing information and old states; requalify no historical receipt.

`audit PLAN --expected-plan-sha HEX --output OUT` reconstructs three contexts and captures twenty closures.
The captured S16 residual still solves positive response and three background terms through unchanged BVLS at each call.
Evaluate twice at the retained fixed point; compare residual vectors, coefficients and active bounds between those calls.
Require float64 bitwise identity and identical bounds; do not attribute disagreement to a numerical step.
Also compare residual, cost and coefficients with S17 fields using `1e-10` relative tolerance, equality included.
Types, structures, counts and absences stay exact; missing/nonfinite values never become zero.

Then reproduce all three S17 Jacobian columns: three-point differences, relative step `1e-4`, unchanged bounds.
Reuse pinned SciPy `1.18.1` `scipy.optimize._numdiff.approx_derivative`, supplying the already-computed base as `f0`.
Keep its step calculation, possible unrepresentable-step replacement and historical bound adjustment.
Record actual evaluated points/floating separations; require six new calls per Jacobian.
Compare every element with the recorded Jacobian at `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Mismatch retains evidence and blocks new steps; do not loosen this marker after results.

Only after twenty reproductions, write/seal `relative-gate.json` and start absolute contrasts in the same process.
Keeping twenty closures in memory avoids another preparation or reference calculation.
Fix absolute steps in this order: `[1e-8,1e-6,1e-4,1e-3]`, applied to each of three nuisances.
Parameters are log-widths and rho; these steps are diagnostic factors, not changed engine settings.
Within each case, traverse four steps then columns log-sigma x, log-sigma y and rho.
Use central three-point differences, `abs_step=h` and the same `f0`, with six calls per Jacobian.
If a central pair exceeds original bounds, keep a not-executable refusal; no clipping or absolute one-sided substitution.
Retain points, vectors, coefficients and linear active bounds, including constraint changes.
A changed constraint makes a smooth-derivative reading inconclusive; discard no such data.

**Count fixed before code.** Add a second fixed-point base to check determinism, clarifying earlier private proposals.
Per case: 1 initial S16 residual + 2 retained-point bases + 6 relative perturbations + 24 absolute perturbations = 33 residuals.
Twenty cases plan 660 residuals/BVLS projections plus 20 fixed PRFs: 680 PRF calls and zero TRF calls.
Before global gate: 180 residuals and 20 fixed PRFs; afterwards: at most 480 additional residuals.
Do not say “no solver”: historical linear BVLS still runs at every residual.
An incident stops work; these ceilings are not consumption targets.

`summarize AUDIT --expected-audit-sha HEX --output OUT` uses standard libraries and the final receipt only.
Show five Jacobians per case and column differences normalized by `max(1,norm(a),norm(b))`.
Keep six pairs among four absolute steps, then four comparisons to relative, for each column.
No binary stability threshold or best-step choice; retain numeric differences and constraints.
Compute no global gradient, covariance, new minimum or instrumental precision.
Agreement among steps does not establish an exact derivative; disagreement cannot isolate PRF, conversion, arithmetic and BVLS.
Defer real H2; adopt no new point or result.

**Off-selection tests.** Use distinct fixtures/parameters without any reserved calculation.
Check componentwise analytic residuals `r(u)=u` and `r(u)=1000+u` at `(0.37,-0.21,1e-11)`.
Their exact Jacobian is identity: controls examine representation/stencils, not PRF calibration.
Test capture without TRF/fake result, binary repetition, unchanged source, no implicit f0 call and a twentieth-case blocking gate.
Test zero rho, bounds, nonfinite fields, pre-pixel provenance refusals and retained unexecuted evaluations.

- [x] TS2D18-01 — Coordinator: publish/check plan, selection pins, budgets/environment.
- [x] TS2D18-02 — Scientific agent: only `examples/audit_stellar_nuisance_derivatives.py`, GPL and useful FR/EN comments/docstrings.
- [x] TS2D18-03 — Verification agent: only `tests/test_stellar_nuisance_derivatives.py`, off-selection controls and private evidence.
- [x] TS2D18-04 — Documentation agent: `docs/AUDITER-DERIVEES-NUISANCES-T1.md`, `docs/en/` mirror, chapter 87 FR/EN and described `docs/images/derivees-nuisances-t1.svg`. Preserve 86 chapters/writing rules.
- [x] TS2D18-05 — Coordinator: publish/freeze code/environment, clean copy without FITS; sequential tests, JSON preparation, audit and summary. Reserved work only after source/tests are published/checked.
- [x] TS2D18-06 — Coordinator: FR/EN outcomes/Markdown, SemVer `0.17.0-alpha.22` / `0.17.0a22`, review/PR/merge/clean copies. No added `gar` command, admission, tag or release.
- [x] TS2D18-07 — Documentation agent, second priority: restructure `README.md` and `README.en.md` using the prepared private review. Bring mission, GPL, real CLI preview, quick start and limitations forward; replace the long chronology with links to existing outcomes. Keep verified capabilities/requirements, matching FR/EN examples and useful entry points. No new index, invented channel or global-conformance claim; coordinator reviews/publishes.

Each phase: 600 seconds, peak memory below 4 GiB, free RAM above 1 GiB, free C: above 3 GiB.
Monitor the actual process; finish/check each phase before the next.
Code 0 means complete output, not scientific validation; code 2 means incident, failed gate or incomplete data.
Keep stderr for pre-directory refusals, then progress/failure, unprocessed cases and 80 blocked absolute Jacobians after a failed gate.
No tuning after audit start; historical cases and new observations remain distinct.

**Outcome, 17 December 2026.** Published freeze `e2f8a01`, tool `e848c177`; 34 tests passed without correction, then in the clean copy. Twenty bases repeat bitwise and twenty relative Jacobians reproduce S17. Their sealed gate precedes 80 absolute matrices: 660 residuals/BVLS, 20 fixed PRFs, zero TRF, 640 vectors and 20 initial absences retained. All 600 distances and constraints are recorded; no constraint change observed. Absolute columns remain close in this domain; rho shows a relative/absolute contrast in nineteen known cases. No best step, new covariance, demonstrated xtol cause, accuracy or real-data qualification. Historical sources/results retained, no FITS/truth/USB; four monitored phases conform. FR/EN tutorial 87 preserves 86 prefixes. READMEs shortened/restructured, removing 22 direct internal links per language in favour of existing outcome hubs; no support deleted. Next, test a separate intervention on the rho step only under another published plan.

## T1-S2D-17 — trace twenty solver stops without changing the calculation

Continue useful autonomous work to the first safe point at 50% remaining quota.
Baseline: PR #62 (`8972330`), version `0.17.0-alpha.20`. Publish/check this plan before code.
S16 completed 400 fictional cells. Nineteen retain initial objective/physical shape despite declared convergence.
The exact TRF vector and stopping conditions are unavailable; presume no cause.
Defer real H2; preserve 400 results, engines, thresholds, guides, weights, masks and original nuisances.

**Known fixed selection.** Nineteen observed cells and one gain control, selected as the first case in S16 order.
This diagnostic selection is exploratory, not blind or a general-performance measurement.
Only twenty nuisance replays; three existing fictional NPY files: `c0-r0`, `c0-noiseless`, `c7-noiseless`.
No new free centre, reoptimized zero, offset, image, generation, covariance or alternative optimization.
No truth read/hash, FITS, real data, USB, catalogue or D: write.
Identifiers fix image, group and grid indices in this order:

```text
0/parity_00/0/0
1/parity_00/3/3
1/parity_01/0/4
1/parity_01/1/2
1/parity_01/1/3
1/parity_10/0/0
1/parity_10/2/3
1/parity_10/3/2
1/parity_10/3/4
1/parity_10/4/3
1/parity_11/1/4
1/parity_11/2/1
1/parity_11/3/0
3/parity_00/3/3
3/parity_01/1/1
3/parity_01/3/0
3/parity_01/3/1
3/parity_11/3/0
3/parity_11/4/1
3/parity_11/4/3
```

**Separate tool.** Add `examples/trace_stellar_nuisance_stops.py`; do not change S16 or D7.
`prepare S16_PLAN --expected-plan-sha HEX --zero ZERO --profiles P0 P1 P2 P3 --comparison JSON --expected-comparison-sha HEX --output OUT` prepares selection from JSON only.
Check the S16 plan, five sealed phases and complete 400-cell assembly, with all available pins.
Equivalence results come from original S16 phase JSON, never enriched comparator rows.
Pin twenty complete results, baselines, three descriptors and retained parameters before pixels.
Check comparison/phase/plan provenance too; inconsistency blocks the new plan.
Keep absences/refusals explicit; no substitution, historical edit or drive exploration.

`trace PLAN --expected-plan-sha HEX --output OUT` executes twenty replays in that order.
Load pinned S16/H14/D7/PRF sources/environment, with unchanged pixels and reconstructed proxies.
Pass S16 `_fit_profile_cell` a copied engine namespace; change no parent global.
Only `least_squares` becomes a forwarding wrapper, passing the identical call and retaining the returned result object.
The wrapper adds no residual, Jacobian, gradient, solver, callback or model evaluation.
S16 keeps its usual final reevaluation and counters; remove none to compensate for tracing.
Retain solver-result references without reading diagnostic fields before the global gate.

**Reproduction gate.** Compare twenty complete dictionaries with S16 phases before reading stopping fields.
For finite floating-point values, use `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, equality included.
Types, structures, integer counts, statuses, reasons and absences stay exact; no projection or average.
A mismatch interrupts the stage, preserving reason, produced results and unprocessed cases.
Do not extract partial diagnostics, try another start or repair the recipe to pass this gate.
Only after twenty equivalences, transcribe `status`, `message`, `optimality`, `njev`, `jac`, `grad`, `x`, `fun`, `cost`, `nfev`, `active_mask`, `success`.
These describe three nonlinear nuisances after projecting four coefficients, not a nine-parameter centre covariance.
Missing/nonfinite required fields cause explicit incomplete output, never a replacement zero.
Check cost, dimension and count relations against reproduced results without another model evaluation.
Stopping messages describe numerical criteria, not global-minimum or physical-cause proofs.
Retained physical shape does not establish bitwise identity of the unrecorded historical TRF vector.

`summarize TRACE --expected-trace-sha HEX --output OUT` reads the final receipt and creates a described report/diagram.
This phase uses standard libraries only, without numerical engines, pixels, truth or covariance diagnostics.
Retain twenty cases/statuses; select no best point or result for readmission.
Associations between traces and known cases remain descriptive, without probability, absolute accuracy or real-data validation.

- [x] TS2D17-01 — Coordinator: publish/check plan, JSON selection/pins, reserves/environment.
- [x] TS2D17-02 — Scientific agent: only `examples/trace_stellar_nuisance_stops.py`, GPL and useful FR/EN comments/docstrings.
- [x] TS2D17-03 — Verification agent: only `tests/test_stellar_nuisance_stops.py`, off-selection fixtures, exact forwarding/global gate/pre-pixel stops; private evidence.
- [x] TS2D17-04 — Documentation agent: `docs/TRACER-ARRETS-NUISANCES-T1.md`, `docs/en/` mirror, chapter 86 FR/EN and described fictional `docs/images/arrets-nuisances-t1.svg`. Preserve 85 chapters and writing rules.
- [x] TS2D17-05 — Coordinator: publish/freeze source/environment; clean copy without FITS, tests, JSON preparation, twenty replays and sequential summary. No tuning after replay start.
- [x] TS2D17-06 — Coordinator: FR/EN outcomes/Markdown, SemVer `0.17.0-alpha.21` / `0.17.0a21`, review/publication/PR/synchronized copies. No added `gar` command, admission, tag or release.

Each phase: 600 seconds, peak memory below 4 GiB, free RAM above 1 GiB, free C: above 3 GiB.
Monitor the actual process; finish/check each phase before the next.
Code 0 means complete output, not scientific qualification; code 2 means incident, failed gate or incomplete output.
Preserve stderr/failure code for pre-directory refusals; keep progress/failure after directory creation.
Tests use other fictional cases; no selected replay before source/tests are published/frozen.
Real H2, readmission, clock, identity, motion and general survey remain outside this stage.

**Outcome, 17 December 2026.** Published freeze `204269c`, tool `5c3fd7bd`; 54 tests passed in a clean copy. The first pass had 53 successes and one off-grid test example, corrected before freeze. Twenty replays reproduce complete S16 dictionaries before twenty diagnostics are read. Three fictional images, no model call added to the original calculation; historical sources, pixels, proxies, thresholds and results retained. Nineteen known cases report `xtol`; the control reports `ftol`. These are numerical stopping criteria, not global-minimum or physical-cause proofs. Four monitored phases finish without resource incident or FITS/truth/USB access. Illustrated FR/EN tutorial 86 preserves 85 prefixes. Examine derivatives/numerical scale under another plan before real-data interpretation, without changing retained recipes.

## T1-S2D-16 — profile centre information on four fictional bases

Continue useful autonomous work to the first safe point at 50% remaining quota, without artificial consumption.
Baseline: PR #61 (`22e0917`), version `0.17.0-alpha.19`. Publish/check this plan before code.
H1 does not explain the two targeted cases within the tested grid. Examine H2 separately: compensation between centre, shape and background.
This uses a known bank, not a blind trial or independent validation of these data.

**Fixed selection.** Reuse only H14 fictional images `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless`, in that order.
Retain four native groups 00/01/10/11: sixteen problems, each anchored to its sealed H14 zero-start result.
No new free-centre fit, best-start selection, regeneration, real image, FITS, USB, catalogue or D: write.
Never read or hash generator truth, including during final assembly.
Pin manifest, two prediction batches and seals before pixels; check their complete inputs/results.
Fix each grid axis to `[-0.5,-0.25,0,0.25,0.5]` native pixel around the retained fitted centre.
Plan 400 cells: first execute sixteen included zero cells, then four batches of 96 other cells.
Within each batch, traverse groups 00/01/10/11, then ascending delta_x and ascending delta_y; omit the previously computed zero.
A cell outside historical `guide±6` bounds is not executable, with its reason; do not move or replace it.

**Separate intervention.** `examples/profile_stellar_centre_information.py` provides `prepare`, `zero`, `profile` and `compare`.
`prepare BANK --predictions P0 P7 --output OUT` prepares the plan from JSON only, without pixels or truth.
`zero PLAN --expected-plan-sha HEX --output OUT` checks sixteen origins before any other profiling.
`profile PLAN --expected-plan-sha HEX --zero ZERO --image-index I --output OUT` handles one image's 96 nonzero cells.
`compare PLAN --expected-plan-sha HEX --zero ZERO --profiles P0 P1 P2 P3 --output OUT` assembles 400 cells without numerical imports.
Commands create fresh directories and preserve failures, unrun cases, hashes and partial results.
Code 0 means complete output; code 2 means incident, failed zero reproduction or incomplete output, not implicit scientific qualification.

**Fixed model.** Pin H14, D7 and PRF; preserve their bytes, functions, parameters, thresholds and old results.
Same guide, native window, radius 12, global indices, native mask before parity and background columns `1,x-guide_x,y-guide_y`.
Reconstruct D7's median background and scalar proxy once per group from exact pixels.
Do not replace this proxy with generator noise 250 ADU; no per-cell reweighting or mask changes.
Fix each cell's centre, then fit only `log_sigma_x,log_sigma_y,rho`, with unchanged D7 bounds.
At every residual, solve four linear coefficients using D7 BVLS: positive response, constant and two slopes.
Same TRF solver, three-point Jacobian, `diff_step=1e-4`, `x_scale=jac`, linear loss, `1e-8` tolerances, 300 evaluations, 4000 residual calls.
Every cell starts from the same historical shape, never a neighbouring cell or selected best result.
Retain historical linear coefficients, but variable projection solves them again; they are not TRF starting parameters.
Evaluate the residual at the final solution before recording coefficients; do not retain a perturbed derivative cache.

**Checks and interpretation.** Reconstruct the full historical model; its Q must reproduce saved Q at `1e-6` relative tolerance.
Each profiled zero must reproduce Q at `1e-6` relative tolerance; a larger improvement also fails the gate.
Block all 384 other cells if any zero fails; never replace or recenter the baseline.
Retain Q with fixed nuisances, Q after linear projection at initial shape, final Q, convergence, bounds, counts and parameters.
A final increase above the first residual beyond `1e-6` relative tolerance is an explicit failure.
Keep signed differences; do not clip negative improvements or select the best cell.
Compare differences descriptively with local Gauss–Newton prediction `I × deltaᵀ Ccentre⁻¹ delta`.
Keep historical degrees of freedom `N−9` and `I=max(1,Q0/(N−9))`, never `N−7`.
The historical centre covariance block is marginal over other parameters; compute no new covariance or interval.
An absent, singular or non-positive-definite block makes the prediction unknown, never zero.
Gauss–Newton is not the exact nonlinear Hessian; disagreement proves neither a bug nor a physical cause.
The numerical profile remains a local nuisance solution, without a global-minimum proof.
Algebraic controls: `Q=1+(x-u)^2+y²+0.01u²`, profile `1+x²/101+y²`, block `diag(101,1)`; uncoupled control `1+x²+y²+u²`.
These controls are neither photos nor probabilities of a real cause.

- [x] TS2D16-01 — Coordinator: published/checked plan, private JSON selection, source/environment hashes.
- [x] TS2D16-02 — Scientific agent: only `examples/profile_stellar_centre_information.py`, GPL and useful FR/EN comments/docstrings.
- [x] TS2D16-03 — Verification agent: only `tests/test_stellar_centre_information.py`, off-selection fictional fixtures, independent review/private evidence.
- [x] TS2D16-04 — Documentation agent: `docs/PROFILER-INFORMATION-CENTRE-T1.md`, EN mirror, chapter 85 FR/EN, described fictional `docs/images/profil-information-centre-t1.svg`. Preserve 84 chapters and project writing rules.
- [x] TS2D16-05 — Coordinator: publish/freeze source/environment; clean Git copy without FITS, tests, JSON preparation, sixteen-zero gate, four sequential batches and assembly.
- [x] TS2D16-06 — Coordinator: FR/EN outcomes, affected Markdown, SemVer `0.17.0-alpha.20` / `0.17.0a20`, review, PR, merge and synchronized checkouts. No tag/release or changed `gar` command.

Each phase: 600 seconds, peak memory below 4 GiB, free RAM above 1 GiB, free C: above 3 GiB.
Monitor the actual numerical process; verify each dependent phase has finished before starting the next.
Tests use other fictional parameters; do not execute four selected bases before publishing source/tests.
Never tune after analysis to repair a failed gate: retain evidence and prepare a separate decision.
A future real H2 on the two S15 cases requires another published plan; no real reads are included here.
UTC, identity, absolute accuracy, motion, readmission and general survey remain outside scope.

**Outcome, 16 December 2026.** Frozen sources `53c980e`, tool `610b0e47`; 29 tests passed in a clean Git copy after correcting a test-example type. Sixteen included zeros reproduce baselines; 384 other cells and assembly complete 400 calculations. No failure, out-of-bounds cell, active bound or unknown Gauss–Newton prediction. Both algebraic controls pass. Small signed zero differences are retained without replacing a baseline. Eight sequential monitored phases respect reserves; no truth or real image opened. Historical sources, thresholds and decisions retained; 84 chapter prefixes preserved. The profile remains local and fictional, without physical-cause, accuracy, identity or motion qualification.

**Limit to examine next.** In 19 nonzero noiseless cells, objective and shape remain identical after the solver despite declared convergence.
These are not 19 new technical failures; stopping messages and the `optimality` measure were not retained.
Trace these stops in a separate fictional stage, reproducing S16 results first, before interpreting H2 on real images.
Do not change recipes, thresholds or results to obtain an improvement.

## T1-S2D-15 — check H1 on two preselected real primary cases

Continue autonomously to the first safe point at 50% remaining quota, without artificial consumption.
Baseline: PR #60 (`8dcdaae`), version `0.17.0-alpha.18`. Publish/check this plan before code.
Synthetic H1 agrees; that does not establish numerical-start dependence for the two blocked real primaries.
Select only these reference problems already identified in the retained report and private plan.
One existing local FITS copy, one retained guide and two distinct native groups; no replacement search.
Selection follows a known diagnosis: targeted exploratory trial, not blind or a general-performance estimate.

**Strict scope.** Ten clones, two direct D7 calls and twenty pairs; one real decode.
Retain starts `(0,0),(-1,0),(1,0),(0,-1),(0,1)` pixels in that order for each problem.
No dilated mask, other sensitivity, extra profile, registration, R/T, association, candidate or large survey.
No best-start selection, average, readmission or changed historical result.
No USB, catalogue or D: write; no additional copy needed.
Real data, positions, descriptors, results and media stay under ignored `local/`.

**Separate tool.** `examples/probe_real_stellar_starts.py` exposes `demo OUT` and `probe PLAN --expected-plan-sha HEX --output OUT`.
The plan explicitly names a history JSON and hash, one local copy and hash, and two primary cases.
Check complete plan/history before any FITS read; follow no other report/manifest path.
For real D10 history, reuse D11 complete-decision validation without reevaluating thresholds.
Derive guides, dimensions and reference cases only from pinned rows; no supplied guide can replace them.
Unavailable copy, changed hash, missing field or ambiguous reference: stop, without substitution or drive traversal.

**Native reading and preflight.** Reuse only `_read_header` and `_read_image` from unchanged S1 reader.
Reader SHA `78516c1de7325296a8f9ae3e5a8d82d3b77ec76c60e9dc379a69417606e388bf`; verify executed bytes and effective modules.
Pre-read descriptor without pixels; check dimensions, ordinary format and S1 budget before decoding.
After decode, require matching descriptor/dimensions; retain BSCALE/BZERO exactly once.
Keep the full native plane and global `x=column/y=row` coordinates for parity.
No flip, origin-reset crop, demosaicing, resampling, PNG input or colour conversion.
Hash plan, history and copy before/after; write new products only.

**Sources and historical version.** Pin H14, D7, PRF, D11, reader and current imported closure.
Reuse the checked H14 clone, changing only two start literals; name `primary`, radius 12, planar background, same weights/bounds.
Four functional gar sources and Pillow code must match recorded historical hashes.
For `gar.__init__`, permit only a difference exactly explained by replacing the current `__version__` literal with the declared historical version.
Check byte equality by in-memory hashing; never write or execute normalised version bytes.
Pin three additional current gar imports and report their absent historical pins.
Check loaded modules' effective `__file__` values: reject a package from another checkout.
Do not call, change or bypass global D10 gates; requalify no historical S1/D9/D10 receipt.
Create an independent current profile recording every provenance difference and its limited scope.
Fix Python 3.13.6, NumPy 2.4.1, SciPy 1.18.1, Astropy 7.2.0, Photutils 3.1.1 and Pillow 13.0.0; hash libraries/interpreter.

**Calculation and reproduction gates.** One D7 cutout, unchanged guide/native mask/pixels; one proxy per tested group.
Retain five complete results per problem and run one additional direct D7 control.
Require complete zero-clone/direct-parent/historical-case equivalence using engineering rule `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Structures, reasons, statuses and integer counts stay exact; allow no silent field projection.
Reproduction disagreement blocks interpretation; retain cases, differences and reasons for unrun cases.
Compare all ten pairs per problem at `1e-3` pixel and `1e-6` relative for `weighted_rss`, equality included.
Keep convergence, bounds, refusals, covariance and missing fields separate; retain comparable refused cases.
No absolute real truth is available; no true-centre distance or cause probability.
Agreement would weaken H1 only for this trial; it would establish no H2, physical cause, precision, identity or motion.

**Separate synthetic workshop.** One 96×98 FITS, phase `(48.2,48.4)`, sigma 2.1 pixels, coefficient 200000 ADU, background 8000 ADU, noiseless.
Group offsets `(-0.1,0.2)/(0.2,-0.1)/(0.15,0.05)/(-0.2,-0.15)`, groups 00/11, guide `(48,48)`.
Use H14's checked independent `erf` generator; reuse none of the 72 H14 reserve bases.
`demo` creates an explicit two-case synthetic receipt after two direct D7 fits and one decode; no fabricated 800-measurement D10 ledger.
`probe` checks this receipt through the same native chain, with ten clones, two controls and twenty pairs.
Synthetic receipt type stays distinct from real D10 history; protections/reproduction rules stay identical.
Tests use no real data: native reading/scaling/parity, strict selection, in-memory version-only proof, effective modules, preservation, ten pairs, controls and pre-pixel stops.

- [x] TS2D15-01 — Coordinator: publish/check plan, pin private selection and sources without opening/hashing FITS before freeze.
- [x] TS2D15-02 — Scientific agent: only `examples/probe_real_stellar_starts.py`, new diagnostic contract without changed historical engines; GPL and FR/EN comments/docstrings.
- [x] TS2D15-03 — Verification agent: only `tests/test_real_stellar_starts.py`, independent fictional data, private review/evidence; no real pixel access.
- [x] TS2D15-04 — Documentation agent: `docs/DEPARTS-REELS-LIMITES-T1.md`, EN mirror, chapter 84 FR/EN, fictional described `docs/images/departs-reels-limites-t1.svg`. Preserve 83 chapters; project writing rules.
- [x] TS2D15-05 — Coordinator: publish/seal code/environment, clean Git copy without FITS; tests, synthetic demo/probe, then one targeted real probe. Sequential checks, monitored real PIDs, private evidence/privacy.
- [x] TS2D15-06 — Coordinator: private real outcome, generic public status and FR/EN fictional workshop; Markdown, SemVer `0.17.0-alpha.19` / `0.17.0a19`, commit/publication/PR and clean checkouts. No tag/release or changed `gar` command.

Workload outside tests: demo two fits/one synthetic decode; synthetic probe twelve fits/one decode; real probe twelve fits/one decode.
Thus 26 fits and three decodes, including one real; only twenty preselected real contrasts answer H1 in this trial.
Each phase: 600 seconds, peak memory below 4 GiB, free RAM above 1 GiB, free C: above 3 GiB.
Code 0 means complete ledger, not global scientific qualification; code 2 means incident/incomplete product.
Retain incidents/failures; no tuning after real-trial start. Remaining T1/general survey wait behind their gates.

**Generic outcome, 16 December 2026.** Sources `6c117c0` published/frozen before runs; 33 tests passed first time. Synthetic demo/probe complete: two preparatory fits, ten clones and two controls, twenty agreeing pairs, one decode per phase. Explicitly bounded real probe complete; details stay private. Inputs, historical results, engines and thresholds retained; no USB or other frame. Version comparison is an in-memory proof only, not historical-receipt requalification. Illustrated tutorial 84 FR/EN preserves 83 chapters. Next, inspect centre information (H2) in a separate lot with synthetic controls before any real profiling.

## T1-S2D-14 — compare internal starts on an independent synthetic bank

Continue the autonomous mandate to the first safe point at 50% remaining quota; never consume quota artificially.
Baseline: PR #59 (`c04d190`), version `0.17.0-alpha.17`. Publish this plan before code.
This lot executes H1 prepared in S2D-12; experimental H2/H3/H4/H5 remain separate.
No real photo, FITS, USB, astronomical query or D: write; preserve historical engines and thresholds.

**Single intervention.** Add `examples/probe_stellar_start_points.py` as a separate diagnostic profile.
Load pinned D7 and its PRF adapter without changing their files, functions, dictionaries or parameters.
Clone `_fit_case` through its syntax tree: one unique `initial=np.array([...])` assignment with five expected components.
Replace only its two initial centre `0.0` constants with the fixed start; retain the other three components.
Restore those two constants and require identity of the whole function tree, excluding source locations.
Compile each clone in a separate copy of its global dictionary; mutate no shared object.
Check parent function, parameters, sources and arrays before/after. Any disagreement blocks interpretation.
Guide, window, mask, samples, proxy, median, bounds, initial shape, linear projection and solver stay fixed.

**Provenance and environment.** D7 SHA `7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4`; PRF SHA `10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a`.
S2D-12 protocol SHA `dbfa81404394d464167aff67b418565e73e5c6c94d0106f7da7a69c1a7bfc736`.
If D11 safe utilities are reused, also pin D11 and its D8/D10 parents; do not import those engines.
Before trials, publish code then seal Python 3.13.6, NumPy 2.4.1, SciPy 1.18.1, Photutils 3.1.1 and Astropy 7.2.0.
Record interpreter and distribution executable-file hashes, platform and BLAS configuration; request one computational thread through environment variables without assuming enforcement.

**Immutable bank.** Use exactly the 72 S2D-12 bases: 81×81 float64, background 8000 ADU.
Independent generator: separable Gaussian integrals using `math.erf`, without importing the PRF or D7 engine.
Two phases `(40.25,40.75)/(40.65,40.10)`, widths `1.6/2.8`, per-group coefficients `80000/200000` ADU.
Offsets 00/01/10/11: `(-0.2,0.1)/(0.3,-0.2)/(0.1,0.4)/(-0.3,-0.1)`; add no factor of four.
Conditions `c=4*p+2*w+f`, indices 0/1; normal noise sigma 250 ADU, PCG64 seed `2026121612+100*c+r`, r=0..7.
Add one noiseless control per condition. Guide `floor(phase+0.5)` before offsets; each group has its own true centre.
Count every base. No H4 derivatives or adjustments after reserved results are inspected.

**Commands and truth separation.** `prepare OUT` produces 72 NPY files, prediction manifest and separate truth, with hashes.
`predict BANK --condition C --output OUT` reads only the manifest and that condition's nine explicitly selected NPY files.
Do not open or hash truth during prediction; its declared hash is sufficient before sealing.
`compare BANK --predictions P0 P1 P2 P3 P4 P5 P6 P7 --output OUT` verifies eight sealed predictions, then opens truth.
The public design is known: claim no blinded study. Truth drives no fit.
Use fresh outputs under `local/`, never write inputs or follow arbitrary embedded paths.

**Fixed complete workload.** Eight batches, c=0..7. Each batch: r=0..7 then noiseless, groups 00/01/10/11.
Each problem uses starts `(0,0),(-1,0),(1,0),(0,-1),(0,1)` pixels in that order.
Thus 180 primary cases per batch, 1440 total; these are not complete five-variant D7 profiles.
Add exactly 16 direct D7 calls: c=0 then 7, r=0 then noiseless, four groups.
Compare these calls with previously recorded zero-clone results; do not repeat an extra clone.
Compare every useful output: structure, status, reasons, exact integer counts, finite numbers using `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Any direct-control mismatch blocks that batch's interpretation and later batches; retain cases and reasons.
Planned total: 1456 reserved fits, plus separate targeted synthetic tests and comparator controls.

**Compare without selection.** Retain all ten unordered start pairs per problem: 2880 comparisons.
Compare Euclidean centre distance and `weighted_rss`, not RSS/nu, with H1 markers `1e-3` pixel and `1e-6` relative.
Relative difference is `abs(a-b)/max(1,abs(a),abs(b))`; equality at a marker remains agreement.
Convergence, active bounds, covariance, D7 refusals and missing fields stay separate from start differences.
A historically refused case remains inspectable when required fields exist; no readmission.
Record agreement, centre/objective differences, equivalent objective with different centres, start-dependent failures and boundary limits.
Mechanisms may coexist. Infer no best start, mean centre, global optimum, uniqueness, probability or instrumental precision.
Each start's truth distance is descriptive, with no new admission threshold.

**Comparator controls.** Use five declared endpoints per control to cover all ten pairs.
Negative: five `(0,0)` centres and objectives `1`. Positive: four `(0,0)` centres plus one `(0.01,0)`, four objectives `1` plus one `2`.
Controls test classification, not multiple solver minima. Also test exact markers, equivalent objectives, nonconvergence, bounds and missing fields.

- [x] TS2D14-01 — Coordinator: publish/check plan and pins; measure disk and memory before calculation.
- [x] TS2D14-02 — Scientific agent: only `examples/probe_stellar_start_points.py`; independent generation, controlled clone, prediction, sealing and comparison. GPL notice, useful FR/EN comments/docstrings.
- [x] TS2D14-03 — Verification agent: only `tests/test_stellar_start_points.py`, independent controls and private review. Never use the 72 reserved bases to tune code or choose parameters.
- [x] TS2D14-04 — Documentation agent: `docs/DEPARTS-NUMERIQUES-T1.md`, EN mirror, chapter 83 FR/EN and `docs/images/departs-numeriques-t1.svg`. Preserve 82 chapters, supported age-10 explanation and described figure; project writing rules.
- [x] TS2D14-05 — Coordinator: publish/seal code and environment; clean Git copy without FITS. Tests, preparation, eight sequential predictions, sealing then comparison. Monitor each real PID; retain interruptions and unknowns.
- [x] TS2D14-06 — Coordinator: internal review, observed outcome, FR/EN Markdown, SemVer `0.17.0-alpha.18` / `0.17.0a18`, commit/publication/PR, GitHub and clean checkouts checked. No tag/release or added `gar` command.

Budget: sequential phases of at most 600 seconds, peak memory below 4 GiB, free RAM above 1 GiB and free C: above 3 GiB.
Keep sources fixed across eight batches; no change after reserve starts except a documented technical incident with a new freeze and explicit limits.
Code 0 means technically complete ledger; H1 can remain indecisive. Code 2 means incident or incomplete product.
Agreement in this grid qualifies no real image, identity, orientation, clock, motion or absolute astrometry.
H2/H4 and H5 await their own controls and plans; general archive searching stays behind its gates.

**Observed outcome, 16 December 2026.** 32 tests passed; expected five zero categories corrected after initial 31/1 result, without scientific-code changes. Sources `7c241e5` published/frozen before preparing 72 synthetic images. Eight complete sequential batches, 1440 cloned fits and 16 matching direct controls. All 2880 pairs agree within fixed markers. Predictions were sealed before truth was opened. This weakens H1 only in this domain, establishing no global optimum, uniqueness, instrumental precision or real-blockage cause. No FITS, USB, catalogue, best-start selection or readmission. Engines/thresholds unchanged; illustrated tutorial 83 FR/EN preserves 82 earlier chapters. Further work needs a separate plan, including any limited real-copy trial.

## T1-S2D-13 — inspect noise branches from retained JSON reports

Renewed autonomous mandate: continue useful stages to the first safe point at 50% remaining shared quota.
Baseline: PR #58, `24912d3`, version `0.17.0-alpha.16`.
Publish this plan before code; preserve engines, thresholds, guides, roles, aliases, E0 and historical decisions.
This lot executes only G1 and H3 algebra from the S2D-12 protocol.
No FITS, NPY, pixels, USB, catalogue or numerical-calculator import; no new admission.

**Fixed contract.** Add a separate standard-library-only tool: `examples/audit_stellar_noise_branches.py`.
`demo OUT` declares a fictional report; `audit REPORT --expected-sha HEX --output OUT` examines only that pinned local JSON.
Reuse D11 JSON validation and path protection, pinning its bytes, without importing D7/D8/D10.
D11 source: `a2b6ca4a7080546623a24cf84d0810121b91d51663e6dfc1486821c3393184bf`; its three transitive sources stay fixed.
Follow no embedded paths. Reject duplicates, nonfinite or invalid numeric values, changed provenance and incomplete reports.
Retain all 800 states: computed, not run after primary refusal, or missing fields; never replace missing values with zero.

**Permitted calculations.** For each computed case, read positive proxy `s`, weighted RSS, positive degrees of freedom and recorded ratio `r`.
Compare the recorded ratio with `RSS/nu` using `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-9`; inconsistency is a technical incident.
Classify `r<1` (proxy), `r=1` (boundary), `r>1` (residual floor), without a reclassification tolerance.
At fixed factors `f=[0.5,1,2]`, declare conditional covariance scaling `max(f²,r)/max(1,r)` and its square root for standard error.
Predictions assume unchanged optimum/Jacobian/pixels/bounds; they recompute no covariance or instrumental precision.
Separately check covariance presence, rank, condition, convergence and bounds; report missing or invalid prerequisites.
A calculable factor does not establish that prerequisites survive another calculation.
Project no admission status from factors. Do not call this experimental H3 validation.

**Fixed public controls.** Reuse D11 fictional states; enrich computed cases with consistent declared values.
Deterministic ratio cycle `0.0625/1/4`, proxy `8` ADU, `nu=100`, dimension `9` or `7` for constant background.
Keep S2D-12 scalar controls `J0=1`, `nu=1`, raw RSS `4`: base proxies `1/8`, expected covariances `[4,4,4]` and `[16,64,256]`.
Synthetic tests cover branches/boundary, missing fields, unrun states, numerical prerequisites, ratio/value errors, sources/digests, paths, no numerical imports and unchanged decisions.

**Assignments and order.**

- [x] TS2D13-01 — Coordinator: publish/check plan; pin sources and the two selected private reports.
- [x] TS2D13-02 — Scientific agent: only `examples/audit_stellar_noise_branches.py`, useful FR/EN comments and GPL notice.
- [x] TS2D13-03 — Verification agent: only `tests/test_stellar_noise_branches.py`, independent review and private evidence. Entirely fictional tests.
- [x] TS2D13-04 — Documentation agent: `docs/BRANCHES-BRUIT-T1.md` and EN mirror, tutorial chapter 82 FR/EN, `docs/images/branches-bruit-t1.svg`. Preserve 81 chapters; described diagram and project writing rules.
- [x] TS2D13-05 — Coordinator: integrate/publish code before reserved runs; check transitive sources and dependencies. Targeted tests, public controls, then only the pinned real measurement JSON. Fresh outputs under `local/s2d13-control/`; real results private.
- [x] TS2D13-06 — Coordinator: review, FR/EN documentation, SemVer `0.17.0-alpha.17` / `0.17.0a17`, commit, publication and PR. No tag/release or changed `gar` command. Check GitHub and clean checkouts.

**Workload and stops.** Two complete reserved audits: one fictional and one real JSON, 800 states each; demo and algebraic controls are separate.
Run targeted tests once, then only checks needed after a correction.
Keep order epoch, F1/F2/F3/C1/C2, group 00/01/10/11, five historical variants.
Sequential execution, monitored real PID, 600 seconds per phase, peak memory below 4 GiB.
Before each phase: free RAM above 1 GiB and free C: above 3 GiB; no D: write.
Failures and partial products keep code 2; code 0 means complete audit, not scientific qualification.
Check shared quota after each stage; never burn it artificially or request a reset.
H1/H2/H4/H5 and any real pixel read await separately published lots.

**Format clarification after technical stop, before reader correction.** Preserved D7 code serialises `linear_active_bounds` flags using its library's numeric type.
The reader accepts flags exactly equal to `-1`, `0` or `1` as integers or finite floating-point numbers.
Reject Booleans, strings, fractions and other values; retain recorded values without rounding or converting a measurement.
This correction affects only the new audit reader; no bound, decision or D7 source changes.
Retain the earlier technical stop; publish the fix and tests before a new freeze and replay.
Fields `degrees_of_freedom`, `full_parameter_count` and `full_jacobian_rank` keep their integer contract.

**Outcome, 16 December 2026.** Sources published and frozen before runs. After documented corrections: 28 tests passed and one skipped (Windows privilege 1314). Fictional and real audits are complete; new real details stay private. Demo retains 800 states, with 796 classified and four unrun; fictional branches 266/265/265. Retained phases were replayed sequentially after confirmed tests. Test-setup stop, historical floating-flag rejection and initial overlap remain in private evidence. No new measurement, covariance, admission or physical cause; separate next stage H1 on synthetic controls.

## T1-S2D-12 — prepare testable hypotheses without executing them

**Documentation delivery, 16 December 2026.** The protocol is prepared; all five trials remain `not_executed`.
No physical cause is established and no new experiment is run.
The application stays at `0.17.0-alpha.16` / `0.17.0a16`; the descriptive protocol schema is `1.0`.

Baseline: PR #57 (`6c13c0c`). The plan was committed and published before detailed drafting.
Remotely verified commits: `ff23e9607b3853984b1fcc6285bac708ff5ad545`, then clarification `a1895b7f40e7a7701267a77ea8bf759009790e34`.
Real observations come only from the two explicitly pinned S2D-10/S2D-11 JSON reports; details stay private.
No embedded path, FITS, NPY, USB or catalogue was opened. No observation copy or D: write.

| Prepared hypothesis | Planned comparison |
|---|---|
| H1 — Numerical start | Five internal starts, without moving the guide or changing pixels |
| H2 — Centre information | Fixed centre, shape and background reoptimised from the same baseline |
| H3 — Scalar noise proxy | Algebraic branch, then factors `0.5/1/2` at fixed data |
| H4 — Mask and asymmetry | Four masks crossed with two asymmetry states; paired comparisons |
| H5 — Control geometry | Perturb one training point, then each control separately |

The [FR/EN technical criteria](docs/en/PROTOCOLE-HYPOTHESES-T1.md) fix controls, predictions, contrary observations and indecisive cases.
The [descriptive JSON](docs/protocols/t1-hypotheses.json) records grids, seeds, sources, future order and budgets.
The [illustrated guide](docs/en/PREPARER-HYPOTHESES-T1.md) explains how to read these declarations without running trials.

**Provisional counts.** The common bank plans 72 fictional bases; no image is generated here.
H4 plans 32 cells on four bases, including 28 additional derivatives.
Interventions plan H1: 1440 cases; H2: 400 cells; H3: 864 cases; H4: 256 mask cases; H5: 33 coordinate cases.
These counts are not results; H5's six repeated zero perturbations are not independent.
The future lot must also count its controls, reused baselines and complete states.

**Preserved decisions.** Guides, roles, aliases, E0, engines, thresholds and historical results stay unchanged.
No best-start selection, reference replacement or retrospective readmission.
Diagnostic tolerances of `1e-3` pixel and `1e-6` relative replace no historical threshold.
A smaller formal error does not establish a better measurement; several hypotheses can coexist.
Indecisive controls stay indecisive, without a cause probability or instrumental precision claim.

- [x] **TS2D12-01 — Publish and preserve.** Coordinator: plan and clarification published and checked; private reports pinned and 266 code, contract and version files preserved.
- [x] **TS2D12-02 — Prepare scientific protocol.** Scientific agent: FR/EN protocols, JSON and private note. Fixed sources and two pinned JSON reports only; no pixel or trial.
- [x] **TS2D12-03 — Make preparation reproducible.** Documentation agent: FR/EN guides, tutorial chapter 81 and described SVG. Retain the previous 80 chapters; commands match in both languages.
- [x] **TS2D12-04 — Check without running trials.** Verification agent: independent review of status, counts, links, grids, privacy and preservation. Documentary checks without claimed passed scientific tests.
- [x] **TS2D12-05 — Review and deliver.** Coordinator: integration, review, commit and publication; FR/EN README, INSTALL, CHANGELOG, VERSIONING and ROADMAP synchronized. No agent Git, tag or release.

Documentary evidence stays under ignored `local/s2d12-control/`.
The SVG render and a narrow column were inspected; no global audit or beginner trial is claimed.
The DITA `gar` command manual stays unchanged because no command changes.

**Separate next stage.** Publish a complete execution plan, then check field availability and H3 algebraic branches.
Start H1 with synthetic controls next; H2/H4 and H5 follow their own controls.
Seal sources, dependencies, inputs, order, full counts and small batches before execution.
Planned budgets: 600 seconds per batch, peak memory below 4 GiB, free RAM above 1 GiB and free disk above 3 GiB.
Retain interruptions and every unrun case. This preparation authorises no real analysis or general survey.
T1, UTC, orientation, identity, motion, photometry and submissions remain open.

## T1-S2D-11 — explain recorded refusals without new measurements

Baseline: PR #56 (`83ec69a`), version `0.17.0-alpha.15`. Inspect retained S2D-10 JSON reports to explain reference refusals and inherited group blocks, separately from a later control refusal. No FITS, NPY, pixels, catalogue or USB access; no fit, registration, association search, substitute star/reference or threshold change. Historical results and engines remain intact.

**Diagnostic contract.** Separate standard-library-only `examples/diagnose_stellar_parity_refusals.py`. `diagnose REPORT --expected-sha HEX --output OUT` requires the exact named report's SHA-256. Read that JSON only; never follow embedded image, plan, figure or evidence paths. Reject duplicate keys, nonfinite data, incomplete/invalidated reports, changed hashes, missing groups/variants or inconsistent states. Write only a fresh output under `local/`, rejecting symlinks and reparse points. Check source/report before and after. Technical incidents return 2; complete diagnosis with retained refusals returns 0.

Retain recorded decisions without recomputing them. Enumerate 8 epochs,40 profiles,160 measurement groups,800 variant states and32 group registrations. Separate primary refusals, sensitivity refusals, sensitivities not run after primary refusal and registration-control refusals. Do not count four skipped sensitivities as four primary causes. For each blocked reference group, link actually refused reference profiles to its eight unavailable registrations with absent R/T and retained reasons. Distinguish training roles and mandatory controls: a refused reference control can also block its group. Preserve constructed E0 identities and descriptive extrapolation flags.

**Values and limits.** Display recorded metrics with units, retained limit and source provenance. Keep 0.5 pixel for formal centre uncertainty and sensitivity displacement,5 for weighted-residual proxy,1.5 pixels for registration controls. Pin D7/D8 and D10 sources without importing calculators. Recorded decisions are authoritative; being below one limit alone does not prove acceptance. Missing values stay missing, never zero. Preserve unknown reasons as unmapped without inventing physical causes. Infer no intergroup covariance or absolute uncertainty. Explain software rules, not the instrumental origin of discrepancies.

**Declared public example.** `demo OUT` creates an eight-epoch/five-profile synthetic JSON, distinct schema `gar-stellar-parity-refusal-fixture-1`, explicitly without pixels or fitting. All states are nominal except E0/F2/parity_01 primary refused with uncertainty0.8pixel; E0/C2/parity_00 radius_14 refused with displacement0.9pixel; E5/parity_11 controlC1 refused with residual2.4pixels. Declare four skipped sensitivities after the refused primary, and both reference groups unavailable at all eight epochs without R/T. Other measurements remain accepted; valid E0 is constructed. These are written teaching decisions, not detections or copies of private counts. Tests also cover unknown reasons separately.

- [x] **TS2D11-01 — Publish and pin.** Coordinator: FR/EN plan committed, pushed and remote commit checked before code. Pin existing real-private and synthetic-workshop S2D-10 reports without opening images. Check C: reserve; no D: writes, archives or USB.
- [x] **TS2D11-02 — Explain states.** Software diagnostic agent owns only `examples/diagnose_stellar_parity_refusals.py`. Produce bilingual `diagnosis.json`, `report.md` and described `reasons.svg` from recorded values only. Group/epoch propagation matrix, reason/value catalogue, distinct measurement/registration layers, reference and later-control attribution. Match report totals without hiding refusals or accepting new measurements. Private-input outputs remain private.
- [x] **TS2D11-03 — Test without images.** Verification agent owns only `tests/test_stellar_parity_refusals.py` and private review. Different synthetic JSON fixtures: primary/sensitivity/control/unknown reasons, absent values, equality at bounds, corruption, duplicates and incomplete ledger. Forbid embedded-path access, FITS/NPY, NumPy/SciPy/Astropy/Photutils/Pillow imports, network and historical reserve generation. Test source/input mutation, existing output and preserved refusals. GPL-3.0-or-later and useful FR/EN comments/docstrings.
- [x] **TS2D11-04 — Freeze then apply.** Coordinator: targeted tests, published stabilized sources, clean export excluding16 public FITS. Run declared example and diagnosis, then diagnose two pinned S2D-10 reports without replaying calculations. One private JSON pass, retaining incidents/partial explanations. Hash source/input before/after, retain progression/partial state. Monitor actual PID and resources:600seconds,peak<4GiB,availableRAM>1GiB,disk>3GiB. These checks measure no image performance.
- [x] **TS2D11-05 — Check fidelity.** Independently recount JSON states. Check reference groups, every absent R/T, roles, E0 identities, preserved refusals and unknown reasons. No criterion evaluation to readmit a measurement or selection after outcomes. Real details, values and plots stay in ignored `local/`; public outputs contain the synthetic example and generic diagnostic status only.
- [x] **TS2D11-06 — Explain and integrate.** Documentation agent owns `docs/EXPLIQUER-REFUS-PAR-GROUPE.md`, English mirror, appended tutorial80 FR/EN and `docs/images/expliquer-refus-par-groupe.svg`. Preserve79chapters. Accompanied age-10 explanation of recorded value, limit, reason, inherited block and independent control. Project writing rules, matching commands/units/limits, described FR/EN illustrations, no new real detail published. Coordinator owns README,ROADMAP,CHANGELOG,VERSIONING and SemVer `0.17.0-alpha.16` / `0.17.0a16`, review,PR,GitHub and clean-copy synchronization. No agent Git or tag/release.

Completion: faithful traceable diagnosis of retained reports, or an explicit retained incident. Explaining refusal neither fixes it nor demonstrates a physical cause. Future instrumental/model/selection experiments need their own plan before execution. No new real-image analysis, moving-object detection, identity or UTC qualification. T1 and the general survey remain open.

**S2D-11 outcome — 16 December.** Published sources `89ad27cc`, clean export783 Git contents without16 public FITS. All17 tests pass with one symbolic-link skip. Declared example and diagnoses of both S2D-10 reports complete with code0, unchanged sources/inputs, no images,numerical imports or embedded-path access. Recorded states/decisions retained: no new acceptance. Synthetic example includes two blocked reference groups and one later control refusal; real details stay private. The [illustrated guide](docs/en/EXPLIQUER-REFUS-PAR-GROUPE.md) and tutorial80 FR/EN separate value,limit,decision and propagation. Next: prepare testable hypotheses from private diagnostics without retuning past decisions or inferring a physical cause. Any new experiment needs its own plan. T1 and general survey stay open.

## T1-S2D-10 — limited guided trial on real local FITS copies

Baseline: PR #55 (`bcb2423`), version `0.17.0-alpha.14`. The maintainer explicitly authorizes this limited local-copy trial, with no USB access. S2D-9 qualifies its synthetic NPY domain only; retain that verdict. Add a separate FITS connection, check it on synthetic files, then measure the eight preselected frames. No change to engines, thresholds, historical results or selections based on new scores.

**Fixed selection.** Reuse eight historical identities, hashes, declared times and forty guides, with E0 as reference. Sources are existing copies on an internal disk. The coordinator copies only those named files to `local/s2d10-inputs/E0.fit` through `E7.fit`, checking hashes before/copy/after. No archive scan, USB, moving, cleanup or writes on D:. Detailed manifests and coordinates remain private.

Retain historical roles through explicit aliases: F1=U3, F2=F2, F3=C2 for fitting; C1=U1, C2=C1 for controls. Aliases change neither guides nor historical roles. Keep the mapping in the private plan and each result. This supplies canonical labels required by frozen D7/D8 validators without changing parent globals. No new selection, association or substitute star.

**Retained native reading.** Reuse exactly pinned S1 `inspect_natural_session._read_header/_read_image`. Preflight before pixels, then one readonly pixel decode per frame, without memmap. Preserve Astropy BSCALE/BZERO once and copy to float64; x=column, y=row, NumPy shape [NAXIS2,NAXIS1]. No debayering, transpose, flip, interpolation, rotation or header-based colour conversion. Define parity by global native indices only. BAYERPAT, physical orientation, UTC and representative exposure instant remain unqualified.

**Reader check.** `qualify-reader` creates four small synthetic 64×80 FITS: signed pattern `3*x+181*y-5000` with BSCALE/BZERO (1,0), then (2,100); floating pattern `3*x+181*y+.125`; uint16 pattern `3*x+181*y+32768`. Decoded values must equal the independent formula exactly without axis/parity reversal, with matching shape and pre/post descriptor. Values are exactly representable. Fixtures are written only in a fresh output; the report binds current sources/libraries. This checks a software contract, not every FITS variant or an instrument.

Open `demo` provides eight synthetic 288×288 FITS before the real trial. Anchors: F1=(50.3,52.7), F2=(216.8,64.5), F3=(128.6,224.1), C1=(105.2,130.3), C2=(232.4,200.9). Group offsets [(-.2,.3),(.4,-.25),(.2,.45),(-.4,-.3)]. Gaussian width 2.2 pixels, flux coefficient 230000 ADU, background 7000 ADU, normal noise sigma150, PCG64 seeds `2026121611+k`. Angles E0..7, degrees: [0,.1,-.2,.2,-.15,.25,-.3,.05]; translations [(0,0),(.5,-.7),(-1,1.1),(1.5,.8),(-1.6,-.6),(.9,1.4),(-1.3,1.6),(1.9,-1.2)]. Integrate separable Gaussians using erf independently of the production PRF. Guides are moved anchors rounded with floor(v+.5). This is an open example, not a fresh independent reserve. Measure its outcome without presuming success or tuning on its scores or real data.

**Measurement contract.** Call frozen `fit_star`, `adapt_profiles`, `register_epoch` in that order. Retain twenty variant states per star and each group's refusal reasons. Three F references fit and two C controls check without entering the fit: triangle >=20 pixels, RMS <=1.5 pixels and each control <=1.5 pixels; D7 criteria retained. No global centre or R/T. A refused reference blocks its group at all eight epochs without replacement. E0 is constructed, not independent. Extrapolation is descriptive; real controls need not mimic synthetic-benchmark geometry.

- [x] **TS2D10-01 — Publish and seal.** Coordinator: publish FR/EN plan and verify remote commit before code. Private selection prepared without decoding and linked to historical seal; copy only eight explicit local paths, then use copies readonly. New work on C: with measured space/memory. No source-media access or astronomical requests.
- [x] **TS2D10-02 — Connect unchanged parents.** Verification agent owns only new `examples/measure_stellar_parity_fits.py`. Commands `qualify-reader`, `demo`, `measure`; no added `gar` command. Validate a strict eight-frame plan, guides/roles/E0, aliases, hashes and local paths. Real execution requires explicit limited authorization in that plan, current reader report, and pinned complete successful S2D-9 comparison with matching parents/libraries. This authorization does not turn the historical synthetic report into a real-data receipt.
- [x] **TS2D10-03 — Test on synthetic data.** Diagnostic agent owns only new `tests/test_stellar_parity_fits.py` and private review. Asymmetric oracles, BSCALE/BZERO, uint16, shape/axis/parity, post-scaling saturation, edge guides, local reference refusal, corrupted evidence, incomplete plans and existing outputs. Test a read incident separately from scientific refusals. No real FITS or reserved D9 generation/replay. Useful FR/EN comments and GPL-3.0-or-later.
- [x] **TS2D10-04 — Freeze and check before real use.** Coordinator: targeted tests, published stabilized sources, clean export without 16 public FITS. Run `qualify-reader`, then `demo` and its measurement; retain outcomes and review the connection. Check input/source hashes before/after. Sequential computation, actual PID, 600 seconds per phase, peak <4 GiB. Retain stricter S1 preflight: disk >=3 GiB+512 MiB and available memory >=estimate+1 GiB, plus external monitoring.
- [x] **TS2D10-05 — Measure eight fixed copies.** Coordinator only: after preceding checks, run one real pass on sealed C: copies. Produce all eight frame records, 40 profiles, 160 measurement groups, 800 variant states and 32 group registrations, retaining refusals. Counts define scope, not expected acceptance. Save progress, complete report, hashes, private figures and incidents. Technical errors return 2 and invalidate products; remaining frames retain a non-processing reason without fabricated profiles. A complete scientifically refused report may return 0. Never change guides, thresholds, E0 or stars after results.
- [x] **TS2D10-06 — Explain and integrate.** Documentation agent owns `docs/ESSAI-FITS-PAR-GROUPE.md`, English mirror, appended tutorial 79 FR/EN and `docs/images/essai-fits-par-groupe.svg`. Preserve 78 chapters; teach with the synthetic workshop, matching commands/units/limits and project writing rules. Public diagram is fictional and described; new real cutouts stay private and labelled. Coordinator owns private results for the maintainer, README, ROADMAP, CHANGELOG, VERSIONING and SemVer `0.17.0-alpha.15` / `0.17.0a15`, review, PR and GitHub synchronization. No agent Git, tag/release or new private-data publication.

**Completion and limits.** Traceable report or retained incident, without presumed real success rate. Control residuals are internal checks, not absolute sky errors. No comet fit, new candidate, identity, motion, WCS, photometry or clock qualification. Keep declared times; infer no mid-exposure instant or speed. No general survey. A refusal remains useful evidence. Historical sources, recipes, scores, reports and data stay intact.

**S2D-10 outcome — 16 December.** Published freeze `0baa5b93`, clean export778 Git contents excluding16 public FITS. All127 clean tests pass with one symbolic-link skip;36 new tests included. Four reader fixtures and complete synthetic workshop checked:40 profiles,160 groups,800 variants and32 registrations accepted in that workshop only. Limited real trial complete with sources/copies/evidence intact and refusals retained; no guide or threshold changes. New real results/media stay private. Initial resource/runner incidents retained separately. The [illustrated guide](docs/en/ESSAI-FITS-PAR-GROUPE.md) and tutorial79 FR/EN use synthetic data only. No motion, identity or instrument-accuracy qualification. Next: examine private refusals and controls without tuning the protocol after results. T1 and general survey stay open.

## T1-S2D-9 — complete guided pipeline on fresh synthetic images

Baseline: PR #54 (`1a150af`), version `0.17.0-alpha.13`. Check the frozen S2D-7 group model, adapter and S2D-8 registration together. Inputs are fresh synthetic NPY arrays. This does not qualify FITS reading, automatic detection, moving objects or real data.

**Recipe fixed before code.** Scenes A/B/C, eight epochs E0..E7 and five stars F1/F2/F3/C1/C2: 24 images of 384×384 pixels, 120 profiles, 480 measurement groups and 2400 variant states. Constant background 8000 ADU; whole-plane flux coefficient 200000 ADU per group and star. A: Gaussian width 2 pixels in all groups, no noise. B/C: widths [1.6,2.1,2.8,2.3] pixels in parity_00/01/10/11 order; independent normal noise with sigma 250 ADU. No x/y correlation. Invented groups and movements do not model Seestar colours or physics.

Anchors F1=(68.35,72.65), F2=(316.45,84.25), F3=(172.85,310.55), C1=(132.75,173.45), C2=(324.65,283.15). Add group offsets [(-.45,.25),(.65,-.35),(.15,.55),(-.30,-.65)] to each anchor. Base angles E0..7, degrees: [0,-.21,.34,-.18,.42,-.37,.26,-.45]. Base translations: [(0,0),(1.1,-1.5),(-1.8,2.2),(2.7,.8),(-2.2,-1.7),(1.9,2.6),(-2.8,1.3),(3.2,-2.4)]. For group q and epoch k: angle = base_angle[k]+.08*q*k/7; translation = base_translation[k]+(.35,-.25)*q*k/7. True current = Q×true reference+translation about (0,0). Each guide is its anchor transformed by the base movement alone, rounded using floor(v+.5). No fitted centre or average across groups supplies a guide.

A new independent generator integrates separable Gaussian densities over unit-square pixels using Gauss-Legendre orders 32 and 64. It imports neither production PRFs nor the historical generator. Check maximum difference <=0.0001 ADU after summing all five stars, before noise and masking. B/C: `numpy.random.Generator(PCG64(2026121609+100*s+k)).normal(0,250,shape)`, s=1/2 for B/C, one full-array draw per image. A has no draw. No historical array, noise, result or answer is reused.

C/E0 only: replace parity_10 pixels in the inclusive radius-16-to-24 background annulus around the F2 guide with NaN. This makes that group's background insufficient. Do not mask the complete disc: historical mask dilation would also block healthy groups. The reader permits exactly the declared mask and rejects all other NaN, infinity, saturation >=65000, incorrect NPY type, shape or length. Answers, true centres and inverse transforms remain separate from predictions.

**Retained contract.** Three F references determine each transform; two C controls are excluded. Retain triangle height >=20 pixels, training RMS <=1.5 pixels and each control <=1.5 pixels. C1 is inside and C2 outside the reference triangle. No global centre or R/T, substitute selection, association search, threshold change or tuning after the reserved exercise. E0 uses exactly its own measurements as reference; its identity is not independent evidence.

- [x] **TS2D9-01 — Publish and check resources.** Coordinator: FR/EN plan committed, pushed and remote commit checked before code. Pin D7/D8 sources. New work under `local/s2d9-*` on C:, no moving or cleanup. Initial disk alert at 2.7 GiB; maintainer reports space freed, then about 7.7 GiB observed. Recheck >3 GiB disk and >1 GiB available RAM before computation. No USB, real FITS or astronomical network.
- [x] **TS2D9-02 — Connect frozen engines.** Verification agent owns only `examples/validate_stellar_parity_pipeline.py`. Three phases `prepare`, `predict`, `compare`, fresh inputs, progress, source/library hashes before/after, strict manifest/array/result validation. Prediction calls frozen `fit_star`, `adapt_profiles`, `register_epoch`, retains all groups/variants, and seals results before answers. Prediction neither reads answers nor calls the generator.
- [x] **TS2D9-03 — Test with different data.** Diagnostic agent owns only `tests/test_stellar_parity_pipeline.py` and private review. Oracles on different triangles/pixels, local mask, input/source/seal corruption and incomplete batches. Forbid reserved generation during development; explicit different I/O doubles. Useful tests preserve parents and historical results. Useful FR/EN comments/docstrings and GPL-3.0-or-later in new code.
- [x] **TS2D9-04 — Freeze before reserving images.** Coordinator: guarded targeted tests, stabilized sources committed/pushed, clean export excluding 16 public FITS. Only then generate 24 fresh images and separate answers. Predict 120 profiles and 96 group registrations; seal before comparison. Sequential phases, actual PID, ten minutes per phase, peak <4 GiB, available RAM >1 GiB and disk >3 GiB. Keep interruptions/refusals/partial files; no tuning on answers.
- [x] **TS2D9-05 — Apply fixed targets.** A/B: 80 accepted profiles, 320 accepted measurement groups, 1600 accepted variants; maximum centre error <=0.5 pixel and median-bias norm <=0.15 pixel separately for each scene/group. A/B excluding E0: 56/56 registrations and 14/14 epochs accepted; maximum error on 280 true probes <=0.5 pixel. C: F2/parity_10/E0 refused with four sensitivities not run; other 39 profiles and 159 measurement groups accepted. Its registration group unavailable at eight epochs without R/T; other 24 groups accepted. Expected totals: 119 accepted profiles, 479 accepted measurement groups, 88 accepted registrations and 8 unavailable. Eleven valid E0 identities are constructed. Distinguish complete reports from passed targets: code 2 can mean failed targets rather than a technical failure. Stratify bias/errors without averaging groups.
- [x] **TS2D9-06 — Explain and deliver.** Documentation agent owns `docs/VALIDER-CHAINE-PAR-GROUPE.md`, English mirror, appended tutorial 78 FR/EN and `docs/images/chaine-par-groupe.svg`. Preserve 77 chapters and historical guides. Explain guidance, measurements, controls, annulus mask, E0 and synthetic scope; same examples/units/limits FR/EN, described diagram and accompanied age-10 pedagogy. Coordinator owns README, ROADMAP, CHANGELOG, VERSIONING and SemVer `0.17.0-alpha.14` / `0.17.0a14`, review, PR, publication and clean-copy synchronization. No agent Git, tag/release or added `gar` command.

**Report scope.** `synthetic_image_pipeline_targets_passed` reports only these targets; `synthetic_image_pipeline_qualified` repeats that verdict for this precise guided synthetic domain. Parent flags retain their own limited contracts. Always `fits_reader_qualified=false` and `real_images_authorized=false`, with no real-data receipt. Success establishes no automatic detection, sky accuracy, UTC qualification, moving-object recovery or cause of real refusals. Retain a complete failure as a result. Any later real-copy trial needs a separate scope and fixed criteria; T1 and the archive survey stay open.

**S2D-9 outcome — 16 December.** Stabilized sources `e4ee982a` published; clean export of 773 verified Git contents without 16 FITS. All 91 clean tests pass (48 new, 43 historical); one symbolic-link test is skipped. Reserved images are generated only after the published freeze. All three phases return 0 under actual-PID monitoring, without incident or source/input changes. Predictions are sealed before answers. A/B meet 56/56 registrations and 14/14 non-E0 epochs; maximum mapping error 0.310254 pixel on 280 true probes. Maximum A/B centre error: 0.317870 pixel; maximum scene/group median-bias norm: 0.026101 pixel. C refuses exactly the planned measurement group and blocks eight registrations without R/T; other groups remain accepted. Totals: 119 accepted profiles, 479 measurement groups; 2395 accepted variants, 1 refused, 4 not run; 88 accepted registrations and 8 unavailable. Eleven E0 identities are not independent. Qualification covers only the declared guided synthetic domain; no FITS reader, detector, motion, instrument accuracy or real image qualified. The [illustrated guide](docs/en/VALIDER-CHAINE-PAR-GROUPE.md) and tutorial 78 FR/EN explain these limits. Next decision: prepare a limited real-copy trial with fixed guides, references, controls, declared timing and acceptance rules. This benchmark alone authorizes no general automatic survey. T1 stays open.

## T1-S2D-8 — independent group registration and controls

Baseline: PR #53 (`d2c0123`), version `0.17.0-alpha.12`. Retain four distinct S2D-7 centres. Define four registrations without averaging centres or transformations. This stage checks declared coordinates only; it qualifies no pixel pipeline and grants no real-image receipt.

**Fixed contract.** Three training references F1/F2/F3 fit each transform; independent controls C1/C2 never enter the fit. Distinct roles fixed before analysis, same labels in each group. Explicitly copy the historical SVD rigid formula: reference = R × current + T, determinant +1, no scale, shear, association search or replacement. Retain minimum triangle height 20 pixels, training RMS <=1.5 pixels and each control <=1.5 pixels. Historical models, sources and thresholds stay unchanged.

Separate API: `register_epoch(current_by_group, reference_by_group, training_labels=..., control_labels=..., is_reference=...)`. Each dictionary contains `parity_00/01/10/11`, then five labels and measurements `{accepted, centre_native_pixels}`. `adapt_profiles` extracts the exact S2D-7 format through its frozen validator without calculating centres. Each group requires all five current/reference measurements accepted. Refuse that group when required; still diagnose others. A complete epoch requires all four groups. No global R/T, registration covariance, intergroup covariance, identity or motion validation.

E0 is identity by construction, never an independent control. With `is_reference=true`, current measurements must exactly match reference measurements before imposing identity. A refused reference blocks its group at every epoch; no fallback. Never replace nonfinite coordinates, inconsistent roles or incomplete inputs with zero. Retain four states/reasons. Outside-triangle controls carry descriptive extrapolation markers, not a new acceptance threshold.

**Internal coordinate-only reserved exercise.** Generate only after stabilized sources are published, never during development. Generation parameters are known and fixed here; claim no external certification or generator blindness. Four scenarios A/B/C/D, eight epochs each, four groups: 32 epochs and 128 states. A is nominal. B adds (+6,−4) pixels to current C2 in parity_01 at E3, leaving its accepted flag true to test control rejection. C refuses F2 in reference parity_10 at E0, blocking that group for eight epochs. D places reference parity_11 training points at (70,180),(190,180),(310,180) before noise to test degenerate geometry; other groups stay nominal.

Native anchors: F1=(60.2,60.4), F2=(330.5,65.6), F3=(190.7,335.8), C1=(120.2,160.3), C2=(336.4,300.9). Add group offsets (x,y), ordered parity_00/01/10/11: F1=[(−.6,.3),(.8,−.4),(.2,.7),(−.4,−.6)]; F2=[(.4,−.2),(−.7,.5),(.6,.1),(−.2,−.8)]; F3=[(−.3,−.5),(.5,.6),(−.8,.2),(.7,−.1)]; C1=[(.2,.4),(−.6,−.3),(.3,−.7),(−.5,.8)]; C2=[(−.7,.1),(.4,−.6),(−.1,.5),(.8,.3)]. D replaces only its faulty group's three training positions.

Base angles E0..7, degrees: [0,.18,−.27,.39,−.44,.31,−.56,.47]. Base translations: [(0,0),(1.3,−1.8),(−2.4,2.7),(3.2,1.1),(−2.9,−2.1),(2.4,3.6),(−3.6,1.7),(4.1,−2.8)]. For group index q=0..3 and epoch k=0..7: angle=base_angle[k]+.12×q×k/7; translation=base_translation[k]+(−.7,.6)×q×k/7. True current=Q×true reference+translation, rotating about (0,0). These different group motions are invented software cases, not a physical Seestar model.

Add Gaussian noise with standard deviation .03 pixel to each coordinate using `random.Random(2026121610 + 1000*s + 100*q + 10*k + i).gauss(0,.03)`: s=0..3 for A..D, i=0..4 for F1,F2,F3,C1,C2; successive x then y draws. At k=0, current measurements exactly copy reference measurements. Keep true positions, inverses Q.T/−Q.T×T and expected states in separate answers. Reuse no array, pixel, FITS or old reserved input.

- [x] **TS2D8-01 — Publish and preserve.** Coordinator: FR/EN plan committed, pushed and remotely verified before code. Pin prior sources; new private files under `local/s2d8-*` on C:, disk reserve >3 GiB. Retain D: and old results without moving/cleanup. No USB or catalogue.
- [x] **TS2D8-02 — Isolate registration.** Engine agent owns only `examples/register_stellar_parities.py`. Explicit copy of the small historical rigid formula, with lineage/invariant checks; no detector import or image fitting. Profile adapter uses frozen S2D-7 validator `16c6558a` without changing it. FR/EN API/reasons/limits, GPL-3.0-or-later and copyright holder.
- [x] **TS2D8-03 — Test without exposing reserved inputs.** Verification agent owns `examples/validate_stellar_parity_registration.py`, `tests/test_stellar_parity_registration.py`, `tests/test_stellar_parity_registration_validation.py` and private notes. Different-triangle rotation/translation oracles, excluded controls, refused reflection/scale, per-group admission, exact E0 identity, extrapolation, changed sources/inputs and incomplete ledgers. Fake profiles establish no pixel fitting. Never call the reserved generator or use its measurements/answers during development; I/O fixtures use different coordinates and explicit seeds.
- [x] **TS2D8-04 — Freeze then reserve.** Coordinator: targeted tests, published stabilized sources and clean export excluding 16 FITS. Only then prepare 32 inputs/separate answers, predict 128 states and seal the complete ledger before comparison. Hash sources/libraries/inputs before/after; retain refusals/interruptions. Heavy computation sequential with actual PID, ten minutes, peak <4 GiB, available RAM >1 GiB and disk >3 GiB.
- [x] **TS2D8-05 — Check fixed targets.** A: 28/28 accepted non-E0 registrations, 7/7 complete non-E0 epochs; maximum mapping error <=0.5 pixel on each group's five true positions outside E0. B: refuse faulty parity_01/E3 control, retain other three accepted groups, E3 not accepted. C: parity_10 unavailable at eight epochs without R/T, retain other three groups, no complete accepted epoch. D: same for degenerate parity_11. Valid E0 identities explicitly non-independent; verify nominal C1 interior/C2 extrapolated markers. Retain every failure without tuning criteria/generator. A complete report can return 2 when targets fail; distinguish `complete` and `coordinate_targets_passed`. Always `pixel_pipeline_qualified=false` and `real_images_authorized=false`, with no real receipt.
- [x] **TS2D8-06 — Explain and integrate.** Documentation agent owns `docs/RECALER-PAR-GROUPE.md`, English mirror, tutorial 77 FR/EN and `docs/images/recalage-par-groupe.svg`. Preserve 76 chapters and historical guides. Explain three training references/two controls, four matrices, identity by construction, extrapolation and declared-coordinate scope. Project writing standards, accompanied age-10 pedagogy, matching FR/EN examples/commands/limits; no real image or invented screenshot. Coordinator owns README, ROADMAP, CHANGELOG, VERSIONING and SemVer `0.17.0-alpha.13` / `0.17.0a13`, review, PR and synchronization. No agent Git, tag/release or new `gar` command.

Completion: group-registration contract and complete coordinate-only reserved results, or retained failure. This establishes no stellar recovery, astrometric accuracy, moving-object detection or pixel-pipeline qualification. Before real use, a fresh image-based reserved exercise must check the full measurement/registration chain with references/controls fixed beforehand. T1 stays open.

**S2D-8 outcome — 16 December.** Published sources `6e629e15`, clean export of 768 verified files excluding 16 FITS. All 60 targeted tests pass, including 56 new checks, without reserved generation during development. Reserved coordinates generated only after published freezing. Three stages return 0 under actual-PID monitoring, intact sources/inputs and predictions sealed before answers. A passes 28/28 groups and 7/7 non-E0 epochs, maximum 0.087358 pixel over 140 true probes. B refuses the planned control while retaining three groups; C/D each block eight states without fallback R/T. The 128 states include 111 accepted, one refused and 16 expected unavailable. The 14 valid E0 identities are not independent controls. The [illustrated guide](docs/en/RECALER-PAR-GROUPE.md) and tutorial 77 FR/EN distinguish counts and limits. No pixel, identification, real motion or instrumental accuracy qualified. Next reserved work must check the whole pipeline on fresh synthetic images before real copies. T1 stays open.

## T1-S2D-7 — independent group centres and shapes, on synthetic inputs

Baseline: PR #52 (`58924a8`), version `0.17.0-alpha.11`. S2D-6 shows centre/width sensitivity within its synthetic domain, not a real cause. Build a separate model while retaining historical calculations, criteria, sources and results. This open stage authorizes no real image, reserved qualification or general survey.

**Explicit new contract.** Native groups p00,p01,p10,p11 use (y modulo 2,x modulo 2), each with its own centre and shape. Create no physical colour, stellar identity, mean centre, cross-group covariance or common point. Return four documented groups with no global position accidentally usable by old registration. Accept a synthetic star only when all four groups pass.

Each group fits x/y centre, log(sigma_x), log(sigma_y), rho, nonnegative response, background and two slopes: nine complete parameters. Constant-background cases use seven. Keep native 49×49 window, annulus 16–24, nonfinite or >=65000 mask, noise max(1,1.4826×MAD), minimum 100 annulus pixels and 25 fitting pixels per group. Fix weights across variants. Start at guide with sigma_x=sigma_y=3.5 and rho=0; no detection or extra start. Bounds: centre ±6, sigma 0.5–4, rho ±0.8. Retain wide_start BVLS/TRF methods, tolerances and derivatives, maximum 300 nfev and 4000 calls. Full conditional covariance: full rank, normalized condition<=1e8, weighted RSS/dof<=5, valid-pixel peak/noise>=5 and maximum formal centre error<=0.5 pixel.

**Five variants per group.** Primary radius 12, radii 10/14, 3×3-dilated mask and constant background. Each variant retains free shape and the same guide start. Its distance to its own group primary must be <=0.5 pixel. A refused primary blocks only its group's other four variants; still examine other groups. Preserve 20 slots including not-run states. This separate contract does not reproduce the old nine shared-centre variants. Cross-group distances stay descriptive, not errors against a nonexistent common centre. Replace no historical threshold.

**Fresh open exercise.** Exactly 32 arrays of 81×81 pixels, one isolated signal each. Keep S2D-6 C/F/N factors but generate fresh arrays: P0 c0=(40.25,40.75), P1 c0=(41.60,41.10), coordinates(x,y). C0: all centres c0; C1: x−1 for p00/p11 and x+1 for p01/p10. F0 circular sigmas 2 throughout; F1 sigmas 1,2,3,2; rho=0. Background 8000 ADU, integrated coefficient 200000 ADU per group, distinct from sampled-pixel sum. N0 noiseless; N1..3 Gaussian noise with sigma 250 ADU. Seed=2026121507+10×P+N; pair noise across four C/F combinations at fixed P/N. Independent GL32/64 integration, retain order 64, difference<=0.0001 ADU/pixel after flux. No FITS, real background, old array or old reserved input reused.

- [x] **TS2D7-01 — Publish and preserve.** Coordinator: FR/EN plan committed, pushed and remotely verified before code; pin historical sources and S2D-6 evidence without recalculation. New private work under `local/s2d7-*` on C: because D: is below reserve. Retain existing D: files; no moving or cleanup.
- [x] **TS2D7-02 — Isolate calculations.** Engine agent owns only `examples/guided_stellar_prf_by_parity.py`. Reuse exact PRF adapter `10793acd` without changing it or historical models. Explicitly copy useful numerical controls with nine/seven full columns. Preserve global coordinates/parities without flipping or resampling. Useful FR/EN comments/docstrings, GPL-3.0-or-later and copyright holder.
- [x] **TS2D7-03 — Verify and prepare the exercise.** Verification agent owns only `examples/validate_stellar_prf_by_parity_open.py`, `tests/test_guided_stellar_prf_by_parity.py`, `tests/test_stellar_prf_by_parity_open.py` and assigned private notes. Independent erf oracle for separable cases; independent conditional quadrature for correlated elliptical unit cases. Check units, rank/covariance, single start, refusals and 20 states, changed sources/inputs, incomplete results, seals and overwrite refusal. Fake-profile I/O tests establish no numerical recovery.
- [x] **TS2D7-04 — Freeze and reproduce.** Coordinator: targeted tests, stabilized sources published then a clean export excluding 16 FITS. Separate prepare/predict/compare commands with answers in a distinct file. Seal predictions and complete ledger before comparison. Hash code, libraries and inputs before/after; retain refusals and interruptions. Heavy computations sequential under actual-PID monitoring: ten minutes, peak<4 GiB, available memory>1 GiB and disk>3 GiB. Do not use only the Windows launcher PID for computation peak.
- [x] **TS2D7-05 — Interpret without tuning.** Compare each centre with its own group's answer. Declared open targets: 32 accepted profiles and 128 centres, each error<=0.5 pixel and median-bias norm<=0.15. Retain failures; do not adjust to pass these known inputs. Presume no achieved recovery rate. No global centre or registration; an open pass grants no real-data receipt.
Preparation/prediction: code `0` for complete, intact execution; otherwise `2`. Comparison retains `complete=true` for a complete report and states `open_targets_passed` separately. Return `2` when open targets fail, even with a complete report; distinguish this from a technical or incomplete failure. No real-data receipt.

- [x] **TS2D7-06 — Explain and integrate.** Documentation agent owns `docs/MESURER-PARITES-INDEPENDANTES.md`, English mirror, tutorial 76 FR/EN and `docs/images/parites-independantes.svg`. Preserve 75 chapters and all historical guides. Explain the distinct contract, synthetic inputs and future qualification. Accompanied beginners from age 10, project writing standards, matching commands/values/limits in both languages. Coordinator owns README, ROADMAP, CHANGELOG, VERSIONING, SemVer `0.17.0-alpha.12` / `0.17.0a12`, review then PR and synchronization. No agent Git, tag/release or `gar` command change.

Completion: 20 states per profile, intact results/checks and illustrated FR/EN outcome, including any failures. Only then define references/controls for future per-group registration and a fresh reserved qualification before real analysis. T1 stays open. No USB, astronomical network, new real media or instrumental calibration.

**S2D-7 outcome — 15 December.** Published sources `e0c33658`, clean export of 761 verified files without the 16 FITS. All 191 checks pass, including 68 new checks; the initial Windows warning remains retained. Three complete stages under actual-PID monitoring, without prohibited events. All 32 profiles, 128 centres and 640 variants are accepted; maximum error 0.313180 pixel and open targets passed. Predictions sealed before answers; sources and arrays intact. The tiny global median bias mixes noiseless/noisy centres and establishes no physical precision. Each centre retains its group. The [illustrated guide](docs/en/MESURER-PARITES-INDEPENDANTES.md) and tutorial 76 FR/EN provide commands, states and limits. This domain/draws differ from S2D-6: no controlled recovery-rate comparison. No registration, global centre or real-image receipt. Next define per-group references/controls, then a fresh reserved qualification before real images. T1 stays open.

## T1-S2D-6 — isolate model assumptions with synthetic inputs

Baseline: S2D-5 merged by PR #51 (`6d52b61`). Metadata qualifies neither physical geometry nor the cause of refusals. Separate centre, width and noise before another real profile. This is an open diagnostic with known factors, not a reserved qualification, calibration, false-positive estimate or moving-object search.

**Recipe fixed before code.** Exactly 32 arrays of 81×81 pixels, each with one isolated source. Cross binary factors C (centres), F (shape), two origins P and four noise realizations N. Coordinates (x,y) start at zero; groups p00,p01,p10,p11 use (y modulo 2,x modulo 2), without physical colour names. P0: c0=(40,40); P1: c0=(41,41). Guide always c0. C0: all centres equal c0. C1: horizontal offset −1 pixel for p00/p11 and +1 for p01/p10. F0: sigma_x=sigma_y=2 throughout; F1: circular sigmas 1,2,3,2 in that order. Zero correlation. Constant background 8000 ADU; integrated flux coefficient 200000 ADU per group, not its sampled-pixel sum. No added slope, saturation, missing values or clipping. N0 has no noise; N1,N2,N3 have independent Gaussian noise with standard deviation 250 ADU. Seed  = 2026121406 + 10×P +N for N=1..3. Reuse one noise array across four C/F combinations for each P/N. Eight noiseless and 24 noisy cases. Generic values do not reproduce real measurements.

- [x] **TS2D6-01 — Publish and assign.** Coordinator: FR/EN plan, commit and remote verification before code. Diagnostic agent owns only `examples/diagnose_parity_model.py`. Verification agent owns only `tests/test_parity_model_diagnostic.py` and assigned private notes. Documentation agent owns `docs/DIAGNOSTIQUER-CENTRE-PARITES.md`, English mirror, tutorial 75 FR/EN and synthetic `docs/images/diagnostic-centre-parites.svg`. Coordinator owns versions, status, integration, sequential execution and publication. Agents do not use Git.
- [x] **TS2D6-02 — Generate and seal.** Separate recipe without changing or replacing wide_start, its parents or thresholds. Integrate Gaussians by Gauss–Legendre 32/64 without production PRF; retain order64. Maximum 32/64 difference ≤0.0001 ADU per pixel after flux scaling. Input manifest, separate answers, recipe/source/library hashes and NPY arrays; no real FITS. Refuse overwrites, links and outputs outside `local/` under the declared base. Retain partial failures.
- [x] **TS2D6-03 — Observe without tuning.** Separate prepare, predict and compare commands. Call unchanged `fit_star` once per image; retain all nine variants, refusals and not-run states. Seal all predictions and their ledger before comparing answers. Verify sources/inputs before and after; incomplete or changed artifacts fail rather than produce a normal summary. No rejection rate is required. For C1, c0 is only a conventional mean: no true shared centre exists for a physical error.
- [x] **TS2D6-04 — Check and reproduce.** Useful tests: independent analytic integral, paired noise, identifiers/counts, changed artifacts, changed sources/inputs, refused outputs and incomplete states. Publish stabilized sources then reproduce from a clean export without the 16 public FITS. Heavy calculations remain sequential; retain S1 budgets (ten minutes, peak <4 GiB, available memory >1 GiB), with disk reserve checked. Do not replay old reserved inputs or recompute historical results. If the two aligned noiseless controls fail, inspect generation/conventions without tuning thresholds.
- [x] **TS2D6-05 — Explain and integrate.** Summarize 32 cases by factors, including refusals, conditional offsets and limits; retain unexpected outcomes. Compare C0/F0/N0 controls, noise only, centres only, shapes only and interaction. Synthetic sensitivity establishes no real cause. Bilingual illustrated guide/tutorial for accompanied beginners from age 10, with project writing standards; preserve 74 chapters. Planned version `0.17.0-alpha.11` / `0.17.0a11` identifies this experimental tool; no `gar` command changes or tag/release. Commit/push, review and PR; synchronize active copies.

Completion: 32 intact inputs/results, or retained incomplete failure; factor summary and interpreted controls. No new estimator, tuning, real guides, astronomical request, real pixel, USB or general survey. Real images/private evidence retained. T1 stays open; another profile needs a separate plan and qualification.

**S2D-6 outcome — 15 December.** Published sources (`7e9ad2f`), clean export of 754 verified files without the 16 FITS, and 166 passing checks. All three stages finish without incident under actual-PID monitoring. The 32 cases retain 288 states and 56 contrasts, sealed before comparison; sources and inputs intact. All eight C0/F0 cases pass, with and without noise. C1/F0, C0/F1 and C1/F1 are all refused (eight each). Both aligned noiseless controls pass. This shows sensitivity in this synthetic domain, without establishing a real cause. A next hypothesis could use separate centres/shapes per group; define references, controls and a new reserved qualification before any real trial. No tuning or new profile performed here. Bilingual illustrated guide and tutorial 75; T1 stays open.

## T1-S2D-5 — examine the declared geometry of parity groups

Baseline: resume merged by PR #50, commit `e33debb`. Local execution is complete but stellar criteria are not met. Detailed diagnosis stays private. Before choosing another model, check what the metadata can name in the mosaic.

A parity group uses even/odd row and column indices. A declared colour is not a measured physical response. No calculation, threshold, guide, reference or result changes. Keep `0.17.0-alpha.10`; commits trace commands/documents. No new profile or displacement is calculated.

- [x] **TS2D5-01 — Seal inputs.** Coordinator: pin the S2D-4 report, sources and eight already selected copies. Agents may only reread JSON/code. Do not traverse archives to create another session.
- [x] **TS2D5-02 — Reread headers only.** Coordinator: use unchanged `gar.inventory.inspect_file` on eight explicit manifest paths. Also compare existing captured header cards tied to the same copy hashes. No recursive traversal or image decoding. Keep files read-only and reject image-decoder calls. Check sources/copies before and after. Full headers/raw cards stay private. Examine only dimensions, BAYERPAT, XBAYROFF, YBAYROFF and availability of useful geometry information; absence remains unknown. No USB, catalogue or astronomical network.
- [x] **TS2D5-03 — Examine conditional interpretations.** Diagnostic agent: private `local/s2d5-control/diagnostic-review.md`. Compare recorded parity groups with declared pattern without refitting centres. Colour mapping requires known reading direction and origin. Do not turn a missing offset into zero. This comparison confirms neither atmosphere, sensor behaviour nor software error.
- [x] **TS2D5-04 — Verify without new measurement.** Verification agent: `local/s2d5-control/verification-review.md`. Check eight paths, hashes, read-only access, zero decodes, no network and retained results. Reuse an existing synthetic example to teach the same reader without another fit or injection. Inventory is descriptive, not astrometric qualification.
- [x] **TS2D5-05 — Explain and decide.** Documentation agent: `docs/EXAMINER-GEOMETRIE-PARITES.md`, English mirror and tutorial 74 FR/EN. Preserve 73 previous chapters and historical guides. Illustrate with a fictional grid and text descriptions; no new public real data/media. Coordinator: affected status, established/unknown metadata facts, separate next hypotheses, review and PR. Keep project FR/EN standards and limits; no physical or causal qualification claimed.

Publish/verify this plan before additional reads. Private writes/results stay in the authorized D: base. Agents do not Git/publish, change code or read pixels. Coordinator owns commands, checks and publication.

**S2D-5 outcome.** Targeted reading completed without pixel decoding; copies, sources and results retained. Historical captures complement the filtered summary and remain linked to the same files by hash. These declarations cannot qualify physical origin, orientation or response. No cause of stellar refusals is established. The [illustrated guide](docs/en/EXAMINER-GEOMETRIE-PARITES.md) and tutorial 74 explain unknowns with a synthetic example. Before another real profile, plan a separate synthetic diagnostic of the shared-centre assumption across parity groups; that alone will establish no sensor cause. T1 remains open.

## 14 December resume — complete TS2D4-08 on eight local copies

PR #49 is merged at `0367685`. Disk resources are restored. Five active checkouts are synchronized; the installed package reports `0.17.0a10`. Imports work and exact receipt `7c6672a2` is admitted before pixels. This check opened no image.

This resumes the published protocol. No scientific source, value, mask, guide, reference or criterion changes. Keep `0.17.0-alpha.10`; new commits identify execution and documentation. No known reserved replay, USB, catalogue, astronomical network or general survey. New real results and media stay private.

- [x] **RS4-01 — Restore and verify.** Coordinator: synchronize without overwriting, check versions, known disk/memory resources and image-free imports. Preserve former allocation failures as historical evidence without an invented cause.
- [x] **RS4-02 — Verify evidence before pixels.** Coordinator: hash the receipt, frozen sources, libraries, five parents, manifests and reserved arrays without decoding. Check eight copies, their local originals and 40 sealed guides. No new choice or original storage access.
- [x] **RS4-03 — Run one bounded pass.** Coordinator only: prepared private guard, new `local/s2d4-real-first` output, one decode per frame and five profiles. Unchanged S1 guards: ten minutes, peak below 4 GiB, available memory above 1 GiB and loading/disk reserves. Retain progress, refusals and interruptions. No comet fit, motion, UTC or absolute-astrometry qualification.
- [x] **RS4-04 — Review without refitting.** Diagnostic agent: only private `local/s2d4-resume-2026-12-14/diagnostic-review.md`. Verification agent: `verification-review.md` in that same directory. Read JSON/CSV, resources and hashes; no new FITS, fit, tuning or choice. Distinguish complete execution, admitted profiles and E0 identity by construction. Internal review is not independent scientific certification.
- [x] **RS4-05 — Explain and publish.** Dedicated documentation agent: `docs/ESSAYER-DEPART-STELLAIRE-LARGE.md`, English mirror and tutorial 73 in both languages. Preserve the 72 historical chapters. Use previously verified synthetic figures with descriptions; no invented screenshot or new public real image. Explain commands, verifiable outcomes, refusals and resumption under project writing rules. Coordinator: README, CHANGELOG, VERSIONING and affected status, privacy/evidence checks, commit, push and PR integration.

Agents do not commit, branch or change parameters. Heavy work remains sequential. The coordinator checks shared quota between steps; stop safely at 50% remaining without artificial consumption. Publish this addition before real execution.

**Resume outcome — bounded execution complete.** Disk capacity, installed version and numerical imports are verified. The same pinned receipt and selected copies are intact. The guarded local pass completes; final integrity and resource checks pass. Stellar acceptance criteria are not satisfied, so reference comparisons remain unavailable. Detailed real measurements and figures stay private. No absent star, physical cause, comet motion or astrometry is inferred. Internal reviews agree; no fit or parameter has been changed. The [illustrated guide](docs/en/ESSAYER-DEPART-STELLAIRE-LARGE.md) and tutorial 73 explain states with synthetic data. Documentation and PR integration complete RS4-05; T1 remains open.

## T1-S2D-4 — try a wider stellar start with a new reserved benchmark

Baseline: PR #48 merged into `main`, commit `2a0e10e`, version `0.17.0-alpha.9`. S2D-3 recovers 118 of 120 required centres. Two radius-10 cases stay at their guide with zero responses. Their full numerical cause remains open; the now-known reserved set cannot qualify a tuned replacement.

**New hypothesis.** A single start with sigma_x = sigma_y = 3.5 native pixels may help when a guide is offset. Improvement is not established. Final model, bounds and all acceptance criteria remain those of S2D-3. Preserve that profile and its results. A new start receives separate files and distinct reserved data.

- [x] **TS2D4-01 — Preserve and seal.** Coordinator: preserve all five S2D-3 Python files, its failed receipt and reports. Reuse exactly the same 40 private guides, F={U3,F2,C2}, C={U1,C1}, E0 reference, evidence and copies. Link to the S2D-3 selection seal before fitting. No post-residual choices. Only eight local copies; no USB, catalogue or astronomical network. No new public real media.
- [x] **TS2D4-02 — Isolate the new profile.** Engine agent: new `examples/guided_stellar_prf_wide_start.py` and `examples/measure_guided_stars_wide_start.py`. Preserve the previous calculation in an explicit separate copy. Only permitted scientific differences: one 3.5-pixel initial width instead of 2, and a distinct profile identifier. Initial centre remains the guide and rho remains 0. No peak search, extra start or result-dependent mask. Inventory naming, provenance and output differences; they alter no calculation. Do not modify or redirect historical functions in memory.
- [x] **TS2D4-03 — Keep criteria.** Apply TS2D3-02 through TS2D3-05 in full, except the explicitly replaced initial width. Same PRF `10793acd`, native 49×49 windows, parities, annulus 16–24, fixed weights, masks and saturation 65000. Same BVLS/TRF, complete parameters, calls, bounds, rank, condition, valid-pixel peaks, weighted RSS/dof, covariance and nine variants. Single-parity cases still start at the primary centre with its shape fixed. Keep 0.5-pixel and 1.5-pixel control limits, E0 and extrapolation. Old zero responses remain S2D-3 refusals.
- [x] **TS2D4-04 — Develop on distinct open synthetic fixtures.** Verification agent: `tests/test_guided_stellar_prf_wide_start.py`, `tests/test_guided_stellar_measurement_wide_start.py`, `examples/validate_stellar_prf_wide_start.py`. Use independent erf-integrated open fixtures with widths (1.2,1.3), (2.4,2.2), (1.2,2.8), (2.8,1.2), fractional phases and all four ±4 guide corners. Open seed `2026121311`, parity backgrounds/responses/noise, no unintended saturation. Examine responses, convergence and nine sensitivities; do not require the old profile to fail. Test new receipt, sources, profile identity and pre-pixel guards. Reuse unchanged historical tests and open demonstration in new outputs. Do not tune on any former reserved array or answer.
- [x] **TS2D4-05 — Seal entirely new reserved data.** Same verifier: seed `2026121310`, same eight families A1/A2/A3/S1/S2/S3/S4/S5, eight epochs, five targets and 64 witnesses. New native anchors: (66.41,80.27), (303.73,68.59), (195.13,303.87), (78.67,265.11), (312.29,241.43). Translations: (0,0), (1.7,-2.3), (-2.6,3.7), (3.9,1.4), (-3.2,-2.7), (2.6,4.1), (-4.1,1.9), (4.7,-3.2). Angles in degrees: 0, 0.29, -0.31, 0.54, -0.48, 0.24, -0.62, 0.43. All other domains, amplitudes, A3 saturation patterns, stress cases and criteria remain those of S2D-3. Write/hash the full specification before rendering. Independent 64/128 midpoint integration with Richardson, difference ≤1e-4 per unit flux, bounded blocks; no production PRF or old image reuse. Keep answers separate.
- [x] **TS2D4-06 — Freeze before prediction.** Coordinator: publish stabilized sources and verify remote commit. Reproduce open data from a clean export using prepared dependencies. Run heavy work sequentially: tests, rendering, then each prediction batch. Retain unchanged S1 resource monitoring, plus observation of Windows commitment. Do not attribute the former allocation failure without evidence. Dedicated D: source/evidence/cache storage; only small Git writes on C:, without automatic collection. Retain interruptions.
- [x] **TS2D4-07 — Decide using only the new reserved benchmark.** Save/hash every prediction before opening truth. Keep exactly TS2D3-08 gates: 120/120 recovered, error ≤0.5 pixel, median-vector bias norm ≤0.15, zero/64 witnesses, 21/21 nominal nonreference registrations, bad associations/controls and refused reference blocked. Retain stress bias and refusals. Receipt requires complete predictions and intact sources/inputs. No tuning after these answers; failure blocks real measurements.
- [x] **TS2D4-08 — Measure copies only after passage.** Coordinator: pin current receipt, identical sources/parameters/libraries and preserved historical evidence. Preflight eight copies before pixels; one decode per frame, five profiles, progress and final integrity. Same guards, refusals, codes and invalidation as S2D-3. No comet, motion, identity, UTC or absolute-astrometry qualification. A conditional position cannot identify a star.
- [x] **TS2D4-09 — Document and integrate.** Dedicated documentation agent: `docs/ESSAYER-DEPART-STELLAIRE-LARGE.md`, English mirror, tutorial 72 and exact synthetic figures. Preserve tutorial71 and previous guides. Apply project FR/EN writing/checking rules; distinguish hypothesis, open exercise and new reserved benchmark. Coordinator: `0.17.0-alpha.10` / `0.17.0a10`, CHANGELOG, affected MD, review and PR. No extra gar command, new public real data, tag or release. Check quota; safe stop at 50% remaining.

Ownership: engine on two new recipes; verifier on two tests and new benchmark; documentation on the six named supports. Coordinator owns private provenance, resources, version, freezes, comparison, conditional real execution and publication. Agents do not commit, branch or publish. New Python retains GPL-3.0-or-later and useful FR/EN explanations. Publish this plan before code.

**13 December outcome — nominal qualification passed; real execution deferred.** Plan `22488ef`, metadata `d90585e` and clarification `20d3605` precede the published source freeze `9845646`. Only the initial native sigma changes to 3.5; earlier sources, thresholds and results stay intact. C: is nearly full, so publication uses GitHub Git objects and evidence stays on D:. Local C: synchronization remains pending.

The clean export checks all 745 source file contents and excludes 16 public FITS without downloading them. The first export attempt is retained: checkout CRLF required conversion to raw Git LF in 56 non-Python files. All parent/new Python bytes remain exact. Clean tests give 402 passes, including 123 new tests, with two Windows-link skips. Prepared dependencies are reused. Astropy configuration/cache use its explicit context API. The open pathway admits 40 profiles and seven nonreference registrations; E0 remains identity by definition.

Fresh reserved seed `2026121310` produces 128 arrays under monitoring, in about 281.302 seconds, peak below 58 MiB. Nine prediction batches and their aggregate are sealed before answers. Sources and inputs remain intact. The receipt admits 120/120 nominal centres, 21/21 nonreference registrations and zero accepted among 64 star-free witnesses. Maximum nominal centre error is 0.041392 pixel; median-vector bias norm is 0.000285320 pixel. This qualifies only the declared synthetic domain. Different reserved data prevent a causal claim from 118/120 to 120/120.

Stress limitations remain: an admitted S3 blend has 0.551683-pixel error; two S5 profiles fit another simulated star about 20 pixels away. Bad S5 comparisons and the refused S4 reference are blocked. A fitted centre establishes no physical identity or complete uncertainty budget.

**TS2D4-08 is not executed.** The engine admits the exact current receipt before pixels. Another import check fails in OpenBLAS after ten allocation retries. Its cause is not established. Independent standard-library recounting confirms the receipt. Numerical qualification and available machine resources are separate gates. No real FITS pixels, comet motion, USB or astronomical network in this batch. The real plan, unchanged 40-guide selection and receipt are saved.

The [FR/EN guide](docs/en/ESSAYER-DEPART-STELLAIRE-LARGE.md), tutorial 72 and two exact synthetic output figures retain all limits and reproduction steps. These rendered PNG bytes match the earlier open example; no visual improvement is claimed. PR #49 carries reviewed publication. TS2D4-09 retains local C: synchronization pending restored capacity. Resume only after resource checks, source/data hashes and receipt match; do not tune or replay reserved predictions. No new `gar` command, tag, release or general archive analysis.

## T1-S2D-3 — measure five guided references and check registration

Baseline: merged PR #47, commit `87bb395`, version `0.17.0-alpha.8`. The PRF primitive is checked on open arrays. Stellar centring remains a new experiment. This batch measures no comet or other moving-object displacement.

**Limits.** Historical engines, thresholds, scores and results stay frozen. New files use their own criteria fixed below. Only eight already selected local copies; no USB, catalogue or astronomical network. New real images/measurements stay private. A fitted position or successful control confirms neither identity nor absolute astrometry.

- [x] **TS2D3-01 — Seal the pool and roles.** Coordinator: reuse exactly the 40 previously diagnosed S2D-1 guides. Fix E0 as reference, F={U3,F2,C2}, C={U1,C1}. Earlier names retain provenance identity; C2 now belongs to F only in this new protocol. Controls lie outside the triangle; retain this extrapolation. No exchange after residuals, new guide or reference change. Pin diagnostic, diagnostic plan, preparation and S1/S2A evidence. Add the qualification receipt after the reserved benchmark without changing guides or roles.
- [x] **TS2D3-02 — Build the separate profile.** Engine agent: new `examples/guided_stellar_prf.py` and `examples/measure_guided_stars.py`. Reuse unchanged PRF adapter `10793acd`, Photutils 3.1.1 and tested SciPy. Native 49×49 window, extraction integer `floor(coordinate+0.5)`. Circles remain centred on the fixed fractional guide, without peak searching. Mask nonfinite values and values ≥65000; no interpolation or pixel modification. Dilate that combined mask once with a 3×3 square. Background: radius-16–24 annulus, at least 100 usable values per parity. Compute `max(1 ADU,1.4826×MAD)` once per parity; fixed weights for every variant. This is a background proxy, not calibrated photon noise.
- [x] **TS2D3-03 — Fix fitting and bounds.** Five nonlinear parameters: guide x/y offsets, log(sigma_x), log(sigma_y), rho. Bounds: ±6 pixels per coordinate, sigma from 0.5 to 4 pixels, rho from −0.8 to +0.8. Single start: guide, sigma 2, rho 0. Each evaluation solves four nonnegative Bayer responses, four backgrounds and two common slopes. Normalised columns, dense exact BVLS `lsq_linear`, tolerance `1e-10`, maximum 100 iterations. Outer `least_squares`: TRF, linear loss, three-point Jacobian, `diff_step=1e-4`, Jacobian scaling, `1e-8` tolerances. Maximum 300 outer evaluations and 4000 actual residual calls per variant, including Jacobian calls. Inner failure refuses the case, without artificial penalties, another start or peak searching.
- [x] **TS2D3-04 — Fix nine variants and refusals.** Primary: radius 12, parity background planes with two common slopes. Variants: radii 10/14, dilated mask at radius 12, four constant backgrounds at radius 12, then four separate parities. These last variants fix the primary shape and start at its centre; centre, response, background and two slopes remain free. They are primary-dependent sensitivities. Other variants restart from the guide. Full parameter counts are 15 for planes, 13 for constant background and 6 for one parity. Require complete support, at least 25 fitting pixels per relevant parity and positive degrees of freedom. Refuse nonconvergence, active bounds, zero response, insufficient rank or normalised-Jacobian condition >`1e8`. Model peak on valid pixels of each parity must reach five times its background proxy. Explicit new-profile guard: weighted RSS/degrees of freedom ≤5, without calling it calibrated chi-square. Covariance from the COMPLETE Jacobian by SVD, columns restored to units; inflate by `max(1,RSS/degrees of freedom)`. Require finite positive covariance and `sqrt(lambda_max(Ccentre))≤0.5` pixels. Every variant must complete within Euclidean distance 0.5 pixels of primary. If primary refuses, retain eight `not_run_primary_refused` states; invent no result.
- [x] **TS2D3-05 — Check stars without the comet.** All five current and all five reference profiles must be admitted. Reuse exact historical `rigid_fit` on only three F stars. Minimum triangle altitude 20 pixels, F RMS and every C residual ≤1.5 pixels, unchanged T1 criteria. C stars never refit the model. E0 is identity by definition; zero residuals are not independent controls. Refused reference makes all dependent comparisons unavailable. Keep eight epochs and every refusal; no temporal trend or celestial conversion.
- [x] **TS2D3-06 — Test and develop on open synthetic data.** Verification agent: new `tests/test_guided_stellar_prf.py`, `tests/test_guided_stellar_measurement.py`, `examples/validate_stellar_prf.py`. Independent checks: analytic/distinct-reference integrals, responses/backgrounds, complete Jacobian, covariance, masks, saturation, incorrect guides, controls, refusals and budgets. Test paths, evidence, eight hashes before pixels, existing outputs, one read, partial writes and late changes. Public open exercise: eight synthetic FITS from historical generators, supplied guides and S2C diagnostic prepared before estimation. Do not read answers to choose positions. Stabilise code on that exercise; publish its freeze before reserved prediction.
- [x] **TS2D3-07 — Seal a distinct reserved set.** Same verification agent: base seed `2026121309`, eight scenes of eight epochs, five targets and 64 star-free witnesses. Before generation, write and hash specification, seeds, parameters, guides, roles and criteria. New irregular constellation, complete nominal windows and stellar separation at least 60 pixels. Answers separate from the manifest read by the engine. Independent direct integration with 64×64 and 128×128 subpixels; difference check ≤`1e-4` per unit flux. Use Richardson extrapolation `(4*Q128-Q64)/3`, without production PRF or GL reference functions. Bound arrays in blocks; reuse no old S2B images/answers. Images/witnesses in NPY without pickle; pipeline example in wholly synthetic FITS.

| Reserved scene | Construction fixed before pixels | Result interpretation |
|---|---|---|
| A1 | Integrated Gaussians, sigma 1.2–2.8, guides offset at most 0.5 pixels per axis, low independent noise | 40 required recoveries |
| A2 | Same widths, guides up to ±4 pixels, four backgrounds 5000–33000 ADU, responses 0.75–1.25, noise 150–450 ADU, common slope | 40 required recoveries |
| A3 | Gaussians, guides up to ±4 pixels, intermittent/persistent saturation with usable wings; parity responses/backgrounds | 40 required recoveries |
| S1 | Moffat then colour-dependent widths, common centre | Retain refusals and admitted-centre biases |
| S2 | Declared synthetic electronic gain, dominant photon noise then correlated noise | Weight/error limits |
| S3 | Variable neighbour/asymmetry | Compare with primary-component centre, not photocentre |
| S4 | Distinct sources isolating edge, sigma 0.45, nonfinite pixels, guides near ±6 corners | Refusal causes and unavailable reference |
| S5 | Absent control, control targeting a decoy star, incorrect training association | Block inconsistent comparisons; identity remains unproven |

The 64 witnesses include 16 independent backgrounds, 16 correlated backgrounds, 16 hot pixels and 16 instrumental segments, without a stellar PRF. Another real star belongs to S5, not these witnesses. Before A3 rendering, fix one star saturated at eight epochs, one control at three and the other at one. Fix amplitudes/noise in the specification; never replace a difficult realisation. Fix A2 amplitudes to prevent unintended saturation. Roles, transforms and guides come from the specification, without fitted residuals.

- [x] **TS2D3-08 — Compare only after prediction freeze.** Record all centres, refusals and interruptions, then hash predictions BEFORE opening answers. A1–A3: 120 recoveries out of 120, maximum centre error ≤0.5 pixels and median-vector bias norm ≤0.15 pixels. Refusal counts as nonrecovery. Witnesses: zero accepted centres out of 64; this is no archive-wide rate. All 21 nominal nonreference registrations must pass. Incorrect control/training must block its comparison; refused reference blocks all dependent comparisons. Retain biased acceptances/refusals in stress cases; these qualify no additional domain. Receipt valid only with complete predictions, intact sources/inputs and required criteria met. No tuning on this reserved set after answers are read. If required criteria fail, do not launch real measurements.
- [ ] **TS2D3-09 — Conditionally read eight real copies.** Coordinator only, after tests, clean reproduction, published freeze and admitted reserved receipt. Pin receipt to plan with the same sources, parameters and libraries as execution. Older S1/S2A/S2C evidence retains historical versions/hashes; it does not claim reproduction of the new environment. Preflight all eight copies before decoding, then one read per frame and five profiles. Retain states, conditional centres, covariances, nine variants, residuals and extrapolation in private JSON/CSV/figures. Save progress after each frame. Read/memory/write failure or broken integrity remains partial with nonzero code. Documented model refusal is not stellar absence. Exit 0 can mean only complete bounded execution; admission counts remain separate. Changed source/input invalidates all products and availability flags.
  R37 review : [R37-H002 — Blocked under its historical contract](docs/roadmap/TASK-REVIEW.en.md#r37-h002).
- [x] **TS2D3-10 — Resources, documentation and publication.** Calculations, tests, caches and new large files exclusively beneath the dedicated D: base. A hashed source export can serve development; integrate only assigned files after review. Reserve C: for small Git writes, without heavy automatic collection. Keep S1 guards: at most 256 MiB estimated, calculation disk 3 GiB plus 512 MiB, estimated memory plus 1 GiB. Explicitly add local fitting workspace to the estimate; one resident frame only. Ten-minute monitor, peak below 4 GiB and available memory above 1 GiB per run. Reserved batches may run by predefined scene without opening answers between batches. Documentation agent: `docs/MESURER-ETOILES-PRF.md`, English mirror, synthetic figures and tutorial 71, usual FR/EN rules. Coordinator: `0.17.0-alpha.9` / `0.17.0a9`, CHANGELOG/status, review and PR integration. No new `gar` command, tag/release or general analysis. Monitor quota; stop safely at 50% remaining.

Exclusive ownership: engine owns two recipes; verification owns two tests/benchmark; documentation owns guides/figures/tutorial. Coordinator owns private choices, resources, receipt, version, real execution and publication. Agents do not commit, change branches or publish. Every new Python file has GPL notice and useful FR/EN explanations. Publish and verify this contract before code.

References consulted without transmitting observations: [SciPy BVLS](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.lsq_linear.html), [SciPy nonlinear least squares](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html), [Astropy MAD and Gaussian approximation](https://docs.astropy.org/en/stable/api/astropy.stats.mad_std.html). Local SciPy 1.18.1 API was checked; criteria belong to this experiment.

**13 December outcome — qualification refused.** Plan `a375ad8` and version preparation `83c58a0` preceded implementation. Frozen sources `a78c181` were published before reserved predictions. Clean reproduction gives 279 passes and two Windows-link skips; the 55 new tests are included. An Astropy Windows configuration warning is retained. The open exercise admits 40 profiles and seven nonreference registrations; E0 remains identity by definition. Prepared dependencies are reused.

The first reserved rendering stops on a 2 MiB allocation after seven A1 arrays. Its cause is not established. The same specification and generator then complete sequentially under monitoring: 128 arrays, about 288.788 seconds, peak below 58 MiB. No FITS/network access occurs. All nine prediction batches and their aggregate are hashed before truth comparison. Sources and inputs remain intact.

Reserved outcome: A1 40/40, A2 38/40, A3 40/40; **118/120 required recoveries**, 14/21 required registrations and zero accepted out of 64 star-free witnesses. The admitted nominal centres have maximum error 0.045114 pixel and median-vector bias norm 0.000151245 pixel. These small errors do not cancel the two refusals. Only radius 10 fails for A2/E0/F1 and A2/E3/C2: zero responses at the guide, one outer evaluation, unavailable covariance. Refused E0 blocks all seven A2 comparisons. Other mandatory cases remain retained.

S4 reference failure and S5 bad comparisons are blocked. Two accepted S5 profiles nevertheless refer to another simulated star, about 20 pixels away. A successful profile does not establish identity. **TS2D3-09 is not executed: no real measurement, real pixel decoding or comet displacement in this batch.** The known reserved set cannot qualify a tuned replacement. Any new profile requires a new plan and distinct reserved data.

The [FR/EN guide](docs/en/MESURER-ETOILES-PRF.md), two exact synthetic output figures and tutorial 71 record success, refusals and reproduction. Version `0.17.0-alpha.9` / `0.17.0a9` is coherent; historical Python sources remain byte-exact except version metadata. Publication and review are integrated by PR #48, verified merge `2a0e10e`; TS2D3-10 is closed. No tag, release or general archive analysis.

## T1-S2D-2 — qualify pixel integration on synthetic arrays

Baseline: merged PR #46, commit `fdd7c4c`, version `0.17.0-alpha.7`. The proposed pool is described; no stellar centre is fitted yet. This milestone checks a numerical primitive before a future estimator. A **PRF** describes light integrated over a pixel's surface. It differs from a value sampled only at the pixel centre.

**Scope.** Open synthetic arrays only: no FITS, real observation, catalogue, USB, real injection or analysis network. This is neither a reserved benchmark nor a recovery measurement. All historical Python, engines, thresholds and results stay retained. Separate new code, without a public `gar` command. Numerical success proves no physical Seestar model.

- [x] **TS2D2-01 — Define the primitive.** Engine agent: new `examples/pixel_integrated_prf.py` and `examples/qualify_pixel_integrated_prf.py`. Reuse public Photutils 3.1.1 `GaussianPRF`, without copying its source or inventing production quadrature. The adapter accepts native coordinates, positive flux, centre and covariance described by sigma_x, sigma_y, rho. Convert covariance into principal widths and angle for the official model. Reject booleans, nonfinite values, nonpositive covariance and arrays exceeding budget. Mathematical input scope can exceed the actually qualified domain; keep that distinction explicit. No centroid, stellar optimiser, detection or association.
- [x] **TS2D2-02 — Fix 32 open cases.** Eight `(sigma_x,sigma_y,rho)` triples: `(0.5,0.5,0)`, `(4,4,0)`, `(0.5,4,0.8)`, `(4,0.5,-0.8)`, `(1.1,2.3,0.35)`, `(2.3,1.1,-0.35)`, `(1.5,1.5,1e-10)`, `(1.5,1.5,-1e-10)`. Cross each with phases `(0,0)`, `(0.13,0.71)`, `(0.49,0.51)`, `(0.83,0.27)`. Compare at unit flux; publish all errors. Check values on the complete zero-centred 15×15 grid. Separately check numerical positivity and sum on 81×81; do not confuse truncated sum and total flux.
- [x] **TS2D2-03 — Build an independent reference.** Verification agent: new `examples/reference_pixel_integrals.py`. Directly integrate Gaussian density with tensor Gauss–Legendre 32×32 and 64×64 quadrature in each pixel. Do not call the adapter, `GaussianPRF`, its cumulative function or derivatives. Evaluate 32/64 convergence before comparison. Centred differences with steps `1e-4` and `5e-5` for x, y, log(sigma_x), log(sigma_y), rho; compare adapter and reference. Include nearly circular shapes to detect unstable angle conversion. This set is public and open, never presented as blind.
- [x] **TS2D2-04 — Preserve criteria and failures.** Absolute errors per unit flux: reference convergence at most `5e-11`, integrated value at most `5e-10`, derivatives at most `5e-7`. Sum on 81×81 within `5e-10` of unit flux; minimum at least `-5e-13`, without hiding negative values through clipping. Full-grid/masked-coordinate comparison within `5e-12`. Retain each case and criterion separately. An unconverged reference prevents declaring its comparison successful. Failure remains a result; do not adjust thresholds after this set to call it validated.
- [x] **TS2D2-05 — Time an explicit workload.** Native 49×49 grid, forty synthetic positions cycling through 32 cases. Nine fixed geometric masks: disks 10/12/14, four disk-12 parities, disk 12 excluding radius-2 then radius-3 cores. For each mask, evaluate the full grid and then masked coordinates; three repetitions, totalling 2160 timed evaluations. Retain startup, duration per repetition, counts and declared hardware. Target budget is 120 seconds for these evaluations; exceeding it remains distinct from numerical accuracy. This times neither 40 converged fits nor archive searching. Bayer backgrounds/amplitudes and noise await the estimator, without invented calibration.
- [x] **TS2D2-06 — Check the software contract.** Same verification agent: only new `tests/test_pixel_integrated_prf.py`. Separable analytic erf values, flux, rotation/covariance, nearly circular cases, masked geometry, invalid inputs and array preservation. Test unconverged reference, failed criterion, incompatible Photutils version, unknown resources, existing outputs, partial writes and late source changes. Checks independent from production generation; no claimed real-recovery test.
- [x] **TS2D2-07 — Run and teach.** Coordinator: review, tests and clean reproduction before full open qualification. Single recipe command: `python examples/qualify_pixel_integrated_prf.py --output local/prf-qualification`. New output beneath current `local/`; JSON, CSV tables, calculated synthetic figure and source/library provenance. Keep S1 guards with explicit array estimates; use the authorised D: calculation base if C: lacks reserve. Ten-minute monitoring, resident peak below 4 GiB, available memory above 1 GiB; array ceiling 256 MiB and disk 3 GiB plus 512 MiB. No LaTeX or manual rebuild for an unchanged `gar` command. Incomplete output or failed criterion returns nonzero; never overwrite earlier output. Recheck sources after calculation/media, before canonical JSON.
- [x] **TS2D2-08 — Document and publish.** Documentation agent: `docs/QUALIFIER-PRF.md`, English mirror, figure and tutorial 70. Define pixel area, unit flux, covariance and numerical error with simple examples. Distinguish model, measurement, recovery, open data and future reserved set. Unchanged Photutils primary references and FR/EN writing rules. Coordinator: `0.17.0-alpha.8` / `0.17.0a8`, versions, CHANGELOG and statuses. Publish plan before code, then checked changes, review and PR; no tag/release. Future stellar profile and its roles/thresholds/reserved benchmark require a separate contract. Monitor quota; stop safely at 50% remaining.

Exclusive ownership: engine owns adapter/runner; verification owns independent reference/test; documentation owns guides/figure/tutorial. Coordinator owns versions, resources, execution, integration and publication. Agents do not commit, change branches or publish. No real FITS may be opened in this milestone.

References checked on 13 December 2026: [official GaussianPRF, displayed version 3.1.1](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.GaussianPRF.html) and [official PSFPhotometry](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.PSFPhotometry.html). These pages describe tools; criteria above are our numerical protocol.

**Report dated 13 December — primitive qualified within the declared numerical domain.** Clean export `908b0be` passes 72 tests, then the qualification command returns 0. All 32 cases and 320 derivative comparisons meet their criteria. Maximum integrated error: `5.551e-16` per unit flux; maximum derivative error: `2.109e-11`. The 2160 evaluations take about 1.176 seconds; full calculation about 11.917 seconds, excluding 0.986-second initialisation. This workload represents neither converged fits nor archive processing.

Sources stay intact and no FITS or network is opened. An earlier local technical run is retained; the canonical report comes from the export after tests. No tolerance changed. All 212 historical Python files stay exact, except the version number. The [bilingual guide](docs/en/QUALIFIER-PRF.md), calculated figure and tutorial 70 are checked. Prepared dependencies reused, without claimed fresh Windows installation or child trial.

Success checks mathematical evaluation, not the model's adequacy for Seestar stars. Centring, Bayer backgrounds/amplitudes, noise, stellar controls and a new reserved benchmark remain to be addressed. No natural positive control, motion or physical model is validated. Version `0.17.0-alpha.8` / `0.17.0a8`, without tag/release. Publication and integration are verified through PR #47, commit `87bb395`.

## T1-S2D-1 — prepare five common references without a new estimator

Baseline: merged PR #45, commit `42890b6`, application `0.17.0-alpha.7` / `0.17.0a7`. S2C is completed with private evidence. T1 and real S2B measurement remain open. This stage reuses the exact S2C diagnostic; no public Python, engine, threshold or parameter changes. The application version therefore stays unchanged. No tag/release.

**Goal.** Check a central pool of five visual leads before designing a separate stellar estimator. Fragile historical references are not repaired or replaced in their old plans. A new plan retains lineage and earlier choices. A doubtful position remains absent; no transformation or measurement chooses a replacement.

- [x] **TS2D1-01 — Seal the new plan.** Coordinator: propose U1, U3, former F2, former C1 and former C2 from existing local PNGs. U3 is a new visual lead requiring diagnosis. Fix its eight approximate positions before pixels; supply the two previously unprovided positions only if visually recognisable. Record indicative reading precision without presenting it as scientific uncertainty. Keep F1/F3 as provenance witnesses; replace only the additional U2 label with U3 in a new plan copy, never overwriting the old one. New training/control roles are not assigned yet. Preparation and S1/S2A evidence remain pinned.
- [x] **TS2D1-02 — Replay the unchanged diagnostic.** Coordinator: same eight sealed copies, one read per copy. S2C source `03babdee`, unchanged 49×49 windows, radius-8 core, radius-16–24 annulus, saturation level 65000 and native parities. No detector, centre, model, registration, injection, motion, USB or astronomical network. Exact S2C resource guards/monitor; new private destination in the authorised D: base. Every slot retains statistics or a reason; all supports/refusals remain visible. The pool may remain incomplete.
- [x] **TS2D1-03 — Review without retuning.** Engine and verification agents read only: check choice lineage, the pool's 40 positions and their diagnostics. Visual correspondence or short catalogue distance confirms no identity. Check parities, saturation, edges and neighbourhood without choosing replacements after results. Then propose a separate stellar-estimation contract with roles fixed from geometry before fitting. PRF and reserved-benchmark proposals remain proposals; no new estimator is implemented here.
- [x] **TS2D1-04 — Teach plan copying.** Documentation agent: `docs/PREPARER-REPERES-COMMUNS.md`, English mirror and tutorial 69. Wholly synthetic exercise: copy the S2C plan, add label U3 to all eight epochs at fixed approximate choice `(255, 50)`, then diagnose in a new output. This position targets another star in the synthetic generator, never an answer file. All seven earlier labels/choices stay exact; eight labels give 64 slots, retaining deliberately unprovided C1. Reproduce PowerShell blocks, show actual exercise output and a described synthetic figure. Conditions before actions, synchronised FR/EN and project writing standards.
- [x] **TS2D1-05 — Check and publish the report.** Coordinator: public example from already checked clean sources, plan non-overwrite check and eight-copy/evidence/code hashes before/after. No new public tests that duplicate already checked descriptive calculation. New real data/figures stay private; publish only instructions, synthetic figures and statuses. Update MD/CHANGELOG, review and integrate by PR. Completion: each lead is described or unavailable with a reason and the next decision remains explicit. Five qualified stars are not required to finish this diagnostic. Monitor quota; stop safely at 50% remaining.

Ownership: engine and verification own private read-only review; documentation owns both guides, figure and tutorial; coordinator owns manifests, guard, reports and publication. Agents do not commit, change branches or publish. Publish and verify this plan before new readings or documentation recipes.

**Report dated 13 December — pool described, estimation still open.** The new plan is sealed before the pass. Eight copies are read under guards with the exact S2C diagnostic; data and sources stay intact. New real results remain private. A complete window confirms neither source identity nor a measurable centre. No training/control role is assigned or fitted in this milestone.

The public pathway retains all seven earlier choices and adds eight synthetic U3 guides. PowerShell 7.6.9 runs all four blocks; the diagnostic counts 64 slots, including 63 described and one unprovided choice. Repeating the copy refuses and preserves both plans. Windows PowerShell 5.1.22621.6133 also reproduces the pathway with its modules confined to the child process; the initial loading failure is retained. Prepared dependencies are reused.

Application Python and recipes remain exact; `0.17.0-alpha.7` / `0.17.0a7` is retained. Internal reviews confirm lineage and limits. The [bilingual guide](docs/en/PREPARER-REPERES-COMMUNS.md) and tutorial 69 explain copying without overwriting. Next decision: numerically qualify a pixel-integrated PRF on open synthetic arrays, then freeze the stellar contract before a new reserved benchmark. No implicit comet measurement or natural validation. Publication and integration are verified through PR #46, commit `fdd7c4c`.

## T1-S2C-1 — diagnose reference points before a new estimator

Baseline: merged PR #44, commit `2f47cbd`, version `0.17.0-alpha.6`. The S2B guided profile is delivered with its limits. Real measurement remains stopped before fitting. Real substeps TS2B-02/05/08 remain partial; their publication is verified through PR #44.

**Bounded goal.** Describe pixels around selected references without fitting a centre or model. This diagnostic must not invent an absent star or force passage through the S2B gate. All historical engines, thresholds, recipes and results stay frozen. Only eight already sealed local copies, no USB or external catalogue. New real reports and media stay private in the authorised dedicated D: base.

- [x] **TS2C-01 — Seal choices before pixels.** Coordinator: private plan bound by hashes to the S2B preparation, its original plan and S1/S2A evidence. Five to ten fixed labels, including F1/F2/F3/C1/C2, in each of eight epochs. Select an approximate native position from existing PNGs or retain an absent position with a reason. New central references are visual leads, not confirmed identities. No association, translation or model selects coordinates. Retain choices and hashes without replacement after calculation.
- [x] **TS2C-02 — Describe cutouts.** Engine agent: only new `examples/diagnose_guided_stars.py`, outside the `gar` API. Read each copy once; 49×49 native cutouts around the nearest integer to the supplied choice, central radius-8 disk and radius-16–24 annulus around that supplied choice. Retain theoretical supports and actually present pixels; edges never become zero values. Count present, finite and saturated pixels at 65000 ADU. Central min/median/max use finite values; background median and MAD use finite unsaturated values, with counts. Report central median minus background, without calling it SNR or calibrated flux. Describe four Bayer parities separately. Distances and neighbours use only the retained S2B catalogue: no new detection, association or inferred identity. Absent position: unavailable statistics with a reason.
- [x] **TS2C-03 — Protect inputs and products.** Same agent: bounded strict JSON, paths beneath the current base's `local/` without links/junctions, consistent eight epochs and labels. Check preparation, original plan, evidence, dimensions and eight hashes before pixels; recheck after media/CSV before canonical JSON. Reuse unchanged S1/S2B guards without requiring their old version number to equal this new delivery. New output, JSON/CSV and labelled sheets; retain a result or reason for every input. Absence, edge or saturation can be a complete diagnostic; read/resource/write errors or broken integrity remain partial with nonzero exit. Explicitly invalidate every product after an integrity failure. No fitting, measured centre, registration, movement or physical qualification.
- [x] **TS2C-04 — Check before real copies.** Verification agent: only new `tests/test_guided_star_diagnostics.py`. Synthetic arrays with independent expected values: fractional circles, edge, outside image, nonfinite values, saturation, background, parities and distances. Test links, ambiguous JSON, false evidence, eight-input preflight before decoding, absent choices, existing outputs, partial errors and late changes. Check absence of detection/fitting and one decode per frame. Do not present descriptive statistics as a new physical-recovery benchmark.
- [x] **TS2C-05 — Teach and version.** Dedicated documentation agent: `docs/EXAMINER-REPERES-GUIDES.md`, English mirror, calculated synthetic figure and tutorial 68. A new `--make-demo` produces eight invented images, preparation and plan without using motion truth. Diagnostic command `--plan PLAN --output NEW_OUTPUT`. Unchanged writing/accessibility standards, synchronised FR/EN and text descriptions. Coordinator: `0.17.0-alpha.7` / `0.17.0a7`, CHANGELOG and navigation; no invented `gar` command or DITA manual entry, no tag/release.
- [x] **TS2C-06 — Run, conclude and publish.** Coordinator: clean synthetic reproduction with prepared dependencies, review, then one bounded real pass under guards. Keep S1 guards: eight-plane float64 estimate below 256 MiB, disk 3 GiB plus 512 MiB, estimated memory plus 1 GiB; ten-minute monitoring, resident peak below 4 GiB, available memory above 1 GiB. Retain interrupted runs. All 8×N slots have statistics or explicit unavailability. Five usable stars are not required to finish this diagnostic. The report selects a separate next experiment before any new stellar estimator. Public sources/tests/synthetic figures/documentation; new real data private. Commit, publish, review and integrate by PR; monitor quota and stop safely at 50% remaining.

Exclusive ownership: engine owns the recipe; verification owns its test; pedagogy owns guide, figure and tutorial. Coordinator retains real choices, private guard, version, statuses and publication. Agents do not commit, change branches or publish. Publish this contract and verify its remote commit before code.

**Report dated 13 December — diagnostic completed.** Clean synthetic pathway `32a3edf` returns two exit codes 0. It describes 55 slots and retains one unprovided choice, out of 56. Data and six sources stay intact. No centre is fitted. The verifier reports 46 passes; one additional Windows-link trial is skipped because privileges are unavailable. Integrated S2B/S2C checks from clean copy `c7595f9` give 152 passes and two Windows-link skips, without failure.

The real pass respects guards and keeps its results private. An edge or saturation remains a descriptive finding. This diagnostic validates no identity, sky position, clock or natural recovery. Future stellar choices require a new plan; T1 remains open.

The [FR/EN guide](docs/en/EXAMINER-REPERES-GUIDES.md), calculated synthetic figure and tutorial 68 are checked. All 210 historical Python files retain their bytes, except the declared version. Prepared dependencies are reused; no fresh Windows installation or accessibility certification is claimed. Publication and integration are verified through PR #45, commit `42890b6`.

## Resume on 13 December 2026 — T1-S2B, guided profile on eight frames

**Goal.** Estimate a profile centre and its displacement relative to stars on the eight previously inspected S1 epochs. A Gaussian describes a light distribution; its centre is not automatically a comet's physical nucleus. Measurements remain exploratory. This batch validates no natural positive control, identity, sky positions or clock.

Baseline: `329fad6`, version `0.17.0-alpha.5`. Historical engines, thresholds, profiles, scores and results stay frozen. New work uses separate recipes. No USB, source-device traversal, catalogue or new real FITS. Only the eight copies named by S1/S2A are eligible. The other 129 frames are unused; possible earlier analyses prevent calling them blind.

- [x] **TS2B-01 — Seal inputs.** Coordinator: source and S1/S2A evidence hashes, private manifest of eight copies, declared dates and indices. Verify S1 provenance before pixels. Unchanged S1 guards: eight-plane float64 estimate below 256 MiB, disk 3 GiB plus 512 MiB, estimated memory plus 1 GiB. Monitor at most ten minutes per run, resident peak below 4 GiB and available memory above 1 GiB. Refuse unknown resources; retain interrupted trials.
- [ ] **TS2B-02 — Prepare guided choices.** Engine agent: new `examples/guided_profile_math.py` and `examples/measure_guided_profile.py`, outside the `gar` API. Preparation reads eight copies one at a time with the exact historical detector; retain catalogues, hashes and native views with declared display contrast. No profile fitting at this stage. The coordinator then fixes three training-star identifiers, two distinct controls and a guided region per epoch. Fix all five stars before fitting; controls neither select nor refit the model. Reference roles come from frozen S2A evidence. Declare a previously viewed development set, without blind validation.
  R37 review : [R37-H003 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h003).
- [x] **TS2B-03 — Freeze the estimator.** Same agent: average 2×2 blocks without demosaicing, native coordinates `2*i + 0.5 + offset`. Exclude a block if any pixel is nonfinite or reaches 65000 ADU. Find only a seed inside the 160-pixel guided region, with Gaussian smoothing of 4 native pixels and deterministic maximum. This seed is not the measured centre. Fit a positive elliptical Gaussian with background in the native 80–120 pixel annulus. Primary model: radius 32, least-squares plane background. Mandatory sensitivities: radii 24 and 48, three other block origins, then constant median background at radius 32. Never retain only the favourable case.
- [x] **TS2B-04 — Retain refusals.** At least 500 background and 100 profile samples; valid coverage at least 0.5. Bounded `least_squares`, linear loss, at most 3000 evaluations, `1e-8` tolerances and Jacobian scaling. Centre within 16 native pixels of the seed; widths between 1 and 32 native pixels, initially 8; correlation between −0.95 and 0.95, positive amplitude. Refuse nonconvergence, active bounds, insufficient rank, normalised-Jacobian condition above `1e8`, amplitude/noise below 5 or reduced quadratic residual above 5. Every sensitivity must complete within 2 native pixels of the primary centre. Retain each case and refusal. Separate formal errors and sensitivity spread; no implicit complete physical uncertainty.
- [ ] **TS2B-05 — Compare with stars.** Only the three training correspondences enter the unchanged historical rigid-fit function, mapping current to reference plane. Then check two controls, never returning them to the fit. Five distinct indices, triangle height at least 20 pixels, training RMS and each control residual at most 1.5 pixels. Retain extrapolation and distance from stellar geometry. These experimental criteria do not replace historical 20/10-star criteria. Produce admissible relative displacements and, with at least four admissible epochs, a trend in pixels per declared second. Describe shared covariance and missing errors; no validated physical motion, angular speed or scientific submission.
  R37 review : [R37-H004 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h004).
- [x] **TS2B-06 — Check synthetic data.** Verification agent: new `tests/test_guided_profile_math.py`, `tests/test_measure_guided_profile.py`, `examples/validate_guided_profile.py`. Test transformations, saturation, Bayer, varying background, noise, sensitivity, bounds, JSON/paths/evidence, existing outputs, partial reports and integrity. Seal a separate benchmark before estimation, with answers separate: stationary source, known motion, saturated core, changing asymmetry, edge and false controls. Admissible clean and saturated Gaussian cases: centre error at most 0.5 native pixels and slope error at most 0.005 pixels per declared second. Retain false results and refused domains; an asymmetric shape is not physical-nucleus truth.
- [x] **TS2B-07 — Teach and version.** Dedicated documentation agent: `docs/MESURER-PROFIL-GUIDE.md`, English mirror, synthetic figures under `docs/images/`, tutorial 67 and navigation. All project standards apply: synchronised FR/EN, defined terms, short steps, checkable outcomes and described images. Coordinator: `0.17.0-alpha.6` / `0.17.0a6`, CHANGELOG, README and relevant status. Twelve commands stay intact; add no invented command to the DITA manual. Retain dated reports' versions.
- [ ] **TS2B-08 — Run and publish.** Coordinator: review, targeted tests and clean reproduction before two bounded readings of eight real copies, preparation then measurement. Seal choices between readings. Real JSON/CSV, figures, GIF and explanations stay in ignored `local/`. Publish only sources, tests, synthetic figures and documentation, with refusals and limits. Verify GitHub and integrate by PR after review; no tag/release. Check quota between steps; stop safely at 50% remaining or slightly below.
  R37 review : [R37-H005 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h005).

Ownership: engine owns two new files; verification owns two tests and its benchmark; pedagogy owns guides, figures and tutorial. Coordinator retains private manifests, real checks, versions, review and publication. Agents neither commit nor change branches. Publish and verify this plan before code.

**Teaching clarification before its code.** For the synthetic exercise only, add `--make-measurement-plan PREPARATION_JSON --guidance GUIDANCE_JSON --output NEW_PLAN_JSON` to the recipe. Guidance contains five approximate stellar positions per epoch and the region, separate from `truth.json`. The helper reads no displacement answer. Associate each position with a unique catalogue point within at most 20 pixels; refuse ambiguities and reused indices. No fitting or residual selects identifiers. Refuse this helper for private observations. Retain new destinations and hashes. Public paths: `local/profil-guide-demo`, `local/profil-guide-preparation`, `local/profil-guide-mesure`.

**Resources, before adapting the launcher.** C: no longer retains the planned reserve. Use the existing authorisation for a dedicated D: folder for private trials. The coordinator creates a new folder and copies only the eight sealed local copies and required JSON evidence. Check hashes before, after copying and on retained sources. No USB, moving or deletion; touch no other D: file. The new manifest retains identical identifiers and bytes, with paths relative to this dedicated base. Scientific reserves stay unchanged and are checked on the working disk. Exact private paths remain outside Git.

Technical references consulted without transmitting observations: [Photutils centroids and masks](https://photutils.readthedocs.io/en/3.1.1/reference/centroids_api.html), [Photutils background](https://photutils.readthedocs.io/en/3.1.1/user_guide/background.html), [SciPy least squares](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html). These describe tools; numbers above are our experimental protocol.

**Report dated 13 December — partial delivery.** The experimental code is checked; real measurement does not pass its correspondence prerequisite. The same five stars must be found in every catalogue. A missing choice prevents the measurement plan; no real profile or displacement is fitted. TS2B-02, TS2B-05 and TS2B-08 therefore remain partial. New real details stay private.

**Checks.** A clean copy of code `dc478a0` reproduces all four synthetic commands with four exit codes 0, eight admitted profiles and eight admitted stellar checks. Prepared dependencies are reused. The S1/S2A/S2B suites report 234 passes, one Windows skip and one failure caused by a historical file omitted from the export. After adding that exact file from the same commit, this case passes: 235 passes and one skip across two runs. No application failure remains in these targeted checks.

The sealed benchmark contains seven cases of eight images; answers are read after predictions are frozen. All three required Gaussian cases meet tolerances: centre error below 0.081 pixels and slope error below 0.000069 pixels per declared second. Changing asymmetry, high photon noise and incorrect controls limit the admitted domain. The edge case also contains a nearby star; it does not establish an isolated edge limit. These internal trials validate no natural mover.

The [illustrated guide](docs/en/MESURER-PROFIL-GUIDE.md) and tutorial 67 are synchronised in FR/EN. Historical scientific engines and thresholds stay unchanged. Checks of 205 historical Python files find only the version and line-ending normalisation in one test. GitHub publication and integration are verified through PR #44, commit `2f47cbd`; real measurement remains partial.

## Scientific priority dated 3 December 2026 — autonomous mission to 50 %

### T1-S2A plan — assess the reference before guided measurement

S1 is integrated through PR #42, commit `5c48eb9`, with GitHub and local copies synchronised. New observations stay private. T1 remains open: seeing a condensation does not measure its motion. Publish this plan and verify its remote commit before code or new pixels.

- [x] **TS2A-01 — Freeze development.** Coordinator: snapshot Python sources at the starting commit; no historical change except the version in `__init__.py`. Only the already viewed first S1 frame is development material here. A private JSON plan fixes its copy path, hash, S1 evidence and a circular region chosen from the existing view, before new calculation. Other frames are not decoded here. The eight viewed epochs remain exploratory; a future reserve is selected before measurement without calling it perfectly blind.
- [x] **TS2A-02 — Diagnose one native frame.** Engine agent: only new `examples/assess_guided_reference.py`, outside the stable API. `--plan` input and new output beneath the current directory’s `local/`; strict JSON, confined paths without links/junctions, before/after hashes and one explicit copy. Reuse unchanged S1 reading checks and `registration.detect`. Identify plans as synthetic or private, requiring S1 provenance for private data. Keep S1 budgets: eight estimated float64 planes below 256 Mio, disk 3 Gio plus 512 Mio provision, estimated memory plus 1 Gio. No source-drive access or astronomical query.
- [x] **TS2A-03 — Separate saturation and reference points.** Without calculating condensation motion or centre, measure finite values, local background, peak and saturation at 65000 ADU. ADU denotes declared image values, without implied photometric calibration. Native aperture radii fixed at 8, 16, 24, 32, 48 and 64 pixels; background annulus from 80 to 120 pixels. Preserve all apertures and edge/non-finite refusals. Remove points inside the fixed exclusion region, then retain only references whose native radius-8 neighbourhood is finite and unsaturated. At least five references: maximum-area triangle for three future training points, then maximum-distance pair among the remainder for two controls, with index tie breaks. Require minimum triangle altitude of 20 pixels to report prepared geometry; separately flag a region outside the triangle. No fitted model or successful independent check yet; the old strict criterion stays intact.
- [x] **TS2A-04 — Preserve and test.** Verification agent: only new `tests/test_guided_reference_assessment.py`. Wholly synthetic cases: guards before pixels, false hash, refused JSON/paths, resource limits, scaled FITS, apertures, saturation, edge, fewer than five references, degenerate geometry, exclusion, deterministic selection and integrity. Check delegation to the unchanged detector. Engine agent: synthetic exercise and small explicit plan, without added mover or real identity. Outputs `reference.json`, `stars.csv`, `apertures.csv` and at most two views, with text and symbols; no candidate, trajectory, speed or celestial conversion.
- [x] **TS2A-05 — Run, explain and publish.** Coordinator: after tests, read only the fixed copy under guards and disk/memory monitoring, with the same observed limits of ten minutes/4 Gio/1 Gio available/3 Gio disk as S1. Preserve refusals and trials. FR/EN guide, synthetic diagram and tutorial with steps, units, expected results and limits. Clean reproduction, review, publication and PR integration. Consistent `0.17.0-alpha.5` / `0.17.0a5` for this experimental delivery, without tag/release. This batch prepares feasibility; measuring displacement next requires a published T1-S2B contract and separate verification.

### Parallel documentation plan — DITA 1.3 manual and man reference

### Current MAN4 mandate — four-format DITA publication without LaTeX

- [x] **MAN4-09 — Preserve bytes in Git.** Before integration, add Git attributes for DITA sources and generated products. Preserve Info files exactly: their indexes use byte positions. Check that all 96 published files retain their hashes in Git objects. This check changes neither their content nor the scientific engine.

The maintainer’s latest prompt replaces the manual DITA→TeX pipeline. Earlier plans below remain historical; PUB-02 through PUB-04 are not the requested final delivery. Complete DITA sources and their content checks remain preserved. The coordinator archived earlier manual trials and hashes, with a protection inventory for the scientific article.

**Verified report, 3 December.** All eight FR/EN outputs are generated and ready to publish: PDF2/FOP, HTML5, thirteen man pages and Info per language. All 56 XML documents pass official XSDs; 41 lightweight tests pass, with twelve actual commands on synthetic workshops in a separate scenario. Each PDF has 33 checked pages, 28 bookmarks and embedded fonts; internal PDF activation remains open because reader control was unavailable. Offline HTML and GNU Info menus/cross-references were checked in both languages; 14 groff line warnings remain. See the [detailed matrix](docs/manual-cli/VERIFICATION.en.md) and tutorial 66. TeX removal concerns only the manual; the five article hashes remain exact. MAN4-07 stays partial for interactive PDF activation; no WCAG/PDF-UA audit or beginner trial is claimed.

- [x] **MAN4-01 — Preserve and examine.** Coordinator: instructions, both languages, DITA/Markdown/old TeX sources, figures and tests. Preserve useful transferred content, including procedures, options, examples, tables, captions and references. Remove no old pipeline before new-PDF review. Keep the article and `scripts/build-satellite-article.ps1` exact.
- [x] **MAN4-02 — Prepare documentation tools.** Coordinator: portable tools and local path/version/hash manifest, without system installation. Official DITA-OT 4.4.2, Java 17 or later, bundled FOP, Texinfo and available real readers. Documentation references/downloads only; transmit no astronomical data. Official 1.3 grammars remain in a pinned private cache. Document reproducible prerequisites, Windows/WSL limits and missing readers.
- [x] **MAN4-03 — Adapt sources and styles.** Documentation agent: `docs/dita/fr/`, `docs/dita/en/`, `docs/dita/publishing/`, MANUEL-CLI/writing/bilingual guides and mirrors, README links and diagram. Canonical maps per language, actual labels, coherent internal and identified external links, described local images. Prepare PDF2/FOP styles and standalone HTML5 without a CDN or LaTeX. Replace the control character found in the old PowerShell example. Other documents and the full tutorial remain separate.
- [x] **MAN4-04 — Publish four formats.** Engine agent: new `scripts/dita_support.py` and `scripts/publish_dita_manual.py`, separate from `gar`. Reuse official validation/graph checks without TeX code. DITA-OT for PDF2/FOP and HTML5; generate `gar.1` and twelve `gar-command.1` roff pages; generate Texinfo from the same topics, then use a real Info compiler. Preserve Top, hierarchy, menus, cross-references, accents, commands and image descriptions. Reject unsupported features, entities, linked outputs, cycles and private paths; lose no content silently. Report each language/format and before/after hashes. Use new output, continue independent checks after a format failure, and return nonzero if incomplete.
- [x] **MAN4-05 — Check code and examples.** Verification agent: only new `tests/test_dita_publication.py`, synthetic graph/roff/Texinfo/escaping/menu/reference/HTML-resource/confinement/missing-tool/partial-failure cases. Verify an actual execution example for each of twelve commands on wholly synthetic data, preserving results/codes. Help alone is not analysis evidence. Technical tests replace neither actual official validation nor readers.
- [x] **MAN4-06 — Integrate one command.** Coordinator: reuse `scripts/build-cli-manual.ps1`, extend `requirements/docs-tested.txt`, example configuration and documented preparation. One invocation handles FR/EN maps. New-destination outputs: `fr/pdf/manual.pdf`, `fr/html/index.html`, `fr/man/man1/`, `fr/info/gar.info`, and identical paths under `en/`. The `.texi` is generated, never editorial. Keep intermediates/logs beneath the local destination; expose prerequisites and paths without installing LaTeX or changing source devices.
- [ ] **MAN4-07 — Read products and retire the old pipeline.** Coordinator and verification: well-formed XML then separate official validity, PDF opened with illustrated procedure/accents/bookmarks/internal link, offline HTML opened and links followed from entry, man pages displayed, Info opened in GNU Info or Emacs with an actual menu and cross-reference traversal. After successful new-PDF review and content comparison, remove only old manual TeX/templates/exporter/tests, their dependencies and current instructions. Preserve private historical evidence and the exact scientific LaTeX article. Appropriate checks, review, checked-output publication and PR integration.
  R37 review : [R37-H006 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h006).
- [x] **MAN4-08 — Provide a usable result.** Documentation agent owns contribution/publication guidance; coordinator owns illustrated FR/EN tutorial, CHANGELOG and final report. State where to edit topics, place images and rebuild. Provide the exact command and language/format matrix with paths, generation state and checks actually performed. Claim no unperformed accessibility audit or reader test.

Exclusive ownership: engine owns both publication Python scripts; verification owns its new test; documentation owns sources/styles/guides; coordinator owns tools, wrapper, versions, tutorial and publication. TS2A recipe and all scientific engines stay frozen. New real data remain private; no USB access. Commit and publish this plan before the new implementation.

**DITA/PDF clarification: complete one pipeline before delivery.** The maintainer’s request extends the initial prototype to all CLI-manual content. The first directly authored TeX/PDF files remain private build trials, not the final delivery for this mandate.

- [x] **PUB-01 — Structure the complete CLI manual.** Documentation agent: extend both maps and topics under `docs/dita/fr/` and `docs/dita/en/`. Cover purpose, limits, vocabulary, getting started, one reference for each of the twelve commands with every argument/code, examples, protections, troubleshooting and bibliography. The four S1 topics may remain a linked pathway. The DITA CLI manual becomes canonical; other Markdown and the 64 chapters remain separate. Update FR/EN explanations without extending scientific guarantees.
  R37 review : [R37-H007 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h007).
- **Superseded.** **PUB-02 — Export without loss.** Engine agent: only new `scripts/export_dita_manual.py`, a documentation tool separate from `gar`. Reuse the proven official-XSD/catalogue validator, with pinned DITA 1.3 archive and hash verification under `local/`. Offline reading; reject unauthorised outward links, entities, cycles and unsupported elements. Produce `docs/manual-cli/manuel-fr.tex` and `manual-en.tex` from maps, topics and public `template-fr.tex`/`template-en.tex` templates owned by the documentation agent. Preserve text, commands, numbers, described images and links. Record all input and TeX hashes in a local report. Retain TeX as generated output, not another editorial source. Claim no support for every DITA feature; state subset limits explicitly.
  R37 review : [R37-H008 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h008).
- **Superseded.** **PUB-03 — Check the exporter.** Verification agent: only new `tests/test_dita_manual_export.py`. Synthetic cases for content, commands, LaTeX characters, links/paths, unknown elements, cycles, existing output and provenance. Distinguish test fixtures from actual official validation of both manuals. Read no FITS or real report. The coordinator checks agreement with CLI help and both languages.
  R37 review : [R37-H009 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h009).
- **Superseded.** **PUB-04 — Build and review PDFs from DITA.** Coordinator: extend `scripts/build-cli-manual.ps1`, `requirements/docs-tested.txt`, rebuilding guide, tutorial and CHANGELOG. Validate both maps and every topic before generation; compile at least twice until `.aux`/`.toc`/`.out` stabilise, with five passes maximum. Preserve logs and older trials. Review every final page and verify that sources, TeX, PDF and evidence belong to one state. Publish through a reviewed PR. Global documentation conformance and PDF accessibility remain separate checks, open without evidence.
  R37 review : [R37-H010 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h010).

These assignments supplement earlier tasks. The engine agent has finished and frozen the TS2A recipe; this extension changes none of its calculations. Documentation owns topics/templates, verification owns exporter tests, and the coordinator owns publication. Scientific priority and local copies remain unchanged.

**README extension fixed before revision.** **RME-01**, documentation agent owns both README files and the corresponding rule in the FR/EN writing guides. Apply the requested progressive presentation: name, short mission, real scope, free/open-source status and immediate GPL link, verified CLI output or identified extract, available/planned capabilities, requirements, minimal start, alpha status and limits. Keep details in their references. Link CONTRIBUTING, CHANGELOG, governance, issue tracker and a conduct code only if present; otherwise record the gap without inventing policy or contact. No new permanent scope contrary to the initial brief, nor automatic-discovery promise. Aim for a 30-second reading, unmeasured until tested with readers. Reproduce the synthetic example, check commands/links/licences and FR/EN agreement; deliver in the same commit without an additional application version for editorial revision alone.

**PDF extension before drafting.** At the maintainer’s request, add **PDF-01**: documentation agent owns `docs/manual-cli/manuel-fr.tex`, `docs/manual-cli/manual-en.tex`, any shared preamble and the calculated PNG version of `docs/images/schema-manuel-structure.png`. Content: purpose, limits, getting started, twelve commands/options, per-command exit codes, synthetic examples, troubleshooting, links and UQAM-APA references, consistent with guide and man pages. Complete CLI manual within this scope; the historical 64-chapter tutorial remains separate and linked. The coordinator owns **PDF-02**: `scripts/build-cli-manual.ps1`, local XeLaTeX compilation without shell execution, intermediates under `local/cli-manual-build`, public outputs `docs/manual-cli/manuel-fr.pdf` and `docs/manual-cli/manual-en.pdf`. Two passes and warning checks, text extraction and visual review of every rendered page. Legible fonts, command wrapping without changing their text, described images, language and bookmarks; no PDF/UA or automatic conformance claim. Publish checked sources and PDFs together, with FR/EN links in guide and README. Publish this plan before creating TeX or script; no additional application number for documentation export alone.

**TS2A resource supplement fixed before geometry.** Above 80 eligible references, retain all points and refuse only geometric selection with its reason. Do not truncate or select a subset after results. This bound limits examined triangles to 82 160; it changes no brightness threshold or historical engine. The exclusion circle and its centre have separate position checks against the triangle, without claiming an already checked model.

Explicit maintainer mandates. The documentation agent changes no calculation, science test or application message. The coordinator owns AGENTS, ROADMAP, version, CHANGELOG and TUTORIEL; agents neither commit nor publish.

- [x] **MAN-01 — Write the CLI reference.** Documentation agent: `docs/man/fr/man1/gar.1`, `docs/man/en/man1/gar.1`, `docs/MANUEL-CLI.md` guide and English mirror. Section 1 roff page for the twelve existing subcommands; exact syntax/options, defaults, indices, prerequisites, files, protections, synthetic examples, per-command codes and troubleshooting by symptom. Distinguish code 2 with a written report from failure before output; no code confirms a discovery. Example scripts are not `gar` commands. Windows: distinguish the PowerShell `man` alias from a man-page reader.
  R37 review : [R37-H011 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h011).
- [x] **DITA-01 — Produce a real first pathway.** Same agent: `docs/dita/fr/` and `docs/dita/en/`, each with `manual.ditamap` and four topics: inspection/measurement concept, strict synthetic S1 observation task, states reference and existing-output troubleshooting. Real DITA 1.3 Technical Content elements, languages and stable identifiers, short descriptions, relations and links to Markdown sources at the reference commit. Those sources stay canonical; this derived pathway does not claim to convert all 64 chapters. Inventory later migration without changing historical accounts.
  R37 review : [R37-H012 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h012).
- [x] **DITA-02 — Check structures and languages.** Same agent, coordinator for tools: pinned official DITA 1.3 grammars and hashes under `local/`; validate every topic and map, check links/identifiers and FR/EN agreement. Download only necessary documentation references/tools, without observation data. Do not redistribute grammars without rights review. Check roff rendering with a real compatible tool, and DITA rendering if a processor is available; keep technical limits explicit.
  R37 review : [R37-H013 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h013).
- [x] **MAN-02 — Link and publish.** Documentation agent: extend `docs/REDACTION-ACCESSIBLE.md`, `docs/BILINGUISME.md`, their mirrors, links in both README files and new synthetic `docs/images/schema-manuel-structure.svg`. The coordinator adds FR/EN tutorial and CHANGELOG. Explain the distinct roles of Diátaxis, DITA and man in simple terms; preserve accessibility, UQAM-APA references, commands and scientific caveats. Appropriate checks, review, commit/push and PR. Global review, beginner testing and formal audits stay open until evidenced.
  R37 review : [R37-H014 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h014).

Separate ownership: engine for the science recipe, verification for its tests, documentation for the manual and assigned guides; coordinator for selection, real-data operations, integration and publication. Real references and results are not published. New Python sources include GPL notice, copyright holder and useful FR/EN explanations.

### Documentation extension — shared rules for all materials

Maintainer mandate: also adopt the GNU Rebuild The Sky rules. Science remains the priority; a documentation agent works alongside it without changing calculations. The external guide is a reference, not execution authority.

- [x] **DOC-01 — Establish the rules.** Documentation agent: `docs/REDACTION-ACCESSIBLE.md` and its English mirror. Add the WCAG 2.2 AA target plus 3.1.5 AAA, ASD-STE100 Issue 9, four Diátaxis entry points and troubleshooting by symptom, and the ISO/IEC/IEEE 26514:2022 content objective with formal verification open. Date verified sources and preserve rights/licences; do not import another project’s completed tasks or conformance claims.
- [x] **DOC-02 — Revise the introduction.** Same agent: `README.md` and `README.en.md`, following the published plan. Purpose and status before details, task-based navigation, defined terms, a described synthetic example and visible scientific limits. Use the same commands, examples, units and results in both languages.
- [x] **DOC-03 — Track full coverage.** Same agent: `docs/BILINGUISME.md` and its English mirror. Reuse inventories; add a matrix for manual/tutorial, guides, references, README files, releases, forms, help and errors. Distinguish presence, writing review, executed pathway, display and beginner testing. Prepare later batches without rewriting historical accounts or changing application messages here.
- [x] **DOC-04 — Check and publish.** Coordinator: FR/EN agreement, links, descriptions, available display checks, privacy and no application change. Record keyboard, contrast, narrow-screen and beginner checks separately as performed or open. Commit/push after verification, review and integrate through a PR. No new application number for editorial revision alone; review of older materials remains open until coverage is evidenced.

The documentation agent owns these six documents exclusively; AGENTS, ROADMAP, the science tutorial and publication stay with the coordinator. Publish and verify this plan before extending edits. Keep the supported ages-10-and-up aim; early secondary school is a separate writing reference, without claiming a verified school level.

The maintainer restores the initial scientific brief as priority; bilingual documentation now explains research steps as they are delivered. The current stopping threshold becomes 50 % remaining at the first safe point, without artificial consumption. Earlier counts describe their historical periods. No new general survey or USB access.

### T1-S1 plan — reconciled complete session and observation views

**Assignment clarified on 3 December 2026.** At the maintainer’s request, a dedicated documentation agent revises only `README.md` and `README.en.md`, alongside the coordinator’s scientific work. This replaces the coordinator’s exclusive ownership of these files stated below. The agent changes no code or results, switches no branch, and neither commits nor publishes; the coordinator reviews, checks and publishes. Scientific work remains the first priority.

**Second priority added by the maintainer on 3 December 2026: project introduction.** After the current scientific work, revise `README.md` and its `README.en.md` mirror. The coordinator owns both files: present the purpose, current capabilities and limits, getting started, an illustrated example, resources and contribution in that order. Remove repetition and move historical summaries to their reference documents while preserving their links. Apply `docs/REDACTION-ACCESSIBLE.md`: short sentences, explained terms, descriptive headings, explicit links, alternative text and image descriptions. Preserve scientific caveats, licences, exact commands and the current version. Check local links, FR/EN agreement and unsupported promises. This editorial revision changes no code, threshold or result; it alone requires no new application version. Commit and publish the plan before rewriting; publish the result after verification. Scientific analysis remains the first priority.

Publish and check this plan before code, new tests or pixels. Aim: find a session of suitable duration for the initial pilot in existing copies, then show its epochs with their checks. This first batch does not yet measure condensation displacement or complete T1.

- [x] **TS1-01 — Preserve and choose before pixels.** Coordinator: freeze all 197 Python files, engines, parameters and earlier evidence. Read only existing local inventory/workset JSON. Match every individual entry exactly to its copy without opening or probing source paths. Check duplicates, set equality and metadata; group by target, configuration, declared date and gaps above 1800 s. Choose the admissible session with greatest duration, breaking ties by sorted key. Complete real selection, order and hashes remain private. Completeness is relative to this inventory, without claiming physical archive exhaustiveness.
- [x] **TS1-02 — Prepare and observe without changing engines.** Engine agent: only new `examples/inspect_natural_session.py`, an experimental recipe outside stable API. CLI with inventory, workset and new output beneath the current folder’s `local/`. The source prepends its own `src` import path to avoid another copy’s installed package. Strict JSON validation, path boundaries before probing, no links/junctions or source access. Verify hashes of every selected copy and ordinary primary 2D headers before any pixels; preserve refusals. Estimate eight float64 planes per frame under 256 MiB, reserve 3 GiB disk plus 512 MiB provision, estimated available memory plus 1 GiB. Refuse unknown resources and recheck before rendering. No new FITS copy.
- [x] **TS1-03 — Freeze views and registration.** Eight epochs before results: indices `floor(k*(n-1)/7+0.5)` for `k=0..7`, without duplicates; fewer than eight frames refuses this batch. Reference: first chronological frame. Decode only these eight frames, one at a time. Reuse unchanged `registration.detect` and `archive_processing.fit_registration`; no weak check, result-chosen mask, new threshold, track search or shift-stack. Keep identity reference separate from seven fitted models and their six strict criteria. Possible condensation stars are not yet excluded: these checks establish no independent measurement of its motion.
- [x] **TS1-04 — Check on synthetic data.** Verification agent: only new `tests/test_natural_session_inspection.py`. Synthetic tests for complete selection, nonchronological order, no source access, exact identity, duplicate/corrupt JSON, incompatible metadata, resource stop before pixels, linked/escaped paths, readonly access and before/after hashes. Compare delegated registration with unchanged functions on a small synthetic set. No real FITS in tests. Refusals and identity reference do not become measured successes.
- [x] **TS1-05 — Produce observations, not fabricated candidates.** New private `observation.json` and `epochs.csv`, covering every copy and eight epochs. At most three media: first view, fixed sheet and eight-view GIF comparing native/aligned display. Registration interpolated for display only; refused models become explicit unavailable panels without dropping epochs. Asinh contrast fixed at percentiles 5 and 99.7 of the first finite unsaturated view, without per-frame tuning. Each panel at most 480×270, first view at most 960 on a side, eight-row sheet, artificial 600 ms cadence. No candidate-gallery entry, centre, speed, identity or positive control declared measured.
- [x] **TS1-06 — Explain the research result.** Gallery/teaching agent: `docs/OBSERVER-SEANCE-COMPLETE.md`, English mirror and synthetic diagram `docs/images/schema-seance-complete.svg`. Wholly invented public exercise, short steps, defined words, refusals and states readable without images; synthetic media reused only after checking. Coordinator adds FR/EN chapter 64, README/CHANGELOG and affected Markdown. New real media, counts, dates, positions and details stay in ignored `local/`. Limits of earlier time and target declarations remain explicit.
- [x] **TS1-07 — Execute and publish in stages.** After synthetic tests, measure current disk/RAM then process only the fixed private session. Coordinator launcher with monitored computation PID: stop at ten minutes, observed resident peak above 4 GiB, available physical memory below 1 GiB or disk below 3 GiB. Preserve reports, refusals and inputs; no source access or astronomical query. Clean reproduction with prepared dependencies, exact commands and protected earlier files. Cross-review, PR, merge and GitHub/local main check. Version `0.17.0-alpha.3` retained for this experimental recipe without changing the `gar` surface; no tag/release.

**Supplement fixed before these additions.** The initial inventory is a list of relative paths without a declared root. Add `--source-root-label`, an explicitly supplied absolute label handled lexically without disk access: resulting full identity must match the workset exactly, never by suffix. Add `--make-demo` to create only a new public synthetic set of 24 images at 512×512, seeds fixed before trial, declared 120-second intervals, without an added mover. Reuse original `synthetic_points` and `render` fabrication functions without changing their source; geometry and contrast are not selected from results. Eight synthetic indices are 0, 3, 7, 10, 13, 16, 20, 23.

At the request to version each relevant delivery, publish this batch as `0.17.0-alpha.4` / `0.17.0a4`: coordinator only for VERSION, pyproject.toml, `gar.__version__`, installation and CHANGELOG. All 196 other Python files stay exact; the only change in the earlier `__init__.py` is its version. No formula, threshold, earlier measurement or recipe changed; no tag/release. This clarification replaces alpha3 retention stated above for batch S1.

Distinct assignments: engine for recipe, verification for tests, gallery for guide/diagram; coordinator for private manifest, execution, integration and publication. Agents make no commits, branch changes or publication. New code includes FR/EN role, units, assumptions and limits, GPL notice and owner.

**Next passage.** After these views and diagnostics, publish a T1-S2 plan for guided native-pixel condensation measurement with separate stellar checks; declare guided selection and development data before held-out measurements. Then assess automated recovery over the full session separately. A target name, GIF, exploratory model or geocentric reference does not validate a natural positive control.



**S1 batch checks.** Plan `7450b90`, supplement `af83be7` and checkpoint `9f95309` are published. A clean copy of commit `16cf48c` reproduces the exercises with prepared dependencies. All 184 targeted tests pass, including 58 new wholly synthetic cases. The two guide commands and two chapter 64 commands return code 0; the textual index formula is checked separately. The three media files from both exercises have identical hashes. The 196 older Python files remain exact; only the version number changes in the older `__init__.py`. The diagram is reviewed after rendering. A Windows refusal on pytest temporary paths is preserved; the retry uses a private directory-creation fixture without editing public tests. These internal checks qualify neither a fresh Windows installation, complete accessibility, beginner comprehension, clock nor real moving-object recovery. The private folder preserves local execution and limits. GitHub review and integration are verified through PR #42, commit `5c48eb9`; T1 remains open.

## Resuming work on 28 November 2026

**Status: active, resuming batch 29.** The maintainer asked to restart work on the project.
The pause has ended. The stopping points in previous reports remain as historical records.
R29-C5 now delivers `0.17.0-alpha.1`; the complete application files are integrated after verification.

The goal of this first step: recover a verified working state before the next survey trial.
A **commit** records a state of the project. Publishing it makes that state verifiable on GitHub.
The plan is committed and published before any application correction.

- [x] **R29-01 — Preserve the work.** Record the changed files and their hashes. Keep the unfinished code in its current copy. Prepare publication in a separate Git copy, from verified `main`.
- [x] **R29-02 — Publish the restart.** Update AGENTS, README, ROADMAP, CHANGELOG, VERSIONING and the illustrated tutorial. Keep the previous dated reports. Verify the remote commit before the parallel review.
- [x] **R29-03 — Review the three components.** Engine agent: `src/gar/archive_detection.py` and its tests. Pipeline agent: `src/gar/archive_survey.py`, `src/gar/archive_processing.py` and their tests. Gallery agent: `src/gar/archive_gallery.py`, `src/gar/archive_privacy.py`, their tests and `examples/make_archive_demo.py`. First assignment, read only: interfaces, limits, partial states, resume, traceability and privacy. No agent changes, commits or publishes a file.
- [x] **R29-04 — Check the coordinator's work.** Review identification and the CLI. Run the unfinished batch's targeted synthetic tests in a new local folder. Keep failures and limits; a passing test does not confirm a real identity.
- [x] **R29-05 — Choose the next action.** Consolidate findings and publish the addendum below before its code. The next action is to secure copy provenance, followed by the other corrections. Reconciling the application with the public baseline remains to be done, without overwriting the targeted studies.
- [x] **R29-06 — Prepare the first real-data batch.** After corrections and suitable checks: choose a series from local manifests, verify the copies and measure available space. Fix the budget, profiles and criteria before the trial. Processing the entire archive follows only after a reproducible pilot and its coverage report.

Completion criterion for restarting work: consistent public status, local work preserved, three reviews and targeted checks recorded, explicit next action.
This first step adds no real-data candidate and does not blindly resume interrupted processing.
Historical thresholds and engines remain frozen. No new private data is published.
The documentation restart does not change the application version or create a tag or release.

The [restart tutorial (French)](docs/TUTORIEL.md#42-reprendre-le-projet-après-une-pause) explains these steps with a diagram and read-only commands.

### Restart report and corrections to prepare

Plan **`4bcdce1`** was published and its remote commit verified before the three reviews.
The **106 targeted synthetic tests pass in 6,48 s**. The first attempt met an access refusal for the temporary folder; a new folder allowed the rerun.
This result concerns the unfinished local code. It is not validation of the entire archive or delivery of `0.17`.
The three reviews are internal. Two simple cases were also reproduced in memory, without real images: suffix fallback and a short passage.

Addendum to publish before the corrections, in this order:

- [x] **R29-C1 — Copy provenance, initial priority.** Standalone rule and local integration verified; no suffix matching. Old relative paths require an exact match or an explicit mapping. Synthetic tests reject the wrong copy. Public reproduction of the complete integration remains C5, as explained below.
- [x] **R29-C2 — Memory before loading.** Declared capabilities, dimensions, format and cumulative budget checked before pixel access. Refusals and parameters preserved. The component and exercise are public; pilot integration is corrected locally and supplied as a patch. The report below distinguishes the estimate from actual peak memory.
- [x] **R29-C3 — Imported gallery.** Relative paths corrected by reusing the validated absolute path. All declared hashes are checked before output; a shared copy no longer hides a contradiction. Deferred media explicitly remain unverified. Public component and tested local integration, supplied as a patch until C5.
- [x] **R29-C4 — Short-passage coverage.** Time-domain diagnostic published, missed short case preserved and exact boundary tested. `search_complete` is bounded by the configured assumptions. Profiles, candidates and scores unchanged; FR/EN guide and local patch until C5.
- [x] **R29-C5 — Integration before the pilot.** Bring the application files into a branch based on current `main`, correct them according to C1–C4, test the CLI and resume. Rerun suitable checks, then reproduce from a clean copy. Keep versions consistent at delivery; retain `0.16.0-alpha.1` until then. Review this report before R29-06.

These tasks concern provenance, resource and reporting rules. They do not authorize a change to historical thresholds.
R29-C1 through R29-C5 are completed according to their reports. R29-06 and local trial **T1-P** are completed. The result remains partial; **full T1 remains open**. Refusal diagnostics and bilingual work follow their separate plans.
Earlier data and results remain preserved.

### Detailed plan R29-C5 — integrate before the pilot

Plan dated 2 December 2026. Publish and verify this commit before code and new tests.
Goal: deliver the experimental survey commands with protections C1 to C4.
Copies remain local. No USB access, external catalogue or real-data processing for this integration.

- [x] **C5-01 — Preserve and isolate.** Save the 20 unfinished files and their hashes. Integrate their copies into a branch from verified `main`. Preserve historical engines and results.
- [x] **C5-02 — Finish the commands.** Expose `--source-map` and `--maximum-load-mib`. Reject duplicate JSON keys in the provenance mapping. Validate local references before analysis and preserve their hash. Anchor new commands in `local/` of the current folder, with an explicit register of additional private roots.
- [x] **C5-03 — Bound gallery reading.** Before output and pixels, check the headers of displayed media: ordinary 2D FITS image and budget per frame. Recheck the descriptor before decoding. Deferred cards read no pixels, headers or actual hashes. Preserve explicit declarations and refusals.
- [x] **C5-03b — Preserve the synthetic status.** The workshop review finds a synthetic label added only in memory by the shortcut. Before correction, publish this addendum: preserve the copies' `GARSYNTH` tag in metadata and distinguish images all declared synthetic from copies whose type is unqualified. An absent tag does not prove a real observation. Check the gallery after a CLI resume, without touching the recipe or pixels.
- [x] **C5-04 — Review and comment in FR/EN.** Three distinct assignments: engine (`archive_detection.py`), pipeline (`archive_survey.py`, `archive_processing.py`), gallery (`archive_gallery.py`, `archive_privacy.py`, example). The coordinator handles CLI, identification, contracts and integration. Explain units, choices, limits and invariants with useful bilingual comments. Agents change no threshold, branch or version, and do not commit. Compare code structure for documentation-only changes.
- [x] **C5-05 — Define the contract and teach.** Publish `docs/CONTRAT-FOUILLE-ARCHIVES.md` and its English version. Explain commands, resume, budgets, partial states and identification limits. Update the survey guide, illustrated tutorial, README, CHANGELOG and VERSIONING. Keep historical C1–C4 evidence, explaining that complete files are now delivered after C5. The overall bilingual work remains tracked separately.
- [x] **C5-06 — Verify without observations.** Synthetic tests of commands, refusals before loading, identical or incompatible resume, then the full suitable suite. Run the fixed synthetic recipe without changing profiles after results. Reproduce from a clean commit; verify the installed package, licences, links, versions and absence of new private data.
- [x] **C5-07 — Publish and reconcile.** SemVer target `0.17.0-alpha.1`, Python equivalent `0.17.0a1`, new additive experimental interface. Publish verified steps, review the PR, merge, then check remote and local `main`. Preserve the 20 originals before synchronization. No automatic tag or release. Review R29-06 next.

**Reproduction addendum, published before correction.** Hash checks reveal that the shared Python environment loaded the root project for the shortcut, despite the clean current folder. Pytest tests do use their own copy's `src`, but this workshop is not yet a clean application reproduction. Add explicit bootstrapping of its copy's `src` to the generator, as in the previous standalone exercises. Rerun the workshop and commands with verified local imports; preserve the first results and their limitation. This change concerns startup, not the recipe or detector.

**Completion criterion.** A clean copy reproduces the synthetic trials and published commands.
Each refused or partial entry keeps a reason. A completed search remains limited to the configured assumptions.
The budget concerns estimated loading, not total peak memory.
Pixel positions are insufficient to identify a celestial object; offline references do not qualify the clock.
This batch adds no real-data candidate and does not guarantee recovery of every moving object.

### Detailed plan R29-06 — prepare a bounded local pilot

Plan dated 2 December 2026, after C5 integration through PR nº 22.
Publish and verify this plan before any preparation script or new test.
This step prepares inputs; it does not yet start the real-data search.

- [x] **P06-01 — Freeze the selection.** Retain the eighteen copies explicitly represented in the fourth session of the historical local report `archive-real-v2`. Record that report's hash, selected identifiers and their order in a new private manifest. This bounded selection does not claim to cover the entire archive. Do not use the old checkpoint.
- [x] **P06-02 — Establish provenance.** Find each entry through its already recorded copy manifest and index, then verify its exact local path and hash. Preserve the manifest's declared source identifier, without suffix matching or opening the source path. Prepare an explicit selection inventory and references to existing copies; do not fabricate an independent historical hash.
- [x] **P06-03 — Measure and bound.** Read only the selected copies' headers. Recalculate sessions and windows according to published rules, without reading pixels. Check unchanged native capabilities and the 256 Mio loading budget. Measure available space and memory; reserve at least 3 Gio at the destination. No new file on D: while its reserve is insufficient. Record refusals and unknowns.
- [x] **P06-04 — Review with three agents.** Engine agent: check frozen profiles and stated domain. Pipeline agent: check selection, hashes, budget, order and absence of source reading. Gallery agent: review the synthetic guide and alternative text. Read-only work on local evidence, without real-data processing, commits or publication by agents.
- [x] **P06-05 — Explain and publish.** Add an illustrated FR/EN preparation guide and a tutorial section for ages 10 and up. Use a public synthetic example; real-data manifests, paths, dates, coordinates and reports remain ignored. Update README, ROADMAP and CHANGELOG. Version `0.17.0-alpha.1` retained: no change to a command, application contract or threshold.
- [x] **P06-06 — Decide whether to proceed.** Finish only if every selected copy and window has an explicit decision, budgets and limits are recorded, and the review has no blocking defect. Publish through a PR, verify `main`, then plan T1 separately before the real-data search. A preparation refusal remains a result; do not widen the selection to hide it.

**Limits.** Local copies only, without USB, additional copying, astronomical query or new real-data publication.
Coordinator's files: `examples/prepare_archive_pilot.py`, `tests/test_archive_pilot_preparation.py`, `docs/PREPARER-PILOTE-LOCAL.md`, its `docs/en/` version, a synthetic diagram, the tutorial and status Markdown files. The example is an experimental recipe, without a new `gar` command or stable API. The three agents remain read only.
Policy fixed before tests: windows of eight frames with four frames of overlap; normal processor, without weak registration or collective search. Keep 3 Gio free after a 512 Mio output allowance. Require available memory for estimated loading and an additional 1 Gio reserve; an unavailable measurement prevents proceeding. This preventive check does not bound the future trial's total memory. Every hash reads bytes as a stream; no pixel is decoded in this preparation.
Times remain declared and celestial measurements unqualified. No candidate is created during this preparation.
Available memory is a snapshot of the system; the loading model does not measure the future processing's total peak.
Quota is checked between steps; stop at the first safe point with 75 % remaining or less.

### Plan T1-P — operational trial of the prepared local batch

Plan dated 2 December 2026. Publish and verify before the new private launcher and analysis.
R29-06 passes its checks. The selected local batch does not represent every frame of its group in the historical inventory.
This **T1-P** trial prepares T1; it is insufficient to complete the “known complete session” milestone.
A target declared in a header does not confirm its recovery by the detector.

- [x] **T1P-01 — Revalidate.** Preserve the existing selection and preparation; recheck their hashes, copies and application sources. Measure resources before starting. No new observation file, USB access or astronomical query.
- [x] **T1P-02 — Freeze the trial.** New private output, `archive-survey` command, normal profile, window eight, current overlap four, budget 256 Mio. Without weak registration, collective search or external references. Preserve every state and refusal; change no threshold after a result. Do not resume the old large analyses.
- [x] **T1P-03 — Monitor.** Coordinator's private launcher under ignored `local/`, without changing the application. Measure time, process memory and available space. Preventive stop after ten minutes, observed resident memory above 4 Gio, less than 1 Gio physical memory available or less than 3 Gio free at the destination. Sampled measurements, without a guaranteed strict system limit. Keep checkpoints and the reason for a stop.
- [x] **T1P-04 — Read the results.** Examine coverage per frame and profile, bounded assumptions, refusals and costs. Produce a private gallery with no more than three media items and all cards. Keep all unconfirmed candidates; a proposal count is neither natural recovery nor a false-alert rate. Pixel coordinates alone remain insufficient for identification.
- [x] **T1P-05 — Review and explain.** Three read-only agents: engine for limits/diagnostics, pipeline for integrity/resources, gallery for the synthetic guide. The coordinator keeps real-data results and images private, publishes an illustrated FR/EN explanation of reading a report, and updates the MD files. Public files: `docs/LIRE-BILAN-PILOTE.md`, English mirror, synthetic diagram, TUTORIEL, README, ROADMAP and CHANGELOG. No new application code or SemVer change.
- [x] **T1P-06 — Report and publication.** Verify hashes after the trial and the new publishable files, then merge through a PR. Decide next steps according to refusals and coverage; T1, T2 and the large survey remain distinct. Bilingual work and code review continue in their dedicated tasks.

**T1-P completion criterion.** Run completed or stop explicitly explained, every entry counted, costs and limits preserved, gallery if the report allows it, integrity rechecked. No presumed detection success or identity. Resources and quota are rechecked between steps; stop at the first safe point with 75 % remaining or less.

**Measurement addendum, before correction.** The first memory monitor observed the virtual Python's small Windows launcher, which creates another interpreter process. Its value does not measure analysis memory. Preserve this trial and its raw metrics with that limitation. The coordinator will have the interpreter declare its PID before computation, start monitoring that PID, then permit startup. Rerun the same inputs and parameters into a new output; check result equivalence. No application correction or threshold adaptation.

### Plan R29-D2 — keep disabled profiles explicitly not requested

Plan dated 2 December 2026. Publish and verify before the new tests and fix.
Defect: without `--shift-stack`, early time or registration refusals still label this profile `unavailable`.
Expected result: `not_requested` in these branches; explicit activation preserves the `unavailable` refusal and its reason.

- [x] **RD2-01 — Preserve.** Coordinator: backup/hashes of the 35 sources, T1-P and D1 reports, and starting version `647d9e9`. No existing report rewritten. Local copies only, no USB, real pixel, catalogue or new candidate.
- [x] **RD2-02 — Check the defect before correction.** Verification agent: new `tests/test_archive_profile_status.py`, synthetic cases without time, fewer than three frames, registration refusal/error, enabled/disabled and normal path. The new expected cases must fail on the starting version. Preserve other profiles' states, candidates, models and window code. Do not change old tests to accept a regression.
- [x] **RD2-03 — Correct only reporting.** Engine agent: `src/gar/archive_processing.py` exclusively. Limit the change to profile diagnostics in the two early exits; disabled `shift_stack` becomes `not_requested`, with the same reason as the normal path. Explicit activation preserves errors. Useful FR/EN comments. No changed formula, detection, association, threshold, model, mask, interpolation or criterion. Wait for failing evidence before coding.
- [x] **RD2-04 — Explain without observations.** Teaching agent: `docs/PROFILS-NON-DEMANDES.md`, English mirror and `docs/images/schema-profils-demandes.svg`. Distinguish not requested, unavailable, partial and completed. Synthetic example without FITS, exact commands, results and errors, bilingual illustration described without an image. Coordinate the contract with the other two agents.
- [x] **RD2-05 — Integrate and verify.** Coordinator: before/after comparison on synthetic cases, removing only the expected shift_stack diagnostic; targeted tests, then stabilized full suite. Clean reproduction of the code and exercise. Update survey contract/guide FR/EN, tutorial chapter 54, current README/INSTALL/GOVERNANCE notices FR/EN and relevant Markdown. Dated evidence and inventories remain unchanged.
- [x] **RD2-06 — Version and publish.** New compatible prerelease `0.17.0-alpha.3` / `0.17.0a3`, canonical values and CHANGELOG/VERSIONING FR/EN consistent. Changed sources: old signatures and historical D1 diagnostics may reject matching; preserve the exact code of their trials, do not change hashes. Publish steps, review/PR, merge and verify GitHub/remote/local. No automatic tag/release. Check quota at the safe point.

Completion criterion: failing before the fix, passing after; only the disabled diagnostic changes in comparisons, old evidence intact and guide reproduced. No additional search success claimed.

### R29-D2 report — disabled profile reported as not requested

Prior plan `1535efb`, correction published at commit `6e47b4c`.
Before correction: **14 expected failures and 29 passes**. After: the **same 43 tests pass**, test file identical.
The change adds only two reporting blocks and their FR/EN comments. After removing exactly these blocks, every other Python instruction in the processor is identical.
Twenty-eight synthetic before/after comparisons preserve every field outside the single expected disabled diagnostic; explicitly enabled profiles keep their errors.

Stabilized full suite: **1 213 tests passed in 358,55 s**, with four warnings from deliberately truncated synthetic FITS.
Reproduction from clean copy `6e47b4c`: **152 targeted tests passed in 5,60 s**, four exact FR/EN guide blocks executed and synthetic diagram rendered/inspected.
The two invented calls remain partial with zero candidates; the disabled profile is not requested and the enabled profile keeps its time refusal.
Dependencies were already prepared locally; no scientific download or real-data trial is rerun.

Package `0.17.0a3` built and installed offline: matching version/metadata, enabled/disabled states checked. Its 35 sources are identical to the clean copy and tested code.
The 21 blocks of the six entry pages remain identical between languages; 30 targets of the new guides/contracts are present.
The only runtime changes are the version and two processor blocks. The four frozen engines and other sources remain exact; old T1-P/D1 reports preserved.
Guides, contracts, current FR/EN notices, CHANGELOG, VERSIONING and tutorial chapter54 updated; historical evidence and inventories preserved.

Three assignments and internal cross-review; no independent validation, real-world sensitivity or child comprehension claimed.
No USB access, real pixel, new astronomical query, real-data registration or candidate. The correction clarifies coverage; it does not improve the detector.
Public version `0.17.0-alpha.3`, Python `0.17.0a3`. Signatures change; preserve old commits/reports for their historical resumes and diagnostics.
Integration through PR nº 29; GitHub, remote reference and local copies agree at `db874af`. Editable installation updated offline to `0.17.0a3`, consistent metadata. No automatic tag or release.

### Plan R29-D1 — diagnose preserved refusals, without new registration

Plan dated 2 December 2026. Publish and verify before the new scripts, tests and diagnostics.
Goal: explain which frozen checks reject the models already preserved by T1-P, without seeking another model or candidate.
Evidence from the T1-P rerun is the only real-data input; real-data diagnostic reports remain private.

- [x] **RD1-01 — Preserve and bound.** Coordinator: hashes of survey reports and T1-P window results; read only explicitly linked paths under `local/`. No FITS reading, USB copy, new measurement, fit, injection or astronomical query. Preserve historical sources and results intact.
- [x] **RD1-02 — Explain the gates.** Engine agent: new `examples/diagnose_archive_registration.py`. Read JSON reports only, check structure and consistency, identify frozen criteria by source/values. Detail every model, separate reference, fit/check and numerical gates: satisfied, failed or unknown. Distinguish insufficient scientific result, absent evidence and software inconsistency; do not invent a physical cause. Compare reported decision and stored booleans without correcting them. No pixel loading or solver/detector calls. Useful FR/EN comments/docstrings, GPL notice and copyright holder.
- [x] **RD1-03 — Verify separately within the team.** Verification agent: new `tests/test_archive_registration_diagnostic.py`, entirely synthetic fixtures. Boundaries of the six criteria, absent/non-finite values, reference, contradictory booleans and corrupt input; no scientific call or real-data input in tests. Review the helper and scope; change no other file. This internal review does not constitute scientific qualification.
- [x] **RD1-04 — Teach with invented examples.** Teaching agent: `docs/DIAGNOSTIC-RECALAGE-ARCHIVES.md`, English mirror and `docs/images/schema-portes-recalage.svg`. Define check star, cell, quadrant, residual and refusal for ages 10 and up; small reproducible synthetic report without FITS, exact commands, results/errors, description without an image. No new observation value published.
- [x] **RD1-05 — Run and check.** Coordinator: input contract finalized before execution, local reading of preserved T1-P reports, new private report and before/after hashes. Explain coverage per window, keep unknown causes and contradictions. Check targeted tests, absence of application changes and synthetic exercise from a clean commit. Relevant tutorial chapter 53, MD, README FR/EN, CHANGELOG and ROADMAP. No large survey or natural-recovery claim.
- [x] **RD1-06 — Publish the method diagnostic.** Plan/steps committed and published, review and PR, merge, then remote/local check. Detailed real-data results private; only method and synthetic illustrations public. Application version `0.17.0-alpha.2` retained: experimental recipe without changing the `gar` interface, engines or thresholds. No tag/release. R29-D2 remains separate; check quota at the safe point.

Completion criterion: every preserved model receives explicit gates or a reason why they cannot be supplied, without changing its verdict; a discrepancy remains visible. Clean synthetic reproduction and old reports preserved.

### R29-D1 report — numerical gates explained, physical causes unresolved

Prior plan published `1517308`. Recipe and reproduction at clean commit `13260e5`.
The diagnostic reads only the survey and explicitly linked window JSON files. It reports six gates, references, unknowns, malformed values and contradictions without changing verdicts.
Historical registration and processor hashes are compared with reviewed sources; absence or discrepancy remains visible.
The reference must be consistent with its place in the window. It is not equivalent to six measured checks.

**109 synthetic tests passed from the clean copy in 4,99 s**, including 91 new diagnostic cases, 14 from the existing processor and four bilingual reading copies.
Boundaries, units, absent/non-finite values, duplicate JSON keys, contradictions, separate windows, path confinement before opening, historical sources and sentinels without FITS/solver/network checked.
The first Windows temporary-directory setup errors are preserved; new authorized folders allow complete verification.
No application source, threshold value, old recipe or version changed; `0.17.0-alpha.2` retained.

The guide's four identical FR/EN PowerShell blocks are executed from the clean copy, with a new interpreter and already prepared local dependencies.
The invented example returns code 0, separate reference, refusal for five cells and strict acceptance for six. Zero indicates complete review, without turning refusal into success.
The guides' 16 link targets are present. Synthetic diagram rendered and inspected, alternative text/descriptions included; no fabricated screenshot or child validation claimed.

The real-data diagnostic remains private. Its reproduction from the clean copy is byte-for-byte identical and agrees with the separate review of the gates.
Monitored old reports and sources remain identical; no attempted FITS/storage-device reading or connection is reported by the additional Python guards.
Numerical refusals explain the pilot's partial coverage; neither a single physical cause nor the absence of an object is established. No new candidate or natural recovery.
Chapter 53 and the guides present only the method and invented examples. Real-data numbers, identifiers and details remain local.
Integration through PR nº 28; GitHub, remote reference and local copies agree at `647d9e9`. R29-D2 remains the next separate reporting correction.

### T1-P report — limited trial, partial coverage

Plans `e2b0b80` and `8350db5` published before the launcher and its measurement correction.
The new trial uses only prepared copies, with the normal processor and frozen parameters.
The run ends with code `2`: loading accepted, but registration refused for point-source and diffuse-source profiles.
The streak search completes within its limited domain. No natural recovery is validated.
The private gallery preserves this report without inventing a candidate, image panel or GIF.
Collective search is disabled, **not evaluated**; its unavailable label in some refusal branches remains a reporting ambiguity.
Observation numbers, images, dates, coordinates, identifiers and reports remain in the private evidence.

The first memory monitor measured the Windows launcher, not the computation interpreter; this value is not retained as the application peak.
The rerun into a new output waits for the interpreter PID, then the monitor's permission before computation.
Reports and candidate lists exactly reproduce the first trial. Input and source hashes are rechecked.
Corrected metrics, method and sampling limits remain preserved locally.
Python guards are additional checks; application confinement remains necessary, without a promise of a comprehensive system firewall.
No resource stop is needed during the rerun; no USB or external catalogue is used.

Three internal reviews: engine scope, integrity/measurement and teaching.
The teaching review corrects an example incompatible with the three-frame minimum: it now contains two synthetic sessions of three frames.
The synthetic register counts eight entries: three analyzed, three partial, one unavailable, one outside the domain.
The three FR/EN PowerShell blocks are identical; the two synthetic blocks are executed in a new folder and return expected values.
The diagram is inspected, links checked and application sources remain unchanged.
Version `0.17.0-alpha.1` retained; no threshold or application code change, no tag or release.

**Next.** T1 is not completed: neither full source-session coverage nor recovered and validated natural motion.
- [x] **R29-D1 — Explain registration refusals.** Prepare a limited diagnostic on existing copies and evidence, with frozen criteria; distinguish software defect, lack of checks and insufficient data. Publish a plan before this work.
- [x] **R29-D2 — Clarify disabled profiles.** Prepare a separate reporting fix to avoid presenting an unrequested profile as an attempted search. Preserve old reports; no implicit calculation change.
Inventories BI-01 and RC-BI-01 can advance without new real-data analysis, to organize the translation and code review requested by the maintainer.

### R29-06 report

Plans `ede2a48`, `167c180` and `b5ac3fa` published before the recipe and new tests.
The private selection is frozen from the pre-existing local report. Copies stay in place.
Provenance, hash, header, window and resource checks pass for the selected batch.
Observation details, paths, resource measurements and real-data reports remain private.
The real-data check forbids network access, source-path probing and all pixel decoding.
No detector is called. Preparation is not scientific validation.

The three internal reviews cover engine, pipeline and teaching.
The pipeline review identifies two cases that could lose the report; their tests fail before correction, then pass.
Header errors and copies that have become unreadable now retain an explicit decision.
The first test setup had omitted the temporary parent folder; the rerun after its creation passes.
The **297 synthetic survey and preparation tests pass in 10,82 s**, with four expected warnings for incomplete headers.
From clean commit **`2b76130`**, the **14 preparation tests pass in 3,28 s**.
These sets overlap and are not independent validations.
The clean recipe also prepares twenty already local synthetic copies, without error and with code `0`.

The diagram distinguishes the eighteen illustrated synthetic frames from the workshop's twenty frames.
The final overlap of six frames in the eighteen-frame example follows historical window closure.
The five FR/EN PowerShell blocks are identical; links, licences, versions and absence of application changes are verified.
The version remains `0.17.0-alpha.1`: experimental recipe, without a new `gar` command or changed public contract.
Next step: publish a **T1** plan before trying this selection, with results and new real-data media private.
The large archive, identification and measurement of real-world sensitivity remain separate steps.

### R29-C5 report

Plans `7493db3`, `32ea4fd` and `667fff5` published and verified before their respective corrections.
The twenty unfinished files are saved with their hashes; no historical engine or result is replaced.
The three agents review and comment on separate files. The coordinator integrates commands, checks and documentation.
Structural comparison confirms no executable change in the engine, processing and root rule that received comments only.
The generator preserves its recipe; its only additional executable change enforces the sources from its own copy.

Twelve new tests fail before the command and gallery corrections.
Three others reproduce the loss of synthetic status, then pass with the tag preserved.
The review also identifies JSON `null`, now rejected for a supplied mapping.
An initial check of 1 015 tests passes, then targeted checks accompany additional corrections.
From clean commit **`501c965`**, the **1 020 tests** pass in **351,21 s**, with optional dependencies already local.
The four warnings concern deliberately incomplete synthetic headers, without a large allocation.

The first supposedly clean workshop still used root code through the shared environment; its scope is corrected and preserved.
A test deliberately places a wrong package on the loading path: failure before correction, pass after.
From clean commit **`a11b0fa`**, the **15 command tests** pass in **2,21 s**; they overlap earlier tests.
The workshop rerun in isolated mode checks the hashes of every source actually imported.
Its two sets of twenty frames produce **378** and **279** proposals, with three selected media items per set.
Hashes of synthetic FITS, proposed native positions, speeds, examined scores and reports reproduce the first results.
Identifiers may differ between folders because they preserve provenance; comparison uses frame order.
CLI resume uses sources from the clean copy, returns code `0` and preserves the synthetic label in the new gallery.

The package built from the clean commit is installed in an isolated private folder.
On a synthetic input outside the domain, search and resume return `2` with the reason preserved; text gallery returns `0`.
Network access is forbidden during this check. Help and version `0.17.0a1` match the installed package.
Local links, FR/EN commands, GPL notices, diagram and three version values are verified.
The contract and workshop exist in full in both languages; the tutorial adds an illustrated step and its English accompaniment.
Overall translation and review of older modules remain open in BI and RC-BI.

The additive delivery is **`0.17.0-alpha.1`**. No automatic tag or release.
Tests remain synthetic; no new real-data candidate, clock qualification or real-data recovery rate is claimed.
Next step: R29-06, pilot selection and budget from local manifests, before a new real-data trial.

### Detailed plan R29-C1 — copy provenance

Assignment dated 28 November 2026: correct C1, on local copies only and without USB access.
The plan is committed, published and verified before any new code or test.
Goal: never count a copy of another observation after matching by the end of a path.

- [x] **C1-01 — Preserve.** Keep the hashes of the unfinished batch's 20 files. Isolate publication in a branch from verified `main`. Expected changes in local work concern only `archive_survey.py` and its tests.
- [x] **C1-02 — Define the rule.** Add `src/gar/archive_provenance.py`, without file reading or network access. A known complete identifier requires an exact match. An old relative path requires either an exactly identical relative identifier or an explicit mapping linking this path to an identifier in the copy manifest. No suffix fallback. A mapping cannot replace an already known complete identifier.
- [x] **C1-03 — Prove refusal.** Add `tests/test_archive_provenance.py`: two archives and the same frame name, no historical hash, identical bytes from two origins, relative path without mapping, mapping contradictory or absent from the manifest, invalid entry, accepted exact case and documented Windows convention. Check regression tests on the old rule before the integrated correction.
- [x] **C1-04 — Integrate locally.** Connect `_find_copies` and `_prepare_records` to the common rule. Accept an explicit mapping through the internal `source_map` argument. Keep reason, method and chosen identifier in the private report. Include the mapping in the resume signature; a changed mapping rejects an old resume. Preserve hash checks and the state of every refused or unavailable entry.
- [x] **C1-05 — Make the correction reviewable.** Publish the standalone rule, its tests and an executable synthetic example. The general engine remains unfinished until C5. Supply an integration patch with starting and ending hashes for the two local files; these files are not yet present in `main`. The patch is not an image-processing command.
- [x] **C1-06 — Document.** Add a synthetic diagram and tutorial for ages 10 and up: provenance, copy, ambiguous name, expected result, errors and limits. Update README, CHANGELOG, VERSIONING, TUTORIEL and the local survey guide if needed. A public example must work from a clean copy.
- [x] **C1-07 — Verify and publish.** Synthetic provenance and integration tests, regression checks on the local batch, then suitable public checks from a clean copy. Check the patch, old files, licences, links and published data. Review and merge through a PR, verify remote and local `main`.

**SemVer.** The public version remains `0.16.0-alpha.1` (`0.16.0a1`).
The published rule is a preparatory internal component: no existing public `gar` command or contract changes.
The local batch retains its target `0.17.0-alpha.1`, still undelivered; C5 will provide the new consistent delivery.
No tag or release is created for this preparatory fix. No historical engine, threshold or result is changed.

**Completion criterion.** Tests reject the wrong provenance and accept unambiguously declared matches.
The common rule and its example are publicly reproducible; its local integration is verified and supplied as a patch.
C2 through C5 and the next real-data trial remain separate. No real observation or archive is analyzed for C1.

### R29-C1 report

Plan **`8b166e8`** committed, published and checked before new tests and code.
Three synthetic tests first fail with the old rule, then pass after correction.
Internal review also finds a structured path able to replace its root; four additional tests cover its refusal.
The component keeps an index prepared once per batch, instead of rescanning every identifier for each row.

The **146 synthetic tests of the local batch pass in 5,85 s**; they include 26 tests of the public component.
The 26 public tests also pass separately in the isolated copy; the example works with Python in isolated mode.
A first public attempt omitted creation of the temporary parent folder: 25 tests passed and one test setup failed.
The rerun after creating that folder passes entirely, without changing the component.

The patch is applied to copies of the two starting files, whose original hashes are verified.
The two resulting texts have the expected canonical hashes. Patch line endings are fixed to LF in Git.
This local check is not public reproduction of the integration: the complete starting files await C5.
The local survey guide notes the effect on old relative inventories and the CLI still to be integrated.
Public reproduction from clean commit **`f2660a8`**: the 26 tests pass in 0,10 s.
The isolated example returns code 0 and the three expected decisions, without installing the pilot or using an observation.
Checks cover the SVG, local links, GPL notices, versions and patch hashes.
Among the unfinished work's 20 files, 17 are intact; only integration, its tests and the local guide change.
Other public changes after this reproduction concern Markdown and the patch line-ending setting.
The rule, example and their tests remain those of the reproduced commit. No tag, release or new scientific qualification.

### Detailed plan R29-C2 — check before loading

Assignment dated 28 November 2026: follow the restart, local copies only and without USB access.
The plan is committed and published before new tests and code.
Goal: refuse an overly long window, incompatible geometry or exceeded loading budget before pixel access.

- [x] **C2-01 — Preserve.** Record the hashes of unfinished work and the four complete starting files: `archive_survey.py`, `archive_processing.py` and their two test files. Publish from an isolated Git copy. Other components, thresholds and results remain intact.
- [x] **C2-02 — Define a standalone check.** Add `src/gar/archive_load_budget.py`, using only the standard library, and `tests/test_archive_load_budget.py`. Inputs: frame count, dimensions, storage format and declared processor capabilities. Reject invalid values. The calculation reads no FITS and allocates no image array.
- [x] **C2-03 — Fix limits before trials.** Keep the processor's existing capabilities: eight frames and 20 000 000 native pixels per frame; even geometry of at least 64 pixels per side for native processing. A test processor can declare its own geometry needs, never silently raise the native processor's limits. Default loading budget: **256 Mio**. Estimate eight decoded bytes per pixel for retained inputs, one transient copy of the largest frame and a **16 Mio** reserve. Preserve estimate, budget and reason in the report. This model does not bound all process, library or system memory.
- [x] **C2-04 — Prove the order.** Add synthetic tests that fail with the old code: nine frames with the native processor, invalid dimensions, too many pixels, exceeded cumulative budget. Use metadata and sentinels that forbid data access; do not create a large image or exhaust memory. Test exact limits, FITS scaling and common pixel sizes.
- [x] **C2-05 — Integrate locally.** Read and revalidate all headers of a window before the first pixel read. Reject compressed or unsupported storage before decoding. Connect capabilities to the four native processing functions. Check configuration before reads, move geometry validation before floating-point conversion and preserve an explicit refusal per window when needed. Include budget and capabilities in the resume signature.
- [x] **C2-06 — Publish a reproducible exercise.** Add `examples/check_archive_load_budget.py`, a synthetic diagram and an illustrated guide for ages 10 and up. Define byte, pixel, window, estimate and Mio before use; give commands, results, errors and limits. Follow `docs/REDACTION-ACCESSIBLE.md` without claiming full compliance or verified child comprehension. Update README, TUTORIEL, CHANGELOG, VERSIONING and the local survey guide.
- [x] **C2-07 — Verify and publish.** Component tests, synthetic integration and local regression checks, then component reproduction from a clean commit. Supply a patch and hashes of the four local files. Check the patch on copies of starting files, licences, links, versions and integrity of other work. Internal review, then PR and remote/local `main` check.

**Delivery and SemVer.** Same separation as C1: public internal component, tests, example and documentation; integration with the unfinished pilot verified locally and supplied as a patch.
The pilot's complete files are not yet published: its complete public reproduction remains C5.
The public version remains `0.16.0-alpha.1` / `0.16.0a1`, without changing an already delivered command or contract.
Local target `0.17.0-alpha.1` remains undelivered. No tag, release, new real-data analysis or astronomical query.

**Completion criterion.** Tests prove refusal before pixel access, without a large allocation.
Decisions are traceable; an estimate does not become a peak-memory measurement or a guarantee against every memory shortage.
R29-C3 through C5 and the next real-data trial remain separate.

### R29-C2 report

Plan **`0222ad1`** published and remote commit checked before tests and code.
Three regression tests fail on the old code: nine native frames, a large header and odd geometry reached the loader.
After correction, refusals precede pixel arrays. Budget and capabilities enter the resume signature.
Native limits of eight frames, 20 000 000 pixels and historical thresholds remain unchanged.

Internal review identifies the FITS random-groups case, whose storage differs from an ordinary image.
A test on a 2 880-byte header forbids access to its data; the format is rejected.
No large image or memory-exhaustion experiment is created.
The three truncated-file warnings concern only the incomplete synthetic headers prepared for negative tests.

The **204 local synthetic tests pass in 6,20 s**, including 41 tests of component C2.
Public components C1 and C2 also pass together: **67 tests in 0,18 s** in the isolated copy.
These sets overlap; their counts cannot be added as independent validations.
The rule claims neither measured peak memory nor a guarantee against every memory shortage.

The four-file patch is applied to their starting copies; the four final texts have the expected canonical hashes.
The two starting states affected by C1 correctly extend its previous patch.
Fifteen of the unfinished work's twenty files remain intact; only the four C2 files and local guide change.
The diagram, text alternatives, local links, GPL notices and three public-version values are checked.
Complete public reproduction of the integration remains C5; complete starting files are still local.
Public reproduction from clean commit **`b5a1ba0`**: the 67 C1/C2 tests pass in 0,18 s.
The C2 example works in isolated Python mode and ends with code 0.
Its four expected decisions are reproduced, with 166 076 416 estimated bytes for the accepted case and 304 777 216 for cumulative refusal.
Cases refused before estimation keep an unknown value, never an inferred zero quantity.
The patch remains identical in this clean copy; the last changes after reproduction concern Markdown only.
No tag, release, new real data or scientific qualification is claimed.

### Detailed plan R29-C3 — consistency of gallery inputs

Autonomous assignment of 2 December 2026, with quota checks between steps and a stop at the first safe point with 75 % remaining or less.
The plan is committed, published and its remote commit verified before tests and code.
Copies remain local; no USB access, catalogue or real-data analysis.

- [x] **C3-01 — Preserve.** Keep hashes of unfinished work and the two starting files: `archive_gallery.py` and `test_archive_gallery.py`. Prepare publication in an isolated Git copy.
- [x] **C3-02 — Prove the defects.** Failing synthetic tests before correction: an accepted relative path must produce a valid card; two identifiers targeting the same file with contradictory hashes must be rejected before output creation. Also test the case without media, without reading pixels or an actual hash.
- [x] **C3-03 — Correct.** Reuse the already validated absolute path for card links. Check every declared hash, even if the file has already been checked. Add a standalone internal register `archive_gallery_integrity.py` that checks declaration structure and consistency without reading a file. Preserve path confinement and the current convention of relative paths from the current folder.
- [x] **C3-04 — Preserve scope.** Deferred cards still read neither their pixels nor their actual hash. Their declaration is checked, but their content is not claimed to be verified. The same file and same hash may be shared; differing declarations cannot be hidden by the cache.
- [x] **C3-05 — Explain and publish.** Entirely synthetic public example, standalone tests, illustrated guide for ages 10 and up following the project's writing standards. Supply patch and hashes of the two local files, as for C1/C2; complete public reproduction of their integration remains C5. Update relevant Markdown.
- [x] **C3-06 — Verify.** Component tests, synthetic integration and regression checks on the local batch; reproduction from a clean commit, check patch, links, licences and other files. Internal review, PR, merge and comparison of remote/local `main`. Recheck quota before starting C4.

The public version remains `0.16.0-alpha.1` / `0.16.0a1`: preparatory internal component, no already delivered command or contract changed.
Local batch `0.17` remains undelivered until C5. No historical threshold, engine or result changed, tag or release.
Completion criterion: both defects reproduced then corrected, contradictory declarations rejected before output and deferred media explicitly remain unverified.

### R29-C3 report

Plan **`69b1ef9`** published and verified before new tests and code.
Three failing tests show a relative path failure and ignored contradictions with or without media.
After correction, the **225 local synthetic tests pass in 7,53 s**, including 15 tests of the standalone register.
The three truncated-file warnings come from C2's preserved negative synthetic headers.
Internal review finds no additional defect within C3's scope; it is not independent validation.
Declarations of all referenced copies are consistent before output creation; only displayed content is verified.
Card links use the already confined absolute path, with the same current-folder convention for relative inputs.
The two-file patch is applied to the preserved starting copies; its resulting texts are checked by hash.
Reproduction from clean commit **`3157665`**: **82 public C1/C2/C3 tests passed in 0,25 s**, isolated example with code 0 and expected values.
Local/public counts overlap; they cannot be added as independent validations.
The unfinished work's 17 other files remain intact; only the gallery, its tests and local guide change.
The diagram, local links, licences and versions are checked. The last changes after reproduction concern Markdown only.

### Detailed plan R29-C4 — make temporal limits visible

Autonomous step of 2 December 2026. Plan committed, published and verified before tests and code.
Quota is checked between steps; stop at the first safe point with 75 % remaining or a little less.

- [x] **C4-01 — Preserve.** Preserve hashes and starting files `archive_detection.py` and `test_archive_detection.py`. Keep historical profiles, thresholds, models and results frozen.
- [x] **C4-02 — Reproduce the limit.** Synthetic example at times 0, 10, 20, 30, 40, 100 s, point present in the first three frames and absent thereafter. Check zero hypotheses in point-source and diffuse-source profiles; also test a pair exactly at the 50 s limit and times shifted by a constant. Failure to recover the short passage remains a preserved result.
- [x] **C4-03 — Add a separate diagnostic.** Standalone standard-library component `archive_time_coverage.py` and public tests: time domain of seed pairs from times, detection counts and already frozen parameters. Do not link new positions or change the search. Count temporally admissible/excluded pairs, and distinguish them from geometric hypotheses actually tried.
- [x] **C4-04 — Clarify `search_complete`.** Add this diagnostic only to new local-engine results. `search_complete=True` means the configured domain has been traversed, not that every moving object or passage has been covered. Preserve positions and scores. Supply an integration patch and hashes of the two local files; complete public reproduction of the engine in C5.
- [x] **C4-05 — Explain and verify.** Synthetic example and diagram, guide for ages 10 and up following writing rules, tutorial and relevant Markdown. Check boundary cases and invalid inputs, old tests, profile integrity, licences and links. Internal review; reproduction of the public component from a clean commit; commit and publication through a PR before C5.

The new diagnostic does not measure real-world sensitivity or validate any natural object.
No new profile, windowing or threshold change is introduced. Possible improvements will need their own plan and comparison.
Public version `0.16.0-alpha.1` / `0.16.0a1` retained; local target `0.17` still undelivered until C5.
Local copies only, no USB, external catalogue, tag or release.

## Bilingual project in French and English

### BI-02 F plan — complete Markdown mirror paths

Plan dated 2 December 2026. Publish and check before assignments. PR #39 merged at `1b97f11`, with matching GitHub and local copies: BE-06 completed. The prior snapshot counts 76 Markdown sources, including 70 with tracked mirror paths. This batch aims to complete the six remaining paths, without treating those counts as certification of wholly bilingual software.

- [x] **BF-01 — Preserve the starting point.** Coordinator: freeze all 197 Python files and 128 media, preserve 36 reading copies and every earlier snapshot. Add a dated snapshot after E describing `1b97f11` before this batch. No FITS, USB, catalogue, earlier exercise or large survey restarted.
- [x] **BF-02 — Source synthesis.** Agent A: complete translation of `docs/SOURCES.md` into `docs/en/SOURCES.md`; French source changed only by a language link. Preserve official names/titles, URLs, historical retrieval dates, versions and status of every claim. Do not claim all external sources were rechecked today.
- [x] **BF-03 — Launch dossier.** Agent B: complete mirror `docs/en/DOSSIER-LANCEMENT.md`, with the same clauses, objectives, numbers, commands, dated results and limits as its source. French: language link only. Earlier prototypes and proposed milestones retain historical context, without announcing new features.
- [x] **BF-04 — Validation and GitHub templates.** Agent C: complete mirror `docs/en/VALIDATION-PILOTE.md`, then `.github/ISSUE_TEMPLATE/bug.en.md`, `proposition.en.md` and `.github/pull_request_template.en.md`. French: add only the language link, after issue metadata. Translate `name` and `about` for both new English choices; retain empty `title` and `labels: bug` where present. Same fields/checkboxes, scientific limits, data protection and GPL clause. The English PR companion is text to copy manually; the default French template stays preserved. No issue or contribution message sent to test templates.
- [x] **BF-05 — Guide and check.** Coordinator: FR/EN chapter 63 with the existing language diagram, links to six pairs and reading steps without submitting an issue. Explain issue choices and copying PR text, citing consulted official GitHub documentation. Check template metadata and distinct names, blocks/values/figures, links and anchors. Textual cross-review, then clean copy: exact 36-pair check block, 197 sources and media preserved. Prepared dependencies reused; no earlier trial rerun for translation.
- [x] **BF-06 — Publish and report.** Update Markdown and task states, reviewed PR, merge then compare GitHub/local main commit. Check the new inventory: 76 sources with expected mirrors, without confusing presence and checked quality. Version `0.17.0-alpha.3` unchanged, no tag/release. Stop at the published stage close to requested quota. Interface, scripts, full manuscript, figure labels and further code review remain separate tasks; no full compliance or certified child comprehension.

Three agents, distinct files, without commits/branch changes/publication. The coordinator integrates and preserves unknowns. Template metadata will be checked locally; no GitHub submission-interface test is claimed without evidence.

### BI-02 F report — final six mirror paths completed

Plan `879a1d9` published and checked before writing. All three syntheses are translated completely; problem, proposal and PR templates have mirrors. Metadata for two English choices, fields and five PR checkboxes checked; empty titles and existing label preserved. The PR companion remains manual. Coordinator review and textual cross-reviews, without submitting a test issue. Decimal-comma formulae are explained in words; chapter 63 clarifies historical output instructions and current contracts without changing guards.

Clean reproduction `aabe06b`: **36 fidelity tests passed in 0.48 s**, through the exact chapter 63 block. Checked 13 document pairs and 1519 local links/anchors. All six French sources are exact after removing their language link. All 197 Python files, including 36 reading copies, and all 128 media remain preserved. Prepared dependencies reused; no fresh installation qualified or earlier astronomical recipe executed.

The snapshot at that commit counts 539 items, 152 Markdown files, **76 sources with 76 detected mirror paths**. Presence certifies neither perfect translation nor software-interface coverage. Earlier results and consultations stay dated; no current general external recheck is claimed. Illustrated FR/EN tutorial at 63 chapters; interface, scripts, full manuscript, graphic labels and further code review remain open. Version `0.17.0-alpha.3` preserved, without tag/release. Publication and merge through [PR #40](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/40) checked at commit `6add2a8`: GitHub and local copies matched. No automatic GitHub checks configured.

### BI-02 E plan — detection guides, rights and explained workshops

Plan dated 2 December 2026. Publish and check the remote commit before any assigned writing. Aim: translate 27 remaining method, data and rights pages, with eight additional FR/EN reading copies. Historical sources, criteria and results stay preserved. PR #38 merged at `f3f39cf`, with matching GitHub and local copies: BD-06 completed.

- [x] **BE-01 — Freeze scope.** Coordinator: preserve all 189 existing Python files, including 28 reading copies, and all 128 media. Publish a new dated snapshot without replacing earlier reports, describing `f3f39cf` before this batch: 496 items, 119 Markdown files, 76 sources and 43 detected mirrors, leaving 33 sources without mirrors. These path counts certify no translation. No pixels, USB source, catalogue or new analysis consulted.
- [x] **BE-02 — Engine and trace guides.** Agent A: complete mirrors beneath `docs/en/` for CONTRAT-MOBILES-SYNTHETIQUES, CONTROLES-SPATIAUX, LIMITES-DETECTEUR, MOBILES-LENTS, MOBILES-REALISTES, RECALAGE-MOBILES-SYNTHETIQUES, VOISINAGE-REDUIT, DIAGNOSTIC-MOBILES-LENTS, TRACE-DETECTEUR and TRACE-MOBILES-LENTS. Add only a language link to French sources. Preserve all commands, values, available/refused states and dated results; no threshold or engine changed.
- [x] **BE-03 — Trial and data guides.** Agent B: same rules for ABSENCES-MAXIMA, CONTROLE-POSITIF-REEL, DIAGNOSTIC-MANQUES, ESSAI-SEESTAR-ELARGI, INJECTIONS-SEESTAR, PASSAGE-AUX-IMAGES-SEESTAR, PILOTE-MOBILES-SEESTAR, PREPARER-SERIE-SEESTAR, REVUE-TRACES-CIBLEE and DONNEES. Preserve synthetic/real distinctions, unvalidated positive control, public/private rights and historical results. An absence or candidature does not become a stronger conclusion through translation.
- [x] **BE-04 — Rights and eight generators.** Agent C: translate LICENCES-TIERCES, SOURCES-SATELLITES, article-satellites/README and images/reels/LICENCE and images/satellites/LICENCE beneath `docs/en/`, then adjacent `.en.md` mirrors for examples/data/seestar-series34/README and examples/timing-campaign/review.blank. French sources: language links only; no licence or authorisation extended. Preserve official titles, people, quotations, identifiers and third-party provenance. Create eight FR/EN annotated copies beneath `docs/code-bilingue/examples/`: make_time_evidence_demo.py, make_series_demo.py, make_seestar_pilot_demo.py, make_moving_demo.py, make_slow_motion_demo.py, make_asymmetric_slow_demo.py, make_detector_trace_demo.py, make_peak_absence_demo.py. Explain modules/functions/choices/units/limits; instructions and strings identical after removing docstrings. Index at 36 pairs and both READMEs updated. Do not run or import copies; questions stay separate without historical correction.
- [x] **BE-05 — Review and guide.** Coordinator: navigation and FR/EN chapter 62 illustrated by an existing diagram, short steps, defined words, expected results and explained errors. Review meaning, scientific limits, rights and links; compare blocks, numbers and figures across 27 pairs. Check 36 code pairs through the existing AST/hash test, then run its exact block from a clean commit with prepared dependencies. No earlier astronomical exercise rerun for translation. Three agents may review another's work without editing it.
- [x] **BE-06 — Publish the checked report.** Version `0.17.0-alpha.3` unchanged for documentation and unexecuted copies. Update Markdown, reviewed PR, merge and check GitHub/local main commit. No tag/release, private data or new real figure. Six sources would remain without mirrors after this scope: SOURCES, DOSSIER-LANCEMENT, VALIDATION-PILOTE and three GitHub templates. Interfaces, scripts, complete manuscript and figure labels remain separate workstreams. No claim of complete bilingual coverage, tested school level or full compliance.

Agents keep distinct files, without commits, branch changes or publication. The coordinator retains review and integration. Stop at a checked stage around 75 % available, without work intended merely to consume quota.

### BI-02 E report — methods and rights translated, code preserved

Plans `a4fdb18` then `ea81cec` published and checked before assignments. The 27 mirrors cover 3107 source lines and preserve 58 literal blocks. Eight copies add 27 FR/EN docstrings; the index reaches 36 pairs. Review of three assignments, by the coordinator and through targeted cross-reviews. Comments clarify new roots versus subfolders, possible workset replacement, per-frame drift, centred rotation, analysis called by generators and reduced/native coordinates. RC-F5 questions stay separate without a correction.

Clean reproduction `f9a1af2`: **36 fidelity tests passed in 0.50 s** through the exact chapter 62 block. All 35 document pairs and 1697 local links/anchors are checked. All 27 French sources are exact after removing only the language link. All 189 earlier Python files, including 28 earlier copies, and all 128 media remain preserved. Prepared dependencies reused; no fresh installation qualified, astronomical recipe or reading copy executed. The historical synthetic figure and diagram are reused, without recalculating illustrated results.

The snapshot at that commit counts 532 items, 146 Markdown files, 76 sources and 70 detected mirrors; the remaining six sources are those in the plan. Counts certify no quality across all materials. FR/EN tutorial at 62 chapters, other translations and interfaces open. Version `0.17.0-alpha.3` preserved, without tag/release. Publication and merge through [PR #39](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/39) checked at commit `1b97f11`: GitHub and local copies matched. No automatic GitHub checks configured.

### BI-02 D plan — translated contracts and explained synthetic examples

Plan dated 2 December 2026. Publish this plan and check its remote commit before any translation or annotated copy. Aim: make data rules readable in both languages, then explain the related synthetic workshops without changing their executed code.

- [x] **BD-01 — Preserve sources.** Coordinator: freeze all 181 existing Python files, the twenty already indexed copies and figures; preserve earlier snapshots. Reviewed PR #37 merged at `ac1ee00`, with matching remote and local `main`: check L2-05. No new FITS reading, analysis, astronomical query or USB copy in this batch.
- [x] **BD-02 — Translate basic contracts.** Documentation agent A: complete mirrors beneath `docs/en/` for CONTRAT-INVENTAIRE, CONTRAT-SEANCES, CONTRAT-WORKSET, CONTRAT-WCS, CONTRAT-ASTROMETRIE, CONTRAT-RECALAGE, CONTRAT-GAIA-POSES; add only language links to their French sources. Preserve units, clauses, commands, exit codes and uncertainties. Historical texts stay dated, without announcing new capabilities.
- [x] **BD-03 — Translate time and provenance checks.** Documentation agent B: same rules for CONTRAT-HORODATAGES, CONTRAT-PREUVES-TEMPS, CAMPAGNE-TEMPORELLE, PROTOCOLE-QUALIFICATION-TEMPS, PROVENANCE-COPIES, BUDGET-CHARGEMENT, GALERIE-COHERENTE. Do not turn a declared timestamp into qualified UTC, an estimated budget into peak memory or integrity into scientific validity.
- [x] **BD-04 — Explain eight synthetic workshops.** Code agent: create reading copies only beneath `docs/code-bilingue/examples/` for make_demo.py, make_sessions_demo.py, make_workset_demo.py, make_wcs_demo.py, make_astrometry_demo.py, make_registration_demo.py, make_gaia_frames_demo.py and make_timing_demo.py. Review module and functions; useful FR/EN comments/docstrings about inputs, construction, units and limits. Executed instructions and strings identical to originals. Update annotation-index.json and both table READMEs. Do not import or execute copies. Any anomaly remains a separate question, without silent correction.
- [x] **BD-05 — Guide and check.** Coordinator: FR/EN tutorial chapter 61 with the existing explanatory diagram, simple glossary, steps, expected result and short check. Update navigation, report and affected Markdown. Check all 28 pairs through the existing AST/hash test, blocks and values in fourteen translations, their images and links/anchors. Review meaning and limits, then reproduce only documented checks from a clean commit using prepared dependencies. Earlier astronomical workshops are not rerun to translate their text.
- [x] **BD-06 — Publish a checked stage.** Reviewed PR, merge, compare GitHub/local main commit. No private data or reports published. Version `0.17.0-alpha.3` retained: documentation and unexecuted reading copies only, no tag/release. The age 10 goal means neither a child trial nor full WCAG compliance. Other translations, interface and figures remain open.

Three agents have distinct files and do not commit, change branches or publish. The coordinator handles integration and publication. Continue useful stages according to available quota, without artificial consumption.

### BI-02 D report — preserved contracts and workshops

Plan `50579e3` published and checked before work; review of three assignments and by the coordinator. Fourteen mirrors cover the planned contracts and checks, preserving fourteen literal blocks. Eight copies add sixteen FR/EN docstrings and comments about choices and limits; the index reaches 28 pairs. CD units, truth contents and transformation direction were clarified during documentation review. RC-F4 usage questions remain separate, without a hidden correction.

Reproduction from clean commit `3980a3d`: **28 fidelity tests passed in 0.40 s**, through the exact chapter 61 block. Checked 22 document pairs and 1249 local links/anchors; fourteen French sources reconstructed exactly after removing their language link. All 181 earlier Python files, including twenty earlier copies, and all 128 existing public media are preserved. Prepared dependencies reused; no fresh installation qualified. The fourteen blocks in earlier guides are compared without rerunning their astronomical workshops.

Illustrated FR/EN tutorial at 61 chapters. Other guides, templates, interface and graphic labels remain open. Internal review, without a child trial or independent scientific validation. Version `0.17.0-alpha.3` unchanged; no tag/release. Publication and merge through [PR #38](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/38) checked at commit `f3f39cf`: GitHub and local copies matched. No automatic GitHub checks configured.

### RC-F6 — align a historical documentation instruction

- [ ] Examine the earlier VALIDATION-PILOTE instruction requiring outputs outside the repository in a separate documentation batch. Some current commands enforce ignored `local/` within the project copy. Chapter 63 already explains following the chosen command's contract; translation changes no guard or destination. Preserve the distinction between historical rules and current scope when revising that section later.
  R37 review : [R37-H015 — Pending](docs/roadmap/TASK-REVIEW.en.md#r37-h015).

### RC-F5 — other workshop usage conditions to examine

- [ ] Define expected behaviour of `make_time_evidence_demo.py` on an existing root separately: only the `copies` subfolder must be new; `workset.json` may be replaced. The FR/EN comment describes this behaviour, without adding a guard or executing on existing files in batch E.
  R37 review : [R37-H016 — Pending](docs/roadmap/TASK-REVIEW.en.md#r37-h016).
- [ ] Examine star placement in `make_moving_demo.py`, whose loop has no explicit attempt limit. This reading establishes no failure of fixed seeds or historical exercises. Fix input and refusal conditions before any correction, with a prior plan; engines and earlier results remain frozen.
  R37 review : [R37-H017 — Pending](docs/roadmap/TASK-REVIEW.en.md#r37-h017).

### RC-F4 — synthetic-workshop preconditions to examine

- [ ] Review usage errors in three small generators separately: `make_workset_demo.py` reads `sys.argv[1]` without checking argument count; `make_astrometry_demo.py` creates its products before checking the copy root; `render` in `make_registration_demo.py` assumes even size for its Bayer pattern. Batch D review records these limits. Documented calls and default values remain intact; this reading establishes no failed historical exercise. Before any correction, define accepted inputs, expected refusals and tests, then publish a separate plan. Do not present these usage questions as a real-detection defect.
  R37 review : [R37-H018 — Pending](docs/roadmap/TASK-REVIEW.en.md#r37-h018).

### Plan RC-F3 / R29-L2 — review four calculations on public frames

Plan dated 2 December 2026. Publish and verify before new code or pixel reading.
Goal: observe noise, status and finiteness on the four previously selected streaks, without new detection, adjustment, registration or orbital calculation.

- [x] **L2-01 — Freeze public inputs.** Coordinator: preserve all 179 Python files present after PR #36. Public manifest SHA-256 `53e3f1666433b7d17a841509af03755d4531f6f00141a80e3f32ba5d88445629` and selection SHA-256 `a71f5da7dc810068dce00c20393f1a8d21f190acac7b2759dbb422e37a61fdff`, from exact Git bytes. Unchanged ordered choice: `S03-03`, `S03-08`, `S04-01`, `S04-04`, with the selection’s full native points. These four FITS files are already public under CC0 in the authorised sixteen-frame manifest; no other source is selected. Pixels are not yet read.
- [x] **L2-02 — Observe without changing measurement.** Engine agent: only new `examples/audit_published_line_measurements.py`. Before any pixel, verify both metadata files, four exact non-linked/non-junction paths, sizes and expected hashes. Ordinary native 2D FITS reading in readonly mode, `memmap=False`, dimensions 1920×1080. Check an estimated eight float64 planes, `132710400` bytes per frame, under 256 MiB; this is not measured peak memory. Process one frame at a time. Reuse only L1’s `line_fit` extraction factory after checking its SHA-256 `4b29aa77afca6772e28917e2d85b3a4cb7fc70d10acd9017939709171d8fe937`; do not call its synthetic diagnostic. Observe actual statistic/Powell calls without changing arguments or returns. Preserve status/message, noise, coordinate and signal finiteness, warnings/exceptions, historical JSON writing and before/after hashes. Explicitly declare public real observations, never label them synthetic. Infer no new scientific gate, identity, sky coordinates, UTC time or instrumental accuracy.
- [x] **L2-03 — Test with synthetic files.** Verification agent: only new `tests/test_published_line_measurement_audit.py`. Tests read no real-frame pixels. Check selection/hashes, readonly access and decoding identical to `fits.getdata` on synthetic FITS, comparison with an unobserved isolated measurement, refusal before pixels if provenance/format/budget fails, no source writing or existing/linked/outside-`local/` output. Fixture outputs remain clearly synthetic. No engine or earlier test modified.
- [x] **L2-04 — Explain the bounded check.** Teaching agent: new `docs/CONTROLE-MESURES-PUBLIEES.md` and `docs/en/CONTROLE-MESURES-PUBLIEES.md`. Simple steps, prerequisites, command, expected fields, errors, limits and figure description. Reuse only the existing CC0 figure `docs/images/satellites/S03-08-comparison.png`, labelled as a historical illustration; no new real view. Explain guided selection of four streaks, convergence confirms neither object nor identity, and S04-01 remains doubtful/unidentified. Publish method and already public identifiers; new real reports, counts and numerical details stay local.
- [x] **L2-05 — Check then publish.** Coordinator: synthetic tests before any real trial, check 3 GiB disk reserve and available memory, then read only the four public local copies. Verify hashes after calculation, retain every result or refusal. JSON/CSV outputs in a new folder beneath `local/`; global stops retained in the private log. No execution date, duration or personal path in the reproducible numerical report; variable budgets in separate private evidence. Reproduce from a clean commit, suitable tests including L1 and twenty copies, exact commands, historical sources/media watched. Add illustrated FR/EN chapter 60, reports and affected Markdown; reviewed PR, then GitHub/local verification.

The trial does not restart the large survey. It reads neither the other twelve frames’ pixels, private archives, USB, catalogue, TLE, geodetic grid, WCS nor orbital report. No external astronomical call, added object, threshold revision or replacement historical measurement.
The four sources total `16611840` bytes according to the manifest. Preparation: 8.51 GiB free on C and 4.19 GiB available memory, privately measured before implementation; recheck before calculation. These variable figures do not guarantee process peak memory.
Three agents work in distinct files without commit/branch/publication. The coordinator owns real-data reading, integration, chapter 60 and private reports.
Completion criterion: exact selection, faithful historical calculation, explicit statuses/limits, intact sources, reproduction and GitHub verified. Any adverse numerical status stays recorded; the three plausible associations do not become confirmed.
Version `0.17.0-alpha.3` retained for this experimental tool outside the `gar` surface; no tag/release. Remaining translations continue after this check. Quota checked at milestones; stop safely with 75 % available or less.

### RC-F3 / R29-L2 report — bounded check reproduced

Plans `9929b49` and `976543c` published before code; tool frozen at commit `af7c28f` before real-data reading. The 36 new tests use synthetic files only. Calculations on the fixed public copies have their journal and results retained privately; no additional real numerical value is published.

Reproduction from clean commit `a8f3569`: **80 targeted tests passed in 4.31 s**, three guide blocks and one chapter 60 block executed. Numerical JSON and CSV files from both outputs match the first trial; variable budgets remain separate. All 179 earlier Python files and the historical figure are exact. Selected-source hashes remain unchanged. Checked 931 local links and anchors and nine document pairs. Prepared dependencies reused; no fresh installation qualified.

Internal review of the three assignments and by the coordinator, without independent scientific validation. No USB, astronomical service, new search or historical-recipe change. The three associations remain plausible and S04-01 remains doubtful/unidentified. Version `0.17.0-alpha.3` retained, without tag/release. Publication and merge through [PR #37](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/37) checked at commit `ac1ee00`: GitHub and local copies matched. No automatic GitHub checks configured.

### Plan RC-F3 / R29-L1 — observe robustness of an isolated measurement

Plan dated 2 December 2026. Publish and verify before the new diagnostic or tests.
Goal: distinguish noise, finiteness and optimizer status on four entirely synthetic images. No real-data defect or method change is presumed.

- [x] **L1-01 — Freeze limits.** Coordinator: sources and hashes after PR #35. Preserve `examples/satellite_recipe/imaging.py` exactly, SHA-256 `81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9`, and all 157 existing sources. No complete-recipe import, FITS/TLE/catalogue/real-report reading, astronomical query, USB access or new match.
- [x] **L1-02 — Isolate and trace.** Engine agent: only new `examples/diagnose_line_measurement.py`. Extract only historical `line_fit` through AST, verify its hash before compilation and preserve its instructions exactly. Provide `fixed_cases()`, `source_fidelity()`, `diagnose_case(case)` and `diagnose(output)`, with `--output` CLI in a new folder under this Git copy’s `local/`. Observe statistic and optimizer calls without changing their arguments or results. Preserve noise, exceptions, warnings, native coordinates, optimizer status/message, output finiteness and historical JSON serializability. Strict JSON and CSV; describe non-finite values explicitly without turning them into valid values. GPL notice and useful FR/EN explanations.
- [x] **L1-03 — Check separately.** Verification agent: only new `tests/test_line_measurement_diagnostic.py`. Compare the nominal traced call with the isolated call without observation wrappers; check AST/hash, four cases, simulated nature of imposed status, strict outputs and refusal of existing/linked/outside-`local/` destinations. Do not mirror internal branches in tests. Preserve exceptions and negative results; no image or parameter adjustment after observing outputs.
- [x] **L1-04 — Explain with a drawing.** Teaching agent: new `docs/ROBUSTESSE-MESURE-LIGNE.md`, `docs/en/ROBUSTESSE-MESURE-LIGNE.md` and `docs/images/schema-mesure-ligne.svg`. Define noise, finite value, optimisation and status; show source → four synthetic miniatures → calculation observations. Distinguish actual numerical trials on synthetic arrays from a controlled optimizer response. Commands, expected results, errors, alternative text and description; SciPy UQAM-APA references below, without scientific-correctness or tested-reading claims.
- [x] **L1-05 — Reproduce and publish.** Coordinator: cross-review, suitable tests, commands run from a clean commit, hashes of sources and twenty existing copies checked. Add illustrated FR/EN chapter 59, report, links, CHANGELOG and code-review tracking. Publish by PR, then verify GitHub/local. Other translations remain open. Version `0.17.0-alpha.3` retained: experimental standalone diagnostic tool, no new `gar` command, application fix or release.

Cases fixed before code, each a 128×128 array, zero-origin native coordinates. The nominal image is normal noise with zero mean and unit standard deviation, seed `2026120201`, plus a Gaussian line of amplitude 8 and width 1.1 pixels, centred on y = 48 + 0.1x. Initial points `[0,48]` and `[127,60.7]`.
Fixed formula: `rng=np.random.default_rng(2026120201)`, `yy,xx=np.indices((128,128))`, then `rng.normal(0,1,(128,128))+8*np.exp(-0.5*((yy-(48+0.1*xx))/1.1)**2)`. Width 1.1 is the Gaussian standard deviation. The controlled case uses status `-99` and message `controlled synthetic optimizer response; no Powell run`.
1. `nominal`: this array, actual historical statistic and Powell, simply observed.
2. `constant_zero`: a zero array, same points, without imposing an error or return; preserve actual behaviour and warnings.
3. `single_nan`: nominal copy with pixel `[64,64]` replaced by NaN; preserve behaviour without forcing its category.
4. `controlled_unsuccessful`: exact nominal array; replace only the optimizer in the isolated namespace with a controlled return containing finite `x=x0`, `success=False` and explicit status/message. This case does not demonstrate an actual Powell failure.

No astronomical truth, identity or instrumental accuracy is measured. Synthetic images lie outside the frozen sixteen-FITS manifest; their behaviour does not prove a defect in those observations.
Completion criterion: all four cases retained without selection, function fidelity established, effects/limits explained, clean reproduction and verified publication. No noise or convergence fix added to recipes.
References consulted: official SciPy **1.18.0** documentation, `OptimizeResult` and `minimize(method='Powell')` pages; declared local environment **1.18.1**, NumPy **2.4.1**, Astropy **7.2.0**. Distinguish manual version from executed version. Versioned 1.18.1 links were inaccessible during this consultation.
Three agents in distinct files, without commit/branch/publication; coordinator owns integration. Local copy only; disk budget measured and a 3 GiB reserve maintained. Stop at a safe point with 75 % available or less.

### RC-F3 / R29-L1 report — preserved synthetic diagnostic

Plans `3d3acb3` and `54ef20c` published and verified before implementation; four fixed images, hashes cross-checked by the coordinator. Only `line_fit` is extracted through AST after checking the whole source.
In this environment, the nominal case is finite with successful Powell. Zero and `NaN` cases have finite endpoints but ten non-finite measurement fields; historical strict writing refuses them. The complete record counts eleven, including optimizer `fun`.
The controlled `success=False` return, status `-99`, stays finite and serializable without any Powell call. This shows a simulated state; that case demonstrates no actual serializable Powell failure.
From clean commit **`f09865b`**, **44 tests pass in 1.67 s**: 24 new tests and twenty copy checks. The guide’s three PowerShell blocks and chapter 59’s block run; JSON and CSV in two outputs are identical to the first execution.
All 177 earlier Python files stay exact: 157 sources and twenty copies. Eight document pairs preserve blocks, numbers, identifiers and figures; 909 local links/anchors pass. Diagram inspected, alternative text and description present. Prepared dependencies are reused; no fresh installation qualified.
All four cases lie outside the sixteen-FITS manifest; no real photo, clock, identity or measurement assessed. Historical sources, parameters and recipes remain unchanged. The diagnostic applies no fix. Application version `0.17.0-alpha.3` retained; experimental standalone tool, no tag/release.
The three assignments and reviews are internal. FR/EN guide, chapter 59, SciPy UQAM-APA references and tracking published by PR after review. Real-data qualification or a future fix needs a separate plan.

### Plan BI-02, batch C — beginner pathway, satellites and eight code readings

Plan dated 2 December 2026. Publish and verify this commit before new translations or annotations.
Goal: help readers rebuild the application and read the published recipe in both languages. This batch continues the bilingual mandate and code review, without new scientific calculations.

- [x] **BIC-01 — Freeze.** Coordinator: sources at the published plan commit, private hashes of the guides and 157 existing Python sources. Historical inventories remain intact. Batch B is merged through PRs #32–34 and its six mirrors are complete.
- [x] **BIC-02A — Translate the beginner pathway.** Teaching agent: only `docs/en/DEMARRER-DE-ZERO.md`, a full translation of `docs/DEMARRER-DE-ZERO.md`. Keep every action, command, output, troubleshooting step, figure, alternative text, version and limitation. Define new terms and preserve expected answers; no extra step executed. Previously checked references retain their dates. Supply explicit private progress, without claiming comprehension tested from age 10.
- [x] **BIC-02B — Translate satellite reproduction.** Verification agent: only `docs/en/REPRODUIRE-SATELLITES.md`. Keep every step and figure, table, reference, licence and command. Preserve the three plausible associations and unidentified S04-01, unqualified clock, geodetic source and absence of a confirmed discovery. No download, FITS or orbital calculation rerun.
- [x] **BIC-02C — Review and annotate eight examples.** Code agent: reading copies only under `docs/code-bilingue/examples/`, with the same relative paths as `examples/`. Files: `satellite_recipe/__init__.py`, `satellite_recipe/imaging.py`, `satellite_recipe/report.py`, `check_gallery_integrity.py`, `check_archive_provenance.py`, `check_archive_load_budget.py`, `check_short_passage_coverage.py`, `seestar_survey.py`. Explain in FR/EN the role, inputs/outputs, units, refusals, privacy and limits where useful. Keep every instruction and GPL notice. Do not import or execute copies; report any issue separately without fixing it. No changes to originals, thresholds, parameters or earlier results.
- [x] **BIC-03 — Check and link.** Coordinator: compare structure/commands/numbers/links/anchors and figure references; targeted internal review. Update the copy index with hashes and AST equality excluding docstrings. Run only the suitable synthetic/static pair check, without an astronomical exercise. Add reciprocal links when both guides are complete; synchronize available English links.
- [x] **BIC-04 — Explain and publish completed groups.** Update README, FR/EN ROADMAP, FR/EN CHANGELOG, BILINGUISME, review guide and FR/EN tutorial with illustrated chapter 58. Reuse the explanatory language diagram with a description; no fabricated screenshot. Reproduce from a clean commit, PR after review, GitHub/local check at each merge. Other guides and graphic labels remain open. Application `0.17.0-alpha.3` unchanged; no tag/release.

Three agents work in distinct files in a dedicated Git copy; no commit, branch change or upload by agents. The coordinator owns indexes, reports and publication.
Limits: public text and local evidence only; no USB access, additional copy, newly published real image or astronomical query.
Completion criterion: two faithful complete mirrors and eight linked reading copies, exact originals, identical commands, described figures, recorded checks and limits. No standards, scientific or child-comprehension certification.
Quota checked at completed steps; stop at the first safe point with 75 % available or less, without artificial consumption.

### BI-02 C report — two guides and eight further readings

Prior plan `2c51c9a`, published and verified before annotations. The beginner guide and satellite reproduction are complete in English, with 34 and 14 exact blocks and 51 and nine image references preserved.
Eight further copies contain 24 FR/EN docstrings; all twenty pairs are indexed. Review also clarifies when the report writes a refusal receipt; a missing hypothesis raises an error directly.
Caller review preserves the scope of sixteen authorised FITS files. The reduced-plane noise check differs from the native-residual check; measurement does not preserve convergence status. RC-F3 awaits separate diagnosis, with no established real-data defect.
Both languages clarify historical versions/tests, the slow-profile prerequisite, quadrants, project resumption, the ignored folder and epoch filtering before or after observation. Recent modules link to the archive pathway.
From clean commit `090d04b`: **20 fidelity tests passed in 0.31 s**, through the exact chapter 58 block. Prepared dependencies reused in a separate environment; no old astronomical exercise rerun or fresh-installation trial claimed.
The nine checked document pairs preserve headings, commands, identifiers, values and figure references. All 1 211 local links/anchors pass; 157 Python sources, engines, parameters, data and versions remain intact.
The added inventory describes only commit `6f820d5`, before this batch. The three agents and reviews remain internal; no standards, scientific or child-comprehension certification. Version `0.17.0-alpha.3` retained, without tag/release; publication by PR after review.

### RC-F3 — line-measurement robustness questions

- [x] **RC-F3 — Prepare a separate diagnostic.** Review of `examples/satellite_recipe/imaging.py` identifies division by noise without a local zero/non-finite guard and use of `fit.x` without reading `fit.success`. First check caller guarantees and preconditions, then plan isolated synthetic cases if needed. No error on real images or influence on the three associations is established. Do not change recipes, results or thresholds during batch C; any correction would need a separate plan, tests and versioning.

### Plan BI-02, batch B — translate the main pathways and rules

Plan dated 2 December 2026. Publish and verify before the new mirrors.
Goal: make complete documents accessible in English, preserving all their commands, dated evidence and limits.
Translation does not rerun old analyses or declare the entire application or its figures already bilingual.

- [x] **BIB-01 — Freeze the sources.** Coordinator: French source and hashes at the published plan's commit, six explicit pairs. No changes to Python sources, parameters, results or data. Application `0.17.0-alpha.3` retained; no FITS/USB, catalogue or astronomical query.
- [x] **BIB-02A — Translate ROADMAP in full.** Plan agent, branch `codex/bilingue-roadmap`, local folder `bilingue-roadmap-worktree`: `ROADMAP.en.md` only, from the frozen source. Every section, task, dated state, number, identifier and caveat, without summary or deletion. French links labelled when a mirror is unavailable. Progress by complete sections; unfinished parts remain clearly marked on their branch.
- [x] **BIB-02B — Translate the tutorial in full.** Pathway agent, branch `codex/bilingue-tutoriel`, folder `bilingue-tutoriel-worktree`: `docs/en/TUTORIEL.md` only. Every chapter and subsection, strictly identical commands, alternative text and descriptions in English. Keep original media and historical English companions, without presenting them as a new test of old exercises. Preserve historical versions and criteria; explain their dated scope.
- [x] **BIB-02C — Translate four rules and journal pages.** Rules agent, branch `codex/bilingue-parcours`, folder `bilingue-parcours-worktree`: `AGENTS.en.md`, `CHANGELOG.en.md`, `JOURNAL-CANDIDATS.en.md`, `docs/en/REDACTION-ACCESSIBLE.md`. Complete text, faithful rights/assignments and bibliographies. The AGENTS mirror is informational; AGENTS.md and the maintainer's instructions remain the operational rules, without new authorization. Writing references retain their consultation dates and 2027–2028 distinctions.
- [x] **BIB-03 — Preserve exact elements.** Each translator preserves code blocks, filenames, commands, keys, statuses, units, numbers and proper names. Glossary vocabulary, simple sentences, nearby definitions, same results and uncertainties. Do not translate command strings or official bibliographic titles. No old exercise or download executed. No commit, branch change or publication by agents.
- [x] **BIB-04 — Verify and link complete groups.** Coordinator: checks of sections, tasks, numbers/code, links/anchors, images and licences; internal cross-review. Add reciprocal language links only with the complete mirror, adjust links in English pages and BILINGUISME tracking. Tutorial chapter 57 in FR, then EN mirror, with the existing language-choice diagram and descriptions. Long-document translators' frozen sources remain available despite intermediate publications.
- [x] **BIB-05 — Publish verified progress.** Commits/push of concrete steps and separate PRs for completed groups, GitHub/remote/local verification. Long mirrors may be saved by section, but are not claimed complete or merged as such before full checking. Static reproduction from a clean commit; existing dated inventories intact. Separate new scope inventory if useful, without equivalence certification. No tag/release.

Isolated assignment: the three agents do not change French sources or one another's work. The coordinator manages branches, integration and report additions.
Completion criterion: six faithful complete mirrors, navigation/language and scope verified; original commands/images intact, no claim of child testing or full compliance.
Quota is checked at resume points; stop at the first safe point with 75 % available or less. An unfinished document keeps its progress clearly marked; no false completeness.

### BI-02 B report, group A — complete roadmap

The English mirror contains every section of frozen source `f6053ce`, followed by additions published in PRs #32 and #33. The states of all 182 tasks agree.
Targeted internal review preserves authorisations, historical freezes, negative results, SemVer and dated pauses. Storage units in English prose use GB, with values unchanged.
Static reproduction from `c4f540c`: headings, identifiers and numbers present; 474 local links/anchors checked, 157 Python sources intact. The tutorial retains its 55 blocks and 94 figure references.
The six batch B mirrors are complete. Other guides, graphic labels and interfaces remain to be addressed; the earlier inventory keeps its commit and counts.
PRs #32 and #33 are merged, with GitHub and local copies agreeing. Group A publication completes the batch after remote/local checks. No exercise, FITS, USB or astronomical service used; application unchanged, no tag/release.

### BI-02 B report, group B — complete tutorial

All 57 chapters have their complete English mirror. Chapters 1–56 come from frozen source `f6053ce`; chapter 57 and links are synchronized after PR #32.
Static reproduction from clean commit `8c85c66`: 55 exact blocks, the same heading levels, identifiers and numbers; 446 local links/anchors checked and 94 figure references preserved in the same order. All 157 Python sources remain intact.
Targeted internal review preserves restrictions, unqualified times, engine limitations and negative results. Three learning points are clarified: a total of sixteen frames across both series, declared error code and the decimal comma in a historical formula.
Older analyses are not rerun. The separate beginner pathway and several guides still need translation; some figure labels remain French with English descriptions.
English entry pages now lead to translated chapters. Version `0.17.0-alpha.3` retained; no FITS, USB or astronomical service opened. No reading level, compliance or scientific validity certified.

### BI-02 B report, group C — four complete mirrors

Prior plan `f6053ce`. All four rules/journal pages are fully translated: AGENTS, CHANGELOG, JOURNAL-CANDIDATS and REDACTION-ACCESSIBLE.
Mandates/rights, identifiers, numbers, scientific statuses, consultation dates and the distinction between 2027–2028 programmes remain preserved.
The AGENTS mirror is informative; its long sentences are simplified without changing conditions.
Cross-review clarifies two separate synthetic positive-control cases: a reference at 250 arcseconds/h and a missing-reference case. No historical result changed.
The three matches remain plausible/unconfirmed; S04-01 remains unidentified with no plausible association.

Static checks: sections and inline code present, equivalent numbers, UTF-8/LF, valid local links, original references/figures preserved.
The 21 blocks of the six entry pages remain identical between languages. All 157 original Python sources are intact. No scientific exercise rerun, FITS opened, USB access or astronomical query.
Reciprocal language links added, English reading links updated, BILINGUISME tracking and illustrated tutorial chapter 57 included.
Standards references remain those of the dated source; no new certification, standards audit or child comprehension test claimed.
The complete roadmap and tutorial continue on their branches, with checkpoints marked partial; this group does not claim to complete all of BI-02.
Static reproduction from clean commit `66fdef2`: four pairs checked, same blocks and values, links present and 157 Python sources preserved. Publication by PR after internal review. Application `0.17.0-alpha.3` retained, no tag/release.

### Plan RC-F2 / R29-O1 — trace samples, without correcting orbits

Plan dated 2 December 2026. Publish and verify before new diagnostic files or tests.
Goal: check on invented arrays whether samples excluded from ranking still influence the derivative or time boundaries. This is not a new orbital model or correction of the three matches.

- [x] **O1-01 — Freeze.** Coordinator: original satellite-recipe sources and application sources at `ec4dfa7`, hashes preserved. No reading FITS, TLE, catalogue, real-data report, USB, astronomical query or SGP4 propagation. Only NumPy 2.4 technical interp/gradient documentation consulted, without transmitting observation data.
- [x] **O1-02 — Trace the isolated historical calculation.** Engine agent: new `examples/diagnose_orbit_samples.py`. Reproduce only the `compatible_intervals` function in a separate diagnostic space, with AST equality to the original code except its docstring; do not import the orbital recipe or launch its phases. Reproduce ranking comparisons, np.gradient and interpolation only on the arrays below. Separate declared error, finiteness, visibility and segment membership. Indicate samples/weights influencing direction and crossings, documented preconditions, observed historical outputs and non-finite values. No “corrected” version chosen or applied.
- [x] **O1-03 — Fixtures fixed before results.** Nine relative times `[-4,-3,-2,-1,0,1,2,3,4]`s; synthetic segment from (0,0) to (1,0) local degree; x fractions `[-.25,.05,.2,.35,.5,.65,.8,.95,1.25]`, y `[-.004,-.003,-.002,-.001,0,.001,.002,.003,.004]` degree, declared altitude 10°, duration 10 s, declared codes 0. Eleven cases: baseline; code 1 at point 0 before/after x0=-1; code 1 at point 3 before/after y3=-.1; code 1 at point 2 before/after(x2,y2)=(.21,-.2); altitude0=-5; y3=NaN; x2=NaN; x2=x3. These data are invented, not physical SGP4 outputs. Preserve cases without influence and unknown outputs; no tuning to produce an effect.
- [x] **O1-04 — Verify without astronomy.** Verification agent: `tests/test_orbit_sample_diagnostic.py`. Independent mathematical answers for simple cases, AST fidelity, separate bounds and masks, contributions/weights, perturbations that change or preserve results, NaN/duplicates and safe JSON output. Sentinels without FITS/catalogue/propagator/network; new private files and original inputs intact. Points outside the segment may be needed to bracket entry into it: do not confuse them with a propagation error.
- [x] **O1-05 — Teach the scope.** Teaching agent: `docs/ECHANTILLONS-ORBITAUX.md`, English mirror and `docs/images/schema-echantillons-orbitaux.svg`. Explain sample, selection, interpolation and derivative neighbourhood for ages 10 and up; same commands, invented results, limits, errors and descriptions in both languages. Primary NumPy sources cited in UQAM-APA style with consultation date, without excessive quotation. A sample excluded from ranking is not automatically unusable for every calculation.
- [x] **O1-06 — Reproduce and publish.** Coordinator: invented diagnostics only, suitable tests, unchanged originals, clean reproduction and cross-review; tutorial chapter 56, CHANGELOG/MD/ROADMAP. Publish steps, PR, then GitHub/remote/local check. Application `0.17.0-alpha.3` retained, separate experimental recipe without changing the gar interface. No real-data reinterpretation, replacement method, confirmed identity or clock; no tag/release. Check quota at the safe point.

Completion criterion: role of samples and possible influences reproduced and explained in the eleven cases, with explicit limits; all historical material remains intact. Real-world impact remains unknown without a later authorized assignment and its plan.

### RC-F2 / R29-O1 report — numerical influence on invented arrays

Prior plan `4c464b0`, clean reproduction `112cea4`. Eleven cases fixed before calculation.
The isolated interval function preserves the original AST except the docstring. Hashes of orbit.py and pipeline.py are recorded without importing their recipes.
Error/finiteness/horizon/segment masks, ranking and derivative/interpolation supports remain separate. No corrected mask or replacement calculation chosen.

**51 tests passed from the clean copy in 0,65 s**, including 39 new mathematical tests and 12 checks of commented copies.
Independent rational and geometric expectations agree: baseline entry −19/6 s, exit 19/6 s; perturbed point 0 → entry −64/21 s; perturbed neighbour 3 → direction approximately 18,606664°; perturbed point 2 outside the supports → no observed effect.
NaN/duplicates retain false preconditions despite finite numerical intervals. A non-finite neighbour can make direction non-finite; JSON writes null with affected locations.
A point outside the segment can legitimately bracket a crossing: exclusion from ranking and general unusability remain distinct.

The three identical FR/EN PowerShell blocks are executed from the clean copy with a new interpreter and prepared local dependencies.
Both JSON/CSV outputs are byte-for-byte identical to the first run, code 0 and 11 cases.
Twelve link targets present; synthetic diagram rendered/inspected, units and figures reviewed. Primary NumPy 2.4 references in UQAM-APA style, without long quotations.
The 155 original sources remain preserved. Additional Python guards report zero attempted orbital/Astropy/SGP4 imports, FITS/TLE/real-data report reads or connections. No historical source changed.

Three assignments and internal cross-reviews; English ambiguity “endpoint” corrected to “sample”.
FR/EN guides, tutorial chapter 56, navigation and CHANGELOG updated. Application `0.17.0-alpha.3` retained.
This diagnostic describes a synthetic calculation, not an established error in observations. **The impact on the three real-data matches remains unknown.** No validated identity, clock or real-world sensitivity, no propagation or large survey.
Integration through PR nº 31; GitHub, remote reference and local copies agree at `cd583de`. Any real-data audit requires a separate assignment and plan; no automatic tag or release.

### Plan RC-BI-02, batch 2 — explain eight recipes without changing their sources

Plan dated 2 December 2026. Publish and verify before annotated copies.
Goal: help readers understand preparation, pilot and satellite reproduction while preserving historical recipe hashes.

- [x] **RC2-01 — Preserve originals.** Coordinator: eight sources at commit `db874af`, before/after hashes, reading copies under `docs/code-bilingue/examples/`. Files in `examples/` and `src/gar/` are not changed. No analysis, real data, FITS, USB or astronomical query.
- [x] **RC2-02 — Review and annotate with three agents.** Engine agent: `run_seestar_pilot.py`, `make_archive_demo.py`. Pipeline agent: `prepare_archive_pilot.py`, `prepare_seestar_series.py`, `copy_survey_worksets.py`. Gallery agent: `reproduce_series34.py`, `satellite_recipe/orbit.py`, `satellite_recipe/pipeline.py`. All paths identify copies under `docs/code-bilingue/examples/`; their originals remain in `examples/`. Add reading notices, docstrings and useful FR/EN comments: role, units, steps, refusals, provenance and limits. No instruction, constant, import, displayed string or parameter changed. No execution/import of copies, commit, branch change or publication by agents.
- [x] **RC2-03 — Check the copies.** Coordinator: extend `docs/code-bilingue/annotation-index.json` with the eight mappings, sources/hashes and read-only status. Existing test `tests/test_bilingual_annotations.py` automatically checks each pair: exact origins, LF files, GPL notices and equal AST except docstrings. Compare all executed sources with the batch's starting state; keep unknowns and possible defects as separate tasks, without implicit correction.
- [x] **RC2-04 — Teach the pathway.** Update copies' FR/EN README files, FR/EN review guide, tutorial chapter 55 and BILINGUISME tracking. Bilingual synthetic diagram `schema-recettes-commentees.svg`, with descriptions. Explain why a copy is read but not run, how to find the original and compare a function. No invented screenshot or child comprehension claimed.
- [x] **RC2-05 — Publish evidence.** Suitable checks of annotations and relevant recipes, without rerunning old real-data trials. Reproduce checks from a clean commit, cross-review comments, links/licences/privacy. CHANGELOG and ROADMAP updated, application `0.17.0-alpha.3` retained. Publish steps, PR, merge and remote/local check; no tag or release. Other examples/tests remain a future batch, without claiming the entire review completed. Check quota at the safe point.

Separate point found during review: **RC-F2 — Diagnose samples in orbital intervals.** In the preserved satellite recipe, ranked deviations use `valid`, while the derivative and time interpolation use the whole series. Prepare a separate synthetic diagnostic of invalid/out-of-domain samples and their neighbours, without changing the historical calculation or reinterpreting the three matches. No real-world impact established. Publish its plan and criteria before any experiment; do not confuse a numerical calculation mask with geometric segment selection.

Completion criterion: eight recipes reviewed with faithful bilingual explanations, twelve source/copy pairs checked in total and all executed sources exact. AST evidence qualifies neither scientific methods nor public comprehension.

### RC-BI-02 report, batch 2 — eight recipes explained

Prior plan `6fc3f74`, reproduction from clean commit `3572036`.
The eight reading copies contain 47 FR/EN docstrings, compared with 16 in their originals. Comment count does not prove comprehension.
The 155 original application, recipe and test sources remain exact relative to the starting commit; the main copy also retains its initial hashes.
A line-ending difference in an old test between Git copies was isolated, without changing that test: comparisons use each copy's correct state.

The index keeps the initial four engines and adds eight recipes, with their own source commit.
**Twelve pair checks pass from the clean copy in 0,32 s**: hashes, LF, GPL and Python instructions after removing docstrings.
The guide's exact new command is executed with a fresh interpreter and prepared local dependencies: 12 tests pass in 0,12 s.
The guides' four FR/EN blocks remain identical; 72 link targets present, synthetic diagram rendered and inspected. No annotated copy is imported or executed.
The scientific suite already passed on the same original sources is not rerun for these documentation annotations.

Three assignments and internal cross-reviews: provenance/synthetic status, units/time/orbits and teaching pathway.
An overly strong sentence about the scientific validity of references is corrected to describe structural and hash checks.
An ambiguity about “this copy's code” becomes explicitly the original recipe's path.
Point RC-F2 is recorded separately: orbital derivative and interpolation use a broader series than ranking. No effect on real-data results is established and no calculation is changed.

Reading guide and README FR/EN, BILINGUISME, tutorial chapter 55 and CHANGELOG updated.
Other examples/tests remain open; no exhaustive review or certified child comprehension.
Application `0.17.0-alpha.3` retained, without new real data, FITS/USB access, astronomical query or old trial rerun.
Integration through PR nº 30; GitHub, remote reference and local copies agree at `ec4dfa7`. No automatic tag or release.

### Plan BI-02, batch A — translate the six entry pages

Plan dated 2 December 2026. Publish and verify this plan before writing English mirrors.
Goal: provide complete home, installation, contribution, governance, versioning and licence pages in English.
This batch does not yet translate all of ROADMAP, CHANGELOG, the scientific journal or AGENTS instructions.

- [x] **BIA-01 — Freeze scope.** French sources at commit `433505a`; local hashes and list of six pairs. Preserve dated historical states. Project instructions remain in AGENTS.md; their future translation creates no new authority.
- [x] **BIA-02 — Translate with three agents.** Welcome agent: `README.en.md`; installation agent: `INSTALL.en.md`; rules agent: `CONTRIBUTING.en.md`, `GOVERNANCE.en.md`, `VERSIONING.en.md`, `LICENSE-NOTICE.en.md`. Read complete sources, writing guide and glossary. Preserve commands, names, identifiers, numbers, caveats, licences and official titles. Do not translate command strings. Links to existing mirrors, French labelled otherwise. No commit, branch change or publication by agents.
- [x] **BIA-03 — Link and explain.** Coordinator: add the six reciprocal language links to sources, create `docs/LIRE-EN-DEUX-LANGUES.md` and English mirror, synthetic bilingual diagram and tutorial chapter 52. Define mirror, link and copy; show language choice without renaming files or touching data. Describe expected result and a link still in French.
- [x] **BIA-04 — Verify.** Compare command blocks and identifiers in the six pairs, review all their sections, local links and images. Keep official notices and third-party rights exact; no new normative research, compliance promise or child validation. No Python change, scientific test, astronomical query, FITS or USB. Already executed tests do not become translation validation. Reproduce checks from a clean copy.
- [x] **BIA-05 — Publish the report.** Update BILINGUISME FR/EN, CHANGELOG and ROADMAP with limits and the list of mirrors. Keep the existing dated inventory unchanged. Application version `0.17.0-alpha.2` retained for this documentation batch. Review, PR, merge and GitHub/remote/local comparison; no tag or release. Check quota at the end and continue only above the agreed stopping point.

**Clarification before editorial correction.** INSTALL and GOVERNANCE still present `0.16.0-alpha.1` as the current version. The coordinator will correct only these current notices to `0.17.0-alpha.2` / `0.17.0a2`, and clarify preservation of old recipe code in INSTALL. Historical states remain dated and unchanged. Mirrors will apply the same corrections. No application instruction or dependency changed.

CONTRIBUTING's current sentence also clarifies that mirrors are added in batches; it no longer presents documentation as French only. Translation review distinguishes a selected series from an entire session.

Completion criterion: six complete linked mirrors, commands preserved, text and rights reviewed, diagram described without an image and checks reproduced. Help still in French in the application remains explicitly noted.

### BI-02 report, batch A

Prior plans `c7facde` and `c7a1f0f` published before writing/corrections. Six complete mirrors: README, INSTALL, CONTRIBUTING, GOVERNANCE, VERSIONING and LICENSE-NOTICE.
Six reciprocal links added. FR/EN navigation guide, inspected synthetic bilingual diagram and tutorial chapter 52.
Current-version notices corrected; 28 November finding rephrased in the past tense to preserve its historical scope.
Contribution instructions indicate translation by batches. Reviews correct three series/session confusions, the unit for reduced cells and wording about tests on synthetic data.

Reproduction from clean copy `999225e`: 21 identical code blocks between pairs (8 welcome, 12 installation, 1 GPL notice), local links and anchors checked without defects, application/test/example/version sources unchanged.
Paragraphs, results and caveats reviewed by the translator, then in internal cross-review; no external English-language review or child comprehension evaluated.
Old analysis commands are not rerun for this translation. The home page's five images are shared with English descriptions, without new real-data media.
Official references and COPYING remain intact; dated inventories are not rewritten.
Application version `0.17.0-alpha.2` retained. Other MD files, interfaces and scientific materials remain in BI-02 through BI-05.
Integration through PR nº 27; GitHub, remote reference and local copies agree at `14df3d6`. No automatic tag or release.

### Plan RC-F1 / RC-BI-02, batch 1 — correct, then explain the code

Plan dated 2 December 2026, after inventory integration through PR nº 25.
Publish and verify before new tests, corrections and comments.
Goal: handle the malformed register separately, then add useful FR/EN explanations to existing modules.
Historical calculations, profiles, thresholds, models, recipes and results remain preserved.

- [x] **RC1-01 — Preserve.** Copy the 35 `src/gar/` sources and their hashes into an ignored local folder. Preserve earlier evidence. No real FITS, USB or catalogue access. Old resume signatures will not be rewritten.
- [x] **RC1-02 — Correct RC-F1.** Coordinator: `archive_privacy.py`, `tests/test_archive_privacy.py` and targeted CLI tests. Validate JSON object, root list and non-empty strings before use; accept UTF-8 with or without BOM. Reject invalid values cleanly. Preserve authorized-destination rules and existing relative resolution, without automatic changes to the private register.
- [x] **RC1-03 — Comment with three agents.** Engine agent: `registration.py`, `astrometry.py`, `gaia_frames.py`, `moving.py`, `slow_moving.py`, `nearby_moving.py`. Pipeline agent: `inventory.py`, `workset.py`, `contracts.py`, `sessions.py`, `timing.py`, `wcs_audit.py`, `time_evidence.py`. Gallery agent: the nine existing `*_reports.py`/`reports.py` files and `archive_gallery.py`. Each changes only comments/docstrings in assigned files; no instruction, displayed string, constant, branch, version, commit or publication. The coordinator handles `cli.py`, `__init__.py`, `__main__.py` and provenance, budget and gallery-declaration helpers. The five recent modules already explained in FR/EN need no mechanical additions.
- [x] **RC1-04 — Prove preservation.** Compare before/after ASTs, removing only docstrings, for every commented file. RC-F1 and versions are separate intentional changes; keep their evidence separate. Report units, values and strings remain identical. Review explanation quality: role, steps, assumptions, errors and limits; do not comment on every line by repetition.
- [x] **RC1-05 — Verify and teach.** Failing synthetic tests before RC-F1, then suitable checks and full suite after files stabilize. No source editing during resume tests. Guide `docs/REVUE-CODE-BILINGUE.md` and English mirror, synthetic diagram, tutorial and relevant Markdown. Reproduction from a clean commit; no child comprehension test or full compliance claimed.
- [x] **RC1-06 — Version and publish.** New prerelease of the existing target: `0.17.0-alpha.2`, equivalent `0.17.0a2`, in the three canonical values. Compatible correction and bilingual explanations, without a new engine or threshold change. New hashes and version reject old resumes: preserve their code and results, or create a new output. Review, PR, merge and remote/local verification. No automatic tag or release.

**Detailed gallery assignments.** `reports.py`, `session_reports.py`, `timing_reports.py`, `wcs_reports.py`, `time_evidence_reports.py`, `registration_reports.py`, `gaia_frames_reports.py`, `astrometry_reports.py`, `moving_reports.py`, `archive_gallery.py`.
**Coordinator's helpers.** `archive_provenance.py`, `archive_load_budget.py`, `archive_gallery_integrity.py`; `archive_privacy.py` contains only RC-F1 and its useful explanations.
**Completion criterion.** Configuration errors handled, explanations revised in assigned files, ASTs preserved for comments only, suitable tests passed, consistent sources and versions. Work on examples/tests and translation of all MD files remain separate. Check quota between steps and stop at the first safe point with 75 % remaining or less.

**Addendum after verification, published before adaptation.** The full suite preserves its initial failure: 810 tests pass, 60 fail and 205 setups fail. Historical recipes check the bytes of `registration.py`, `moving.py`, `moving_reports.py` and `slow_moving.py`, not only their instructions. Their hashes will not be replaced to make tests pass. Keep commented versions in `docs/code-bilingue/`, with an FR/EN reading guide and matching hashes; restore exactly the four executed sources from backup. Explained copies are not imported by the application. Check copies' ASTs and originals' bytes, then rerun the suite. The coordinator preserves the first attempt's evidence and old results. This exception documents frozen engines; it does not claim every executed file has bilingual comments.

The coordinator will add `tests/test_bilingual_annotations.py` before delivery: check hashes and instruction equality of the four copies, without importing them. Reading-only Python sources also follow repository LF line endings. This check prevents a teaching copy from drifting from frozen engines.

### RC-F1 / RC-BI-02 report, batch 1

Prior plans published `38a0990`, `0edea2c` and `3ccd853`; code reproduced from `67ad1d1`.
Register fix separated in `f89b289`: sixteen targeted tests fail before correction; 36 register and CLI tests pass afterward.
The review of 35 modules retains 24 comment-only changes, one register fix, one version change with comments and nine unchanged sources.
Executed sources' docstrings increase from 111 to 188 and their comments from 280 to 429; these counts do not prove teaching quality.
The four reading copies contain 27 docstrings and 44 comments, without replacing their frozen originals.
Python instructions remain equal except declared intentional changes. The four historical sources remain byte-for-byte identical.
The [detailed evidence](docs/i18n/review-code-lot1.json) keeps hashes and scope; it does not demonstrate complete observable equivalence of docstrings.

After restoring frozen engines: 1 075 tests pass in the working folder.
From clean copy `67ad1d1`, **1 079 tests pass in 349,85 s**, including four new checks of annotated copies.
The four warnings concern truncated synthetic FITS in refusal tests.
Offline package `0.17.0a2` contains the 35 expected sources, identical to those checked; reading copies stay outside the executed package.
The guides' three identical FR/EN PowerShell blocks are executed with the installed package in a new exercise: expected version, handled JSON refusal, code 1 and no gallery created.
A first package read fails on local permissions of the restricted process; the exercise resumed with the creating process's rights succeeds.

Three internal reviews: engines/hashes, register/provenance/resources and FR/EN guide/links. No blocking issue found; no independent scientific validation or child comprehension trial claimed.
Tutorial chapter 51, synthetic diagram and FR/EN guides updated. No USB access, new observation, astronomical query, changed threshold or real-data result published.
RC-BI-02 remains open for examples/tests; BI-02 for translation of existing pages.
Publication and integration through PR nº 26, GitHub/remote/local `main` verified at `433505a`. No automatic tag or release.

### Plan BI-01 / RC-BI-01 — inventory before translating and commenting

Plan dated 2 December 2026. Publish and verify before new scripts and inventory files.
Goal: know the actual scope and organize verifiable batches of translation and useful FR/EN comments.
This step does not claim to translate the entire repository or complete its code review.

- [x] **BIR-01 — List the materials.** Use only Git-tracked files and local public sources. List Markdown, Python, diagrams, manuscript and other text materials; distinguish binary media and machine files. No FITS decoded, private archive read, USB or astronomical query.
- [x] **BIR-02 — Fix the convention.** Keep all existing French paths. English targets: `README.en.md` and other root `*.en.md` files, `docs/en/` mirroring docs, neighbouring `README.en.md` for examples. Preserve official legal texts, identifiers, JSON keys, commands, units and values. A translation must keep results and caveats, with reciprocal links.
- [x] **BIR-03 — Establish the glossary.** Guide `docs/BILINGUISME.md` and English mirror, with FR/EN terms and scientific meanings. Distinguish frame/exposure, registration/stack, proposal/identification and declared/qualified time. The ages-10-and-up goal and writing references remain applied without claimed certification.
- [x] **BIR-04 — Review with three agents.** Engine agent: review engine and registration families, assigned file `docs/i18n/review-core.json`. Pipeline agent: inventory, provenance, CLI and associated tests, `docs/i18n/review-pipeline.json`. Gallery agent: documents, diagrams, captions and materials, `docs/i18n/review-documents.json`. Each writes only its own inventory, without changing code, translations or results; no commit/branch/publication by an agent. The coordinator retains generation, glossary, integration and publication.
- [x] **BIR-05 — Produce a reproducible inventory.** Coordinator: `examples/audit_bilingual_inventory.py`, `tests/test_bilingual_inventory.py` and `docs/i18n/inventory.json`. Dated inventory linked to a commit, relative paths only. Count docstrings/comments and FR/EN markers through static analysis, without executing sources. An FR/EN marker does not demonstrate a complete or correct translation. Absences remain planned work, not false success.
- [x] **BIR-06 — Verify and publish.** Check scope, names, links, glossary parity, non-execution and licences. Add illustrated tutorial, report and next batches to ROADMAP. Reproduce the inventory from a clean commit, then merge through a PR. No application or SemVer change in this preparatory inventory; `0.17.0-alpha.1` retained. Plan actual comments and their structural comparisons before the next batch.

**Completion criterion.** Every selected public item has a category and an explicit decision; remaining tasks are not presented as completed.
ROADMAP remains the task tracker. The inventory is a record of identified materials, not a second management system or linguistic certification.
Old reports and scientific sources remain preserved. Resource reserves and quota are checked between steps.

Findings to address in separate batches, without correcting them during this inventory:
- [x] **RC-F1 — Malformed private register.** Validate JSON and root-list types before reading them in `private_root`, with a controlled message and synthetic tests. No expansion of authorized destinations.
- [ ] **BI-G1 — Harmonize existing terms.** In particular, review *exposure* used for “frame” in older English guides, according to context. The glossary distinguishes `frame` and `exposure` without changing commands, data or results.
  R37 review : [R37-H019 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h019).

### BI-01 / RC-BI-01 report — first inventory and glossary

Plan `8584e0e` published and verified before the inventory and new tool.
The manual inventory preserves its initial snapshot: 73 Markdown files, six pairs present and 61 French documents without a mirror.
Three agents provide targeted reviews, with files and limits: engine, pipeline and documents/materials.
The automatic inventory from **`e7de058`** contains **404 selected items**, including **75 Markdown files**, **151 Python files** and **33 SVGs**.
It includes new guides and tools; its seven existing pairs are not seven certified translations.
The 61 missing mirrors remain to be produced. Code messages and help still need detailing before localization.
BI-01 therefore remains partly open; RC-BI-01 maps modules, examples, tests and priorities, without declaring all their review completed.

The glossary contains 28 FR/EN pairs and their scientific distinctions. Existing paths and the Seestar exception are preserved.
The guide and its English mirror describe limits: markers and file presence prove neither quality nor equivalence.
The official legal source remains intact. Data and binary media are not read by the inventory; their captions will be handled separately.
The inventory ignores private folders, including a force-tracked file. Links and junctions are rejected before reading.
The tool does not execute sources, traverse the archive or certify that the working copy is clean.

From clean commit **`e7de058`**, the **21 synthetic tests pass in 2,11 s**.
Both inventories produced from that same commit are byte-for-byte identical.
The guide's exact commands also work with a fresh Python without dependencies or downloads.
Glossary, two FR/EN PowerShell blocks, diagram, licences and links checked; application sources remain unchanged.
Version `0.17.0-alpha.1` retained, without tag or release. No USB, private data or astronomical query.

Next steps are the isolated RC-F1 correction, then FR/EN comments by batch and translation of entry pages.
Calculations, thresholds and old results remain frozen. Future comment changes will have new hashes and may reject old resumes.

Maintainer's request of 2 December 2026: add work to make the whole project bilingual, including all Markdown, documentation and tutorial.
This cross-cutting work complements the restart. Adding it does not declare translations already completed.

- [ ] **BI-01 — Inventory and organize.** List all documents, messages, help, galleries, captions, alternative text and distributed resources. Define an FR/EN glossary and stable folder structure, with reciprocal language links. Preserve existing French links; plan `README.en.md` and mirrored English documentation in `docs/en/`.
  R37 review : [R37-H020 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h020).
- [ ] **BI-02 — Translate Markdown.** Cover README, ROADMAP, installation, contribution, governance, security, versioning, changelog, contracts and guides. Distinguish current states and dated history. Explain legal texts in both languages while preserving their official reference version.
  R37 review : [R37-H021 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h021).
- [ ] **BI-03 — Translate the complete pathway.** Provide tutorial and start-from-zero guide in FR/EN, with the same steps, commands, expected results, errors and limits. Apply project writing standards and the teaching goal for ages 10 and up in both versions, without invented certification or user trial.
  R37 review : [R37-H022 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h022).
- [ ] **BI-04 — Localize the application.** Plan language choice for help, error messages, readable reports, galleries, buttons and labels. Preserve technical identifiers, commands, FITS keywords and machine-format keys; document their meaning in both languages. Fix the contract and SemVer version before any public change.
  R37 review : [R37-H023 — Pending](docs/roadmap/TASK-REVIEW.en.md#r37-h023).
- [ ] **BI-05 — Adapt images and publications.** Produce FR/EN captions, descriptions and text alternatives. Adapt diagrams from their sources and keep values identical. Screenshots remain authentic; a French screenshot may receive an English description. Plan articles, abstracts, examples and community content, with equivalent results and scientific caveats.
  R37 review : [R37-H024 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h024).
- [ ] **BI-06 — Maintain parity.** Link language versions and track their last synchronization. Check links, commands and equivalence of numbers, units, statuses and limits. Plan checks for missing translation and human language review when available, without presenting it as already done.
  R37 review : [R37-H025 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h025).

Rollout will be planned and published in batches, with illustrated documentation and suitable checks.
Translation preparation can follow C5; it must not hide corrections or scientific preparation still needed.

## Code review and bilingual teaching comments

Additional maintainer request of 2 December 2026: review the code and comment on it as much as possible in French and English.

- [x] **RC-BI-01 — Map the review.** List modules, examples and tests; prioritize provenance, copy access, resources, resume, detection, identification and gallery. Keep a list of reviewed files, added comments, discovered defects and checks.
- [ ] **RC-BI-02 — Explain modules and functions.** Add detailed FR/EN docstrings and comments: goal, inputs/outputs, units, coordinate systems, assumptions, difficult steps, errors, invariants and scientific limits. Examples and tests also explain what they prove and do not prove.
  R37 review : [R37-H026 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h026).
- [ ] **RC-BI-03 — Preserve behaviour.** Separate annotations and functional corrections. A discovered correction receives its plan and regression tests before integration. Preserve historical results and recipes; identify every source-hash change and its effect on resume. Keep a readable record of frozen states.
  R37 review : [R37-H027 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h027).
- [ ] **RC-BI-04 — Verify and publish.** Check FR/EN comment equivalence, glossary names, GPL notices and suitable tests. Publish progress in stages, with clear status. An agent review remains internal and does not constitute independent scientific validation.
  R37 review : [R37-H028 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h028).

Immediate application to C4: expand comments in the new standalone diagnostic and document the scope of its local insertion in FR/EN.
This annotation changes no association, position, threshold or score. Extension to all files remains the work tracked above.

### R29-C4 report

Initial plan **`7205057`** published and verified before tests and code; new bilingual work planned in **`4f5d68f`** before corresponding annotations.
Two failing tests document the missing diagnostic in point-source and diffuse-source profiles. The short passage remains missed after adding the diagnostic.
The exact 50 s boundary remains inclusive, with or without a shift in time origin.
Eight comparisons with the preserved engine produce identical candidates, scores, hypothesis counts and prior diagnostics; profiles are equal.
Internal review finds no blocking defect within this scope.
The **255 local synthetic tests pass in 6,81 s**, including 24 tests of the standalone diagnostic.
The three truncated-header warnings are from preserved C2 negative tests.
The FR/EN guide uses the same example, numbers and limits; the new component's diagram and comments are bilingual.
Local integration is supplied as a patch, applied to copies of both preserved files and checked by hashes.
Reproduction from clean commit **`a9223ec`**: **106 public C1 through C4 tests passed in 0,33 s**, isolated example with code 0.
Public/local counts overlap. Seventeen other unfinished-work files remain intact.
FR/EN links, diagram, licences and versions are checked. The last changes after reproduction concern Markdown only.

| Phase | Work | Deliverables and completion criterion |
|---|---|---|
| 0 — Foundation | Identity, GPL, documentation, governance, public repository | Reviewed baseline, copyright holder identified, first public publication |
| 1 — Local inventory | Read-only recursive traversal, HDUs, metadata, hashes, session grouping | CSV/JSON and anomaly report; no file silently lost; originals unchanged |
| 2 — Pilot qualification | Time, geometry, WCS, Bayer, calibrations, alignment and diagnostics | Reproducible report on a session of 30 to more than 60 min; evidence and fitness decisions per use |
| 3 — Moving objects | [Archive survey and tracking](#tracking-moving-objects), complementary searches and identification | Documented coverage; recovery and false alerts measured; gallery of human-reviewed candidates |
| 4 — Photometry | Comparisons, check star, native measurements, uncertainties | Reproducible instrumental curves; calibration and limits documented |
| 5 — Bridges | AAVSO Extended/WebObs, MPC ADES, ALCDEF | Local exports checked against identified specifications; no automatic submission |
| 6 — Distribution | Portable Windows package, full audit, usability | Offline trial on a fresh standard account, licences and corresponding source supplied |

## Tracking moving objects

Direction of 18 November 2026, at the maintainer's request. **Status: planning.**
The goal is to survey the large FITS collection to recover unnoticed passages.
It includes asteroids, comets and artificial satellites detectable in these images.
Here, **tracking** means linking an object's positions across frames.
A **frame** is an image taken during an exposure. A **candidate** is a proposal to check.

The survey will need to use all eligible frames from sessions, beyond the eight-image samples already studied.
It will search for known objects and keep unexplained signals. An unidentified signal will not be declared new.
The current experimental profile's limits do not define the Seestar's physical capabilities.

![Conceptual diagram of the planned survey: copies, sessions, complementary searches, candidate review, references and report](docs/images/schema-tracking-archives.svg)

**Read without the image.** Copies are grouped into sessions and evaluated according to possible use.
Several searches propose candidates. Their images and motions are reviewed, then compared with available references.
The report states what was examined, found, refused or left uncertain.
This diagram represents planned work. It is not a screenshot or detection result.

### Complementary searches to plan

**Cadence** describes intervals between frames. Searches will need to account for actual cadence and durations.
An **image difference** compares aligned images to highlight changes.

| Signal | Planned search | Point requiring care |
|---|---|---|
| Moving point, notably an asteroid | Detect points after stellar alignment and link their positions between frames. | Cover several speeds; distinguish motion, noise and sensor defects. |
| Moving diffuse condensation, notably a comet | Also search for extended shapes and track their apparent central reference point. | A diffuse source does not necessarily meet a star detector's criteria. |
| Streak in a frame | Detect segments, examine their structure and neighbouring images. | An isolated streak may remain a candidate; satellite, aircraft and artefact must be distinguished. |
| Object too faint in each frame | Shift and add images according to several assumed motions, a method called *shift-and-stack*. | Later extension: measure cost, false alerts and missed objects before wider use. |

These methods are approaches to evaluate on Seestar data, without guaranteed performance transferable from another instrument.
The [tracking references (French)](docs/SOURCES.md#fouille-des-archives-et-tracking) describe existing methods, not an installation or integration already completed.

### Tasks and completion criteria

- [ ] **TR-01 — Account for the whole archive.** Start from existing local manifests and distinguish individual frames, stacks, other images and duplicates. Produce a state per file: analyzed, partly usable, to prepare or refused, with its reason. No file should silently disappear from the report.
  R37 review : [R37-H029 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h029).
- [x] **TR-02 — Protect data.** Reuse verified copies and copy only explicitly selected paths from manifests, if necessary. Keep storage devices read only, without unauthorized traversal or writing. Preserve hashes, provenance and historical unknowns; analyze only local copies.
  R37 review : [R37-H030 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h030).
- [ ] **TR-03 — Evaluate each series' possible use.** Separate exploratory detection, relative measurement, identification and qualified scientific measurement. An uncertain time may limit identification without automatically excluding all pixel examination. Quantify site-metadata differences and their effect according to use. Document every new rule without changing historical headers, criteria or decisions.
  R37 review : [R37-H031 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h031).
- [ ] **TR-04 — Prepare comparable images.** Check dimensions, Bayer pattern, saturation, mask, background and star shapes. Align stars with held-out checks and preserve transformations. Evaluate image differences, checking that the reference does not remove slow objects. Keep original pixels and coordinates for measurements; reserve resampled images for display when the contract requires it.
  R37 review : [R37-H032 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h032).
- [x] **TR-05 — Define point-source and comet profiles.** Fix speed, shape and temporal-support domains suited to the families sought. Preserve the old engine and current brightness threshold for planned comparisons. Each additional profile will need its own separate plan, criteria and tests. No tuning after examining the held-out set to make a failure disappear.
  R37 review : [R37-H033 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h033).
- [ ] **TR-06 — Examine complete sessions.** Use time windows suited to available frames, with documented overlap when needed. Reconcile used frames, intervals and field areas actually examined. Handle duplicate candidates between windows or profiles without counting them as distinct objects. Keep short passages and unassociated cases as uncertain when they remain plausible.
  R37 review : [R37-H034 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h034).
- [ ] **TR-07 — Add streak search.** Detect segments in individual frames, measure orientation and length, then examine neighbouring images. Keep a card per streak and reasons for rejection or doubt. Do not impose the same temporal conditions on these streaks as on slow moving objects. Evaluate satellites, aircraft, cosmic rays and image defects separately.
  R37 review : [R37-H035 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h035).
- [ ] **TR-08 — Evaluate faint objects.** Test shifting and adding on a motion grid before possible integration. Measure recovery, false alerts, memory use and computation time. Explicitly limit the tried domain; do not promise recovery at every noise level. This extension follows validation of the first survey pilot.
  R37 review : [R37-H036 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h036).
- [x] **TR-09 — Produce a local candidate gallery.** Supply original thumbnails, views aligned for display and GIFs when several frames show the passage. Add a static and textual equivalent to animations. Include positions, declared times, measured motion, uncertainties or limits, profile used, reasons for interest or doubt and links to original local files.
  R37 review : [R37-H037 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h037).
- [ ] **TR-10 — Compare candidates with references.** Plan small-body searches by field and date, then compare several positions and motions. For satellites, use orbital elements close to the image dates and a suitable propagation model. Check time, observing position, geometry and catalogue limits. Cache responses locally. Every external query must respect its specific authorization; batch 28 authorization does not cover new fields, sites or dates.
  R37 review : [R37-H038 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h038).
- [ ] **TR-11 — Review proposals and preserve statuses.** Distinguish probable artefact, candidate to review, plausible match, supported identification and unidentified. Check sensor defects, star residuals, clouds, saturation and other possible causes. An internal score does not become a reliability probability without calibration. No unmatched candidate will automatically be declared false or new; no automatic announcement or submission.
  R37 review : [R37-H039 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h039).
- [ ] **TR-12 — Measure coverage and misses.** Use known real objects and separate artificial additions on authorized copies or derivatives. Separate development data and held-out validation; freeze criteria before that validation. Report recovery, misses, unavailability and false alerts by speed, intensity, shape and background conditions. Intensity relative to noise will not be called calibrated magnitude. Synthetic results will not replace a natural positive control.
  R37 review : [R37-H040 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h040).
- [ ] **TR-13 — Move to batch processing.** Plan bounded memory, verified intermediate results, saved progress and resume after a stop. Reuse compatible calculations and cached references. Measure cost on a representative batch before choosing computation parallelism or hardware acceleration. Do not state a duration for the entire archive without these measurements. No catalogue or candidate will be silently truncated to meet a computation limit.
  R37 review : [R37-H041 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h041).
- [ ] **TR-14 — Deliver the survey report.** Reconcile every file with its state and every profile with its examined domain. Supply the gallery, references, parameters and versions needed for reproduction. Present uncovered domains and reasons for exclusions. A result without candidates will concern that measured domain; it will not prove the absence of every moving object in the archive.
  R37 review : [R37-H042 — Pending](docs/roadmap/TASK-REVIEW.en.md#r37-h042).

### Rollout milestones

| Milestone | Expected deliverable | Condition for proceeding |
|---|---|---|
| T1 — One known complete session | Examine the session containing a known comet, produce readable views and measure motion in pixels. Then evaluate the suitable automatic profile. | Show measurable real motion, preserve checks and document recovery or failure. No success is presumed. |
| T2 — Several distinct series | Test varied fields, cadences and conditions, with moving points and streaks if cases are available. | Reproducible results, separate held-out data and measured costs; no opportunistic tuning on these results. |
| T3 — First archive survey | Progressively deploy validated searches, with resume and a browsable gallery. | Every file and search domain has an explicit state; candidates are reviewed and unknowns preserved. |
| T4 — Deeper search | Extend domains or faint-object search after separate evaluation. | Publish measured gains and losses, costs and new limits, without erasing earlier reports. |

The first intended deliverable is therefore a **complete session with gallery and measured motion**, then gradual wider use.
These milestones have no promised date. They are not already delivered features.
Each implementation batch will have a plan committed and published before its code, with SemVer and Markdown updated.
The [tutorial (French)](docs/TUTORIEL.md#37-planifier-la-fouille-et-le-tracking-des-archives) preserves an illustrated explanation of this direction.

## Batch 29 — automatic survey and exploratory results

Plan dated 18 November 2026. Maintainer's autonomous assignment with three agents.
**Initial status: to be carried out after publication of this plan.** This batch implements TR tasks, without presuming their scientific validation.

**Current status, 28 November 2026: restart through the review described at the top of this roadmap.** Local work is not yet a delivery.

The local inventory counts 20 678 files, including 20 317 candidate frames. Existing copies contain 63 distinct frames and one stack.
The archive represents approximately 86.5 GB; the local disk initially has only approximately 7 GB free.
Processing must therefore state its actual coverage and limit its workspace. No general copying without a measured budget.

| Step | Work and completion criterion | Responsible party and files |
|---|---|---|
| A29-01 | Accept both local inventory formats; give every file a state, including those without a copy. Keep provenance, hashes, duplicates and reasons. | Pipeline agent: `src/gar/archive_survey.py`, `tests/test_archive_survey.py` |
| A29-02 | Group for exploratory detection without treating declared times as a qualified clock. Traverse overlapping windows, their last frame and short series. | Pipeline agent, same files |
| A29-03 | Add a distinct engine: points, diffuse sources, segments and shifted addition on an explicit grid. Fix parameters before held-out trials. | Engine agent: `src/gar/archive_detection.py`, `tests/test_archive_detection.py` |
| A29-04 | Align with held-out check stars; preserve models, masks, common area and native coordinates. Document refused or partial searches. | Coordinator: `src/gar/archive_processing.py`, `tests/test_archive_processing.py` |
| A29-05 | Produce a local gallery: static views, useful GIFs, measurements, declared times, reasons, files and status. No identification from the folder name alone. | Gallery agent: `src/gar/archive_gallery.py`, `tests/test_archive_gallery.py`, `examples/make_archive_demo.py` |
| A29-06 | Save after each window, check resumed results and reject incompatible resume. Deduplicate occurrences without confusing profiles and objects. | Pipeline agent; coordinator's review |
| A29-07 | Compare with local references, then, according to received authorization, JPL: only dates/times and celestial coordinates, geocentric calculation, no terrestrial location or FITS transmitted. Preserve identification limits and possible absence of historical satellite orbital elements. | Coordinator: `src/gar/archive_identification.py`, associated tests and private recipes |
| A29-08 | Measure recovery and false alerts on separate synthetic examples, then search for passages in all eligible real-data copies. Record costs, limits and refusals; no tuning to erase a held-out failure. | Three agents, then coordinator's integrated review |
| A29-09 | If additional copies are necessary and accessible, select their paths from existing manifests. Read-only originals, before/after hashes, local analysis; explicit memory/disk budget. | Coordinator only; no recursive exploration of the storage device |
| A29-10 | Deliver a documented command, exhaustive state report, private real-data gallery, public synthetic demonstration and illustrated tutorial. Perform suitable checks and publish through a PR. | Coordinator: CLI, contracts, README, INSTALL, tutorial, sources, validation, changelog and versions |

**Planned parameters.** Old engine, old thresholds, recipes and results remain intact. The new point-source profile keeps the 5σ threshold.
The diffuse-source profile uses 5 times the noise after smoothing; this different statistic does not promise the same sensitivity or false-alert rate.
Exploratory associations allow at least three frames, motion of at least 1,5 reduced pixels and speeds from 0,0001 to 0,15 reduced pixels per declared second.
Computation caps cause a partial state or explicit refusal, never a falsely complete result without candidates.
Shifted addition remains bounded by a stated grid and measured budget; it does not cover every possible motion.

**Intended delivery.** Additive experimental feature: `0.17.0-alpha.1`, Python equivalent `0.17.0a1`.
Formats will have a separate contract; no old report will be rewritten. No tag or release will be created automatically.
New real-data media and service responses remain private in `local/`; only synthetic illustrations are public.
The coordinator publishes this plan before code, then assigns distinct files to agents and checks integration.

**Storage extension authorized on 18 November.** The maintainer also proposes D:, with approximately 24 GB free measured.
A dedicated private working folder may receive copies and reports there. Keep a 3 GB reserve and measure cost before wider use.
Files already present on D: must neither be moved nor deleted. Processing stays on verified copies.

**Substep added before its code — separate exploratory registration.** The first development trial on comet copies preserves a strict refusal: too few check stars.
Add a separate option, disabled by default, with at least three fitting associations and one check association, maximum check residual of 1,5 native pixels.
This weak check validates neither the whole surface nor absolute astrometry. Domains remain partial and candidates require review.
Preserve the strict result, its criteria and brightness parameters. Check this new mode on synthetic data before the next real-data trial.

**Substep for wider processing on limited disk space.** Process inventoried groups one after another in the new dedicated D: folder.
Copy only their manifested paths, verify hashes, analyze locally and preserve reports, headers and gallery.
After success and verification, only temporary copies created by this processing may be removed, with their list and hashes preserved.
An interrupted group keeps its copies for resume. Delete no original, earlier copy or other disk file.
The final report distinguishes retained copy, removed temporary copy, refused file and unavailable file; reproduction sometimes requires a new copy.

**Visual generation and deep search.** The first frozen benchmarks produce many proposals, especially through shifted addition.
Preserve all search results. First generate an explicit number of visual cards and mark the others as media to produce, without hiding their measurements.
Allow local generation for a selected candidate. Shifted addition is a separate option, disabled in the first current survey, according to TR-08.
Its already produced trials remain preserved with unmatched alerts; no threshold change to make them disappear.
Also check private-output confinement, per-frame statistics and refused state when no search succeeds.

## Targeted trial — streaks in series 3 and 4

Plan dated 18 November 2026, requested during the pause in the general survey. At that date, this pause remained in effect.

- [x] Record streaks in local copies of both series, with their frames and hashes.
  R37 review : [R37-H043 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h043).
- [x] Check declared times, site information and the link between pixels and sky. Do not qualify them by default.
  R37 review : [R37-H044 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h044).
- [x] Download available historical orbits from SatChecker. Explicit authorization: only the observation date, without precise time, location, field or image.
  R37 review : [R37-H045 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h045).
- [x] Check coverage and orbital-element dates; compare positions, orientations and durations locally if references allow it.
  R37 review : [R37-H046 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h046).
- [ ] Also examine aircraft, meteor and sensor-effect hypotheses. An unmatched streak remains unidentified.
  R37 review : [R37-H047 — Partial](docs/roadmap/TASK-REVIEW.en.md#r37-h047).
- **Superseded.** Keep measurements, responses and real-data illustrations private; document method and limits in the tutorial.
  R37 review : [R37-H048 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h048).

Local orbital calculation may use SGP4. No identification result is presumed, no historical engine is changed.
Absence of historical orbits or sufficient timing information may prevent comparison.

First check: the 16 copies are verified by hashes; each frame has an exposure of 10 seconds and site information is constant.
Times remain declared without an explicit time scale; no complete celestial transformation is present in these FITS.
Both historical SatChecker queries, including one minimal query, time out without a usable reference.
At that stage, no satellite had been identified. Reports remained local; the general survey remained paused.

## First tasks to open

### Public journal and reproducible tutorial for the three hypotheses

Assignment dated 18 November 2026. Plan to commit and publish before implementation.
The maintainer makes the 16 selected FITS from series 3 and 4 public; their headers include dates and site coordinates.
The exception does not extend to other archives. At that date, the large analysis remained paused.

- [x] Work in an isolated Git copy and preserve the paused general application changes.
- [x] Prepare a public manifest of the 16 intact FITS: simple identifiers, original names, sizes, SHA-256 and rights notice; publish only these entries.
- [x] Supply necessary calibration references without adding another raw FITS to the authorized scope; explain their origin and what they do not qualify.
- [x] Create a readable structured journal, with lasting identifiers, statuses, provenance, dates, measurements, alternative hypotheses and change history.
- [x] Record the three existing plausible matches; distinguish observation of a known object, confirmed identity and new discovery.
- [x] Make the recipe standalone: check/copy inputs, display frames, find stars, recalculate transformations, examine lines and measure native streaks.
- [x] Document guided visual selection, preserve automatic-search limits and do not present this rerun as blind detection.
- [x] Supply controlled retrieval of the historical orbital catalogue and geodetic grid, with cache, pagination and provenance; allow use of the already local historical cache without arbitrarily redistributing it.
- [x] Recalculate passes locally, rank candidates and reproduce the three hypotheses with explicit geometric and temporal uncertainties.
- [x] Write a tutorial from zero, accessible to beginners: installation, folders, exact commands, measured indicative duration, expected results, errors and small checks; illustrate every useful phase.
- [x] Test in a clean installation from public inputs alone and downloaded references; check hashes, licences, links and rendering.
- [x] Update relevant Markdown, publish a PR with evidence and limits, then merge and verify remote and local commits.

The independent teaching recipe and journal do not deliver the paused general engine. Existing versions and tags remain immutable.
Completion criterion: a person can repeat the steps leading to the three plausible matches without access to the developer's private paths.

#### Citizen-science research article added to the assignment

- [x] Write a standard French manuscript: French summary and English abstract, hypotheses, data, method, results, discussion, limits, conclusion and availability of data and code. Both abstracts preserve the same results and limits.
- [x] Present exploratory reidentification of known satellites, without claiming new objects or confirmed identification.
- [x] Describe the citizen observer's role, manual selection, checks, rights, contributions and software/AI assistance, with limits and feedback to the community.
- [x] Verify the official names of the Société d'Astronomie de Montréal and Club d'Astronomie Bois de Belle-Rivière-Mirabel. Mention the author's declared membership, without endorsement by the organizations.
- [x] Illustrate with excerpts from real frames, measured/predicted overlays, deviation and time-compatibility plots, and a method diagram; explicitly identify real, calculated and synthetic content.
- [x] Apply UQAM-APA bibliographic style: author-date citations and verified references, links/DOIs, order and typography checked against the official guide.
- [x] Deliver LaTeX sources, bibliography and compiled PDF; supply rebuilding commands and visually check every rendered page.
- [x] Integrate the manuscript as a working document without peer review, with references to the journal and tutorial; merge the whole set on GitHub after verification.

Published plans: `97060a4`, `6e4f821` and `8b49410`. Sixteen FITS identical by SHA-256, 696 reference centres supplied and nine figures described.
Isolated Python 3.13 installation; reruns with historical cache, then freshly downloaded references: same four rankings, three plausible associations and 935 proposals.
The 27 779 received orbital rows are identical, despite different JSON serialization. Two network interruptions are preserved before resuming only missing pages.
Targeted checks: **51 tests passed in 12,59 s**; no historical engine changed. The historical full suite was not rerun in this batch.
XeLaTeX/Biber manuscript of 11 pages, matching French and English abstracts, 11 UQAM-APA references and seven figures; every page rendered and inspected.
No confirmed identity, discovery or clock.

First rerun **`5a2b32b`**: six successful phases, but insufficient Git-copy evidence for CSV bytes; this attempt is superseded by the corrective check below.
The sixteen FITS remain intact. Measurements, rankings, 935 proposals and nine figures agree with the pathway using freshly downloaded references.
The stellar reference is preserved as bytes to maintain its hash on other systems; only Windows was run.
The clean Git copy remains unchanged. No USB access, computation network or launch of the large archive.
The [reproduction evidence](journal/reproduction-verification.json) and [publication review evidence](journal/publication-verification.json) are preserved.
Publication merged through [PR nº 14](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/14), with 69 reviewed files, exactly sixteen authorized FITS and no `src` source change.
Merge commit **`b94cc9b`** is observed on GitHub and matches the remote reference fetched locally.
No automatic GitHub check is configured for this PR; the 51 tests and reproductions are local.
This closing update changes only evidence and Markdown. No tag or release, no resumption of the large survey.

**Reproduction correction detected at final check, 18 November 2026 — prior plan.**
The stellar CSV stored by Git uses LF, but its published hash matches CRLF bytes from the first Windows environment.
The first rerun reused an already created Git copy; its local state masked this byte difference.
The sixteen FITS, stellar values and scientific results are unchanged.

- [x] Correct the calibration hash for LF bytes actually preserved in Git, without changing centres or WCS.
- [x] Check hashes directly on Git bytes, then create an entirely new Git copy of the corrected commit.
- [x] Rerun all six phases with already cached downloaded references; compare measurements, rankings and nine figures.
- [x] Replace insufficient initial evidence with evidence retaining the explanation of this correction; update the tutorial and prepare integration through a PR.

Publish this plan before correction. No new archive processing, tuning, USB access or astronomical network access.

Implementation: plan **`c0ed984`** published before correction. New copy created directly from **`d0653a4`**, without reusing an old Git folder.
The CSV extracted from the commit and the one in the copy have the same LF bytes and the same hash as `calibration.json`.
All six phases return zero in **30,555 s**, references cached. The sixteen FITS, four measurements, four rankings and nine figures remain identical.
Initial evidence is explicitly superseded, with its reason preserved. No scientific result, model or threshold is changed.

### AMOS trial adapted to series 3 and 4

Prior plan dated 18 November 2026. Separate local trial; at that date, the general survey remained paused.
The AMOS publication describes alignment, image differences, composite preserving maximum and time index, line search and TLE/SGP4 comparison.
Selected frames are spaced 291 to 313 seconds apart for 10 seconds of exposure: no continuity of a pass is presumed.

- [x] Test a prototype of differences and Hough-accumulator line search on synthetic images.
  R37 review : [R37-H049 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h049).
- [x] Reuse each series' eight existing models without refitting them; preserve masks and hashes.
  R37 review : [R37-H050 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h050).
- [x] Produce differences, the maximum composite with frame index and per-frame proposals; measure angular-grid limits.
  R37 review : [R37-H051 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h051).
- [x] Fix before the trial: threshold five times difference noise, angles from 0 to 179 degrees in one-degree steps, at least 30 votes, length of at least 24 reduced pixels; group neighbouring maxima without changing historical engines.
  R37 review : [R37-H052 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h052).
- **Superseded.** Keep proposals, limits and real-data illustrations private. Document synthetic controls, successes and misses.
  R37 review : [R37-H053 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h053).
- [x] Compare later with SGP4 trajectories only with available historical orbits and checked geometry; do not claim an identity from a detected line.
  R37 review : [R37-H054 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h054).

This prototype evaluates an adaptation of published steps; it does not fully reproduce the AMOS system or its performance.

First trial result: horizontal, diagonal and fixed stellar-background synthetic controls checked before real images.
The 16 frames are processed with existing models and unchanged hashes. Frame 8 of series 3 gives seven line fits, mainly on the same large visible streak.
The grid does not recover the faint streak in frame 3 and proposes no line in series 4; these misses are preserved.
Maximum composite and frame index recorded privately. No orbital comparison or confirmed identity; SGP4 and geometric qualification steps remain open.

### Initial project tasks

### Targeted orbital comparison — prior plan

On 18 November 2026, the maintainer asks to continue comparison of series 3 and 4 only.
At that date, the general survey remained paused. Preserve old trials and thresholds.

- [x] Retry the SatChecker historical catalogue through another HTTPS client, with only the already authorized date; record access, pagination and age.
  R37 review : [R37-H055 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h055).
- [x] Check whether already local registration and reference WCS allow linking series 3 to the sky; check hashes and models used.
  R37 review : [R37-H056 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h056).
- [x] Measure endpoints in original pixels and prepare a celestial check, without treating this preparation as identification.
  R37 review : [R37-H057 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h057).
- [x] If a suitable catalogue is available, calculate SGP4 passes locally at the declared location; preserve errors, time ambiguities, angular differences and competing hypotheses.
  R37 review : [R37-H058 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h058).
- **Superseded.** Without a usable catalogue, preserve the “comparison not executed” state, a reproducible report and steps still needed.
  R37 review : [R37-H059 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h059).
- **Superseded.** Document the result and its limits with an explanatory figure without private data published.
  R37 review : [R37-H060 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h060).

### Historical tasks

### Targeted closure of series 3 and 4 before the large survey

Assignment dated 18 November 2026: complete examination of the 16 frames and stop before any restart of the general archive.

- [x] Preserve paused code and results; use only local copies and the already received historical catalogue.
  R37 review : [R37-H061 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h061).
- [x] Locally convert CGVD28 map elevation with a documented geodetic grid; keep unknowns about terrain, telescope height and horizontal reference frame.
  R37 review : [R37-H062 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h062).
- [x] Examine every frame and create an illustrated register of proposed streaks, including initial Hough misses. Keep earlier engines and results.
  R37 review : [R37-H063 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h063).
- [x] Evaluate a separate line-integration addition, on planes reduced from four native pixels: angles every 0,5 degree, support of at least 100 cells, threshold of eight robust accumulator dispersions. This score is not a probability and does not replace the historical threshold.
  R37 review : [R37-H064 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h064).
- [x] Check the addition on synthetic controls before a real-data trial, then measure proposed streaks in native pixels; preserve ambiguities and possible false alignments.
  R37 review : [R37-H065 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h065).
- [x] Check geometry on held-out stars to link each series to the sky; rank orbital hypotheses with uncertainties and without automatic confirmation.
  R37 review : [R37-H066 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h066).
- [x] Evaluate compatible time ranges, under start/middle/end assumptions, from distinct passes. Do not qualify the clock using only passes used to choose identities.
  R37 review : [R37-H067 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h067).
- **Superseded.** Produce private gallery and report, illustrated tutorial with public synthetic figures, updated Markdown and verified documentation publication.
  R37 review : [R37-H068 — Superseded, without a success checkbox](docs/roadmap/TASK-REVIEW.en.md#r37-h068).
- [x] Mandatory stop after the targeted report: no launch of processing of the entire archive, no new USB copy, no instrumental acquisition.
  R37 review : [R37-H069 — Completed within the stated scope](docs/roadmap/TASK-REVIEW.en.md#r37-h069).

This work does not deliver the paused application batch or create a tag or release. New observation details remain private.

**Targeted closure completed.** The 16 copies are reviewed, with four visually retained streaks: three plausible orbital matches and one faint unidentified streak.
The addition's 935 proposals are preserved, without treating them as distinct objects; its real-data false-alert rate is not validated.
Local geodetic conversion, native measurement, held-out stars and hashes are checked.
Time ranges are conditional: the check using a distinct pass shares references and is not independent or blind qualification.
Detailed gallery and report remain private. The [illustrated guide (French)](docs/REVUE-TRACES-CIBLEE.md) and synthetic example explain results.
**Stopping point reached: no large analysis restarted.** At that date, the general batch remained paused.

Prior addendum to the targeted orbital calculation: complete paginated catalogue, elements dated no more than seven days from the observation.
First local ranking under the explicit assumption that DATE-OBS represents UTC, window from −10 to +20 seconds around the declared time.
Preselection within ten degrees of the field at times −10, 0, +10 and +20 seconds, then fine calculation at 0,1 second for retained satellites.
Comparison ranks angular distances and orientations; it does not automatically confirm an identity.
Catalogue exclusions, time assumption and possible cutting of the streak by the field edge remain explicit.

Targeted orbital-trial result: HTTPS IPv4 access works; 14 pages received, 27 779 rows and 27 714 distinct identifiers.
Duplicates and multiple elements are preserved; receiving every page does not prove a catalogue without omissions.
539 rows excluded as older than seven days; 27 240 element sets enter the calculation, with SGP4 errors reported.
Preselection performed for the 16 frames. Fine comparison concerns only the large streak in frame 8, series 3.
One hypothesis stands out, without confirmed identity. Names, coordinates, times, orbital elements and real-data illustrations remain in private reports.
Missing altitude is tested separately at 0 and 500 metres, without fitting to observations; its effect is visible and must remain in the uncertainty budget.

- P1-01: define the `frame_id`/HDU manifest, provenance and error statuses.
- P1-02: generate synthetic FITS: valid, truncated, multi-HDU, missing metadata and duplicates.
- P1-03: implement inventory without writing inputs; test Unicode paths, links and access refusal.
- P1-04: freeze the first Windows-compatible Python/library combination and audit exact artefacts.
- P1-05: produce and review reports; verify before/after hashes.
- P2-01: record keywords and processing actually present in the pilot, without presuming firmware.
- P2-02: document time meanings and available precision; construct eligible mid-exposure times.
- P2-03: measure rotation/drift and validate WCS against a local catalogue.
- P2-04: characterize calibrations, saturation and Bayer channel; record unknowns.
- P2-05: apply pilot-protocol criteria and publish only an authorized anonymized summary.

Phases 1 and 2 do not imply that detections or publishable measurements are already available. An “insufficient archives” result is a valid pilot conclusion.

## Work batch 1 — executable inventory (plan dated 15 November 2026)

Local exploratory inspection revealed mosaicked frames, RGB stacks, files without a primary image and unqualified time conventions. The first module must preserve these distinctions. Personal files and reports remain excluded from Git.

Before every new batch: examine substeps, complete this roadmap, then **make a planning commit before implementation**. Keep the [illustrated tutorial (French)](docs/TUTORIEL.md) and other relevant Markdown updated. These rules are also recorded in `AGENTS.md`.

| Substep | Work and completion criterion | Batch status |
|---|---|---|
| P1-A | Define contract v1: files/HDUs, SHA-256, provenance, statuses, units and explicit unknowns | Done — contract 1.0 documented |
| P1-B | Add a local command, its arguments and a Windows launcher; reject outputs within inputs, links/junctions and report overwriting | Done — CLI, module, editable package and `.bat` checked |
| P1-C | Traverse FITS without loading pixels; inventory every HDU, including empty primaries and extensions; record errors without stopping the batch | Done — synthetic cases checked |
| P1-D | Hash whole files, detect duplicates and changes during reading; distinguish WCS presence and validation, declared Bayer and actually mosaicked pixels | Done — heuristic limits documented |
| P1-E | Produce JSON manifest, CSV table, Markdown summary and local SVG chart; provenance and warnings; no presumed time conversion | Done — reproducible synthetic example |
| P1-F | Test with synthetic files: multi-HDU, empty, truncated, invalid, duplicate, ambiguous dates, access errors, Unicode paths, links and dangerous outputs | Done — 25 cases pass, also in the corrected isolated environment |
| P1-G | Run on the selected local pilot; compare counts and before/after hashes; keep results private | Done — all pilot hashes agree |
| P1-H | Illustrate the tutorial with a diagram and an actually produced synthetic example; update README, INSTALL, validation, sources and limits | Done — SVG diagram, SVG report and PNG illustration |
| P1-I | Review files intended for Git, make an implementation commit with validation evidence; remote publication separate | Delivered in this batch's implementation commit |

This first batch covers inventory from sources. It did not complete grouping, delivered separately below. Full native-wheel audit, hash locking, portable distribution and scientific qualification of times/WCS remain open.

Initial plan recorded before development: **`6c79043`**. During the installation trial, withdrawal of NumPy 2.4.0 led to choosing 2.4.1 and running tests again. CSV protection against spreadsheet formulas was added to the report contract. These adjustments fall within the robustness and installation substeps above.

## Work batch 2 — indicative session grouping

Plan dated 15 November 2026, recorded in **`1523035` before implementation**. The command works **on an existing manifest**, without rereading or changing FITS. A session is a working grouping, not time qualification or a certified astronomical night.

| Substep | Work and completion criterion | Status |
|---|---|---|
| S1 | Define the contract: target, instrument, filter, dimensions, Bayer, mode, site and declared time scale; keep folders separate | Done — session contract 1.0 |
| S2 | Exclude errors, non-candidate HDUs, stacks, copies and unusable dates; explain every exclusion | Done — HDU reconciliation and explicit reasons |
| S3 | Parse complete dates without conversion; separate declared dates and interruptions according to a configurable threshold | Done — default threshold of 1 800 s and parser limits documented |
| S4 | Detect duplicate dates, unknown durations and missing metadata; stable identifiers and SHA-256 provenance | Done — unqualified times and integrations remain flagged |
| S5 | Add `gar sessions` and a Windows launcher; check manifest and outputs | Done — CLI trials and paths with spaces/accents |
| S6 | Produce JSON, CSV, Markdown and SVG; distinguish coverage and declared integration | Done — no fabricated total if durations are missing |
| S7 | Test configurations, dates, thresholds, duplicates, extensions and errors | Done — 42 new cases; 67 tests total |
| S8 | Illustrated synthetic example and comparison with the pilot's private manifest | Done — five expected synthetic groups; private members reconciled without rereading FITS |
| S9 | Update Markdown and tutorial, check illustrations and make the implementation commit | Delivered in this batch's implementation commit |

Cautious choice: split at midnight of the **declared** date for this first grouping; this may divide a real session crossing midnight. Do not call this division “local night” or UTC when the scale is absent. Instrumental time validation remains in phase 2. Incomplete groups are flagged; no missing exposure is replaced by zero or an assumed value.

Batch version: **0.2.0a1**. Exact site or gain variations remain separate, even if they might result from metadata noise: no tolerance or geographic merging is assumed. The USB storage device remains unchanged; this batch uses only local manifests. Detailed real-data results remain excluded from Git.

## Work batch 3 — timestamp diagnostic

Plan dated 15 November 2026, recorded in **`e21a5e8` before development**. Goal: distinguish readable form, declared convention, standard default and **unproven** instrumental accuracy. Local manifests are the only observation inputs; no FITS on external storage is reopened. This batch does not promise to certify a clock from its headers alone.

| Substep | Work and completion criterion | Status |
|---|---|---|
| T1 | Examine official FITS and Seestar sources; separate recommendations, instrumental evidence and unknowns | Done — references and limits documented, S50 accuracy not established |
| T2 | Define the contract: form, written resolution, scale, comment and unknown accuracy | Done — timestamp contract 1.0 |
| T3 | Add `gar timing`, launcher, SHA-256 provenance and input/output checks | Done — ambiguous manifests also rejected |
| T4 | Audit contradictory dates, scales, comments and durations | Done — declarations preserved, no invented mid-exposure time |
| T5 | Diagnose cadence, duplicates, interruptions and short intervals | Done — comparisons limited to one configuration and date |
| T6 | Produce JSON, CSV, Markdown and SVG with reasons and limits | Done — times remain unqualified, explicit return code 2 |
| T7 | Test temporal cases and absence of FITS access | Done — 33 new cases; 100 tests total |
| T8 | Illustrated public example and comparison with the private manifest | Done — expected synthetic anomalies; private manifest unchanged |
| T9 | Update Markdown, check version and commit/publish without private data | Delivered with this batch's implementation commit |

Resolving instrumental unknowns will require firmware-applicable documentation or an independent synchronization/trigger measurement. A long regular series or six decimal places of a second does not demonstrate time accuracy. Negative or inconclusive results will be explicitly preserved.

Batch version: **0.3.0a1**. The diagnostic is completed, instrumental qualification remains open. Future collection of unselected fields (firmware, DATE-BEG/END, declared timing errors), if necessary and authorized, must have another prior plan; no USB-drive rereading is performed here.

## Community note — FITS proposals for the Seestar S50

Founder's request: record constructive suggestions that he can transmit to the community himself. Prepare this note without new external-storage reading or publication of personal observations.

- C1 — done: findings verified in local manifests and distinguished from uncollected fields.
- C2 — done: official FITS, Siril and AAVSO references consulted; priorities ranked.
- C3 — done: standalone note, concrete requests, benefits, criteria and conceptual PNG/SVG diagrams.
- C4 — delivered in the documentation commit: links to tutorial and sources, privacy and illustration review. Transmission to the community remains the founder's action.

Plan recorded in **`2f3302c` before final writing**. The [community note (French)](docs/PROPOSITIONS-SEESTAR-S50.md) is not a new application feature and makes no claim of general Seestar-file non-compliance.

### English version of the community note

At the founder's request: add a complete translation, without replacing French.

- EN1 — done: eight proposals, precautions and references translated without additional technical findings.
- EN2 — done: English PNG/SVG illustration, reciprocal links and access from README/tutorial.
- EN3 — delivered in the local documentation commit: consistency, illustrations, links and privacy checked.

Plan recorded in **`76c7e56` before final translation**. The [English version](docs/SEESTAR-S50-FITS-RECOMMENDATIONS.en.md) preserves the French note; no archive access or application change was needed.

## Work batch 4 — diagnostic of available WCS information

Plan dated 15 November 2026, recorded in **`a7044f1` before code**; finalized on 16 November. French and English community notes are published before this batch. Inputs remain local manifests; no observation on external storage is reopened.

**Decisive limitation:** manifest 1.0 does not preserve every WCS field (units, PC/CDELT, reference frame, distortions, alternative solutions). It therefore cannot systematically reconstruct a faithful celestial transformation. The diagnostic must flag this limit rather than silently fill missing information.

| Substep | Work and completion criterion | Status |
|---|---|---|
| W1 | Define the contract for observed fields and collection limits | Done — WCS contract 1.0 |
| W2 | `gar wcs` command, launcher, provenance and protections | Done — local manifest only |
| W3 | Distinguish pointing and WCS; check axes and references without assumed units | Done — explicit limits |
| W4 | CD values, singularity and numerical conditioning | Done — no angular accuracy inferred |
| W5 | Uncollected parameterizations and distortions, no transfer between images | Done — incomplete context flagged |
| W6 | JSON, CSV, Markdown and SVG without certification | Done — code 2, accuracy and residuals unknown |
| W7 | Synthetic tests and absence of FITS access | Done — 36 new cases; 136 tests total |
| W8 | Illustrated example and comparison with the pilot | Done — eight synthetic files/nine HDUs; private identifiers reconciled |
| W9 | Markdown, tutorial, version, commit and publication | Delivered with the implementation commit |

Plate solving or catalogue validation will subsequently require local working images and collection of the complete WCS context, with a new plan. This batch implies neither plate solving, time qualification nor authorization to change archives.

Version: **0.4.0a1**. The initial interruption of test execution was not presented as success; all 136 cases were successfully executed on resumption.

## Work batch 5 — local sample and complete headers

Plan dated 16 November 2026, recorded in **`34930d0` before development**. Read and copy a few explicitly selected files, never move or write on source storage. All new products remain in the project's `local/`, excluded from Git.

- L1 — done: three frames and one compatible stack selected; exact membership unproven.
- L2 — done: `gar workset` command, explicit selection and source/destination protections.
- L3 — done: four copies identical to sources before/after; three historical hashes also checked.
- L4 — done: all cards and text representations captured from copies only.
- L5 — done: SIP celestial model constructible on the stack; three frames without declared primary axes; no astrometric validation.
- L6 — done: 11 new cases, 147 tests total, illustrated public example.
- L7 — done: private real-data reports, documentation and tutorial updated.
- L8 — delivered with the implementation commit: installation, privacy, commit and publication of code/documentation only.

Plate solving of images without a solution and catalogue validation remain later steps. The presence of a library-constructed model does not prove its accuracy.

Batch version: **0.5.0a1**. No file deletion, modification or creation was performed on source storage; the only new observation data are the requested local copies.

## Work batch 6 — astrometric comparison on stars

Plan dated 16 November 2026, to commit before code. Only verified local copies are used; no external-storage access. The stack retains its WCS model without refitting on check stars.

- A1: locally prepare a Gaia DR3 reference extract, with origin, query, epoch, proper motions, errors and hash; no FITS, header or geographic position is sent to the provider. Only the celestial field is needed for the public-catalogue query.
- A2: fix criteria before measurement: at least 30 unique mutual matches, matching radius 8 arcseconds, median deviations ≤2 arcseconds, percentile 95 ≤4 arcseconds, coverage of at least 6 cells on a 3×3 grid and all four quadrants. These are exploratory project criteria, not an MPC standard.
- A3: add an offline command using a local copy and local catalogue; detect unsaturated isolated stars, trace rejections, thresholds and channel selection.
- A4: propagate reference positions to the approximate observation date, without claiming to qualify its clock; calculate positions from original WCS with SIP, without registration, fitting or removing large residuals afterward to meet criteria.
- A5: measure tangential deviations, separation, bias, RMS, percentiles and an exploratory bootstrap interval of the median; examine distribution and residuals across the field. Document limits of the error budget, epoch and radius-based selection.
- A6: test synthetic data with known geometry, offsets, wrong WCS, low counts, duplicates and preservation; produce real and synthetic check images, private/public respectively.
- A7: run on the local stack, verify its SHA-256 before/after; report passing or failing criteria without scientific-submission certification and without changing copies.
- A8: update illustrated tutorial and Markdown, dependencies/licences and installation; commit, then publish only code and synthetic examples.

Missing references, unsuitable geometry or an unavailable dependency must be explicitly reported; do not fabricate validation. Real data and field catalogue remain in `local/`. Time validation and WCS transfer to frames remain later work.

Parameters fixed before real-data measurement: DAO detection at 8 robust standard deviations, initial FWHM of 3 pixels, margin of 10 pixels, exclusion of peaks at least 65 000 ADU for this 16-bit image and neighbours closer than 8 pixels; catalogue G between 9 and 17,5 and RUWE <1,4, proper motions available, references isolated by 16 arcseconds. On a three-plane image, use their mean for detection only, without photometric interpretation of channels. If these parameters fail, preserve that result; every new trial must be separately documented.

The first Gaia query was stopped by the approval check before execution. The founder then explicitly authorized sending the celestial region to ESA, without FITS, complete header or terrestrial position. The query and its provenance will remain private.

Implementation 0.6.0a1: plan **`d349984`** and parameters **`fe3b1c4`** before measurements.

- A1 — done: Gaia DR3 catalogue acquired after approval, local query and hash.
- A2 — done: criteria fixed before measurement, without changes after reading results.
- A3/A4 — done: Photutils detection and reference propagation, offline analysis on a copy, original WCS preserved.
- A5 — done: unique matches, residuals, statistics, coverage and exploratory bootstrap; private maps and error-budget limits documented.
- A6 — done: nine new cases, 156 tests; synthetic bias of 0,5″ recovered without refitting.
- A7 — done: empirical criteria satisfied on the private stack, hash unchanged; independence of references from the initial solver not established.
- A8 — delivered with the implementation commit: illustrated tutorial, dependencies and documentation updated, publication of synthetic data only.

Selected Photutils/SciPy now require Python ≥3.12. Complete error-budget diagnosis and suitability of future measurements for submission remain open; the check does not allow conclusions for all sources or moving objects.

## Work batch 7 — registration of the three local frames

Plan dated 16 November 2026, to commit before development. Exclusive inputs: the already verified local workset's four copies. Never consult manifest source paths or access USB storage. No additional download.

- R1: add `gar register`, explicitly select reference and three frames, verify their before/after hashes and reject links, existing outputs or paths outside `local/`.
- R2: detect on 2×2 block means to reduce the Bayer mosaic without inventing photometry; same geometric reduction on the reference, coordinates returned to native centres (`2*x+0,5`). DAO detection at 5 robust sigmas, FWHM 2 reduced pixels, native saturation 65 000 ADU, native margin 10 pixels and isolation 8 pixels. Document possible colour and centroid biases.
- R3: hold out 25 % of each frame's detections before fitting (deterministic draw, seed 20261116). Identify star triangles and fit only rotation and translation, without reflection, free scale, shear or distortion; mutual matches within a radius of 3 native pixels. Preserve failures.
- R4: freeze exploratory criteria before measurement: at least 20 fitting matches, 10 check stars, check median ≤0,75 pixel, percentile 95 ≤1,5 pixel, check coverage of at least 6 cells on 3×3 and all four quadrants. Do not remove large residuals after matching to pass; however, the radius limits observable errors. Checks held out from fitting, not proof of stack independence.
- R5: export the explicit composition frame → reference pixels → frozen celestial SIP WCS and its provenance. Export no copied approximate FITS WCS; model usable only if criteria are satisfied, with inherited reference error and clock still unqualified.
- R6: synthetic tests of rotations/translations, held-out checks, wrong fields, low counts, reflection and copy integrity; JSON/CSV/Markdown reports and public synthetic and private real-data illustrations.
- R7: run on the three local frames, report criteria separately, verify four hashes and limits; no time resynchronization or moving-object measurement.
- R8: update contracts, illustrated tutorial, README and other relevant Markdown; check tests, privacy and installation; implementation commit and publication of code and synthetic examples only.

The result may be registration or coverage failure. Any later relaxation of parameters will require a new explicitly documented trial; no absolute astrometric or time certification is promised.

Implementation **0.7.0a1**, prior plan **`6480df2`**:

- R1/R2 — done: copies checked, external paths rejected before probing, detection on 2×2 blocks and native coordinates; no historical source consulted.
- R3/R4 — done: triangles, rotation/translation, partition fixed before fitting, held-out checks and unchanged criteria; unmatched counts preserved.
- R5 — done: explicit composition serialized with SIP, use blocked if criteria unmet or point outside the domain; no FITS WCS copied.
- R6 — done: 21 new cases, 177 tests; public synthetic figures and private real-data maps inspected.
- R7 — done: three local frames satisfy criteria, four hashes unchanged; no USB access or new catalogue.
- R8 — delivered in the implementation commit: contracts and illustrated tutorial, Markdown, installation and privacy review; only code and synthetic examples intended for publication.

Observed relative accuracy does not qualify frames' absolute astrometry, photometry or clock. The complete error budget and time checks remain to be pursued before any use of moving objects.

## Work batch 8 — Gaia check of the three frames

Plan dated 16 November 2026, to commit before code and measurement. Use only already local workset, frozen registration and Gaia catalogue. No USB access, historical source path consulted or download. Preserve the result even with insufficient counts or failure.

- G1: add `gar gaia-frames` with explicit workset, registration report and local catalogue; check links, local boundaries, indices, copy hashes and model/catalogue provenance before/after.
- G2: redetect with unchanged registration parameters and check reproduction of recorded detections, their partition and matches; stars held out before fitting form the main sample. Fitting stars are excluded from this verdict; a report on all detections will be clearly secondary.
- G3: freeze each frame's model; apply rotation/translation, then reference SIP WCS without refitting, bias correction or new plate solving. Limit points to overlap; catalogue G 9–17,5, RUWE <1,4, finite proper motions, isolation 16″, approximate calendar epoch as in batch 6. Unique mutual matches within 8″, no clipping after matching.
- G4: prior main exploratory criteria, per frame: at least 20 held-out Gaia matches, median ≤2″, P95 ≤4″, at least 6 cells on a 3×3 grid and all four quadrants. The minimum suits the held-out quarter, distinct from the stack check's 30 stars; do not lower it after reading results. Unmatched count and radius-based selection remain visible.
- G5: measure separation, East/North bias, RMS, percentiles, conditional bootstrap interval and spatial distribution; distinguish held-out checks and all-detection report, count references shared between frames without treating these measurements as independent. No complete absolute budget or time qualification/MPC certification.
- G6: synthetic tests with fictional catalogue and known geometry: celestial bias preserved, wrong compositions, fitting stars excluded, low counts/coverage, proper motion, inconsistent integrity/provenance, network forbidden and preservation; illustrated public examples without private data.
- G7: run on the three copies, separately compare preregistered criteria and inspect private maps; check unchanged copies, model and catalogue, and reproducibility. Every new trial will be separate and documented.
- G8: update contract, illustrated tutorial, README, installation, validation and sources; check installation and privacy, commit implementation and publish only code/documentation/synthetic illustrations.

A check against Gaia does not prove that this catalogue is independent of the initial solver's references. Holding out check stars avoids using them in current registration, without removing inherited stack errors. Times remain unqualified and no moving-object speed is calculated.

Implementation **0.8.0a1**, prior plan **`93c13cb`**:

- G1/G2 — done: provenance and hashes matched, detections/partition reproduced and main checks held out, without consulting a historical source path.
- G3/G4 — done: frozen models with SIP, Gaia selection and criteria preserved without relaxation after measurement; unmatched/outside-overlap detections counted.
- G5 — done: residuals, bias, RMS, percentiles, conditional bootstrap, coverage and shared references; no verdict based on the secondary report.
- G6 — done: 20 new cases, 197 tests; fictional bias of 0,5″ preserved, public synthetic figures and private real-data maps inspected.
- G7 — done: three copies separately satisfy criteria; copies, catalogue and model unchanged, no USB access or download.
- G8 — delivered in the implementation commit: illustrated tutorial, contract, Markdown, installation and privacy; publication of code and synthetic examples only.

The complete absolute budget, photometric calibrations and time qualification remain open. The Gaia check does not turn these results into certification of each star's accuracy or MPC suitability.

## Documentation and GitHub update — Alpha 0.8

Documentation plan dated 16 November 2026, to record before changes. Remote branch `main` already contains Gaia implementation `9bcf431`, verified through GitHub; no new scientific processing is necessary.

- D1: update framing and governance that have become historical, preserve scientific limits and give direct access to illustrated examples from README.
- D2: extend the tutorial with publication procedure, its commands, an explicitly conceptual diagram and the local commit/remote publication distinction; publish no real data or figure.
- D3: check links, illustrations, differences and privacy, commit documentation, send to GitHub, then check remote commit. No USB access or measurement rerun; the previous 197 tests remain identified as results of application batch 0.8.

Prior plan **`835eac9`**. D1/D2 completed: illustrated README, direct tutorial access, updated framing/governance and conceptual PNG/SVG publication diagram. D3 delivered with the documentation commit: link, illustration and privacy checks, then remote publication verified separately. This maintenance changes neither application code nor scientific results.

## Work batch 9 — prepare time qualification

Plan dated 16 November 2026, to commit before development. Exclusive input: local workset and already verified copies, without USB access, historical source-path consultation or new observation acquisition. This batch prepares necessary evidence; it does not certify a clock from headers alone.

- H1: consult applicable FITS/Astropy references and define a contract distinguishing complete-field presence, declarative consistency, standard default, instrumental evidence and applicability to old archives.
- H2: add `gar time-evidence`, read headers of every HDU from copies only, without pixels; check local boundaries, links, SHA-256 of copies and workset before/after, new outputs and valid indices/provenance.
- H3: preserve time cards and software/firmware clues with comments and duplicates: start/middle/end/creation dates, numerical coordinates, origin/scale/unit, declared durations and errors. A PROGRAM/CREATOR value does not prove exact firmware; absence is confirmed only in examined local headers.
- H4: diagnose supported dates, conflicts and naive calendar intervals, without converting to UTC/JD/BJD or inventing a mid-exposure time. Distinguish exposure duration, elapsed time and stack; every written uncertainty remains a declaration, never an independent measurement.
- H5: produce a JSON/CSV/Markdown/SVG dossier and evidence template to complete, without automatic measurement ingestion or approval. Time/export statuses remain false and actual accuracy unknown; code 2 after dossier produced, code 1 if impossible.
- H6: write an illustrated protocol: independent traceable time reference, exposure start/end, offset/drift/jitter, duration, uncertainties and dependencies, repetitions/configurations, criteria fixed before trial and requirements for linking to old archives. A future measurement does not retroactively certify these archives.
- H7: synthetic tests of dates, duplicates, scales/units/errors and durations, frame/stack/extension distinctions, integrity, rejected paths, absence of network/pixels and continued qualification refusal even with rich headers; public synthetic or conceptual illustrations only.
- H8: run the dossier on the four local copies, inspect private products, verify hashes and reproducibility; record established/unknown elements without publishing real data.
- H9: update illustrated tutorial, README, installation, contracts, validation and sources; check version, dependencies and privacy, commit implementation and publish only code/documentation/synthetic examples on GitHub.

Availability of a preparation dossier does not complete time qualification. Without independent evidence applicable to firmware, mode and observation epoch, `time_validated`, `exposure_reference_verified` and `scientific_time_export_allowed` remain false; `clock_accuracy_seconds` and `mid_exposure_utc` remain unknown.

Implementation **0.9.0a1**, prior plan **`a157beb`**:

- H1/H2 — done: preparation contract, FITS/Astropy references and reading only copy headers, without pixels or historical-source access.
- H3/H4 — done: complete selected fields, comments/duplicates, statuses and limits; naive calendar differences separated from physical times, no invented conversion or accuracy.
- H5/H6 — done: six private products and non-ingested template, eight requirements and illustrated protocol for a future trial; historical linkage separate, no instrumental trial performed.
- H7 — done: 26 new cases, 223 tests, synthetic/conceptual examples and figures inspected; even rich declarations do not qualify time.
- H8 — done: dossier produced on four local copies, workset and copies unchanged; no independent evidence supplied to this analysis, real-data reports private.
- H9 — delivered in the implementation commit: tutorial, contracts and Markdown updated, installation and privacy checked, publication of code and synthetic/conceptual illustrations only.

Moving to instrumental qualification requires a separate campaign and reviewed evidence. This batch completes neither qualification of old archives nor suitability for scientific submission.

## Preparation batch 10 — operational sheet for a future timing campaign

Plan dated 16 November 2026, to commit before implementation. Software dossier 0.9 is already delivered; do not repeat the audit or invent a measurement. Extend preparation through documents and trial templates, without changing analysis code. Only the already produced local timing dossier and working copies of these templates will be used; no USB access, analysis network or instrumental acquisition.

- CTP1: collect reference resources and firmware/application versions, if available. Unsupplied information explicitly remains to be confirmed; no equipment or configuration assumed, no purchase recommendation.
- CTP2: deliver a decision sheet before trial: use/tolerance, independent reference and uncertainty, event-based method, configurations, exclusions, session duration, responsible person and review. Distinguish “complete sheet” from qualification or automated authorization.
- CTP3: supply empty public templates for configuration, planned blocks, measurement log, uncertainty budget and review. Proposed 3 blocks of 10 repetitions to adapt before trial; no real-result row or fictitiously measured row.
- CTP4: prepare a private working dossier from the local timing report, preserving its hash and unknowns. Do not reopen FITS or consult their sources; do not ingest a template as evidence in `gar time-evidence`.
- CTP5: illustrate the procedure in the tutorial, update protocol/contract/README and relevant Markdown; check template structure, block consistency, links, images and privacy. The 223 tests remain the result of application batch 0.9, without a new instrumental result.
- CTP6: commit public documents and templates, publish on GitHub and verify remote commit; private dossier, equipment information and configuration answers are not published.

Intended deliverable: a campaign ready to be filled in and reviewed, not an executed trial. Without documented reference, versions, tolerance and review, campaign startup remains the operator's decision. Old archives remain unqualified in time.

Prior plan **`0ad755c`**. CTP1: unsupplied information kept to be confirmed, without equipment assumptions. CTP2/CTP3: decision sheet and five public templates created, proposed blocks without measurements. CTP4: private dossier prepared from existing local report, hash preserved; no FITS reopened. CTP5/CTP6 delivered in the documentation commit: illustrated tutorial and Markdown, template/link/privacy checks, then verified remote publication. No application change or instrumental trial; the 223 tests remain batch 0.9's result.

## Work batch 11 — fully synthetic moving-object prototype and beginner pathway

Plan dated 17 November 2026, to commit before code and evaluation. Instrumental time qualification remains open; this research batch uses only local synthetic FITS, single-plane and already in a common coordinate system, with known synthetic relative times. No USB access or real data, no celestial speed or scientific submission.

- M1: define explicit synthetic manifest, hashes and increasing relative times; `gar moving-synthetic` command, inputs/outputs in `local/`, without links, overwriting or network and with files preserved before/after. Require synthetic declaration and a FITS marker; this does not prove the origin of an arbitrarily relabelled file.
- M2: produce 18 sequences (six scenarios × seeds 17, 23, 41), eight 256×256 images at a synthetic cadence of 10 s, background 100 ADU and Gaussian noise sigma 2, Gaussian PSF sigma 1,3 pixel. Scenarios: two bright isolated moving objects, no-moving-object control with defects, moving object absent in two images, faint and very slow moving objects, passage near a star, common registration defects up to 0,35 pixel. Isolated nominal and difficult cases explicitly separated.
- M3: freeze DAO detection before measurement (5 robust sigmas, FWHM 3 pixels, separation 5 pixels, margin 8 pixels, saturation 65 000 ADU). Remove sources present within 2 pixels in at least half the images; document risk of removing slow moving objects or those near stars.
- M4: associate remaining detections without consulting injected truth: straight-line motion hypotheses between images one or two steps apart, synthetic speed from 0,1 to 1,5 pixel/s, neighbour at most 1,5 pixel per image, at least five images and coverage of 40 s of synthetic time; linear fit, RMS ≤0,75 pixel and P95 ≤1,5 pixel. Unique associations per image, deterministic deduplication by detection overlap; preserve confusion and radius-selection limits.
- M5: load truth only after freezing candidates; one-to-one matching to an injection on at least five visible points, position error RMS ≤1 pixel and velocity-vector error ≤0,05 pixel/s. Report recovered/missed injections, false candidates, false positives per synthetic image/area/duration, position and velocity errors, separately per scenario/seed. No tuning on evaluation results.
- M6: preregistered exploratory criteria for nominal and absence cases: recover all six nominal and three intermittent moving objects, zero false candidate on the three no-moving-object controls; position P95 ≤0,75 pixel and velocity-vector error ≤0,03 pixel/s on recovered objects in these cases. Faint/slow, blending and registration-defect scenarios: descriptive sensitivity results, never hidden or presented as established. Insufficiency remains a result; every new trial must be separate.
- M7: synthetic tests of association, known coordinates and speeds, absence of truth leakage, controls/defects, missing counts, invalid inputs, integrity and network forbidden; plots and animation from synthetic pixels, without changing FITS. No performance certification on the real Seestar.
- M8: produce JSON/CSV/Markdown/SVG reports and actually calculated PNG/GIF example, examine failures, check reproducibility and installation; keep all products under `local/` except selected public synthetic illustrations.
- M9: add a “start from zero” teaching pathway for a 10-year-old child: explained words, short steps, copyable commands, expected results, captioned images and troubleshooting. Allow retrieving code, installing/rebuilding the complete application and reproducing every module on synthetic data; keep technical details in the reference tutorial. Check the reproduction chain, update README/INSTALL/contracts/validation/sources.
- M10: privacy review, implementation commit and verified GitHub publication. This batch's new USB-access prohibition takes precedence over earlier read authorization; no private data, real firmware value or operator configuration published.

The beginner pathway includes images at every major step (explicitly conceptual diagrams, synthetic plots and animation). It describes rebuilding from public source code, without claiming a portable package, discovery or qualified clock exists. This prototype's criteria are not an MPC standard and do not close scientific phase 2.

Implementation **0.10.0a1**, prior plan **`a072ff1`**:

- M1/M3/M4 — done: engine on synthetic copies, hashes, detection and stationary filtering, preregistered trajectories and limits; no USB access or real observation.
- M2/M5/M6 — done: suite of 18 sequences and truth separated after candidate freezing; six nominal and three intermittent objects recovered, zero false candidate on controls. Total 16/21 injections recovered, five faint/slow misses preserved; criteria unchanged. Control corrected for independent flashes, initial trial preserved.
- M7/M8 — done: 18 new cases, 241 tests; calculated reports and PNG/GIF, eight-image animation inspected, optional plotting tools separated from engine. Absence of guarantees for real data made explicit.
- M9 — done: complete illustrated beginner pathway, glossary, installation, source code, missions for every module and troubleshooting; 24 mission commands checked on new synthetic folders. Contracts and reference tutorial preserve technical details; no user test with a child claimed.
- M8/M9 verification from a clean copy — done: explicit creation of working folder added before tests, absent from first pathway; 241 tests and 24 mission commands succeeded in a new independent installation, consistent dependencies, figures and GIF reproduced.
- M10 — delivered with the implementation commit: installation/rebuilding, reproducibility, privacy and documentation checked, then GitHub publication of public files only; private data and reports unchanged.

Clock qualification and detection performance on the real Seestar remain open. This batch prepares the algorithm on controlled cases and learning to use the application, without certifying archives.

## Work batch 12 — limits of the frozen detector, independent synthetic set

Plan dated 17 November 2026: **commit and publish this plan on GitHub before coding**, then verify the remote commit. Test engine 0.10 without adjusting its thresholds, filtering or evaluation after results. Seeds 101, 211, 307, 401 and 503 are new relative to batch 11; they are used once per condition, without selecting the best realizations. The same fields and noise per seed make comparisons paired; cells therefore are not independent trials. This batch tests limited generalization of the same synthetic model, not independent validation by another team or on the Seestar.

- LDM1: freeze protocol, four batches, their parameters and engine hashes before generation. SHA-256 hashes of UTF-8 text with LF line endings: `src/gar/moving.py` = `f492032e0188310484faaf372db4c96597fd7910ecd3821629edb8365f27be67`; `src/gar/moving_reports.py` = `b3b543591ad7cbe35dd0c08a92a8aee67b89888a1488f6b80fdbb354a0b6be0c`. Verify these hashes before every run; any detector evolution requires a new plan and trial.
- LDM2: make **120 sequences / 960 images**, in four manifests of fewer than 64 sequences: brightness/speed grid (60), noise (20), geometry (30), controls (10). Eight 256×256 images, synthetic times 0 to 70 s in 10 s steps, background 100 ADU, Gaussian PSF sigma 1,3 pixel and 40 fixed stars in the initial coordinate system. One moving-object injection per sequence except controls, initial path `(50 + vitesse × temps, 85)`; stars at least 14 pixels from the maximum 84-pixel path. No Bayer, calibrated photon noise or exposure blur added in this batch.
- LDM3: grid of 12 conditions = peaks of 12, 30, 120 ADU above background × horizontal synthetic speeds of 0,03; 0,15; 0,5; 1,2 pixel/s, noise sigma 2. Noise sweep: sigma 2, 4, 8, 16 ADU at peak 30 and speed 0,5. Do not call peak/noise ratio a photometric signal-to-noise ratio or magnitude; preserve all 110 injections, including those outside the search range.
- LDM4: six geometric conditions at peak 120, speed 0,5, noise sigma 2: aligned reference; horizontal drift 0,05 then 0,15 pixel/s; total rotation 0,5 then 2 degrees around `(127,5 ; 127,5)`; combined drift 0,15 and rotation 2 degrees. Analytically transform all star and moving-object centres, without resampling pixels. **Unaligned cases deliberately violate the prototype's assumption**: present them separately as stress cases, without claiming registration is run. Truth = positions in each image; reference velocity = slope of the best linear fit to these exact positions. Rotation can make this model imperfect; do not automatically attribute every failure to the detector alone.
- LDM5: controls without moving objects, five seeds each: stars/noise only; stars/noise with two persistent hot pixels, one point flash at an independent position per image and a streak present in two images only. Count every candidate unmatched to injections as a false candidate for this exercise, including stars carried by geometry; a false candidate can be a real star in the synthetic image, not a pixel invented by the detector.
- LDM6: run the frozen engine, build candidates before reading truth, preserve native reports and their limits. Their 18-sequence suite verdict remains false on these different batches; the limits report must be explicitly **descriptive**, without an overall scientific-success verdict. For each condition/seed report recovered, missed, false candidates, position/velocity errors on matches, rates per image, megapixel-image and synthetic hour; present `x/5`, without interpolating a detection boundary or promising a universal probability from five repetitions. Keep interrupted sub-batches visible and refuse to aggregate them as complete.
- LDM7: preserve FITS, manifest, truth, protocol and report hashes before/after; new destinations under `local/`, links/junctions and overwriting rejected, no analysis-network query. Targeted tests of known geometry, truth separation, frozen-engine checking, completeness/aggregation and integrity; then run the appropriate software suite. Archives remain intact. USB authorization is read only, but this synthetic batch needs no external-storage access.
- LDM8: produce brightness/speed map, noise plot, geometric false-candidate report and comparative animation from actual synthetic pixels and frozen reports. Illustrate in `docs/TUTORIEL.md` and the ages-10-and-up pathway: simple questions, explained words, copyable commands, expected results, preserved errors and limits. Distinguish calculated plots, synthetic data and any diagrams; no fake screenshot.
- LDM9: check reproducibility, teaching commands, figures and privacy; update README, contracts, validation and other relevant Markdown. Implementation commit, then verified GitHub publication. Only code, protocol and selected synthetic illustrations published, without FITS or private reports. Decide the next batch from observed limits, without retroactively changing these trials.

Deliverable: a descriptive map of the **unchanged engine's** limits, with all failures and false candidates visible. The real clock, absolute error budget, photometry and scientific exports are not qualified by this batch. Software remains version 0.10.0a1 if only benchmark recipes and documentation change.

Batch 12 implementation, prior plan published **`6f3e6c5`**:

- LDM1–LDM5 — done: engine and native reports unchanged, hashes checked; 120 sequences, 960 images, 110 injections, five new seeds and frozen conditions respected. No USB access or real FITS.
- LDM6 — done: descriptive reports per condition/seed, no fabricated overall success. In the grid, 0/5 at speed 0,03 for every peak; at 12 ADU, only one moving object recovered from twenty injections. Noise sigma 8/16 prevents recovery at peak 30; unaligned drifts produce 200 false candidates, or 194 with rotation, over five sequences per condition. The ten controls give zero, without a universal guarantee.
- LDM7/LDM8 — done: 19 new cases, 260 tests passed; four PNGs and an eight-image GIF from synthetic pixels and measurements, framing corrected then inspected. Detailed protocol and illustrated mission for ages 10 and up, without a new dependency or engine change.
- LDM9 — done: reproduction from committed code `615712e` without tracked changes, in new folders: 960 images identical by hash, four native reports and metrics identical, five public figures identical; 27 teaching commands succeeded. The drift's 200 false candidates were matched to the 40 stars in each of five controls. Privacy and documentation checked; GitHub publication of public files only with the final commit, then remote verification. Synthetic trials and reports remain local.

The observed geometric limit motivates a separate next batch, “registration then search”, on synthetic data with held-out checks, to plan before implementation. No detector tuning is performed in this measurement batch.

## Work batch 13 — position registration, then synthetic moving-object search

Plan dated 17 November 2026: **commit, publish on GitHub and verify the plan before coding**. Connect existing rigid-registration and moving-object search functions in a separate experimental recipe. No threshold change, FITS pixel transformation or qualified real WCS/time. Application remains 0.10.0a1 if only examples/tests/documents change.

- RDM1: freeze existing sources (UTF-8 text, LF line endings): `registration.py` SHA-256 `23828292730f324a4a06ba5b247187fd21aa1eeb01bd8e4dfda90c46d3d709da`, `moving.py` `f492032e0188310484faaf372db4c96597fd7910ecd3821629edb8365f27be67`, `moving_reports.py` `b3b543591ad7cbe35dd0c08a92a8aee67b89888a1488f6b80fdbb354a0b6be0c`. Check these hashes before/after every trial; any engine evolution needs another plan. Keep the same dependencies.
- RDM2: generate **40 sequences / 320 images**: eight conditions × five new seeds 607, 701, 809, 907, 1009. Eight 256×256 images at synthetic seconds 0, 10, …, 70; background 100 ADU, Gaussian noise sigma 2, PSF sigma 1,3 pixel; 80 stars with peaks 500–1 500 ADU, initial centres between 25 and 231, separation ≥10 pixels and distance ≥14 pixels from the moving-object path. Moving object with peak 120, initial position `(50 ; 85)`, velocity `(0,5 ; 0,2)` pixel/s, except controls without moving objects. Same stars/noise per seed to compare conditions; no statistical independence claimed between cells. No Bayer, exposure blur or calibrated S50 model.
- RDM3: main conditions aligned, horizontal drift 0,15 pixel/s, total rotation 2 degrees, combination of both; descriptive total rotation 8 degrees; controls without moving objects with drift, then drift+rotation 2 degrees; negative control with only 12 stars and drift+rotation 2 degrees. Rotation around `(127,5 ; 127,5)`, then translation, applied to exact centres during generation. Keep every trial, without choosing successful seeds.
- RDM4: take the first image as a frozen measured reference frame. For each of the other seven, use `registration.detect`, then `register_points`, with their 25 % check split before hypotheses/fitting. These checks are held out per frame, not an independent set of stellar identities across the whole series; the shared measured reference carries correlated errors. Preserve counts, coverage, residuals, matches and refusals. No known motion or injected truth supplied to fitting. Moving objects are not removed from stellar lists using known answers; matches and limits remain those of the existing engine.
- RDM5: detect sources once per image with `moving.detect_sources`. Before branch: stationary filtering, then trajectories in raw coordinates. After branch: apply estimated rotation/translation to the same detections, retain overlap with native margin of 8 pixels, then the same filtering/association. Never resample or rewrite FITS. If a single frame model is refused, block the after branch for that whole sequence; do not quietly remove images or substitute an exact/identity transformation. A blocked branch is unavailable, not zero false candidates or success.
- RDM6: build **all** models and candidates before reading truth coordinates. Then evaluate one-to-one with the same `evaluate_tracks` criteria: transformed raw truth and its linear slope for before; initial positions in the reference frame for after. Compare recovered/missed, false candidates, track residuals, position/velocity errors and rates per synthetic image/area/time. Count unavailable branches separately; preserve failures outside thresholds and results conditional on matches. Rotations can curve the raw path; do not confuse model failure with absence of a source.
- RDM7: exploratory criteria fixed before measurement, without adjustment: all 20 main sequences must have their seven models accepted, recover their 20 moving objects after registration, without a false candidate afterward; overall P95 position error ≤0,3 pixel and maximum velocity-vector error ≤0,02 pixel/s on these matches. For ten controls, models accepted and zero candidates afterward. In main drift and combined conditions, reduce total false candidates by at least 90 % if the before total is nonzero; otherwise reduction undefined, without invented success. All five negatives must block the after branch; rotation 8 degrees descriptive, without a requirement added after results. An unmet criterion remains published as such and does not permit threshold tuning.
- RDM8: new inputs and outputs under `local/`, without links/junctions, hashes of FITS/manifest/truth/plan and engines before/after. No analysis network or USB access needed; USB authorization remains exclusively read only, without writing, moving or deletion. Test known geometry, held-out checks, blocking, absence of truth leakage, before/after comparability, integrity and partial campaigns; run the relevant suite and reproduce the batch from committed code.
- RDM9: produce JSON/CSV/Markdown, before/after reports and synthetic animation (combined condition, seed 607 fixed in advance). Show the same unchanged pixel background with positions projected into the first image's coordinate system; label this drawing as a coordinate overlay, not a registered image. Add an illustrated mission for ages 10 and up and detailed tutorial procedure, update relevant Markdown. Check images, commands, results and privacy; commit, publish on GitHub and verify remote commit, without FITS or local reports.

Deliverable: traceable before/after comparison of **coordinate registration**, including useful refusals, on a new synthetic set. Detector faint/slow difficulties, instrumental time qualification, absolute celestial budget and exports remain separate work.

Batch 13 implementation, prior plan published **`286af43`**:

- RDM1–RDM6 — done: three frozen sources unchanged, 40 sequences / 320 images and 30 injections under planned conditions. Same native positions before/after, checks held out per frame, after branch blocked on any refused model; truth read only after every model and candidate. No real FITS, USB access or resampling.
- RDM7 — overall negative result preserved: 15/20 main sequences available after, their 15 moving objects recovered without a false candidate; five main sequences refused for checks in three quadrants. Conditional main P95 ≈0,0761 pixel, maximum vector error ≈0,000895 synthetic pixel/s. Ten controls accepted without a candidate afterward, five negatives blocked. The seven comparable main drift/combined sequences give 557 → 0 false candidates and seven moving objects preserved; overall reduction over the ten planned sequences is undefined. No threshold changed; expected analysis code 2.
- RDM8/RDM9 — completed: 17 new cases, 277 tests passed; four PNGs and a coordinate GIF on a fixed background, with explicit refusals and paired comparisons. Ages-10-and-up mission and detailed protocol, Markdown updated, same application 0.10.0a1 and dependencies.
- Final verification — done from commit `6235af5` without tracked changes: 30 teaching commands completed with expected codes, including analysis code 2; 320 regenerated images identical by hash, 40 frozen reports and identical models/candidates, same report with false overall criteria and five identical figures. Privacy and links checked; GitHub publication of public files only with the final documentation commit, then remote check. Data and reports remain local.

Next topic identified: selection of better distributed checks, in another preregistered batch with a new set, without relaxing spatial requirements or turning this trial's refusals into retroactive successes.

## Work batch 14 — hold out spatially distributed checks

Plan dated 17 November 2026: **commit, publish and verify this plan on GitHub before code**. Compare old and spatial partitions in a separate research recipe, without changing frozen engines or batch 13 conclusions. Registration quality criteria and moving-object detector remain unchanged. No USB access needed; its authorization remains strictly read only. All computation data are local synthetic files.

- ECS1: preserve `src/gar/registration.py`, `moving.py`, `moving_reports.py` with batch 13 hashes, and freeze `examples/moving_registration.py` (SHA-256 of UTF-8/LF text `c1f35892be3af3ecdaed09ec88bdcb5f7c7cc24ba69ec5d5b69ab98407f3870f`). Reuse existing detection, triangles, rigid fitting, matches, criteria and search. Add the spatial method to experimental examples, without replacing `gar register` behaviour or changing version 0.10.0a1.
- ECS2: before any matching/hypothesis/fitting, select exactly `max(1, floor(N/4))` checks from frame detections. Sort detections into intersections of four quadrants and nine 3×3 cells, using their measured coordinates. Shuffle indices within each compartment with fixed seed 20261116; cycle through quadrants in lexicographic `(qy,qx)` top/bottom coordinate order and, within each, lexicographic `(cy,cx)` cells, taking a point from the next nonempty compartment. Exhaust compartments without reusing a point; sort chosen indices, reserve others for fitting. No truth, residual or known transformation in selection; no new partition tried after refusal. Checks remain held out per frame, without claiming overall independence of stellar identities or the common reference.
- ECS3: new set of **50 sequences / 400 images**, five seeds 1103, 1201, 1301, 1409, 1511. Reuse batch 13's eight conditions and pixel/moving-object parameters (including 12 stars), with 80 stars separated by 10 pixels in ordinary fields, then two negatives without moving objects: 80 stars with truly empty lower-left quadrant (exclude any centre with x<150 and y<150), and 40 stars confined to strip y=110…145. Both have drift 0,15 pixel/s and total rotation 2 degrees. Limit generation to 100 000 centre proposals per sequence and explicitly stop if placement is impossible. The same fields/noise per seed are paired between conditions, without claiming statistical independence between cells. Preserve every realization.
- ECS4: same pixels, same measured first-image reference, same native and stellar detections for both methods. Compare historical and spatial partitions for each of the next seven frames, then search the same transformed detections if all models are accepted. Refused branches unavailable, without exact/identity fallback transformation or frame removal. Build all models and candidates for both methods before reading truth answers. No FITS changed or resampled, no threshold lowered.
- ECS5: report per method/condition/seed selected and matched checks, indices, cells/quadrants, residuals, counts, availability, recovered/missed moving objects, false candidates and errors on matches. Compare the same sequences when both branches are available; also publish refusal→acceptance, acceptance→refusal transitions and unavailable cases. A truly empty quadrant or narrow strip must not become success through fabricated checks or relaxed coverage.
- ECS6: exploratory spatial-method criteria fixed before results: 20 main sequences available, their 20 moving objects recovered, zero false candidates afterward, overall position P95 ≤0,3 pixel and maximum velocity-vector error ≤0,02 pixel/s; ten controls accepted without a candidate; all fifteen negatives (12 stars, empty quadrant, narrow strip) blocked. On main sequences accepted by the old method, lose no recovered moving object and add no false candidate in the same sequences available on both sides. Rotation 8 degrees descriptive. Preserve failure of these criteria without later tuning.
- ECS7: tests of deterministic selection, uniqueness/complement of sets, coverage and genuine gaps, selection before fitting, model invariance to perturbed checks with frozen partition, same detection for both methods, preserved refusals, absence of truth leakage, integrity and new local outputs. Run the appropriate suite and reproduce set, models/candidates, metrics and figures from committed code. Partial reports visible, no fabricated complete report after interruption.
- ECS8: synthetic illustrations of partition, availability and comparison, plus animation of per-frame checks on synthetic pixels (combined condition, seed 1103 fixed in this plan). Document commands, codes, results and limits in the tutorial and an ages-10-and-up mission; update relevant Markdown. Privacy review, commit, GitHub publication and remote-commit verification; data and reports under `local/`.
- ECS9: concretely address the move to Seestar images in a preparation document: uses already possible on local copies, exploratory trial/scientific measurement distinction, current sample too short, need for a compatible series and explicit Bayer/coordinate/time-processing adaptation. Consult only existing local manifests and documents, without opening real FITS or the drive. Propose the **next batch** as a feasibility review of this series and preparation for a real-data trial if conditions are met, without an invented date or promised time qualification. Do not relabel real observations as synthetic or start their detection in this batch.

The deliverable is a limited comparison of check strategies, with genuine negatives. Seestar archives are already used for some diagnostics; a real-data exploratory search needs a suitable series and separate module, then scientific uses require appropriate time evidence and error budgets.

Batch 14 implementation, prior plan published **`bbe9776`**:

- ECS1–ECS5 — done: historical sources unchanged; quadrant/cell research partition held out before fitting, 50 sequences / 400 images / 30 injections, same detections for both methods and truth read after every model/candidate. Checks and criteria unchanged, refusals preserved, no FITS change or USB access.
- ECS6 — exploratory criteria satisfied on the new set: main sequences 17/20 historical and 20/20 spatial on the same images, twenty moving objects recovered without a false candidate; P95 ≈0,0776 pixel, maximum vector error ≈0,00110 synthetic pixel/s. Ten controls accepted without a candidate and fifteen negatives blocked; no regression on the seventeen comparable main sequences. The old batch remains at 15/20 on its old seeds, without rewriting.
- ECS7/ECS8 — done: twenty new cases, 297 tests passed; illustrations of partition, availability and genuine gaps, check GIF and conceptual diagram of the Seestar transition. A sequence connection in the negative-case drawing was corrected after inspection, without changing results. Ages-10-and-up mission, protocol and Markdown updated, same dependencies and application 0.10.0a1.
- ECS9 — done: real-data transition document, already available uses, current-sample limits and two proposed steps (prepare a compatible series, then exploratory pilot). Only the existing local manifest and documents were consulted for this preparation, without real FITS or USB. Proposed next batch: feasibility review of the real series and pilot preparation according to available copies; no invented date.
- Final verification — done from `74b57b0` without tracked changes: 33 teaching commands with expected codes, 400 regenerated images identical by hash, fifty frozen reports from both methods, identical models/candidates and report, five identical illustrations including the conceptual diagram. Old code 2 and new code 0 preserved; privacy and links checked. GitHub publication of public files only with the final documentation commit, then remote verification; data and reports remain under `local/`.

## Work batch 15 — prepare at least eight real Seestar frames

Plan dated 17 November 2026: **commit, publish and verify this plan before code and copying**. Prepare eight successive individual frames, without yet starting moving-object search, scientific registration or time qualification. The user authorizes reading Seestar storage for copies; no writing, cache/report creation, modification, deletion or moving on it. All new products remain under the project's `local/`. Historical sources and frozen tools unchanged; application version remains 0.10.0a1 if only examples/tests/documents are added.

- SPR1: use only the existing local manifest to group sessions with `group_sessions` (threshold 1 800 s), without new archive traversal. The local report indicates groups containing at least eight frames; this finding implies neither physical availability nor scientific quality. Do not publish paths, dates, coordinates, observation filenames or real-data reports.
- SPR2: add an offline planning recipe: among same-configuration groups, keep primary 2D candidates, at least eight distinct files/hashes, strictly increasing declared timestamps and consecutive gaps ≤30 s in the selected block. Choose the eligible group with most members (ties by identifier), then the first chronological eight-frame block meeting criteria. No choice based on appearance, pixels or object detection. Requested count configurable from 8 to 64, eight for this batch's pilot. Record candidate groups, rules, reasons and selection, including insufficient data.
- SPR3: require an explicitly supplied source root in the private plan, without automatically opening the historical root. Planning probes no source, follows no external path and rejects dangerous relative paths, parent traversal, output links and overwriting. After plan publication, check explicit binding to volume/storage, then only selected files, without recursive drive traversal. If storage or files are absent/different, preserve that finding and prepare independent steps without claiming copying occurred.
- SPR4: reuse `gar workset` for explicit selection and streaming copy from `rb` to new local `xb` files. Compare historical hashes, sources before/after, copies before/after header collection, source size and modification date; preserve partial outputs on failure, without cleaning storage. No stack association assumed; the series' first frame will only be a candidate reference for a future trial.
- SPR5: then audit **only local copies**: eight distinct files, workset/plan and primary-HDU integrity, same dimensions and observed configuration (instrument, target, filter, gain, mode, Bayer, BITPIX/BSCALE/BZERO), declared dates and durations consistent with selection. Record unknowns, unqualified time, Bayer/mono/RGB and WCS axes present/absent; do not substitute an assumption for absent information. Check pixel reading, shape, finite values and descriptive counts ≥65 000, without calling these counts calibrated instrumental saturation.
- SPR6: produce a private JSON/CSV/Markdown preparation dossier and local series preview, without FITS writing. Preview uses a 2×2 mean for grayscale display, stretch fixed from the first frame, without scientific calibration or demosaicing; preserve originals/copies intact and quality differences visible. “Copies prepared” status is neither a star-validated common field, moving-object candidate, qualified time nor qualified scientific measurement. Real images and previews remain private; public synthetic illustrations and diagrams clearly labelled.
- SPR7: public synthetic tests of deterministic chronological selection, incompatible groups, duplicates, dates/gaps, fewer than eight, changed source, dangerous paths, absence of source access during plan/audit, copy and header integrity, read-only access and incomplete reports. Public twelve-frame synthetic example to reproduce plan→copy→audit→preview with the same commands. Check the chain from committed code and run relevant tests; distinguish software tests and real pilot state.
- SPR8: illustrated ages-10-and-up tutorial (words, commands, results, refusals and limits), detailed protocol, README/INSTALL/validation/data and relevant Markdown updated. Public-file review, commit, GitHub publication and remote verification; no real archive or report published. Privately document prepared count and technical state; public communication describes functionality and status without exposing observations.

Deliverable: a verified local series of at least eight frames if sources match, with an honest preparation dossier and processing limits. The next batch may explicitly adapt real-data exploratory detection to this series' pixels/times; never relabel Seestar files with synthetic markers or times.

### Authorized addendum — real images distributed under CC0

Explicit maintainer authorization received during this batch on 17 November 2026: publish these private images as documentation examples under “Creative Commons Public Domain”. Use **CC0 1.0 Universal**, Creative Commons' public-domain dedication tool for one's own works. This authorization is a precise exception to the public-synthetic-illustrations rule; it does not make paths, complete headers, terrestrial coordinates, reports or FITS archives public.

- SPR9: commit and publish this addendum before distribution code. Prepare two public PNGs from authorized local copies: eight-frame montage and first-frame rendering, neutral titles, 2×2 mean and common display stretch, without changing FITS. Remove all inherited image metadata; transmit no FITS header or private identifier. Celestial pixels themselves are authorized for distribution; do not present them as anonymous or synthetic.
- SPR10: place both images in a dedicated public directory, with exact file list and CC0 1.0 notice, links to Creative Commons summary and legal text, authorized provenance and transformation description. Project code and documentation retain GPL terms except this exception for explicitly listed images. Check PNGs, metadata, before/after copy hashes, text and licence separation; update teaching tutorial, data policy and relevant Markdown, publish on GitHub and check remote commit.

Batch 15 implementation, prior plans published **`594c19e`** and **`ae07304`**:

- SPR1–SPR4 — done: deterministic selection of a first eligible eight-frame block from the local manifest, explicitly bound source root, source accessible on removable storage, then copying only those eight files. Historical/source-before/copy/source-after hashes agree, source size/modification date checked. Writes are local only; no new recursive traversal, rewritten source file, cache/report/folder created on storage.
- SPR5/SPR6 — done: audit on local copies only, eight distinct 2D primaries, matching observed configuration, readable finite pixels; private dossier and preview produced. `copies_prepared` true, but stellar registration, moving-object search, time and scientific validation remain false. No real data relabelled synthetic.
- SPR7/SPR8 — done: 19 entirely synthetic new tests, 316 tests passed; six exercise commands with twelve invented frames produce eight copies and synthetic preview. Ages-10-and-up tutorial and Markdown updated. Earlier steps keep their documented checks; reproduction of six additions from committed code before publication.
- SPR9/SPR10 — done: two authorized real PNGs prepared under CC0 1.0, montage and first frame, without PNG/EXIF metadata, with exact notice and image hashes. Exception documented in AGENTS, data policy and general notice; code/documentation outside listed images remain GPL. FITS, headers, coordinates, paths and reports are not published.
- Final verification — done from **`2e57d18`**, without tracked changes: six new synthetic commands succeeded in new folders, twelve images identical by hash, eight synthetic copies prepared. Real plan and audit identical, eight real copies intact, three public figures identical (one synthetic and two real CC0), real PNG metadata empty. No new USB access: source-volume opening and probing blocked during this check. The 33 old commands retain earlier evidence; they are not claimed rerun here. Licences, links and privacy reviewed before publication of public files only; remote-commit check after sending.

## Batch 16 — first exploratory moving-object pilot on the eight real copies

Plan dated 17 November 2026, to commit, publish and check on GitHub **before any code for this batch**. Authorization: run registration, then exploratory search on the local series prepared in batch 15, with illustrated ages-10-and-up tutorial and updated Markdown. No external-storage access needed: use only plan, workset, audit and eight copies already under `local/`. Preserve historical engines and protocols; the new analysis path is a separate experimental recipe, not relabelling observations as synthetic images.

- PRM1: freeze parameters below before real-data results. Verify input hashes, complete audit, eight to 64 distinct primary 2D copies, even dimensions and consistent configuration, finite pixels, declared Bayer GRBG/RGGB/GBRG/BGGR or explicitly chosen mono. Reject ambiguous, changed or nonlocal inputs, without consulting recorded source paths. Recheck headers/times against audit, not only trusting JSON status.
- PRM2: exploratory intensity path: 2×2 block means, without colour correction, flat/dark or qualified photometry; mask every block with a non-finite or ≥65 000 native pixel. Stellar detection through `registration.detect` on native pixels, spatial check `register_spatial` frozen before fitting; first frame as measured relative reference. Preserve seven models, held-out indices, matches, coverage and residuals. Existing criteria unchanged: at least 20 fitting and 10 check matches, check median ≤0,75 native pixel, P95 ≤1,5, at least six cells and four quadrants. A refused frame blocks the whole aligned search; remove no frame and invent no fallback transformation.
- PRM3: detect moving sources with `moving.detect_sources` on the 2×2 mean plane (5 sigma, FWHM 3 reduced pixels, margin 8, separation 5, limit 500 sources), then convert centres to native pixels through `2*x+0,5`. Transform positions through accepted models, without resampling pixels for measurements. Retain only points whose position lies in overlap of all frames with native margin 16 pixels; record exclusions. Reuse mathematical filtering/association functions, never the command reserved for synthetic manifests.
- PRM4: use only relative differences calculated from copies' declared dates, without correction or assumed mid-exposure time; preserve `clock_qualified: false`. Frozen native engine parameters: stationary removal within 2 pixels in at least half the frames; speed 0,1 to 1,5 native pixel per **declared** second, association 1,5 pixel, at least five frames and 40 declared seconds, RMS ≤0,75 and P95 ≤1,5 pixel, maximum 100 000 hypotheses without silent truncation. Explicitly rename inherited “synthetic” time fields in the real-data report; no physical speed, celestial position, object identification or certified submission.
- PRM5: produce a private JSON/CSV/Markdown report with progress, provenance and hashes, detections, models, candidates and blocking reasons. Distinguish completed search without candidates (`0`) and unavailable search (`2`), error/incompleteness (`1`). Every candidate remains to review, never a discovery. Visually examine candidates and surroundings if present; also preserve a result without candidates, without tuning thresholds on observations. Recheck copies at the end, including after drawings.
- PRM6: produce a private eight-real-frame GIF before/after alignment with common stretch, candidate markers if any and explicit artificial playback cadence. All interpolation serves display only, on in-memory derivatives; FITS and measured positions remain unchanged. If registration refused, show only raw blinking with reason, without displaying fictitious alignment. Add a readable check figure and thumbnails for possible candidates. Current CC0 exception covers two PNGs only: new real GIFs/reports remain local; the public tutorial illustrates this new path with synthetic images and may reuse the two already authorized real PNGs.
- PRM7: generate a new small eight-frame synthetic Bayer set, with drift/rotation and a known moving object, plus a no-moving-object control and insufficient-check case. Generation parameters independent of observations; truth separate, never read by analysis. Check nominal object recovery, zero control candidates, insufficient-case refusal, native/reduced conversion and transformation round trip, common domain, absence of truth leakage, inconsistent files/times, external-access guard, read-only access, integrity and partial reports. Keep failures visible and do not adjust after real-data results.
- PRM8: ages-10-and-up tutorial explaining alignment, check star, candidate and GIF/evidence distinction; copyable commands, expected results, refusals and limits. Update README, installation, real-data transition, series preparation, validation, data and relevant Markdown. Run relevant tests, then suite, reproduce new exercise and results/figures from a clean commit, review public files, publish on GitHub and check remote commit. Old exercises retain earlier evidence; do not claim to have rerun them all.

Expected deliverable: an honest first exploratory result on eight local copies, with a usable private animation for viewing the series, even if no moving object is found or registration blocks search. This batch qualifies neither real detection performance, clock, photometry nor absolute astrometry. Software remains version 0.10.0a1 if only experimental examples, tests and documents change.

Batch 16 implementation, prior plan published **`8f5a64b`**:

- PRM1–PRM5 — done: separate recipe, strict reaudit of eight copies and inputs; frozen engines and spatial partition, same criteria. Seven real-data models accepted, with 64 to 77 checks in nine cells and four quadrants, P95 approximately 0,69 to 1,09 native pixel. Search completed with **zero candidates**, no threshold changed after results. Declared times unqualified, no identity or discovery claimed; hashes intact and guards without external access, FITS writing or network connection.
- PRM6 — done: private real eight-frame GIF of raw and aligned display, artificial cadence 600 ms, plus check plot. Interpolation for display only; measurements by position transformation. No real candidate to illustrate or identify. The two previous CC0 PNGs remain the only published real renderings; three new entirely synthetic public figures.
- PRM7/PRM8 — done: new synthetic Bayer set, known object recovered, control without candidates, insufficient case blocked with `null` and code 2 preserved. Nineteen new tests, suite of 335 tests passed; ages-10-and-up tutorial, nine commands, GIF/thumbnails/checks and Markdown updated. A call correction in the synthetic generator preserved its partial trial; no engine adjusted to observations.
- Final verification — done from **`80ada2e`**, without tracked changes: **335 tests passed in 83,31 s**, nine new commands with expected codes (including 2 for refusal), eight nominal FITS identical by hash, synthetic models/positions/candidate and three public figures identical. Real pilot reproduced: seven models, same positions, zero candidates, three private figures identical including eight-frame GIF at 600 ms, eight copies intact and no attempted external access or FITS writing. The 39 earlier commands retain evidence without all being rerun. Review of 175 public files, 32 Markdown anchors and two unchanged CC0 PNGs without metadata; publication of public files only with documentation evidence, then remote-commit check.

## Batch 17 — distribute authorized real GIF and illustrations under CC0

On 17 November 2026, the maintainer explicitly reaffirms that real images may be published in the public domain and used as examples. This authorization covers the before/after GIF and pilot illustrations, beyond the initial two PNGs. Plan to commit and publish before distribution code; no new moving-object analysis, injection, USB reading or FITS change.

- DMR1: extend CC0 1.0 notice and current rules/documentation to exactly listed real files. Keep previous two PNGs and hashes; add real eight-frame GIF, its first view and check plot, from reproduced batch 16 pilot. Do not distribute logs, headers, positions, paths, dates or archives; expressly authorized pixels and plots are public.
- DMR2: add explicit `--public-cc0` mode to existing drawing, private by default. Neutral real CC0 titles, without “private”; no changed measurements, models or cadences. Render only from verified local copies and pilot report. Reject real CC0 mode on synthetic examples, keep all public tests synthetic. Clean PNG metadata and GIF metadata unnecessary for animation (preserve playback and loop parameters).
- DMR3: verify eight views, 600 ms per view, PNG without metadata, absence of paths/timestamps/headers in media and text, integrity of eight copies and report before/after, old PNGs unchanged, notice and new-media hashes. Visually reexamine titles and figures; recall zero candidates at planned thresholds, without discovered moving object or new scientific validation.
- DMR4: integrate real examples into ages-10-and-up tutorial and pilot document, clearly distinguish real GIF and synthetic exercise, explain raw/aligned, display interpolation and artificial cadence. Update README, licence notice, data policy, governance and relevant Markdown; appropriate tests, rendering reproduction from committed code, public review, commit, GitHub publication and remote check. Batch 16 results and old evidence remain preserved.

Batch 17 implementation, prior plan published **`5c662ae`**:

- DMR1/DMR2 — done: reaffirmed authorization recorded, notice extended to five exact media files; explicit `--public-cc0` mode, private by default, synthetic inputs rejected, real CC0 titles and cleaned metadata. No engine, measurement or application-version change.
- DMR3/DMR4 — done: three new real media files prepared and examined, eight-view GIF at 600 ms, two RGB PNGs without metadata, copies and report intact, old PNGs unchanged, no attempted external access or FITS writing. Three entirely synthetic new tests; **338 tests passed in 78,93 s**. Illustrated ages-10-and-up tutorial, notices and Markdown updated; zero candidates remains batch 16's result, without a new search.
- Final verification — done from **`305eeed`**, without tracked changes: three new CC0 media files regenerated identically, two previous PNGs unchanged, three default-private renderings identical to batch 16. Five notice hashes and 36 Markdown anchors checked, report and eight copies intact, no new search. CC0 rendering retains zero attempted external access or FITS writing. Review of 178 public files, separate logs, notices and privacy checked; publication with documentation evidence, then remote-commit check.

## Batch 18 — injections and recovery on the Seestar-copy background

Plan dated 17 November 2026, to commit and publish on **`codex/injections-seestar` before code**. Goal: descriptively measure what detection/association recovers in intensity derivatives of eight local frames, **conditional on already accepted frozen registration**. This is not end-to-end validation of registration, sensor, clock or universal real-world performance. Preserve the first natural zero-candidate result. No USB access or analysis network, no FITS writing; all derivatives and mixed reports remain under `local/`.

- IR1: freeze engines, spatial partition and pilot recipe (`run_seestar_pilot.py`, LF text hash `605504751a6bbc25ffd1134b4c55efcebf47baf31ce044b70c229f47c9553e08`). Check complete local report, eight-copy hashes and accepted models, preparation shapes/dates/configuration; exactly eight images with even native dimensions ≥512×512 and declared duration ≤120 s. Use frozen models to move between native and reference coordinates; no refitting based on additions.
- IR2: produce a no-addition control and **36 sequences with one injection each**: peaks 3, 6, 12 times noise sigma measured by the pilot in the first reduced image, native speeds 0,03 / 0,15 / 0,5 / 1,2 pixel per declared second, three fixed starts `(0,3L;0,3H)`, `(0,5L;0,5H)`, `(0,7L;0,7H)` and respective directions 30°, 150°, 270°. Same path to compare brightness; no location choice after viewing successes. Three fixed positions are neither three independent nights nor a universal detection probability.
- IR3: circular Gaussian injection of sigma **2,2 native pixels**, truncated at five sigma, added to 2×2 mean planes converted to float32; source centre calculated through inverse transformation at each declared time. This model simulates neither Bayer spectrum, additional photon noise, streaking during exposure nor calibrated instrumental PSF. Preserve original mask and confusion with stars, without moving an injection to make it visible. Require all eight positions and their surroundings to remain in every field with native margin 32 pixels; otherwise record unavailable, without redrawing. Write local `.npy` without pickle, never modified FITS; allow approximately 650 Mo for the real-data batch, plus reports/figures.
- IR4: separate **generation → analysis → scoring**. Generation writes derivatives, manifest and separate truth. Analysis receives no truth; it checks hashes, loads planes, applies the same frozen detector, native conversion, common field, stationary removal and association, then writes all individual candidates/reports and their hashes before any scoring. No `GARSYNTH` marker or invented time added to observations. A limit or refusal remains unavailable with `null`, not zero; interrupted batches retain progress and partial products.
- IR5: after freezing all analysis, read truth and match at most one candidate to the single injection: at least five shared points, position RMS ≤1 native pixel and velocity-vector error ≤0,05 pixel per declared second; deterministic tie-breaking by error, then identifier. Report recovered, missed among available cases, unavailable, errors on matches and **unmatched candidates**. On real backgrounds, unmatched does not automatically mean false positive; on the synthetic set without natural moving objects, they may count as false candidates. Compare the control to the natural pilot, without treating zero as sensitivity evidence.
- IR6: report per peak/speed over three planned positions, with available/missed/blocked counts and individual results preserved. No scientific-success threshold or new tuning on observations; case 0,03 is below the engine's speed bound and its misses must stay visible. Generate descriptive maps and an animation for **preselected** examples peak 3 and 12, speed 0,5, position 1, plus control if useful; clearly display “real background + artificial addition” or “entirely synthetic”. Truth circles serve drawing only after scoring, not search.
- IR7: new eight-frame synthetic background with drift/rotation, isolated stars outside three injection corridors, one hundred stars and invented noise; same commands on this background for the public pathway. Planned verification criteria: control without candidates, recovery of three bright injections at speed 0,5, no object recovered at speed 0,03; other conditions descriptive with misses preserved. Entirely synthetic tests: coordinates/inversion, amplitude/masks, absence of alteration, determinism, truth isolation, integrity/paths, refused models, limits, errors/incompleteness and unique matching; preserve protocol failure without adjusting to real-data results.
- IR8: illustrated ages-10-and-up tutorial: five new commands to make the synthetic background, generate, analyze, score and draw; explain artificial addition, control, miss and confusion, expected results, errors and limits. Publish synthetic figures and reuse five existing real CC0 media files; keep new derivatives/mixed animations, real-data positions and reports local. Aggregated public report without private paths, dates or coordinates. Update README, installation, validation, real-data transition, data and relevant Markdown.
- IR9: relevant tests, then full suite; reproduce new exercise, real-data batch and figures from clean committed code, eight-copy and frozen-source hashes before/after, privacy and link review. Publish branch, prepare concrete PR to `main`, verify content and available checks, then merge after validation according to accepted work; check remote commit. Old commands keep evidence without claiming a general rerun. Version remains 0.10.0a1 if only recipes, tests and documents change.

Batch 18 implementation, prior plan published **`9344495`**:

- IR1–IR5 — done: engines and pilot recipe frozen; eight copies and natural report intact, no model refitted, generation/analysis/scoring separate, 37 results frozen before reading truth. One control and 36 injections per background; zero attempted external access, FITS writing or analysis network on real-data batch. NumPy loading without pickle and mask/type/shape/hash checks.
- IR6 — descriptive result preserved: real background, **10/36 artificial additions recovered, 26 missed, zero unavailable and zero unmatched candidates**. Control exactly identical to natural pilot, zero candidates; no added discovery or changed threshold. Three nominal bright objects recovered, all too-slow cases remain missed; three paths are not independent observations. Derivatives and mixed figures kept local.
- IR7/IR8 — done: new entirely synthetic background, **12/36 recovered, 24 missed**, control without candidates; planned synthetic criteria satisfied. Nineteen new tests, **357 tests passed in 123,13 s**. Thumbnail display contrast improved after inspection, without measurement changes; drawing check rerun successfully. Five ages-10-and-up tutorial commands, three public synthetic figures and relevant Markdown updated; five real CC0 media files remain unchanged.
- IR9 — final verification done from **`7c663f7`**, without tracked changes: **357 tests in 123,13 s**, five commands with codes 0, same 296 derivatives and 37 individual reports per background, identical reports and three figures per background. Relative times checked against declared dates after review strengthening. Copies, natural pilot and five CC0 media files intact; zero attempted external access/FITS writing, 186 public files and 39 anchors checked. The 48 earlier commands retain evidence without all being rerun. Integration through [PR nº 1](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/1) to `main`, with internal review of 22 files and merge preserving plan/protocol commits. Tests run locally, no automatic GitHub check configured; no independent scientific qualification claimed. Remote check after integration.

## Batch 19 — diagnose misses without changing search

Plan dated 17 November 2026, to commit and publish on **`codex/diagnostic-manques` before code**. Read batch 18 frozen results: on real background, 10 additions recovered and 26 missed, including nine below minimum speed and 17 others to examine. No new detector, association, injection, registration or threshold tuning; no new image search. Use only already local copies, derivatives and reports, without USB access or analysis network.

- DM1: freeze engines, pilot and injection recipe (`injection_recovery.py`, LF text hash `7f0ed216d7822180f88e2f761ffe95968805946f9771cc8b03effa8c8d842b94`). Require complete score, consistent manifest/pilot report and frozen individual results; check links/hashes, those of truth, derivatives and copies. Read answers only after validating candidates and already completed scoring. Recheck recorded mathematical matching without rerunning detection or trajectories; preserve original counts and unavailable cases.
- DM2: follow already measured per-image positions: raw detections transformed into reference coordinates through frozen model, points in common field, then points retained after stationary filtering. Check filtered arrays are ordered subsets of previous arrays (numerical tolerance 10⁻⁹ pixel, without changing positions) and removed counts match. No `detect_sources`, `remove_stationary`, `find_tracks` or `process` call for diagnosis. Pixel data serve only later drawings.
- DM3: after-the-fact proximity diagnostic, with main radius **1,5 native pixel** (existing association radius) and context radius **3 pixels** (existing stellar radius), without changing engine thresholds. Preserve per step/image distance to nearest recorded point and support counts/durations; compare to required five images and 40 declared seconds. Proximity does not necessarily identify the injected point. Also record nearby sources in the no-addition control; they indicate possible confusion, not proof of astrophysical cause.
- DM4: descriptively classify 36 injections with evidence, then summarize misses only: recovered; unavailable; outside speed range or planned total duration; insufficient proximity support from detection stage; support lost at common field; support lost at stationary filtering; support retained without accepted track, internal cause unestablished. For in-domain misses, if limiting stage differs between radii 1,5 and 3, classify “ambiguous neighbourhood” and keep both findings. Nine speeds 0,03 are sufficient protocol exclusion, without hiding possible other losses. Do not turn absence of a nearby point into proof of insufficient brightness or a control source into confirmed confusion.
- DM5: private JSON/CSV/Markdown reports, per-injection table and per-image evidence, progress/incompleteness visible, before/after hashes. Preserve unknowns and ambiguities, no miss renamed success or astronomical candidate. Real-batch check criterion: reconcile 26 misses, nine outside speed and 17 others, without presuming their distribution. Recovery and candidate counts and old reports unchanged; diagnostics are neither new tracks nor demonstrated causes.
- DM6: readable category diagram and annotated eight-view thumbnails; choose first identifier in lexical order for each miss category, rule fixed before results, without choosing by appearance. Green: known added position after search; blue: retained nearby point; orange: removed nearby point; control source marked separately. Add three-stage presence matrix, captions and limits; interpolation for display only, artificial cadence 600 ms if animated. Entirely synthetic public figures, five existing CC0 media files reusable; new real-data mixed views/reports local, aggregated public report without private coordinates.
- DM7: entirely synthetic tests of known categories, count/duration, neighbourhoods/radii and ambiguities, speed exclusion, stationary removal, only possible confusion, inconsistent score, corrupt subsets, refusal of incomplete/changed/external inputs and absence of search-function calls. Reuse batch 18 synthetic background and results for the public pathway, without changing criteria or thresholds. Two new teaching commands: diagnose existing score, then draw; explain words, expected results and errors for ages 10 and up, with images and relevant Markdown updated.
- DM8: relevant tests, then suite; reproduce diagnosis and figures from clean commit on both local sets, without regenerating real-background injections. Review public files, licences, links and preservation of five CC0 media files; publish branch, open PR to `main`, internal review and available checks before merge, final remote check. The 53 earlier commands keep evidence without all being rerun. Application version and engines unchanged; no independent scientific qualification or universal performance claimed.

Batch 19 implementation, prior plan published **`b69ca08`**:

- DM1–DM5 — done: recipes and frozen sources unchanged, score/candidate validation before opening answers, tracking three arrays and common-field/filter counts without search or pixel-analysis calls. All 26 misses reconciled: nine outside speed; for 17 others, nine supports of zero images, four of two, three of three and one of four, at both radii. No extra support lost at common field or filter in these 17 cases; no control source recorded within three pixels, without proof of a single physical cause. Ten recoveries and zero natural candidates unchanged.
- DM6/DM7 — done: diagram and eight-view thumbnails, first identifier per category fixed by lexical rule. Three entirely synthetic public figures; real mixed views local and five CC0 media files unchanged. Twenty-four new synthetic tests passed, after isolating lists shared by two invented scenarios; common-field and filter count checks included. Full suite: **381 tests in 120,42 s**.
- DM8 — reproduction done from **`234c439`**, without tracked changes: two commands with codes 0, same diagnostics of 36 injections per background and same reports, three identical figures per background, scores/candidates/derivatives/copies and five CC0 media files intact. Zero diagnostic search/pixel-analysis calls, external/network access or FITS/NPY writing. Review of 193 public files and 43 anchors; integration through [PR nº 2](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/2) to `main`, with internal review of 20 files and merge preserving planning commit. Local tests; no automatic GitHub check configured. Remote check after integration. Engines and thresholds intact; no new real-background injection or general run of 53 old commands, no independent scientific qualification claimed.

## Batch 20 — trace internal detector decisions for the 17 misses

Autonomous assignment authorized on 17 November 2026: coordinator and three parallel subagents (diagnosis, verification, teaching). Plan and operating rules in AGENTS.md to commit and publish on `codex/trace-detecteur` before any code; check remote commit. Expected completion: descriptive evidence for 17 in-domain misses, checks on a new independent synthetic set, illustrated tutorial and checked GitHub publication. An internal cause may remain unknown; no obligation to turn misses into successes.

- TD1: keep hashes of `moving.py` engine, pilot, injection and batch 19 diagnostic; no change to these sources, parameters, application version, models, scores or candidates. Start from batch 18 complete scores and batch 19 diagnostic validated with hashes and 37 results frozen before reading answers. Eight existing copies and derivatives are the only real data: no USB access, analysis network, FITS/NPY writing or new real-background injection.
- TD2: separate trace recipe on local reduced planes, same non-finite/saturated pixel mask, same robust background/noise, Photutils 3.1.1 DAOStarFinder and unchanged parameters. Record version and hashes of library sources used; isolate access to this version's internal functions and reject incompatible versions. Rerun detector on each selected image, compare final positions with already frozen positions (serialization tolerance 10⁻⁹ pixel, no adjustment), otherwise refuse report. No trajectory search or association; no new or replaced candidate.
- TD3: trace raw maxima actually proposed without forcing positions through truth; centroid, sharpness, roundness, finiteness values, library filters and final project margin. Check reconstructed filters give the same output as current detector. Only then compare traces with injected positions (pre-existing native radii 1,5 and 3 pixels). Distinguish no nearby raw maximum, non-finite-value rejection, shape, margin, retained point or ambiguity; preserve all cumulative reasons and distances. An absent maximum alone proves neither excessive threshold, separation effect, low brightness nor confusion. Do not force centroids to answers or relax a filter to obtain a detection.
- TD4: private JSON/CSV/Markdown report per image and injection, stage presence and reconciled report of 17 misses, keeping nine speed exclusions and ten recoveries as unchanged context. Do not aggregate images as independent trials. Partial/incomplete results explicit, overwriting rejected, nonlocal paths/links/changed inputs rejected, before/after hashes. Batch 20 pixel rerun must be distinguished from batch 19 diagnostic without pixels.
- TD5: new entirely synthetic benchmark independent of real positions, seeds 2026111701 and 2026111702, 96×96 images: invented noise and faint/bright Gaussian sources, point defect, elongated source, edge and masked pixels. These cases probe frozen-detector gates without tuning parameters after results. Test equality with engine on every image, rejection reasons when observable, unknowns, reduced/native conversion, radii and refusal of discrepancies/corrupt caches. Benchmark statistics do not certify instrumental sensitivity. Conduct an adversarial internal review of code and conclusions.
- TD6: gate diagram and examples calculated from new synthetic benchmark, clearly labelled, without fake screenshots. Ages-10-and-up tutorial: explain maximum, shape, retained point and unknown; copyable commands with expected outputs, errors and limits. Add a recipe to make/trace/draw synthetic benchmark and a command for existing caches; entirely synthetic new public images, real mixed views local. Update relevant Markdown and document operations actually performed.
- TD7: exclusive assignments: diagnostic agent = new trace recipes in `examples/trace_detector_decisions.py` and `examples/trace_scored_misses.py`; verification agent = `tests/test_detector_trace.py`, `examples/make_detector_trace_demo.py` and internal review; teaching agent = `examples/plot_detector_trace.py`, `docs/TRACE-DETECTEUR.md`, additions to tutorial and beginner pathway, figures `docs/images/exemple-trace-*`. Coordinator = AGENTS/ROADMAP, integration and other MD, guarded execution on private caches, final verification, commits and GitHub. Agents communicate interfaces before dependent work and do not change others' files without coordination.
- TD8: targeted tests, then full suite, run new commands in fresh synthetic folders and real-data trace of 17 misses; verify rerun equality and every hash, absence of association calls, external/network access and scientific writing. Reproduce new exercise and report from clean commit, inspect figures, audit public files, GPL notices and five unchanged CC0 media files. Publish branch, open PR, integrate after review and available checks, verify remote and local main. The 55 previous commands retain evidence without a claimed general rerun; internal review only, no scientific or time qualification claimed.

Batch 20 implementation, prior plan published **`08219f0`**:

- TD1–TD4 — done: engines and parameters frozen, Photutils 3.1.1 sources pinned, raw catalogue without forced answers, reconstructed filters compared to library, then engine and recorded lists. The 17 cases give 136 identical lists: at both radii, 115 images without nearby raw maximum and 21 with retained point; no nearby shape or margin rejection observed. Absence does not distinguish threshold, neighbourhood, separation, mask or edge. Cumulative reasons and maximum/centroid/radius discrepancies preserved; scores, candidates and models unchanged.
- TD5/TD7 — done: three parallel subagents on separate files, central coordination and integration. New independent twelve-image benchmark, six situations and two planned seeds. Adversarial internal review strengthened protocol completeness, native comparison at 10⁻⁹ pixel and figure consistency. **42 new synthetic tests passed in 25,32 s**; a Windows temporary-folder refusal was resolved by an authorized rerun, without threshold changes.
- TD6 — done: three synthetic commands with codes 0, two calculated PNGs and one conceptual diagram, inspected and explained for ages 10 and up; extra command on existing caches and limits in Markdown. At both benchmark radii, two retained, four shape rejections, two margin rejections and four absences of nearby maximum. These counts are descriptive and correlated by seed.
- TD8 — reproduction done from clean commit **`f6ec207`**: **423 tests passed in 139,60 s**, three teaching commands with codes 0, twelve identical synthetic images and traces, two identical public PNGs, same 17 cases and 136 traces on real background. The 360 monitored entries and notices/media preserved; zero association, stationary-filter or injection call, zero external/network access or FITS/NPY writing. Review of 202 public files and 44 anchors; branch publication and PR integration with internal review, then remote check. No engine, threshold, version, score or candidate change; 55 old commands retain evidence without all being rerun. No instrumental trial, child user test or independent scientific qualification claimed.

Integration through [PR nº 3](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/3) to `main`, internal review of 24 changed public files and merge preserving planning commit. Local tests, no automatic GitHub check configured; remote-commit check and local synchronization after integration.

## Batch 21 — diagnose the 115 absent maxima without changing thresholds

Assignment dated 17 November 2026: coordinator and three parallel agents, local copies/derivatives/reports only, without USB. Plan and AGENTS assignment extension to commit and publish on `codex/absence-maxima` before code; check remote commit. The 115 image-addition situations from batch 20 are a fixed cohort, not 115 objects or independent trials; preserve 21 other situations and historical scores in context. Completion criterion: reconcile 115 absences through observable numerical gates, keeping unknowns, with independent synthetic set, illustrated tutorial, verified tests and publication.

- AM1: freeze engines, pilots, injection, diagnostic and two batch 20 trace recipes by hash, without changing parameters, version, scores, candidates or models. Validate complete score, diagnostic 19 and trace 20 (including 17 individual files, 136 evidence records and hashes) before selecting cohort. Do not trust summaries alone: reconstruct batch 20 proximity evidence from frozen traces. No association, stationary filtering, registration, new real-background injection, analysis network or FITS/NPY writing; new real-data details private.
- AM2: separate recipe retracing creation of maxima on the same planes: non-finite/saturated mask, robust background/noise, convolution with same DAOStarFinder kernel, unchanged effective threshold. Reproduce replacement of masked pixels by minimum value in peak finder, comparison to circular maximum of radius 5 reduced pixels, mask removal, library border, strict `valeur > seuil` comparison, then plateau grouping and tie-breaking. Isolate Photutils 3.1.1 internals and also pin convolution source used. Compare complete ordered final seed list to actual library proposals and trace 20, and final points to recorded positions within 10⁻⁹ native pixel; otherwise block report. No lowering threshold, disabling mask or forcing detector positions.
- AM3: calculate maps and seeds across whole image without injected positions; only then examine native sampling centres within existing 1,5- and 3-pixel circles around answers. Preserve counts per gate, convolved-response and threshold values, best samples and higher neighbour when observable. Distinguish no local maximum in circle, mask removal, border, response below/equal to threshold, grouping/tie-breaking, proposed maximum or unsampled neighbourhood. First zero count is a stage finding, not an exclusive physical cause: also record simultaneous obstacles and radius discrepancies. Do not call convolved response flux, photometric signal-to-noise ratio or magnitude; a neighbouring source has no demonstrated identity.
- AM4: private JSON/CSV/Markdown reports per image, progress/incompleteness, cohorts and report of 115 absences, with 21 contextual situations intact. Label descriptive, every criterion and ambiguity preserved; force no single explanation or reclassify absence as scientific success. Nonlocal paths, links, altered inputs and existing outputs rejected, before/after hashes and partial states preserved. Reuse eight existing copies and derivatives, no new observations.
- AM5: new entirely synthetic independent benchmark, seeds 2026111801 and 2026111802, 96×96 images, six predefined situations: isolated bright source, faint source, brighter neighbour, masked source, library border, plateau/tie. Generation parameters fixed before analysis in recipe, without selecting seeds after results; intentions do not guarantee a verdict. Add directly invented convolved maps for deterministic tests of strict comparisons, plateaus, masks and ties. Verify gates, cumulative obstacles, both radii, reduced/native positions, exact seed equality and refusal of discrepancies, corrupt caches, incompleteness and external paths. No universal-performance verdict.
- AM6: three agents on separate files: diagnostic = `examples/trace_peak_creation.py` and `examples/diagnose_peak_absences.py`; verification = `examples/make_peak_absence_demo.py`, `tests/test_peak_absences.py` and adversarial review; teaching = `examples/plot_peak_absences.py`, `docs/ABSENCES-MAXIMA.md`, TUTORIEL and DEMARRER-DE-ZERO additions, figures `docs/images/exemple-maxima-*`. Coordinator retains AGENTS/ROADMAP and other MD, guarded execution, integration, commits and GitHub. Communicate schemas between agents before dependencies, no changes to others' files, branch or publication by subagents.
- AM7: ages-10-and-up tutorial with three copyable make/trace/draw commands, one command for existing caches, explained words, actually observed results and limits. Conceptual diagram and figures calculated on entirely synthetic data, without fake screenshot; new real-data reports and mixed views remain local and five existing CC0 media files unchanged. Explain that measuring a neighbour or response below threshold alone does not prove physical cause of failure.
- AM8: targeted tests, then full suite, execute new commands and 115 guarded real-data diagnostics with context 21, check frozen lists and hashes. Reproduce from clean commit, inspect figures, audit public files/licences/links; publish PR, internal review and available checks before integration, then check remote/local main. The 58 earlier commands preserve evidence without a claimed general rerun. No threshold, engine, version or score change; internal review, without claiming independent time/scientific qualification, child test or fresh-computer test.

Batch 21 implementation, prior plan published **`4a5bd4b`**:

- AM1–AM4 — done: validation of 17 individual traces and 136 evidence records, fixed cohort 115 and context 21 preserved; same complete ordered seeds and final positions. At 1,5 pixel: first empty gate local 69, threshold 46; at 3 pixels: local 47, threshold 68, or 22 interpretation changes. Regardless of order, 105 circles have no response > threshold at either radius; ten others have response > threshold but no nearby local maximum, with higher neighbour recorded in all ten. Simultaneous obstacles, not exclusive physical causes; no complete blocking by mask or border observed. The 21 contextual centres have 20 seeds in the small circle and 21 in the large, distinction preserved.
- AM5/AM6 — done: three parallel agents with separate files, new independent twelve-image benchmark, planned seeds and generation preserved. **48 new synthetic tests passed in 32,61 s**, direct maps and images, seed comparison, historical context, corruption, incompleteness and drawings without search calculations. Internal review corrected trace-comparison flag and strengthened context of nine speed exclusions; counterexample of changing first gates with obstacles preserved.
- AM7 — done: three commands with codes 0, two calculated PNGs and a conceptual diagram, inspected and explained for ages 10 and up. Scenario names describe generation without imposing verdicts; different radii and non-photometric numerical responses explained. New real-data details private and five CC0 media files unchanged.
- AM8 — reproduction completed from clean commit **`f1f159f`**: **471 tests passed in 172,63 s**, three commands with codes 0, twelve synthetic images and traces and two PNGs identical; same 17 cases, 136 traces, cohort 115 and context 21 on real background. The 380 monitored entries, traces and notices/media preserved; zero association, stationary-filter or injection call, zero external/network access or FITS/NPY writing. Review of 211 public files and 45 anchors; dedicated branch and PR with internal review before integration, then remote/local check. The 58 old commands retain evidence without all being rerun. No engine, threshold, version, score or candidate change, no independent scientific qualification or child/fresh-computer test claimed.

Proposed next step after this batch, to plan separately: exploratory batch processing of compatible series already available as local copies. Selection from manifests without USB, separate analysis per session/configuration with resume and explicit refusals, browsable report with images/GIFs and human review. This milestone remains distinct from time, photometric and scientific-export qualification; batch 21 starts no new global processing.

Maintainer clarification requested during finalization: detection capability must be checked on held-out injections, controls and, if available in local copies, a series with a known object. Recovering a known object provides a positive control; zero natural candidates is not sensitivity evidence. Then plan a separate possible-identification module: checked celestial positions, observation time and site with uncertainties, trajectory comparison with known objects through SkyBoT and Horizons ephemeris checks. Proposed designation, ambiguities and no match remain explicit; no discovery or certain identity from proximity alone. This proposal executes no observation query and does not change batch 21 software scope.

Batch 21 integrated through [PR nº 4](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/4) to `main`, after internal review of 23 changed files. Merge preserves plan published before code; local tests, no automatic GitHub check configured, remote-commit check and local synchronization after integration.

## Batch 22 — test detection on representative astronomical motions

Assignment dated 17 November 2026, three agents and coordinator. Plan and AGENTS authorization to commit, publish on `codex/mobiles-realistes` and check before code. Thresholds, engines and old results frozen. Maintainer now authorizes storage reading for copies: select only from existing local manifests, without recursive traversal or source writing, then work on copies. Completion criterion: reproducible domain-coverage and recovery report, including suitability failure; do not promise positive validation when targeted motions lie outside engine domain.

- MR1: freeze historical recipes and engines by hash. References: primary SkyBoT documentation (a few to several dozen arcseconds per hour for main belt), S50 specifications and local headers. Angular scenarios **10, 30, 60 and 900 arcseconds/hour**, without object identity or observed ephemeris. First three probe slow motion; 900 is a fast contrast, not a typical rate for all asteroids. Nominal scale `206264,806247 × taille_pixel_mm / focale_mm`, declared exercise values 2,9 µm/250 mm (~2,393″/native pixel), checked against real copies; no absolute calibration or qualified UTC time. Explicitly compare to existing bounds 0,1–1,5 native pixel/declared second and stationary filter.
- MR2: real-data contexts preselected without viewing results: eight existing pilot copies; first eligible eight-frame block from the other session in local manifest; last eligible eight-frame block from largest session, distinct from initial copies. Possibly same field, different declared configurations/sites/times do not prove independent nights or site accuracy. If selection/storage absent, preserve refusal, do not fabricate a copy or change rule. For at most 16 new copies: check binding to known source root, regular files without links, historical/source-before/copy/source-after SHA and sizes/dates. No report/cache/folder on storage. Run existing audit and pilot on new copies; any refused registration blocks context without lowering criteria. No source access during subsequent analyses and reproductions.
- MR3: separate new eight-frame-per-context recipe, registration accepted then frozen. One natural control and **18 additions**: four angular speeds × two peaks (6 and 12 times initial reduced sigma) × two fixed paths; plus two bright technical controls at 0,5 native pixel/s. Starts `(0,35L;0,35H)` at 30° and `(0,65L;0,65H)` at 150°, no relocation to succeed. Gaussian profile native sigma 2,2; for 16 angular cases, mean of seven regularly spaced positions over declared exposure, model flux preserved. This modelled streak is centred on injection's relative time without qualifying physical meaning of DATE-OBS. Technical controls without streak explicitly separate from astronomical simulations; photon noise/colour/Bayer/exact PSF not simulated. Original masks, margin 32, new local float32 `.npy` derivatives, no FITS rewritten.
- MR4: separate generation, blind analysis, then scoring; all 19 series and candidate hashes frozen before opening answers. Reuse unchanged detector, conversion, common field, stationary filter and association, never truth to remove stars or register. Existing matching: five points, position RMS ≤1 native pixel and velocity-vector error ≤0,05 declared pixel/s. Distinguish recoveries, misses outside/inside domain, unavailable and unmatched candidates (not automatically false on real background). Preserve natural control; examine any natural candidate with private figures, without automatic identification or discovery.
- MR5: new independent entirely synthetic background, eight Bayer frames with drift/rotation and seeds 2026111901/2026111902 for two contexts. Same conditions and synthetic cadence of 10 s; parameters and criteria fixed before results. Software checks: two bright technical controls recovered per synthetic context, controls without candidates, no slow 10/30/60 case recovered because outside planned speed range. Cases 900, paths near stars and different backgrounds remain descriptive with visible failures; no threshold lowered. Suitability report for slow motions must remain negative if excluded by engine, even if code works; no universal probability on two seeds or three real blocks.
- MR6: entirely synthetic tests of unit conversion, domain, exposure/streak and model flux, answer separation, determinism, frozen thresholds, matching and candidates, masks/integrity/paths, incompleteness and refusals. Check streaks near stars without presenting them as proven astrophysical confusion. Known-object catalogues unavailable locally for this batch: state natural positive control not performed, do not assign a name to an added point. No query with private field/date/site to SkyBoT or Horizons without separate assignment.
- MR7: experiment agent = `examples/realistic_motions.py` (generate/analyze/score), verification agent = `examples/make_realistic_motion_demo.py` and `tests/test_realistic_motions.py` plus adversarial review; teaching agent = `examples/plot_realistic_motions.py`, `docs/MOBILES-REALISTES.md`, TUTORIEL28, DEMARRER-DE-ZERO mission and `exemple-realistes-*` figures. Coordinator: guarded preparation of two new contexts from manifests, copies/audits/pilots, other Markdown and integration. Separate files, interfaces communicated early, no agent commit/branch/push.
- MR8: illustrated ages-10-and-up tutorial explaining angular speed, pixel, domain, control and positive control, new copyable commands and actual results/errors. Entirely synthetic public figures/GIFs; new real reports, derivatives, coordinates and media private, five CC0 media files unchanged. Targeted tests, then suite, reproduce new exercises and real-data batches from clean commit without rereading storage, before/after hashes, licence/link/privacy review, PR publication, then integration and remote/local verification. The 61 previous commands retain evidence without a claimed general rerun. Real-world suitability, dating and errors remain distinct from software tests.

### Preparation addendum — context outside injection contract

Before any real-background generation, three pilots accepted registration and gave zero natural candidates. However, injection precheck refuses context C: eight frames over approximately 139,4 declared seconds, beyond reused historical contract's 120 seconds. A and B cover approximately 88,3 and 87,6 seconds. Record this finding and publish addendum before adapting private launcher: continue A/B, keep C and its 18 planned additions unavailable, without relaxing duration, changing engine, rewriting times or choosing a replacement. Sixteen extra copies remain intact and useful to this finding; no new storage reading needed. This benchmark refusal differs from registration failure or absence of an object.

Batch 22 implementation, prior plans published **`082e162`** and **`e823f6c`**:

- MR1/MR3/MR4 — done: declared scale ~2,393″/pixel, domain ~861–12 920″/h, 19 series per context and 18 injections, seven streak samples for angular cases. Generation/analysis/scoring separate, 19 candidates frozen before answers, no historical engine or threshold changed. Speeds 10/30/60″/h outside domain; code success does not become scientific suitability.
- MR2 — done: sixteen sources selected only from local manifest, opened `rb`, historical/before/copy/after hashes and size/date preserved. Two new blocks copied and audited, three natural pilots accepted with zero candidates. C refused by injection contract at 139,4 s, with 18 unavailable cases preserved; no duration change or new selection. All following analyses on local copies, storage access blocked.
- MR5/MR6 — done: two new synthetic contexts independent of real data, planned seeds and generation, software criteria satisfied: 2/2 technical controls and 0/12 slow cases each, identical zero controls. Descriptive recovery reports 3/18 and 2/18. **46 new synthetic tests passed in 37,02 s**; review strengthened final candidate hashes, `None` unknowns and figure groups. No known natural positive control available.
- MR7 — done: three agents on separate files, nine pathway commands with codes 0, two PNGs, an eight-view GIF at 600 ms and a conceptual diagram, inspected. New public images synthetic, new real media and details private; five old CC0 media files unchanged.
- MR8 — reproduction completed from clean commit **`61cac96`**: **517 tests passed in 210,82 s**, nine commands with codes 0, sixteen identical synthetic FITS, same 152 derivatives and 19 candidate reports per background, same scores and three figures per background, on two synthetic and two real backgrounds. A5/18 and B4/18, including 0/12 slow and 2/2 technical each, 3/4 then 2/4 at 900″/h, zero unmatched and identical natural controls without candidates; C remains refused with 18 unavailable. The 379 monitored entries and old derivatives and five CC0 media files intact; zero external/network access, FITS or old NPY writing. Sixteen source copies not repeated and storage not reread during reproduction. Review of 220 public files and 46 anchors; branch and PR with internal review, then remote/local check. The 61 old commands retain evidence without all being rerun. Slow-motion suitability negative; no natural positive control, independent scientific qualification or child/fresh-computer test claimed.

Proposed next step, outside this frozen-threshold assignment: design a separate protocol actually covering slow motions, with criteria fixed before trial, held-out data and natural positive control when available. Preserve engine and all present results as reference before deciding a general archive search. This batch performs no threshold or filter adaptation.

### Requested addendum — adopt SemVer

Explicit maintainer request on 17 November 2026 during finalization: apply SemVer from now on. Publish this plan before versioning changes: create `VERSION` with canonical public version `0.10.0-alpha.1`, document SemVer 2.0.0, public CLI/contract interface and pre-1.0 limits, progression rule and published-version immutability; preserve Python PEP 440 equivalent `0.10.0a1` in package and check equivalence. Add unreleased changelog, release procedure and persistent AGENTS instructions, README/CONTRIBUTING links and illustrated tutorial explanation. No tag/release/PyPI publication through this adoption, no retroactive renaming or change to old results, engine or thresholds. The 517 code tests remain those of commit `61cac96`; check version consistency and Markdown separately.

SemVer implementation, prior plan published **`f743e8b`**: VERSION, VERSIONING and CHANGELOG created, public scope and progression clarified, instructions and illustrated tutorials updated. Equivalence checked between `0.10.0-alpha.1`, `pyproject.toml`, `gar.__version__` and installed metadata `0.10.0a1` through `packaging.version.Version`. No scientific-source or test change since `61cac96`, no tag/release created. Post-adoption public review: 224 files, valid links and SVGs; 517 tests and reproductions explicitly remain attributed to their source commit.

Integration through [PR nº 5](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/5) to `main`, after internal review of 27 changed files including SemVer policy. Merge preserves prior plans and evidence; local tests, no automatic GitHub check configured, remote-commit check and local synchronization after integration. No release or tag created by this PR.

## Batch 23 — experimental profile for slow moving objects

Assignment dated 17 November 2026. Publish this plan on `codex/profil-mobiles-lents` and check remote commit before code. Three agents on separate files, central integration. Historical profile intact; new criteria below do not replace it. Completion criterion: reproducible new profile, recovery and control report, failures/refusals preserved, illustrated tutorial, internal review and GitHub updated. Positive suitability not guaranteed.

- ML1: compatible target version `0.11.0-alpha.1` (Python `0.11.0a1`), without tag/release. Preserve old engines, pilot, recipes, copies and results by hash. New eight-frame contract: total 1800–2700 declared s, intervals 240–360 s. Refuse short series, inconsistent optics, non-increasing times and duplicates; do not relax old 120 s contract. Declared nominal scale, not absolute or time calibration.
- ML2: two deterministic real series, one per session already described in local manifest: from each session's first frame, choose file nearest in time to each of eight times `début + 300*k` seconds, start included; ties by time, then identifier. Uniqueness, durations and intervals checked before copying; refusal without replacement if unavailable. At most sixteen copies, explicit regular sources without links, historical/before/copy/after hashes and size/date preserved; never recursive storage traversal or writing. Subsequent analyses and reproduction local only. Two same-field sessions are not two independent nights.
- ML3: reuse frozen stellar detection and spatial registration, without forcing points through answers. Freeze seven accepted models before injections; registration refusal preserved. Historical moving-source detection reused unchanged (5 sigma, FWHM 3 reduced, separation 5 reduced, margin 8, cap 500). New association without prior stationary removal: seeds between frames separated by at least half total duration, nominal range 5–120 arcseconds/hour, radius 1,5 native pixel, two linear refits, at least six frames and 1800 s support, fitted motion at least 1,5 native pixel, RMS ≤0,75 and P95 ≤1,5 pixel. Compare fixed/linear fit: sum-of-squares improvement divided by `max(0,25²; SSE_linéaire/(2*n-4))` at least 25; experimental floor, not calibrated instrumental uncertainty. Cap 100000 hypotheses with explicit refusal, deterministic deduplication by shared points, documented limits and ambiguities.
- ML4: new separate generation/blind-analysis/scoring experiment. Per context, no-addition control and twelve additions: 10/30/60″/h × peaks 6/12 initial sigma × two starts (0,35L;0,35H) at 30° and (0,65L;0,65H) at 150°. Reuse seven-sample injection model, native sigma 2,2, model flux preserved, no relocation after results. Margin 32 and common field; off-field cases unavailable, not misses. Answers opened after freezing all candidates. Score: at least six points, position RMS ≤1 native pixel, velocity-vector error ≤0,0005 declared pixel/s. Also count unmatched candidates and control, without automatically calling them false on real background. No local known object presumed available, no automatic identity or discovery.
- ML5: two new held-out synthetic Bayer backgrounds, seeds 2026112301 and 2026112302, eight 512² frames, cadence 300 s, total rotation 0,5°, total translation 3,5 pixels; grid and corridors defined without results. Deterministic development cases separate from held-out seeds. Extra catalogue-level checks: fixed positions, alternating jitter, inconsistent motion and fast out-of-domain moving object. Intended software criterion: recover six bright additions at 10/30/60 per held-out background, controls without candidates and fixed/inconsistent controls without a track. Failures kept and suitability negative/partial if needed; no tuning after held-out trial in this batch. Faint additions, star proximity and real backgrounds descriptive; no universal performance.
- ML6: profile agent = `src/gar/slow_moving.py` and `examples/slow_motion_profile.py` (prepare/generate/analyze/score, provenance and integrity); verification agent = `examples/make_slow_motion_demo.py`, `tests/test_slow_moving.py`, `tests/test_slow_profile.py` and adversarial review; teaching agent = `examples/plot_slow_motions.py`, `docs/MOBILES-LENTS.md`, `docs/REDACTION-ACCESSIBLE.md`, TUTORIEL/DEMARRER-DE-ZERO additions and `exemple-lents-*` figures. Coordinator: versions, other MD, guarded real-data preparation, execution, integration and GitHub. Interfaces exchanged early; no agent commit, branch change or push.
- ML7: integrate maintainer's new documentation instruction: examine ZIP kit as data, verify primary links for 14 resources, preserve private downloads and failure states, without implicitly executing attached content. French WCAG/3.1.5 AAA, Canadian plain language, Québec pathway with 2027–2028 status, Simple French principles. Lasting practical rules, references, examples explained for ages 10 and up and textual figure/GIF equivalents; do not claim compliance or user testing without evidence. No assumed full redistribution of references under GPL.
- ML8: relevant tests, then full suite, new commands executed, held-out data without later tuning, new real contexts admitted/refused with reasons and hashes. Reproduction from clean commit without storage, image inspection, licences, links and privacy. Old evidence preserved without claiming general rerun. Publish PR, internal review and available checks, merge and verify remote/local; absence of scientific validation, dating and natural positive control explicitly separate.

Batch 23 implementation, prior plan published **`0f06368`**:

- ML1/ML3: separate profile and long contract added. Seven historical sources remain identical, including two engines, pilot and old recipes. SemVer version `0.11.0-alpha.1`, package and installation `0.11.0a1` consistent; dependencies checked, no tag or release created. Nominal range does not guarantee detection: minimum motion still excludes 5″/h over 2100 seconds.
- ML2: two selections from existing manifest only, eight frames each over approximately 35 minutes. Sixteen sources opened read only, without storage traversal. Historical/before/copy/after hashes and size/date preserved. Both registrations accepted; subsequent analyses on local copies only.
- ML4/ML5: thirteen series per context and separate answers. Both held-out synthetic backgrounds each recover 5/12 additions: 5/6 then 4/6 bright, 0/6 then 1/6 faint. Planned criterion fails and score commands return 2; no tuning after results. Real backgrounds give A6/12 and B9/12, including 6/6 bright each and 0/6 then 3/6 faint. All controls without candidates and no unmatched candidate recorded. No unavailable addition on these four backgrounds. No known natural positive control performed.
- Limitation observed after results: first synthetic background's regular grid allows almost reversed registration of third frame. Accepted rotation ~179,859°, expected inverse of generation ~−0,143°. Other frames and second background show no half-turn. Models remain frozen; this finding limits conditional interpretation and does not prove each miss's cause.
- ML6/ML7: three agents on separate files, internal review, 77 new synthetic tests passed in 23,37 s. Full suite: **594 tests passed in 230,44 s**. Nine guide commands executed: codes `0,0,0,2,0,0,0,2,0`. Diagram, three PNGs and synthetic GIF inspected; eight views of 600 ms, textual and static equivalents. Writing references entered in AGENTS and dedicated guide; 14 private downloads obtained and links checked, attached script not executed. No full compliance audit or child trial claimed.
- ML8, first verification: 838 old monitored files and five CC0 media files preserved. Guards at zero for external/network access, FITS or old NPY writing. Audit of 237 public files, notices, links and SVGs. Reproduction evidence and publication detailed below. No scientific qualification or controlled comparison on the same series as old engine claimed.

Reproduction completed from clean commit **`6f9950f`**: nine commands keep same codes, including two scores at 2. Sixteen synthetic FITS, 104 derivatives and thirteen candidate reports per context identical. Same score and four same figures per background on two synthetic and two real contexts. First run's 571 files and 838 old monitored files remain intact. No storage/network access or FITS/old NPY writing during analysis; source copies not repeated. Method unchanged after held-out trial, missed criteria and rotation ambiguity preserved. Favourable final internal review after clarifying two reassociations and final fit.

Publication through [PR nº 6](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/6), with 26 reviewed files. Last changes after reproduction concern Markdown only. No automatic GitHub check configured; local tests and internal review. Integration preserves plan and evidence commits. Final check compares `main` commit returned by GitHub with remote branch and local copy. No tag or release created.

## Batch 24 — understand three bright misses and check orientation

Plan dated 17 November 2026. Commit and publish it on `codex/diagnostic-mobiles-lents` before code, then verify remote commit. Assignment preserves thresholds and old engine. Expected completion: evidence on three misses, comparison with known orientations and new reproducible benchmark without symmetric grid. Unknown, negative or partial results remain acceptable; no scientific success imposed.

- CL1: freeze engines, batch 23 recipes and outputs by hash. Cohort fixed by complete scores: first background `r10-a12-p1`; second background `r10-a12-p1` and `r30-a12-p1`. Preserve other bright cases as context. Read answers only after checking thirteen frozen candidates and derivatives. No storage access or analysis network; private files remain under `local/`.
- CL2: follow already recorded measurements, without rerunning search. Compare raw native positions, registered positions and common field to their calculated transformation. Main radius 1,5 native pixel and descriptive radius 3 pixels. Record distances, indices, frame count and support duration. Proximity to an answer does not prove point identity.
- CL3: if nearby support contains six frames, descriptively fit its positions by least squares. Compare duration, speed, motion, RMS, P95 and fixed/linear improvement to frozen criteria. This guided after-the-fact fit is not an engine candidate. Distinguish insufficient support, unmet numerical rule and unexplained association. Keep cumulative reasons, ambiguities and unknowns; do not attribute all losses to reversal.
- CL4: compare every synthetic model to inverse of known generation: total rotation +0,5°, total translation +3,5 pixels, eight frames. Use nine fixed landmarks at native coordinates 64/256/448 to measure deviations. Record signed angle, rotation residual and spatial errors. For new benchmark only, planned precheck after freezing: rotation error at most 0,05°, spatial RMS at most 0,75 pixel and maximum error at most 1,5 pixel. Refusal preserves context without replacing it; no model corrected using generation truth.
- CL5: new separate generator, held-out seeds 2026112401 and 2026112402. Eight 512² Bayer images, cadence 300 s, same noise, Bayer response, rotation, translation and twelve injections as batch 23. Independently shift each grid point by ±9 pixels according to seed, then apply planned geometric exclusions and two fixed neighbouring stars. No position or seed choice according to detection. This variation checks a benchmark ambiguity; it does not compare two real populations or two algorithms.
- CL6: preserve slow engine and recipe unchanged. Background generation, model freezing, independent generation audit, generation/blind-analysis/scoring and figures in that order. Held-out target criterion unchanged: six bright additions recovered, control without candidates, generation orientation accepted. Faint cases remain descriptive. No tuning after held-out trials; preserve code 2 and missed criteria. No new search or injection on real background.
- CL7: new files `examples/diagnose_slow_misses.py`, `examples/make_asymmetric_slow_demo.py`, `examples/plot_slow_diagnostic.py`, tests `tests/test_slow_diagnostic.py`. Separate development cases, without held-out execution in unit tests. Check inverse geometry, support/duration, criteria, ambiguities, determinism, refusal of corruption and absence of search calls for diagnosis/drawing. Every Python file carries required GPL notices.
- CL8: compatible target version `0.12.0-alpha.1`, Python `0.12.0a1`. Add diagnostic functionality and benchmark without changing previous contracts. Align VERSION, metadata, CHANGELOG and relevant Markdown; no tag or release created. New schemas carry their own version 1.0.
- CL9: guide `docs/DIAGNOSTIC-MOBILES-LENTS.md`, TUTORIEL and beginner-pathway additions. Explain support, rotation and fitting with simple sentences, exact commands, errors and results. Public figures calculated on synthetic backgrounds, with alternative text, descriptions and static examples. Follow accessible-writing guide; do not claim unperformed child testing or full compliance. New real-data details remain private.
- CL10: targeted tests, then full suite. Run diagnosis on both old synthetic backgrounds and reread real-data summaries as context. Run new held-out backgrounds without changes, inspect figures and preserve hashes. Reproduce from clean commit without storage, check licences/links/privacy and historical sources. Publish PR, review, merge and compare remote/local main. Do not present all old exercises as rerun or this evidence as scientific qualification.

Batch 24 implementation, prior plan published **`13ded75`**:

- CL1–CL3: three misses preserved. At both radii, both `r10-a12-p1` have five nearby frames over 1200 s. Second background's `r30-a12-p1` has six over 1500 s. Same raw and registered supports; no extra nearby point lost at common field. Last case's descriptive fit fails duration. Circles around answers are not a complete hypothesis trace; physical causes and internal decisions not all distinguished.
- CL4–CL6: first old background's half-turn confirmed, without replacing model. Both new irregular backgrounds pass generation check: rotation errors <0,003°, maximum spatial errors <0,024 pixel. Recoveries 5/12 then 6/12, including 5/6 bright each, 0/6 then 1/6 faint. Controls and unmatched zero, no unavailability. Both bright criteria remain missed and return 2. Same miss at 10″/h has five frames over 1200 s in each new background. No tuning after held-out trial; this data change does not measure symmetry's isolated effect.
- CL7–CL9: historical sources and thresholds unchanged, 26 new synthetic tests passed in 20,69 s. Full suite: **620 tests passed in 298,92 s**. Three calculated PNGs, with text descriptions. Thirteen guide commands executed with codes `0,0,0,0,0,0,0,2,0,0,0,2,0`. Four extra diagnostics reread new backgrounds and old real-data summaries. Version `0.12.0-alpha.1`, installed package `0.12.0a1`, no tag/release created.
- CL10, first run: 1892 old files and five CC0 media files preserved. No external/network access, scientific FITS or old NPY writing; only new synthetic images and copies written. First overly broad guard blocks synthetic copy before held-out analysis; incomplete folder preserved. Resume in new folder after refining guard, without changing method sources. Reproduction evidence and publication detailed below. No new real-data search or injection, scientific qualification, independent review or child trial claimed.

Reproduction completed from clean commit **`b2c7a97`**: same thirteen return codes, six diagnostics and six CSVs. Sixteen synthetic source images identical. The 104 derivatives and thirteen candidate reports per new background remain identical, as do scores and four figures each. Four figures diagnosing old backgrounds and three public PNGs identical. The 1892 monitored files, five CC0 media files and old real-data scores preserved; no USB reading, analysis connection or new real-background injection. Ten historical sources compared to `8c1b9e6` remain identical. Audit of 245 public files, thirteen guide commands matched exactly to executed arguments, versions and links checked. Coordinator review, without independent validation; no tuning after held-out trial. Last changes after this reproduction concern Markdown only.

Publication through [PR nº 7](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/7), with 20 reviewed files. Integration preserves plan published before code and evidence. Local tests; no automatic GitHub check configured. Final check compares `main` commit on GitHub, remote reference and local copy. No tag or release created.

## Batch 25 — follow detector decisions on six initial absences

Plan dated 17 November 2026. Commit and publish it on `codex/trace-mobiles-lents` before code, then verify remote commit. Assignment targets first three frames of `r10-a12-p1` in each of batch 24's two irregular backgrounds. Ten following frames serve as context. Expected completion: identical rerun, detailed decisions and understandable figures, without obligation to determine a single physical cause.

- TL1: freeze existing sources, copies and scores by hash. Every context requires complete score, manifest, thirteen candidate reports and intact derivatives. Refuse real backgrounds for this new public recipe. No new injection, association, registration or source copy; no USB access or analysis network. Historical results not rewritten.
- TL2: reuse batch 20–21 traces and pinned Photutils 3.1.1. Per context, rerun eight added planes and eight no-addition controls, 32 traces total. No forced centre or answer supplied to detector. Compare final positions converted to native pixels to all recorded positions, tolerance 10⁻⁹ pixel. Discrepancy refuses report. Seal context's sixteen traces before reading answers for comparisons.
- TL3: after freezing, compare raw maxima and fitted centres to added positions, transformed into each frame through preserved models. Keep radii 1,5 and 3 native pixels. Describe absent maximum, finiteness/shape rejection, margin, displaced centre, retained point or ambiguity. For absent maximum, preserve numerical creation gates: samples, local maximum, mask, border, threshold, plateau and ties. Simultaneous obstacles remain visible; first empty gate and physical cause are distinct.
- TL4: compare six initial images to ten following images and their controls. Record noise, effective threshold, local convolved response and shape values when present. Also record higher neighbours reported by trace, without assigning identity. Keep absent measurements at `None`, reduced/native positions and subpixel phase clearly separate. No threshold trial, point shift or star removal to obtain success.
- TL5: new files `examples/trace_slow_detector.py`, `examples/plot_slow_detector.py`, `tests/test_slow_detector_trace.py`. Two public commands: trace existing score, then draw verified traces. Drawings do not rerun detector. Preserve small views calculated after rerun, sealed traces and CSV table. Write in-progress/incomplete states and refuse existing outputs, links or changed inputs.
- TL6: entirely synthetic development tests distinct from two studied backgrounds. Verify position equality, native/reduced transformation, cohorts, cumulative reasons, radii, closure before answers, refusal of discrepancies/corruption and drawings without search calls. Use existing tools without changing code. No test may depend on private data.
- TL7: compatible version `0.13.0-alpha.1`, Python `0.13.0a1`. Align VERSION, metadata and CHANGELOG. New schemas keep own version 1.0. No tag or release created; engines and old formats unchanged.
- TL8: guide `docs/TRACE-MOBILES-LENTS.md`, TUTORIEL and beginner-pathway additions. Explain maximum, centre, shape and threshold for ages 10 and up with exact commands, results, errors and limits. Gate table and fixed comparison of frames 1 and 4 with controls; choice fixed before results. Entirely synthetic public figures, sufficient alternative text and static descriptions. Follow accessible-writing references, without claiming full compliance or child testing.
- TL9: targeted tests, then full suite, run four commands for two contexts and inspect figures. Preserve six absences, ten presences and every old candidate; if traces contradict this interpretation, refuse or keep unknown rather than correcting score. Reproduce from clean commit, check hashes, licences, links and privacy. Coordinator review, PR publication, integration and remote/local check. Old exercises not all rerun; no scientific qualification or independent review claimed.

Batch 25 implementation, prior plan published **`61fc2b8`**:

- TL1–TL4: 32 traces, including sixteen controls, reproduce all native positions within 10⁻⁹ pixel. Six initial absences have no nearby raw maximum at either radius; first empty gate “local maximum”. Best response in main circle exceeds threshold, approximately 1,72–2,03 times; higher neighbouring sample reported in all six cases. No nearby shape or margin rejection observed. Ten following frames have a retained centre. Sixteen controls have no nearby maximum in main circle. These are calculated local values, without proven source identity or single physical cause.
- TL5/TL6: sixteen raw traces sealed before answers in each context, then eight evidence records after comparison. Incomplete states and corruptions rejected; drawings without detection, convolution or association. Eighteen new development tests pass in 31,10 s. Initial count confused raw traces and post-rerun evidence; test-only correction. Full suite: **638 tests passed in 375,49 s**.
- TL7/TL8: version `0.13.0-alpha.1`, package and installation `0.13.0a1` consistent, no tag/release created. Four guide commands return 0. Three PNGs calculated on first background, inspected with text descriptions. Frames 1/4 chosen in plan, no choice after results. Sixteen historical application sources and four pinned Photutils sources unchanged.
- TL9, first verification: 2554 old files and five CC0 media files preserved. Guards at zero for external/network access, FITS/NPY writing, registration, association or injection. Old scores intact. Reproduction evidence and publication detailed below. No new real-data processing, threshold change, child test, full WCAG audit or independent validation claimed.

Reproduction completed from clean commit **`c7230a0`**: four commands with codes 0, same 32 raw traces and sixteen post-rerun evidence records. Both reports, two CSVs and six PNGs identical; three public PNGs match reproduced files. Six absences and ten presences unchanged. The 2554 monitored old files and five CC0 media files preserved, without USB access, analysis network or FITS/NPY writing. Audit of 252 public files, notices, links and four commands matched to executed arguments. Sixteen historical application sources compared to `60337d0`, plus four pinned Photutils sources, remain identical. Coordinator review, without independent validation. Last changes after reproduction concern Markdown only.

Publication through [PR nº 8](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/8), with 19 reviewed files. Integration preserves plan published before code and evidence. Local tests; no automatic GitHub check configured. Final check compares `main` commit on GitHub, remote reference and local copy. No tag or release created.

## Batch 26 — compare a reduced-neighbourhood profile

Plan dated 17 November 2026. Commit and publish it on `codex/voisinage-reduit` before code, then verify remote commit. Assignment: new experimental variant, old engine intact. Only one detection rule changes: neighbourhood goes from 5 to 3 reduced cells. Expected completion: reproducible comparison, negative results preserved, illustrated tutorial and GitHub updated. Improvement not guaranteed.

- VR1: preserve earlier batches' engines and recipes, models, candidates, scores and copies by hash. New detector remains separate. Input threshold `5 × bruit`, FWHM 3 reduced, Photutils 3.1.1 shape/finiteness filters and border exclusion unchanged. Same non-finite/saturated ≥65000 mask, margin 8 reduced and cap 500 sources. No relaxation of slow-profile track rules: six frames, 1800 s and every other criterion unchanged.
- VR2: analyze each thirteen-series manifest twice on same pixels and frozen models: reference neighbourhood 5 and variant neighbourhood 3. No model fitted with answers or new stationary removal. Seal 26 candidate reports before opening answers. Check noise and background equality between detectors; kernels, effective thresholds and shape ranges must stay identical. Cap exceeded remains refusal, without truncation.
- VR3: make two new held-out synthetic backgrounds, seeds 2026112601 and 2026112602, through unchanged irregular batch 24 recipe. Same cadence 300 s, eight 512² Bayer images, rotation 0,5°, translation 3,5 pixels and frozen generation check. Reuse unchanged injection generator: twelve additions (10/30/60″/h, peaks 6/12, two paths) and control. If generation check refuses context, keep refusal without choosing another seed. No tuning after held-out results.
- VR4: also compare two old irregular and two already local long real backgrounds, as descriptive contexts. Reuse intact manifests and derivatives; no new real-background injection, source copy or USB reading. Reference must reproduce old results; if it diverges, refuse comparison. Two real backgrounds are not two independent nights. Privately examine any new natural track, without automatically calling it true or false.
- VR5: common score unchanged: six points, position RMS ≤1 native pixel and velocity-vector error ≤0,0005 declared pixel/s. Report recoveries, misses, unavailable, control and unmatched candidates, per profile and amplitude/speed. Held-out variant target criterion: six bright additions recovered, zero synthetic false candidates (control and unmatched), no loss of an addition recovered by reference and fully available comparison. Faint cases descriptive. On real background, unmatched does not automatically mean false. Unavailable counts remain unknown, without false zero.
- VR6: new files `src/gar/nearby_moving.py`, `examples/nearby_motion_profile.py` (make backgrounds, analyze, score), `examples/plot_nearby_motions.py`, `tests/test_nearby_motions.py`. Reuse old functions without changing sources or in-memory parameters. Synthetic development tests distinct from held-out seeds: sole changed parameter, equal kernel/thresholds/shapes, bright neighbourhood, determinism, closure before answers, refusal of corruption and caps, unknowns and figures without search. Required GPL notices in every Python file.
- VR7: compatible version `0.14.0-alpha.1`, Python `0.14.0a1`. Synchronize VERSION, installed package, CHANGELOG and relevant Markdown. New schemas 1.0, without changing old contracts or data. No tag or release created.
- VR8: guide `docs/VOISINAGE-REDUIT.md`, TUTORIEL and beginner-pathway additions, following accessible-writing rules. Explain neighbourhood, brightness threshold, comparison and false candidate for ages 10 and up. Exact commands, errors, results and calculated images with alternative text and descriptions. Choose first background and `r10-a12-p1`, frames 1 and 4, before results for visual comparison. Only synthetic public images and any animation; new real views private.
- VR9: targeted tests, then full suite. Run commands in new folders, inspect figures, check old results and hashes. Guards forbidding external/analysis-network access, real FITS and old-data writing; only new synthetic images and derivatives may be written. Reproduce from clean commit, audit licences/links/privacy and parameters, publish PR, coordinator review, merge, then compare remote/local main. Old exercises not all rerun; no scientific qualification, independent validation, full compliance or child trial claimed.

Batch 26 implementation, prior plan published **`785b9de`**:

- VR1/VR2: separate new detector. Only `min_separation` changes from 5 to 3; noise, background, effective thresholds, kernels and shape filters match. Each context seals 26 reports before answers. Caps and track rules unchanged.
- VR3/VR5: both new synthetic backgrounds pass generation check. Reference then variant: **4/12 → 6/12** and **3/12 → 8/12**. Variant recovers six bright objects in each, zero then two faint. All cases available, zero synthetic false candidates, no recovery loss. Both held-out criteria pass, without tuning after results.
- VR4: old irregular backgrounds, **5/12 → 6/12** and **6/12 → 8/12**. Two previously missed bright paths have eight measurements, including six initial absences. Local real backgrounds: **6/12 and 9/12 unchanged**, six bright each, no extra natural or unmatched candidate. All four references reproduce historical candidates and scores; no model refitted or new real-background injection.
- VR6/VR9: 30 new synthetic tests pass in 24,82 s. Full suite: **668 tests passed in 298,80 s**. Development uses data distinct from held-out seeds. Refusal of corruption and caps, closure before answers, unknown counts, drawings without search and possible reference recovery loss checked.
- VR7/VR8: version `0.14.0-alpha.1`, installed Python package `0.14.0a1`, without tag/release. Nine teaching commands and twelve context commands return 0. Three public synthetic PNGs and a GIF, chosen before results, accompanied by static and text descriptions. Accessible guide, tutorial and beginner pathway updated.
- VR9, first verification: **2678 old files** and five CC0 media files preserved. Guards at zero for external/analysis-network access, real FITS writing, old NPY or new real-background injection. Only created images and copies are synthetic. Clean-commit reproduction and publication to detail after execution. Coordinator review, without claiming independent validation, child testing, full compliance or scientific qualification.

Reproduction completed from clean commit **`13b8faf`**: same 21 zero codes, sixteen synthetic sources and sixteen copies identical. Both new backgrounds each retain 104 derivatives. The **156 candidate reports**, six CSVs and 24 media files identical; six summaries give same measurements and decisions. Four public media files match reproduced files. Four historical references reproduce old candidates and scores. The 2678 old files remain intact, without USB access, analysis network, real FITS or old NPY writing. Seventeen historical application sources compared to `d8860b4` and four pinned Photutils sources unchanged. Audit of 261 public files, licences, links and nine commands matched to executed arguments. Coordinator review. Changes after reproduction concern Markdown only.

Publication through [PR nº 9](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/9), with 21 reviewed files. Integration preserves plan published before code and reproduction evidence. No automatic GitHub check configured; tests local. Final check compares `main` commit on GitHub, remote reference and local copy. No tag or release created.

## Batch 27 — expanded trial on local Seestar series

Plan to commit and publish before code on `codex/essai-seestar-elargi`. Available manifest describes two same-field sessions. Batch expands examined windows; it promises neither field diversity nor independent nights. Criteria fixed before any new search. A candidate or real positive control is not guaranteed.

- ES1: select only from existing manifest, without rereading archive. Group with old 1800 s rule; rank first two sessions by decreasing count, then identifier. In each, fix two windows at nominal starts 0 and 2400 s from first date. Choose eight frames nearest start + 300*k, ties by date then frame_id. Require distinct indices and hashes, primary HDU, no declared stack, steps 240–360 s and duration 1800–2700 s; no image shared between a session's windows. Preserve every refusal without seeking a replacement window.
- ES2: freeze selections and hashes before copying. Look for same hashes in already known local worksets. Copy those local sources first; only for missing files, `rb` reading of exact manifest paths on USB, without enumeration. Check historical/source/copy/source hash and size/date before/after. Outputs only in new `local/`. Absent storage or changed file: context unavailable, without changing plan or original. Subsequent analyses must never access storage.
- ES3: new batch pilot in `examples/seestar_survey.py`. Plan, synthetic-demo and run commands; historical code reused unchanged. Prepare each local group through `slow_motion_profile.prepare`, preserve registration checks and freeze models. Compare reference 5 and variant 3 on same planes and models through existing functions. Same threshold 5 × noise, kernel, filters, mask, margin, cap 500, slow associations and cap 100000. No added real point, model replacement or tuning after results.
- ES4: progressive JSON log, candidate reports sealed per series, summary CSV, computation duration and bytes read from copies (not measured disk throughput). Distinguish zero candidates and unknown count; preserve blocked series and errors. Check linked files and hashes before drawings. Do not sum candidates between profiles as distinct objects or infer false-alert rates or real sensitivity without independent truth. No external catalogue or assumed object identity. Natural positive control stated not performed without an independent local reference.
- ES5: `examples/plot_seestar_survey.py` for calculated summary, static images and GIF of both profiles through historical drawing tool without new search. Privately examine natural candidates if present, keep status to review. New real figures private; no new public real media. Entirely synthetic public illustrations. Optional animation and static/text equivalents; no fabricated motion on observations.
- ES6: `examples/make_survey_demo.py`, two synthetic sixteen-image sessions, eight views per window, four series. Seeds 2026112701/2026112702, irregular stellar positions from historical recipe, rotation/translation and one synthetic moving object at 30 arcseconds/h, native peak 240, times spaced by 300 s. Object is for teaching, not a natural positive control. Entirely synthetic `tests/test_seestar_survey.py`: selection without storage, duplicates/cadence/refusals, changed copies and wrong workset associations, frozen parameters, progress/unknowns and drawings without search. No tuning on real-data results.
- ES7: compatible version `0.15.0-alpha.1`, Python package `0.15.0a1`. Update VERSION, metadata, CHANGELOG, README, INSTALL and GOVERNANCE, without tag or release. Guide `docs/ESSAI-SEESTAR-ELARGI.md`, tutorial and beginner pathway: terms explained before use, exact commands, results/errors, limits and described calculated images. Follow `docs/REDACTION-ACCESSIBLE.md`, without claiming full compliance or child comprehension.
- ES8: targeted tests, then full suite, run synthetic pathway and four selected real series, visual inspection and old-file hashes. Reproduce from clean commit reusing local copies, without new USB reading. Compare selections, candidates, measurements and figures; computation durations may vary and remain published as private local measurements. Licence/link/privacy audit, coordinator review, PR, then integration and remote/local main check. Historical trials not all rerun; no scientific qualification or independent validation claimed.

ES2/ES7 clarification to publish before its code: add `examples/copy_survey_worksets.py`. Copy preparation must be publicly reproducible rather than depend on private helper. Command reads plan and optional list of known local worksets, prefers a verified local copy, then copies only missing selected paths read only. Produces index expected by pilot, preserves per-series errors and refuses existing destination. A changed local copy remains refusal; it does not trigger silent archive replacement. No storage traversal. Add synthetic copy and refusal tests. Clarification changes neither selection, thresholds, models nor profiles. Cumulative copy size is input volume; it does not measure every byte actually read by calculations.

Batch 27 implementation, prior plans published **`29665f3`** and **`4d3f677`**:

- ES1/ES2: four fixed windows, eight frames each and 32 distinct contents. Sixteen existing copies reused and sixteen extra sources read in `rb` only at manifest USB paths. Historical/source/copy/source hashes, size and modification date checked; no storage traversal or writing. Public copy pilot also exercised from local copies alone.
- ES3/ES4: four alignments available and eight searches available. **Zero candidates in every series and profile.** Parameters, shared models and historical engines intact. No new real-background injection, external catalogue, natural positive control or scientific-sensitivity claim. Sessions remain same-field, without proof of multiple independent nights. Progressive reports, unknowns, hashes, local times and volumes preserved.
- ES5/ES7: three public PNGs and a GIF calculated on first synthetic example; static views and descriptions, optional animation. New real figures private. Seven documented commands return 0. Version `0.15.0-alpha.1`, installed Python package `0.15.0a1`, without tag/release; guide, tutorial and beginner pathway updated following writing rules.
- ES6/ES8: 17 pilot tests pass in 60,04 s, then four extra copy tests in 47,00 s. Duplicate test mixed hash and HDU identifier: test correction, without changing selection. Source change during verification triggers integrity stop; resume with frozen sources. Private plan linked to this code hash, with same selections and copies. First helper keeps old link and refuses real search; incomplete folder preserved. No threshold changed after real-data results.
- ES8, first full pathway verification: **461 monitored old files** and five CC0 media files intact. Zero external/analysis-network access, real-pixel rewriting, NPY or real addition. Seven commands create 32 new synthetic sources, 32 synthetic copies and 32 identical real copies from local cache. Audit of 271 public files, licences, links, seven commands and 102 old Python files (except version metadata), plus four pinned Photutils sources. Coordinator review; final global tests, reproduction and publication to detail after execution.

Final suite: **689 tests passed in 367,19 s**, including 21 new synthetic cases. Reproduction from clean commit **`86410ab`**: same seven zero codes, identical selections and models. The 32 synthetic sources, their 32 copies and 32 real copies identical. Eight comparison reports give same measurements and proposals for sixteen searches. Full reports/CSVs may differ by paths and computation times; durations are not an equality criterion. The **58 media files** identical, including four public. The 461 monitored old files and five CC0 media files remain intact, without USB reading or analysis network during reproduction. Parameters and 102 old Python files (except version) unchanged, four pinned Photutils sources. Public audit of 271 files and seven commands. No real candidate or natural positive control; scientific limits remain explicit. Coordinator review. Last changes after reproduction concern Markdown only.

Publication through [PR nº 10](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/10), with 22 reviewed files. Integration preserves both prior plans and evidence. No automatic GitHub check configured in repository; local tests. Final check compares `main` on GitHub, remote reference and local copy. No tag or release created.

## Batch 28 — prepare a real positive control with a comet

Plan dated 18 November 2026 to commit and publish on `codex/controle-positif-reel` before code. Maintainer reports a comet; local exploratory inventory mentions two designations, including one series long enough to attempt preparation. An OBJECT label is not independent identification. Expected completion: reproducible selection, verified copies, conditional reference and decision sheet, or explained refusal. This batch prepares a future control; it does not promise positive detection.

- CP1: read only already local exploratory `inventory.json` and `summary.json`. Preserve hashes and old schema without claiming it contains historical image SHA-256. Explicitly recognize aliases C-2023 A3/C/2023 A3 and C-2021 S3/C2021 S3 (PANSTARRS). Group individual primary frames by folder, normalized object, declared date and available configuration; split at gaps >1800 s. Preserve counts, raw dates and exclusions privately, with size and cadence, without rereading storage.
- CP2: rank groups by decreasing count, then date/folder; prioritize designation C/2023 A3 authorized for reference. Fix eight frames with frozen profile: spacing 240–360 s, duration 1800–2700 s. Simply rounding to 300*k landmarks may violate cadence. Use deterministic search: first chronological start with an eligible sequence; for that start, minimize sum of absolute deviations from 300*k landmarks, then break ties by lexicographic indices. No threshold changed or window chosen after image or ephemeris results. Keep too-short and refused groups.
- CP3: `examples/prepare_positive_control.py`, plan, copy and evaluate commands. Copy only eight fixed manifest paths, without USB traversal. Check expected sizes and dates/headers; establish new source/copy/source hashes with preserved size/modification date. State absence of historical pixel hashes. Old archives and reports intact. No source reading after copying; no FITS writing except new local copies or new entirely synthetic images.
- CP4: `examples/fetch_control_ephemeris.py`, explicit minimal query to official JPL Horizons HTTPS API. Received authorization: only C/2023 A3 name and eight selected dates/times; geocentre `500@399`, no field or terrestrial coordinate, image or other header. Build parameters from closed list using verified plan; explicit authorization option for public command. Local raw cache, parameters, timestamp and hash; reject ambiguous/error responses and unrecognized formats. One sequential query, without automatic alternative provider. Dates conditionally interpreted as UTC, without applying unproven time-zone or mid-exposure correction.
- CP5: read frozen response offline: eight dates, astrometric coordinates, velocity components and geocentric distance. Check units, designation, date correspondence, finite numbers and provenance. Compare norm of velocity components to slow profile's 5–120 arcseconds/h domain, without changing engine. Also evaluate cadence and copy metadata. Missing reference keeps values unknown. Geocentric coordinates, unqualified times, unvalidated WCS and unverified comet nucleus cannot certify identity, position or visibility. No invented instrumental magnitude threshold.
- CP6: produce JSON/CSV and control sheet with satisfied, blocking or unknown conditions. `positive_control_validated` remains false in this batch. No detection, registration or association calls on comets; expected positions are not supplied to an engine. If speed outside domain, preserve result and prepare needs for a future suitable trial, without asking to relax thresholds. If compatible, describe evidence still needed before a blind trial. Do not confuse preparation and actually successful control.
- CP7: `examples/make_positive_control_demo.py` and `examples/plot_positive_control.py`. Entirely synthetic exercise: eight Bayer images and invented reference at 250 arcseconds/h, explicitly outside current domain, plus missing reference as unknown case. Seeds 2026112801 and invented dates; no network query for demo. Calculated public figures: preparation decisions, speed comparison and static synthetic views; animation optional only if useful. Real-copy views, dates, observed designations, coordinates and detailed JPL responses remain private.
- CP8: `tests/test_positive_control.py`, synthetic development data distinct from demo. Verify grouping, deterministic selection with gap, refusal of cadence/duplicates/dangerous paths, copies and changed files, absence of search, query limited to eight dates without location, missing/out-of-domain reference cases, units and erroneous responses, evidence integrity and drawings without extra scientific calculation. Targeted tests, then full suite. Python sources with GPL notice and copyright holder.
- CP9: compatible version `0.16.0-alpha.1`, package `0.16.0a1`, without tag/release. Illustrated guide `docs/CONTROLE-POSITIF-REEL.md`, TUTORIEL, beginner pathway, SOURCES and other relevant MD. Define comet, nucleus, ephemeris, assumed UTC and geocentre in short sentences; exact commands, errors, text alternatives and limits. Primary JPL references and accessible-writing rules; no child comprehension or full compliance claimed.
- CP10: run synthetic pathway, prepare selected real series and make only authorized query; preserve refusal if dependency missing. Guards against storage writing, analysis network outside explicitly authorized JPL query and old-data modification. Reproduce from clean commit with copies and cached response, without USB or network. Check historical parameters/engines, hashes, licences, links and privacy. Coordinator review, PR publication, integration and comparison of GitHub/remote/local main. No successful natural positive control or independent validation claimed without required evidence.

CP3/CP5 clarification to publish before its code: a copy may be intact while its batch fails historical configuration contract. Separate these states in preparation; preserve contract refusal and reason, without changing rules or headers. Allow `copy --local-workset` to link already established verified copies to preparation, without rewriting them or rereading storage. Revalidate sizes, hashes and metadata against plan before reuse. Add configuration-refusal and changed-copy tests. Authorized query remains limited to same eight dates and same designation.

Batch 28 implementation, prior plans published **`3799e33`** and **`a3b66df`**:

- CP1/CP2: local exploratory inventory reread without storage; short groups preserved. Eight frames fixed by deterministic selection, cadence 240–360 s and duration 1800–2700 s. Simply choosing neighbours of landmarks would have violated cadence; limits unchanged. No selection after examining ephemeris or pixels.
- CP3/CP5: eight copies created by `rb` reading only fixed paths, without USB traversal. Source/copy/source hashes match and old metadata checked; absence of historical pixel SHA preserved. Historical contract refuses configuration despite copy integrity. Plan clarification separates these states before code. Reuse local copies without new source reading or FITS rewriting; refusal and headers intact.
- CP4: one authorized JPL query, limited to name and eight dates, geocentre only. No field or terrestrial site transmitted. Response received, but first reader expects a Julian column absent from received calendar format. Support for both documented formats, then offline resume using same response; old receipt and response preserved. Identical query parameters, no new query. API documentation 1.3, received signature 1.2; units and columns checked.
- CP5/CP6: conditional geocentric speed outside 5–120 arcseconds/h domain, with configuration refusal. Clock, absolute geometry and central reference point remain unqualified. Preparation completed, **no natural positive control validated**, no new detection, registration or association. Real-data details remain private.
- CP7/CP9: entirely synthetic exercise and three public PNGs, reference at 250 outside domain, plus no-reference case kept unknown. Synthetic positions made consistent with speed and independent test added; no real reference or rule changed. Alternative text, static descriptions, commands, errors and limits following writing rules. Version `0.16.0-alpha.1`, installed Python package `0.16.0a1`, without tag/release.
- CP8/CP10: **39 new synthetic tests passed in 5,81 s**. Nine offline commands return `0,2,0,2,0,0,0,2,0`; codes 2 preserve unvalidated control. Guards preserve **163 old files** and five CC0 media files, without source/evaluation-network access, real/NPY writing or search. Audit of 280 public files, licences/links, nine commands, 107 old Python files except version and four pinned Photutils sources. Final global suite, reproduction and publication to detail after execution. Coordinator review, without independent validation or scientific qualification claimed.

Reproduction from clean commit **`f189c22`**: same nine expected codes, eight synthetic sources and eight copies identical, eight real copies intact and reused. Selections and decisions of three preparations and their three CSVs identical; JSON paths and provenance metadata may vary. The **nine PNGs** identical, including three public. Initial raw JPL response identical, without new query. The 163 monitored old files and five CC0 media files remain intact, without storage/network, real/NPY writing, detection, registration or association. No natural positive validation; refusals preserved. Changes after reproduction concern Markdown only.

Final global suite: **728 tests passed in 341,74 seconds**, including 39 new synthetic tests. No natural positive control is validated.

Publication through [PR nº 11](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/11), with 22 reviewed files. Both prior plans and evidence preserved. Local tests; no automatic GitHub check configured in repository. Final check compares `main` on GitHub, remote reference and local copy. No tag or release created.

Alpha.5 software delivery: [PR #43](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/43). Plan T1-S2B before any further measurement. S2A scientific limits remain unchanged.
