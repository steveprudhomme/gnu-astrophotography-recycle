# Understand which samples influence an orbital calculation

[Version française](../ECHANTILLONS-ORBITAUX.md).

**Goal.** See why a point excluded from ranking may still influence another calculation.
We will use only invented numbers, without photos or real orbits.
No FITS file, TLE, catalogue, SGP4 propagator or external drive is opened.

**Prepare.** Install the project and its `.venv` environment using [the installation guide](../../INSTALL.en.md).
Open PowerShell in the folder containing `pyproject.toml`.
The learning path targets beginners from age 10, with help to install the tools.
This aim is not a certification or a test with children.

## 1. Understand words and coordinates

A **sample** is a value taken at a chosen time.
Here, each has a time, position, altitude and declared code.
A **segment** is a piece of line between two endpoints.
The invented segment runs from `(0, 0)` to `(1, 0)`, in local-coordinate degrees.
These degrees describe a mathematical drawing, not a calibrated sky map.

The `along` fraction is zero at the first endpoint and one at the second.
A negative fraction is before the segment; a fraction above one is after it.
The cross-track offset measures sideways distance from the line.
The diagnostic expresses it in arcseconds: one degree contains 3600 arcseconds.
An arcsecond is an angular unit, distinct from one second of time.

**Altitude** here is an angle above the horizon, not a height in metres.
Declared code `0` acts as “no error”; `1` acts as “error”.
These codes are invented. They do not come from SGP4 or reproduce its physics.
A **finite** value is neither infinite nor `NaN`, meaning “not a number”.

## 2. Separate the roles of points

**Ranking** compares offsets and direction to order hypotheses.
**Interpolation** estimates a value between two samples.
A **derivative** estimates position change per second using neighbours.
A **mask** is a list of yes/no choices for a specific use.

| Separate check | Report key | Meaning in this fictional set |
|---|---|---|
| Declared code | `error_ok` | The code is zero. |
| Finite values | `finite` | Both coordinates are finite. |
| Declared horizon | `visible` | Declared altitude is strictly positive. |
| Segment membership | `on_segment` | The fraction lies between zero and one, including endpoints. |
| Ranking selection | `valid` | All previous checks pass. |

The historical name `valid` means this selection; it is not proof of general physical validity.
A point outside the segment can help bracket entry or exit.
Do not call every excluded point an “invalid point”.
The preserved calculation uses the entire series for the derivative and interpolation.
This diagnostic shows contributions without choosing a replacement method.

![Bilingual fictional diagram: points 0 and 8 bracket crossings, while neighbours 3 and 5 give direction at point 4](../images/schema-echantillons-orbitaux.svg)

**Description without the image.** Nine points are ordered by time, from −4 to +4 seconds.
Points 1 to 7 are inside the segment. Points 0 and 8 are outside.
Entry is bracketed by 0 and 1; exit by 7 and 8.
For direction at point 4, neighbours 3 and 5 contribute.
Roles overlap but are not identical. The drawing is fictional.

In this exercise, `np.gradient` uses neighbours on both sides inside the series.
At a boundary, it uses a one-sided difference (NumPy Developers, s. d.-a).
With `np.interp`, sorted sample coordinates must be strictly increasing without `NaN`; duplicates therefore cause a problem (NumPy Developers, s. d.-b).
The diagnostic checks these conditions separately from the value returned by the preserved calculation.

## 3. Find the eleven cases fixed before calculation

The `base` case contains nine times `[-4,-3,-2,-1,0,1,2,3,4]` seconds.
The x values are `[-.25,.05,.2,.35,.5,.65,.8,.95,1.25]` degrees.
The y values are `[-.004,-.003,-.002,-.001,0,.001,.002,.003,.004]` degrees.
All codes are zero and all altitudes are 10 degrees.
The assumed exposure lasts 10 seconds. No image is integrated during that period.
An **index** numbers points from zero: point 0 is the first.

| Exact case | Only change from `base` |
|---|---|
| `base` | None. |
| `error0_before` | Point 0 code is 1. |
| `error0_after` | Point 0 code is 1; point 0 x is −1. |
| `error3_before` | Point 3 code is 1. |
| `error3_after` | Point 3 code is 1; point 3 y is −0.1. |
| `error2_before` | Point 2 code is 1. |
| `error2_after` | Point 2 code is 1; its position is `(0.21, -0.2)`. |
| `altitude0_negative` | Point 0 altitude is −5 degrees. |
| `y3_nan` | Point 3 y is replaced by `NaN`. |
| `x2_nan` | Point 2 x is replaced by `NaN`. |
| `x2_duplicate_x3` | Point 2 x equals point 3 x: 0.35 degree. |

The `before`/`after` pairs mean before and after a fixed perturbation.
They describe neither successive observations nor a correction chosen after seeing results.
A case may change nothing; that outcome must also be kept.

## 4. Run the fictional diagnostic

A PowerShell **variable** stores a value, such as a folder path.
Use all three blocks in the same window.
The program creates its output folder. Do not create it yourself.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$output = Join-Path $projectRoot 'local\atelier-echantillons-orbitaux-01'
if (Test-Path -LiteralPath $output) {
    throw 'Choose a new output folder; keep earlier results.'
}
```

**Expected result.** Variables are ready and no earlier result is overwritten.
If the folder exists, choose `atelier-echantillons-orbitaux-02`, then repeat this block.

```powershell
& $python .\examples\diagnose_orbit_samples.py --output $output
$LASTEXITCODE
```

**Expected result.** The program creates `diagnostic.json` and `samples.csv` in the new local folder.
Exit code `0` means the fictional diagnostic finished.
Code `2` signals an input or output error; read the message before drawing conclusions.
Code `0` validates no identity, orbit, time or real accuracy.

**JSON** is structured text keeping all eleven cases and their details.
**CSV** is a table: each row describes one sample from one case.
These files are new. The historical recipe and its results remain unchanged.

```powershell
$report = Get-Content -LiteralPath (Join-Path $output 'diagnostic.json') -Raw | ConvertFrom-Json
$report.cases | ForEach-Object {
    [pscustomobject]@{
        case = $_.case_id
        selected_index = $_.ranking.j
        selected_count = $_.ranking.valid_count
        angle_degrees = $_.ranking.orientation_difference_degrees
        interpolation_order_ok = $_.interpolation.preconditions.strictly_increasing_after_sort
    }
} | Format-Table -AutoSize
$base = $report.cases | Where-Object case_id -eq 'base'
$base.derivative.contributors | Format-Table -AutoSize
$base.interpolation.crossings | ConvertTo-Json -Depth 8
```

**Read the table.** `selected_index` shows the point chosen for comparing direction.
`selected_count` counts points admitted to ranking.
`angle_degrees` gives the orientation difference in degrees.
`interpolation_order_ok` checks strict ordering of the sorted fractions.
Column names come from this PowerShell display; they are not new keys in historical reports.

## 5. Read contributions without inventing a correction

A **contributor** is a point used in an estimate.
Its **weight** gives its numerical contribution, which can be negative for a derivative.
Derivative weights use inverse seconds; interpolation weights are dimensionless.

`derivative` gives neighbours used for direction at the chosen point.
`interpolation.crossings` gives estimates at fractions zero and one.
Each contribution retains separate checks: code, finiteness, horizon and segment membership.
A contributor outside the segment is not automatically a calculation error.

`historical_result` keeps the isolated function’s result without substituting a “corrected” result.
Timestamp intervals are conditional: the entire passage must fit within the assumed exposure.
They are neither confidence intervals nor an automatic clock correction.

A JSON `null` means “no finite number retained”, not zero.
`nonfinite_paths` identifies where a nonfinite value was replaced to write safe JSON.
If fractions contain `NaN` or duplicates, interpolation contributions may remain unknown.
A finite numerical output does not prove that preconditions were met.

**Small check.** Why do points 0 and 8, outside the segment, appear near the crossings?
Answer: each brackets an endpoint with a point inside the segment.
This proves neither their physical quality nor the quality of a real passage.

### Expected results on invented numbers

In `base`, seven points enter ranking and the selected index is `4`.
The derivative is `[0.15, 0.001]` degree per second; the angle is about `0.381966` degree.
Entry is `−19/6` seconds and exit `+19/6` seconds, about `−3.166667` and `+3.166667`.
Entry contributors are indices `0` and `1`, with weights `1/6` and `5/6`.
For exit, indices `7` and `8` have weights `5/6` and `1/6`.
The derivative at point `4` uses `3` and `5`, with weights `−0.5` and `+0.5` per second.

| Fixed comparison | Result observed by the fictional diagnostic |
|---|---|
| `error0_before` → `error0_after` | Entry becomes `−64/21` seconds, about `−3.047619`; exit and direction are unchanged. |
| `error3_before` → `error3_after` | Angle becomes about `18.606664` degrees; derivative `[0.15, 0.0505]`; interval unchanged. |
| `error2_before` → `error2_after` | No interval or direction change. |
| `base` → `altitude0_negative` | Values unchanged; contributor `0` now has `visible: false`. |
| `base` → `y3_nan` | Nonfinite direction is written as `null`; observed historical crossings remain unchanged and finite. |
| `base` → `x2_nan` | Direction unchanged; observed historical crossings remain unchanged and finite. |
| `base` → `x2_duplicate_x3` | Observed outputs unchanged; strict ordering and absence of duplicates do not pass. |

In both `NaN` cases, `along_finite` and `strictly_increasing_after_sort` are `false`.
Even `y3_nan` makes the `along` fraction nonfinite in these array operations.
For `NaN` and duplicate cases, the diagnostic claims no reliable interpolation weights.
Preserved finite outputs remain numerical observations, without validation of their preconditions.

## 6. Understand errors and scope

| Problem | Useful action |
|---|---|
| Python or a module is missing. | Return to installation and check `.venv`. |
| The output folder exists. | Choose a new name; keep earlier evidence. |
| Exit code is `2`. | Read the message; do not present partial output as complete. |
| A value is absent or `null`. | Read `nonfinite_paths`, preconditions and contributions before concluding. |

This exercise isolates operations on invented arrays.
It propagates no orbit and measures no position in a photo.
It does not determine any effect on the three historical matches.
It chooses no new mask, different interpolation or alternative direction calculation.
Any impact on real data remains unknown without a later authorized mission.

Read [the historical recipe, in French](../REPRODUIRE-SATELLITES.md), [the annotated copies](code-bilingue/README.md)
and [the main tutorial, in French](../TUTORIEL.md).

## References — UQAM-APA

NumPy Developers. (s. d.-a). *numpy.gradient*. In *NumPy v2.4 Manual*. Retrieved December 2, 2026, from [the official gradient documentation](https://numpy.org/doc/2.4/reference/generated/numpy.gradient.html).

NumPy Developers. (s. d.-b). *numpy.interp*. In *NumPy v2.4 Manual*. Retrieved December 2, 2026, from [the official interpolation documentation](https://numpy.org/doc/2.4/reference/generated/numpy.interp.html).
