# Candidate-session contract 1.0

[Version française](../CONTRAT-SEANCES.md).

`gar sessions` reads only a previously saved inventory manifest 1.0. It does not traverse archives, reopen FITS or move files. In the documented workflow, outputs remain in `local/` on the computer: nothing is created on external observation storage. Destination checking resolves declared paths to avoid output within the archive root; it does not replace explicitly choosing a local destination outside external storage.

## Input and provenance

The inventory schema, declared absolute root, file/HDU structure, hashes and HDU identifiers are checked before writing. A malformed manifest or unknown version is rejected. Renaming an old exploratory report to `manifest.json` is insufficient: it must follow the inventory contract.

The SHA-256 hash covers **manifest** bytes, not a new reading of observations. Results also preserve inventory run and revision, grouping-software version, available commit, local-change state and parameters. They do not demonstrate FITS still match the manifest if another application changed them afterward.

## Grouping rules

1. Retain only HDUs classified `image_2d_candidate`, with positive dimensions, in files of status `ok`.
2. Exclude copies of the same `frame_id`: each identical HDU is counted once, even if the manifest omitted `duplicate_of`. Retain the path of the first valid occurrence in path order.
3. Require a complete `YYYY-MM-DDTHH:MM:SS` date, optionally with one to six decimal places. Date-only values, time-zone suffixes, impossible dates, leap seconds `:60` and greater precision are excluded with an explicit reason. These exclusions are initial-parser limits, not a claim that all these formats are invalid in astronomy.
4. Keep parent folder, declared calendar date, dimensions and exact metadata values separate: `OBJECT`, `INSTRUME`, `FILTER`, `BAYERPAT`, `EQMODE`, `TIMESYS`, `GAIN`, `BITPIX`, `BUNIT`, `BSCALE`, `BZERO`, `SITELAT` and `SITELONG`.
5. Sort chronologically within a configuration; split if the interval is **strictly greater** than `--gap-seconds`, 1 800 seconds by default. At equality, retain the same group.

Splitting at midnight may divide a real session crossing that boundary. Exact site-position values may also create distinct groups if they vary; this does not prove actual movement. No geographic tolerance, time-zone correction, merging between folders, target-name harmonization or catalogue identification is implicit. Absent metadata remains `null`, and incomplete configurations are flagged.

Each group identifier is the SHA-256 of its configuration and ordered members, with the method version. It stays stable if file ordering in the manifest changes. Threshold is preserved in provenance; changing threshold without changing members does not change group identity.

## Results

| File | Contents |
|---|---|
| `sessions.json` | Reference source: provenance, parameters, groups, members, exclusions and reconciliation |
| `sessions.csv` | One row per group, raw dates, declared durations, count and flags; UTF-8 with BOM |
| `sessions.svg` | HDU count per group, at most the first 30 in JSON/CSV order |
| `report.md` | Counts, exclusion reasons, chart and limits |

`timestamp_span_seconds` is the difference between first and last timestamps. It is neither cumulative integration nor a duration from the first frame's start to the last frame's end. For one frame, this coverage is zero, not its exposure time.

`total_exposure_seconds_declared` is the sum of positive numerical `EXPTIME` values for retained HDUs, only if all are present and eligible; otherwise `null`. `known_exposure_sum_seconds` preserves the known partial sum, or `null` if no duration is known. Missing, zero, negative or textual durations are not invented or silently converted. Two different HDUs at the same timestamp are preserved and flagged; check they really represent distinct exposures before physically interpreting the sum.

Counters satisfy `input_hdus = grouped_hdus + excluded_hdus`. File errors without readable HDUs are kept separately in `file_events`. Inventory traversal incidents are accounted for. JSON provides detailed reasons; CSV is a viewing format protecting text that could be interpreted as formulas.

## Return codes and limits

- `0`: nonempty grouping, without a detected exclusion or accounting anomaly. This does not validate times, even complete ones.
- `1`: incorrect manifest, parameters, destination or writing; usable grouping is not guaranteed.
- `2`: exclusions, incidents, no groups, incomplete durations or duplicate timestamps. Examine produced reports; an expected stack exclusion alone may cause this code.

An existing output folder or one within the declared observation root is rejected. Times remain raw: `time_validated` is always `false`. Catalogues, alignments, asteroids, photometric measurements and submissions are outside this command's scope.
