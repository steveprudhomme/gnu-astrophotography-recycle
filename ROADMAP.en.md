# Roadmap

[French source](ROADMAP.md). Source commit: `f6053ce96cfc45ba123f31c8d8d0bdcc0ab3b149`.
**PARTIAL translation in progress.** This English version covers source lines 1–1261, from the introduction through the end of work batch 11. The following sections are not yet translated here.

The phases follow their dependencies and completion criteria, without invented deadlines.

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

### Plan BI-02, batch B — translate the main pathways and rules

Plan dated 2 December 2026. Publish and verify before the new mirrors.
Goal: make complete documents accessible in English, preserving all their commands, dated evidence and limits.
Translation does not rerun old analyses or declare the entire application or its figures already bilingual.

- [ ] **BIB-01 — Freeze the sources.** Coordinator: French source and hashes at the published plan's commit, six explicit pairs. No changes to Python sources, parameters, results or data. Application `0.17.0-alpha.3` retained; no FITS/USB, catalogue or astronomical query.
- [ ] **BIB-02A — Translate ROADMAP in full.** Plan agent, branch `codex/bilingue-roadmap`, local folder `bilingue-roadmap-worktree`: `ROADMAP.en.md` only, from the frozen source. Every section, task, dated state, number, identifier and caveat, without summary or deletion. French links labelled when a mirror is unavailable. Progress by complete sections; unfinished parts remain clearly marked on their branch.
- [ ] **BIB-02B — Translate the tutorial in full.** Pathway agent, branch `codex/bilingue-tutoriel`, folder `bilingue-tutoriel-worktree`: `docs/en/TUTORIEL.md` only. Every chapter and subsection, strictly identical commands, alternative text and descriptions in English. Keep original media and historical English companions, without presenting them as a new test of old exercises. Preserve historical versions and criteria; explain their dated scope.
- [ ] **BIB-02C — Translate four rules and journal pages.** Rules agent, branch `codex/bilingue-parcours`, folder `bilingue-parcours-worktree`: `AGENTS.en.md`, `CHANGELOG.en.md`, `JOURNAL-CANDIDATS.en.md`, `docs/en/REDACTION-ACCESSIBLE.md`. Complete text, faithful rights/assignments and bibliographies. The AGENTS mirror is informational; AGENTS.md and the maintainer's instructions remain the operational rules, without new authorization. Writing references retain their consultation dates and 2027–2028 distinctions.
- [ ] **BIB-03 — Preserve exact elements.** Each translator preserves code blocks, filenames, commands, keys, statuses, units, numbers and proper names. Glossary vocabulary, simple sentences, nearby definitions, same results and uncertainties. Do not translate command strings or official bibliographic titles. No old exercise or download executed. No commit, branch change or publication by agents.
- [ ] **BIB-04 — Verify and link complete groups.** Coordinator: checks of sections, tasks, numbers/code, links/anchors, images and licences; internal cross-review. Add reciprocal language links only with the complete mirror, adjust links in English pages and BILINGUISME tracking. Tutorial chapter 57 in FR, then EN mirror, with the existing language-choice diagram and descriptions. Long-document translators' frozen sources remain available despite intermediate publications.
- [ ] **BIB-05 — Publish verified progress.** Commits/push of concrete steps and separate PRs for completed groups, GitHub/remote/local verification. Long mirrors may be saved by section, but are not claimed complete or merged as such before full checking. Static reproduction from a clean commit; existing dated inventories intact. Separate new scope inventory if useful, without equivalence certification. No tag/release.

Isolated assignment: the three agents do not change French sources or one another's work. The coordinator manages branches, integration and report additions.
Completion criterion: six faithful complete mirrors, navigation/language and scope verified; original commands/images intact, no claim of child testing or full compliance.
Quota is checked at resume points; stop at the first safe point with 75 % available or less. An unfinished document keeps its progress clearly marked; no false completeness.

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
- [ ] **BI-02 — Translate Markdown.** Cover README, ROADMAP, installation, contribution, governance, security, versioning, changelog, contracts and guides. Distinguish current states and dated history. Explain legal texts in both languages while preserving their official reference version.
- [ ] **BI-03 — Translate the complete pathway.** Provide tutorial and start-from-zero guide in FR/EN, with the same steps, commands, expected results, errors and limits. Apply project writing standards and the teaching goal for ages 10 and up in both versions, without invented certification or user trial.
- [ ] **BI-04 — Localize the application.** Plan language choice for help, error messages, readable reports, galleries, buttons and labels. Preserve technical identifiers, commands, FITS keywords and machine-format keys; document their meaning in both languages. Fix the contract and SemVer version before any public change.
- [ ] **BI-05 — Adapt images and publications.** Produce FR/EN captions, descriptions and text alternatives. Adapt diagrams from their sources and keep values identical. Screenshots remain authentic; a French screenshot may receive an English description. Plan articles, abstracts, examples and community content, with equivalent results and scientific caveats.
- [ ] **BI-06 — Maintain parity.** Link language versions and track their last synchronization. Check links, commands and equivalence of numbers, units, statuses and limits. Plan checks for missing translation and human language review when available, without presenting it as already done.

Rollout will be planned and published in batches, with illustrated documentation and suitable checks.
Translation preparation can follow C5; it must not hide corrections or scientific preparation still needed.

## Code review and bilingual teaching comments

Additional maintainer request of 2 December 2026: review the code and comment on it as much as possible in French and English.

- [x] **RC-BI-01 — Map the review.** List modules, examples and tests; prioritize provenance, copy access, resources, resume, detection, identification and gallery. Keep a list of reviewed files, added comments, discovered defects and checks.
- [ ] **RC-BI-02 — Explain modules and functions.** Add detailed FR/EN docstrings and comments: goal, inputs/outputs, units, coordinate systems, assumptions, difficult steps, errors, invariants and scientific limits. Examples and tests also explain what they prove and do not prove.
- [ ] **RC-BI-03 — Preserve behaviour.** Separate annotations and functional corrections. A discovered correction receives its plan and regression tests before integration. Preserve historical results and recipes; identify every source-hash change and its effect on resume. Keep a readable record of frozen states.
- [ ] **RC-BI-04 — Verify and publish.** Check FR/EN comment equivalence, glossary names, GPL notices and suitable tests. Publish progress in stages, with clear status. An agent review remains internal and does not constitute independent scientific validation.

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
- [ ] **TR-02 — Protect data.** Reuse verified copies and copy only explicitly selected paths from manifests, if necessary. Keep storage devices read only, without unauthorized traversal or writing. Preserve hashes, provenance and historical unknowns; analyze only local copies.
- [ ] **TR-03 — Evaluate each series' possible use.** Separate exploratory detection, relative measurement, identification and qualified scientific measurement. An uncertain time may limit identification without automatically excluding all pixel examination. Quantify site-metadata differences and their effect according to use. Document every new rule without changing historical headers, criteria or decisions.
- [ ] **TR-04 — Prepare comparable images.** Check dimensions, Bayer pattern, saturation, mask, background and star shapes. Align stars with held-out checks and preserve transformations. Evaluate image differences, checking that the reference does not remove slow objects. Keep original pixels and coordinates for measurements; reserve resampled images for display when the contract requires it.
- [ ] **TR-05 — Define point-source and comet profiles.** Fix speed, shape and temporal-support domains suited to the families sought. Preserve the old engine and current brightness threshold for planned comparisons. Each additional profile will need its own separate plan, criteria and tests. No tuning after examining the held-out set to make a failure disappear.
- [ ] **TR-06 — Examine complete sessions.** Use time windows suited to available frames, with documented overlap when needed. Reconcile used frames, intervals and field areas actually examined. Handle duplicate candidates between windows or profiles without counting them as distinct objects. Keep short passages and unassociated cases as uncertain when they remain plausible.
- [ ] **TR-07 — Add streak search.** Detect segments in individual frames, measure orientation and length, then examine neighbouring images. Keep a card per streak and reasons for rejection or doubt. Do not impose the same temporal conditions on these streaks as on slow moving objects. Evaluate satellites, aircraft, cosmic rays and image defects separately.
- [ ] **TR-08 — Evaluate faint objects.** Test shifting and adding on a motion grid before possible integration. Measure recovery, false alerts, memory use and computation time. Explicitly limit the tried domain; do not promise recovery at every noise level. This extension follows validation of the first survey pilot.
- [ ] **TR-09 — Produce a local candidate gallery.** Supply original thumbnails, views aligned for display and GIFs when several frames show the passage. Add a static and textual equivalent to animations. Include positions, declared times, measured motion, uncertainties or limits, profile used, reasons for interest or doubt and links to original local files.
- [ ] **TR-10 — Compare candidates with references.** Plan small-body searches by field and date, then compare several positions and motions. For satellites, use orbital elements close to the image dates and a suitable propagation model. Check time, observing position, geometry and catalogue limits. Cache responses locally. Every external query must respect its specific authorization; batch 28 authorization does not cover new fields, sites or dates.
- [ ] **TR-11 — Review proposals and preserve statuses.** Distinguish probable artefact, candidate to review, plausible match, supported identification and unidentified. Check sensor defects, star residuals, clouds, saturation and other possible causes. An internal score does not become a reliability probability without calibration. No unmatched candidate will automatically be declared false or new; no automatic announcement or submission.
- [ ] **TR-12 — Measure coverage and misses.** Use known real objects and separate artificial additions on authorized copies or derivatives. Separate development data and held-out validation; freeze criteria before that validation. Report recovery, misses, unavailability and false alerts by speed, intensity, shape and background conditions. Intensity relative to noise will not be called calibrated magnitude. Synthetic results will not replace a natural positive control.
- [ ] **TR-13 — Move to batch processing.** Plan bounded memory, verified intermediate results, saved progress and resume after a stop. Reuse compatible calculations and cached references. Measure cost on a representative batch before choosing computation parallelism or hardware acceleration. Do not state a duration for the entire archive without these measurements. No catalogue or candidate will be silently truncated to meet a computation limit.
- [ ] **TR-14 — Deliver the survey report.** Reconcile every file with its state and every profile with its examined domain. Supply the gallery, references, parameters and versions needed for reproduction. Present uncovered domains and reasons for exclusions. A result without candidates will concern that measured domain; it will not prove the absence of every moving object in the archive.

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
The archive represents approximately 86,5 Go; the local disk initially has only approximately 7 Go free.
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

**Storage extension authorized on 18 November.** The maintainer also proposes D:, with approximately 24 Go free measured.
A dedicated private working folder may receive copies and reports there. Keep a 3 Go reserve and measure cost before wider use.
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

- [ ] Record streaks in local copies of both series, with their frames and hashes.
- [ ] Check declared times, site information and the link between pixels and sky. Do not qualify them by default.
- [ ] Download available historical orbits from SatChecker. Explicit authorization: only the observation date, without precise time, location, field or image.
- [ ] Check coverage and orbital-element dates; compare positions, orientations and durations locally if references allow it.
- [ ] Also examine aircraft, meteor and sensor-effect hypotheses. An unmatched streak remains unidentified.
- [ ] Keep measurements, responses and real-data illustrations private; document method and limits in the tutorial.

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

- [ ] Test a prototype of differences and Hough-accumulator line search on synthetic images.
- [ ] Reuse each series' eight existing models without refitting them; preserve masks and hashes.
- [ ] Produce differences, the maximum composite with frame index and per-frame proposals; measure angular-grid limits.
- [ ] Fix before the trial: threshold five times difference noise, angles from 0 to 179 degrees in one-degree steps, at least 30 votes, length of at least 24 reduced pixels; group neighbouring maxima without changing historical engines.
- [ ] Keep proposals, limits and real-data illustrations private. Document synthetic controls, successes and misses.
- [ ] Compare later with SGP4 trajectories only with available historical orbits and checked geometry; do not claim an identity from a detected line.

This prototype evaluates an adaptation of published steps; it does not fully reproduce the AMOS system or its performance.

First trial result: horizontal, diagonal and fixed stellar-background synthetic controls checked before real images.
The 16 frames are processed with existing models and unchanged hashes. Frame 8 of series 3 gives seven line fits, mainly on the same large visible streak.
The grid does not recover the faint streak in frame 3 and proposes no line in series 4; these misses are preserved.
Maximum composite and frame index recorded privately. No orbital comparison or confirmed identity; SGP4 and geometric qualification steps remain open.

### Initial project tasks

### Targeted orbital comparison — prior plan

On 18 November 2026, the maintainer asks to continue comparison of series 3 and 4 only.
At that date, the general survey remained paused. Preserve old trials and thresholds.

- [ ] Retry the SatChecker historical catalogue through another HTTPS client, with only the already authorized date; record access, pagination and age.
- [ ] Check whether already local registration and reference WCS allow linking series 3 to the sky; check hashes and models used.
- [ ] Measure endpoints in original pixels and prepare a celestial check, without treating this preparation as identification.
- [ ] If a suitable catalogue is available, calculate SGP4 passes locally at the declared location; preserve errors, time ambiguities, angular differences and competing hypotheses.
- [ ] Without a usable catalogue, preserve the “comparison not executed” state, a reproducible report and steps still needed.
- [ ] Document the result and its limits with an explanatory figure without private data published.

### Historical tasks

### Targeted closure of series 3 and 4 before the large survey

Assignment dated 18 November 2026: complete examination of the 16 frames and stop before any restart of the general archive.

- [ ] Preserve paused code and results; use only local copies and the already received historical catalogue.
- [ ] Locally convert CGVD28 map elevation with a documented geodetic grid; keep unknowns about terrain, telescope height and horizontal reference frame.
- [ ] Examine every frame and create an illustrated register of proposed streaks, including initial Hough misses. Keep earlier engines and results.
- [ ] Evaluate a separate line-integration addition, on planes reduced from four native pixels: angles every 0,5 degree, support of at least 100 cells, threshold of eight robust accumulator dispersions. This score is not a probability and does not replace the historical threshold.
- [ ] Check the addition on synthetic controls before a real-data trial, then measure proposed streaks in native pixels; preserve ambiguities and possible false alignments.
- [ ] Check geometry on held-out stars to link each series to the sky; rank orbital hypotheses with uncertainties and without automatic confirmation.
- [ ] Evaluate compatible time ranges, under start/middle/end assumptions, from distinct passes. Do not qualify the clock using only passes used to choose identities.
- [ ] Produce private gallery and report, illustrated tutorial with public synthetic figures, updated Markdown and verified documentation publication.
- [ ] Mandatory stop after the targeted report: no launch of processing of the entire archive, no new USB copy, no instrumental acquisition.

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

