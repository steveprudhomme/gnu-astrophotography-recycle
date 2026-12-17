# Read noise branches without repeating measurements

[Version française](../BRANCHES-BRUIT-T1.md).

**Purpose.** Read retained numbers and explain a conditional covariance formula, without changing historical decisions.
The scope corresponds to `0.17.0-alpha.17`; its package equivalent is `0.17.0a17`.
This step examines G1 and H3 algebra from the [prepared protocol](PROTOCOLE-HYPOTHESES-T1.md#7-h3--separate-proxy-and-residual-floor).
It does not perform experimental H3 validation on images.
The [S2D-13 plan](../../ROADMAP.en.md#t1-s2d-13--inspect-noise-branches-from-retained-json-reports) sets the scope.

The path is intended for a beginner, from age 10 with support.
An adult can explain the table before reading the commands.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Use PowerShell at the project root, with the prepared `.venv` interpreter.
The separate tool `examples/audit_stellar_noise_branches.py` uses only the Python standard library.
No `gar` command is added.
The public exercise uses only fictional JSON; it requires no FITS, NPY, pixel, USB or catalogue.
JSON is a text format that organizes values and lists.
Historical sources and decisions stay intact.

## 1. Separate noise, residual and formal error

Imagine a calculation rule with two levels.
One level depends on a noise indicator; another prevents the result from going below a floor.
Lowering the first level no longer changes the result when the floor dominates.
This comparison explains a software formula, without assigning a physical cause to real differences.

| Symbol | Meaning in this guide | Unit or limit |
|---|---|---|
| `s` | Positive noise proxy, a retained indicator | ADU, unit of numerical image values |
| `RSS` | Sum of squared weighted residuals | Dimensionless; already recorded, never recomputed from pixels |
| `nu` | Degrees of freedom, the available value count after accounting for parameters | Positive, dimensionless |
| `r` | Recorded ratio, compared with `RSS/nu` | Dimensionless |
| `f` | Hypothetical factor applied to the noise proxy | `0.5`, `1` or `2` |
| Covariance | Formal description of uncertainties and their relationships within the model | Its validity requires numerical checks |
| Standard error | Square root of a variance, on the covariance diagonal | Its factor is the square root of the covariance factor |

A residual is a difference between the model and a data value.
The Jacobian describes how model predictions change when its parameters change.
An optimum is a point retained by the fitting calculation; this tool does not recompute it.
Formal covariance does not guarantee an absolute error on the sky.

## 2. Read three branches without changing the threshold

The retained rule includes a maximum, which is the larger of two numbers.
Under the conditions specified below, the covariance factor is:

```text
K(f,r) = max(f²,r) / max(1,r)
standard error factor = sqrt(K(f,r))
```

`sqrt` means square root.
These factors describe an algebraic prediction, without recomputing recorded covariance.

| Recorded branch | Reading | Limit |
|---|---|---|
| `r<1`: `proxy` | The proxy dominates at the starting point. | A decrease can reach the floor. |
| `r=1`: `boundary` | The starting point is exactly at the boundary. | Equality uses no reclassification margin. |
| `r>1`: `residual_floor` | The residual floor dominates at the starting point. | A larger factor can change branch. |

The audit checks recorded-ratio consistency separately.
It requires `abs(r-RSS/nu)/max(1,abs(r),abs(RSS/nu)) <= 1e-9`.
This consistency tolerance does not turn a value near `1` into a boundary.
An inconsistency becomes a technical incident, without silently correcting the number.

![Bilingual fictional diagram: three declared ratios give different conditional factors for the same noise factors](../images/branches-bruit-t1.svg)

**Read without the image.** The diagram uses the declared fictional ratios `0.0625`, `1` and `4`.
Columns always follow noise factors `0.5`, `1` and `2`.
For `r=0.0625`, covariance factors are `0.25,1,4` and standard error factors are `0.5,1,2`.
For `r=1`, they are `1,1,4` and `1,1,2`, respectively.
For `r=4`, both lists are `1,1,1`.
Cards distinguish branches through their text, without depending on colour.
These numbers come from the declared formula; they report no fit or real result.

## 3. Check conditions before interpretation

The prediction assumes the same pixels, optimum, Jacobian and bounds, with the same active-bound set.
The proxy is uniform per group; its factors do not change each pixel separately.
The audit does not establish that these conditions would stay true after a new calculation.

| Condition examined separately | Question | If missing |
|---|---|---|
| Convergence | Did the recorded calculation finish according to its rule? | Retain unknown or unmet status. |
| Rank | Does the Jacobian contain enough independent information? | Do not assume valid covariance. |
| Conditioning | Does the calculation meet its numerical stability check? | Retain the recorded limit or failure. |
| Covariance presence | Does the report contain covariance? | Absence never becomes zero. |
| Bounds | Does a parameter limit affect interpretation? | Do not conclude physical precision. |

Statuses are `met`, `not_met` and `unknown`.
A computable formula does not turn an unknown status into a satisfied condition.
The ratio branch stays classified independently of these prerequisites.
`prediction_applicability` distinguishes `recorded_prerequisites_met`, `not_met` and `unknown`.
These labels concern recorded conditions, without verifying that they persist under a hypothetical noise change.
When prerequisites are missing or fail, factors remain conditional formal expressions.
A smaller formal error establishes neither a better measurement nor an instrumental cause.
No factor projects a future admission or readmits an earlier refusal.
Historical thresholds, including `0.5 pixel`, `5` for the weighted residual proxy and `1.5 pixel`, remain retained.

## 4. Reproduce the fictional JSON exercise

**Additional conditions.** Choose two new outputs under `local/`, without symbolic links or reparse points.
Retain earlier outputs; do not overwrite a previous experiment.
Pinned sources must stay intact during both phases.
The tool follows no path embedded in the report.

External monitoring follows the real Python process: limit `600` seconds and peak memory below `4` GiB.
Before each phase, keep more than `1` GiB available memory and more than `3` GiB free on C:.
The commands alone do not replace this monitoring.
These budgets measure no image performance.

1. Create only the declared fictional report.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py demo local/branches-bruit-demo/fixture
$LASTEXITCODE
```

**Check.** Complete creation returns `0` and writes `fixture.json`.
The recipe reuses fictional D11 states, with declared cycle `r=0.0625/1/4`, proxy `s=8 ADU` and `nu=100`.
Declared dimension is `9`, or `7` for a constant background.
This JSON contains no newly executed fit.

2. Calculate the fingerprint of the only chosen file.

```powershell
$empreinte = (Get-FileHash .\local\branches-bruit-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** The SHA-256 fingerprint contains `64` hexadecimal characters, linked to the file bytes.
It gives no scientific quality to declared values.

3. Audit this JSON into another new output.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py audit local/branches-bruit-demo/fixture/fixture.json --expected-sha $empreinte --output local/branches-bruit-demo/audit
$LASTEXITCODE
```

**Check.** A complete audit returns `0` and writes `audit.json`, bilingual `report.md` and `branches.svg`.
Code `0` indicates a complete state audit, without scientific qualification or general admission.
Code `2` signals an incident; retain the message and any partial output.

4. Read declared guarantees and counts.

```powershell
$audit = Get-Content .\local\branches-bruit-demo\audit\audit.json -Raw | ConvertFrom-Json
$audit | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, recorded_decisions_authoritative, criteria_reevaluated, pixels_read, fit_performed, embedded_paths_followed, covariance_recomputed, fixed_optimum_verified | ConvertTo-Json
$audit.counts | ConvertTo-Json -Depth 8
$audit.algebra_controls | ConvertTo-Json -Depth 8
Get-Content .\local\branches-bruit-demo\audit\report.md
```

**Check.** The expected schema is `gar-stellar-noise-branch-audit-1`.
Separate audit counts, branches, retained decisions and numerical prerequisites.
`covariance_recomputed` and `fixed_optimum_verified` must remain `false`.
No covariance is recomputed; a fixed optimum is not verified by this audit.
Within rows, `covariance_relation_verified` also stays `false`: the identity is not verified on recomputed covariance.

5. Read factors and states without them.

```powershell
$audit.rows | Select-Object -First 3 | ConvertTo-Json -Depth 12
$audit.rows | Where-Object audit_state -ne 'classified' | ConvertTo-Json -Depth 12
```

**Check.** Factors follow the order `0.5,1,2`, with separate covariance and standard error factors.
`missing_fields` means required fields are absent; `not_run` means the calculation was not executed.
These states stay separate from a calculated branch, without invented factors or absent values replaced by zero.

## 5. Understand scalar controls

The S2D-12 protocol also declares a single-parameter example: `J0=1`, `nu=1`, raw RSS `4`.
Here, `J0` is the raw Jacobian; this raw RSS differs from the weighted RSS in the section 1 table.
For factors `0.5,1,2`, the formula declares covariances `[4,4,4]` from base proxy `1`.
From base proxy `8`, it declares `[16,64,256]`.
These values explain the floor and proxy branch; they do not come from fitting an image.
Their algebraic calculation validates neither other hypotheses nor an instrument’s conditions.

## 6. Retain incidents and unknowns

| Symptom | Useful action |
|---|---|
| Output already exists | Choose another new output; retain the previous one. |
| Different fingerprint or modified source | Retain the message and stop interpretation. |
| Incomplete report, duplicate or nonfinite number | Retain the technical incident; do not silently repair the data. |
| Ratio inconsistent with `RSS/nu` | Report the difference before any branch conclusion. |
| Missing field or condition | Retain `missing_fields` or `unknown`, without substituting zero. |
| State not executed after a refused primary | Retain `not_run`; do not count it as a new failed fit. |

A complete audit retains the `800` planned historical states, even when fields are missing or not executed.
Recorded refusals remain authoritative; the formula replaces no decision.
Real details stay private; the public exercise and image are fictional.
H1, H2, H4, H5 and pixel experiments await separate lots.
T1 and the archive survey stay open.

**Short check.** A branch describes the formula, not a physical cause.
A standard error factor is the square root of the covariance factor.
An optimum assumed fixed is not an optimum verified fixed.

## 7. Public example results, 16 December 2026

Corrected code `19be922` was published before the reruns from a clean copy.
After confirming that tests had ended, the coordinator reran the demo, then the audits, strictly in sequence.
An initial orchestration had overlapped tests and auditing; that sequence was invalidated.
The counts below come only from the final reruns.
Both phases return `0`; the audit has the expected schema and retains decisions.
PowerShell reads of public outputs were checked, without rerunning the audit.

| Item observed in the fictional example | Count |
|---|---:|
| Variant states | `800` |
| Classified branches / missing fields / not executed | `796 / 0 / 4` |
| Proxy / boundary / residual floor branches | `266 / 265 / 265` |
| Retained decisions: accepted / refused / not executed after primary | `794 / 2 / 4` |
| Numerical conditions met / unmet / unknown | `3980 / 0 / 20` |

Conditions are counted separately from states; five conditions are examined for each of the `800` states.
The `20` unknowns concern the four states not executed, without four new failed fits.
Both algebraic controls recover `[4,4,4]` and `[16,64,256]`, with `answers_match=true` and `fit_performed=false`.

`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` and `recorded_decisions_authoritative` are `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed`, `embedded_paths_followed`, `covariance_recomputed` and `fixed_optimum_verified` are `false`.
These states attest the scope of this fictional JSON audit, without experimental H3 validation.

Final targeted tests give `28` passes and one skipped Windows check, lacking symbolic-link privilege (error `1314`).
An initial run encountered a setup error: the JSON guard refused a fictional `.fit` name.
That setup was corrected; no image was read or created for these tests.
The skipped check stays separate from a pass.
The first real JSON audit had stopped on bound flags serialized as `0.0`.
The correction handles this format without modifying values, decisions or historical engines.

**Generic real status.** The audit of the only authorized real JSON is now complete, without reading pixels.
Its details stay private; this read does not experimentally validate H3 or establish a physical cause.

Both tutorials retain their previous `81` chapters byte for byte.
The five PowerShell blocks are identical between languages and between guide and tutorial; all ten local guide targets exist.
The SVG was read as XML and rendered locally at `760×1280` pixels, then within a `380`-pixel column.
Both renders were inspected, without clipped text; the description retains its size when the image shrinks.
SVG text has calculated contrasts of `13.14:1` on the light background and `14.13:1` on white.
Evidence stays in `local/s2d13-control/docs/`.

Published state counts and predictions concern only the fictional example.
The document review is not a GitHub reader keyboard review, global accessibility audit, beginner trial or result on real images.
