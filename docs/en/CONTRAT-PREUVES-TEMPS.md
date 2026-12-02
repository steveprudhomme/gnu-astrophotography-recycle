# Timing-evidence preparation — contract 1.0

[Version française](../CONTRAT-PREUVES-TEMPS.md).

`gar time-evidence` prepares a dossier from complete headers of **already verified local copies**.
This command complements `gar timing`, which uses the partial inventory manifest.
It certifies no time and does not turn declarations into clock measurements.

## Input and protections

Supply a local workset with `success: true` and a nonempty list of copies with `local_copy` and `sha256_copy`.
Every path must stay in `local/`, without links or junctions. Paths outside this boundary are rejected before probing.
Copies must be distinct and stay within the workset folder. **Historical source paths are never used.**

SHA-256 hashes of the workset and each copy are checked before/after.
FITS files are opened read-only, without scaling or pixel-array access.
Each HDU is examined using its own cards; an extension does not implicitly inherit primary information.
Existing files, copies, workset and earlier reports are not rewritten. Analysis performs no network or USB access.

## Retained fields and coverage limits

JSON exposes the exact `selected_keywords` list and selected cards in order, with index, type, comment and text representation.
The list covers creation/observation/start/average/end dates, numerical time coordinates and origins, time scale/unit/reference, durations, declared errors and software/firmware clues.
`absent_selected_keywords` means absence from **this local HDU**, not the entire instrument or other archives.
Duplicates are preserved, and duplicate keys are not used for calculations.

This is not an exhaustive validator of every FITS convention.
Table time columns, WCS time axes, keyword variants and specialized units are not interpreted. Table data are not read.
`PROGRAM`, `CREATOR`, `SWCREATE` or `VERSION` are software clues, without proof of exact firmware.
Even explicit `FIRMWARE`/`FWVERSION` remain unverified declarations.
Nonstandard keywords are collected as such, without guaranteed instrumental meaning.

2D images without a stacking indicator are candidate individual frames, not physically certified exposures.
A three-axis cube or `STACKCNT > 1` is separated as a stack/cube; a table or empty image is not an individual frame.
A stack's summed or mean time is not inferred from its `EXPTIME` or `TOTALEXP`.

## Declaration-based diagnostic

The date parser remains that of the existing diagnostic: a complete date without suffix, with at most six decimal places.
Date-only values, time-zone suffixes, leap seconds and longer fractions are preserved but explicitly unsupported, without declaring them illegal in FITS.
Text granularity is not an accuracy measurement. Comment words are clues, not proven interpretation of meaning.

Recognized time scales and standard-related UTC/seconds-unit hints are separate from declarations actually written.
No default is applied to convert a date.
JD/MJD values, origins and numerical offsets are preserved **without conversion or reconciliation**; their presence produces a limitation warning.
This dossier therefore does not rule out inconsistencies between representations.

If `DATE-BEG` and `DATE-END` are unique and readable, the report calculates only a **naive calendar difference**.
That number corrects neither time scale, time zone, leap second nor latency.
An end before the start, or `DATE-AVG` outside the interval, is flagged.
`DATE-AVG` is not assumed to be the arithmetic mid-exposure time.

The difference from `TELAPSE` is displayed only if `TIMEUNIT = 's'` is explicitly declared and `TELAPSE` is numerical and nonnegative.
Comparison tolerance is 1 microsecond, **without being instrumental accuracy**. No physical duration is certified.
Different positive `EXPTIME`/`EXPOSURE` numbers are flagged as differing alias values with unverified units, without concluding hardware failure.
Negative/nonnumerical error values and negative durations are flagged. Zero never proves zero uncertainty.

## Template and refusal of qualification

Eight requirements structure `evidence-template.json`: applicable configuration, timed event, time scale/reference, independent measurement, offset/drift/scatter, duration/readout, budget/criteria and connection to older archives.
The template contains no invented measurement. It must be completed separately and reviewed.
**The command does not accept this file as evidence or approve any result.** The [detailed protocol](PROTOCOLE-QUALIFICATION-TEMPS.md) defines preparation for a future trial.

The [operational worksheet](CAMPAGNE-TEMPORELLE.md) and templates in `examples/timing-campaign/` are complementary documents.
They change neither this command's six outputs nor its return codes.
Unknown reference parameters, versions and thresholds remain unfilled.
The software does not take a completed campaign file as input, and ticking a review box does not unlock an export.

Even with every card present and consistent, `time_validated`, `exposure_reference_verified`, `firmware_applicability_verified` and `scientific_time_export_allowed` remain false; `clock_accuracy_seconds` and `mid_exposure_utc` remain `null`.
The dossier states that no independent evidence was supplied to this analysis. It does not claim no evidence exists elsewhere.

## Command and products

```powershell
.\.venv\Scripts\python.exe -m gar time-evidence ".\local\lot\workset.json" --output ".\local\preuves-temps-01"
```

The destination must be new.
Products: `time-evidence.json`, `cards.csv`, `time-evidence.svg`, `report.md`, `evidence-template.json` and `measurement-plan.md`.
CSV protects text that could be interpreted as formulas; JSON preserves original values.
Real fields and comments may be private: everything stays under `local/`.
SVG bars count overlapping declarations, not confidence levels or accuracy.

Code **2**: dossier produced, time unqualified. Code **1**: input, integrity or production impossible.
No certification code 0 in this version. A writing error can leave partial output.
Choose a new folder after resolving the problem, and do not claim that partial dossier is complete.
The version and revision recorded by the CLI identify the preparation software, without establishing telescope-clock accuracy for a given date.

Normative references: [FITS 4.0, section 9 and table 35](https://fits.gsfc.nasa.gov/standard40/fits_standard40aa-le.pdf), [Rots et al., FITS time coordinates](https://arxiv.org/abs/1409.7583).
Reading API: [Astropy FITS](https://docs.astropy.org/en/stable/io/fits/api/files.html).
The decision not to convert or certify is a project evidence rule. The limited parser does not define all FITS.
