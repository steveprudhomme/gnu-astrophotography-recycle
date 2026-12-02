# Plan space before loading images

[Version française](../BUDGET-CHARGEMENT.md).

**C5 update.** The [complete pilot](CONTRAT-FOUILLE-ARCHIVES.md) integrates this check and the `--maximum-load-mib` option.
References to the local connection below describe C2 before that delivery; patches remain historical evidence.

This guide explains R29-C2 using invented numbers. It is for beginners aged 10 and up.
It follows the project's [accessible-writing rules](REDACTION-ACCESSIBLE.md).
No trial with a child, certified school level or full compliance is claimed.

## 1. Understand the need

Imagine a schoolbag. Before filling it, check the number of notebooks and the space planned.
The computer must also prepare space before loading images.
A **window** groups frames processed together. A **frame** is an image obtained during an exposure.
**RAM** holds data during calculation. It differs from free disk space.
A **pixel** is an image cell. A **byte** is a unit of data quantity.
A **MiB**, or mebibyte, equals 1 048 576 bytes. MiB express the budget here.

![Fictional diagram: read local headers, check capacities, estimate loading, then accept or preserve a refusal](../images/schema-budget-c2.svg)

**Read without the image.** The program first reads headers from local copies.
A **header** contains information, including pixel dimensions and format.
The program checks that information and estimates loading space.
It accepts or rejects before requesting pixel arrays. A refusal keeps its reason.
The drawing is a method diagram. It is neither a screenshot nor a Seestar observation.

## 2. Know the fixed limits

The native processor accepts at most eight frames and 20 000 000 pixels per frame.
It requires two even dimensions, at least 64 pixels per side, and a common shape within the window.
These limits already existed. C2 checks them earlier; it does not change detection thresholds.
A test processor can declare different needs. Its capabilities are recorded with parameters.

The default loading budget is **256 MiB**.
Calculation allows eight bytes per decoded pixel, even if the file uses fewer bytes for storage.
**Decode** here means obtaining pixel values usable by the program.
FITS scaling can enlarge their memory representation.
Calculation adds one temporary copy of the largest frame and a **16 MiB** reserve.
A **reserve** is an extra amount that avoids budgeting too tightly.

```text
estimation = 8 × somme des pixels des poses
           + 8 × pixels de la plus grande pose
           + 16 × 1 048 576 octets
```

This formula describes our preventive loading model. It does not measure actual peak memory.
**Peak memory** is the largest amount used during a run.
A **process** is a program while it runs.
**Libraries** are tool collections used by the program.
Python, libraries, searching and the system can require more memory.
An accepted result therefore does not guarantee freedom from every memory shortage.
The budget does not represent memory currently free on your computer either.

The per-frame limit and cumulative budget are separate checks.
A frame below the pixel limit can still exceed the loading budget.

## 3. Repeat the example without a photograph

You need Python 3.12 or newer and a repository copy containing this guide.
The [getting-started guide](DEMARRER-DE-ZERO.md) explains installation and obtaining the project.
The example uses only tools supplied with Python.
It creates no large image, FITS file or pixel array.

1. Open the repository folder.
2. Open PowerShell in that folder.
3. Run:

```powershell
python examples/check_archive_load_budget.py
```

The program prints decisions in JSON format: text with named fields.
Read `case`, `status`, `reason`, `maximum_load_bytes` and `estimated_loading_bytes`.
Quantities are expressed in bytes.

| Fictional case | Expected result | Why? |
|---|---|---|
| `huit_poses` | `accepted` | Eight descriptions of 1 080 × 1 920 pixels yield an estimate of about 158.4 MiB. |
| `neuf_poses` | `refused` | The default capacity is eight frames. |
| `trop_de_pixels` | `refused` | The described frame exceeds 20 000 000 pixels. |
| `budget_cumule` | `refused` | Frames are individually eligible, but their cumulative loading exceeds 256 MiB. |

An unfinished calculation can display `null` for the estimate.
It means “estimate not supplied after an earlier refusal”, not “no memory needed”.
The program ends with code `0` if all four decisions match expectations.
`accepted` indicates no scientific success: images do not exist in this exercise.

**Small check.** Why can eight frames be refused when each meets the pixel limit?
Expected answer: their combined space, temporary copy and reserve can exceed the budget.

## 4. Read a refusal and act

| Reason | Explanation | Useful action |
|---|---|---|
| `processor_frame_capacity` | Too many frames for declared capacity. | Prepare compatible windows. Do not silently remove frames from the summary. |
| `processor_geometry` | Dimensions are too small or odd for this processor. | Keep the refusal and check the processor choice. |
| `processor_common_shape` | Frames do not share the same shape. | Review grouping. Do not rewrite FITS files to hide the difference. |
| `frame_pixel_limit` | Too many pixels in one frame. | Keep the refusal; another method requires a separate plan. |
| `loading_budget_exceeded` | The estimate exceeds the declared budget. | Review window size or budget in a new planned trial. |
| `unsupported_storage` | The declared format is outside the model. | Keep the refusal. Do not replace it with an assumed size. |
| `unsupported_compression` | The descriptor declares unsupported compression. | Separately prepare a supported local format, after planning. |
| `invalid_descriptor` | Dimensions or another item of information are invalid. | Review the manifest and headers, without modifying originals. |

If Python cannot be found, follow installation instructions, then reopen PowerShell.
If the example file cannot be found, check the current folder and repository version.
Do not randomly increase a budget to make a refusal disappear.
Measuring full-processing resources remains a separate step before generalization.

## 5. Understand the connection in the local pilot

The pilot first checks that the requested window respects processor capacity.
It uses verified local copies. Paths to original media are not opened.
Hashing streams copy bytes; this is not pixel-array decoding.
Every header in a window is reread before the first pixel array.
Format is checked again just before each array is read.
Geometry is also checked before native arrays are converted to floating-point numbers.

This model supports standard uncompressed 2D FITS images.
Compressed wrappers, table-compressed images and random groups are not decoded through this path.
A random group is another way of arranging FITS data; dimensions alone cannot estimate its storage with this formula.
A format refusal during preparation remains a refused entry with its error.
It does not become a successful search without candidates.

The private summary keeps `load_preflight`: estimate, budget, capabilities and reason.
Changing budget or capabilities changes the resume signature.
This **signature** is a code calculated from inputs, program and parameters.
New output is then needed; older reports remain preserved.
Copies must stay stable during processing. Existing integrity checks remain in place.
Interruption through memory shortage remains possible and must be preserved as an interruption.

## 6. Know what is publicly reproducible

Component `src/gar/archive_load_budget.py`, its tests and the example are published separately.
Reproducing them does not require the unfinished survey engine.
For someone whose test environment is already prepared:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_load_budget.py -q
```

The [C2 integration patch](../patches/r29-c2-integration.patch) shows changes to four local files.
The [hash manifest](../patches/r29-c2-integration.json) identifies their starting and resulting states.
Complete starting files are not yet in `main`: the patch alone does not reconstruct them.
The connection is checked locally; full public reproduction remains C5.
Internal budget `maximum_load_bytes` is not yet an option delivered in the general CLI.

The public version remains `0.16.0-alpha.1`, under [VERSIONING.en.md](../../VERSIONING.en.md).
C2 changes no already delivered command or contract. Local target `0.17` remains unfinished.
This correction introduces no new real result, modified threshold or USB access.

## 7. Writing and verification

Terms are defined before use. Steps are short, and expected results appear in text and tables.
The diagram has alternative text and a nearby description.
These choices follow WCAG 2.2, explanations of criterion 3.1.5 and CAN-ASC-3.1:2025, under the project guide.
Criterion 3.1.5 is AAA; the goal for ages 10 and up remains separate.
Current Québec guidelines and updated 2027–2028 versions remain distinguished in the writing guide.
Consistent vocabulary and active sentences also follow Simple French principles.
This editorial review is neither a complete audit nor a trial with the intended audience.
