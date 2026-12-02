# Exploratory astrometric comparison 1.0

[Version française](../CONTRAT-ASTROMETRIE.md).

`gar astrometry` reads a batch of verified copies and a local CSV catalogue. All paths must stay within the project's `local/`, without links or junctions. The selected copy is checked by SHA-256 before/after; the external original is never opened. No network service is called during this analysis.

## Prepare the catalogue separately

CSV must contain `source_id`, `ra`, `dec`, `pmra`, `pmdec`, `ref_epoch`, `phot_g_mean_mag` and `ruwe`. Angles are ICRS degrees, proper motions mas/year (`pmra` includes cos(dec)), epoch TCB Julian years. Available errors stay in the source file. The catalogue is private by default: its query may reveal the observed target.

Since version 0.8, reference identifiers must be nonempty and unique; duplicates are rejected. Selection and propagation are shared with the [Gaia frame check](CONTRAT-GAIA-POSES.md), which uses a held-out sample and a minimum of 20 matches, distinct from this 30-match stack check.

For the real trial, a **Gaia DR3 extract from the ESA archive** was acquired after the founder's explicit approval. Only the celestial area was sent, without FITS, complete header or terrestrial position. Query, version and hash are preserved in `provenance.json`, beside CSV. The program checks this hash when that file exists. A catalogue of 20 000 rows or more is rejected in this version to avoid accepting a potentially truncated extract.

The comparison does not implicitly download its catalogue. Identifiers link matches to the original catalogue; catalogue licences and citation obligations remain separate from software GPL. Real data are not redistributed in the repository.

## Parameters fixed before measurement

Detection uses Photutils DAOStarFinder: threshold 8 robust background standard deviations, initial FWHM 3 pixels, margin 10 pixels, separation 8 pixels and exclusion of pixels at least 65 000 ADU. These values suit this 16-bit pilot and are not universal calibration for every FITS. For three-plane images, their arithmetic mean serves only position detection; no RGB order or photometric system is inferred.

References must have G between 9 and 17,5, RUWE <1,4 and finite coordinates/proper motions. They are propagated to an approximate epoch corresponding to TCB noon of the declared calendar date. This qualifies neither actual time zone nor instrumental clock. Calculation omits distance and radial velocity; warnings and limits are preserved. References are limited to inside the field and isolated by 16 arcseconds.

Original WCS with SIP context is used without refitting. Matching is nearest, mutual and unique, within a radius of 8 arcseconds. No offset is subtracted, no new model fitted and no large residual removed after matching. The radius nevertheless selects observable errors: this check is not blind plate solving and demonstrates nothing about unmatched sources.

## Preregistered exploratory criteria

All following criteria are required:

- at least 30 matches;
- median deviation ≤2 arcseconds;
- percentile 95 ≤4 arcseconds;
- at least 6 occupied cells on a 3×3 grid and all four quadrants.

They were fixed in `d349984` before measurement; selection parameters were then recorded in `fe3b1c4`. Any future change must remain a separate documented trial, without silently replacing a failure. These thresholds are not an MPC standard.

## Results and uncertainties

The report measures separations, East/North tangential residuals, mean biases, radial RMS, median, percentile 95 and spatial coverage. A bootstrap of 500 draws with seed `20261116` gives an exploratory 95 % interval for this sample's median. It is **not** absolute uncertainty of every position: spatial dependencies, centroid errors, full Gaia covariance, parallax and perspective are not combined in an exhaustive budget.

An external catalogue does not guarantee stars are statistically independent of those used by the initial solver. This relationship was not established for the real stack. Passing criteria means geometric compatibility on the selected sample, not certification of future moving-object measurements, every field position or a scientific submission. `scientific_submission_certified` and `clock_qualified` remain false.

## Command and products

```powershell
.\.venv\Scripts\python.exe -m gar astrometry ".\local\lot\workset.json" --file-index 1 --catalog ".\local\references\catalog.csv" --output ".\local\controle-01"
```

`--file-index` starts at 1 in the batch list. Outputs must be new: `astrometry.json`, `matches.csv`, `residuals.svg` and `report.md`. JSON preserves criteria, parameters, selections, hashes, environment and result; CSV links every match to the catalogue. Residual maps show no refitting.

Code `0`: exploratory criteria satisfied. Code `2`: calculation produced but criteria unmet. Code `1`: analysis impossible or incorrect input. An error before report production must not be interpreted as a measured scientific failure.

References: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html), [Astropy — proper motions](https://docs.astropy.org/en/stable/coordinates/apply_space_motion.html), [Gaia — astrometric solution](https://arxiv.org/abs/2012.03380). Pilot data come from ESA Gaia Archive and the Gaia DPAC consortium; this repository does not host them.

[Relative registration](CONTRAT-RECALAGE.md) is a separate command: it fits rotation/translation toward a reference, then composes its WCS. It does not turn this no-refitting check into absolute frame certification.
