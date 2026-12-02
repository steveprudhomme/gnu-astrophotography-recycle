# Timing diagnostic 1.0 — contract and limits

[Version française](../CONTRAT-HORODATAGES.md).

The `gar timing` command reads a local inventory manifest 1.0. It neither reopens FITS files, modifies the manifest nor moves observations.
Keep its outputs in `local/` on the computer, never on the external medium. Destination protections are identical to those for session grouping.

## What the diagnostic establishes

| Check | Result |
|---|---|
| Form of `DATE-OBS` | Raw value, readable/missing/unsupported status, number of readable decimal places |
| Time scale | Declared value, recognition within a limited set, separate standard-related indication if missing |
| Comments | Selected raw cards and words suggesting creation, start, end or middle; no certification of meaning |
| Durations | `EXPTIME` and `EXPOSURE` values, missing values or numerical conflict beyond 1 microsecond |
| Cadence | Naive timestamp differences, median positive interval, gaps, duplicate dates and short intervals |
| Provenance | Manifest SHA-256, source run, software version, available commit and local changes |

Groups sharing a configuration/date are brought together to examine gaps between candidate sessions.
Folder, declared-date, configuration and site boundaries remain respected; no comparison crosses them.
Binary copies, stacks and unusable dates are excluded from cadence analysis.
JSON keeps every HDU and reason, including HDUs to which the individual-frame diagnostic does not apply.

The parser preserves grouping limits: a complete date without a suffix, with up to six decimal places.
Date-only values, leap seconds, longer fractions and time-zone suffixes are explicitly unsupported.
The diagnostic does not claim all those representations are forbidden by FITS.
Comments are searched for simple words, rather than through reliable natural-language interpretation.

## Written resolution and accuracy

`decimal_places_written` and `written_quantum_seconds` describe the text granularity of a supported date.
Six decimal places give a written step of `0.000001 s`; they do not demonstrate microsecond accuracy.
`clock_accuracy_seconds` remains `null`, `exposure_reference_verified` and `time_validated` remain `false`, and `mid_exposure_utc` remains `null`.

A `TIMESYS = UTC` keyword is a declaration, not clock calibration.
Field `fits_scale_default_hint` separately presents the standard's interpretation of a missing keyword; it is never applied to convert observations.
Recognized time scales in this audit are limited to UTC, TAI, TT, TCG, TCB, TDB, GPS and UT1.
Another declaration is flagged as outside that set, without automatically declaring it illegal in FITS.

A positive interval shorter than the previous `EXPTIME` raises an alert.
Without knowing the timestamp's meaning, this does not prove physical overlap.
A zero interval signals a duplicate date and is excluded from the median of positive intervals.
A gap is counted when the interval is strictly greater than the threshold, 1 800 seconds by default.
Sorting uses date values, never file names. It does not claim to recover a clock reversal from alphabetical order.

Regular dates cannot measure a constant absolute offset; clock drift requires an independent reference.
Displayed differences correct neither time scales, leap seconds nor time-zone changes.
No JD, HJD, BJD or mid-exposure time is produced.

## References and evidence level

- [FITS Standard 4.0](https://fits.gsfc.nasa.gov/standard40/fits_standard40aa-le.pdf), sections 4.4.2 and 9.2.1: standard defaults for times. For a modern date, UTC and observation start are the reference interpretations unless otherwise specified; this does not prove a device's behaviour. Table 35 also distinguishes `DATE-BEG` to reduce the historical ambiguity of `DATE-OBS`.
- [Official Seestar Telescope Network guide](https://www.seestar.com/blogs/tutorial/seestar-telescope-network-remote-guide): the publisher emphasizes time settings for remote use. This guide does not define here the exact relationship between `DATE-OBS` and exposure, or an error bound for the user's S50.
- [Technical discussion on the ZWO forum](https://bbs.zwoastro.com/d/12736-what-time-is-held-in-the-date-obs-field-in-the-fits-header): its context concerns other cameras and software predating the S50. It is not transferred to this model or firmware.

Research consulted on 15 November 2026 established no evidence applicable to the examined firmware and archives that could certify their convention or accuracy.
This finding concerns the sources consulted, not the nonexistence of any possible documentation.

Current manifests are not complete header copies.
Fields such as firmware, `DATE-BEG`, `DATE-END`, `TIMSYER` or `TIMRDER` were not selected by inventory 1.0.
Their absence from the manifest does not prove their absence from FITS files.
This batch undertakes no rereading of the external medium to complete that information.

Since version 0.9, the separate [time-evidence](CONTRAT-PREUVES-TEMPS.md) command examines complete headers from already verified local copies and produces an evidence template.
It changes neither manifest format 1.0 nor the `gar timing` diagnostic; no access to external sources is needed.
Even newly collected declarations are insufficient to certify the instrument. See the [preparatory qualification protocol](PROTOCOLE-QUALIFICATION-TEMPS.md).

## Outputs and codes

- `timing.json`: complete reference, per-HDU rows, sequences, intervals, exclusions, parameters and provenance.
- `timing.csv`: viewing table; text protected against spreadsheet formulas; unknown values left blank.
- `timing.svg` and `report.md`: checks and conclusion. Chart bars overlap; do not add them together.

Code `1`: manifest, parameter, destination or writing error.
Code **`2`** after an analysis is produced: scientific time remains unqualified and requires independent evidence, even if no cadence defect is detected.
This first version returns no certification code `0`; `scientific_time_export_allowed` remains `false`.
This field adds no export or network access.

## Conditions for future qualification

Obtain a description applicable to the model, firmware and acquisition mode.
Then compare exposure start/end and synchronization with an independent reference, with documented uncertainty.
A controlled light-based timing trial or another validated method could serve as a check.
Keep references, settings, protocol, results and error budget. Never fill unknowns by rewriting originals.
