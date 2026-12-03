# Assess a reference before measuring motion

[Version française](../EXAMINER-REFERENCE-GUIDEE.md).

**Purpose.** Examine one frame: inspect its values, flag overly bright pixels and prepare reference stars.
This experimental T1-S2A recipe measures no condensation centre, displacement, speed or identity.
Plan `b8274e3` and its calculation bound `0a2d98c` precede code `4ac1f1e`.

Imagine squared paper. Each square contains a number.
If several squares reach an excessively high value, they can hide the precise shape of a bright area.
Before measuring, we keep this problem visible and seek references around that area.

The pathway aims at beginners aged 10 and up, with help preparing tools.
This aim establishes no child trial, verified school level or accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.

## 1. Understand the terms

| Term | Meaning in this exercise |
|---|---|
| Frame | Individual image obtained during an exposure |
| Native pixel | Original image square, before resizing for display |
| ADU | Decoded image number after the conversions declared in the FITS; not calibrated brightness |
| Condensation | Brighter area in a diffuse shape; not a resolved solid nucleus |
| Aperture | Disc of pixels around a position supplied in the plan |
| Annulus | Circular band between two radii, used here to describe local background |
| Median | Middle value after ordering the numbers |
| Flagged saturation | At least one value reaches the fixed 65000 ADU threshold |
| Hash | Code calculated from file bytes to check integrity |

Coordinates start at 0: `x` increases rightward and `y` downward.
The region centre comes from the supplied plan; the program does not measure it.
A resized image helps inspection. Statistics use native pixels.

## 2. Prepare the synthetic exercise

Prepare the tools through the [getting-started pathway](DEMARRER-DE-ZERO.md).
Open PowerShell at the root of this project checkout.
Choose an unused output name under `local/`; preserve earlier trials.

1. Create the wholly invented image.
2. Check that the displayed code is `0`.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --make-demo local/reference-guidee
$LASTEXITCODE
```

**Expected result.** The folder contains `reference.fit` and `plan.json`.
The 512×512-pixel image contains a stationary condensation and eight invented stars.
The seed is `2026120302`; no moving object is added.
The plan fixes centre `(256, 256)` and exclusion radius 72 pixels before assessment.

The exercise’s original file stays unchanged during reading.
No telescope, USB device or online catalogue is needed.

## 3. Assess the frame

1. Run the assessment with the created plan.
2. Check the code and keep the produced files.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --plan local/reference-guidee/plan.json --output local/reference-guidee-diagnostic
$LASTEXITCODE
```

**Expected result.** The code is `0` for this exercise.
It means assessment finished, without guaranteeing future measurement.
The five products are `reference.json`, `stars.csv`, `apertures.csv`, `reference.png` and `apertures.png`.

The program checks the plan, paths, hashes and header before decoding.
It decodes one frame read-only, then checks inputs again.
Private data also requires S1 evidence identified by its hash.
The public example uses only its synthetic plan.

## 4. Read apertures and background

![Wholly synthetic exercise: six apertures around the stationary condensation, with an outer annulus to describe background](../images/exemple-ouvertures-guidees.png)

**Read without the image.** The six discs have radii of 8, 16, 24, 32, 48 and 64 native pixels.
The annulus extends from 80 to 120 pixels, including both bounds.
Lines show the planned areas; they do not delimit a measured comet.
This image is calculated from the synthetic FITS, without a screenshot or real observation.

For each area, the report retains counts of finite, non-finite and flagged saturated pixels.
It also gives minimum, maximum, mean, median and standard deviation of finite values.
An edge-truncated, non-finite or saturated area receives an explicit refusal.
Its statistics and reason remain present.

Background is the annulus median, without removing values or adapting after results.
An annulus accepted by these rules can still contain a tail, gradient or another source.
The program calculates neither condensation flux, apparent centre nor position uncertainty.

## 5. Understand proposed references

![Wholly synthetic exercise: stars identified by letters and indices, an exclusion circle and a triangle for three future fit points](../images/exemple-reference-guidee.png)

**Read without the image.** The circle marks the exclusion region fixed in the plan.
`F` identifies three future fit points; `C` identifies two future controls.
`P` denotes other catalogue points; their states remain in `stars.csv`.
Letters supplement colours. This drawing is neither a fitted model nor a motion result.

The historical detector stays unchanged.
Points inside the region are removed from selection.
Each reference’s radius-8 neighbourhood must remain finite and unsaturated.
Overlap between that neighbourhood and the region is flagged separately.

With at least five eligible references, the program selects the maximum-area triangle.
It then reserves the most distant pair among the other points.
Ties follow indices. No motion answer selects the stars.
A minimum height of 20 pixels prepares geometry; above 80 references, selection is refused without truncating the catalogue.

The centre and circle positions relative to the triangle have two separate indicators.
A region outside the triangle requires extrapolation in a future measurement.
`prepared_for_guided_stellar_fit` means neither a fitted model, successful independent controls nor passed historical strict criteria.

## 6. Understand codes and errors

| Situation | Meaning and action |
|---|---|
| Code `0` | Assessment finished; also read aperture and geometry refusals |
| Code `2` | Partial report written; preserve its reason and available products |
| Code `1` | Refused input or global error; preserve the message and any partial products |
| Output already exists | Choose a new name; do not erase an earlier trial to hide the error |
| Different hash | Stop this reading and check the copy’s provenance |
| Unknown or insufficient resource | Prepare space or memory, then choose a new trial |
| Saturated aperture | Preserve the refusal; assign it no validated flux centroid |
| Insufficient references or refused geometry | Keep points and reason; no model is invented |

Before pixels, the recipe estimates eight float64 planes per frame, with a 256 Mio ceiling.
It reserves 3 Gio of disk plus a 512 Mio provision, and estimated memory plus 1 Gio.
One Mio is 1 048 576 bytes; one Gio is 1 024 Mio.
These reserves are neither a measured process peak nor a limit imposed by Windows.

## 7. Repeat the check

Read indicators without changing files:

```powershell
$bilan = Get-Content .\local\reference-guidee-diagnostic\reference.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, all_inputs_unchanged, condensation_centroid_measured, motion_measured, stellar_model_fitted, independent_controls_validated
```

**Expected result.** In this exercise, `status` is `complete` and the first two displayed booleans are `True`.
The four measurement/control indicators are `False`.
The eight stars, three `F` roles and two `C` roles describe only this synthetic image.
They are not measured performance on a real archive.

From clean copy `4ac1f1e`, both S1 and S2A suites pass together: 129 tests, including 71 new cases.
Creation and assessment return `0`; repeating the same destination returns `1` without changing products.
Prepared dependencies are reused; no fresh Windows installation or child comprehension is qualified.

## 8. Preserve scientific scope

Engines, thresholds and earlier results remain preserved.
New real reports and media stay private.
This stage performs no automatic search, identification, UTC qualification or natural-positive validation.
The next contract must define guided measurement, controls and errors before examining a new reserve.

**Short check.** Does a complete assessment with prepared stars confirm motion? Answer: no.
Measurement, independent reference checks and method limitations still require examination.
