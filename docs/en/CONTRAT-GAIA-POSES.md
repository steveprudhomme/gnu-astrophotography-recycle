# Gaia frame comparison — contract 1.0

[Version française](../CONTRAT-GAIA-POSES.md).

`gar gaia-frames` compares detections held out before registration with local-catalogue references. Models from `gar register` are **frozen**: no fitting, plate solving, bias correction or clipping after matching. The check concerns coordinates from composition frame → reference pixels → celestial WCS with SIP.

## Inputs and preservation

Three explicit inputs, all under `local/`: `workset.json`, `registration.json` and CSV catalogue. A `provenance.json` containing catalogue hash `sha256` is required beside it. Gaia columns and units follow the [astrometric contract](CONTRAT-ASTROMETRIE.md); identifiers must be nonempty and unique. A catalogue of 20 000 rows or more is rejected as potentially truncated. No implicit download.

Registration report must have schema 1.0, match the workset's SHA-256 exactly and preserve expected detection parameters. Frame/reference indices must be distinct and valid. Copy hashes are compared with workset and registration hashes before/after. The program reads only `local_copy`, never historical source paths. Paths outside `local/` are rejected before probing; links and junctions are forbidden.

Detection is reproduced on reference and frames, without new fitting. Selections, shapes, recorded match coordinates, residuals and held-out partition are checked. Partition must reproduce registration-batch permutation (seed `20261116`, quarter rounded down held out before fitting). Matrix must be a proper rotation, without scale or reflection. Serialized WCS must be that of the reference copy. A detector/order change or inconsistent model requires separate analysis; it is not silently corrected.

All input files — selected copies, workset, model, catalogue and provenance — are hashed before/after. No FITS or previous report is rewritten. A frame with refused registration remains failed in the report; provenance or integrity inconsistency stops analysis.

## Main sample and references

The main sample includes **all held-out detections** within useful overlap, including those unmatched in the stack. Its Gaia-match count may therefore exceed the previous frame/stack check. Fitting stars never contribute to its verdict. Reference and frame must contain points with a margin of 10 native pixels; catalogue is projected onto reference, then returned to frame through inverse rotation/translation.

Reference selection is shared with `gar astrometry`: G between 9 and 17.5, RUWE <1.4, finite positions and proper motions, nearest neighbour at least 16″ away. Proper motions are propagated to TCB noon of each frame's declared calendar date. This is an approximate epoch, **not time qualification**. Distance, radial velocity and parallax are not combined in a complete budget; warnings are preserved.

Matches are nearest, mutual and unique within a radius of 8″. East/North residuals run from reference to measured position, in ICRS; no mean is subtracted. Detections outside overlap and unmatched detections are counted separately. No post-match removal hides a large residual, but initial radius selects observable errors and may favour chance matches if model is wrong.

## Preregistered criteria

Plan **`93c13cb`**, recorded before code and real measurement, separately requires for each frame:

- at least **20 held-out Gaia matches**;
- median tangential deviation ≤2″ and percentile 95 ≤4″;
- at least six occupied cells on a 3×3 frame grid, and all four quadrants.

Minimum 20 suits the held-out quarter, distinct from 30 references required for the stack check. No threshold lowered after measurement. Read counts, coverage and errors together; a small well-matched subset does not qualify the whole field.

The report calculates median, P95, radial RMS, East/North bias and exploratory 95 % bootstrap interval for the median (500 draws, seed `20261116`). This is a conditional statistic of the matched sample, not absolute uncertainty of each star. Median/P95 use tangential-residual norm; exact spherical separation is also preserved in matches.

A second `all_diagnostic` report uses all eligible detections, including fitting stars, with its own mutual matching. It carries no verdict and never replaces held-out checks. References shared by two frames' checks are listed; no shared result is treated as multiple independent measurements to reduce uncertainty.

## Permitted conclusion and limits

Success means **empirical compatibility of composed positions with selected Gaia references**, according to these exploratory criteria. Held-out stars did not participate in current registration; possible participation in stack construction or its initial solver is unknown. Reference, images and catalogue may share errors or sources. Gaia comparison alone therefore does not demonstrate statistical independence.

Reference error, colours/Bayer, PSF, centroids, differential distortions, covariances, parallax, perspective and correlations are not combined in a complete absolute budget. Biases between frames do not measure an object's motion. `absolute_error_budget_complete`, `reference_independence_established`, `clock_qualified` and `scientific_submission_certified` remain false. No speed or MPC submission is produced.

## Command and products

```powershell
.\.venv\Scripts\python.exe -m gar gaia-frames ".\local\lot\workset.json" --registration ".\local\recalage-01\registration.json" --catalog ".\local\references\catalog.csv" --output ".\local\gaia-poses-01"
```

Output must be new. Products: `gaia-frames.json` (main and secondary results, criteria, selections, hashes, provenance and versions), `matches.csv` (labels `control` or `all_diagnostic`, not additive), `gaia-frames.svg` and `report.md`. Identifiers that could be interpreted as spreadsheet formulas are protected in CSV. JSON preserves original text.

Codes: `0` if all frames satisfy main criteria; `2` if produced report contains a failure; `1` if analysis impossible, inconsistent input or writing error. A partial directory after error is not a complete report; resolve the problem and choose a new output. Real products and catalogue provenance may reveal observed field: **everything remains private under `local/`**.

Primary references: [Astropy — proper motions](https://docs.astropy.org/en/stable/coordinates/apply_space_motion.html), [matching and offsets](https://docs.astropy.org/en/stable/coordinates/matchsep.html), [WCS](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html). Thresholds and suitability decisions belong to this project, without equivalence to instrumental or MPC certification standards. Software is tested with Astropy 7.2.0; `stable` pages may describe a later version.
