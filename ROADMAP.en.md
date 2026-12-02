# Roadmap

[French source](ROADMAP.md). Source commit: `f6053ce96cfc45ba123f31c8d8d0bdcc0ab3b149`.
**PARTIAL translation in progress.** This English version covers only the introduction and the “Resuming work on 28 November 2026” section (source lines 1–417). The following sections are not yet translated here.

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

