# The sixteen real frames from series 3 and 4

[Version française](README.md).

These Seestar S50 observations are supplied by Steve Prud’Homme.
They target the IC 342 field on 20 September 2025 according to header dates.
Each exposure lasts 10 seconds. Each image measures 1080 × 1920 native pixels.
The [manifest.json](manifest.json) file gives original names, dates, sizes and SHA-256 hashes.
The sixteen FITS files occupy **66 447 360 bytes** together.

Short public names run from `S03-01.fit` to `S03-08.fit`, then `S04-01.fit` to `S04-08.fit`.
Renaming copies changes no byte of FITS contents.
Dates are declared by the device; an independent clock has not qualified them.

The stellar reference CSV retains the repository's LF line endings.
Its published hash was corrected after detecting an LF/CRLF difference in the first Windows environment.
Stellar positions and FITS pixels did not change.
The [new reproduction evidence](../../../journal/reproduction-verification.json) compares the CSV with Git-commit bytes.

## Rights and authorization

On 18 November 2026, the provider explicitly authorized publication of these sixteen FITS files and their headers.
This makes their dates, sky coordinates and terrestrial coordinates public, including the site written in the files.
Authorization does not cover his other archives.
Files in this folder created by the project are dedicated to the public domain under **CC0-1.0**.
See the [CC0 legal text](https://creativecommons.org/publicdomain/zero/1.0/legalcode.fr).
Code remains GPL-3.0-or-later. Third-party orbital catalogues do not become CC0.

## What the other files contain

| File | Role | Limit |
|---|---|---|
| `calibration.json` | WCS map linking reference pixels with sky directions | Supplied calibration; complete absolute error not established |
| `reference-stars.csv` | 696 star centres from a reference stack | Centres are supplied; stacked FITS is not published |
| `review-selection.json` | Four lines chosen by eye before the new orbital comparison | Guided reproduction; no blind selection |
| `orbital-provenance.json` | Historical catalogue date, service and hash | Raw catalogue must be obtained from the service |
| `expected-results.json` | Historical answers for final verification | Not used for orbital ranking |

The [detailed tutorial](../../../docs/en/REPRODUIRE-SATELLITES.md) explains each stage.
It recalculates alignments and matches using this supplied calibration.
It does not independently reconstruct the initial astrometric solution from a star catalogue.
Times, exact actual site and orbits remain sources of uncertainty.
