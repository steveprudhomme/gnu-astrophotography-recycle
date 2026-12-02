# Measure the detector's limits without changing it

[Version française](../LIMITES-DETECTEUR.md).

Plan **[`6f3e6c5`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/6f3e6c524cb3678fea43e42f32e83b651ebca684)** was committed, published and verified on GitHub **before batch 12's code and tests**. The engine remains that of Alpha **0.10.0a1**; only test-bench recipes, their checks and documents change. The [initial contract's](CONTRAT-MOBILES-SYNTHETIQUES.md) thresholds are not adjusted to these results.

## Question and scope

What does the detector miss when the point becomes faint, too slow or buried in noise? Does it mistake stars for moving objects when the whole field moves? The answers below concern **120 synthetic sequences**, not Seestar S50 performance. No real FITS, catalogue, private header or USB medium is consulted. USB read authorization remains limited to reading; this experiment does not need it.

The five seeds **101, 211, 307, 401 and 503** differ from seeds 17, 23 and 41 of the first prototype. Fields and noise realizations are identical across conditions for a given seed, to compare controlled changes. Table cells are therefore not statistically independent of one another. Nor is this validation by an independent team: generator and detector remain the project's, using a simplified model.

## Frozen protocol

Each sequence contains eight single-plane 256×256 images, at synthetic relative times 0, 10, …, 70 s. Background 100 ADU, Gaussian sources with sigma 1.3 pixels, 40 stars with peaks between 500 and 1 500 ADU above background. The object's initial path is `(50 + v × t, 85)`; stars are more than 14 pixels from the maximum path, from x=50 to x=134. No Bayer processing, calibrated photon noise, streak during exposure or realistic crowded stellar field.

| Batch | Conditions, each repeated five times | Sequences |
|---|---|---:|
| Grid | Peaks 12, 30, 120 ADU × speeds 0.03; 0.15; 0.5; 1.2 pixel/s; noise sigma 2 | 60 |
| Noise | Sigma 2, 4, 8, 16 ADU; peak 30; speed 0.5 | 20 |
| Geometry | Aligned; drifts 0.05 and 0.15 pixel/s; total rotations 0.5 and 2 degrees; drift 0.15 + rotation 2 | 30 |
| Controls | No moving object: stars/noise only, then with defects | 10 |

This gives **960 images and 110 moving-object injections**, split across four manifests to respect the engine's limit of 64 sequences per call. Identical repetitions present in several batches serve as paired references; do not add batches together to claim an overall recall representative of the sky.

Control defects are two persistent hot pixels, a point flash at an independent position in each image and a streak present in only two images. The speed 0.03 is deliberately below the search bound of 0.1 pixel/s; a failure there describes the engine's domain without assuming a failure to detect pixels.

For geometry, exact source centres are rotated around `(127,5 ; 127,5)`, then translated. Rotation increases linearly from zero to the total value; translation is `(dérive × t, 0)`. Pixels are generated directly at these centres; they are not resampled. Unaligned cases **deliberately fall outside the prototype's input assumption**, and no registration is run here. Truth gives positions in each image. Its comparison velocity is the slope of the best linear fit to exact positions; rotation can make the trajectory slightly curved. The assessment then combines the straight-line model's limit and the search limit: do not attribute all misses to the brightness threshold.

## Engine freeze and integrity

`examples/moving_limits.py` checks SHA-256 hashes of UTF-8 text after normalizing line endings to LF:

| Frozen source | SHA-256 |
|---|---|
| `src/gar/moving.py` | `f492032e0188310484faaf372db4c96597fd7910ecd3821629edb8365f27be67` |
| `src/gar/moving_reports.py` | `b3b543591ad7cbe35dd0c08a92a8aee67b89888a1488f6b80fdbb354a0b6be0c` |

A change to this engine stops the test bench and requires a new plan. Libraries remain those in `requirements/dev-tested.txt`; figures use `requirements/figures-tested.txt`. Hashes alone do not freeze a different library environment: execution versions and provenance are recorded too.

Outputs are new and under `local/`, without links or junctions. Input files are read only; the engine checks hashes before/after each batch, and the orchestrator rechecks them before the final assessment. Candidates are built before the engine reads truth coordinates. The protocol, manifests, truth and native reports are also hashed. No analysis-network or hardware access.

## Reproduce the experiment

From the project root, after the [installation guide](DEMARRER-DE-ZERO.md#4-build-your-toolbox-and-the-application), choose new folders:

```powershell
.\.venv\Scripts\python.exe examples/moving_limits.py make local/limites-entree
.\.venv\Scripts\python.exe examples/moving_limits.py run local/limites-entree/suite.json local/limites-rapport
.\.venv\Scripts\python.exe examples/plot_moving_limits.py local/limites-entree/suite.json local/limites-rapport/limits.json local/limites-figures
```

Generation needs about 260 MB for FITS alone, plus reports and figures. `make` creates data; `run` measures; the last program draws. Completed commands return 0 for the requested work, **without a scientific success verdict**. An unusable input or existing output produces a nonzero code; do not erase tests to replace them.

### Produced files

- `suite.json`: exact protocol, conditions, seeds, four manifest/truth pairs and their hashes.
- Each report subfolder: native `moving.json`, `candidates.csv`, `moving.svg`, `report.md`. Their verdicts `frozen_suite_complete` and `exploratory_criteria_passed` are false: these batches are not the initial suite of 18 sequences. This is expected; no initial verdict is repurposed to declare these new tests successful.
- `limits.json`: complete descriptive assessment, results by condition **and by seed**, errors on matched objects, missed/false candidates, rates per image, megapixel-image and synthetic hour, provenance and versions. Errors do not describe missed objects; no matched object gives an undefined error, recorded as `null`.
- `sequences.csv`: counts per condition/seed; `report.md`: readable table and limits.
- `progress.json`: completed batches and status. A stop leaves status `incomplete`; partial results are preserved and no complete assessment is fabricated. A write error can leave an incomplete folder: keep it and resume in a new output.
- Figures: `limits-grid.png`, `limits-noise.png`, `limits-geometry.png`, `limits-comparison.png` and `limits-comparison.gif`. The animation's two panels are fixed to seed 101, aligned reference and drift 0.15, without later selection of a better case.

`suite_complete: true` means the 120 planned sequences are present, **not that the detector recovered everything**. The assessment carries `descriptive_only: true`; no overall success threshold is added after observation.

## Preserved results, including failures

In the grid, each cell contains the number of objects recovered out of five injections:

| Peak above background | 0.03 pixel/s | 0.15 pixel/s | 0.5 pixel/s | 1.2 pixel/s |
|---|---:|---:|---:|---:|
| 12 ADU | 0/5 | 1/5 | 0/5 | 0/5 |
| 30 ADU | 0/5 | 5/5 | 5/5 | 5/5 |
| 120 ADU | 0/5 | 5/5 | 5/5 | 5/5 |

Zero false candidates in these 60 sequences. Stationary filtering and the speed range explain a structural limit for very slow objects. Faint points are not recovered consistently; 1/5 at 12 ADU does not define a reliable or monotonic boundary. The peak/noise ratio is not a photometric signal-to-noise ratio, and no limiting magnitude is calculated.

![Map calculated from synthetic pixels of the new set](../images/limites-detecteur-grille.png)

*Calculated results, entirely synthetic data; each cell remains a small sample of five repetitions.*

| Noise sigma, peak fixed at 30 ADU | Recovered | False candidates |
|---|---:|---:|
| 2 ADU | 5/5 | 0 |
| 4 ADU | 5/5 | 0 |
| 8 ADU | 0/5 | 0 |
| 16 ADU | 0/5 | 0 |

![Added noise and objects recovered in synthetic tests](../images/limites-detecteur-bruit.png)

| Geometry | Recovered | False candidates across five sequences |
|---|---:|---:|
| Aligned | 5/5 | 0 |
| Drift 0.05 pixel/s | 5/5 | 0 |
| Drift 0.15 pixel/s | 5/5 | 200 |
| Total rotation 0.5 degree | 5/5 | 0 |
| Total rotation 2 degrees | 5/5 | 0 |
| Drift 0.15 + rotation 2 degrees | 5/5 | 194 |

A candidate unmatched to the injected moving object counts as a false candidate in this exercise. Stars carried along by the common motion are included: they exist in synthetic images but are not the sought moving objects. Drift 0.15 gives 40 false candidates per sequence, the field's 40 stars. The carried stars' speed is within the search range; rotation alone in these tests does not give the same apparent speed. **The zero observed with rotation does not prove general tolerance to rotation.**

![Moving the field carries stars into the false candidates](../images/limites-detecteur-geometrie.png)

![Same synthetic seed, aligned images and drifting field, actually measured candidates](../images/limites-detecteur-animation.gif)

*Truth answers serve only the assessment and green annotation, after searching. Orange crosses show measured false candidates, not invented annotations. The GIF contains eight frames at two frames per second.*

The ten controls without moving objects, clean or with defects, produce zero false candidates. Their recall is undefined (0/0), and ten controls do not demonstrate a universal zero false-positive rate. Time rates use the synthetic coverage of 70 seconds per sequence, not an instrumental exposure time.

## Checks and next decision

The 19 new cases cover known geometry, paired pixels and deterministic generation, carried stars, engine freeze, altered protocol, missing/duplicated/inconsistent campaigns and stopping while preserving partial products. **260 software tests pass** in total. These checks are distinct from experimental counts and from real astrometric or photometric validation.

The first figure layouts cut off axis labels: affected figures were remade with constrained layout without changing data or engine. The initial assessment is preserved locally; reproducibility and learning commands are checked before publication.

Final verification from committed code **`615712e`**, without tracked changes and in the same environment: the guide's **27 commands** completed with expected codes in new folders. The 960 regenerated images have the same hashes; the four native reports and aggregate metrics are identical. The four PNGs and GIF are also identical to the five public figures. Only provenance information in the aggregate assessment changes between the working test and this reproduction from the clean commit; no fresh Windows installation or external validation is claimed.

An additional check matches each false candidate at drift 0.15 to a star detected in the first image of the clean control with the same seed. For each of the five seeds, the 40 false candidates match 40 distinct stars, with maximum extrapolation discrepancy below 0.065 pixel. This supports the “carried stars” interpretation for these particular tests. Verification traces, FITS and reports remain private in `local/`.

The priority suggested by this set is to test a **registration then moving-object search** chain, first on synthetic images with known geometry and held-out check stars. This would be a new batch, planned before coding, without reusing these results to claim real-sky performance. Faint and very slow objects would then need separate searches with their own controls. The real clock remains unqualified, and no scientific submission is produced.

Primary references consulted on 17 November 2026: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html) for detection, [NumPy Generator](https://numpy.org/doc/stable/reference/random/generator.html) for draws. The NumPy `stable` page describes a newer version; tests remain on NumPy 2.4.1. The design of conditions, thresholds and limited conclusions belongs to the project.
