# Trace stops without changing the nuisance calculation

[Version française](../TRACER-ARRETS-NUISANCES-T1.md).

**Separate next stage.** The [derivative audit](AUDITER-DERIVEES-NUISANCES-T1.md) compares changes around the received fixed points.
It preserves these trace results and runs no new nonlinear optimization.

**Purpose.** Recover stopping information missing from S16, after full reproduction of retained results.
This path accompanies `0.17.0-alpha.21`, package equivalent `0.17.0a21`.
The [S2D-17 plan](../../ROADMAP.en.md#t1-s2d-17--trace-twenty-solver-stops-without-changing-the-calculation) fixes twenty replays and their order.
**Execution status: complete on the twenty retained fictional cases.** Section 6 separates results from the planned contract.

The path is intended for a beginner, from age 10 with support.
An adult can explain the diagram before the commands.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Have the retained S16 plan, its five sealed phases and complete assembly.
The [S16 guide](PROFILER-INFORMATION-CENTRE-T1.md) describes these products; reconstructing them stays a separate path.
Section 4 paths designate already retained fictional outputs, without disk exploration.
This lot generates no image and reads no real data, FITS, truth, USB archive or catalogue.
Sources, thresholds, masks, guides, weights, initial nuisances and all `400` S16 results stay retained.
The separate tool `examples/trace_stellar_nuisance_stops.py` adds no `gar` command.

## 1. Understand a success message

A solver is a numerical method that seeks parameters.
Its success message indicates a satisfied stopping condition, not proof that no improvement is possible.
Imagine a search stopped by a planned rule: finishing under that rule does not establish the best result everywhere.
A stop’s cause must be described through information actually retained.

S16 contains nineteen cells whose objective and physical shape did not change despite reported convergence.
The exact internal TRF vector and historical stop details are missing.
This retained physical shape therefore does not establish identical bits in the old internal vector.
Bits are the `0` and `1` used to represent numbers in the computer.
A gain control is added: the first case in S16 order, without selecting the largest gain.
This known selection stays exploratory, without blindness or general performance measurement.

| Planned workload | Count |
|---|---:|
| Known unchanged cells | `19` |
| Gain control, first in S16 order | `1` |
| Nuisance replays / complete results to reproduce | `20 / 20` |
| Existing fictional images used | `3` |
| New free centre / additional model evaluation | `0 / 0` |

The three images are `c0-r0`, `c0-noiseless` and `c7-noiseless`.
All twenty identifiers and their order are fixed in the published plan.
No image, position, initial nuisance or alternative optimization is added.

![Fictional conceptual diagram: twenty identical replays, twenty complete gates before any stopping diagnostic](../images/arrets-nuisances-t1.svg)

**Read without the image.** A known selection contains nineteen cells and one gain control on three retained fictional images.
A relay passes the same call to the solver and retains its result object.
All twenty complete results must reproduce S16 before stop diagnostics are read.
One failed gate blocks their release; results and reasons stay retained.
After twenty matches, stopping details are transcribed, without an additional model call.
The diagram shows no image, measured result or application screenshot.

## 2. Observe the same calculation

The relay replaces only `least_squares` within a copy of the engine namespace used by S16.
That namespace groups the functions and parameters available to calculation.
It passes the exact call to the original function and retains a reference to the returned object.
No parent global is modified.
The relay adds no residual, Jacobian, gradient, solver, callback or model-evaluation call.
A callback is a function called during calculation; no new callback is installed here.

S16 retains its usual final reevaluation and counters.
Do not remove an existing evaluation to compensate for a new diagnostic read.
The three fictional arrays and their proxies are reconstructed under the same pinned sources and parameters.
No reoptimized zero, better result or other start replaces historical initialization.

Solver result references are retained without reading diagnostic fields before the global gate.
This separation distinguishes calculation reproduction from interpretation of new information.

## 3. Reproduce all twenty results before diagnostics

Preparation checks the S16 plan, zero phase, four sealed profiles and complete assembly of `400` cells.
Reference results come from original phase JSON, never the comparator’s enriched rows.
Each case retains its complete result, baseline, parameters and descriptor before pixel access.
The baseline is the reference result fixed before replay.

Structures, types, integer counters, statuses, reasons and absences must be identical.
Finite floats follow `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, including equality.
No field projection, averaging or selection simplifies this gate.
A disagreement interrupts the batch, retaining its reason, produced results and unprocessed cases.
Do not extract partial diagnostics or tune calculation to pass the gate.

Only after twenty equivalences does the receipt transcribe fields already returned by the solver.
A required missing or nonfinite field makes the product incomplete, without zero substitution.
Cost relations, dimensions and counters are checked without reevaluating the model.

| Fields retained after the gate | Meaning and limit |
|---|---|
| `status`, `message`, `success` | Numerical stopping criterion and reported convergence, without global guarantee |
| `optimality` | Numerical measure related to the gradient, used in a stopping criterion |
| `x`, `grad`, `active_mask` | Three nuisance coordinates, their gradient and active bounds |
| `jac` | Residual Jacobian with respect to these three coordinates |
| `fun`, `cost` | Residuals and cost already returned by the solver |
| `nfev`, `njev` | Retained evaluation counters, without a new calculation |

The gradient describes local objective variation with parameters.
The Jacobian describes residual variation; these fields concern three nonlinear nuisances after projecting four coefficients.
They provide no centre covariance or new covariance for the full nine-parameter model.
`optimality` supplies neither a confidence interval nor a global-minimum guarantee.

## 4. Prepare, trace, then summarize

**Additional conditions.** Publish and seal code, tests and environment before the twenty selected replays.
To reproduce this tool, use a clean copy of freeze `204269c375b51078e69e48e234381bbb52c1efba`, version `0.17.0-alpha.21`.
Use PowerShell at the root, with the `.venv` interpreter and numerical dependencies fixed for S16.
These versions are Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Retain source, library and interpreter fingerprints, with numerical configuration.
Choose new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
Thread variables request one calculation thread, without guaranteeing its application.

Each phase is sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB.
Keep more than `1` GiB available memory and more than `3` GiB free on C:.
Confirm each phase has ended before the next; commands do not replace this external monitoring.

1. Prepare the selection from retained S16 JSON.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py prepare $planS16 --expected-plan-sha $empreinteS16 --zero local/profil-centre/zero --profiles $profils --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --output local/arrets-nuisances/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and writes `plan.json`, from JSON and its seals only.
It fixes twenty cases, without reading pixels or truth or following an arbitrary path.
A SHA-256 fingerprint identifies file bytes; it gives them no scientific quality.

2. Calculate the fingerprint of the only prepared trace plan.

```powershell
$empreintePlan = (Get-FileHash .\local\arrets-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** The fingerprint contains `64` hexadecimal characters linked to plan bytes.

3. Replay all twenty cases without changing their calculation.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py trace local/arrets-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/arrets-nuisances/trace
$LASTEXITCODE
```

**Check.** A complete trace returns `0` and writes `trace.json` with its `progress.jsonl` journal.
Diagnostics are released only after all twenty complete reproductions.
Code `2` signals an incident, failed gate or incomplete product; retain messages and partial products.

4. Calculate the fingerprint of the only final receipt to summarize.

```powershell
$empreinteTrace = (Get-FileHash .\local\arrets-nuisances\trace\trace.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace
```

**Check.** An incomplete receipt does not become an interpretable trace because its fingerprint can be calculated.

5. Summarize the trace without a numerical engine or pixels.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py summarize local/arrets-nuisances/trace/trace.json --expected-trace-sha $empreinteTrace --output local/arrets-nuisances/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and creates `summary.json`, bilingual `report.md` and described `stops.svg`.
This phase uses the standard library; it reads neither pixels nor truth and produces no covariance.

6. Read final receipt counts and gates.

```powershell
$synthese = Get-Content .\local\arrets-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, products_valid, exit_code, equivalence_gate_passed, diagnostics_released, diagnostics_complete, sources_unchanged, inputs_unchanged, native_modules_imported_by_summarize, truth_opened, truth_hashed | ConvertTo-Json
$synthese | Select-Object best_cell_selected, historical_decisions_changed, new_covariance_computed, physical_cause_inferred, real_images_authorized, global_minimum_verified, old_receipts_requalified | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\arrets-nuisances\summary\report.md
```

**Check.** The expected schema is `gar-stellar-nuisance-stop-summary-1`.
Plan and trace schemas are `gar-stellar-nuisance-stop-plan-1` and `gar-stellar-nuisance-stop-trace-1`.
A complete product retains twenty cases, matches and diagnostics, without a free centre or additional model evaluation.
An absent field stays absent, never zero.

## 5. Retain limits and incidents

Solver success does not establish the absence of a possible improvement.
A relationship between a stop and known cases stays descriptive, without cause probability or real-data validation.
The trace selects no best point and readmits no result.
It creates no new centre, interval, covariance diagnostic or alternative setting.
Reproducing retained outputs does not reconstruct bits of an old unrecorded TRF vector.

| Incident | Useful action |
|---|---|
| Different fingerprint, lineage, phase or retained result | Stop preparation; retain the difference, without substitution. |
| One full reproduction fails | Stop; retain reasons, produced and unprocessed cases, without extracting diagnostics. |
| Required stopping field missing or nonfinite | Retain incomplete status; do not invent a value. |
| Refusal before output-folder creation | Retain `stderr` and failure code. |
| Incident after folder creation | Retain the journal, possible `failure.json` and partial products. |

No tuning is allowed after replays begin.
Real H2, readmission, clock, identity, motion and the archive survey remain outside this lot.

**Short check.** Twenty gates precede reading twenty diagnostics.
An observation call must not add a model evaluation.
A success message is not proof of a global minimum.

## 6. Results of 17 December 2026

Freeze `204269c375b51078e69e48e234381bbb52c1efba` preceded replays; no scientific code changed after that freeze.
The tool retains SHA-256 `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae`.
An initial run gave `53` passing tests and one failure in a test example’s grid.
That grid was corrected and the targeted check rerun; all `54` tests pass in the clean copy.
Preparation, tracing and summarizing are complete and all return `0`, in this order.

| Item observed in receipts | Count |
|---|---:|
| Retained fictional images | `3` |
| Nuisance replays / complete reproductions | `20 / 20` |
| Diagnostics released after the global gate | `20` |
| Free-centre fits | `0` |
| Additional model / residual / Jacobian / gradient evaluations | `0 / 0 / 0 / 0` |

Internal review confirmed all twenty complete dictionaries and diagnostics, without reevaluating the model.
No active bound is recorded in these cases.
The usual evaluations required for twenty replays stay counted; the relay adds none.
Result references were read for diagnostics only after all twenty complete matches.

| Retained case group | Count | Solver `status` | Indicated stop | `nfev / njev` |
|---|---:|---:|---|---|
| Known unchanged cases | `19` | `3` | `xtol`, small-step criterion | `11–14 / 1` |
| First gain control | `1` | `2` | `ftol`, cost-change criterion | `5 / 5` |

These internal solver statuses differ from command exit codes, which are `0` here.
Solver counters do not replace S16’s residual-call counter.
`success=true` describes a satisfied stopping criterion, without guaranteeing a small gradient or minimum.
Reported `optimality` values exceed `gtol=1e-8` for all twenty cases.
This number is neither a centre error nor a precision in pixels.
Messages explain a numerical stop; they establish no physical cause or real-data qualification.

`complete`, `products_valid`, `equivalence_gate_passed`, `diagnostics_released` and `diagnostics_complete` are `true` at the final integrity check.
`sources_unchanged` and `inputs_unchanged` are also `true`.
`truth_opened`, `truth_hashed` and `native_modules_imported_by_summarize` are `false`.
`best_cell_selected`, `historical_decisions_changed`, `new_covariance_computed`, `physical_cause_inferred`, `real_images_authorized`, `global_minimum_verified` and `old_receipts_requalified` are `false`.
The trace describes three nuisances after projecting four coefficients; no centre covariance or new admission is produced.
The known selection stays exploratory; it supplies neither probability, general performance nor validation of real H2.
The new vector `x` is retained in this replay.
The exact S16 TRF vector was not recorded; its bits remain unknown.
No new position is adopted; the cause of these stops stays unknown.
A future check of derivatives and numerical scaling remains to be prepared under a separate plan.

Reads of only authorized JSON receipts and the synthetic report were checked, without an additional scientific command.
The previous `85` chapters are retained byte for byte; all six PowerShell blocks stay identical across all four texts.
All ten local guide targets and their anchors were checked.
The public conceptual diagram stays separate from the calculated summary; its wide and narrow renders were inspected.
Evidence stays in `local/s2d17-control/docs/`.
This review is not a global accessibility audit, GitHub reader keyboard trial or beginner trial.
