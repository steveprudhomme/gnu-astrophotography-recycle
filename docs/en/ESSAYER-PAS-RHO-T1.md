# Try another rho step in a separate profile

[Version française](../ESSAYER-PAS-RHO-T1.md).

**Purpose.** Compare twenty adapter controls with twenty interventions on the `rho` step alone.
This path accompanies `0.17.0-alpha.23`, package equivalent `0.17.0a23`.
The [S2D-19 plan](../../ROADMAP.en.md#t1-s2d-19--change-only-the-rho-step-in-a-separate-trial) fixes the domain before calculations.
**Execution status: complete on the twenty known fictional cases.** Observed results remain separate from the planned workload.

The path is intended for a beginner, from age 10 with support.
An adult can explain the two identical starts before preparing the tools.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Have the complete S18 plan and audit, their S17/S16/H14 lineage and the three fictional images already retained.
The [S18 guide](AUDITER-DERIVEES-NUISANCES-T1.md) describes this prerequisite path.
No generation, real image, FITS, truth, USB archive, astronomical query or D: write is involved.
Separate tool `examples/probe_stellar_rho_step.py` adds no `gar` command.

## 1. Start from the same line

To compare two calculation methods, both must start from the same line.
Here, both variants use the original S16 initial nuisance parameters for each of the twenty cases.
They use neither the control result nor the final `x` point received by S17.
No favourable result supplies a better start for the second calculation.

Nuisance parameters are three shape coordinates: the two log-widths and `rho`.
Their fit retains the historical imposed centre, pixels, weights, mask, guide, background and model.
A derivative step describes how the calculation examines nearby values.
Changing this step does not directly move the centre in pixels.
During TRF, all three shape parameters can change.
Only the `rho` differentiation step rule changes; final fitted log-width values can therefore differ.

![Fictional conceptual diagram: both variants restart from S16 initial nuisance parameters, after a global gate of twenty controls](../images/pas-rho-t1.svg)

**Read without the image.** Twenty known cases use three existing fictional images.
Twenty adapter controls must first reproduce the full S16 results.
Their global gate is sealed before twenty interventions.
Both branches restart from the same S16 initial nuisance parameters.
The intervention fixes only the nominal `rho` step at `1e-4`; log-width rules stay historical.
At most forty fits are planned, without a measured result in the drawing.

## 2. Check the relay before the intervention

S16, S17, S18, H14, D7 and PRF sources stay unchanged and pinned.
A copied engine namespace receives a local `least_squares` relay.
This relay calls the real nonlinear TRF solver, with a separate callable Jacobian.
The Jacobian describes residual variation, weighted differences between the model and retained data.
Here, callable means a function that the solver calls to obtain this Jacobian.
BVLS, the historical linear solver, remains used for coefficients at every residual.

The relay retains only residuals actually evaluated, without changing them or removing a call.
This fresh cache for every fit supplies only `f0`, the residual already computed at the same exact float64 point.
Missing, nonfinite or wrong-point `f0` stops the calculation.
No extra call replaces it; all six stencil points remain real evaluations.
A stencil is the set of nearby points used to approximate a derivative.
Usual S16 preparation and final reevaluation stay retained.

The control uses the same historical three-point calculation, with relative step `1e-4`, real base and identical bounds.
Every Jacobian requires six new residuals, without a hidden call to recalculate `f0`.
All twenty full S16 dictionaries must be reproduced before any intervention.
For finite floats, the gate requires `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, including equality.
Structures, types, counters, reasons, statuses and absences stay exact.
One mismatch preserves its evidence and blocks all twenty interventions.

## 3. Change only one step rule

The intervention fixes a nominal absolute magnitude of `1e-4` for `rho`.
The `rho` step has no unit; it is not a distance in pixels.
This size reuses historical centred derivatives; it is not a best step selected in S18.
Both log-widths retain exactly their historical relative rule, at the same point of every new Jacobian.
Pinned SciPy `1.18.1` computes historical steps; only the magnitude of the `rho` component is replaced.
Its historical sign stays retained, with the SciPy convention at zero.

The mixed vector enters the same three-point calculation, with real `f0` and historical bounds.
SciPy retains its bound adjustment, central or one-sided.
Actual points and separations remain recorded.
No manual clipping, fallback size, different model or new start is added.
An unavailable historical Jacobian on the new trajectory is not invented to compare columns.

| Retained parameter | Value |
|---|---|
| Solver / scale / loss | `trf / jac / linear` |
| Tolerances / maximum `nfev` | `1e-8 / 300` |
| Residual budget per fit | `4000` |
| New nominal `rho` step | `1e-4` |
| Starts shared by both variants | original S16 initial nuisance parameters |

The historical `diff_step` passed to TRF stays recorded; the callable defines the new profile's mixed rule.
Both variants retain available results, failures, bounds and reasons for untreated cases.
Count checking requires `residual_calls=2+nfev+6*njev` when these fields exist.
Exit code `0` means a complete register, without guaranteeing convergence of every case or scientific validation.

## 4. Prepare, control, intervene and summarize

**Additional conditions.** Publish and seal code, tests and environment before the forty planned fits.
Use PowerShell at the project root, with the `.venv` interpreter and pinned dependencies.
Versions: Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Keep source, library and interpreter hashes, with the numerical configuration.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Variables request one computation thread, without guaranteeing its application.

Monitor each real process, with a `600`-second limit per phase.
Keep peak memory below `4` GiB, over `1` GiB available and over `3` GiB free on C:.
Check each phase ends before the next; commands do not replace this external monitoring.

1. Prepare the plan from S18 JSON only.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS18 = 'local/derivees-nuisances/plan/plan.json'
$auditS18 = 'local/derivees-nuisances/audit/audit.json'
$empreinteS18 = (Get-FileHash $planS18 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit = (Get-FileHash $auditS18 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py prepare $planS18 --expected-plan-sha $empreinteS18 --audit $auditS18 --expected-audit-sha $empreinteAudit --output local/pas-rho/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and writes `plan.json`, without pixels or truth.

2. Hash only the prepared plan.

```powershell
$empreintePlan = (Get-FileHash .\local\pas-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 supplies `64` hexadecimal characters tied to bytes, without scientific qualification.

3. Run the twenty controls before any intervention.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py controls local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/pas-rho/controls
$LASTEXITCODE
```

**Check.** A complete gate returns `0` and retains `controls.json` with `controls-seal.json`.

4. Run interventions after checking the controls seal.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py intervene local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --controls local/pas-rho/controls --output local/pas-rho/intervention
$LASTEXITCODE
```

**Check.** The complete register returns `0` and retains `intervention.json`, even with declared numerical failures.

5. Hash only the final register.

```powershell
$empreinteIntervention = (Get-FileHash .\local\pas-rho\intervention\intervention.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention
```

**Check.** A calculable hash does not make an incomplete register interpretable.

6. Summarize without numerical engines or pixels.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py summarize local/pas-rho/intervention/intervention.json --expected-intervention-sha $empreinteIntervention --output local/pas-rho/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and writes `summary.json`, `report.md` and described `rho-step.svg`.

7. Read retained counts and report.

```powershell
$synthese = Get-Content .\local\pas-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\pas-rho\summary\report.md
```

**Check.** The expected schema is `gar-stellar-rho-step-summary-1`.
Other schemas are `gar-stellar-rho-step-plan-1`, `gar-stellar-rho-step-controls-1` and `gar-stellar-rho-step-intervention-1`.
Exit code `2` signals a failed gate, incident or incomplete product.
Keep stderr before folder creation, then available incident, progress and blocked-case evidence.
No retuned trial replaces a refusal.

## 5. Compare costs without adopting a recipe

Cost `Q` is the sum of squared weighted residuals, with the same centre and data.
The summary retains twenty pairs, their signed differences, statuses, bounds and available diagnostics.
Relative cost distance uses `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
The previously declared H1 marker `1e-6`, including equality, distinguishes agreement, decrease beyond the marker and increase.
It stays separate from the `1e-10` reproduction gate and historical admission thresholds.
Failures and missing fields remain distinct and unknown, without zero substitution.

Lower cost at the same centre would be a counterexample to the old global minimum in this model.
It would qualify neither an instrument, absolute precision nor a physical cause.
No best step, new centre, covariance or readmission is selected.
These twenty cases are known and exploratory, without blinding or a fresh independent validation bank.
Generalization requires a new bank declared before analysis.
Real H2 and the broad search remain deferred; no corrective recipe is adopted automatically.

**Short check.** Both variants restart from initial S16, never from the control result.
The cache replaces none of the six Jacobian evaluations.
Marker `1e-10` checks reproduction; marker `1e-6` compares costs, without admission.

## 6. Observed outcome on 17 December 2026

The first pass and clean copy each pass `37` tests.
Phases `prepare`, `controls`, `intervene` and `summarize` finish with exit code `0`.
Sources and inputs stay unchanged; summarizing imports no numerical engine.
The published freeze is `e1cbed41740ca2fdfe5cb385b700bf00b901d7a3`.
The tool retains SHA-256 `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
This freeze precedes the forty fits, without a recipe change after they begin.

All twenty controls reproduce the full S16 dictionaries before the global seal and twenty interventions.
Both branches restart from S16 initial nuisance parameters; imposed centres stay identical.
All forty diagnostics are complete; no numerical failure or active bound is recorded.

| Observed count | Controls | Interventions |
|---|---:|---:|
| TRF fits | `20` | `20` |
| Total residuals, including S16 preparation and final reevaluation | `439` | `663` |
| Callable Jacobians | `24` | `89` |
| Complete diagnostics | `20` | `20` |

The total is `40` TRF calls; every Jacobian retains its six residual evaluations.

| Cost comparison at marker `1e-6` | Count |
|---|---:|
| Decrease beyond the marker | `19` |
| Agreement within the marker, including equality | `1` |
| Increase beyond the marker | `0` |
| Failure / missing cost | `0 / 0` |

All twenty interventions stop on `ftol`, the cost-variation criterion, with status `2`.
The number `optimality` is a numerical measure related to the gradient, used by the solver for stopping.
It exceeds `1e-8` for all twenty interventions; it is neither centre error nor precision in pixels.
These stopping conditions prove no new global minimum.
Cost-variation and gradient criteria are distinct; an `ftol` stop does not guarantee a small gradient.

Decreases are observed in the nineteen known cases; they do not validate a fresh independent bank.
These numerical counterexamples show that the nineteen old solutions are not global within this model.
Old receipts already recorded `global_nuisance_minimum_verified=false`; they certified no global minimum.
The review confirms these decreases and the agreement, without certifying a new minimum.
Lower cost means reduced overall model-image differences at the same imposed centre.
It does not mean a newly detected object and demonstrates no physical cause or real-data qualification.
The next recommended check concerns the fictional H2 map with this separate profile, without another setting change.
It is not executed in this stage.
No best step, new centre, covariance, readmission or corrective setting is adopted.
Real H2 and the broad search remain deferred.
