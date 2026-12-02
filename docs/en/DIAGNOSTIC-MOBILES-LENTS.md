# Understand missed slow points

[Version française](../DIAGNOSTIC-MOBILES-LENTS.md).

This guide explains the three bright additions missed in batch 23.
It uses their preserved measurements. It changes no old candidate, model or threshold.
The [plan published before coding](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/13ded75ad3f0020316a230647e2c12dfeb655ff8) describes batch 24.

## Understand through a walk

Imagine eight photos of a person walking. Measuring their path requires finding them in several photos.
There must also be enough time between the first useful photo and the last.
Six photos taken too close together can therefore be insufficient.

**Support** here means photos with a measurement near the added point.
**Support duration** runs from the first of these photos to the last.
The profile requires at least six photos and 1800 seconds of support, or 30 minutes.

A **nearby measurement** is a point already recorded within 1.5 native pixels of the known answer.
A native pixel is a cell in the original image. Another star can also produce a nearby measurement.
This neighbourhood diagnosis therefore does not prove identity.

## Prepare tools and previous results

First follow [Build the application, step by step](DEMARRER-DE-ZERO.md), then the [slow-profile exercise](MOBILES-LENTS.md).
Both old assessments must exist in `local/exercice-lents-score-1/` and `local/exercice-lents-score-2/`.
Both code 2 returns in this exercise are expected: synthetic criteria were unmet.
Candidates and answer files remain preserved.

Open PowerShell in the project folder. Keep drawing dependencies already installed.
Choose unused output names. Do not erase an old test to reuse its name.
All images in this exercise are invented; no USB medium is needed.

## 1. Read measurements of the first background

```powershell
.\.venv\Scripts\python.exe examples/diagnose_slow_misses.py local/exercice-lents-score-1/score.json local/exercice-diagnostic-lents-1
.\.venv\Scripts\python.exe examples/plot_slow_diagnostic.py local/exercice-diagnostic-lents-1/diagnostic.json local/exercice-diagnostic-lents-figures-1
```

The first command checks candidates and their hashes before reading answers.
A hash is a code calculated from a file's content.
It compares recorded measurements with added positions after searching.
It produces `diagnostic.json` and the table `support.csv`.

The second command draws verified results. It searches for no new point or path.
It produces `support.png`, `orientation.png` and `figures.json`.

**Check:** the first background preserves one bright miss, named `r10-a12-p1`.
The name means speed 10, amplitude 12 times initial noise, first path.
It has five nearby photos, from photo 4 to photo 8: only 1200 seconds.
Code 0 means diagnosis finished. It does not turn the miss into success.

## 2. Read measurements of the second background

```powershell
.\.venv\Scripts\python.exe examples/diagnose_slow_misses.py local/exercice-lents-score-2/score.json local/exercice-diagnostic-lents-2
.\.venv\Scripts\python.exe examples/plot_slow_diagnostic.py local/exercice-diagnostic-lents-2/diagnostic.json local/exercice-diagnostic-lents-figures-2
```

**Check:** this background preserves two bright misses.
The first has five photos over 1200 seconds. The second has six photos, but only over 1500 seconds.

| Synthetic background | Missed addition | Photos with nearby point | Duration | Observed limit |
|---|---|---|---:|---|
| First | `r10-a12-p1` | 4, 5, 6, 7, 8 | 1200 s | Insufficient count and duration |
| Second | `r10-a12-p1` | 4, 5, 6, 7, 8 | 1200 s | Insufficient count and duration |
| Second | `r30-a12-p1` | 3, 4, 5, 6, 7, 8 | 1500 s | Insufficient duration |

Radii of 1.5 and 3 pixels give the same supports here.
These supports are already insufficient in raw measurements. The common field removes no additional nearby point in these three cases.
This observation locates a processing limit. It does not distinguish all physical causes of a missing measurement.

![Table calculated on the second synthetic background: two misses, with five or six nearby photos over too short a duration](../images/exemple-diagnostic-lents-supports.png)

**Read without an image.** Rows show six bright additions. Columns show eight photos.
“Oui” (yes) means a nearby measurement exists. Rows marked “manqué” (missed), first and third, have five and six “oui” entries.
Their durations are 1200 and 1500 seconds. Other rows give recovered context without replacing misses.

The engine's radius surrounds its fitted path. Our diagnostic radius surrounds known answers afterwards.
These neighbourhoods can therefore differ. Diagnosis does not trace every internal hypothesis or prove every rejection.

## 3. Examine photo orientation

**Registration** places photos in a common coordinate system. Its rotation indicates how far an image must turn.
The generator invents a known rotation. We can compare its inverse with the preserved model.
Nine fixed landmarks also allow comparison of positions in the image.

The first background's third photo has a discrepancy close to 180 degrees: almost a half-turn.
The model accepts about +179.859°, whereas the expected inverse is about −0.143°.
The second background has no such half-turn. Yet it also has misses.
We therefore preserve both findings without attributing all misses to orientation.

![Rotation discrepancy calculated on the first synthetic background: third photo near minus 180 degrees, other photos near zero](../images/exemple-diagnostic-lents-orientation.png)

**Read without an image.** The eight photo numbers go from left to right.
Discrepancies stay near zero except for the third photo, almost at −180°.
The curve compares preserved models with the inverse of generation. It corrects no model.

## 4. Create two new irregular backgrounds

We change how the synthetic sky is generated. Engines and their thresholds stay identical.
Each starting star can move nine pixels in each direction around its planned cell.
The seed fixes drawn numbers. It allows exactly the same sky to be recreated.
The two held-out seeds are 2026112401 and 2026112402. No result serves to choose another seed.

```powershell
.\.venv\Scripts\python.exe examples/make_asymmetric_slow_demo.py local/exercice-asym-fonds
```

The program creates eight synthetic frames per background, with one photo every five minutes.
It prepares their copies and models, then checks orientation against known generation.
It replaces no model with the expected answer.

**Check:** read `local/exercice-asym-fonds/contexts.json` and each context's `registration-audit.json` files.
The field `all_contexts_admissible` must equal `true` to continue all commands below.
Code 2 indicates a rejected context: keep its folder and reason. Do not replace its seed or force its model.

The new check requires a rotation discrepancy of at most 0.05°.
The nine landmarks' RMS discrepancy must be at most 0.75 pixel; their maximum discrepancy, 1.5 pixels.
RMS summarizes discrepancy size. This check applies to known generation, not real images without this truth.

## 5. Add, search, compare and draw

For the first background:

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py generate local/exercice-asym-fonds/context-s2026112401/baseline/baseline.json local/exercice-asym-injections-1
.\.venv\Scripts\python.exe examples/slow_motion_profile.py analyze local/exercice-asym-injections-1/manifest.json local/exercice-asym-analyse-1
.\.venv\Scripts\python.exe examples/slow_motion_profile.py score local/exercice-asym-injections-1/manifest.json local/exercice-asym-injections-1/truth.json local/exercice-asym-analyse-1/analysis.json local/exercice-asym-score-1
.\.venv\Scripts\python.exe examples/plot_slow_motions.py local/exercice-asym-score-1/score.json local/exercice-asym-figures-1
```

For the second background:

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py generate local/exercice-asym-fonds/context-s2026112402/baseline/baseline.json local/exercice-asym-injections-2
.\.venv\Scripts\python.exe examples/slow_motion_profile.py analyze local/exercice-asym-injections-2/manifest.json local/exercice-asym-analyse-2
.\.venv\Scripts\python.exe examples/slow_motion_profile.py score local/exercice-asym-injections-2/manifest.json local/exercice-asym-injections-2/truth.json local/exercice-asym-analyse-2/analysis.json local/exercice-asym-score-2
.\.venv\Scripts\python.exe examples/plot_slow_motions.py local/exercice-asym-score-2/score.json local/exercice-asym-figures-2
```

These four steps keep batch 23's same recipes. Their words and files are explained in the [slow-profile guide](MOBILES-LENTS.md).
A control receives no added point. Twelve series each receive a different addition, with answers kept separate.
Searching finishes and preserves candidate hashes before answers are opened.

**Check:** each score indicates recovered, missed and unavailable additions.
The planned criterion requires all six bright cases recovered and a control without candidates.
Code 2 preserves a missed criterion or unavailability. Figures remain useful for explaining this failure.
Also keep unmatched candidates. On synthetic backgrounds, they describe this exercise's false proposals.

## Understand limits

### Results of the new held-out bench

| Irregular background | Additions recovered | Bright recovered | Faint recovered | Control | Unmatched |
|---|---:|---:|---:|---:|---:|
| First | 5/12 | 5/6 | 0/6 | 0 | 0 |
| Second | 6/12 | 5/6 | 1/6 | 0 | 0 |

Both generation checks pass. Maximum rotation discrepancies stay below 0.003°.
Maximum spatial errors of the nine landmarks stay below 0.024 native pixel.
All twelve additions are available in each background. Both bright criteria fail; scores keep code 2.

![Assessment calculated on the first new synthetic background: five bright additions recovered out of six, no faint addition recovered](../images/exemple-diagnostic-lents-asym.png)

**Read without an image.** At low amplitude, none of the six additions is recovered in this background.
At high amplitude, the profile recovers one path out of two at 10 arcseconds per hour.
It recovers both paths at 30 and at 60. The control stays without candidates.

The bright miss concerns `r10-a12-p1` in each new background.
Both additional diagnoses find five nearby photos over 1200 seconds, at both radii.
Orientation matching generation is therefore insufficient to meet this bench's criterion.

New backgrounds have different positions and noise. They are not a controlled comparison of symmetry alone.
A better result would therefore not prove symmetry explained each old miss.
Old scores, models and figures stay intact.

If six nearby measurements are available, diagnosis can fit their path afterwards.
It indicates unmet rules. This fit uses known answers; it never becomes an engine candidate.
When the neighbourhood cannot explain association, the report preserves that unknown.

Batch 23's real images serve only as reread context. No new point is added to them in this batch.
Local copies suffice. No medium reading, new public real image or catalogue query is needed.

## If a step fails

- Output already present: choose another name. Keep old files.
- Old score absent: complete the slow-profile exercise first.
- Different hash: preserve files and examine the change. Do not fabricate a new hash to bypass the check.
- Generation rejected: keep the context; do not correct its orientation with truth.
- Criterion missed: read counts and figures; do not lower a threshold after the held-out result.

The guide follows the [accessible-writing rules](REDACTION-ACCESSIBLE.md).
It targets beginners from age 10. No comprehension test with a child or complete WCAG audit is claimed.

## Checks performed

The 26 new synthetic tests pass in 20.69 seconds. They use a distinct development seed.
The full suite gives **620 passing tests in 298.92 seconds**.
Tests check, among other things, corruptions, unknown states and drawings reproduced without a search call.

The guide's thirteen commands are run in new local folders.
Their codes are `0,0,0,0,0,0,0,2,0,0,0,2,0`.
Four additional diagnoses reread new backgrounds and old real assessments; no new real search is launched.
The 1892 monitored old files stay intact. External-access, network and old-derivative-write guards stay at zero.

A first protected test stops before held-out analysis: the guard also blocks a synthetic file copy.
The incomplete folder stays preserved. The guard is refined for only new synthetic copies, then the exercise resumes in a new folder.
Engines, generator and criteria do not change. No tuning follows the completed held-out test.

Reproduction from clean commit `b2c7a97` confirms the same thirteen codes and six diagnoses.
The sixteen synthetic images, 104 derivatives and thirteen candidate reports per new background are identical.
Scores, figures and six CSV tables stay identical. The three published PNGs match reproduced files.
Ten historical sources and the 1892 monitored old files remain intact.
Review covers 245 public files. The guide's thirteen commands match executed arguments.
This is the coordinator's review. It is not independent validation or scientific qualification.
