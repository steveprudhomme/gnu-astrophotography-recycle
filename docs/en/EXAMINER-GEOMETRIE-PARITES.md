# Examine declared parity geometry

[Version française](../EXAMINER-GEOMETRIE-PARITES.md).

**Goal.** Read available geometry information without loading a pixel array or changing an image.
The [T1-S2D-5 plan](../../ROADMAP.en.md#t1-s2d-5--examine-the-declared-geometry-of-parity-groups) retains the existing reader, sources and criteria.
The version remains `0.17.0-alpha.10`, written `0.17.0a10` for Python.
Examples and the grid on this page are entirely synthetic.
Real headers, results and paths remain private.

Imagine a squared notebook: cells alternate by row and column.
Numbering these cells makes four groups.
A group name does not yet measure the light it receives.
The pathway is for beginners, from age 10 with help preparing tools.
This goal is not a child trial or verified school level.

## 1. Distinguish group, declaration and physical response

| Term | Meaning in this guide |
|---|---|
| Index | Number used to locate a row or column |
| Even | Index divisible by two: `0`, `2`, `4`… |
| Odd | Other integer index: `1`, `3`, `5`… |
| Parity | Group defined by the even or odd state of both indices |
| Origin | Position chosen to start indices at zero |
| Offset | Difference between that origin and the declared pattern’s start |
| Header | Information stored with pixels in a FITS file |
| HDU | FITS unit with its own header and data |
| Card | Header entry with a keyword, value and sometimes a comment |
| Hash | Code calculated from file bytes to check their preservation |
| Bayer pattern | Declaration of the arrangement of colour filters in a mosaic |
| Physical response | How a device actually receives and transforms light |

Indices start at `0` here.
Pair `(row modulo 2, column modulo 2)` describes the four groups.
Modulo `2` means the remainder after division by two: `0` for even, `1` for odd.
The code uses array coordinate `y` for row and `x` for column.
This index convention establishes no sensor or sky orientation.

![Entirely fictional four-row and four-column grid: parity pairs repeat from the drawing’s chosen origin](../images/parites-geometrie.svg)

**Read without the image.** The grid chooses a top-left origin, with columns rightward and rows downward.
Its groups are `(0,0)`, `(0,1)`, `(1,0)` and `(1,1)`.
Row `0` alternates `(0,0)` and `(0,1)`; row `1` alternates `(1,0)` and `(1,1)`.
Rows `2` and `3` repeat those groups.
Each cell also states its indices; colour supplements these labels.
Directions belong to the fictional drawing; no real FITS establishes them here.

## 2. Read keywords without filling unknowns

| Information | What it can describe | What it cannot establish alone |
|---|---|---|
| `BAYERPAT` | Letters in the declared pattern | Measured physical response or complete origin |
| `XBAYROFF`, `YBAYROFF` | Declared pattern offsets | Zero offset when the value is missing |
| `ROWORDER` | Declared row-order convention | Content of a key omitted by the summary |
| `dimensions_fits_order` | Dimensions recorded in FITS order | Physical orientation or astrometric validity |

Siril documentation distinguishes display orientation from data modification.
It describes `ROWORDER` and offsets `XBAYROFF`/`YBAYROFF`. [Read the Siril reference](https://siril.readthedocs.io/en/stable/file-formats/FITS.html#retrieving-the-bayer-matrix).
This reading requires no pixel flip, demosaicing or other pixel transformation.
Demosaicing reconstructs a colour image from a mosaic; this diagnostic does not perform it.

Letter `R`, `G` or `B` retains the meaning of the declaration being read.
It does not measure a cell’s spectral sensitivity.
Spectral means the relationship to different wavelengths of light here.
A colour correspondence remains conditional when origin, direction or offset is not established.
A missing or unspecified value stays unknown; it does not become `0`.

## 3. Know the reader’s scope

The existing `gar.inventory.inspect_file` reader opens a file read-only.
It calculates a hash and records structure and headers without accessing the `.data` array.
Calculating the hash reads all bytes, including the area that contains pixels.
Reading these bytes for their hash does not decode them into an image.

The `metadata` summary contains only keywords supported by the reader.
The `raw_cards` list is filtered too; it is not a complete header.
This reader covers `BAYERPAT`, `XBAYROFF` and `YBAYROFF`.
`ROWORDER` is not in its current list.
An omitted key cannot establish that it is absent from the FITS.
Read each HDU’s own summary; do not borrow another HDU’s cards.

Field `pixels_loaded=false` is a declaration from the command.
A separate dynamic check of `inspect_file` verifies that no decoder call occurs.
This separate check does not put the entire CLI command under the same guards.
Neither this field nor an identical hash demonstrates physical calibration.

## 4. Repeat the synthetic example’s inventory

**Prerequisites.** Prepare the environment with [INSTALL](../../INSTALL.en.md).
The [chapter 72](TUTORIEL.md#72-try-a-larger-starting-width) synthetic workshop provides eight files in `local/etoiles-prf-large-demo/inputs/copies`.
Its earlier creation has its own operations; the reading described here stays separate.
Open PowerShell at the project root.
Choose an unused output folder outside those files’ directory.
Do not replace that synthetic folder with a personal archive for this exercise.

1. Inventory only the prepared synthetic folder.

```powershell
.\.venv\Scripts\gar.exe inventory local/etoiles-prf-large-demo/inputs/copies --output local/parites-geometrie-inventaire
$LASTEXITCODE
```

**Check.** The executed command returns `0` and creates `manifest.json` in the output.
It counts eight synthetic files and eight HDUs; this count does not describe real archives.
The coordinator reuses prepared dependencies; no fresh Windows installation is demonstrated.
The attempt uses a modified working checkout, marked `working_tree_dirty=true`, with reader and contract sources frozen.
It is not a reproduction from a clean export.
The public command does not reproduce every private guard of the targeted diagnostic.

2. Read this manifest’s states.

```powershell
$inventaire = Get-Content .\local\parites-geometrie-inventaire\manifest.json -Raw | ConvertFrom-Json
$inventaire | Select-Object program_version, read_mode, pixels_loaded | ConvertTo-Json
$inventaire.summary | Select-Object files, hdus, duplicates | ConvertTo-Json
```

**Check.** The program reports `0.17.0a10`, mode `readonly` and `pixels_loaded=false`.
The example retains `files=8`, `hdus=8` and `duplicates=0`.
Code `0` completes the inventory; it does not qualify pixel measurements.
Refusals, warnings and changed files retain their states in the manifest.

3. Read the first synthetic HDU’s summary.

```powershell
$hdu = $inventaire.files[0].hdus[0]
$hdu.dimensions_fits_order
$hdu.metadata | Select-Object BAYERPAT, XBAYROFF, YBAYROFF | ConvertTo-Json
```

| Field in this synthetic HDU | Observed value |
|---|---|
| `dimensions_fits_order` | `512`, `512` |
| `BAYERPAT` | `RGGB` |
| `XBAYROFF` | `null` |
| `YBAYROFF` | `null` |

`null` is the JSON value indicating that the summary supplies no offset value here.
It does not mean a measured zero offset.
For another file, identify the relevant HDU before using its index.

4. Check whether the summary exposes `ROWORDER`.

```powershell
$hdu.metadata.PSObject.Properties.Name -contains 'ROWORDER'
```

**Check.** This example returns `False` because the reader does not include that keyword.
This result does not establish that the complete header lacks the card.
Complete real captures remain private; their hash must link them to the same file.

## 5. Troubleshoot by symptom

| Symptom | Action and result to check |
|---|---|
| Output already exists | Retain the attempt; choose a new output |
| Offset is `null` | Retain the unknown; do not replace it with zero |
| Key is not exposed | Read the reader’s scope before concluding absence |
| Multiple HDUs | Identify the relevant unit; retain its own cards |
| Different hash | Retain the incident; do not interpret the association |
| Pattern declared but origin unknown | Retain a conditional interpretation |
| Colour letters available | Separate those names from demonstrated physical response |

Inventory performs no new stellar fit and changes no earlier result.
It confirms neither an atmospheric cause, defective sensor nor software error.
No motion, UTC-clock or astrometric measurement is qualified here.
New real views and measurements remain private; milestone `T1` stays open.

**Short check.** Does a missing `XBAYROFF` value let you write `0`? Answer: no.
Retain the unknown and state the additional evidence needed.
Plain-language and accessibility goals are not certification or a beginner trial.

## 6. Find the reference and protocol

Siril Developers. (n.d.). *FITS — Siril 1.4.4 documentation*. Retrieved 14 December 2026, from [Bayer-matrix retrieval](https://siril.readthedocs.io/en/stable/file-formats/FITS.html#retrieving-the-bayer-matrix).

The reference’s versions and limits stay separate from code executed in this project.
The [diagnostic plan](../../ROADMAP.en.md#t1-s2d-5--examine-the-declared-geometry-of-parity-groups) fixes its inputs, guards and limits.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
