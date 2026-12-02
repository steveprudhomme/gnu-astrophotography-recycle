# Synthetic moving-object prototype — contract 1.0

[Version française](../CONTRAT-MOBILES-SYNTHETIQUES.md).

`gar moving-synthetic` is an experimental test bench for **declared synthetic**, single-plane images already in a common coordinate system. Times are invented relative seconds. This command performs no real registration, Bayer processing, sky-catalogue query, clock correction or scientific export. To begin without technical knowledge, follow the [illustrated guide](DEMARRER-DE-ZERO.md).

The [batch 16 Seestar pilot](PILOTE-MOBILES-SEESTAR.md) is a separate recipe for verified real copies. It reuses mathematical functions without changing this contract. Never add a synthetic marker to an observation to make `gar moving-synthetic` accept it.

## Inputs and safeguards

```powershell
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\python.exe -m gar moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

All inputs and outputs must stay in `local/`, without links or junctions, with a new destination. Paths outside this area are rejected before probing. The 1.0 manifest declares `synthetic: true`, `time_kind: fictitious_relative_seconds` and distinct sequences with `local_copy`, SHA-256 and increasing times. Each FITS must contain `GARSYNTH = T` and a `SYNCTIME` matching the manifest. These markers do not prove the origin of an arbitrarily relabelled real file; they limit this prototype's declared scope.

Resource limits: at most 64 sequences, 5 to 64 images per sequence, 2D images with at most 1 048 576 pixels, 500 selected detections per image and 100 000 hypotheses. Exceeding a limit stops the analysis instead of silently truncating the result. Constant dimensions within each sequence and distinct image paths are required. Files are opened read-only, all input hashes are checked before/after, and there is no network or USB access. No FITS is modified or resampled.

## Preregistered algorithm

Prior plan `a072ff1`, 17 November 2026. DAO detection at 5 robust standard deviations, initial FWHM 3 pixels, separation 5 pixels, margin 8 pixels, excluding nonfinite values or values ≥65 000 ADU. A source found within 2 pixels in at least half the images is removed as stationary. This filter can also remove slow moving objects or objects blended with a star; this risk is part of the sensitivity results.

Detection pairs from images one or two steps apart create straight-line hypotheses, with speeds from 0.1 to 1.5 pixels per synthetic second. Nearest-neighbour association within 1.5 pixels, at most one detection per image; at least five images and synthetic time coverage of 40 s. A first linear fit is followed by reassociation, then a final fit. Conditions: RMS ≤0.75 pixel and P95 ≤1.5 pixels. Candidates sharing at least three image/detection identities are deduplicated deterministically, favouring count, then RMS.

The radius and filters select observable associations; they do not make the result free of confusion. Crossing, accelerated or very slow trajectories, long streaks or coherent defects can fail or produce false candidates. Images are assumed to share a common coordinate system, and no correction for positioning defects is fitted here. Speeds are pixel coordinates over synthetic times, not measured sky speeds.

## Separate truth and evaluation

The truth contains injected positions and velocities, visibility in each image, distinct identifiers and the corresponding manifest's hash. Its file is hashed before processing, but its coordinates are read **after all candidates are frozen**; no truth is passed to detection or association. Tests check that changing the truth changes the assessment without modifying candidates.

A one-to-one match associates a candidate with an injection over at least five shared visible positions, with position-error RMS ≤1 pixel and velocity-vector error ≤0.05 pixel/s. Unmatched injections are missed; unmatched candidates are false candidates. The report preserves position and velocity errors, recall, missed objects, false candidates and rates per image, megapixel-image and synthetic hour. The last rate uses the interval between the first and last samples, not a real exposure duration.

The three seeds 17, 23, 41 and six scenarios form 18 sequences of eight 256×256 images spaced by 10 synthetic s: nominal (two isolated bright moving objects), a control without moving objects but with hot pixels/independent flashes/a transient streak, an object missing from two images, a faint object and a very slow object, blending near a star and a shared positioning defect up to 0.35 pixel. Gaussian background 100 ADU, noise sigma 2, PSF sigma 1.3 pixels. Nominal cases are isolated by construction; no exhaustive sensor realism is claimed. No Bayer processing, calibrated photon noise, intra-exposure streak or complete uncertainty budget.

Main criteria fixed before measurement: recover the six nominal and three intermittent injections, zero false candidates in the three controls, position P95 ≤0.75 pixel and maximum velocity-vector error ≤0.03 pixel/s for recovered objects in these cases. The suite must be complete to support this verdict. Faint/slow, blending and positioning-defect scenarios are descriptive; the main verdict neither removes them nor turns them into a guarantee.

## Results of this batch and limits

On the published suite: 6/6 nominal and 3/3 intermittent objects recovered, zero false candidates in the controls; main P95 around 0.075 pixel, maximum velocity-vector error around 0.0012 pixel/s of synthetic time. Overall, 16/21 injections are recovered; five are missed in the faint/slow scenario. The controls do not prove a universal zero false-positive rate, and three seeds are not an exhaustive sensitivity calibration.

The first control generator placed its distinct flashes along a line; it was corrected to use independent positions. Initial outputs were retained locally, and the reported evaluation uses the corrected suite with the same thresholds. No parameter was changed to improve the apparent result.

## Outputs and images

`moving.json`, `candidates.csv`, `moving.svg` and `report.md` describe candidates and evaluation. The CSV protects sequence identifiers that could be interpreted as formulas. Codes: 0 if the complete suite's criteria are met; 2 if the produced report does not meet them or uses a subset; 1 if analysis is impossible. A write error can leave an incomplete folder; resolve the cause, then choose a new output.

PNG and GIF figures are optional, using the tools in `requirements/figures-tested.txt`:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/figures-tested.txt
.\.venv\Scripts\python.exe examples/plot_moving_demo.py local/demo-mobiles-input/manifest.json local/demo-mobiles-report/moving.json local/demo-mobiles-figures
```

Plotting reads synthetic pixels and frozen candidates; it produces a summary, image and eight-frame GIF without modifying inputs. The figure generator checks the manifest match and hashes of the illustrated images. Public images state their synthetic nature; no screenshot is fabricated. `clock_qualified`, `real_data_performance_validated` and `scientific_submission_certified` remain false.

Libraries used: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html), [SciPy, one-to-one matching](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html). Filter, trajectory and criterion choices belong to this project prototype.

## Additional experiment on limits

The [limits batch](LIMITES-DETECTEUR.md), published plan `6f3e6c5`, reuses this unchanged engine on 120 synthetic sequences and five new seeds. The four batches do not meet the definition of the complete initial suite: both native verdicts remain false, and the separate aggregation is descriptive. Unaligned cases are out-of-domain stress cases, without registration being run; stars carried along by the field can become false candidates. The initial contract and its thresholds remain unchanged. The [learning guide](DEMARRER-DE-ZERO.md#13-bis-mission-find-the-search-tools-limits) explains the difference with images and a GIF.

The [registration then search batch](RECALAGE-MOBILES-SYNTHETIQUES.md), published plan `286af43`, connects existing functions in a separate recipe without changing `moving.py` or its parameters. The same detections are searched before/after a rigid coordinate transformation, without resampling FITS. Truth is read only after models and candidates; a rejected sequence has no available after assessment. The exploratory criteria of this experiment are still not all met and do not replace this contract's initial-suite verdict.

The [spatial comparison](CONTROLES-SPATIAUX.md) also preserves this detector and the registration criteria. Only the experimental partition of controls is new; truths are read after all models/candidates from both methods. Success on this synthetic set does not permit sending relabelled real observations to these commands; the [Seestar pilot](PASSAGE-AUX-IMAGES-SEESTAR.md) requires an explicit route suited to real data.
