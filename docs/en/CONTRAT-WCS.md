# WCS diagnostic 1.0 — observed parameters, no certification

[Version française](../CONTRAT-WCS.md).

`gar wcs` consumes a local inventory manifest 1.0. It does not reopen FITS or read any pixel. Outputs must remain in a new local folder, outside archives and external storage. Manifest SHA-256 hash, source run, program version and commit are preserved.

## Collection scope

The manifest contains some primary axes, references and CD coefficients. It does not systematically preserve `CUNIT`, PC matrices and `CDELT`, reference frame, SIP coefficients, distortion tables or alternative WCS versions. **Not collected does not mean absent from FITS.** A consistent CD declaration is therefore insufficient to reconstruct a faithful celestial transformation.

The program fills no matrix with defaults. Another parameterization may be valid even if this diagnostic does not handle it. Missing observed primary fields call for examining the complete header before concluding plate solving is necessary. Pointing RA/DEC values alone are not treated as WCS.

## Checks

- All HDUs are counted; empty primaries and tables are identified without being mistaken for images. Non-`ok` files and copies sharing a `frame_id` have distinct statuses.
- For an image with at least two dimensions, check both primary axes. The supported subset uses an RA/DEC pair, in either order, with matching projection names. Projections outside the module's set are flagged, not declared universally illegal.
- Check presence and finite numerical type of `CRPIX1/2`, `CRVAL1/2` and all four coefficients `CD1_1`, `CD1_2`, `CD2_1`, `CD2_2`. An incomplete declaration stays incomplete, without assumed reconstruction.
- A reference pixel outside the pixel-centre range is informative, not inherently invalid. FITS coordinates are used, with centres starting at 1.
- If declination unit is actually present in metadata and recognized (`deg`, `rad`, `arcmin`, `arcsec`), check its range. Without a collected unit, no angular check assuming degrees is performed.
- Evaluate singularity and conditioning of the CD block in its raw numerical units. Threshold `--max-condition`, default `1e8`, is a configurable numerical check, not astrometric accuracy. Extreme numerical limitations are reported without confusing them with proof of exact mathematical singularity.
- A SIP declaration is reported as uncollected distortion context; it is not removed to fabricate a simplified solution.

Category `linear_block_consistent_context_incomplete` means only that limited numerical checks passed. It asserts neither correct angular scale, correct orientation nor agreement with stars. Statuses and missing details appear in JSON; categories are exclusive and their counts sum to inventoried HDUs.

## Outputs and conclusion

| Product | Contents |
|---|---|
| `wcs.json` | Reference: provenance, parameters, every HDU, reasons, observed fields and indicative next action |
| `wcs.csv` | Viewing format, text protected against spreadsheet formulas |
| `wcs.svg` | Exclusive-category counts |
| `report.md` | Summary, illustration and limits |

`celestial_transform_reconstructed` and `wcs_validated` remain `false`. Accuracy and catalogue residuals remain `null`. `scientific_position_export_allowed` remains `false`. No solver, catalogue or network service is called, and no stack WCS is transferred to frames.

Code `1`: manifest, parameter, destination or writing error. Code **`2`**: diagnostic produced, without astrometric qualification. This version does not return a certification code `0`. A partially written folder may remain after an error during report production; rerun into a new destination.

## References and remaining work

The [FITS standard 4.0, section 8](https://fits.gsfc.nasa.gov/standard40/fits_standard40aa-le.pdf) describes WCS coordinates. Astropy's [validation documentation](https://docs.astropy.org/en/stable/wcs/validation.html) and [WCS documentation](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html) distinguish available checks and transformations. This module does not reconstruct Astropy WCS from partial fields: it prevents implicit values from making collection appear complete.

The next scientific step will require complete context, local working images and comparison of star positions with an independent catalogue, including residuals and uncertainties. This needs a separate plan; no additional USB-drive collection is performed here.
