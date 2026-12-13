# Check a light model integrated over each pixel

[Version française](../QUALIFIER-PRF.md).

**Goal.** Compare two calculations of the same mathematical model on open synthetic arrays.
The [T1-S2D-2 plan](../../ROADMAP.en.md#t1-s2d-2--qualify-pixel-integration-on-synthetic-arrays) fixes cases and criteria before calculation.
This step prepares a future estimator; no FITS is opened and no stellar centre is estimated.
**A small numerical error qualifies this calculation in tested cases; it does not validate an instrument.**

Imagine rain falling on a grid-covered floor.
A square collects rain over its entire area, even if intensity varies within it.
PRF plays that role for a light model: it adds the contribution over each pixel.
A value only at the square’s middle describes a different quantity.
The [official GaussianPRF model](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.GaussianPRF.html) explains this integration and normalisation.

The pathway aims at beginners aged 10 and up, with help preparing tools.
This goal remains distinct from a child trial, verified school level or accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.

**Checked exercise.** Clean export `908b0be` finishes qualification with code `0`, on 13 December 2026.
The 72 tests passed before this qualification; an initial local technical run had preceded the clean export.
Criteria remained unchanged and trials are retained.
Prepared dependencies were reused; no fresh Windows installation was verified.

## 1. Understand the terms

| Term | Meaning in this exercise |
|---|---|
| Pixel | Square of unit area in our model |
| PRF | Model of light accumulated over the pixel’s area |
| Numerical primitive | Reusable calculation function, checked before building an estimator |
| Estimator | Tool that will calculate an unknown value from data in a future step |
| Gaussian | Regular light distribution, described here by a centre and spread |
| Unit flux | Total quantity fixed at `1` to compare calculations |
| Phase | Fractional part of a position within the grid |
| Covariance | Matrix describing the spread and tilt of the mathematical shape |
| Independent reference | Other calculation of the same integral that does not call the compared primitive |
| Quadrature | Method approximating an integral using selected points and weights |
| Derivative | Change in the result when a parameter changes slightly |
| Absolute error | Numerical distance between two values, without division by a nearly zero value |
| Geometric mask | Choice of coordinates to evaluate according to a fixed shape |
| Open benchmark | Cases published and known during development, without blind validation |

Flux `1` provides a comparison unit; it does not represent a photon or a calibrated ADU measurement.
A finite window leaves part of the Gaussian’s wings outside.
Its truncated sum therefore does not automatically equal total flux over the entire plane.

## 2. Understand covariance and the two calculations

Parameters `sigma_x` and `sigma_y` describe spread along grid directions, in native pixels.
Parameter `rho` describes the link between these directions.
`rho` is dimensionless; covariance terms are in square pixels.
The covariance matrix has diagonal terms `sigma_x²`, `sigma_y²` and cross term `rho*sigma_x*sigma_y`.
It describes a shape here, not uncertainty in a measured centre.

Imagine a round spot becoming oval and tilting.
The adapter translates that description into principal widths and the angle requested by `GaussianPRF`.
It retains the same mathematical model instead of choosing a new shape after comparison.
Inputs must remain finite, with strictly positive flux.
Covariance must be positive definite: `sigma_x > 0`, `sigma_y > 0` and `abs(rho) < 1`.
`abs` means distance from zero; negative `rho` therefore remains permitted.
The code’s accepted domain can exceed tested values; only published cases carry this qualification.

The production primitive calls `GaussianPRF` from Photutils `3.1.1`.
The independent reference directly integrates Gaussian density with `32×32`, then `64×64` Gauss–Legendre quadrature, within each pixel.
It calls neither the adapter nor the cumulative function used by `GaussianPRF`.
A successful comparison first requires the reference’s two precisions to be sufficiently close.
This independence concerns numerical methods; verification remains internal to the project.

## 3. Find the fixed cases and criteria

Eight shapes are crossed with four phases, giving 32 open cases.
The 32 cases and their errors must remain published, including refusals.

| `sigma_x` | `sigma_y` | `rho` |
|---|---|---|
| 0.5 | 0.5 | 0 |
| 4 | 4 | 0 |
| 0.5 | 4 | 0.8 |
| 4 | 0.5 | -0.8 |
| 1.1 | 2.3 | 0.35 |
| 2.3 | 1.1 | -0.35 |
| 1.5 | 1.5 | 1e-10 |
| 1.5 | 1.5 | -1e-10 |

Phases are `(0,0)`, `(0.13,0.71)`, `(0.49,0.51)` and `(0.83,0.27)`.
Nearly circular shapes also check angle conversion when orientation becomes weakly determined.
The comparison grid has 15×15 coordinates; sum and positivity checks use 81×81 coordinates.

| Check | Fixed limit |
|---|---|
| Difference between `32×32` and `64×64` references, values and derivatives | At most `5e-11` per unit flux |
| Integrated values, primitive against reference | Absolute error at most `5e-10` per unit flux |
| Numerical derivatives | Absolute error at most `5e-7` |
| Sum over 81×81 | Difference from flux `1` at most `5e-10` |
| Smallest value | At least `-5e-13`, without erasing negative values |
| Full grid against masked coordinates | Difference at most `5e-12` |

Notation `5e-10` means five times ten to the power minus ten, or `0.0000000005`.
Derivatives use two steps, `1e-4` and `5e-5`.
Calculation names are `x_0`, `y_0`, `log_sigma_x`, `log_sigma_y` and `rho`.
The two `log_sigma` names designate logarithmic widths.
A centred difference compares a small positive variation with a small negative variation of the same parameter.
Logarithmic widths allow comparison of relative changes; this produces no physical uncertainty.
For a step `h`, widths are multiplied by `exp(h)` and `exp(-h)`.
The exponential function `exp` here provides positive factors for that relative change.
Position derivatives are per pixel; derivatives of logarithmic widths and `rho` are per dimensionless unit.
Each value and derivative is normalised to unit flux before comparison.

## 4. Repeat the open qualification

Prepare tools with the [installation guide](../../INSTALL.en.md) and [beginner pathway](DEMARRER-DE-ZERO.md).
Open PowerShell in the project folder, which contains `.venv/` and `examples/`.
Choose a destination that does not exist; retain earlier trials.
Guards require 3 GiB of disk plus 512 MiB, and estimated memory plus 1 GiB.
Estimated arrays remain below 256 MiB; an unknown resource retains its refusal.

1. Run the qualification recipe.

```powershell
.\.venv\Scripts\python.exe examples/qualify_pixel_integrated_prf.py --output local/prf-qualification
$LASTEXITCODE
```

**Check.** Output contains `qualification.json`, `cases.csv`, `derivatives.csv`, `benchmark.csv` and `qualification.png`.
The case table has 32 rows; the derivative table has `32×5×2 = 320` rows.
The timing table has three rows, one per repetition.
Code `0` requires complete processing, satisfied criteria, respected budget and intact sources.
A failed criterion must remain visible; limits are not adjusted after reading results.

2. Display states before reading the figure.

```powershell
$bilan = Get-Content .\local\prf-qualification\qualification.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, execution_complete, numerical_passed, timing_passed, qualification_passed, all_sources_unchanged, all_generated_products_invalidated, fits_files_opened, stellar_fit_run, measured_centroid_available, physical_model_validated, reserved_benchmark, exit_code
$bilan.benchmark | Select-Object evaluation_count, durations_seconds, total_duration_seconds, masked_grid_max_abs_error, fitted_centres
```

| Field | Question it answers |
|---|---|
| `execution_complete` | Did all expected calculations and products complete? |
| `numerical_passed` | Are case and masked-coordinate numerical criteria satisfied? |
| `timing_passed` | Do the 2160 evaluations remain within the 120-second budget? |
| `qualification_passed` | Are all those checks and source integrity satisfied together? |
| `all_generated_products_invalidated` | Did an integrity failure invalidate every product? |

Processing marked `complete` can retain a failed criterion: also read `qualification_passed` and `exit_code`.
Checked sources are listed in `source_profile`; library versions accompany their provenance.
A numerical or timing failure remains usable as failed evidence if sources are intact.
An integrity failure requires retaining all CSV and media as invalidated evidence, without admitted interpretation.
Code `2` retains a failed criterion or partial processing; code `1` signals refusal or a global error.
Code `2` without a report can also come from a syntax error; read `usage:`.
The code alone does not guarantee that a report could be written.

### Find the three roles in the code

| File | Role to examine |
|---|---|
| [pixel_integrated_prf.py](../../examples/pixel_integrated_prf.py) | Check inputs, convert covariance and call the official primitive |
| [reference_pixel_integrals.py](../../examples/reference_pixel_integrals.py) | Directly integrate Gaussian density using a different numerical method |
| [qualify_pixel_integrated_prf.py](../../examples/qualify_pixel_integrated_prf.py) | Visit fixed cases, compare, time and retain every result |

Both calculations receive the centre; these files do not yet contain a stellar-centre estimator.

### Read the observed report on open arrays

The 32 cases and 320 derivative comparisons satisfy published criteria.
`execution_complete`, `numerical_passed`, `timing_passed`, `qualification_passed` and `all_sources_unchanged` are `true`.
`all_generated_products_invalidated` is `false`; `fits_files_opened` is `0`.
Estimated-centre, stellar-fitting, physical-model and reserved-benchmark flags remain `false`.

| Check | Rounded observed maximum, except minimum | Fixed limit | Result |
|---|---|---|---|
| GL32/64 value convergence | `7.216e-16` | `5e-11` | Passed |
| GL32/64 derivative convergence | `2.331e-11` | `5e-11` | Passed |
| Integrated-value error | `5.551e-16` | `5e-10` | Passed |
| Derivative error | `2.109e-11` | `5e-7` | Passed |
| 81×81 sum difference from unit flux | `5.196e-14` | `5e-10` | Passed |
| 81×81 minimum | `0` | At least `-5e-13` | Passed |
| Full-grid/masked-coordinate difference | `0` | `5e-12` | Passed |

![Calculated errors for 32 open synthetic cases: all circles pass and remain below the integrated-value limit](../images/prf-qualification-ouverte.png)

**Read without the image.** The plot shows integrated-value error per unit flux for cases numbered 0 through 31.
The maximum is about `5.551e-16`, below the `5e-10` limit line.
A circle means all case criteria passed; a cross would signal at least one failure.
Shape carries status; colour supplements it.
The logarithmic vertical axis displays `1e-16` through `1e-6`, grouping lower errors at its bottom limit.
This scale compares powers of ten; exact values remain in JSON and CSV files.
Derivatives, masked coordinates and durations have their own checks in the report.
The figure copies an executed synthetic rendering without modification; it is not a screenshot.

## 5. Read timing within its scope

Timing uses 40 synthetic positions on a 49×49 grid and nine fixed geometric masks.
These distinct positions reuse the 32 cases with different integer origins.
Masks are three discs with radii 10, 12 and 14, followed by four parities of disc 12.
Two other masks remove a core of radius 2, then 3, from disc 12.
Each mask is evaluated on the full grid and masked coordinates, with three repetitions.
The total is `40×9×2×3 = 2160` timed evaluations.
The budget for these evaluations is 120 seconds; exceeding it remains distinct from numerical errors.
Duration depends on the machine and its activity; the report retains this information.
Durations include loops and comparisons; module initialisation is timed separately.

| Observed measure | Rounded duration, seconds |
|---|---|
| Repetition 0, 720 evaluations | `0.409` |
| Repetition 1, 720 evaluations | `0.384` |
| Repetition 2, 720 evaluations | `0.382` |
| Total for 2160 evaluations | `1.176` |
| Full runner execution, excluding module initialisation | `11.917` |
| Module initialisation, separate | `0.986` |

Durations are rounded; JSON retains exact numbers.
The timed total respects the 120-second budget on this machine only.
Provenance declares Windows AMD64, 32 logical processors and Python `3.13.6`.
Estimated arrays use 96 MiB, below the 256 MiB ceiling; this is not measured peak memory.

These evaluations are neither 40 converged fits nor an archive analysis.
No optimiser searches for a centre and no FITS is opened.
Backgrounds, amplitudes by Bayer colour and noise models await a future stellar contract.
A recipe applied to these open arrays does not measure recovery of a natural object.

## 6. Solve a problem by its symptom

| Symptom | Action and result to check |
|---|---|
| Existing destination | Retain the trial and choose a new name |
| Incompatible Photutils version | Prepare the required version; retain the refusal |
| Unconverged reference | Retain failure; do not declare a successful comparison |
| Failed numerical criterion | Read the case and criterion; retain fixed thresholds |
| Time budget exceeded | Distinguish this overrun from numerical checks |
| Source changed during calculation | Retain all products as invalidated evidence |
| Small-window sum below `1` | Read window size; its sum does not cover the whole plane |

**Short check.** Does a sufficiently small numerical error prove that the shape describes real Seestar stars? Answer: no.
A future estimator requires its own contract, roles and reserved cases before measurement.
This step qualifies no natural positive control, motion, identity, clock or sky position.

## 7. Find sources

Photutils Developers. (n.d.). *GaussianPRF — photutils 3.1.1* [API documentation]. Retrieved 13 December 2026, from [official GaussianPRF documentation](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.GaussianPRF.html).

GNU Astrophotography Recycle. (2026). *T1-S2D-2 — qualify pixel integration on synthetic arrays* [Numerical protocol]. [Roadmap](../../ROADMAP.en.md#t1-s2d-2--qualify-pixel-integration-on-synthetic-arrays).

References explain tools; cases, criteria and budgets come from the project protocol.
The target remains WCAG 2.2 AA with reading criterion 3.1.5 AAA.
No beginner trial, global audit or formal ISO review is claimed.
