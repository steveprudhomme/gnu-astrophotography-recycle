# See why the detector does not propose a point

[Version française](../TRACE-MOBILES-LENTS.md).

This guide examines six absences: the first three photos of each of the two irregular synthetic backgrounds.
Subsequent photos and their controls serve as comparisons. Old results remain preserved.
The [plan published before coding](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/61fc2b8181cfae8f851471cce55004f1cc995ead) describes batch 25.

The fixed case is `r10-a12-p1`: nominal speed 10 arcseconds per hour, amplitude 12 times initial noise, first path.
The thirteen series reports are checked on input. Replay covers this case and its control in each background.

## Understand through terrain

Imagine a small bump near a large hill. The small bump can exceed a level drawn on the diagram.
Yet it is not necessarily higher than the whole neighbourhood the program compares.

The detector searches for **local maxima**: positions higher than their neighbours under its rules.
It also compares the value with the **threshold**, a minimum level.
A point must pass several steps. Exceeding the threshold is insufficient to become a measured position.

| Word | Its meaning in this exercise |
|---|---|
| Filtered map | Calculated image emphasizing certain point shapes |
| Raw maximum | Position proposed before shape filters |
| Fitted centre | More precise position calculated around a proposed maximum |
| Shape | Numerical measures of point sharpness and symmetry |
| Control | Same photo without the artificial addition |
| Replay | Running the detector again with the same pixels and rules |
| Hash | Code calculated from a file's content |

A working cell here groups 2 × 2 pixels of the original image.
Radii of 1.5 and 3 native pixels describe neighbourhoods around known added positions after replay.
They do not change detector parameters.

## Prepare files

Install tools with the [beginner guide](DEMARRER-DE-ZERO.md), including drawing tools.
Then complete the [miss diagnosis and irregular bench](DIAGNOSTIC-MOBILES-LENTS.md).
Scores `local/exercice-asym-score-1/score.json` and `local/exercice-asym-score-2/score.json` must exist.
Their two code 2 returns are expected: recovery criteria remain unmet, but scores are complete.

Keep all linked files: copies, manifests, derivatives, candidates and answers.
An isolated `score.json` is insufficient. Open PowerShell in the project folder.
Use unused output names. No USB connection is needed.

## 1. Trace the first background

```powershell
.\.venv\Scripts\python.exe examples/trace_slow_detector.py local/exercice-asym-score-1/score.json local/exercice-trace-lents-1
```

The program first checks thirteen candidate reports and preserved derivatives.
It then replays eight photos with additions and their eight controls, without providing expected positions to the detector.
Obtained positions must be identical to recorded positions within one billionth of a pixel.
A discrepancy rejects the assessment.

The sixteen raw traces are finished and their hashes preserved before answers are opened.
The program can then relate decisions to the added point's known positions.
It preserves eight additional pieces of evidence for these comparisons and a table `evidence.csv`.

**Check:** `trace.json` indicates `status: complete`, `replay_count: 16` and `all_saved_points_equal: true`.
The folder `frames/` contains sixteen raw traces and eight pieces of post-replay evidence.
Code 0 means diagnosis finished. It does not turn absence into recovery.

The case was already chosen from old results.
Reading order protects replay calculation; this is not a new performance test on unknown objects.

## 2. Draw preserved traces

```powershell
.\.venv\Scripts\python.exe examples/plot_slow_detector.py local/exercice-trace-lents-1/trace.json local/exercice-trace-lents-figures-1
```

The program checks traces, their hashes and the linked score.
It draws three images: `timeline.png`, `response.png` and `comparison.png`.
It replays neither detector, pixel filtering nor trajectory association.
Required small views were preserved during tracing.

**Check:** `figures.json` gives hashes of the three PNGs.
The comparison of photos 1 and 4 is fixed in the plan. We do not choose better photos after results.

## 3. Repeat with the second background

```powershell
.\.venv\Scripts\python.exe examples/trace_slow_detector.py local/exercice-asym-score-2/score.json local/exercice-trace-lents-2
.\.venv\Scripts\python.exe examples/plot_slow_detector.py local/exercice-trace-lents-2/trace.json local/exercice-trace-lents-figures-2
```

The same rules apply. Keep both folders, even if counts differ.
All four commands expect code 0 here: traces are complete even though absences remain.

## Read decisions

![Table calculated on the first synthetic background: no nearby maximum in the first three photos with additions, then five retained points](../images/exemple-trace-lents-etapes.png)

**Read without an image.** The table has four rows: control and addition, each at radii of 1.5 and 3 pixels.
For the addition, photos 1 to 3 indicate “pas de maximum” (no maximum); photos 4 to 8 indicate “retenu” (retained).
Controls have no nearby maximum at compared positions.
Both radii give the same reading here.

On both backgrounds, the six initial absences have no nearby raw maximum.
The first empty gate is the local maximum gate. No nearby shape or margin rejection is observed at these locations.
The next ten photos have a retained centre in the neighbourhood.
The sixteen controls propose no nearby maximum in the main circle.

The report also preserves other gates and simultaneous obstacles.
A first empty gate alone does not describe the entire physical cause.

## Compare response with threshold

![Responses calculated in eight photos: the added point exceeds threshold, but neighbouring samples are higher in the first photos](../images/exemple-trace-lents-reponses.png)

**Read without an image.** The horizontal threshold line equals 1.
Circles represent the best response near the added point. They stay above this line.
Control squares stay below. In the first three photos, triangles show even higher neighbouring values.
An absent neighbouring value is not replaced with zero.

Across the six initial images, the main circle's best response is about **1.72 to 2.03 times the effective threshold**.
A higher neighbouring sample is present in each of the six traces.
A signal exceeding threshold is therefore insufficient here to obtain a proposed local maximum.

The “neighbour” is a value in the calculated map. This word does not automatically mean another star or an identified object.
These values are neither astronomical magnitudes nor calibrated flux measurements.

## Compare photos 1 and 4

![Calculated views of the first synthetic background: control and addition, intensity and filtered map, for photos 1 and 4](../images/exemple-trace-lents-photos.png)

**Read without an image.** The first row shows photo 1; the second, photo 4.
Each row compares the control, addition, control's filtered map and addition's filtered map.
The circle marks the known position after replay. A cross indicates a retained centre.
The added point is visible in the first photo without a nearby retained centre. In the fourth, a cross appears on the addition.
Crosses are limited to centres within six reduced cells of the circle. The thumbnail does not mark all background detections.

From each background's fourth photo, tracing proposes a nearby maximum and retains its centre.
The detector rule has not changed. Compared pixels and their neighbourhood changed between photos.
The report preserves thresholds, noise and positions between cells to help interpret this difference.
These positions between cells do not by themselves prove a unique cause of misses.

Views use contrast shared with the control for intensity.
The filtered map displays a ratio to threshold, limited from 0 to 3 for drawing.
Higher values remain present in traces and the numerical graph.

## Files, errors and limits

`trace.json` contains the assessment. `frames/` preserves raw traces and evidence after matching positions.
`evidence.csv` summarizes decisions, noise, threshold and response ratios.
Shape metrics are available in raw traces when a maximum exists.
A nonexistent measurement remains unknown; it does not become a zero value.

- Existing output: choose another name and keep the old folder.
- Missing or modified linked file: examine the input; do not invent a hash to continue.
- Different replay positions: preserve rejection. Do not correct old positions.
- Incompatible Photutils version: use the planned environment; tracing tools require version 3.1.1 and its pinned sources.
- Interrupted execution: preserve incomplete status. The drawing program rejects an incomplete assessment.

Results are descriptive and follow the old test.
They explain an observed numerical decision without identifying a real object or guaranteeing scientific sensitivity.
Scores, candidates and six absences remain unchanged.
This batch creates no injection, trajectory or new real search. Local copies suffice.

Writing follows the [accessible guide](REDACTION-ACCESSIBLE.md).
Figures are entirely synthetic and calculated, with descriptions sufficient without colour perception.
The guide targets beginners from age 10; no child test or complete WCAG audit is claimed.

## Checks performed

The 18 new synthetic tests pass in 31.10 seconds. The full suite gives **638 passing tests in 375.49 seconds**.
The two contexts' four commands return 0. The 32 traces reproduce all recorded positions.
The six initial absences and ten subsequent presences stay preserved.
The 2554 monitored old files and five CC0 media retain their hashes.
Guards record no FITS/NPY writing, external analysis connection, new injection, association or registration.

Drawings are tested with detector and convolution calls blocked.
The sixteen historical application sources and four pinned Photutils sources remain unchanged.
The coordinator's review is not independent validation or evidence of sensitivity to real moving objects.

Reproduction from clean commit `c7230a0` gives the same four code 0 returns.
The 32 raw traces, sixteen pieces of post-replay evidence, two assessments, two CSVs and six PNGs are identical.
The three published PNGs match reproduced files exactly.
The six absences and ten presences stay preserved, along with all old scores.
Review covers 252 public files, their notices, links and the guide's four commands.
