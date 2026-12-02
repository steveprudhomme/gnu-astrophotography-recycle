# Check measurements of four already public frames

[Version française](../CONTROLE-MESURES-PUBLIEES.md).

**Goal.** Understand how to review a guided calculation without changing the historical measurement.
The check concerns noise, optimization status and whether numbers are finite.
It searches for no new object and confirms no identity.
The guide is for beginners aged 10 and up, with help preparing the tools.
No child trial, verified school level or complete accessibility audit is claimed.

Plans `9929b49` and `976543c2fbde812c8cb2013ee1d7796ad1308709` fix the scope before any pixel reading.
In this batch, the coordinator performs the real check after synthetic tests and resource checks.
This guide publishes the method, not new results from the check.

![Historical S03-08 illustration: previously published real excerpt alone above, older guided measurement and orbital prediction overlaid below](../images/satellites/S03-08-comparison.png)

**Read without the image.** The upper part shows the real excerpt published earlier.
The lower part repeats the older measured line as dashes and the older orbital prediction as a solid line.
These overlays belong to the historical study. They do not come from the new numerical check.
The figure is neither a new observation nor a screenshot.
The image complements this explanation; it cannot predict the optimizer's status.

This figure is already published under **CC0-1.0**, according to the [figure notice (French)](../images/satellites/LICENCE.md).
The three historical matches remain plausible and unconfirmed.
`S04-01` remains doubtful and unidentified. Numerical convergence does not confirm an object.

## 1. Understand the words

| Word | Meaning here |
|---|---|
| Frame | One image obtained during an exposure |
| Guided selection | Streaks and starting points already chosen before this check |
| Native pixel | An image cell before reduction; coordinates start at zero |
| Noise | Intensity variations for which the function estimates a value in its calculation |
| Optimizer | A tool that searches for parameters of a line near the starting points |
| Status | Information about the tool's termination, to read with its message |
| Finite value | A number that is neither infinite nor `NaN`; this does not guarantee correctness |
| SHA-256 hash | A code calculated from a file's bytes, useful for comparing contents |
| JSON and CSV | Two file formats for keeping values and descriptions |

A finite coordinate does not guarantee that all calculated signals are finite.
A finite or easily written result does not guarantee successful optimization.
The [synthetic L1 guide](ROBUSTESSE-MESURE-LIGNE.md) explains these distinctions with four invented arrays.
Its synthetic cases do not predict results for the four public frames.

## 2. Prepare only the planned inputs

Open PowerShell at the root of this project copy.
An already prepared `.venv` environment is needed; see [installation](../../INSTALL.en.md).
The tools used are NumPy **2.4.1**, SciPy **1.18.1** and Astropy **7.2.0**.
This batch does not repeat their download or an installation on a fresh computer.
The new file [audit_published_line_measurements.py](../../examples/audit_published_line_measurements.py) must be present.

The check uses only these four local public copies, in this order:

1. `S03-03`.
2. `S03-08`.
3. `S04-01`.
4. `S04-04`.

These frames belong to the [sixteen-FITS public manifest](../../examples/data/seestar-series34/manifest.json).
Starting points remain those of [review-selection.json](../../examples/data/seestar-series34/review-selection.json).
They are not moved after reading results. This is not a blind search.
Starting points may lie outside the frame: they define a line, not pixels actually observed.
Preserve them without bringing them inside the image.
Their coordinates need not be repeated in this guide.

The [public dataset's rights (French)](../../examples/data/seestar-series34/README.md#droits-et-autorisation) limit authorization to those published data.
They do not make the maintainer's other archives public.
The code remains under GPL-3.0-or-later; the figure and authorized data keep their CC0-1.0 dedication.
No new real media are created for this guide.

## 3. Understand checks before calculation

The program checks the manifest, selection, four exact paths, sizes and hashes before pixels.
It rejects links, junctions and incompatible paths. It does not replace a frame with a similar file.
All four headers must declare ordinary 2D images with shape **1920 × 1080** in **height × width** order.
This order describes the array; it does not change the starting points' x/y format.

Reading uses `readonly` and `memmap=False`, one frame at a time.
`readonly` requests opening for reading only.
`memmap=False` means loading does not use an array mapped directly onto the file.
Sources are not rewritten.
The documentation distinguishes these reading options (The Astropy Developers, 2026).
Standard decoding of stored values must be preserved, including `uint`, `BSCALE` and `BZERO`.
Its comparison with `fits.getdata` is checked on synthetic FITS in the installed environment.

The budget counts eight `float64` working planes for one frame: **132710400 bytes**.
`float64` here describes numbers stored in eight bytes.
This estimate must stay below **256 MiB**. It does not mean eight frames are loaded together.
It does not measure process peak memory.
The coordinator also checks available memory and a **3 GiB** disk reserve before calculation.
Available resources vary; measurements stay in the separate local evidence.

The program reuses only L1's `line_fit` extraction factory after checking its hash.
It neither runs the synthetic L1 diagnostic nor imports the complete recipe.
Historical instructions and observed calls' arguments remain unchanged.
No optimizer reply is simulated here.
Possible statuses, warnings or exceptions are preserved, without imposing a favourable reply.

## 4. Read the command

This real step follows synthetic tests and resource checks.
Choose a new output folder under `local/`:

```powershell
.\.venv\Scripts\python.exe examples/audit_published_line_measurements.py --output local/controle-mesures-01
$LASTEXITCODE
```

**Expected structure.** A completed run writes `audit.json`, `summary.csv` and `resources.json` in the local output.
Code **0** means the bounded check is written. It validates neither convergence, an object nor a scientific measurement.
Code **2** indicates a global stop to examine.
An argument error can also give 2 before any pixel reading.
The program offers no option to choose other FITS files or force checks to pass.

## 5. Locate files and their fields

Keep all three files under `local/`, ignored by Git.
Do not copy them into documentation or attach them to a publication.
New convergence counts, values and real details remain local, even though the four inputs are already public.

| File | Role | Reading limit |
|---|---|---|
| `audit.json` | Numerical records for four frames, source profiles, versions and loading policy | Does not contain astronomical validation |
| `summary.csv` | Table for reading records | A numerical count or status does not become an identity |
| `resources.json` | Variable resource information | A loading estimate is not measured peak memory |

Keys in `audit.json` describe the check's scope:

| Key | What it describes |
|---|---|
| `schema_version` | `1.0`: report-structure version, separate from the application version |
| `input_kind` | `public_real_frames`: public real observations, not synthetic images |
| `scientific_status` | `not_assessed`: scientific suitability is not assessed |
| `identities_confirmed` | `False`: no identity is confirmed by this tool |
| `frame_ids` | Four identifiers in the fixed order |
| `records` | One record per frame, with `frame_id` |
| `source_profile` | Sources and parameters preserved for this check |
| `historical_function` | Checks of the preserved function's instructions and hash |
| `versions` | Versions of the tools used |
| `loading_policy` | Declared loading rule |
| `all_inputs_unchanged` | Summary of input-integrity checks |
| `limitations` | Limits to preserve with the records |

These scope fields do not predict any convergence status.
To check only identifiers and this scope:

```powershell
$audit = Get-Content -LiteralPath '.\local\controle-mesures-01\audit.json' -Raw | ConvertFrom-Json
$audit.frame_ids
$audit.input_kind
$audit.scientific_status
$audit.identities_confirmed
```

**Personal check.** Find the four identifiers in the order from section 2.
Read scope declarations without confusing them with calculation results.
This guide gives no new expected noise or status for a frame.

To find only identifiers in the CSV:

```powershell
Import-Csv -LiteralPath '.\local\controle-mesures-01\summary.csv' | Select-Object frame_id
```

Each record has `input_integrity`, with `before_sha256`, `after_sha256` and `status`.
Before and after hashes must agree; retain any integrity refusal.
The `measurement` part preserves these observations:

| Part of `measurement` | Useful reading |
|---|---|
| `execution` | Whether the function returned, warnings and possible exception |
| `statistic` | Noise estimate and information about its finiteness |
| `optimizer` | Observed calls, returned parameters, status and message |
| `historical_result` | Values returned by the historical function |
| `result_finiteness` | `native_endpoints_finite` concerns endpoints; `all_numeric_finite` concerns numerical fields of `historical_result` |
| `historical_serialization` | Whether the unchanged measurement can be written as strict JSON |
| `nonfinite_values` | Paths and types of non-finite values within the measurement record, including optimizer information |

If a call returned a result in `optimizer.calls`, read `result.success`, `result.status` and `result.message` together.
None of their real values is announced here.

A representational `null` is neither zero nor a value made valid.
Non-finite values in the measurement and in the whole record can have different counts.
The L1 guide explains this distinction; do not turn those counts into pixel or object counts.

## 6. Make a small meaning check

1. An optimizer reports favourable termination. Does that identify the satellite? **No: it describes calculation, not identity.**
2. Endpoints are finite. Must all signals be finite? **No: read the other fields too.**
3. The older figure shows a prediction. Is that a new result from this check? **No: it is the historical illustration.**
4. Inputs are CC0. May new reports from this batch be published? **No: they stay local under this mandate.**

## 7. Understand errors and stops

| Situation | Useful action |
|---|---|
| Python or the program cannot be found | Check the current folder and project copy containing the new file |
| `ModuleNotFoundError` | Check tools in the same `.venv` environment |
| Incompatible manifest, selection or source | Find the exact version; do not replace an expected hash |
| Missing copy, different size or hash | Keep rejection; do not search for another file on USB or in a private archive |
| Refused format or dimensions | Keep exact files; do not rewrite them to pass the check |
| Insufficient budget or reserve | Stop, keep the message and review resources before another trial |
| Existing, linked or outside-`local/` output | Keep the trial and choose a new ordinary folder under `local/` |
| Warning, exception or unfavourable status in a record | Read and preserve it; do not erase it to claim success |

After a stop, copy the message into a private log and preserve any products present.
The program displays the error. It creates no automatic log for a global stop.
Do not claim completed analysis from a partial folder.
Choose a new output after resolving the cause; do not bypass checks.

## 8. Keep the exact scope

Four streaks and their points are a human selection already known.
The check repeats neither detection, association, registration, orbital calculation nor the general search.
It does not read pixels from the other twelve frames.
TLEs, catalogues, WCS, the geodetic grid, orbital reports, USB and private archives stay outside the check.
No astronomical connection, new scientific guard or historical correction is added.

Convergence establishes neither instrumental accuracy, photometric quality nor qualified UTC time.
The three matches remain plausible; `S04-01` remains doubtful and unidentified.
New results and summaries remain local. No additional real value is announced here.
The version stays `0.17.0-alpha.3`, without a new `gar` command, tag or release.

For terms and already verified technical references, read the [L1 guide](ROBUSTESSE-MESURE-LIGNE.md#9-references-and-manual-versions).
It distinguishes SciPy manual **1.18.0** from executed dependency **1.18.1**.
The coordinator also consulted Astropy documentation on **2 December 2026**.
That page displays manual **8.0.3**; the environment uses **7.2.0**.
The versioned 7.2.0 link was inaccessible during that consultation. No automatic equivalence between versions is claimed.
The reference date uses the displayed last update, 18 November 2026. The credited organisation is The Astropy Developers.
The [writing rules](REDACTION-ACCESSIBLE.md) explain the educational goal and its limits.

- The Astropy Developers. (2026, 18 November). *File Handling and Convenience Functions*. In *Astropy v8.0.3*. Retrieved 2 December 2026, from [official file-reading documentation](https://docs.astropy.org/en/stable/io/fits/api/files.html).
