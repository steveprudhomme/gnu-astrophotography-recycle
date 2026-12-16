# Register and check each group independently

[Version française](../RECALER-PAR-GROUPE.md).

Version: `0.17.0-alpha.13`, written `0.17.0a13` for Python.

**Goal.** Calculate four separate transforms from declared coordinates, then check them with other points.
The [S2D-8 plan](../../ROADMAP.en.md#t1-s2d-8--independent-group-registration-and-controls) fixes roles, criteria and scenarios before code.
This step loads no pixel or FITS and measures no star.
It does not qualify the chain that extracts centres from images.
Historical engines, thresholds and results stay preserved.
No `gar` command changes.

The pathway is for beginners, from age 10 with help preparing tools.
This goal is not a child trial or verified school level.
Imagine two transparent sheets with five named points.
Three points help move and rotate a sheet; the other two check that movement.
Keep these roles separate so the check supplies different information.

## 1. Understand words and roles

| Term | Meaning in this guide |
|---|---|
| Native coordinate | Position in the input’s numerical frame, in pixels |
| Parity group | Group of even or odd row and column indices |
| Epoch | A set of measurements to compare with the reference |
| Training point F | Point used to calculate a transform |
| Control C | Point used to check that transform without participating in its calculation |
| Rigid registration | Rotation and displacement without changing size or shape |
| Rotation `R` | Four-number matrix describing rotation in a plane |
| Translation `T` | Two-number vector describing displacement in a plane |
| Residual | Distance between a transformed point and its reference position |
| RMS | Square root of the mean squared training residuals |
| Extrapolation | Checking a point outside the training triangle |
| Degenerate geometry | Training points too nearly aligned to supply the required triangle |
| Identity | Transform that leaves coordinates unchanged |
| Hash | Code calculated from bytes to check file preservation |
| Seal | List of hashes linking predictions with the files they describe |

The four groups are `parity_00`, `parity_01`, `parity_10`, `parity_11`.
Their indices use `(row modulo 2, column modulo 2)`, starting at zero.
Modulo `2` gives the remainder after division by two: `0` for even, `1` for odd.
These names establish no physical colour or stellar identity.
The [independent-centre guide](MESURER-PARITES-INDEPENDANTES.md) retains this distinction.

Within each group, `F1`, `F2`, `F3` calculate the transform.
`C1` and `C2` then check it; they must never change that calculation.
These labels and roles are fixed before analysis.
No association search or point substitution occurs.
A label states a declared role; it confirms no real object’s identity.

![Fictional diagram: three training points form a triangle, C1 is inside, C2 outside; four transforms remain separate](../images/recalage-par-groupe.svg)

**Read without the image.** Three squares `F1/F2/F3` form the calculation triangle.
Circle `C1` is inside; diamond `C2` is outside.
Controls check the result without joining the calculation’s training points.
Four frames then hold their own `R` and `T`, without averaging across groups.
Drawing positions are illustrative, neither reserved inputs nor observations.
This diagram represents no successful measurement or application screenshot.

## 2. Read the transform contract

The [registration module](../../examples/register_stellar_parities.py) uses identifier `stellar_parity_registration_v1`.
The [benchmark driver](../../examples/validate_stellar_parity_registration.py) separates preparation, prediction and comparison.
The applied formula is `reference = R × current + T`.
It maps current coordinates into the reference frame.
Rotation retains determinant `+1`; no reflection, scale change or shear is added.
A reflection reverses orientation; shear distorts angles.
The SVD method decomposes a matrix to calculate this rotation.
It uses the three training points’ centroid within each group, on current and reference sides.
A centroid is the mean of those three points’ coordinates here.
This internal mean neither mixes groups nor creates a global position.
New code explicitly copies the small historical formula without changing its parent.

| Fixed check | Condition |
|---|---|
| Roles | Three distinct training points and two distinct controls |
| Declared measurements | Five accepted current and five accepted reference measurements per group |
| Current and reference training triangles | Minimum height `20` pixels each |
| Training RMS | `<=1.5` pixel |
| Each control | Residual `<=1.5` pixel |
| Complete epoch | Four accepted groups |
| Point outside triangle | Descriptive extrapolation marker; no new threshold |

A measurement is declared accepted when its `accepted` field is `true` in supplied coordinates.
This benchmark does not establish that the declaration comes from valid pixel fitting.
The adapter extracts groups from the verified S2D-7 format without recalculating a centre.
It retains each group’s own admission even when its complete profile is refused.
A refusal blocks the relevant group; other groups remain examined.
A refused reference blocks that group at every epoch without fallback points.
An `unavailable` group has no usable `R/T`.
A group `refused` after excessive residuals retains diagnostic `R/T` without being admitted.
Missing or nonfinite data are never replaced with zero.
Nonfinite means undefined or infinite here.

The marker locates the control relative to the reference training triangle.
`C2`’s marker identifies extrapolation; it does not automatically cause refusal.
An excessive residual or another contract condition can cause that refusal.
Control distances must stay separate from residuals used to calculate `R/T`.
No registration or intergroup covariance is produced.
No global `R/T` pair is produced.
The four `R/T` pairs are never averaged.

### Understand the special E0 case

`E0` is the reference compared with itself.
With `is_reference=true`, the program first requires current measurements identical to the reference.
It then imposes identity for admissible groups.
This construction supplies no independent precision check.
Zero residuals at `E0` therefore do not validate other epochs.
A refused reference or invalid geometry does not become accepted through this identity.

## 3. Distinguish reserved coordinates from images

The benchmark is reserved for an internal step: coordinates are generated after stabilized sources are frozen and published.
Generation parameters are known and fixed in the roadmap.
This is neither external certification nor generator blindness.
Predictions are sealed before comparison with separate answers.
No input from this benchmark is generated during development.

It has four scenarios, eight epochs each and four groups: `32` epochs and `128` states.
These `128` states are coordinate registrations, not chapter 76’s `128` centres.
No pixel array or stellar fit is reused or calculated.
Gaussian noise with standard deviation `0.03` pixel is added to coordinates following the fixed recipe.
Gaussian describes a bell-shaped distribution; standard deviation describes the spread of variations.
True positions, expected transforms and expected states stay in separate answers.
Group motions are invented software tests, without a physical Seestar model.

| Fixed scenario | Tested situation | Expected result, without assumed success |
|---|---|---|
| `A` | Nominal coordinates | `28/28` registrations and `7/7` epochs admitted outside `E0`; mapping error `<=0.5` pixel |
| `B` | `C2` shifted `(+6,−4)` pixels at `parity_01/E3`, still declared accepted | Refuse control; admit other three groups; refuse epoch `E3` |
| `C` | Refused reference `F2` in `parity_10` | Group unavailable at eight epochs without `R/T`; retain other groups |
| `D` | Nearly aligned reference training points in `parity_11` | Same local block for defective geometry |

Mapping error compares transformed true points with true reference points.
It is evaluated at five positions per nominal group outside `E0`.
This is neither a pixel residual nor sky-astrometry error.
The detailed recipe of positions, seeds and motions remains available in the plan.
A seed is a number that makes a noise draw reproducible.

### Repeat the three phases, then read their states

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and this delivery’s sources.
Open PowerShell at the project root.
Choose a new output under `local/`; retain every previous attempt.
Do not change sources or dependencies between phases.
Generate the benchmark after publishing the source freeze, not during development.

Monitoring retains ten minutes, peak below `4` GiB and available memory above `1` GiB.
It retains more than `3` GiB of disk space and follows the actual calculation process.
Commands alone do not replace this external monitoring.
If `prepare` or `predict` returns `2`, stop the workshop.
Retain its message and partial files.
For `compare`, distinguish a failed target from a technical incident using fields and the message.

1. Declare this workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies to the session and its child processes; outputs stay in its `local/` subfolder.

2. Prepare coordinates only in a new output.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py prepare local/recalage-groupes-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation returns `0` and creates `manifest.json`, separate answers and inputs in `cases/`.
No NPY or FITS is generated.

3. Predict states without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py predict local/recalage-groupes-demo/inputs/manifest.json --output local/recalage-groupes-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass returns `0` and retains `predictions.json`, `prediction-seal.json` and progress files.
The seal must exist before comparison with answers.

4. Compare sealed predictions with answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py compare local/recalage-groupes-demo/inputs/manifest.json --predictions local/recalage-groupes-demo/predictions/predictions.json --output local/recalage-groupes-demo/comparison
$LASTEXITCODE
```

**Check.** Read `comparison.json` before interpreting the exit code.
A complete report can return `2` when coordinate targets fail.
If that file is missing, retain the message and partial files before attempting a read.

5. Read completeness, targets and limits.

```powershell
$comparaison = Get-Content .\local\recalage-groupes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, coordinate_targets_passed, case_count, group_state_count | ConvertTo-Json
$comparaison | Select-Object A_nonreference_accepted_groups, A_nonreference_accepted_epochs, A_true_probe_count, A_maximum_true_probe_error_pixels | ConvertTo-Json
$comparaison | Select-Object coordinate_contract_only, pixel_pipeline_qualified, real_images_authorized, global_transform_defined | ConvertTo-Json
```

**Check.** Counts concern epochs and group states, not measured centres or qualified images.
`coordinate_contract_only=true` stays distinct from pixel or real-image authorizations.

6. Read A-E1’s four separate transforms.

```powershell
$epoque = $comparaison.results | Where-Object case_id -eq 'A-E1'
$epoque.groups | Select-Object group_id, accepted, R, T | ConvertTo-Json -Depth 5
[pscustomobject]@{R_global_present=($epoque.PSObject.Properties.Name -contains 'R'); T_global_present=($epoque.PSObject.Properties.Name -contains 'T')} | ConvertTo-Json
```

**Check.** Each group retains its own `R/T`.
Both `R_global_present` and `T_global_present` return `false`; no global pair is produced.

7. Check E0 markers and A-E1 controls.

```powershell
$reference = $comparaison.results | Where-Object case_id -eq 'A-E0'
$reference.groups | Select-Object group_id, reference_identity_by_definition, independent_control_test_performed | ConvertTo-Json
$epoque.groups[0].controls | Select-Object label, extrapolated, independent_test, residual_pixels | ConvertTo-Json
```

**Check.** Accepted `A-E0` identities are constructed and non-independent.
In `A-E1`, control `C1` is inside and `C2` extrapolated.
An extrapolation marker does not replace reading the residual.



### Coordinate-benchmark result reproduced on 16 December 2026

The clean export uses sources frozen at commit `6e629e15`.
Its `768` Git contents are verified; the `16` public FITS files are excluded from this export.
All `60` targeted checks pass before generating the coordinate-only reserved benchmark.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases retain unchanged sources and inputs.
Monitoring follows the actual calculation process, not only the Windows launcher.
Commands show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Scenario | Admitted epochs | Admitted groups | Refused groups with diagnostics | Unavailable groups |
|---|---:|---:|---:|---:|
| `A` | 8 / 8 | 32 / 32 | 0 | 0 |
| `B` | 7 / 8 | 31 / 32 | 1 | 0 |
| `C` | 0 / 8 | 24 / 32 | 0 | 8 |
| `D` | 0 / 8 | 24 / 32 | 0 | 8 |

The report retains `complete=true`, `coordinate_targets_passed=true` and `exit_code=0`.
An expected-refusal target can pass; passing this benchmark does not mean admitting every state.
For `A` outside `E0`, `28` groups out of `28` and `7` epochs out of `7` are admitted.
Maximum mapping error is `0.087358` pixel across `140` invented true positions.
These positions belong to five points per nominal nonreference group.
This error measures neither sky accuracy nor pixel-based centring.

The report retains `111` admitted, `1` refused and `16` unavailable states.
These counts describe imposed defects; they are not an image-performance rate.
The `14` admitted `E0` identities remain constructed and non-independent.
At `B-E3`, `parity_01` is refused; `C2`’s residual is `7.178130` pixels, above `1.5`.
Its diagnostic `R/T` remain retained; the other three groups are admitted.
In `C`, `parity_10` is unavailable at eight epochs because its reference was refused.
In `D`, `parity_11` is unavailable at eight epochs because its reference triangle is defective.
Unavailable states have no `R/T`, including at `E0`.
A refused group’s diagnostic transforms are not admitted transforms.
Outside controls retain their descriptive marker without a new refusal threshold.
`pixel_pipeline_qualified=false`, `real_images_authorized=false` and `global_transform_defined=false` remain explicit.
No real-image receipt is produced.
Reproducing this now-known benchmark is not a new independent reserved exercise.



## 4. Troubleshoot and retain the result’s scope

| Symptom | Action and result to check |
|---|---|
| Output already exists | Retain the attempt; choose a new output |
| Different hash or incomplete ledger | Retain the incident; do not interpret a normal report |
| Refused group reference | Retain its eight unavailable states; read other groups |
| Outside control | Read its residual and marker without inventing a new threshold |
| E0 seems perfect | Retain the non-independent identity marker |
| Comparison code `2` | Read `complete`, `coordinate_targets_passed` and the message |

`prepare` and `predict` return `0` if their phase is complete and intact, otherwise `2`.
`compare` can retain `complete=true` and return `2` when coordinate targets fail.
Code `2` therefore does not always mean interruption.
No failure triggers tuning of the generator or criteria.
Field `pixel_pipeline_qualified` stays `false` regardless of coordinate-benchmark success.
`real_images_authorized=false` also remains; no real-data receipt is issued.

Milestone `T1` stays open.
A fresh image-based reserved exercise must still check the complete measurement/registration chain before real use.
Training points and controls must be fixed before its analysis.
No stellar recovery, astrometric accuracy, identity, moving-object track or real cause is qualified here.
No USB, FITS, catalogue or astronomical network is involved.

**Short check.** Is an outside `C2` automatically refused? Answer: no.
Extrapolation is descriptive; residual criteria and other checks still apply.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No accessibility audit, beginner trial or conformity certificate is claimed.
