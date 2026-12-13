# Examine chosen references without measuring their centres

[Version française](../EXAMINER-REPERES-GUIDES.md).

**Goal.** Describe pixels around supplied positions before considering another stellar estimator.
The T1-S2C-1 diagnostic searches for no new stars and measures no centre.
It fits no profile, rotation, translation or motion.
**Complete means described, not found.** A reasoned absence can therefore belong to a completed diagnostic.
The [published plan](../../ROADMAP.en.md#t1-s2c-1--diagnose-reference-points-before-a-new-estimator) fixes supports and rules.

Imagine a grid with some squares missing near the edge.
We count available squares and describe their numbers without inventing missing ones.
A bright square can be saturated. A chosen position can also remain unknown.
A complete diagnostic keeps these situations visible; it does not turn an absence into a star.

The pathway aims at beginners aged 10 and up, with help preparing tools.
This goal establishes no child trial, verified school level or accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.

**Checked exercise.** Both commands finished with code `0` from clean export `32a3edf`, on 13 December 2026.
Prepared dependencies were reused; no fresh Windows installation was verified.

## 1. Understand the terms

| Term | Meaning in this exercise |
|---|---|
| Frame | Individual image taken during an exposure |
| Native pixel | Original image square, before enlargement for viewing |
| Supplied position | Approximate plan choice, not a measured centre |
| Label | Tracking name such as `F1`; it confirms no stellar identity |
| Stamp | Small square of pixels around a choice |
| Disc | Area inside a given distance from the choice |
| Annulus | Band between two circles, used here to describe background |
| ADU | Decoded FITS number; not calibrated brightness |
| Median | Middle value after ordering the numbers |
| Raw MAD | Median of absolute distances of values from their median |
| Parity | Whether a row or column index is even or odd |
| Retained catalogue | S2B preparation point list, with no new detection in this diagnostic |
| Hash | Code calculated from file bytes to check that they remain identical |

Coordinates start at 0: `x` increases rightwards and `y` downwards.
Distances and supports remain in native pixels, even when stamps are enlarged on screen.
An unavailable value is not zero.

## 2. Prepare tools and the plan

Prepare Python and dependencies according to the [installation guide](../../INSTALL.en.md).
The [beginner pathway](DEMARRER-DE-ZERO.md) explains first commands.
Choose outputs that do not exist under `local/`; retain previous trials.
The recipe calls `examples/diagnose_guided_stars.py`, without a new `gar` subcommand.

The demonstration reuses the S2B synthetic workshop and prepares a catalogue with the historical detector.
Diagnostic mode then retains that catalogue without new detection.
The answer file `inputs/truth.json` remains in the workshop.
The diagnostic neither reads it nor uses it to choose coordinates.

The plan describes eight epochs and the same five to ten labels in each.
It includes `F1`, `F2`, `F3`, `C1` and `C2`.
These letters come from earlier choices; they serve no fitting role in this recipe.
Each label has a supplied position or a reason for absence.
Choices are fixed before reading; no result replaces them after calculation.

Before pixels, guards estimate eight `float64` planes per frame, with a 256 MiB ceiling.
They require 3 GiB of available disk space plus a 512 MiB output allowance.
Available memory must cover the estimate plus 1 GiB.
One MiB is 1 048 576 bytes; one GiB is 1 024 MiB.
These reserves are neither guaranteed peak memory nor a limit enforced by Windows.
If a resource is unavailable or unknown, retain the refusal; do not lower the guard.

## 3. Repeat the synthetic exercise

Open PowerShell in the project folder, which contains `examples/` and `.venv/`.
Each command below occupies one line, even if the screen wraps it.
`$LASTEXITCODE` displays the exit code of the preceding Python command.

1. Create the synthetic workshop in a new folder.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-guides-demo
$LASTEXITCODE
```

**Check.** The folder contains `inputs/`, `preparation/` and `plan.json`.
The eight frames are invented; no observational FITS is needed.
The plan has seven labels: `F1`, `F2`, `F3`, `C1`, `C2`, `R1` and `R2`.
`R1` designates an edge region; `R2` designates an invented saturated condensation.
These two regions are not stellar identities.
At epoch `3`, choice `C1` is deliberately unprovided; this is not a measured absence.

2. Describe plan choices without changing their positions.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-guides-demo/plan.json --output local/reperes-guides-diagnostic
$LASTEXITCODE
```

**Check.** Output contains `diagnostic.json`, `spots.csv`, eight views `frame-00.png` through `frame-07.png` and `contact-sheet.png`.
The CSV has one row per epoch and label, including the unprovided choice.
**CSV** here means a text table whose columns are separated by commas.
JSON retains processing details and states under explicit names.
**JSON** here means a text file that associates each value with a name, sometimes within a list.

3. Display report states.

```powershell
$bilan = Get-Content .\local\reperes-guides-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

The three integrity checks separate data, executed sources and all inputs.
Read the report before images; a created file does not prove its validity.
Earlier library versions remain provenance; current versions are recorded separately.
This does not guarantee an exact reproduction in an identical environment.

**Observed report in this specific exercise:**

| Report field | Observed value | Meaning |
|---|---|---|
| `status`, `diagnostic_complete` | `complete`, `true` | The descriptive diagnostic completed |
| `spot_count` | `56` | Eight epochs multiplied by seven labels |
| `described_spot_count` | `55` | Choices with described positions, without proof of stellar presence |
| `absent_spot_count` | `1` | Choice `C1` deliberately unprovided at epoch `3` |
| `unavailable_spot_count` | `0` | No choice left unavailable by a processing error |
| `data_inputs_unchanged`, `all_sources_unchanged`, `all_inputs_unchanged` | `true` | Checked data and sources unchanged |
| `all_generated_products_invalidated` | `false` | No product invalidated by an integrity failure |
| `measured_centroid_available`, `profile_fit_run`, `stellar_registration_run`, `motion_validated` | `false` | No centre, fit, registration or validated motion |

![Sheet for synthetic epoch 3: C1 unprovided, R1 truncated by the edge, R2 a saturated condensation; no fitted centre](../images/reperes-guides-exemple-epoque-3.png)

**Read without the image.** The sheet retains seven named slots, including a `C1` slot without pixels because its choice is absent.
For `R1`, 930 squares are present and 1471 remain outside the image, out of 2401 expected squares.
For `R2`, the central disc has 123 pixels reaching at least 65000 ADU.
Statistics establish this saturation; a white area in the rendering does not establish it alone.
The figure copies an executed synthetic rendering without modification; it is not a screenshot.
Epoch `3` is the fourth frame because indices start at `0`.

Each stamp separately sets its display between quantiles `0.01` and `0.99` of finite values.
A quantile identifies a place in the ordered list of values.
The rendering enlarges squares by nearest neighbour: one square becomes a larger square of the same colour.
Magenta indicates an outside-image square; orange indicates a present nonfinite value.
These cues supplement report counts; they do not replace them.
The same shade in two stamps therefore does not guarantee the same ADU value.

## 4. Understand the described areas

| Support | Fixed rule |
|---|---|
| Stamp | 49×49 pixels around the nearest integer to the choice |
| Rounding each coordinate | `floor(value + 0.5)`; a half-integer goes to the greater integer |
| Central disc | Radius 8 around the supplied position |
| Background annulus | Radii 16 through 24 inclusive around the supplied position |
| Flagged saturation | Value reaching 65000 ADU |
| Native parities | `(y % 2, x % 2)`: `(0, 0)`, `(0, 1)`, `(1, 0)`, `(1, 1)` |

`floor` means the integer below or equal to the supplied number.
Rounding places the stamp; it does not become a measured centre.
Circles remain centred on supplied coordinates, which can be fractional.

The sensor has a **Bayer** pattern, with different colour filters before its pixels.
The diagnostic separates four parities without making a colour image.
A parity alone confirms no colour or brightness calibration.

## 5. Separate expected and present squares

The report retains theoretical supports and pixels actually present in the image.
A stamp near an edge can therefore contain fewer squares than the expected square.
The program does not fill outside-image squares with zeros.

It separately counts present pixels, finite values and values flagged as saturated.
A nonfinite value provides no usable number.
If no usable sample remains, the statistic is `null`; also read its reason and sample counts.
`no_finite_pixels` means no finite value; `no_finite_unsaturated_pixels` means no finite unsaturated value.
If a position is absent, its label retains an explanatory row; no position is invented.

An absence, edge or saturation can belong to a complete diagnostic.
This means that the situation was described, not that the reference is usable for measurement.
Finding five usable stars is unnecessary to complete this descriptive diagnostic.
The [S2B guided-profile](MESURER-PROFIL-GUIDE.md) gate remains separate and unchanged.

## 6. Read background and contrast

Central minimum, median and maximum use finite values, including those flagged as saturated.
Background and its MAD use only finite, unsaturated annulus values.
Sample counts show how many squares support these statistics.
An available background can still contain a gradient or another source.
A median near background can also coexist with a few very bright pixels.

MAD is raw: no `1.4826` factor is applied.
It describes a spread of background values here.
Contrast is central median minus background median.
This number is neither SNR, calibrated flux nor proof that a star was found.

**SNR** means signal-to-noise ratio, which requires an appropriate noise model.
The diagnostic does not automatically convert this contrast into SNR.
Numbers describe chosen areas, not an optimised location around a star.
Four parities have their own counts and statistics.
They help examine values without selecting a new centre.

## 7. Read distances without inventing a correspondence

The diagnostic uses only the already retained S2B catalogue.
It gives distances to points and neighbours in that list.
A short distance confirms neither identity, stellar presence nor a correct correspondence.
A catalogue index is not a stable object name between two frames.

New visual choices remain leads.
The program does not choose them using translation, a model, fitting or a new stellar search.
It does not replace an earlier missing reference with another point after calculation.

## 8. Solve a problem by its symptom

| Situation | Meaning and useful action |
|---|---|
| Position absent | Read its retained reason; do not create a coordinate to fill the row |
| Support truncated by the edge | Compare expected and present squares; do not treat missing ones as zeros |
| Saturated pixels | Retain counts and statistics; this diagnostic recovers no centre |
| Background unavailable | Read sample counts and reason; do not replace absence with zero |
| Short catalogue distance | Review choices; distance does not prove identity |
| Destination exists | Retain the previous trial and choose a new name |
| Insufficient or unknown resource | Prepare space or memory; retain the refusal |
| Changed hash | Retain all products as evidence, without admitted interpretation |

Code `0` means a completed descriptive diagnostic, even with some absent, saturated or edge positions.
Code `2` with a partial report means a reading, resource, writing or integrity error.
Code `2` without a new report can also mean a syntax error; read `usage:`.
Code `1` means refused input or a global error; retain any partial products.
The code alone proves neither the presence of a report nor absence of pixel reading.

If final integrity fails, all CSV and media remain invalidated evidence.
Do not present them as admitted results, even if written before the final check.
An invalidation flag of `false` still validates no centre, profile or motion.

## 9. Retain limits and find sources

No centre, profile fit, registration or motion is measured here.
UTC times, sky positions and identities remain unqualified.
The diagnostic establishes no natural positive control or object recovery result.
Plan a separate next experiment before any new stellar estimator.

GNU Astrophotography Recycle. (2026). *T1-S2C-1 — diagnose reference points before a new estimator* [Work plan]. [Roadmap](../../ROADMAP.en.md#t1-s2c-1--diagnose-reference-points-before-a-new-estimator).

GNU Astrophotography Recycle. (2026). *diagnose_guided_stars.py* [Python source code]. [Diagnostic recipe](../../examples/diagnose_guided_stars.py).

Plain language, defined terms and described images follow project rules.
The target remains WCAG 2.2 AA with reading criterion 3.1.5 AAA.
The accompanied goal from age 10 is separate; no beginner trial, global audit or formal ISO review is claimed.
