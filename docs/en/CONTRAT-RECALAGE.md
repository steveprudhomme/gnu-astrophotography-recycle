# Exploratory relative registration 1.0

[Version française](../CONTRAT-RECALAGE.md).

`gar register` uses only copies from a local `workset.json`, a reference and distinct frame indices (numbering starts at 1). Historical source paths are never consulted. Paths outside `local/` are rejected before probing; links and junctions are rejected by checking parents from the root. Copy hashes are verified before/after. No image is resaved, resampled or changed. No network or external storage is needed.

## Detection and fitting

Parameters were fixed in plan `6480df2` before code and real measurement. Averaging 2×2 blocks reduces Bayer response; the three-plane reference is averaged first, without interpreting colour order. A block containing a non-finite value or ≥65 000 ADU is masked. For odd dimensions, the final row/column does not participate in detection. Reduced Photutils centres return to native pixels through `2*x+0,5` (zero origin). The comma is a decimal separator: read this as twice x plus one half. It is mathematical notation, not a Python command. This processing is neither colour calibration nor photometric measurement. Bayer responses and PSFs may bias centroids; synthetic tests do not characterize every real colour.

DAOStarFinder uses a threshold of 5 robust sigmas, FWHM 2 reduced pixels and minimum separation 4 reduced pixels. Native centres are limited to a 10-pixel margin and isolated by 8 pixels. Detections are ranked by decreasing flux; no flux is claimed as a scientific measurement.

Before any triangle search, matching or fitting, one quarter rounded down of each frame's detections is held out for checks: NumPy permutation with seed `20261116`, at least one detection held out. Held-out detections contribute neither to hypotheses, selection score nor final fitting. Reference positions remain frozen; this check does not establish stack independence from frames.

Triangles come from the 80 brightest available detections in each fitting/reference set. Lengths opposite vertices determine matching order. Sides must exceed 20 pixels, differ by more than 3 pixels, and twice the area must exceed 100 square pixels. Search retains the nearest same-orientation triangle, at Euclidean distance ≤2 pixels in three-length space, then at most 1 000 hypotheses ranked by that distance. This cap and ambiguities in regular fields may prevent or distort identification; it is not a universal blind solver.

Each hypothesis is a rotation with determinant +1 and translation: `p_reference = R @ p_pose + t`. Initial score counts fitting neighbours within 3 pixels, with median to break ties. The retained model is refitted by least squares on unique mutual matches within the same radius, at most ten times or until matches stabilize. Free scale, reflection, shear and distortion are forbidden. Checks are matched only after model freezing.

## Criteria and limits

All preregistered criteria are necessary:

- at least 20 fitting matches and 10 check matches;
- median check residual ≤0.75 native pixel and percentile 95 ≤1.5 pixel;
- check stars in at least 6 cells of a 3×3 grid and all four frame quadrants.

The report preserves held-out detections, unmatched counts and all residuals after matching. No large residual is removed after selection to meet criteria. **The 3-pixel radius nevertheless selects observable errors**, including during fitting: residuals beyond that radius do not appear among matches. Cell coverage guarantees neither every pixel, edges nor undetected sources.

Success means exploratory relative registration. No statistical independence from stack construction is demonstrated. Reference errors, correlations, differential distortions, colours, noise and centroid biases are not combined in a complete absolute budget. No absolute angular uncertainty is obtained by arbitrarily combining residuals from two checks.

## Celestial composition

For an accepted frame, JSON preserves its transformation and the reference's frozen celestial WCS, including SIP. This is an **explicit composition of transformations**, not copied FITS WCS. External-table distortions `CPDIS`/`DET2IM` are rejected: their context would not be serialized in this format. SIP serialization and use are tested.

Python function `gar.registration.composed_sky(resultat_pose, x, y)` checks `model_usable` and overlap domain before applying transformation, then WCS. Coordinates are native pixels, zero origin, x then y. The function rejects non-finite values and points outside image/reference. Absolute error is inherited from the reference; composition adds no independent-catalogue validation for every frame. `clock_qualified` and `scientific_submission_certified` remain false. No UTC mid-exposure time or moving-object speed is calculated.

## Command and outputs

```powershell
.\.venv\Scripts\python.exe -m gar register ".\local\lot\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\recalage-01"
```

Destination must be new. Products: `registration.json` (models, parameters, selections, results, SHA-256, versions and revision), `matches.csv` (fitting and check matches), `registration.svg` (per-frame checks), `report.md`. A frame's detection/registration failure is preserved with its reason and does not prevent examining other frames. An unusable reference or integrity error stops the batch. A writing error may leave a partial folder; choose a new output after resolving it, without interpreting that folder as complete.

Codes: `0` if every frame satisfies criteria; `2` if a report is produced but a frame fails; `1` if input, integrity or production is impossible. Real results, serialized headers and field figures remain private in `local/`.

References: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html), [SciPy cKDTree](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.cKDTree.html), [Astropy WCS](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html). Triangle, rigid-model and threshold choices are project decisions, evaluated synthetically; these pages describe libraries used, not instrumental S50 validation.

The separate [gaia-frames](CONTRAT-GAIA-POSES.md) command then checks composed positions against a local catalogue, using already held-out detections and without refitting the model. It verifies reproduction of detections and their partition; times and absolute budget remain unqualified.

The [synthetic registration/moving-object recipe (French)](../RECALAGE-MOBILES-SYNTHETIQUES.md) reuses `detect` and `register_points` without changing this module or criteria. It does not call celestial composition: it transforms native detections into the first image's measured coordinate system. One refused model blocks the sequence's entire after branch. On the planned set, five main sequences are refused for checks in three quadrants, and five negatives for insufficient counts; not all global criteria are satisfied. This does not retroactively change real-pilot conclusions.

The [spatial-check batch (French)](../CONTROLES-SPATIAUX.md), published plan `bbe9776`, adds a research partition in examples, without changing this module or `gar register` behaviour. It holds out checks by quadrant/cell intersections before any fitting, with the same fraction and criteria. On the same new images, main availability 17/20 historical and 20/20 spatial, without false candidates afterward; fifteen negatives remain blocked. Old reports remain unchanged and this comparison qualifies neither Seestar pixels nor times.
