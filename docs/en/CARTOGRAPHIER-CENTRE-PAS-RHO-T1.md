# Map a fictional centre with the separate rho profile

[Version française](../CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md).

**Purpose.** Examine sixteen fictional H2 surfaces with the S19 `rho` step rule, without another setting change.
This path accompanies `0.17.0-alpha.24`, package equivalent `0.17.0a24`.
The [S2D-20 plan](../../ROADMAP.en.md#t1-s2d-20--map-the-fictional-centre-with-the-separate-rho-profile) fixes selection, gate and limits before calculations.
**Execution status: complete fictional ledger.** All `400` cells and the summary are computed; the scope remains exploratory.

The path is intended for a beginner, from age 10 with support.
An adult can explain the grid and gate before preparing the tools.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Have the S16 plan and comparison, their H14 lineage and the complete S19 receipts.
Guides [S16](PROFILER-INFORMATION-CENTRE-T1.md) and [S19](ESSAYER-PAS-RHO-T1.md) describe these prerequisites.
The four fictional images already exist; no generator runs in this path.
No real image, FITS, truth read or hash, USB archive, astronomical query or D: write is involved.
Separate tool `examples/profile_stellar_rho_information.py` adds no `gar` command.

## 1. Read a map without choosing a new position

Imagine a grid around the fitted centre already retained.
Every cell imposes a small centre offset; the calculation then fits shape and background.
The map describes how cost changes when these parameters compensate for the offset.
Cost `Q` is the sum of squared weighted differences between model and image.
A lower map is neither a new detection nor instrumental precision.

The grid centre stays at the historical baseline centre, never at a generator truth.
A baseline is the reference result retained before this experiment.
Offsets `dx` and `dy` cover `[-0.5,-0.25,0,0.25,0.5]` in pixels.
Order stays group, then increasing outer `dx` and increasing inner `dy`.
Each cell restarts from its baseline's original nuisance parameters, never from the fitted zero or a neighbouring cell.
Nuisances are three shape parameters whose values can evolve.
TRF, the nonlinear solver, fits them with an imposed centre.
BVLS, the linear solver, solves background and response coefficients.

![Fictional conceptual diagram: sixteen zeros checked in both directions before four batches of ninety-six cells](../images/carte-centre-rho-t1.svg)

**Read without the image.** A five-row, five-column grid represents offsets in pixels.
Its central cell `(0,0)` holds the retained historical centre.
Sixteen origins must reproduce historical cost, without an increase or decrease beyond the marker.
Their global seal precedes the four batches of `96` nonzero cells.
The `16` zeros are included in the maximum `400` fits; they are not additional fits.
The diagram shows no measured surface, best position or application screenshot.

## 2. Retain the S19 mechanism

The [separate S19 profile](ESSAYER-PAS-RHO-T1.md) retains a nominal absolute `rho` step of `1e-4`.
A log-width is a logarithmic encoding that keeps a width positive.
Both log-widths retain their historical relative rules; all three shape parameters can evolve.
The `rho` step has no unit, without directly moving the centre in pixels.
SciPy sign and bound adjustments stay retained, with six real residual evaluations per Jacobian.
A Jacobian describes how differences change when a parameter varies.
The per-fit cache supplies only `f0`, a residual actually computed at the same `float64` point.
`float64` means numbers stored with `64` bits; this format lets us recover exactly the retained numerical point.
No call is implicitly removed or added to supply this base.

TRF, BVLS, model, tolerances and budgets stay as in S16/S19.
The exact S19 `rho_absolute` adapter is supplied in a copied engine namespace to the unchanged S16 function.
Historical sources, thresholds, old results and recipes stay preserved.
The pinned S19 SHA-256 is `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
A different mechanism would require new controls before the cells, without silent adaptation.

## 3. Pass the two-sided gate for sixteen zeros

Each origin checks two costs against historical `Q0`: reconstruction at historical coefficients and final zero cost.
The gate requires `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb)) <= 1e-6`, including equality.
It applies in both directions: a decrease beyond the marker also fails.
The floor of `1` concerns low costs; this marker is not instrumental precision.
An improvement therefore supplies no new adopted baseline to pass the gate.

Retain `Q0`, reconstructed cost, fixed cost, initial projection, final cost and signed differences.
States, diagnostics, bounds and absences stay explicit.
A failure or incident blocks all `384` nonzero cells with their reasons.
Completed and untreated origins remain retained.
All sixteen reproductions are sealed before any nonzero cell.
No historical `Q0`, marginal block `Cc` or factor `I` is replaced.

| Planned workload | Count |
|---|---:|
| Images: `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless` | `4` |
| Groups per image / surfaces | `4 / 16` |
| Grid per surface | `5×5 = 25` cells |
| Included zeros, first | `16` |
| Other cells per image / total | `96 / 384` |
| Maximum fits | `400` |

An incident reduces the workload; these ceilings are not consumption targets.
Exit code `0` describes a complete register, without guaranteeing convergence of all cells or scientific validation.

## 4. Prepare, check zeros and compute the four batches

**Recipe executed on local control paths.** Check each result before the next phase.
Preparation, sixteen zeros, four batches and the summary complete on these paths.
The first `profile` was blocked before pixels and fits; resumption on 21 December preserves that incident.
The four resumed batches and summary finish with exit code `0`, without tuning after results.
**Additional conditions.** Publish and seal code, tests and environment before the `400` planned cells.
Use PowerShell at the project root, with the `.venv` interpreter and pinned dependencies.
Versions: Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Variables request one computation thread, without guaranteeing its application.

Monitor each real process, with a `600`-second limit per phase.
Keep peak memory below `4` GiB, over `1` GiB available and over `3` GiB free on C:.
Check each phase ends before the next; commands do not replace this external monitoring.

1. Prepare the plan from verified JSON only.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$planS19 = 'local/pas-rho/plan/plan.json'
$interventionS19 = 'local/pas-rho/intervention/intervention.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteS19 = (Get-FileHash $planS19 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention = (Get-FileHash $interventionS19 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py prepare $planS16 --expected-plan-sha $empreinteS16 --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --s19-plan $planS19 --expected-s19-plan-sha $empreinteS19 --intervention $interventionS19 --expected-intervention-sha $empreinteIntervention --output local/carte-centre-rho/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and writes `plan.json`, without pixels or truth.
It also checks the old `400` results, twenty sealed S19 controls and twenty interventions before pixels.

2. Hash only the prepared plan.

```powershell
$empreintePlan = (Get-FileHash .\local\carte-centre-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 supplies `64` hexadecimal characters tied to bytes, without scientific qualification.

3. Run the sixteen zeros before other cells.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py zero local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/carte-centre-rho/zero
$LASTEXITCODE
```

**Check.** A successful gate returns `0` and retains `zero.json` with `zero-seal.json`.
A decrease beyond the marker also blocks further work; do not replace the baseline.

4. Compute the `96` nonzero cells for image `0`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 0 --output local/carte-centre-rho/image-0
$LASTEXITCODE
```

**Check.** A complete register returns `0` and writes `profile.json` with `profile-seal.json` under `image-0`.

5. Compute the `96` nonzero cells for image `1`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 1 --output local/carte-centre-rho/image-1
$LASTEXITCODE
```

**Check.** A complete register returns `0` and retains both files under `image-1`.

6. Compute the `96` nonzero cells for image `2`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 2 --output local/carte-centre-rho/image-2
$LASTEXITCODE
```

**Check.** A complete register returns `0` and retains both files under `image-2`.

7. Compute the `96` nonzero cells for image `3`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 3 --output local/carte-centre-rho/image-3
$LASTEXITCODE
```

**Check.** A complete register returns `0` and retains both files under `image-3`.

8. Assemble sealed receipts without a numerical engine or pixels.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py summarize local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --profiles local/carte-centre-rho/image-0 local/carte-centre-rho/image-1 local/carte-centre-rho/image-2 local/carte-centre-rho/image-3 --output local/carte-centre-rho/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and retains `summary.json`, `report.md` and described `surface.svg`.

9. Read retained states and counts.

```powershell
$synthese = Get-Content .\local\carte-centre-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code, zero_gate_passed | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\carte-centre-rho\summary\report.md
```

**Check.** The expected schema is `gar-stellar-rho-information-summary-1`.
Other schemas are `gar-stellar-rho-information-plan-1`, `gar-stellar-rho-information-zero-1` and `gar-stellar-rho-information-profile-1`.

## 5. Read the map and handle a stop

Compare all `400` states with the same S16 identifiers; retain every signed difference.
Fixed cost, initial linear projection and final cost describe different stages.
Their decreases must not be confused.
The local Gauss–Newton prediction reuses `I × deltaᵀ Cc⁻¹ delta`, only where its historical prerequisites are established.
`delta` is the imposed offset; `Cc` is the historical marginal centre block.
The factor remains `I=max(1,Q0/(N-9))`, with `N` retained values and historical degrees of freedom `N-9`.
A missing or invalid block makes prediction unknown, without zero substitution.

This local approximation is not an exact nonlinear Hessian.
No new covariance, probability, best position, admission or physical cause is calculated or certified.
Surfaces remain conditional on recorded stopping conditions, without proof of a global minimum.
Images and cases are known; this map establishes neither independent validation nor generalization.
Real H2 and the broad search remain deferred; a new domain requires a bank declared before analysis.

| Symptom | Action and result to check |
|---|---|
| Hash or lineage refused | Return to the exact receipt and sources; do not substitute another result |
| Zero gate fails, even through improvement | Retain values and reasons; the other `384` cells stay blocked |
| Ordinary numerical failure | Retain the cell, its state and available diagnostics |
| Source, data, cache or resource incident | Stop the phase; retain remaining cells with their reason |
| Exit code `2` or incomplete product | Keep stderr before folder creation, then available progress and incident evidence |

No retry, another start or fallback step replaces an unfavourable case.
A complete summary can include declared numerical failures; it does not become scientific success.

**Short check.** The sixteen zeros are included in the four hundred cells.
A decrease beyond the marker fails the gate, as an increase does.
The fitted zero does not become the start for neighbouring cells.

## 6. Historical checkpoint: partial stop on 17 December 2026

The first attempt records `8` successful tests and `6` fixture errors involving the `group_order` field.
After correcting this fixture, the `6` targeted tests pass, then all `14` pass in the clean copy.
Scientific code stays unchanged; the first pass was not fully successful.
The published freeze is `9ceeee5b4d20c5079b7ced18bcb496640d906678`.
The tool retains SHA-256 `ba3d5bf45d052b9ff31e49a1525db82c8d1625b5606c0b5805174ad5e525ee0a`.

Preparation and all sixteen zeros finish with exit code `0`.
Review confirms the two-sided `1e-6` gate, with a maximum relative difference of approximately `1.4390475e-10`.
No new baseline is adopted.

| Recorded item | State or count |
|---|---:|
| Computed zeros / nuisance fits | `16 / 16` |
| Residuals, including preparation and final reevaluation | `256` |
| Complete diagnostics | `16` |
| Computed nonzero cells | `0 / 384` |
| Summary and assembled surfaces | unexecuted |

The eight noisy origins stop on `ftol`, status `2`, the cost-variation criterion.
The eight noiseless origins stop on `xtol`, status `3`, the small-step criterion.
These stopping conditions certify no global minimum.

The first image-`0` `profile` returns exit code `2` before reading pixels or fitting.
The guard refuses a parent folder that the coordinator had not prepared; this coordination incident remains recorded.
Guards are therefore not described as universally empty.
The coordinator then creates this parent and prepares a separate private `v2` launcher, without changing old helpers or expanding their permissions.
Clarification is published in `20f7ec5`; this `v2` launcher remains unexecuted.

The quota threshold of `50%` remaining is observed; no further scientific calculation runs.
All `384` cells and summarizing remain unexecuted; the `400` cells are not reported as computed.
The PR stays draft and `main` retains `0.17.0-alpha.23` at this stop.
The planned commands above do not constitute a verified complete reproduction.

No new map, covariance, best position, admission or generalization follows from the zeros alone.
Real H2 and the broad search remain deferred; historical results stay retained.
Resuming requires following the plan and this stop's evidence, without tuning after results.

## 7. Completed fictional ledger resumed on 21 December 2026

The resumption plan is published in `7a8b7ea`, before the new calculations.
Launcher `v2` completes four batches of `96` cells, then the summary, with exit code `0`.
These five phases record no new guard incident.
The first exit-code-`2` stop remains preserved; guards are not described as always empty.
The sixteen validated zeros and fourteen clean-copy tests are not rerun during this resumption.
Scientific source, settings, historical measurements and references remain unchanged.

| Item observed in the final ledger | Count |
|---|---:|
| Fictional images / surfaces | `4 / 16` |
| Zeros / nonzero cells | `16 / 384` |
| Computed cells / nuisance fits | `400 / 400` |
| Complete diagnostics | `400` |
| Total residuals, including preparation and final reevaluation | `14548` |
| Numerical failures / non-executable cases | `0 / 0` |
| Free-centre fits | `0` |

The summary retains `summary.json`, `report.md` and `surface.svg`.
Complete stencils remain in sealed phases; the summary retains their references.
A stencil is the set of neighbouring points used to compute a derivative.
The public figure above remains a conceptual diagram; it does not show these surfaces measured on fictional images.

| Comparison with the same S16 cells at marker `1e-6` | Count |
|---|---:|
| Lower cost beyond the marker | `19` |
| Agreement within the marker, including equality | `381` |
| Higher cost beyond the marker | `0` |

Lower cost means reduced overall model-image differences at the same imposed centre.
It does not mean a newly detected object and certifies no new global minimum.
All `384` nonzero cost differences remain positive relative to historical `Q0`.
No winning cell or new position is selected.

The historical Gauss–Newton prediction is available for all `400` cells.
It remains a local approximation, without a new covariance or exact nonlinear Hessian.
References `Q0`, `Cc` and `I` remain historical; their presence does not qualify a real measurement.
These four images and their cases were known before testing; no independent generalization is demonstrated.
All `400` values of `optimality` exceed `1e-8`; the gradient criterion `gtol` is therefore unmet.
`optimality` is a gradient-related numerical measure, without pixel-precision units.
Stopping statuses prove neither stationarity nor a new global minimum.
The integration decision for PR `66` follows review; this outcome does not presume it.
Real H2 and the broad search remain deferred; no corrective recipe is adopted.
