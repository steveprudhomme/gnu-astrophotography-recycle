# Measure the four parity groups independently

[Version française](../MESURER-PARITES-INDEPENDANTES.md).

Delivered version: `0.17.0-alpha.12`, written `0.17.0a12` for Python.

**Goal.** Fit a centre and shape for each of four pixel groups in an entirely synthetic exercise.
The [S2D-7 plan](../../ROADMAP.en.md#t1-s2d-7--independent-group-centres-and-shapes-on-synthetic-inputs) fixes this contract before calculations.
The new model is separate; historical calculations, criteria, sources and results stay preserved.
This contract does not declare the old profile corrected.
It supplies no global centre, mean of centres or registration.
No `gar` command changes.

The pathway is for beginners, from age 10 with help preparing tools.
This goal is not a child trial or verified school level.
Imagine four groups of squares, each with its own small light spot.
This workshop describes each spot independently before considering a later shared use.

## 1. Understand the four results

| Term | Meaning in this guide |
|---|---|
| Index | Row or column number, starting at zero here |
| Parity | Group defined by even or odd row and column indices |
| Centre | Position describing the middle of a light profile |
| Profile | Model describing the distribution of light |
| Sigma | Profile spread parameter, in pixels |
| Shape | Widths and orientation describing that spread |
| Variant | Verification fit planned in advance |
| Admission | State in which all required criteria are satisfied |
| Residual | Difference between an image value and the model value |
| Weight | Importance given to a pixel in fitting |
| Degrees of freedom | Number of useful pixels minus the number of fitted parameters |
| Covariance | Table describing uncertainties and their relationships within the model |
| ADU | Image numerical unit, without direct conversion to photons |
| Background | Image level outside the modelled signal |
| Annulus | Region around the guide used to estimate that background |
| Mask | Set of pixels excluded from calculation |
| Hash | Code calculated from bytes to check their preservation |
| Seal | List of hashes connecting predictions to their inputs |
| Reserved benchmark | Separate evaluation set, with answers hidden until predictions are frozen |

Groups `p00`, `p01`, `p10`, `p11` use `(row modulo 2, column modulo 2)`.
Modulo `2` gives the remainder after division by two: `0` for even, `1` for odd.
`x` identifies the column; `y` identifies the row.
These names establish no physical colour or stellar identity.
The [declared-geometry guide](EXAMINER-GEOMETRIE-PARITES.md) explains this limit.

![Fictional diagram: four separate frames each contain a centre, a shape and five variant slots](../images/parites-independantes.svg)

**Read without the image.** Each frame represents a group with its own centre and shape.
Frames are separated for reading; their positions do not represent observed pixel positions.
Each group has five slots: primary, radii `10` and `14`, dilated mask and constant background.
The diagram marks no admission; it describes the planned result structure.
No central point combines the four groups.
This is a fictional diagram, not an application screenshot or observation.

A group is admitted only if all five variants pass.
The complete profile is admitted only if all four groups pass.
A refused primary blocks its group’s other four variants.
Other groups remain examined.
Each returned profile retains twenty slots; a not-run state is not a zero measurement.
Distances between groups remain descriptive, without error relative to a nonexistent shared centre.
No cross-group covariance is produced.

## 2. Read the new numerical contract

The [experimental model](../../examples/guided_stellar_prf_by_parity.py) uses identifier `guided_stellar_prf_by_parity_v1`.
The [workshop driver](../../examples/validate_stellar_prf_by_parity_open.py) separates preparation, prediction and comparison.
This model leaves centre and shape free in each of its five variants.
The earlier profile retains its nine variants and historical calculations.
Comparing their counts is insufficient to declare a validated improvement.
The [previous diagnostic](DIAGNOSTIQUER-CENTRE-PARITES.md) remains preserved with its results.
Fresh arrays prevent treating admission counts as a comparison on the same inputs.

| New-contract element | Fixed value |
|---|---|
| Native window | `49 × 49` pixels; no flip or resampling |
| Background | Annulus with radii `16–24` pixels; at least `100` pixels per group |
| Fit pixels | At least `25` per group |
| Mask | Nonfinite values or `>=65000`; dilated variant uses `3 × 3` square |
| Noise proxy | `max(1 ADU, 1.4826 × MAD)` per group; weights fixed across variants |
| Single start | Supplied guide, `sigma_x=sigma_y=3.5`, `rho=0` |
| Bounds | Offset from guide `±6` pixels; sigma `0.5–4`; rho `−0.8–0.8` |
| Complete parameters | `9` per group; `7` for constant background |
| Variants | Primary radius `12`, radii `10/14`, dilated mask, constant background |
| Distance to same-group primary | `<=0.5` pixel for each required variant |
| Weighted residual sum of squares / degrees of freedom | `<=5`, without calling it calibrated chi-square |
| Valid-pixel peak / noise | `>=5` |
| Rank and condition | Full rank; normalized condition `<=1e8` |
| Maximum formal centre uncertainty | `<=0.5` pixel, conditional on the model |
| Numerical search | Retained BVLS/TRF; maximum `300` evaluations and `4000` calls per variant |

Dilating a mask extends the excluded area around relevant pixels.
A nonfinite value is undefined or infinite; calculation does not use it.
MAD means median absolute deviation from the median here.
The proxy approximates noise; it is not a complete physical sensor model.
Between images, this proxy and weights can change.
A lower weighted residual therefore does not, alone, establish a better model.
The score adds squared weighted differences, then divides by degrees of freedom.
This score is not a calibrated physical measurement.
`rho` describes a correlation between the shape’s two coordinates.
BVLS and TRF are numerical methods used to search for parameters within their bounds.
Calculation uses logarithms of widths; results remain expressed in pixels.
A slope describes a gradual background change along one direction.
Covariance remains conditional on the relevant group’s data, weights and assumptions.
It qualifies no complete physical uncertainty or sky position.

## 3. Prepare a fresh open exercise

The exercise contains exactly `32` arrays of `81 × 81` pixels, with one isolated signal each.
It crosses `2` centre states, `2` shape states, `2` positions and `4` noise realizations.
This is a factorial design: each planned combination has its case.
Previous arrays are not reused.

| Factor | First state | Second state |
|---|---|---|
| Centre `C` | `C0`: all centres at guide `c0` | `C1`: x−1 for `p00/p11`, x+1 for `p01/p10` |
| Shape `F` | `F0`: circular sigmas `2` throughout | `F1`: sigmas `1,2,3,2` for `p00,p01,p10,p11` |
| Position `P` | `P0`: guide `(40.25,40.75)` | `P1`: guide `(41.60,41.10)` |

Coordinates are written `(x,y)`; the point is the decimal separator in these examples.
The guide supplies the start; it does not become a global result centre.
All generated profiles are circular, with `rho=0`.
The constant background is `8000` ADU.
The integrated flux coefficient is `200000` ADU per group, distinct from the sum of its sampled pixels.

`N0` receives no added noise.
`N1`, `N2`, `N3` receive Gaussian noise with standard deviation `250` ADU.
Gaussian describes a bell-shaped distribution here; standard deviation describes its spread.
A realization is one particular noise draw.
Seed `2026121507 + 10 × P + N` makes each noisy draw reproducible.
The same noise array serves four `C/F` combinations for each `P/N` pair.
This paired noise does not represent four independent draws.
The set contains eight noiseless and 24 noisy cases.

The generator integrates light over each pixel’s area with an independent method.
It compares Gauss–Legendre orders `32` and `64`, a numerical integration method.
Order `64` is retained if the maximum difference stays `<=0.0001` ADU per pixel after flux scaling.
NPY arrays are NumPy files of numbers; they are not FITS observations.
Answers stay separate from the manifest read for prediction.
A manifest describes inputs, their factors and provenance.
All predictions are sealed before comparison with answers.
A changed input or incomplete set causes failure, never a normal summary.

### Repeat the three phases separately

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and this delivery’s sources.
Open PowerShell at the project root.
Choose a new tree under `local/`; retain every earlier attempt.
Do not change sources or dependencies between phases.
If `prepare` or `predict` returns `2`, stop the workshop.
Retain the message and files from that incident.
If `compare` returns `2`, read its fields and message to distinguish a failed target from a technical incident.

The monitored pass retains ten minutes, peak below `4` GiB and available memory above `1` GiB.
It also retains more than `3` GiB of disk space.
Commands alone do not replace that external monitoring of the actual calculation process.

1. Declare this workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies to the PowerShell session and its child processes.
Following outputs stay in the `local/` subfolder of that root.

2. Prepare synthetic arrays in a new output.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py prepare local/parites-independantes-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation returns `0` and creates `specification.json`, `manifest.json`, `truth.json` and arrays in `arrays/`.

3. Produce predictions without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py predict local/parites-independantes-demo/inputs/manifest.json --output local/parites-independantes-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass returns `0` and retains `predictions.json`, `prediction-seal.json` and its progress files.
Scientific refusals remain in these files; they do not become missing executions.

4. Compare sealed predictions with each group’s answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py compare local/parites-independantes-demo/inputs/manifest.json --predictions local/parites-independantes-demo/predictions/predictions.json --output local/parites-independantes-demo/comparison
$LASTEXITCODE
```

**Check.** Read `comparison.json` before drawing a conclusion from the exit code.
A complete report can return `2` when `open_targets_passed=false`.
If `comparison.json` is missing, retain the message and partial files before attempting to read the report.

5. Read execution states, targets and limits.

```powershell
$comparaison = Get-Content .\local\parites-independantes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, open_targets_passed, case_count, group_count, variant_state_count | ConvertTo-Json
$comparaison | Select-Object accepted, accepted_centres, maximum_accepted_centre_error_pixels, median_accepted_centre_bias_pixels, median_accepted_centre_bias_norm_pixels | ConvertTo-Json
$comparaison | Select-Object common_centre_defined, intergroup_covariance_available, reserved_validation, real_images_authorized | ConvertTo-Json
```

**Check.** Compare admissions with targets without confusing counts of profiles, groups and states.
Limit values do not change when a target fails.

6. Read the first profile’s four synthetic centres.

```powershell
$predictions = Get-Content .\local\parites-independantes-demo\predictions\predictions.json -Raw | ConvertFrom-Json
$profil = $predictions.results[0].profile
$profil.groups | Select-Object group_id, accepted, centre_native_pixels | ConvertTo-Json -Depth 4
($profil.PSObject.Properties.Name -contains 'centre_native_pixels') | ConvertTo-Json
```

**Check.** JSON identifiers `parity_00`, `parity_01`, `parity_10`, `parity_11` correspond to teaching groups `p00`, `p01`, `p10`, `p11`.
Each group’s coordinates use order `(x,y)`, in native pixels.
The final test returns `false`: no `centre_native_pixels` field exists at the profile’s global level.
A refused or missing group value must not be replaced with zero.


### Exercise result reproduced on 15 December 2026

The clean export uses sources frozen at commit `e0c33658`.
Its `761` Git contents are verified; the `16` public FITS files are excluded from this export.
All `191` targeted checks pass: `68` new checks and `123` from the retained historical profile.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases retain unchanged sources and inputs.
Monitoring follows the actual calculation process, not only the Windows launcher.
Commands show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Synthetic cases | Admitted profiles | Admitted groups |
|---|---:|---:|
| `C0/F0` | 8 / 8 | 32 / 32 |
| `C1/F0` | 8 / 8 | 32 / 32 |
| `C0/F1` | 8 / 8 | 32 / 32 |
| `C1/F1` | 8 / 8 | 32 / 32 |

The report retains `complete=true`, `open_targets_passed=true` and `exit_code=0`.
It counts `32` admitted profiles out of `32` and `128` admitted centres out of `128`.
The maximum error for admitted groups is `0.313180` pixel.
Their median-bias norm is `4.001489e-11` pixel.
If a statistic is `null`, no numerical value is available; it is not zero.
Notation `e-11` means multiply by ten to the power minus eleven.
It writes a very small number without a long row of zeros.
The pooled bias mixes `32` noiseless and `96` noisy centres in this exercise.
Its small value does not mean zero physical bias and can hide differences between factors.
These summaries cover admitted groups, including those within a refused complete profile.
They do not replace refused-group states or create a global position.

The `640` states include `640` admissions, `0` refusals and `0` `not_run_primary_refused` states.
An admitted variant does not mean that its group or complete profile is admitted.
Group positions remain separate; no mean is invented for the old registration.
`common_centre_defined=false`, `intergroup_covariance_available=false` and `real_images_authorized=false` remain explicit.
Open targets are read separately from completeness; no criterion changes after the result.
This exercise is no reserved qualification or demonstration of a real cause.



## 4. Interpret targets without assuming success

This open exercise’s targets are fixed before calculation: `32` admitted profiles and `128` admitted centres.
Each centre must stay within `<=0.5` pixel of its own group’s answer.
The median-bias norm must stay within `<=0.15` pixel.
Median bias combines the median `x` and `y` errors among admitted groups.
This descriptive statistic does not make groups independent experiments.
Summarizing their errors creates no global stellar position.
A norm gives the length of the offset vector.
These targets are not presumed results.
Every failure is retained; no tuning makes these known inputs pass.
`prepare` and `predict` return `0` when their phase is complete and intact, otherwise `2`.
`compare` can retain `complete=true` and return `2` when open targets are not met.
Also read `open_targets_passed`, report fields and the message; code `2` does not always mean interruption.

| Symptom | Action and result to check |
|---|---|
| Output already exists | Retain the attempt; choose a new output |
| Different hash | Retain the incident; do not interpret the report |
| Comparison code `2` | Read `complete`, `open_targets_passed` and the message to distinguish causes |
| Refused group primary | Retain four blocked states; read other groups |
| Not-run variant | Retain its state; invent no centre |
| Distant groups | Describe the distance; invent no shared centre |
| Mean wanted for registration | Stop that interpretation; no global point is supplied |

An open exercise is not a new reserved benchmark and produces no receipt authorizing real images.
Synthetic recovery confirms neither identity, astrometry, a real cause nor moving-object search performance.
Astrometry relates image positions to sky coordinates.
Milestone `T1` stays open.
Future per-group registration requires its own references, controls and separate qualification.
No real FITS, USB access, catalogue or astronomical network is involved here.

**Short check.** Do four admitted centres authorize their mean for the old registration? Answer: no.
This contract produces no global centre or registration transformation.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No accessibility audit, beginner trial or conformity certificate is claimed.
