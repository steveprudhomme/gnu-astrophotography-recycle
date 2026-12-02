# Recovering points added to the Seestar background

[Version française](../INJECTIONS-SEESTAR.md).

**On derivatives of the real background, 10 artificial moving objects out of 36 were recovered, 26 missed and no case blocked.** The control without additions reproduces the natural pilot exactly: zero candidates. These are test additions, rather than ten discovered astronomical objects. The eight FITS and the first pilot's report remain intact.

The plan [**`9344495`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/9344495d49d8051e74663ab41e49de6ce05286eb) was published on `codex/injections-seestar` before the code. Registration is **already accepted and frozen**: this trial tests detection and association conditional on these models. It does not retest the ability to find the correct registration when a moving object is present. The version remains 0.10.0a1 and historical engines are unchanged.

## Understanding from age 10

Imagine a photo of the sky. We deliberately add a small point, then move it through the following photos. This is an **injection**: an invented object whose positions we know. We ask the point finder to work without showing it the answers. Only afterwards do we compare what it found with what we added.

The **control** is the same series without an added point. It shows what the program already finds in the background. An added point may be **recovered**, **missed**, or unable to be tested if processing is blocked. These three situations are different.

![The same fictional patch of sky without an addition, with a faint point, then a brighter point](../images/exemple-injections-animation.gif)

*Entirely fictional background and points in this public exercise. Green: added position, revealed for drawing after search and scoring. Cyan: candidate actually associated with the addition. The cadence of 0.6 seconds per frame is artificial. A green circle is therefore not a detection.*

## What is actually varied

We keep the pilot's eight images, declared times, alignment models and thresholds. We vary the point's peak and speed, with three starts/directions fixed before the results.

| Element | Protocol choice |
|---|---|
| Peak in the reduced plane | 3, 6 or 12 times the noise sigma measured in the pilot's first frame |
| Speed | 0.03; 0.15; 0.5; 1.2 native pixels per declared second |
| Relative starts in the reference | `(0,3L;0,3H)`, `(0,5L;0,5H)`, `(0,7L;0,7H)` |
| Respective directions | 30°, 150°, 270° |
| Point width | Circular Gaussian, sigma 2.2 native pixels, cut off at five sigma |
| Counts | One point per series; 3 peaks × 4 speeds × 3 starts = 36 series, plus one control |

The three trajectories are reused to compare brightness levels. They do not represent three independent nights. We do not move a point because it is hidden by a star, noise or a mask. If its neighbourhood leaves the common field, the series is recorded as unavailable, without drawing another one.

The peak expressed as multiples of the initial sigma **is not a magnitude or calibrated signal-to-noise ratio**. Seconds come from declared dates, without clock qualification. Speed 0.03 is deliberately below the engine's lower bound of 0.1: a miss at this speed is not an unexpected failure.

## How copies are preserved

The input is the complete `pilot.json` from the [first pilot](PILOTE-MOBILES-SEESTAR.md). Its eight copies, preparation inputs and models are checked by hash. Headers, configuration and dimensions are checked; the batch requires exactly eight frames with even native dimensions of at least 512×512 and a declared duration of at most 120 seconds. The code refuses an unaccepted model and keeps the first frame as the relative reference.

Additions are made in **2×2 mean-intensity derivatives**, in float32, saved as `.npy` under `local/`. No FITS is written. The added position in each frame is calculated using the inverse of its frozen model; the search then transforms measured positions towards the reference. Using the same models in both operations means that the trial does not measure their astrophysical error.

The Gaussian is sampled at the reduced plane's centres; it does not simulate Bayer colour responses, the exact instrumental PSF, additional photon noise or trailing during an exposure. The original mask stays in place. Generation keeps neighbourhoods inside all fields with a native margin of 32 pixels. Analysis reuses the common domain and its native margin of 16 pixels, the pilot's detector, stationary removal and association, without tuning thresholds on the results.

The real batch generates about 650 MB of derivatives and local products. Reproduction in a new output requires that space again. The fictional exercise is smaller, around 100 MB with its background and copies. No USB path recorded in an old manifest is consulted.

## Five commands to repeat the public exercise

In PowerShell, from the repository root, after [installation](../../INSTALL.en.md), with new outputs:

```powershell
.\.venv\Scripts\python.exe examples/make_injection_background.py local/exercice-injections-fond
.\.venv\Scripts\python.exe examples/injection_recovery.py generate local/exercice-injections-fond/pilot/pilot.json local/exercice-injections-suite
.\.venv\Scripts\python.exe examples/injection_recovery.py analyze local/exercice-injections-suite/manifest.json local/exercice-injections-analyse
.\.venv\Scripts\python.exe examples/injection_recovery.py score local/exercice-injections-suite/manifest.json local/exercice-injections-suite/truth.json local/exercice-injections-analyse/analysis.json local/exercice-injections-bilan
.\.venv\Scripts\python.exe examples/plot_injection_recovery.py local/exercice-injections-bilan/score.json local/exercice-injections-figures
```

The five expected exit codes are **0** on this exercise. The generator invents a hundred stars, noise, the mosaic and a small camera motion; stars are placed outside the three corridors to check isolated cases. It adds no natural moving object. It prepares eight copies and an accepted pilot. This clear background does not claim to reproduce the full complexity of an observation.

The second command writes the control and 36 derived series, their manifest and the separate answers in `truth.json`. The third does **not** receive this answer file. It freezes the 37 individual results and their hashes before the scoring command. The fourth can then match candidates to additions; the fifth draws the preselected cases, without choosing the most successful ones afterwards.

Expected in the supplied exercise: **12/36 recovered, 24 missed, zero unavailable**, control without a candidate. The three bright additions at speed 0.5 are recovered; none of the additions at speed 0.03 is recovered. Faint misses remain visible. Open `recovery-grid.png`, `injection-comparison.gif` and `injection-comparison-first.png` in the figures directory, then `report.md` in the review directory.

![Calculated recovery map for the entirely fictional dataset](../images/exemple-injections-carte.png)

*Each cell counts recoveries among the three specified positions. This is not a success probability on the real sky. Any blocked cases are shown separately; they do not become searches with zero candidates.*

## How a recovery is recognized

After candidates are frozen, only one may be associated with the single injection: at least five common points, position RMS error at most one native pixel and vector speed error at most 0.05 pixels per declared second. With several matches, we choose the smallest error, then identifier. Other candidates remain unassociated; this comparison does not modify candidates.

On the fictional background without a natural moving object, unassociated candidates may be counted as false candidates. **On the real background, their origin remains unknown**: the report does not automatically call them false positives. A real object not anticipated by the injection truth could theoretically be there. In this batch, the control and injected series produced no unassociated candidate.

## Results on derivatives of the real background

All series are available, three positions per cell. The table summarizes counts only, without publishing private positions, dates or reports.

| Peak / initial sigma | 0.03 pixels/declared s | 0.15 | 0.5 | 1.2 |
|---|---|---|---|---|
| 3 | 0/3 | 0/3 | 0/3 | 0/3 |
| 6 | 0/3 | 0/3 | 1/3 | 1/3 |
| 12 | 0/3 | 2/3 | 3/3 | 3/3 |

Thus **10 recovered and 26 missed out of 36**, without a blocked case. The control exactly reproduces the natural pilot's detections and trajectories, with zero candidates. Bright additions at nominal speed are recovered, but some less visible signals escape the search. No threshold was changed after this result.

New derivatives and animations on real backgrounds remain local, clearly marked “real background + artificial additions”. The five real media already authorized under [CC0](images/reels/LICENCE.md) remain available in the tutorial; this experiment's three new public figures are entirely fictional. A point added to a real image is not a discovered object.

## Files, errors and limits

Generation produces `manifest.json`, `truth.json` and `planes/`. Analysis produces `analysis.json` and frozen results under `cases/`. Scoring produces `score.json`, `recovery.csv` and `report.md`. Drawings have their log `figures.json`. All these datasets and reports remain in ignored directories; only selected public figures are tracked by Git.

A blocked individual result keeps `candidate_count: null`. Analysis may finish with unavailable cases and exit code **2**; scoring counts them separately, without calling them misses from a search that did not take place. If everything is blocked, unknown candidate counts remain `null`, including false candidates. A reading, hash, path or interruption error gives exit code **1** and may preserve `incomplete`. Keep this directory, read the message and choose a new output after correction, without automatically erasing trials.

NumPy files are loaded with `allow_pickle=False`, float32 type, checked shape and mask. Hashes of the manifest, models, derivatives and frozen results are checked again. Analysis does not open truth; scoring refuses incomplete or modified analysis. The real run blocked network, external-volume access and FITS writes; the eight copies and natural report remain intact.

The **357 tests** include 19 new entirely fictional cases: known recovery, speed below the bound, mask/amplitude, transformations, unique matching, truth not read, determinism, refused inputs, paths/hashes/pickle, limits and partial outputs. The suite passed in 123.13 seconds. Contrast in the first thumbnails made additions hard to see; it was improved for display only, with fixed bounds from the first control frame's background and noise (background −3 sigma to background +15 sigma). Measurements and results do not change; figures are checked again and reproduced before publication.

## Reproduction from the recorded code

Final verification succeeded from the clean commit **`7c663f7`**: **357 passing tests in 123.13 seconds**, five teaching commands with exit codes 0. For each background, the **296 derivatives and 37 frozen individual results** have identical hashes; reviews remain at 12/36 and 10/36. The three fictional public figures and three local mixed figures are identical. The eight fictional background FITS, eight real copies and natural pilot are intact; the five CC0 media remain unchanged. No external-access or FITS-write attempt is recorded. Detailed evidence remains local.

Internal review strengthened the comparison of relative times in the report with declared dates of the copies; a dedicated test refuses a discrepancy before generation. This trial's data satisfy the check and results are unchanged. The 48 earlier commands keep their evidence without all being replayed; 186 public files and 39 Markdown anchors are checked. No trial with a child or on a fresh computer is claimed.

Integration tracking and reviewed diff: [PR No. 1 into `main`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/1), 22 public files, no change to engines or version. Tests run locally; no automatic GitHub check is configured for this PR. Planning and search-code commits are preserved for traceability.

The result remains descriptive and conditional on a point model, three trajectories and eight frames. It does not allow interpolation of a detection boundary, announcement of a limiting magnitude, qualification of chronology or extrapolation of a universal rate. Real-batch data remain private: the five CC0 media do not replace its FITS for independent reproduction. No independent scientific review or suitability for submission is claimed. The next protocol must be fixed before any change to the PSF, threshold, trajectory or observation conditions.

[Batch 19](DIAGNOSTIC-MANQUES.md) then followed already recorded positions, without modifying this experiment: nine misses outside the speed range and 17 with too few images containing a nearby point starting at detection. Both diagnostic radii give the same counts in these 17 cases, without establishing their physical cause. The 10/36 review and this batch's files remain intact.

Primary sources accessed November 17, 2026: [NumPy load](https://numpy.org/doc/stable/reference/generated/numpy.load.html), [NumPy save](https://numpy.org/doc/stable/reference/generated/numpy.save.html), project engines and contracts. The `stable` documentation describes NumPy 2.5; execution retains NumPy 2.4.1 and the other installed dependencies.

[Batch 20's internal trace](TRACE-DETECTEUR.md) then replays only the 17 misses within the domain, without a new injection or association. The 136 detection lists reproduce those of the frozen analysis; at both radii, 115 images have no nearby raw maximum and 21 have a retained point. Possible origins of the absence of a maximum are not distinguished. No score, candidate, derivative or threshold from this experiment is changed; new detailed traces remain private.
