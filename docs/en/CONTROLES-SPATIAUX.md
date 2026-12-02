# Distribute held-out check stars more evenly

[Version française](../CONTROLES-SPATIAUX.md).

Later status: [batch 16](PILOTE-MOBILES-SEESTAR.md) reuses this frozen partition in a separate pilot on eight real copies, with seven accepted models and zero candidates. This document keeps batch 14's synthetic results; they do not become a qualification of real performance.

Plan **[`bbe9776`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/bbe977609ff526f87d13d4181bdc18e108f3fbbe)** was published and verified before batch 14's code. The new partition is an **experimental recipe** in `examples/spatial_controls.py`; it does not replace `gar register`. At that historical stage, the application remained 0.10.0a1; earlier engines, their thresholds and dependencies remain unchanged.

**On the new set**, the spatial method makes the 20 main sequences available, compared with 17 for the historical partition on the same images. It recovers the 20 moving objects without false candidates. The fifteen negative cases remain blocked. Preregistered exploratory criteria are met on this synthetic set; this does not validate Seestar noise, Bayer processing, calibrations or clock.

## What changes and what remains held out

Native and stellar source lists are measured once per image, then shared between methods. The reference remains the first measured image. The historical partition uses its usual permutation; the spatial partition reserves the same number of controls: `max(1, floor(N/4))`.

Spatial selection precedes any matching, hypothesis, score or fit:

1. Sort measured centres into the intersections of the **four quadrants** and **nine 3×3 cells**.
2. Permute indices within each compartment, using fixed seed 20261116 and lexicographic compartment order.
3. Cycle through quadrants `(qy,qx)` in the order `(0,0), (0,1), (1,0), (1,1)`. In each, visit cells `(cy,cx)` in lexicographic order, taking one point from the next nonempty compartment. Repeat without reusing points until the requested count is reached.
4. Sort selected indices; all others form the fitting set. Controls take no part in hypotheses, model selection or fitting.

An empty compartment is skipped without creating a star. No new partition is tried after rejection. The method uses neither known answers, the exact transformation nor residuals. It depends on measured coordinates, so changed detections can change the partition. Controls are held out per frame, rather than independent stellar identities over the whole series. The common reference and geometric selection imply correlations and limited representativeness.

`fit_partition` reuses `solve`, `mutual` and `metrics` from the historical engine. Criteria remain **≥20 fitting matches, ≥10 control matches, median ≤0.75 pixel, P95 ≤1.5 pixels, ≥6 cells and four quadrants**. Radii and other registration and detector parameters remain those of the [contracts](CONTRAT-RECALAGE.md). A rejected model blocks the sequence's entire after branch, without an identity fallback. FITS pixels are never resampled.

![Computed distribution of fitting stars and controls](../images/controles-spatiaux-selection.png)

*Entirely synthetic pixels from `combined-s1103`, image 2/8; blue: fitting, orange: controls selected before fitting. Titles indicate controls matched after the model was frozen, not selection after examining residuals.*

## New set, without selecting favourable seeds

Seeds **1103, 1201, 1301, 1409, 1511**, different from batch 13. Fifty sequences, four hundred images, thirty moving-object injections. The first eight conditions reuse the [previous batch's](RECALAGE-MOBILES-SYNTHETIQUES.md) model: background 100 ADU, Gaussian noise sigma 2, PSF sigma 1.3 pixels, 256×256 images, eight synthetic times from 0 to 70 s, an object with peak 120 and initial velocity `(0,5 ; 0,2)` pixel/s. The velocity components are one half and one fifth of a pixel per second. Ordinary fields contain 80 stars, plus the 12-star control. The same stars/noise per seed support paired comparisons; cells are not all statistically independent.

Two negative conditions without moving objects are added, with drift 0.15 pixel/s and total rotation 2 degrees:

- **Empty quadrant**: 80 stars, excluding every centre with both x<150 and y<150. The lower-left quadrant genuinely has no usable reference stars in this test.
- **Narrow band**: 40 stars, y between 110 and 145, without sufficient 3×3 grid coverage.

Generation explicitly stops if centres cannot be placed in 100 000 proposals; no replacement seed is drawn. The four frozen historical sources are checked using UTF-8/LF-normalized hashes:

| Source | SHA-256 |
|---|---|
| `src/gar/registration.py` | `23828292730f324a4a06ba5b247187fd21aa1eeb01bd8e4dfda90c46d3d709da` |
| `src/gar/moving.py` | `f492032e0188310484faaf372db4c96597fd7910ecd3821629edb8365f27be67` |
| `src/gar/moving_reports.py` | `b3b543591ad7cbe35dd0c08a92a8aee67b89888a1488f6b80fdbb354a0b6be0c` |
| `examples/moving_registration.py` | `c1f35892be3af3ecdaed09ec88bdcb5f7c7cc24ba69ec5d5b69ab98407f3870f` |

This freeze does not replace recording library versions. No real FITS, catalogue or external medium is read for this test.

## Commands and outputs

From the root, after [installation](DEMARRER-DE-ZERO.md), including plotting tools, choose new folders and allow about 108 MB for images, plus reports:

```powershell
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py make local/controles-spatiaux-entree
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py run local/controles-spatiaux-entree/manifest.json local/controles-spatiaux-entree/truth.json local/controles-spatiaux-rapport
.\.venv\Scripts\python.exe examples/plot_spatial_controls.py local/controles-spatiaux-entree/manifest.json local/controles-spatiaux-rapport/spatial.json local/controles-spatiaux-figures
```

On this set, all three commands finish with **code 0**. For analysis, 0 means exploratory criteria met, 2 a complete report with an unmet criterion, 1 analysis impossible. This does not change the expected code 2 of the old recipe on its old set: its rejections remain preserved. Paths outside `local/`, links/junctions, existing outputs and modified images are rejected.

`manifest.json` and `truth.json` remain private locally. Models/candidates from **both methods and all fifty sequences** are frozen before the first reading of truth coordinates. Their integrity and that of inputs are checked before/after. Individual files keep results before evaluation; `spatial.json` gathers models, indices, selected/matched controls, coverage, residuals, candidates, errors on matched objects, counts, transitions and provenance. Coverage of selected controls contains counts, not artificially zero residuals. Measured residuals are in match metrics.

`comparison.csv` and `report.md` present counts; unavailable values are absent, rather than replaced with zero. `progress.json` preserves completed sequences and interruptions; no complete assessment is fabricated from an incomplete batch. A write error can leave a partial folder: keep it and choose a new output after resolving the cause.

## Results on the same new images

| Condition, five sequences | Historical available | Spatial available | Historical recovered / available with object | Spatial recovered / available with object |
|---|---:|---:|---:|---:|
| Aligned | 5/5 | 5/5 | 5/5 | 5/5 |
| Drift | 5/5 | 5/5 | 5/5 | 5/5 |
| Rotation 2 degrees | 4/5 | 5/5 | 4/4 | 5/5 |
| Combined | 3/5 | 5/5 | 3/3 | 5/5 |
| Rotation 8 degrees, descriptive | 4/5 | 5/5 | 4/4 | 5/5 |
| Drift control | 4/5 | 5/5 | No moving object | No moving object |
| Combined control | 5/5 | 5/5 | No moving object | No moving object |
| Twelve stars | 0/5 | 0/5 | Unavailable | Unavailable |
| Empty quadrant | 0/5 | 0/5 | Unavailable | Unavailable |
| Narrow band | 0/5 | 0/5 | Unavailable | Unavailable |

![Compared availability, with negative cases actually rejected](../images/controles-spatiaux-disponibilite.png)

Among main sequences, three rejection→acceptance transitions and no acceptance→rejection: **17/20 → 20/20**. The seventeen main sequences available for both methods retain their seventeen objects without added false candidates. The three newly available sequences also recover their object. Controls and descriptive rotation each add one favourable transition. No false candidate in either method's available after branches.

The overall error P95 on the spatial method's twenty matched main objects is **0.0776 pixel**, and maximum velocity-vector error is **0.00110 pixel/s of synthetic time**. Availability improves in this test; this must not imply a universal accuracy improvement. Sets and subsets differ, and errors do not describe missed sources or unavailable branches.

All eight preregistered criteria are met: twenty main sequences available, twenty objects recovered, no main false candidate, P95 ≤0.3, velocity error ≤0.02, ten controls accepted without candidates, fifteen negative cases blocked, and no loss of recovered objects or added false candidates among main sequences accepted by the old method. Five seeds and these simple models provide no universal success probability.

**Batch 13 keeps its result of 15/20 on its own set.** The historical 17/20 above concerns the new seeds; announcing “15 → 20” by mixing the two sets would be an incorrect comparison. The spatial recipe was not rerun on old data to rewrite their assessment.

![Actual coverage gaps remain rejected](../images/controles-spatiaux-negatifs.png)

*Synthetic images with seed 1103, second image of each sequence. Orange circles are the controls actually selected. A better partition creates neither missing stars, quadrants nor coverage.*

![Held-out controls across the eight synthetic images](../images/controles-spatiaux-animation.gif)

*Example `combined-s1103`, fixed in the plan. The first image is the common reference; the next seven show selections measured before fitting on each frame's pixels. No exact motion, residual or known answer was used to choose these controls. The GIF is synthetic, not a screenshot.*

## Checks and transition to real data

**20 new cases, bringing the total to 297 passing software tests**, in 46.51 seconds during the batch check. Checks cover deterministic selection, uniqueness/complement, actual gaps, ordering before fitting, perturbed controls with a frozen partition, shared detection, paired comparison, interruptions, integrity and truth after all results. Historical engines remain unchanged.

Figure inspection found an incorrect connection between the negative image and its illustrated control list: the drawing program was corrected before publication, then figures were reexamined. Test images, models, counts and criteria were unchanged. Working reports and first figures remain local. Complete reproduction from committed code and verification of learning commands before publication.

Final verification from commit **`74b57b0`**, without tracked changes and with the same Python environment: **33 learning commands** return expected codes. The **400 images** regenerated and **fifty frozen reports** containing both methods have the same hashes; models, candidates and assessment are identical. The three result/selection PNGs, GIF and conceptual PNG are identical to the five public illustrations. The GIF contains eight frames, with visual inspection at the beginning, middle and end. The final report's provenance changes, not results; traces remain under `local/`. The old analysis keeps code 2 and the new one code 0. This check is not a test on a fresh Windows system or external validation.

The [transition to Seestar images](PASSAGE-AUX-IMAGES-SEESTAR.md) becomes the next milestone to prepare: verify local manifests, identify a compatible real series and available copies, then adapt and run a separate exploratory pilot. The current small sample is insufficient for this chain; no date or discovery is promised. Preparation for this batch consulted only the local manifest and documents, without real FITS or USB access.

Primary reference reviewed on 17 November 2026: [SciPy cKDTree](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.cKDTree.html). Partition, profile and criterion choices belong to the project; previous libraries and contracts remain the same. This result qualifies neither an instrument, real chronology nor a scientific submission.
