# First exploratory pilot on the Seestar copies

[Version française](../PILOTE-MOBILES-SEESTAR.md).

**The eight real frames were analysed: seven registrations towards the first frame accepted, search completed with zero candidates at the specified thresholds.** The real before/after GIF is now published under CC0 with the maintainer's reaffirmed authorization. This result concerns a single small series and does not prove that no moving object is present. It does not measure the detector's real sensitivity.

![Actual Seestar frames: raw on the left, aligned display on the right, CC0](../images/reels/seestar-pilote-cc0.gif)

*Real observation, without a detected moving object. Eight views at 600 ms, artificial playback cadence; interpolation reserved for display. [Provenance, licence and covered files](images/reels/LICENCE.md).*

The batch 16 plan, [commit `8f5a64b`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/8f5a64b819d301f7c495b5e9903f3c622cf30639), was published and checked before code or results. Historical engines, the path reserved for synthetic images and version 0.10.0a1 remain unchanged. The new recipe reuses their mathematical functions in a separate experimental path. It adds no fictional marker to observations.

## Understanding the trial from age 10

Imagine eight photos of the same sky. The telescope may move a little between two photos: all stars then seem to slide together. **Aligning** means calculating how to put star positions back in the same place. The program then looks for a point continuing to move relative to them.

A **check star**, or control star, checks the work: its position was not used to calculate alignment. If these check stars are too few, poorly spread or not close enough after alignment, the search stops. We then cannot say how many candidates the search would have found.

A **candidate** is only a sequence of points satisfying the program's rules. A sensor defect, blended stars or a wrong association may fool the search. Images must be examined and the signal's origin established before speaking of an astronomical object. A GIF helps us look; it is not evidence of a discovery.

![Fictional exercise: raw images followed by aligned display and a circled candidate](../images/exemple-pilote-seestar.gif)

*Entirely invented images for the public exercise. The cyan circle follows the measured candidate, without reading generation answers. The GIF cadence is artificial: 0.6 seconds per frame. The real CC0 GIF above is a different file.*

## Verified inputs, without USB drive access

The recipe receives the three local files `plan.json`, `workset.json` and `series.json` from [series preparation](PREPARER-SERIE-SEESTAR.md). Paths must remain under `local/`, without links/junctions. Copies must be inside the workset, distinct and identical to preparation hashes. The program repeats the copy audit and compares its result with the supplied audit: a simple `copies_prepared: true` indicator is not enough.

It requires eight to 64 primary 2D images, with even dimensions of at least 64×64, constant configuration, finite pixels and matching dates/durations. The default path requires a declared GRBG, RGGB, GBRG or BGGR mosaic. `--pixel-mode mono` is an explicit choice reserved for images without a Bayer declaration; the program refuses to treat a declared mosaic as mono. This pilot refuses RGB cubes and odd dimensions. Time-scale declarations must also be identical, including when all are absent.

Historical archive paths may remain written in the plan and workset; they are not consulted. This batch's real run blocked external-volume openings/probes, FITS writes and network connections. All new reports and drawings remain local.

## Pixels and coordinates: two different uses

To search for points, we average each square of four pixels, or **2×2**. A block containing a non-finite value or one ≥65 000 is masked. This working threshold is not a sensor-saturation calibration. The average mixes Bayer responses: it is neither colour correction nor photometric measurement. No dark, flat, scientific demosaicing or absolute calibration is added.

Moving-object detection keeps the specified parameters: 5 sigma, FWHM of 3 reduced pixels, minimum separation of 5 reduced pixels, edge margin of 8 reduced pixels, at most 500 sources per image. Exceeding a limit blocks the search, without retaining only the most attractive sources. A reduced centre converts to a native centre through `x_natif = 2*x_réduit + 0,5`, and likewise for y. A native pixel means a pixel in the FITS copy, with a zero origin.

Alignment stars are detected separately with `registration.detect`: internal 2×2 average, FWHM of 2 reduced pixels and return to native coordinates. Spatial partitioning reserves about a quarter of the stars **before** triangles, associations and fits. Rotation and translation are calculated with the other stars. The first frame is a measured relative reference, rather than absolute truth.

Each of the next seven frames must have at least 20 fitting associations and 10 check associations; median check residual ≤0.75 native pixels, P95 ≤1.5, at least six cells of the 3×3 grid and all four quadrants. The three-pixel association radius selects observable residuals; this check is not an absolute error budget. A refused frame blocks the entire aligned search: no frame is deleted and no fallback alignment invented.

To measure motion, only **positions** are transformed. A point is retained only if it remains within every frame's field, with a native margin of 16 pixels, checked by each inverse transformation. FITS pixels are not resampled for this search.

## Exploratory times and trajectories

Times are differences between declared `DATE-OBS` values, calculated without changing scale, correcting the clock or assuming an exposure midpoint. They serve for relative tracking; their physical accuracy remains unknown. Frozen association criteria are:

- remove positions present within two native pixels in at least half of the frames;
- speed from 0.1 to 1.5 native pixels per **declared** second, association within 1.5 pixels;
- at least five frames and 40 declared seconds, RMS ≤0.75 and P95 ≤1.5 native pixels;
- at most 100 000 hypotheses, without silent truncation.

Output fields refer to declared seconds; the old “fictional seconds” labels in mathematical functions are not copied into real trajectories. The recipe announces no physical speed, celestial position or identification. `clock_qualified`, `scientific_submission_certified` and `real_data_performance_validated` remain false, even if an alignment is accepted.

## Repeating the new exercise

From PowerShell, at the repository root, after [installation](../../INSTALL.en.md). Choose new outputs; do not automatically delete an interrupted trial.

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/exercice-pilote-mobile
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/exercice-pilote-mobile/plan/plan.json local/exercice-pilote-mobile/workset/workset.json local/exercice-pilote-mobile/audit/series.json --output local/exercice-pilote-mobile-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/exercice-pilote-mobile-analyse/pilot.json local/exercice-pilote-mobile-figures
```

Expected: three exit codes 0, eight prepared fictional frames, seven accepted models, one candidate. Open `blink.gif`, `controls.png` and `candidate-01-review.png` in the figures directory. `truth.json` contains invented answers, in a separate file the analysis never reads.

For the control without a moving object:

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/exercice-pilote-temoin --case control
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/exercice-pilote-temoin/plan/plan.json local/exercice-pilote-temoin/workset/workset.json local/exercice-pilote-temoin/audit/series.json --output local/exercice-pilote-temoin-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/exercice-pilote-temoin-analyse/pilot.json local/exercice-pilote-temoin-figures
```

Expected: three exit codes 0, accepted models, search completed with zero candidates.

To see a useful refusal:

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/exercice-pilote-refus --case insufficient
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/exercice-pilote-refus/plan/plan.json local/exercice-pilote-refus/workset/workset.json local/exercice-pilote-refus/audit/series.json --output local/exercice-pilote-refus-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/exercice-pilote-refus-analyse/pilot.json local/exercice-pilote-refus-figures
```

Expected: exit codes **0, 2, 0**. The twelve stars in this example are insufficient for the checks; the search is blocked, candidate count equals `null`, rather than zero. The GIF shows only raw frames. The completed report with a refusal remains a result. A reading/integrity error gives exit code 1 and may preserve an `incomplete` directory: read the message, keep the finding and choose a new output after correction.

![Reserved checks measured in the fictional exercise](../images/exemple-pilote-seestar-controles.png)

![The candidate's eight fictional thumbnails, with the same field boundaries](../images/exemple-pilote-seestar-candidat.png)

*Figures calculated on invented pixels, rather than screenshots. Thumbnails are aligned for display, with measured positions; generation answers are not used to place circles.*

## What the local result contains

`pilot.json` keeps progress, code provenance, hashes, detections, eight models including the reference, checks, overlap and trajectories. `inputs-audit/` keeps the new audit, `candidates.csv` the candidate points and `report.md` the summary. A blocked analysis has `candidate_count: null`; an analysis completed without a trajectory has `candidate_count: 0`. A candidate carries unreviewed status, rather than a discovery.

The drawing produces `blink.gif`, `blink-first.png`, `controls.png`, possibly candidate thumbnails and `figures.json`. The aligned display interpolates only in-memory derivatives; it never feeds the search. The asinh stretch is fixed at percentiles 5 and 99.7 of the first frame. The 600 ms playback cadence does not reproduce acquisition intervals. Hashes are checked before/after analysis and drawing. The original preparation report remains unchanged: its old `motion_searched: false` field describes batch 15; the new verdict is in `pilot.json`.

## First real finding and limits

All seven registrations were accepted. Depending on the frame, **64 to 77 reserved stars** are associated; they cover nine cells and all four quadrants. P95 values range from about **0.69 to 1.09 native pixels**, below the preregistered threshold of 1.5 pixels. The search is completed with **zero candidates**, without changing thresholds after the result. The GIF therefore shows real alignment, rather than a discovered moving object. This series has no candidate to identify or submit.

The series is short, thresholds limit accessible speeds and brightness levels, nearby stars may hide slow objects, and Bayer/noise processing is not calibrated. Detection biases, saturated sources, masks, size/count limits and overlap may leave objects undetected. A zero result therefore does not prove the absence of an object. [Batch 18's controlled injections](INJECTIONS-SEESTAR.md) then measured recovery conditional on frozen registration: 10/36 artificial points recovered on this background, without modifying the natural pilot. This is not a qualification of real end-to-end performance.

Real reports, positions and FITS remain under `local/`. Reaffirmed authorization allows publication of the five media in the [CC0 notice](images/reels/LICENCE.md), including the before/after GIF, its first view and the checks plot. Exercises and tests remain fictional; real media are labelled as such. No USB, catalogue or external-service access is needed for analysis or rendering.

## Publishing an authorized real rendering

Real renderings remain private by default. If the rights holder has authorized their distribution under CC0, use the already local report without rerunning the search:

```powershell
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/mon-pilote/pilot.json local/mon-pilote-cc0 --public-cc0
```

These paths are examples to replace with your own results, rather than a fictional exercise. The mode refuses fictional reports and images marked `GARSYNTH`. It creates CC0 titles, PNGs without metadata and a GIF preserving only its playback/colour/loop information. The file `figures.json` remains a local log; only expressly authorized images enter the notice's public list. The mode does not itself grant permission to distribute.

![Plot of checks measured on the actual frames, published under CC0](../images/reels/seestar-pilote-controles-cc0.png)

*Left, P95 of reserved-star residuals, below the specified limit; right, their count. Spatial-coverage requirements also remain necessary. This real figure is not an absolute calibration.*

## Verified reproduction

From the clean commit **`80ada2e`**, the **335 tests** passed in **83.31 seconds**. The nine new commands in the learning path were replayed in new directories: moving object recovered, control without a candidate, check refusal with exit code 2 and `null` count. The nominal case's eight FITS, models/positions/trajectory and three public figures are identical to the initial products. The 39 earlier commands retain their previous evidence without a general rerun claimed.

The real pilot was also reproduced from the same copies: seven identical models and positions, zero candidates, eight intact copies and three identical private figures, including the GIF of eight frames at 600 ms. Guards record no external-access or FITS-write attempt. The report preserves the new code provenance; this is not a claim that all reports are byte-for-byte identical. Detailed evidence remains local. No trial with a beginner child or on a fresh Windows computer is claimed.

Primary sources accessed November 17, 2026: [Astropy FITS](https://docs.astropy.org/en/stable/io/fits/api/files.html), [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html) and [SciPy map_coordinates](https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.map_coordinates.html). APIs are reused with installed versions, without updating; thresholds and protocol are project choices.
