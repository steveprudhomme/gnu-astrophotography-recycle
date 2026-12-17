# Audit derivatives without moving the fitted point

[Version française](../AUDITER-DERIVEES-NUISANCES-T1.md).

**Separate next stage.** The [trial of the rho step](ESSAYER-PAS-RHO-T1.md) tests an intervention after reproduction controls.
These audit results remain unchanged; no recipe is adopted here.

**Purpose.** Compare several finite-difference steps at the twenty exact points retained by S17.
This path accompanies `0.17.0-alpha.22`, package equivalent `0.17.0a22`.
The [S2D-18 plan](../../ROADMAP.en.md#t1-s2d-18--audit-derivatives-at-twenty-fixed-points-without-trf) fixes calls and gates.
**Execution status: complete on the twenty retained fictional cases.** Observed results remain separate from the planned workload.

The path is intended for a beginner, from age 10 with support.
An adult can explain the diagram and algebraic controls before the commands.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Have the S17 plan and complete trace, with intact S16/H14 lineage and fingerprints.
The [S17 guide](TRACER-ARRETS-NUISANCES-T1.md) describes these products; reconstructing them stays a separate path.
The lot reuses twenty identifiers and three retained fictional images, without generation or a new selection.
No real image, FITS, truth, USB archive, astronomical request or D: write is involved.
The separate tool `examples/audit_stellar_nuisance_derivatives.py` adds no `gar` command.

## 1. Understand a small change

To estimate a slope, compare nearby values.
Here, small changes concern three shape parameters, not a new star position.
These are log-widths and `rho`; their steps are not centre displacements in pixels.
A Jacobian column describes how residuals change when only one of these parameters changes.
A residual is a weighted difference between the model and retained data.

Central difference uses two points near the fixed point.
A stencil is the set of points used for this approximation.
For one coordinate, its principle is `(r(x+h)-r(x-h))/(2h)`.
`h` is the step and `r` the residual vector.
A relative step depends on parameter value; an absolute step directly fixes its size in these coordinates.
Actually evaluated points and their floating-point separations stay recorded.
A requested step does not guarantee an exactly representable computer difference.

The twenty points are the exact vectors `x` received by S17, including the control’s final point.
They are neither moved nor refitted.
Neighbouring evaluations are diagnostic; no new fitted point is adopted.
The diagnostic compares steps without choosing a better one or correcting historical settings.
This known selection stays exploratory, without blindness or general performance measurement.

![Fictional conceptual diagram: fixed points, repeated bases and relative reproduction before four absolute steps](../images/derivees-nuisances-t1.svg)

**Read without the image.** Twenty retained points use three existing fictional images.
The S16 residual is captured without launching TRF; BVLS still solves its linear coefficients.
Two repeated bases and three relative columns are checked for each point.
All twenty gates precede absolute steps `1e-8`, `1e-6`, `1e-4`, `1e-3`.
The full workload plans `660` residuals/BVLS solves and `20` fixed PRFs, totalling `680` PRF calls.
The diagram contains no measured derivative, stability result or application screenshot.

## 2. Capture the historical residual without TRF

S16, S17, H14, D7 and PRF sources stay unchanged and pinned.
The PRF describes the response of a light point within pixels.
The imposed centre, guide, radius, mask, pixels, median, proxy, bounds and historical parameters stay fixed.
The control uses its received final `x`, without returning to an earlier initialization.

S16 receives a copied engine namespace; only the `least_squares` entry is intercepted.
Interception retains the residual function and its context, then interrupts that call before the original optimizer.
It uses a private exception distinct from classes caught by S16.
No fake solver result, success or historical receipt is created.
An absent or different closure stops the batch, without a parallel residual implementation.

S16 has already calculated one fixed-coefficient PRF and one initial linearly projected residual before capture.
This first residual is counted, but its vector was not retained by S16.
Only its available point, objective, coefficients, bounds and counter are retained, with the vector-absence reason.
No new evaluation or instrumentation fills that absence.

After capture, the same residual solves a positive response and three background terms through the same BVLS.
BVLS is the retained linear solver; it remains used at every residual evaluation.
TRF, the nonlinear solver, is never launched in this audit.
Do not describe this diagnostic as calculation without any solver.

## 3. Pass twenty gates before absolute steps

At the received point, the residual is evaluated twice.
Both float64 vectors, coefficients and bounds must be identical bit for bit.
Bits are the `0` and `1` used to represent numbers in the computer.
This repetition checks base determinism, not derivative stability.

Residual, cost and coefficients are also compared with S17 fields using `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Types, structures, counters and absences stay exact; no absent or nonfinite value becomes zero.
A base disagreement is not assigned to a numerical step.

The relative Jacobian reproduces all three S17 columns with relative step `1e-4` and identical bounds.
The tool reuses SciPy `1.18.1` function `scipy.optimize._numdiff.approx_derivative`, supplying the calculated base as `f0`.
Historical step calculation, nonrepresentable-step replacements and bound adjustments stay retained.
Six new calls are required, without another implicit `f0` call.
Every Jacobian element must match S17 under the same `1e-10` relative marker, including equality.

One failure retains evidence and blocks the `80` planned absolute Jacobians.
Receipt `relative-gate.json` is written and sealed only after all twenty reproductions.
All twenty closures stay in memory for contrasts, without a second preparation.

Absolute steps are traversed in order `[1e-8,1e-6,1e-4,1e-3]`.
For each step, columns follow log-width x, log-width y, then `rho`.
Every Jacobian uses six calls, with the same `f0` and `abs_step=h`.
A central stencil requires both points within original bounds.
If it does not fit, retain a nonexecutable refusal, without relocation, clipping or an absolute one-sided replacement.
Retain all points, vectors, coefficients and linear bounds, even when constraints change.
A different constraint makes smooth-derivative interpretation inconclusive, without deleting data.

## 4. Count evaluations and available data

| Per case, if all four steps are executable | Residuals / BVLS solves |
|---|---:|
| S16 preparation before capture | `1` |
| Two bases at the received point | `2` |
| Three relative columns | `6` |
| Four absolute Jacobians | `24` |
| Total per case | `33` |

| Planned total workload for twenty cases | Count |
|---|---:|
| Residuals / BVLS projections | `660 / 660` |
| Fixed-coefficient PRFs | `20` |
| Total PRF calls | `680` |
| TRF calls / new free centres | `0 / 0` |
| Residuals before global gate / afterward, maximum | `180 / 480` |
| New vectors retained after capture | `640` |
| Initial preparations without a retained vector | `20` |

The `640` vectors are not `660` stored vectors: twenty preparations retain an explicit absence.
An incident or refused stencil reduces workload; these limits are not consumption targets.
Earlier results stay separate from new diagnostic evaluations.

## 5. Prepare, audit and summarize

**Additional conditions.** Publish and seal code, tests and environment before the twenty reserved calculations.
Use PowerShell at the root, with the `.venv` interpreter and fixed numerical dependencies.
Versions are Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Retain source, library and interpreter fingerprints, with numerical configuration.
Choose new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
Variables request one calculation thread, without guaranteeing its application.

Each phase is sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB.
Keep more than `1` GiB available memory and more than `3` GiB free on C:.
Confirm each phase has ended before the next; commands do not replace this external monitoring.

1. Prepare the plan from retained S17 JSON.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS17 = 'local/arrets-nuisances/plan/plan.json'
$traceS17 = 'local/arrets-nuisances/trace/trace.json'
$empreinteS17 = (Get-FileHash $planS17 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace = (Get-FileHash $traceS17 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py prepare $planS17 --expected-plan-sha $empreinteS17 --trace $traceS17 --expected-trace-sha $empreinteTrace --output local/derivees-nuisances/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and creates `plan.json`, from JSON only.
It pins twenty points and lineage, without pixels or truth.

2. Calculate the fingerprint of the only prepared audit plan.

```powershell
$empreintePlan = (Get-FileHash .\local\derivees-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 supplies `64` hexadecimal characters linked to bytes, without scientific qualification.

3. Audit fixed points, then absolute steps after the global gate.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py audit local/derivees-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/derivees-nuisances/audit
$LASTEXITCODE
```

**Check.** A complete audit returns `0` and retains `audit.json`, `relative-gate.json`, its seal and `progress.jsonl`.
Absolute steps begin within that same process, only after all twenty gates pass.
Code `2` retains the incident, partial results and unexecuted evaluations, without another tuned attempt.

4. Calculate the fingerprint of the only final audit receipt.

```powershell
$empreinteAudit = (Get-FileHash .\local\derivees-nuisances\audit\audit.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit
```

**Check.** An incomplete file does not become interpretable because its fingerprint can be calculated.

5. Summarize without a numerical engine or pixels.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py summarize local/derivees-nuisances/audit/audit.json --expected-audit-sha $empreinteAudit --output local/derivees-nuisances/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and writes `summary.json`, bilingual `report.md` and described `derivatives.svg`.
It uses only the standard library and final receipt, without truth or new model evaluation.

6. Read retained counts and report.

```powershell
$synthese = Get-Content .\local\derivees-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\derivees-nuisances\summary\report.md
```

**Check.** The expected schema is `gar-stellar-nuisance-derivative-summary-1`.
Plan and audit schemas are `gar-stellar-nuisance-derivative-plan-1` and `gar-stellar-nuisance-derivative-audit-1`.
Absences and refusals stay explicit, without an invented vector or zero substitution.

## 6. Read differences without choosing a better step

Each case presents one relative Jacobian and four absolute Jacobians.
Column differences are normalized by `max(1,norme(a),norme(b))`.
Here, `norme` means Euclidean vector length.
All six pairs between absolute steps and their four comparisons with relative remain retained for every column.
No binary stability threshold or best-step selection is added.
Binary base repetition is a separate reproduction gate, without stable/unstable derivative classification.

Agreement between steps does not supply an exact derivative.
Disagreement does not separate PRF, conversion, arithmetic and BVLS effects.
Analytic controls `r(u)=u` and `r(u)=1000+u`, at point `(0.37,-0.21,1e-11)`, have the identity as exact Jacobian.
They examine representation and stencil; they calibrate neither a PRF nor an instrument.

Recalculate no global gradient, covariance, new minimum or instrumental precision.
No old receipt is requalified; no new point, step or result is adopted.
Real H2 and readmission stay deferred; no physical cause or real-data validation is inferred.
Retain incidents, constraints, missing fields and gate evidence, without tuning the recipe after audit begins.

**Short check.** Zero TRF does not mean zero solvers: BVLS remains used.
The fixed point stays the one received by S17, even when the step changes.
Preparations without vectors retain that absence, without another call to fill it.

## 7. Observed outcome on 17 December 2026

The clean copy passes `34` tests; `prepare`, `audit` and `summarize` finish with exit code `0`.
Sources and inputs stay unchanged; summarizing imports no numerical engine.
The published freeze is `e2f8a01d85bae8a2b6dba457c6c95a23a8b859d5`.
The tool retains SHA-256 `e848c177aa184752cb21bda8d562c1d548eb5e5a1e56b41f14c0595717df8452`.
This freeze precedes reserved calculations; the recipe and thresholds stay as declared.

All `20` repeated bases are bitwise identical and all `20` relative Jacobians reproduce S17.
The global gate is sealed before the `80` absolute Jacobians, all computed.
No linear constraint changes in the retained comparisons.

| Observed count | Number |
|---|---:|
| Residuals / BVLS projections | `660 / 660` |
| Fixed PRFs / total PRFs | `20 / 680` |
| TRF calls / new free centres | `0 / 0` |
| Postcapture vectors / preparations without vectors | `640 / 20` |
| Column comparisons | `600` |
| Nonexecutable absolute Jacobians | `0` |

The twenty initial absences stay declared; no call fills them.
Numerical differences remain retained without a selected best step or binary stability threshold.
Absolute columns stay close in this set; the relative `rho` column differs for the nineteen known cases.

| Descriptive comparison | Normalized distance, without a unit |
|---|---:|
| Between absolute steps, all columns | at most `1.684e-6` |
| Relative/absolute, `rho`, nineteen known cases | approximately `0.823` to `1.033` |
| Relative/absolute, log-widths, nineteen known cases | at most `1.55e-6` |
| Relative/absolute, `rho`, single control | approximately `4.90e-9` to `6.63e-7` |

These distances are neither probabilities, admission thresholds nor centre errors in pixels.
No exact or best step is established; the historical recipe stays unchanged.
This contrast demonstrates no physical cause or causal link with `xtol`, the small-step stopping condition.
The next stage requires a new plan for a separate intervention on the `rho` step alone.
This outcome validates neither an exact derivative, global minimum, covariance, instrumental precision nor real H2.
No historical result or fitted point is replaced.
