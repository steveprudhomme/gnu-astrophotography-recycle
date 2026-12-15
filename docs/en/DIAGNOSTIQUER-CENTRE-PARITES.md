# Diagnose the shared-centre assumption across parity groups

[Version française](../DIAGNOSTIQUER-CENTRE-PARITES.md).

**Goal.** Understand what changes when four pixel groups no longer share the same centre or width.
The [S2D-6 plan](../../ROADMAP.en.md#t1-s2d-6--isolate-model-assumptions-with-synthetic-inputs) fixes the recipe before calculations.
Images in this workshop are entirely synthetic.
No real image, USB archive or astronomical request is involved.
The delivered version is `0.17.0-alpha.11`, written `0.17.0a11` for Python.
The experimental tool stays separate from historical engines and changes no `gar` command.
Earlier parameters, criteria and results remain preserved.

The pathway is for beginners, from age 10 with help preparing tools.
This goal is not a child trial or verified school level.
Start by imagining four groups of small squares on the same notebook.
Can one central point describe their four light spots?
This workshop asks that question under invented, known conditions.

## 1. Understand the words and question

| Term | Meaning in this workshop |
|---|---|
| Parity | Group defined by even or odd row and column indices |
| Centre | Position used to describe the middle of a light profile |
| Profile | Model describing how light is distributed around a centre |
| Gaussian | Describes a smooth bell-shaped form here |
| Admission | State in which all profile criteria are met |
| Reserved benchmark | Separate evaluation set, with answers hidden until predictions are frozen |
| Width `sigma` | Spread parameter of a Gaussian profile, in pixels |
| Factor | Property whose predefined states are compared |
| Noise | Variation added to image values according to a known rule |
| Realization | One particular noise draw |
| ADU | Image numerical unit; it does not directly represent a photon count |
| Manifest | File describing inputs and their provenance |
| Hash | Code calculated from bytes to check their preservation |
| Seal | List of hashes linking predictions to the files they describe |
| Residual | Difference between an image value and the model’s predicted value |

Indices start at zero.
Groups `p00`, `p01`, `p10`, `p11` use `(row modulo 2, column modulo 2)`.
Modulo `2` means the remainder after division by two: `0` for even, `1` for odd.
These names represent no demonstrated physical colour.
The [declared-geometry guide](EXAMINER-GEOMETRIE-PARITES.md) explains this limit.

`c0` is the point used as a guide before fitting.
For `C0`, all four profiles share this centre.
For `C1`, they have four declared centres, distributed across two horizontal positions.
In `C1`, `c0` remains only their conventional mean.
A distance to that mean is not a physical error relative to a true shared centre.

## 2. Read the recipe before results

The 32 arrays each measure `81 × 81` pixels.
One isolated source is constructed in each array.
The workshop crosses `2` centre states, `2` shape states, `2` positions and `4` noise realizations.
The product `2 × 2 × 2 × 4` gives `32` cases.
This crossing is a factorial design: each planned combination has its case.

| Factor | First state | Second state |
|---|---|---|
| Centre `C` | `C0`: four centres equal `c0` | `C1`: horizontal `−1` pixel for `p00/p11`, `+1` for `p01/p10` |
| Shape `F` | `F0`: `sigma_x=sigma_y=2` throughout | `F1`: circular sigmas `1,2,3,2` in the four groups’ order |
| Position `P` | `P0`: `c0=(40,40)` | `P1`: `c0=(41,41)` |

Coordinates are written `(x,y)`; `x` identifies the column and `y` the row.
All profiles are circular, with zero correlation between the two coordinates.
The constant background is `8000` ADU.
The integrated flux coefficient is `200000` ADU for each group.
This coefficient is not the sum of that group’s sampled pixels.
Do not compare these two quantities as if they were identical.
No slope, saturation, missing value or clipping is added.

`N0` receives no added noise.
`N1`, `N2` and `N3` receive Gaussian noise with standard deviation `250` ADU.
Standard deviation describes the spread of variations around their mean.
For each `P/N` pair, the same noise array serves all four `C/F` combinations.
This paired noise helps comparison; it does not represent four independent draws.
For `N=1..3`, the seed is `2026121406 + 10 × P + N`.
A seed is the number that makes a draw reproducible.
The set therefore contains eight noiseless and 24 noisy cases.

![Synthetic diagram of shared centre C0 and four declared centres C1, with F0 and F1 widths](../images/diagnostic-centre-parites.svg)

**Read without the image.** In `C0`, all four markers lie on guide `c0`’s vertical line.
In `C1`, `p00/p11` are one pixel left; `p01/p10` are one pixel right.
The central line in `C1` represents a conventional mean, not a fifth measured centre.
Widths all equal `2` in `F0` and `1,2,3,2` in `F1`.
Text and shapes carry the information; no physical colour is assigned.
The diagram describes the recipe, not a sensor image or application screenshot.

## 3. Separate preparation, prediction and comparison

Preparation writes NPY arrays, their manifest and answers in separate files.
NPY is a NumPy array format; this set does not produce FITS observations.
Integration adds the model over each pixel’s area.
Gauss–Legendre is a numerical integration method here.
The independent generator compares its orders `32` and `64`.
The permitted maximum difference is `0.0001` ADU per pixel after flux scaling.
Order `64` supplies the retained arrays.
This integration check is not sensor validation.

Prediction calls unchanged `fit_star` once per image.
`fit_star` is an internal function, not a `gar` command.
A variant is a verification fit planned in advance.
Its nine variants, refusals and not-run states stay visible.
A not-run state is not a measurement equal to zero.
All predictions are sealed before comparison with answers.
A changed input or source causes failure; an incomplete set does not become a normal summary.
The attempt retains partial failures and replaces no existing output.
It changes no threshold after reading results.

### Repeat the three operations separately

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and the version delivered with this diagnostic.
Open PowerShell at the project root.
Check available resources before calculation; required time depends on the computer.
The monitored pass retains ten minutes, peak below `4` GiB and available memory above `1` GiB.
Commands alone do not replace that external monitoring.
Choose a new tree under `local/`; retain every earlier attempt.
Do not change sources or dependencies between the three operations.
If a step returns `2`, stop the workshop and retain its message before proceeding.

1. Declare this workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies only to this PowerShell session and its child processes.
Following outputs stay in the `local/` subfolder of that root.

2. Prepare synthetic arrays in a new output.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py prepare local/parites-centre-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation creates `manifest.json`, `truth.json` and arrays in `arrays/`.
Answers remain separate from the manifest read for prediction.

3. Produce predictions without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py predict local/parites-centre-demo/inputs/manifest.json --output local/parites-centre-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass creates `predictions.json` and `prediction-seal.json`.
The seal must exist before comparison.

4. Compare sealed predictions with answers.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py compare local/parites-centre-demo/inputs/manifest.json --predictions local/parites-centre-demo/predictions/predictions.json --output local/parites-centre-demo/comparison
$LASTEXITCODE
```

**Check.** Successful comparison creates `comparison.json` and returns `0`.
A scientific refusal can belong to a complete execution with code `0`.
An incomplete set or failed integrity returns `2`; retain its message and files.

5. Read the synthetic report’s states.

```powershell
$comparaison = Get-Content .\local\parites-centre-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, case_count, accepted, reserved_validation, real_physical_cause_demonstrated | ConvertTo-Json
$comparaison.aligned_noiseless_controls | Select-Object case_id, accepted, common_centre_error_pixels | ConvertTo-Json -Depth 4
```

**Check.** Read admission separately from the complete-execution state.
The two controls correspond to `C0/F0/N0`, at both positions.
Their admission qualifies no real image.


### Synthetic result reproduced on 15 December 2026

The clean export uses sources frozen at commit `7e9ad2f`.
Its `754` Git contents are verified; the `16` public FITS files are excluded from this export.
All `166` targeted checks pass: `43` for the new tool and `123` for the retained profile.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases finish with code `0`; sources and inputs remain unchanged.
Benchmark monitoring follows the actual calculation process, not only its launcher.
Commands above show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Synthetic cases | Admitted noiseless, out of 2 | Admitted noisy, out of 6 | Refused, out of 8 |
|---|---:|---:|---:|
| `C0/F0` | 2 | 6 | 0 |
| `C1/F0` | 0 | 0 | 8 |
| `C0/F1` | 0 | 0 | 8 |
| `C1/F1` | 0 | 0 | 8 |

Both `C0/F0/N0` controls are admitted.
Noise alone does not prevent admission of this set’s six noisy `C0/F0` cases.
Cases with separate centres or different widths are refused in this recipe.
The maximum error relative to the shared centre is `0.065499` pixel among eight admitted `C0/F0` cases.
This value is conditional on their admission; it describes neither refused cases nor `C1`.
In `C1`, `common_centre_error_pixels` stays `null`: no true shared centre is defined.

The `288` states include `120` admitted, `48` refused and `120` `not_run_primary_refused` states.
An admitted variant state does not mean that the complete profile is admitted.
The set retains `56` descriptive paired contrasts, without assumed statistical independence.
A contrast is the difference between two cases connected by a planned factor here.
It supplies no new physical evidence.
`reserved_validation=false` and `real_physical_cause_demonstrated=false` remain explicit.
No refusal rate was required; these results relax no criterion.



## 4. Read differences without inventing a cause

| Comparison | Question asked |
|---|---|
| `C0/F0/N0`, at both positions | Does the model describe aligned noiseless controls? |
| `C0/F0/N1..3` | What changes with noise alone? |
| `C1/F0` against `C0/F0` | What changes when centres separate? |
| `C0/F1` against `C0/F0` | What changes with different widths? |
| `C1/F1` against other states | What changes when both factors combine? |

An optimiser can converge and still fail admission criteria.
Convergence means its numerical search stops according to its rules.
Refusals and unexpected results remain necessary to understand the model.
Statistics for admitted centres are conditional on admission; they do not describe refused cases.
The workshop requires no particular refusal rate.
If both aligned noiseless controls fail, examine generation and conventions before interpretation.
Do not tune criteria to make those controls pass.

## 5. Troubleshoot by symptom

| Symptom | Action and result to check |
|---|---|
| Output already exists | Retain the attempt; choose a new output |
| Changed file or hash | Retain the incident; do not interpret comparison |
| Incomplete predictions | Read the message; do not start comparison |
| Refused profile | Read its cause and the variants’ states |
| Not-run variant | Retain its state; invent no centre |
| Distance to `c0` in `C1` | Name it a conventional offset, not a shared physical error |

This is an open diagnostic: its factors and answers are known.
It is neither a new reserved benchmark, calibration nor false-positive rate.
Calibration relates a measurement to a known reference.
A false positive is an incorrectly reported signal; this attempt does not measure its frequency.
It searches for no asteroid, satellite or other moving object.
Sensitivity observed in these invented images demonstrates no cause in real observations.
Milestone `T1` stays open.
A new profile requires a separate plan and qualification before any real image.

**Short check.** In `C1`, do all groups have a true shared centre? Answer: no.
Point `c0` is only a conventional mean in that state.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No beginner trial, accessibility audit or conformity certificate is claimed.
