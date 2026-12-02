# Try the reduced-neighbourhood profile

[Version française](../VOISINAGE-REDUIT.md).

This guide compares two ways to propose points in the same images.
The reference looks at a neighbourhood of five reduced cells. The new variant looks at three.
The [plan published before coding](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/785b9dec6c36098bf4982d12d8b0127494374a07) describes batch 26.

## Understand the change from age 10

Imagine a small bump near a large hill. To choose a peak, the program compares the bump with its neighbours.
A smaller neighbourhood can reveal a peak that the larger neighbourhood did not retain.
The point's shape and path must then be checked in several photos.

A **reduced cell** here groups 2 × 2 pixels of the original image.
A **maximum** is a local peak in calculated values. The program proposes these peaks, then fits their centres.
The **neighbourhood** is the comparison area used to propose raw maxima.
This number does not guarantee an exact distance between fitted centres.

The **brightness threshold** remains five times measured noise.
Noise and background are calculated the same way on the same pixels, then compared between profiles.
The **kernel** is a small grid of numbers used to filter the image.
The program then compares a calculated response with the effective threshold. This calculation threshold stays identical between profiles.
The calculation kernel, expected point width and shape filters remain identical.
Only neighbourhood size changes. The old engine keeps its behaviour.

| Rule | Reference | Variant |
|---|---:|---:|
| Neighbourhood for maxima | 5 reduced cells | 3 reduced cells |
| Input threshold | 5 × noise | 5 × noise |
| Expected width, FWHM | 3 reduced cells | 3 reduced cells |
| Margin | 8 reduced cells | 8 reduced cells |
| Source cap per photo | 500 | 500 |

FWHM describes a width of the point model. Trajectory rules remain those of the [slow profile](MOBILES-LENTS.md).
They require, among other things, six photos over at least 1800 declared seconds.
Caps remain rejections: no catalogue is truncated to finish calculation.

## Prepare the workshop

Follow installation steps in the [beginner guide](DEMARRER-DE-ZERO.md), with drawing tools.
Open PowerShell in the project folder. Keep outputs in `local/`.
Choose unused names. No USB connection is needed.

Old tests helped choose the variant. Two new held-out seeds serve its evaluation: 2026112601 and 2026112602.
Stars, noise numbers and images are synthetic. Added paths are fixed before results.
Failure does not permit choosing another seed or modifying the neighbourhood after a held-out test.

## 1. Create both new backgrounds

```powershell
.\.venv\Scripts\python.exe examples/nearby_motion_profile.py make local/exercice-voisinage-fonds
```

The command uses batch 24's irregular generator without changing its code.
It creates eight images and their copies per background, with one photo every five minutes.
Alignment models are calculated, then preserved. The generation check can reject a context.

**Check:** `local/exercice-voisinage-fonds/contexts.json` indicates `all_contexts_admissible: true` to continue with both backgrounds.
Code 2 preserves a rejected context. Keep its folder and reason; do not replace the seed.

## 2. Add points to the first background

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py generate local/exercice-voisinage-fonds/context-s2026112601/baseline/baseline.json local/exercice-voisinage-injections-1
```

The injection recipe is unchanged. A **control** is a series without added points, used to check false proposals.
The recipe prepares this control and twelve series with one added point each.
Nominal speeds are 10, 30 and 60 arcseconds per hour.
**Amplitude** is the added point's height. Two amplitudes and two paths are used.
Their answers stay in `truth.json`. Both detectors receive the same pixels and models.

**Check:** the folder contains a complete manifest, new working planes and the answer file.
A **derivative** is a working plane calculated from a copy. The original image stays intact.
Amplitudes of six and twelve times initial noise are not astronomical magnitudes.

## 3. Analyse both profiles without answers

```powershell
.\.venv\Scripts\python.exe examples/nearby_motion_profile.py analyze local/exercice-voisinage-injections-1/manifest.json local/exercice-voisinage-analyse-1
```

The program processes each series with the reference, then the reduced-neighbourhood variant.
Both use the same alignment models and trajectory rules.
No answer position is provided to detection or association.
The twenty-six candidate reports are finished and their hashes preserved before scoring.

A hash is a code calculated from a file's content.
**Check:** `analysis.json` preserves both variants, their status and the 26 reports.
A rejected series keeps unknown counts; it does not become zero candidates.

## 4. Compare with answers

```powershell
.\.venv\Scripts\python.exe examples/nearby_motion_profile.py score local/exercice-voisinage-injections-1/manifest.json local/exercice-voisinage-injections-1/truth.json local/exercice-voisinage-analyse-1/analysis.json local/exercice-voisinage-score-1
```

The **score** is the assessment comparing candidates with known answers.
It checks all candidates and derivatives before opening answers.
It preserves recovered additions, misses, unavailable cases and unmatched candidates.
Recovery measurements keep the previous batch's position and velocity limits.

The planned criterion for the variant requires:

- all six bright additions recovered;
- no synthetic false candidate in the control or other series;
- no loss of an addition recovered by the reference;
- both comparisons entirely available.

**Check:** `score.json` and `comparison.csv` give both profiles' results.
Code 2 preserves a missed criterion or unavailable comparison. Do not change a parameter to erase this result.

## 5. Draw the comparison

```powershell
.\.venv\Scripts\python.exe examples/plot_nearby_motions.py local/exercice-voisinage-score-1/score.json local/exercice-voisinage-figures-1
```

The drawing program checks evidence and produces an assessment, first view, fixed comparison and GIF.
It reruns no detection or association. Photos 1 and 4 and case `r10-a12-p1` are chosen in the plan.
This case means the first path at 10 arcseconds per hour, with amplitude twelve times initial noise.

**Check:** `figures.json` gives hashes of the four media.
A cross in the image indicates a retained nearby measurement, not necessarily a recovered path.

## 6. Repeat with the second background

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py generate local/exercice-voisinage-fonds/context-s2026112602/baseline/baseline.json local/exercice-voisinage-injections-2
.\.venv\Scripts\python.exe examples/nearby_motion_profile.py analyze local/exercice-voisinage-injections-2/manifest.json local/exercice-voisinage-analyse-2
.\.venv\Scripts\python.exe examples/nearby_motion_profile.py score local/exercice-voisinage-injections-2/manifest.json local/exercice-voisinage-injections-2/truth.json local/exercice-voisinage-analyse-2/analysis.json local/exercice-voisinage-score-2
.\.venv\Scripts\python.exe examples/plot_nearby_motions.py local/exercice-voisinage-score-2/score.json local/exercice-voisinage-figures-2
```

Keep both folders. This guide's nine commands return 0 in the performed test.

## Results on held-out backgrounds

| Held-out synthetic background | Reference: recovered | Variant: recovered | Variant bright cases | Synthetic false candidates | Reference losses |
|---|---:|---:|---:|---:|---:|
| First | 4/12 | 6/12 | 6/6 | 0 | 0 |
| Second | 3/12 | 8/12 | 6/6 | 0 | 0 |

All cases are available. Both held-out criteria are met.
The variant recovers zero, then two faint additions out of six. Faint cases remain a visible limit.

![Calculated assessment of the first held-out synthetic background: four bright cases recovered by the reference, six by the variant](../images/exemple-voisinage-bilan.png)

**Read without an image.** At low amplitude, both profiles recover zero additions in this first background.
At high amplitude, the reference gives 1/2, 1/2, then 2/2 at speeds 10, 30 and 60.
The variant gives 2/2 at all three speeds. Controls and unmatched candidates stay at zero.

![First synthetic photo, same pixels: a nearby measurement is retained with the three-cell neighbourhood](../images/exemple-voisinage-premiere-vue.png)

**Read without an image.** The circle shows the known answer after searching.
The reference has no nearby cross in this photo. The variant has one on the added point.
Input images are identical; annotations describe their different measurements.

![Fixed comparison of synthetic photos 1 and 4: variant and reference, same pixels and models](../images/exemple-voisinage-comparaison.png)

**Read without an image.** The two upper panels show photo 1; the lower two, photo 4.
The variant has a nearby measurement from the first photo. In the fourth, both profiles have one.
Crosses are limited to measurements within six reduced cells of the circle.

[Open the eight-photo synthetic GIF](../images/exemple-voisinage-animation.gif).
This link is optional. Fixed views and counts give results without animation.
Playback lasts 600 milliseconds per view; data stay five minutes apart.

## Other local comparisons

Both old irregular backgrounds serve as known cases. The reference reproduces its old candidate reports there.
The variant goes from 5/12 to 6/12 recovered in the first and 6/12 to 8/12 in the second.
It recovers all six bright additions in each, without synthetic false candidates or lost recoveries.
Both old missed bright paths then have measurements on all eight photos, including the six initial absences studied.

On both real backgrounds already local, results remain **6/12 and 9/12** for both profiles.
Each profile recovers all six bright additions in each. Natural controls and unmatched candidates stay at zero.
No new natural trajectory is proposed. Mixed figures and detailed reports remain private.
The two sessions of the same field are not two independent nights.

Old derivatives are reused without adding any new point. The USB medium is not read.
The four historical references, synthetic and real, reproduce their old candidates and results.

## Understand limits and errors

The comparison changes one rule on the same pixels. Measured gains concern these tested cases.
New backgrounds passed their generation check. Times and scale remain nominal, without scientific qualification.
Additions are not discoveries; no known natural object served as a positive control.

On synthetic backgrounds, we know added objects and can count false proposals.
On real backgrounds, an unmatched candidate would not automatically be false. It would need review and further evidence.
An assessment without false candidates in these examples does not guarantee their absence throughout an archive.

- Existing output: choose a new name and preserve old results.
- Modified linked file: examine the change; do not recalculate a hash to bypass rejection.
- Source or hypothesis cap exceeded: keep unavailability; do not truncate the catalogue or raise the cap after results.
- Generation check rejected: keep the context; do not change its seed.
- Criterion missed: preserve code 2 and counts. A complete output does not prove scientific suitability.

The guide follows the [accessible-writing guide](REDACTION-ACCESSIBLE.md).
Images are calculated from entirely synthetic data. They are not screenshots.
Descriptions allow understanding without GIFs or colour perception. No child test or complete audit is claimed.

## Checks performed

The 30 new synthetic tests pass. The full suite gives 668 passing tests in 298.80 seconds.
The nine commands above return 0. Twelve additional commands compare the four old contexts.
The 2678 monitored old files remain intact. Guards record no USB or analysis-network access.
The only new FITS and derivatives come from synthetic generation. Real images are never rewritten.
Real reports, answers and figures stay in ignored local folders.

Reproduction from clean commit `13b8faf` confirms the 21 zero return codes.
The sixteen synthetic sources and their sixteen copies are identical. Each new background keeps the same 104 derivatives.
The 156 candidate reports and six CSVs are identical. The six assessments give the same measurements and decisions.
The 24 reproduced media are identical, including the four public figures.
The 17 historical application sources and four pinned Photutils sources stay unchanged.
The audit checks 261 public files, their notices and links. The nine commands match arguments actually run.
Review is performed by the coordinator. It is not independent validation.

[Integration proposal No. 9](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/9) brings together the profile, tests and these documents.
Described checks are local. After integration, compare GitHub `main` with the remote reference and local copy.
