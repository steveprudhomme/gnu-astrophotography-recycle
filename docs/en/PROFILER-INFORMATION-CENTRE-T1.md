# Profile centre information on four fictional bases

[Version française](../PROFILER-INFORMATION-CENTRE-T1.md).

**Separate next stage.** The [stopping trace](TRACER-ARRETS-NUISANCES-T1.md) examines nineteen retained cases and one control.
It keeps these outcomes and verifies their reproduction before reading stopping conditions.

**Purpose.** Examine how shape and background can compensate for an imposed centre displacement.
This path accompanies `0.17.0-alpha.20`, package equivalent `0.17.0a20`.
It examines H2 from the [prepared protocol](PROTOCOLE-HYPOTHESES-T1.md#6-h2--profile-the-centre-with-free-nuisance-parameters).
The [S2D-16 plan](../../ROADMAP.en.md#t1-s2d-16--profile-centre-information-on-four-fictional-bases) fixes inputs, parameters and stops.
**Execution status: complete on the known fictional bank.** Section 6 separates observed results from the planned workload.

The path is intended for a beginner, from age 10 with support.
An adult can explain the diagram and algebraic control before the commands.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Have retained fictional H14 outputs, with intact manifest, condition `0/7` predictions and their seals.
The [H14 guide](DEPARTS-NUMERIQUES-T1.md) describes these products; the reserved H2 lot reuses its retained bank.
Section 4 paths designate these already available fictional outputs.
A separate public H14 rebuild is described if they are missing; a different input stays refused.
No real image, FITS, USB, astronomical request or D: write is involved.
H2 phases neither open nor hash generator truth, even during final assembly.
`examples/profile_stellar_centre_information.py` adds no `gar` command.

## 1. Fix a centre and let other parameters respond

A fit seeks parameters that reduce the difference between model and data.
A profile fixes a centre value, then adjusts only permitted parameters around that value.
Here, shape and background are nuisance parameters: they belong to the model but are not the centre being studied.
They are not errors to remove.

Imagine a mark on a flexible sheet.
Moving the mark and stretching the sheet can produce nearby descriptions.
To see what displacement changes, we fix it and observe the compensation permitted by the model.
This analogy represents neither an instrument nor a physical cause.

The grid centre is the already retained H14 fitted centre, never generator truth.
Each axis takes `[-0.5,-0.25,0,0.25,0.5] pixel` around this baseline.
A baseline is the reference result retained before this new calculation.
A cell fixes both centre coordinates; no free-centre fit is launched.
A cell outside historical bounds `guide±6 pixels` stays not executable, without relocation or replacement.

![Fictional conceptual diagram: retained centre, twenty-five-cell grid, local nuisances and sixteen-zero gate](../images/profil-information-centre-t1.svg)

**Read without the image.** A grid with five columns and five rows represents relative pixel offsets.
The central `(0,0)` cell carries the retained fitted centre; it is not known truth.
Within each cell, the centre stays fixed while shape and background are adjusted locally.
All sixteen zeros run before other cells; one failure blocks the other `384` cells.
Zeros are included in the `400` cells, without double counting.
The diagram contains no measured surface, photograph or application screenshot.

## 2. Retain the numerical problem

The four bases are `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless`, in this order.
Their native `00/01/10/11` groups form sixteen problems, anchored to sealed H14 zero-start results.
This bank is known: no blind study or independent data validation is claimed.

The guide, native window, radius `12`, global indices, native mask before parity and pixels stay fixed.
Median background and the D7 scalar proxy are reconstructed once per group on these exact pixels.
A proxy is a noise indicator; it must not be replaced with generator sigma `250 ADU`.
No weight, mask or median background is recomputed per cell.

The cell adjusts only `log_sigma_x`, `log_sigma_y` and `rho`: shape widths and correlation.
Their D7 bounds stay unchanged.
At every residual, linear projection solves four coefficients: positive response, constant and two background slopes.
Background columns remain `1,x-guide_x,y-guide_y`.
The imposed centre does not become a variable in this search.

Every cell starts from the same historical shape, without continuing from a neighbouring cell or better result.
Historical linear coefficients stay retained; projection solves them again, without using them as nonlinear solver starting parameters.
The residual is reevaluated at the final solution before retaining coefficients, without a cache from a perturbed derivative.

| Fixed setting | Value |
|---|---|
| Nonlinear / linear solver | D7 `TRF / BVLS` |
| Jacobian | Three points; `diff_step=1e-4` |
| Scale / loss | `x_scale=jac` / linear |
| Tolerances | `1e-8` |
| Evaluation / residual-call limit | `300 / 4000` |

The Jacobian describes how the model changes when its parameters change.
TRF adjusts the three shape parameters; BVLS solves constrained linear coefficients.
These settings define a local nuisance search, without a global-minimum guarantee.
H14, D7 and PRF sources, parameters, thresholds and earlier results stay retained.
The PRF describes the response of a light point within pixels.

## 3. Pass zeros before other cells

Objective `Q` is the weighted sum of squared residuals.
Reconstruction of the complete historical model must reproduce its retained `Q0` within `1e-6` relative.
Each profiled origin must also reproduce this `Q0` within `1e-6` relative.
An improvement beyond this tolerance is also a gate failure.
Do not replace the baseline or recenter the grid to pass the check.

Relative difference is `abs(a-b)/max(1,abs(a),abs(b))`.
One unreproduced zero blocks the other `384` cells.
A final increase beyond `1e-6` relative compared with the first residual stays an explicit failure.
Retain signed differences; a negative improvement is not artificially reset to zero.

| Planned workload | Count |
|---|---:|
| Retained fictional images / groups per image | `4 / 4` |
| Problems | `16` |
| Grid per problem | `5×5 = 25` cells |
| Included zeros, executed first | `16` |
| Other cells per image batch | `4×24 = 96` |
| Other cells, four batches | `384` |
| Total including zeros | `400` |

Retain `Q` with fixed nuisances, `Q` after linear projection at initial shape, and final `Q`.
Retain convergence, bounds, counts, parameters, failures and unexecutable cells with reasons.
These diagnostic results reevaluate no D7 admission.

## 4. Prepare the plan and produce profiles

**Additional conditions.** Use PowerShell at the root, with the specified `.venv` interpreter and sealed environment.
To reproduce H2, use a clean copy of freeze `53c980ed6355e2b2472bc7ad41a01906a669239f`, version `0.17.0-alpha.20`.
Publish and seal sources and tests before processing the four selected bases.
Fixed versions remain Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Retain fingerprints of libraries, interpreter and sources, with numerical configuration.
Choose new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
The three variables request one calculation thread, without guaranteeing its application.

Each phase is sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB.
Keep more than `1` GiB available memory and more than `3` GiB free on C:.
Do not start a dependent phase before the previous phase is confirmed finished.
Commands do not replace this external monitoring.

**Only if H14 outputs are missing.** Use H14 source frozen at `7c241e5`, with the dependencies above.
This separate rebuild creates the full bank and two complete prediction batches, never a fake partial receipt.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

```powershell
foreach ($condition in @(0,7)) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**Check.** Complete H14 phases return `0`; each prediction has its seal.
Generation creates `72` bases; both predictions process `18` images, with `360` clones and `16` direct controls.
These `376` H14 fits are separate from the `400` H2 cells; H2 does not add them to its counts.
H14 preparation writes and hashes its own answers within this separate generation step.
H14 predictions `0/7` and all four H2 commands neither read nor hash this truth file.
Do not run `H14 compare` or open or hash truth; only both sealed batches are required here.
Then proceed with these intact outputs; do not overwrite an earlier bank.

1. Prepare the plan from retained H14 JSON only.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py prepare local/departs-numeriques/bank --predictions local/departs-numeriques/predict-0 local/departs-numeriques/predict-7 --output local/profil-centre/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and creates `plan.json`, without reading pixels or truth.
It pins the manifest, two predictions and seals; no new bank is generated.

2. Calculate the fingerprint of the only prepared plan.

```powershell
$empreinte = (Get-FileHash .\local\profil-centre\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** The SHA-256 fingerprint contains `64` hexadecimal characters linked to plan bytes.
Do not open or hash a truth file for this step.

3. Check all sixteen origins before any other profiling.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py zero local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --output local/profil-centre/zero
$LASTEXITCODE
```

**Check.** A successful complete gate returns `0` and creates `zero.json` and `zero-seal.json`.
Code `2`, an unreproduced zero or an incomplete product stops the sequence.
Retain the incident; do not tune the baseline to pass the gate.

4. Profile the four image batches in fixed order.

```powershell
foreach ($imageIndex in 0..3) {
    $sortie = "local/profil-centre/profile-$imageIndex"
    .\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py profile local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --image-index $imageIndex --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Profilage interrompu / Profiling stopped: $imageIndex" }
}
```

**Check.** Each complete batch returns `0` and creates `profile.json` and `profile-seal.json`.
It retains this image’s `96` planned nonzero cells, without counting zeros again.
An out-of-bounds cell stays not executable; no point is moved.

5. Assemble profiles without truth access.

```powershell
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py compare local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --profiles $profils --output local/profil-centre/comparison
$LASTEXITCODE
```

**Check.** Complete assembly returns `0`, with `comparison.json`, bilingual `report.md` and `surface.svg`.
This phase imports no numerical calculator and neither reads nor hashes truth.
Code `0` indicates a complete product, without implicit scientific qualification.

6. Read retained counts and report.

```powershell
$comparaison = Get-Content .\local\profil-centre\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, zero_gate_passed, truth_opened, truth_hashed, native_modules_imported_by_compare | ConvertTo-Json
$comparaison | Select-Object new_covariance_computed, historical_decisions_changed, best_cell_selected, warm_starts_used, physical_cause_inferred, real_images_authorized, exact_nonlinear_hessian, global_nuisance_minimum_verified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 12
$comparaison.algebra_controls | Select-Object control_id, answers_match, numerical_fit_performed, physical_uncertainty_inferred | ConvertTo-Json
Get-Content .\local\profil-centre\comparison\report.md
```

**Check.** Separate `computed`, `not_executable` and `failed`.
The expected schema is `gar-stellar-centre-information-comparison-1`; `counts.free_centre_fits` is `0`.
Absences and unknown predictions never become zero.

## 5. Compare with a local approximation

Historical centre covariance includes links with other parameters; its block is marginalized.
No new covariance, confidence interval or cause probability is calculated.
The descriptive Gauss–Newton prediction is `I × deltaᵀ Ccentre⁻¹ delta`.
`delta` is the imposed displacement; `Ccentre` is the historical centre block.
The factor stays `I=max(1,Q0/(N−9))`, with historical degrees of freedom `N−9`, never `N−7`.
`N` names the retained value count.
An absent, singular or non-positive-definite block makes the prediction unknown, without zero substitution.

Gauss–Newton is a local approximation, not the exact nonlinear Hessian.
The Hessian describes problem curvature; these objects are not interchangeable.
A disagreement establishes neither a bug, physical cause nor absolute precision.
The nuisance profile stays a local solution, without proof of a global minimum.

**Fictional algebraic control.** With dimensionless scalars, set `Q=1+(x-u)^2+y²+0.01u²`.
Nuisance `u` can compensate for `x`; its profile is `1+x²/101+y²`, with block `diag(101,1)`.
The uncoupled control is `1+x²+y²+u²`.
These expressions explain compensation; they are neither photographs nor results from the four bases.

Retain deviations from the local model, signs and unknown cases, without selecting the best centre.
No admission, identity, orientation, UTC clock, motion or instrumental precision is inferred.
A future real H2 requires another published plan; T1 and the archive survey stay behind their gates.

**Short check.** Sixteen zeros belong to the four hundred cells.
The grid centre is the retained fitted centre, never truth.
A local approximation is not the exact Hessian.

## 6. Results observed on the four fictional bases

Freeze `53c980ed6355e2b2472bc7ad41a01906a669239f` preceded reserved execution.
The scientific program remained unchanged since initial publication `0f29751`.
An initial run gave `28` passing tests and one failing fixture.
After correcting that fixture, all `29` tests pass in the clean copy, with no skipped check.
Preparation, zeros, four profiles and assembly all return `0`, in this order.

| Item observed in `comparison.json` | Count |
|---|---:|
| Images / problems | `4 / 16` |
| Included zeros / other cells | `16 / 384` |
| Total cells / nuisance fits | `400 / 400` |
| Computed / not executable / failed cells | `400 / 0 / 0` |
| Free-centre fits | `0` |
| Unknown quadratic predictions | `0` |

All sixteen origins pass the gate; no cell has an active bound in this record.
Read-only internal review confirms these counts and controls, without a new optimization.
Small signed differences are retained at zero, with the check passed; no cause is assigned to them here.
Both algebraic controls pass, with `answers_match=true` and `numerical_fit_performed=false`.
They verify their declared expressions, without becoming validation of images or an instrument.

`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` and `zero_gate_passed` are `true` at the final integrity check.
`truth_opened`, `truth_hashed` and `native_modules_imported_by_compare` are `false`.
H2 phases neither read nor hashed truth; the comparator imported no native numerical module.
`new_covariance_computed`, `historical_decisions_changed`, `best_cell_selected`, `warm_starts_used` and `physical_cause_inferred` are `false`.
`real_images_authorized`, `exact_nonlinear_hessian` and `global_nuisance_minimum_verified` are also `false`.

This ledger retains local nuisance profiles, not demonstrated global minima.
In `19` noiseless nonzero cells, `Q_final=Q_initial_projection` and shape stays unchanged, despite reported convergence.
These cells are not `19` additional technical failures.
Details explaining why the calculation stopped were not retained.
This includes `optimality`, a numerical measure related to the gradient: how the objective changes locally with parameters.
The solver uses it in a stopping criterion; it gives neither a confidence interval nor a global guarantee.
The cause of these stops remains unknown.
The next step must trace these stops on fictional data only, before any real H2 interpretation.
The S16 recipe stays unchanged after reserved execution.
Deviations from Gauss–Newton remain descriptive; they do not verify an exact nonlinear Hessian.
Conditions `c0/c7` change phase, width and coefficient together; they do not separate these three effects.
Comparisons stay within each base, without a confidence interval, absolute precision, new admission or physical cause.
These fictional results validate no real observation; future real H2 requires a separate plan.

PowerShell reads of only synthetic `comparison.json` and `report.md` were checked, without rerunning calculations.
The previous `84` chapters are retained byte for byte; all eight PowerShell blocks stay identical across all four supports.
All twelve local guide targets and their anchors were checked.
The conceptual SVG stays separate from a calculated surface; its local wide and narrow renders were inspected.
Document evidence stays in `local/s2d16-control/docs/`, with summary `local/s2d16-control/docs-source-review.json`.
This review is not a global accessibility audit, GitHub reader keyboard trial or beginner trial.
