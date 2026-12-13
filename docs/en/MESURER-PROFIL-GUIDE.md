# Measure a light profile with five chosen stars

[Version française](../MESURER-PROFIL-GUIDE.md).

**Goal.** Estimate the location of a light distribution in eight images, then compare its positions with stars.
This experimental T1-S2B recipe remains separate from historical engines.
It describes a **profile centre**, not automatically the physical nucleus of a comet.
The [published plan](../../ROADMAP.en.md#resume-on-13-december-2026--t1-s2b-guided-profile-on-eight-frames) fixes parameters before code.

Imagine eight photos of a lamp in front of fixed pins.
The pins help identify the same location, even if the camera turns slightly.
The light can also change shape. Its calculated centre can then move without displacement of the lamp.

The pathway aims at beginners aged 10 and up, with help preparing tools.
This goal establishes no child trial, verified school level or accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.

**Dated check.** The synthetic pathway was executed from a clean copy of code `dc478a0` on 13 December 2026.
Prepared dependencies were reused; this does not qualify a fresh Windows installation.

## 1. Understand terms and units

| Term | Meaning in this exercise |
|---|---|
| Frame | Image taken during an exposure |
| Native pixel | Original image square, before enlargement for viewing |
| ADU | Decoded FITS number; not calibrated brightness |
| Condensation | Brighter area within a diffuse shape |
| Profile | Mathematical model of the light distribution |
| Elliptical Gaussian | Smooth bell shape that can be wider in one direction |
| Amplitude | Height of the profile above background, in image values |
| Noise | Variation of values around the estimated background |
| Model width | Measure of the bell's spread; different from the radius of the examined area |
| Seed | Initial position that starts fitting, without being the measured centre |
| Guided region | Area chosen before fitting to restrict the search for a seed |
| Background | Values around the source, including sky, sensor and possible structures |
| Annulus | Band between two circles, used here to estimate background |
| Fit | Search for parameters that bring the model closer to valid pixels |
| Residual | Difference between an observed value and the model prediction |
| Control | Star kept out of fitting to examine its result |
| Extrapolation | Extension of the calculation outside the area enclosed by the training stars |
| Declared time | Time written in the FITS, without independent assurance of its accuracy |
| Hash | Code calculated from file bytes to check that they remain identical |

Coordinates start at 0: `x` increases rightwards and `y` downwards.
Measurement distances remain in native pixels.
A native pixel does not directly give an angle on the sky.

## 2. Prepare tools and outputs

Prepare Python and dependencies according to the [installation guide](../../INSTALL.en.md).
The [beginner pathway](DEMARRER-DE-ZERO.md) explains the environment and first commands.
This recipe uses the same scientific libraries, without a new catalogue or proprietary tool.

1. Open PowerShell at the root of the project copy.
2. Choose unused output names under `local/`.
3. Retain the folders from previous trials.

Recipe commands call `examples/measure_guided_profile.py`.
This script is not a new `gar` subcommand.
The public exercise uses invented images only; no telescope, personal archive or USB device is needed.

Before pixels, guards estimate eight `float64` planes per frame, with a 256 MiB ceiling.
They require 3 GiB of available disk space plus a 512 MiB output allowance.
Available memory must cover the estimate plus 1 GiB.
One MiB is 1 048 576 bytes; one GiB is 1 024 MiB.
These reserves are neither guaranteed peak memory nor a limit enforced by Windows.
If a resource is unavailable or unknown, retain the refusal; do not reduce the reserve to force acceptance.

## 3. Separate choices and measurements

The pathway includes preparation, sealed guided choices, then measurement.
Preparation retains proposed stars and views for choosing correspondences.
It calculates no profile centre.
Also read `preparation.json` before choosing points from its images.
If `all_generated_products_invalidated` is `true`, retain preparation as evidence; do not use it for an admitted measurement.

Three `F` stars train the reference-frame fit.
Two `C` stars then check it.
All five identifiers must be distinct and chosen before fitting.
A control result must neither select stars nor correct the model.
In each frame, `F1` must correspond to the same chosen star, as must `F2`, `F3`, `C1` and `C2`.
Five arbitrary points are insufficient.
If a chosen star is not found, stop this pathway for that set; do not silently replace it.
An incomplete plan is refused before another pixel reading.
This refusal does not mean that profile fitting was attempted and then failed.

For each epoch, the plan also retains the guided region.
An **epoch** here means one of the eight selected frames with its declared time.
The synthetic benchmark answers remain in a separate file.
The measurement recipe does not read them.

### 3.1. Create eight synthetic frames

1. Make the series with this command.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-demo local/profil-guide-demo
$LASTEXITCODE
```

**Expected result.** The code is `0`.
The folder contains eight invented FITS files, `prepare-plan.json`, `demo-guidance.json` and `truth.json`.
Images measure 512×512 pixels; their fictional times are spaced by 60 seconds.
`demo-guidance.json` contains approximate stellar positions and a guided region.
`truth.json` keeps answers separate; do not use them to correct choices.

### 3.2. Prepare catalogues and views

2. Run preparation with the created plan.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --prepare local/profil-guide-demo/prepare-plan.json --output local/profil-guide-preparation
$LASTEXITCODE
```

**Observed result.** The code is `0` and `preparation.json` says `complete`.
All eight images are read; each catalogue contains eight points in this exercise.
`all_inputs_unchanged` is `true` and `all_generated_products_invalidated` is `false`.
Views `frame-00.png` through `frame-07.png` and `points.csv` remain in the output.

`D0`, `D1` and other labels are catalogue indices.
They establish neither stellar identities nor automatic correspondences between frames.
The same index can designate different stars in two catalogues.

### 3.3. Seal synthetic choices

3. Create a new measurement plan with the helper reserved for the demonstration.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-measurement-plan local/profil-guide-preparation/preparation.json --guidance local/profil-guide-demo/demo-guidance.json --output local/profil-guide-plan.json
$LASTEXITCODE
```

**Observed result.** The code is `0` and `local/profil-guide-plan.json` exists.
Each epoch contains three training indices, two distinct control indices and a region of radius 160 pixels.
This synthetic helper requires exactly one point within 20 pixels of each approximate stellar position.
It refuses absent or ambiguous points, without using model residuals or answers from `truth.json`.
It refuses real observations; their guided choices require a separate plan.

### 3.4. Measure profiles and controls

4. Run measurement with the sealed plan.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --measure local/profil-guide-plan.json --output local/profil-guide-mesure
$LASTEXITCODE
```

**Observed result.** The code is `0` and `measurement.json` says `complete`.
All eight profiles and eight stellar checks are admitted by this synthetic protocol.
Inputs retain their integrity and no product is invalidated.
This validates neither a physical nucleus, real motion nor a natural positive control.

### 3.5. Read JSON before media

5. Display states and the trend with these reading commands.

```powershell
$bilan = Get-Content .\local\profil-guide-mesure\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, measurement_complete, all_inputs_unchanged, all_generated_products_invalidated, relative_profile_displacement_available, physical_nucleus_measured, motion_validated, natural_positive_validated
$bilan.summary.trend | Select-Object epochs, span_declared_seconds, slope_pixels_per_declared_second, conditional_ols_standard_error_pixels_per_declared_second
```

**Expected result.** Processing is complete, exploratory displacements are available and `motion_validated` remains `false`.
The trend uses eight epochs over 420 declared seconds.
Values below are rounded; JSON retains detailed numbers.

| Quantity in this invented demonstration | `x` | `y` |
|---|---:|---:|
| Last relative displacement, in native pixels | +3.973 | −2.027 |
| Slope, in pixels per declared second | +0.009418 | −0.004896 |
| Conditional formal slope error, same unit | 0.0001106 | 0.00005351 |

These formal errors do not include all shared errors, source shape or clock errors.
They must not become complete physical uncertainties.

![Rendering from the fully synthetic pathway: centres E0 to E7 move rightwards and upwards in the stellar reference frame](../images/profil-guide-exemple-deplacement.png)

**Read without the image.** Eight positions go from `(0, 0)` to about `(+3.973, −2.027)` native pixels.
`x` increases rightwards; negative `y` displacement goes upwards in the image.
The figure shows profile centres admitted in this exercise, without complete physical-uncertainty bars.
This PNG is calculated from the actual executed synthetic pathway, not a screenshot or astronomical observation.

Measurement views use `F1`, `F2`, `F3`, `C1` and `C2` for chosen roles.
`S` marks the seed and `P` the profile; the `P` marker can blend into the white core.
Read coordinates in JSON or `profiles.csv` instead of estimating them from that marker.
The circle shows the chosen region; it does not outline a measured comet.
The fixed contact sheet retains eight epochs; the optional GIF uses an artificial display speed.

This guide's public figures are original synthetic content under the [project licence](../../LICENSE-NOTICE.en.md).
Real-observation media and reports remain private.

## 4. Understand the seven profile calculations

The sensor uses a **Bayer** pattern: pixels have different colour filters.
The recipe averages 2×2 pixel blocks without making a colour image.
This average remains a mean ADU value; it is not calibrated photometric flux.

If a pixel is nonfinite or reaches 65000 ADU, the whole block is excluded.
A nonfinite value does not represent a usable measurement.
The program does not fill excluded pixels to manufacture a measurement.

Inside the 160-pixel guided region, smoothing helps find a seed.
This smoothing uses a width of 4 native pixels; it does not define the final centre.
Fitting uses valid values, with background estimated in the native 80–120 pixel annulus.

| Calculation | Native radius | Block origin `(y, x)` | Background |
|---|---:|---|---|
| Primary | 32 | `(0, 0)` | Sloping plane fitted in the annulus |
| Size comparison | 24 | `(0, 0)` | Same plane-background method |
| Size comparison | 48 | `(0, 0)` | Same plane-background method |
| Grid comparison | 32 | `(1, 0)` | Same plane-background method |
| Grid comparison | 32 | `(0, 1)` | Same plane-background method |
| Grid comparison | 32 | `(1, 1)` | Same plane-background method |
| Background comparison | 32 | `(0, 0)` | Constant annulus median |

The three other origins move the grouping grid by one native pixel.
In these pairs, the vertical `y` offset precedes the horizontal `x` offset.
They are not three new colour channels.
All seven calculations remain in the report, with their successes and refusals.
The program does not select only the case that looks best.

## 5. Read checks before a displacement

Three `F` correspondences estimate a rotation and translation.
The transformation places current coordinates in the reference frame.
It neither warps a FITS copy nor changes its pixels.

After fitting, two `C` stars show disagreement at reserved points.
Historical registration criteria remain intact.
New criteria belong only to this exploratory recipe.
The historical engine requires at least 20 training stars and 10 control stars.
This guided profile tries three training stars and two controls; it does not pass the historical check.

| Fixed check | Experimental-profile limit |
|---|---|
| Chosen stars | Three `F` and two `C`, with five distinct indices |
| Geometry of each triangle | Minimum height of 20 native pixels |
| Training-star RMS residual | At most 1.5 native pixels |
| Each control-star residual | At most 1.5 native pixels |
| Admissible epochs for a trend | At least four |

RMS means root mean square: square the differences, average them, then take the square root to obtain a distance.
A position outside the triangle requires extrapolation.
The report retains this flag; small stellar residuals do not remove that risk.

A possible trend is expressed in pixels per declared second.
It establishes neither angular speed, UTC qualification nor identity.

## 6. Understand profile refusals

| Fixed check | Required condition |
|---|---|
| Background | At least 500 valid samples |
| Profile | At least 100 valid samples |
| Coverage | At least 0.5 of the expected area |
| Numerical search | At most 3000 evaluations, `1e-8` tolerances |
| Fitted centre | Within 16 native pixels of the seed |
| Model widths | Between 1 and 32 native pixels; initially 8 |
| Model correlation | Between −0.95 and 0.95 |
| Amplitude divided by noise | At least 5 |
| Reduced quadratic residual | At most 5 |
| Condition number of the normalised Jacobian | At most `1e8`, with sufficient rank |
| Sensitivity comparisons | All complete, strictly less than 2 native pixels from the primary centre |

The **Jacobian** describes how the model changes when its parameters change.
A high condition number indicates parameters that are difficult to distinguish.
A **reduced quadratic residual** compares differences with estimated noise, accounting for the number of parameters.
An active bound means that fitting touches an allowed limit; this case is refused.

These checks assess the chosen model. They do not prove that this shape perfectly describes a real comet.

## 7. Keep scientific limits visible

A **formal error** describes calculated precision under the model assumptions.
**Covariance** describes how several parameters or measurements can vary together.
Size, grid and background comparisons describe other sensitivities.
These elements remain separate; they do not constitute complete physical uncertainty.

Displacements share a reference and can therefore share some errors.
Diffuse shape, Bayer pattern, stars, background and extrapolation can still introduce errors.
A profile centre does not automatically locate a physical nucleus.
A changing shape can produce apparent displacement of this centre.

The [separate synthetic benchmark](../../examples/validate_guided_profile.py) also retains refusals for changing asymmetric shape and light noise.
Its `edge` case combines a nearby border and star; it does not isolate the border's effect alone.
Success in the simple demonstration therefore promises no identical acceptance in these other situations.

The eight previously viewed frames form a guided development set.
They establish neither blind validation nor a validated natural positive control.
Times, sky positions and identities remain unqualified.
New real data, paths and results remain private.

## 8. Solve a problem by its symptom

| Code | Meaning and action |
|---|---|
| `0` | All eight treatments and integrity checks completed; still read profile and control refusals |
| `2`, with a `partial` report | A partial report retains a reading, resource, writing or integrity error; keep products and the reason |
| `2`, without a new report | Command syntax may be refused; read the `usage:` message and check options |
| `1` | Input refused or global error; retain the message and any partial products |

Code `1` alone does not prove that no pixels were read.
A global error can also occur during final writing.
The code alone therefore replaces neither the presence of a report nor its states.

| Field in `measurement.json` | What it helps you read |
|---|---|
| `all_inputs_unchanged` | Watched hashes are identical after processing |
| `all_generated_products_invalidated` | If `true`, retain all products as evidence, without admitted interpretation |
| `product_interpretation_warning` | Invalidation message if integrity fails; otherwise `null` |
| `measurement_complete` | Processing and integrity checks completed; this is not physical validation |
| `frames[].profile.status` | `accepted` or `refused` for the profile, when present |
| `frames[].registration.accepted` | State of this experimental profile's stellar criteria, when available |
| `summary.relative_profile_displacement_available` | Exploratory displacements available for at least two admissible epochs |
| `summary.trend` | Trend with at least four admissible epochs, or `null` when unavailable |
| `motion_validated` | Remains `false`; this batch provides no proof of physical motion |

Displacements also require an accepted reference profile and stellar controls.
If this anchor fails, a good isolated result in another image is insufficient.
Read the JSON before interpreting a CSV, PNG or GIF.
If final integrity fails, the JSON disables displacements and trend, even if media have already been written.
Retain all these files as evidence; do not present them as admitted results.
This rule also covers files retained with the `before-integrity-failure` label.
An invalidation value of `false` still proves neither physical motion nor a successful measurement.

| Symptom | Check and useful action |
|---|---|
| The destination exists | Retain the previous trial and choose a new name |
| A hash differs | Stop reading and check the copy's provenance |
| A resource is unknown or insufficient | Prepare space or memory; retain the refusal |
| Stars do not correspond | Review the guided plan; do not choose other stars from the final residual |
| A chosen star is missing despite an available catalogue | Stop this pathway; do not replace the missing identity with another available point |
| An epoch has fewer than five points | Retain preparation; the plan requires five distinct indices per epoch before any new pixel reading |
| A synthetic choice finds several nearby points | Retain the ambiguity refusal; review guided positions without inventing an index |
| A stellar control fails | Retain its residual; do not refit the model with that star |
| A profile or comparison is refused | Read its reason; do not replace the threshold to accept this image |
| A displacement is missing | Read profile and registration states before interpreting an absent number |
| A trend is missing | Check the number of admissible epochs and declared times |

An unavailable value is not zero.
A produced file and a measurement admitted by checks are different states.
Errors must remain visible in partial reports.
An empty or short catalogue remains in preparation with its refusal.
It permits neither invented indices nor silent removal of an epoch from the measurement plan.

## 9. Sources and reading rules

Technical references describe tools; numerical choices come from the project protocol.
The coordinator consulted these pages on 13 December 2026.
Their texts are not redistributed here.

The Photutils Developers. (n.d.). *Centroids (photutils.centroids)* (version 3.1.1). Retrieved 13 December 2026, from the [official centroid reference](https://photutils.readthedocs.io/en/3.1.1/reference/centroids_api.html).

The Photutils Developers. (n.d.). *Background estimation (photutils.background)* (version 3.1.1). Retrieved 13 December 2026, from the [official background guide](https://photutils.readthedocs.io/en/3.1.1/user_guide/background.html).

The SciPy community. (n.d.). *least_squares*. Retrieved 13 December 2026, from the [official least-squares reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html).

Plain language, short steps and described images follow project rules.
The target remains WCAG 2.2 AA with reading criterion 3.1.5 AAA.
The accompanied goal from age 10 remains separate; no beginner trial or global audit is claimed.

[Tutorial chapter 67](TUTORIEL.md#67-measure-a-synthetic-profile-and-check-its-stars) repeats the pathway and the code files to study.
