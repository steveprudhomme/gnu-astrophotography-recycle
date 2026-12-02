# Register positions, then search for moving objects — synthetic test

[Version française](../RECALAGE-MOBILES-SYNTHETIQUES.md).

Plan **[`286af43`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/286af43976e85140a663e1019779731c40153262)** was committed, published and verified on GitHub before coding batch 13. This recipe connects existing [moving-object](CONTRAT-MOBILES-SYNTHETIQUES.md) and [registration](CONTRAT-RECALAGE.md) functions, **without changing their engines or thresholds**. The application remains 0.10.0a1, with new examples and tests. No FITS pixel is resampled or rewritten; no USB drive is consulted.

**Result: overall exploratory criteria are not all met.** Fifteen of twenty main sequences are usable after registration, and their fifteen objects are recovered without false candidates. The other five sequences are blocked by insufficient check-star coverage; they are not counted as successes. This incomplete result is preserved without relaxing criteria.

## Set fixed before testing

The five new seeds are **607, 701, 809, 907, 1009**. Each condition reuses the same stars and noise per seed: paired comparisons, without statistical independence across all cells. This is not validation by another team or on real observations.

Eight single-plane 256×256 images per sequence, synthetic times 0, 10, …, 70 s, background 100 ADU, Gaussian noise sigma 2, Gaussian sources sigma 1.3 pixels. The 80 stars have peaks between 500 and 1 500 ADU, initial centres between 25 and 231, minimum separation 10 pixels and clearance 14 pixels around the object's path. The object has peak 120 ADU and follows `(50 + 0,5t ; 85 + 0,2t)` before the shared field transformation. Controls have no moving object; the negative control has only 12 stars. The model represents neither Bayer processing, calibrations, calibrated photon noise nor streaking during a real exposure.

| Condition, five repetitions each | Synthetic horizontal drift | Total rotation around (127.5; 127.5) | Role |
|---|---:|---:|---|
| Aligned | 0 | 0 | Main |
| Drift | 0.15 pixel/s | 0 | Main |
| Rotation | 0 | 2 degrees | Main |
| Combined | 0.15 pixel/s | 2 degrees | Main |
| Stronger rotation | 0 | 8 degrees | Descriptive |
| No moving object, drift | 0.15 pixel/s | 0 | Control |
| No moving object, combined | 0.15 pixel/s | 2 degrees | Control |
| Twelve stars and moving object | 0.15 pixel/s | 2 degrees | Expected rejection |

This gives **40 sequences, 320 images and 30 moving-object injections**. Exact centres are rotated, then translated during generation. No set is sorted afterwards to retain favourable seeds.

## Chain actually run

1. Measure native detections once with `moving.detect_sources` in each image.
2. **Before** branch: remove stationary sources, then search trajectories with frozen functions.
3. Take measured stars in the first image as the common reference, without catalogue or WCS. This image has an identity reference transformation; this is not registration fitted and validated against itself.
4. For the next seven images, call `registration.detect` and `register_points`. The module separates a quarter of each frame's detections before hypotheses and fitting. Controls are held out **per frame**; their identities do not form a fixed independent stellar group across the entire series. The shared measured reference introduces correlated errors. Stellar detection uses its usual 2×2 averages; it is distinct from native moving-object detection and does not modify FITS.
5. If the seven models are accepted, apply their rotations/translations to the **same native positions**. Keep the overlap domain in the reference, with an 8-pixel margin; preserve the number of excluded points. Then use the same stationary filter and trajectory search.
6. If even one frame is rejected, the entire sequence's after branch is **unavailable**. No identity or exact-transformation substitution, no quiet frame removal.
7. After all models and candidates from the 40 sequences are frozen, read truth for one-to-one evaluation. Transformed raw positions serve before; initial positions in the reference coordinate system serve after. The raw truth's linear slope accounts for its possible curvature under rotation. Exact models serve only the final geometric diagnosis, never fitting.

Stellar lists are not cleaned of moving objects using truth. An object can appear among these detections: associations, their radius and controls remain those of the existing algorithm. The experiment does not demonstrate perfect separation of stars and moving objects.

## Freeze, safeguards and provenance

SHA-256 hashes of UTF-8 text with LF line endings, checked before/after:

| Source | Hash |
|---|---|
| `src/gar/registration.py` | `23828292730f324a4a06ba5b247187fd21aa1eeb01bd8e4dfda90c46d3d709da` |
| `src/gar/moving.py` | `f492032e0188310484faaf372db4c96597fd7910ecd3821629edb8365f27be67` |
| `src/gar/moving_reports.py` | `b3b543591ad7cbe35dd0c08a92a8aee67b89888a1488f6b80fdbb354a0b6be0c` |

The same dependencies are reused. Hashes of images, manifest, truth and candidate reports, library versions, recipe and Git revision are recorded. Truth is hashed initially, but its coordinates are read only after freezing. Outputs must be new, under `local/`, without links/junctions; outside paths are rejected before reading. FITS are opened read-only, with no analysis-network queries or external-medium access. Synthetic markers do not prove the origin of an arbitrarily relabelled file; never add them to a real observation to bypass this scope.

## Reproduce and understand code 2

After the [learning installation guide](DEMARRER-DE-ZERO.md), including optional plotting tools, from the project root and with new folders:

```powershell
.\.venv\Scripts\python.exe examples/moving_registration.py make local/recalage-mobiles-entree
.\.venv\Scripts\python.exe examples/moving_registration.py run local/recalage-mobiles-entree/manifest.json local/recalage-mobiles-entree/truth.json local/recalage-mobiles-rapport
.\.venv\Scripts\python.exe examples/plot_moving_registration.py local/recalage-mobiles-entree/manifest.json local/recalage-mobiles-entree/truth.json local/recalage-mobiles-rapport/comparison.json local/recalage-mobiles-figures
```

Allow about 86 MB for FITS alone, plus reports and figures. Completed generation and drawing return 0. **Analysis returns 2 on this set**: the report is complete, but overall criteria are not all met. The final message says `critères exploratoires : False`. You can then read the report and produce figures. Code 1 means the work could not complete; keep the message and partial products, and resume in a new output after resolving the cause.

`comparison.json` contains both branches, models, controls, detections, candidates, position/velocity errors on matched objects, rates per image/megapixel-image/synthetic hour, unavailable blocks, provenance and criteria. `comparison.csv` and `report.md` give counts; a value missing after rejection is not replaced with zero. The forty individual files are models and candidates frozen **before evaluation**; their hashes are preserved in the final report. `progress.json` preserves completed sequences: `complete` means the planned calculation finished, not that criteria are met. An interruption gives `incomplete` and does not fabricate a complete assessment.

## Complete assessment

| Condition | Before: recovered/injected | Before: false candidates, 5 sequences | After available | After: recovered/available injected | After: available false candidates |
|---|---:|---:|---:|---:|---:|
| Aligned | 5/5 | 0 | 4/5 | 4/4 | 0 |
| Drift | 5/5 | 400 | 4/5 | 4/4 | 0 |
| Rotation 2 degrees | 5/5 | 0 | 4/5 | 4/4 | 0 |
| Combined | 5/5 | 395 | 3/5 | 3/3 | 0 |
| Rotation 8 degrees, descriptive | 5/5 | 324 | 5/5 | 5/5 | 0 |
| Drift control | 0/0 | 400 | 5/5 | 0/0 | 0 |
| Combined control | 0/0 | 395 | 5/5 | 0/0 | 0 |
| Twelve stars | 5/5 | 60 | 0/5 | Unavailable | Unavailable |

![Usable and blocked sequences, without erasing rejections](../images/recalage-mobiles-disponibilite.png)

*Graph calculated from synthetic data. An after result of 4/4 on four available sequences does not become 5/5 success for the complete condition. Controls with 0/0 have undefined recall.*

The five main rejections are `aligned-s907`, `drift-s907`, `rotation-s907`, `combined-s809`, `combined-s907`. In each affected model, matched controls cover three quadrants instead of the required four, despite residuals below thresholds. The five negative cases are rejected for insufficient counts: nine fitting matches and three controls, against twenty and ten required. These rejections stay in results.

![Measured example with controls in only three quadrants](../images/recalage-mobiles-refus.png)

*First main rejection in manifest order: image 3/8 of aligned sequence 907. Blue: fitting stars; orange: matched controls. The shaded area contains no matched control. This annotates actually generated synthetic pixels, not a screenshot.*

### Compare the same sequences

A useful comparison keeps the **same subset on both sides**. Among sequences available after registration:

| Condition | Comparable sequences | False candidates before → after | Moving objects before → after |
|---|---:|---:|---:|
| Aligned | 4/5 | 0 → 0 | 4/4 → 4/4 |
| Drift | 4/5 | 320 → 0 | 4/4 → 4/4 |
| Rotation 2 degrees | 4/5 | 0 → 0 | 4/4 → 4/4 |
| Combined | 3/5 | 237 → 0 | 3/3 → 3/3 |
| Rotation 8 degrees | 5/5 | 324 → 0 | 5/5 → 5/5 |
| Drift control | 5/5 | 400 → 0 | No injected moving object |
| Combined control | 5/5 | 395 → 0 | No injected moving object |
| Twelve stars | 0/5 | Unavailable | Unavailable |

![Comparison restricted to sequences available on both sides](../images/recalage-mobiles-comparaison.png)

The seven comparable main drift/combined sequences go from **557 to zero false candidates**, retaining seven moving objects. **Overall reduction across the ten planned sequences remains undefined**, since three after branches are unavailable; the before total for these ten sequences is 795. Do not announce “795 → 0” or an overall rate of 100%. Availability depends on control selection: this subset is not an independent random population. Descriptive success at 8 degrees does not prove that greater rotation improves registration.

### Fixed criteria and verdict

| Plan criterion | Result |
|---|---|
| 20 main sequences with seven accepted models | No: 15/20 |
| 20 main objects recovered after | Not demonstrated: 15 recovered in the 15 available, five unavailable |
| Zero false candidates after on the 20 main sequences | Not demonstrated across the whole set; zero in the 15 available |
| Position P95 ≤0.3 pixel on main matched objects | Yes: about 0.0761 pixel |
| Maximum velocity-vector error ≤0.02 pixel/s | Yes: about 0.000895 pixel/s of synthetic time |
| Ten controls accepted without candidates after | Yes |
| Five negative controls blocked | Yes |
| Overall reduction ≥90% on main drift/combined sequences | Not demonstrated: reduction undefined |

Numerical errors are conditional on available matches; they describe neither blocked branches nor an absolute sky-coordinate budget. These are project criteria, without instrumental certification or a submission standard.

## Read the animation without confusing pixels and coordinates

![Raw and registered positions overlaid on the same fixed reference background](../images/recalage-mobiles-animation.gif)

The plan fixes example `combined-s607`: 79 false candidates before, zero after, moving object retained. **The background stays the first image's pixels in both panels.** Measured positions change over the eight images; this GIF is not a series of resampled FITS. Grey: detections; orange: false candidates; blue: matched candidate; green: known answer added to drawing after searching. The full assessment and other seeds' rejections remain published alongside this accepted example.

## Checks and next steps

Tests cover transformations and overlap, rejection without identity fallback, a single native measurement, separated controls, pixel integrity, prohibited network, truth only after all candidates, interrupted campaigns, paired counts and unmet criteria. A first P95 test case changed only 5% of errors and therefore did not force the percentile above threshold; the test example was corrected, **without changing the criterion or experimental results**. Labels interfering with readability in first figures were moved; no dataset was adjusted to improve its assessment.

The **17 new cases** and existing suite pass, totalling **277 software tests in 26.55 seconds** during this batch's check. They do not constitute astrometric, photometric or timing qualification of Seestar. Learning commands, regenerated sets, measurements and figures are reproduced from committed code before publication; verification reports stay under `local/`.

Final verification starts from commit **`6235af5`**, without tracked changes and in the same environment: **30 learning commands** finish with expected codes, including 2 for this analysis. The **320 regenerated images** have the same hashes; the **40 frozen reports**, models and evaluated candidates are identical. Explicit paired counts in the final assessment are reconciled with these same measured sequences. The **four PNGs and GIF** are identical to public illustrations; the GIF contains eight frames, with visual inspection at the beginning, middle and end. Final-report provenance changes with the clean commit, without artificially improving the verdict: five main sequences remain blocked, and overall criteria remain false. This is not a fresh Windows installation or independent validation.

The next identified problem is spatial-control availability: study a more evenly distributed selection of controls with a new protocol and new set before any change. Genuinely held-out controls and coverage requirements must be preserved; rejected models cannot simply be declared acceptable because residuals are small. Faint/slow limits, real time, calibrations and the sky-coordinate budget remain open.

This follow-up is documented in [spatial-controls batch 14](CONTROLES-SPATIAUX.md): new recipe, new sets and paired comparison without changing this batch 13's frozen sources. Its 15/20 result and code 2 remain preserved. [Preparing the real pilot](PASSAGE-AUX-IMAGES-SEESTAR.md) is the next proposed milestone after this comparison, subject to a suitable local series.

Primary references consulted on 17 November 2026: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html) and [SciPy cKDTree](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.cKDTree.html). Existing algorithms, thresholds and test criteria are documented in project contracts. These sources describe libraries; they do not validate Seestar performance.
