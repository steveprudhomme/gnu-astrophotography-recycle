# Inventory contract 1.0

[Version française](../CONTRAT-INVENTAIRE.md).

The `gar inventory` command reads `.fit`, `.fits`, `.fts` files and their `.gz`/`.fz` variants, regardless of case. Links and junctions are skipped and reported. Non-FITS files are excluded from the manifest; inaccessible folders become explicit incidents.

## Output files

| Product | Contents |
|---|---|
| `manifest.json` | Reference document: schema version, provenance, files, HDUs and incidents |
| `inventory.csv` | One row per HDU; an error row if no HDU is readable; UTF-8 with BOM |
| `report.md` | Counts, usage warnings and associated chart |
| `summary.svg` | HDU categories; copies and extensions are counted |

Reports remain private by default: they may contain site coordinates, dates, paths and instrument information. No file is sent over the Internet.

## Identity and integrity

`sha256` covers **all bytes of the original file**, including compressed FITS. `frame_id = sha256 + ':' + hdu_index` identifies an HDU in that file, with a zero-based index. Two binary copies have the same scientific identifier; their paths remain two separate entries, and `duplicate_of` identifies the first occurrence in path order. Identical pixels re-encoded in different files are not detected as duplicates.

File statuses are `ok`, `warning`, `error` and `changed`. A change in size, modification date or identity during reading marks the file `changed`; its hash becomes unreliable and the file does not participate in duplicate matching. The program does not lock archives or detect every possible concurrent modification: work on an inactive archive. Independent SHA-256 comparison after processing belongs to pilot validation, not an automatic program guarantee.

Hashing requires reading every byte and may take time on a slow disk. Pixel arrays are not loaded, demosaiced or analyzed. Declared sizes are compared with physical size for FITS not wrapped in gzip; Astropy warnings and errors are preserved. This check replaces neither scientific verification nor exhaustive verification of FITS `CHECKSUM`/`DATASUM` checksums.

## HDUs and metadata

Every readable HDU has its index, Astropy class, dimensions in FITS order (`NAXIS1`, `NAXIS2`, etc.), selected metadata and flags. Empty primaries are preserved, as are image or table extensions. Extensions do not automatically inherit primary metadata.

`kind` is `empty_primary`, `image_2d_candidate`, `stacked_candidate`, `image_other` or `table_or_other`. Stack classification uses the name `Stacked_` or `STACKCNT > 1`: this is an indication, not instrumental evidence. A 2D image is not necessarily raw or calibrated. A `BAYERPAT` on an RGB image does not authorize treating it as a native mosaic.

`metadata` contains selected raw values, without unit conversion or correction; `raw_cards` also preserves comments and duplicate cards for these keywords. Absent keywords are `null`. Non-finite values become `null` to keep standard JSON. The entire header is not exported. `EXPTIME` is a declared duration in seconds according to its FITS usage; declared `GAIN` is not converted to electrons per ADU without calibration.

`DATE-OBS` and `TIMESYS` remain as declared. No time zone, start/mid-exposure time or UTC default is applied in this initial inventory. `time_validated` and `wcs_validated` always remain `false`. `wcs_axes_present` indicates only the presence of `CTYPE1` and `CTYPE2`, without interpreting or validating coordinates.

Text that spreadsheets might interpret as formulas is prefixed with an apostrophe in CSV; JSON preserves the original value. CSV is a viewing format; the JSON manifest is the reference for comparisons.

## Provenance and reproducibility

The manifest records a run identifier, UTC times of the **program**, software version, Python/Astropy/NumPy versions and available commit with local-change indication. These execution times are not astronomical frame times. Files and HDUs have stable ordering; run identifiers and dates normally change between launches.

## Exit codes

- `0`: at least one file, without a detected warning or incident; no scientific certification.
- `1`: configuration or report-writing error.
- `2`: erroneous/changed file, warning, skipped link, traversal incident or no FITS found; read the manifest.

An existing output folder or one inside the archives is rejected. If writing fails, a partial report folder may remain: keep the diagnostic and rerun into a new folder. Indicative grouping is a separate command consuming this manifest without changing inventory contract 1.0: see [CONTRAT-SEANCES.md](CONTRAT-SEANCES.md).

The [time](CONTRAT-HORODATAGES.md) and [WCS](CONTRAT-WCS.md) diagnostics also consume this manifest. Collection remains partial: notably, units, distortions and alternative WCS solutions are not all selected. These modules do not invent uncollected fields or certify the clock or celestial geometry.
