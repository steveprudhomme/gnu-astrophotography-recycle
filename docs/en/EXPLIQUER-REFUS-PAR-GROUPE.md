# Explain recorded refusals by group

[Version française](../EXPLIQUER-REFUS-PAR-GROUPE.md).

**Goal.** Read decisions in a retained report, then understand their consequences without repeating measurements.
The [S2D-11 plan](../../ROADMAP.en.md#t1-s2d-11--explain-recorded-refusals-without-new-measurements) defines this scope.
This page explains the software and provides an entirely fictional JSON exercise.
The scope corresponds to `0.17.0-alpha.16`; its package equivalent is `0.17.0a16`.
JSON is a text format that organizes values and lists.
No FITS, NPY, pixels, instrument, USB access or astronomy service is needed.
The diagnostic follows no path embedded in the report.
It does not measure stars again or recalculate admissions.
No `gar` command is added.

The path is intended for beginners, from age 10 with support.
This goal and the lower-secondary writing reference remain separate; no school level or child trial has been verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both editions.

## 1. Imagine a decision notebook

Imagine eight sheets named `E0` to `E7`.
On each sheet, five landmarks each have four measurement cards.
The four groups are `parity_00`, `parity_01`, `parity_10` and `parity_11`.
They represent even or odd row and column indices, without an inferred physical colour.
Each card has a primary variant and four sensitivity checks.
A sensitivity examines another planned configuration; the diagnostic only reads its recorded state.

Three landmarks, `F1/F2/F3`, calculate the registration.
Two controls, `C1/C2`, check that calculation without taking part in it.
Registration describes a rotation `R` and a translation `T` for each separate group.
It brings positions together without creating a common centre or a global transform across groups.

If a required card is missing in reference `E0`, its group no longer has a complete reference.
This blocks all eight epochs, even when their other measurements are accepted.
A required reference control can also cause this block.
A later control refusal is a different event, limited to its recorded registration.

![Fictional diagram: two reference refusals each block eight registrations; a later control refuses another registration](../images/expliquer-refus-par-groupe.svg)

**Read without the image.** `E0/F2/parity_01` has a declared uncertainty of `0.8` pixel, against a retained limit of `0.5` pixel.
Its four sensitivities are not run, without four new primary causes.
`E0/C2/parity_00/radius_14` has a declared distance of `0.9` pixel, against a limit of `0.5` pixel.
These two cards each block eight registrations in their group; `R/T` stay absent.
Finally, `E5/parity_11/C1` has a declared control residual of `2.4` pixels, against a limit of `1.5` pixel.
This drawing explains decisions written for learning; it shows neither an observation nor an application screenshot.

## 2. Separate value, limit and decision

| Item | Meaning | Reading limit |
|---|---|---|
| Recorded value | Number present in the report, with its unit | A missing value stays missing, never zero |
| Retained limit | Software limit frozen in its sources | The diagnostic does not change it |
| Recorded decision | Admission, refusal or state not run | A value below a limit does not establish admission |
| Recorded reason | Retained explanation of the decision | It does not establish a physical cause |
| Inherited block | Registration unavailable because of a refused reference | This is not a new refused measurement |

Retained limits include `0.5` pixel for formal centre uncertainty and sensitivity distance.
The weighted-residual proxy retains the limit `5`; this number does not have the pixel unit.
The registration control residual retains the limit `1.5` pixel.
A proxy is a check indicator; it does not give an absolute error on the sky.
Formal uncertainty describes the recorded model, not all physical uncertainty.
The D7/D8 sources and their D10 adapter provide the origin of the rules.
The diagnostic pins those sources without importing their calculators.

An unknown reason retains `mapping_status="unmapped"`.
Do not assign an assumed cause or remedy to it.
Extrapolation markers remain descriptive; they add no new threshold.
An accepted `E0` identity is constructed by definition, without an independent check.
The diagnostic infers neither covariance across groups nor absolute uncertainty.

## 3. Repeat the fictional JSON exercise

**Conditions.** Open PowerShell at the project root, with the `.venv` interpreter prepared.
The new tool uses only the Python standard library.
Its sources and the pinned sources must stay intact during both phases.
Choose two new output folders under `local/`; retain earlier trials.
Do not use a symbolic link or a reparse point for those outputs.
The exercise does not require generation or measurement of the earlier FITS workshop.

External monitoring follows the actual Python process.
The limit is `600` seconds, with peak memory below `4` GiB and more than `1` GiB available.
Keep more than `3` GiB of free disk space.
Commands alone do not provide this monitoring.
These limits measure no image-reading or image-fitting performance.

1. Create the declared states in a new output folder.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py demo local/refus-par-groupe-demo/fixture
$LASTEXITCODE
```

**Check.** Complete creation returns `0` and writes `fixture.json`.
Schema `gar-stellar-parity-refusal-fixture-1` identifies fictional states, without pixels or fitting.
Its decisions are declared; no measurement-engine success is tested.

2. Calculate the fingerprint of the only report to read.

```powershell
$empreinte = (Get-FileHash .\local\refus-par-groupe-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** SHA-256 gives a `64`-character hexadecimal code linked to the file bytes.
The expected fingerprint must match the chosen file; no other report is searched for.

3. Diagnose this report into another new output folder.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py diagnose local/refus-par-groupe-demo/fixture/fixture.json --expected-sha $empreinte --output local/refus-par-groupe-demo/diagnostic
$LASTEXITCODE
```

**Check.** A complete diagnostic returns `0` and writes `diagnosis.json`, bilingual `report.md` and `reasons.svg`.
Code `0` indicates a complete explanation, with refusals retained.
It does not mean that all measurements or registrations are accepted.
Sources and the report are checked before and after reading.

4. Read counts and the recorded text explanation.

```powershell
$diagnostic = Get-Content .\local\refus-par-groupe-demo\diagnostic\diagnosis.json -Raw | ConvertFrom-Json
$diagnostic | Select-Object complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, recorded_decisions_authoritative, criteria_reevaluated, pixels_read, fit_performed, embedded_paths_followed | ConvertTo-Json
$diagnostic.counts | ConvertTo-Json
Get-Content .\local\refus-par-groupe-demo\diagnostic\report.md
```

**Check.** Separate primary refusal, sensitivity refusal, sensitivities not run, reference block and later control refusal.
`reasons.svg` complements the report; no necessary information depends on its colour.

5. Read reference blockers and separate control refusals.

```powershell
$diagnostic.reference_blockers | ConvertTo-Json -Depth 8
$diagnostic.registration_refusals | Where-Object inherited_reference_block -eq $false | ConvertTo-Json -Depth 8
$diagnostic.skipped_variants | ConvertTo-Json -Depth 8
```

**Check.** Each blocker links refused profiles to dependent epochs; sensitivities not run stay separate.
The filter shows registration refusals without an inherited block.
The `reason_catalog` can repeat a reason at several levels; its occurrences do not count independent physical causes.

## 4. Count objects without multiplying causes

| Item in the declared exercise | Expected quantity |
|---|---:|
| Epochs | `8` |
| Profiles, five per epoch | `40` |
| Measurement groups, four per profile | `160` |
| Variant states, five per group | `800` |
| Registration states, four per epoch | `32` |

The recipe specifies `794` accepted variants, `2` refused variants and `4` states not run.
It specifies `158` accepted measurement groups and `38` accepted profiles.
The `32` registrations include `15` admissions, `16` inherited unavailable states and `1` later control refusal.
Admissions include `2` constructed `E0` identities without an independent check.
The `16` unavailable states come from two reference groups, each blocked at eight epochs.
These counts describe this public example; they do not reproduce counts from the private real report.

### JSON exercise result verified on 16 December 2026

Stabilized sources `89ad27cc` were published before execution.
The clean export verifies `783` Git contents; it excludes the `16` historical public FITS files.
Targeted tests give `17` passes and one skipped check, both in development and in the clean export.
That check requires a symbolic link unavailable in this Windows environment.
These tests use fictional states; they validate no image measurement.

Creation and diagnosis of the declared example return `0`.
Observed counts match the recipe above exactly.
PowerShell reads of counts, blockers, later refusals and states not run were checked against these public outputs.
The clean reproduction uses the prepared interpreter, with the same subcommands and arguments.
`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` and `recorded_decisions_authoritative` are `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed` and `embedded_paths_followed` are `false`.
Limits are copied with their sources, without reevaluating admissions.
The earlier synthetic S2D-10 workshop was also diagnosed without a recorded refusal.
This finding reads its report; it does not repeat its calculations.

**Public status of the real diagnostic.** The authorized diagnostic of the retained JSON was executed and is complete.
State fidelity and fingerprint preservation were checked.
Real details, values and charts stay private.
No physical cause, instrumental remedy or new scientific qualification is established.

## 5. Troubleshoot without readmitting a measurement

| Symptom | Useful check | Expected result |
|---|---|---|
| Code `2` | Read the message and retain partial files | Explicit technical incident, without claiming a complete diagnostic |
| Different fingerprint | Check the explicitly chosen report | Stop; do not silently substitute another file |
| Output already exists | Choose a new output under `local/` | Earlier trial retained |
| Incomplete or invalidated report | Read its recorded state | Refusal to present it as a complete diagnostic |
| Group without `R/T` | Read its reference blockers | Absence retained, without an invented transform |
| Missing value | Read its label and reason | No zero value added |
| Unmapped reason | Retain its exact text | Explicit partial explanation |

The validator also refuses duplicates, non-finite numbers, missing variants and inconsistent states.
A non-finite number, such as infinity, is not an acceptable measurement in this report.
Do not change the model, guides, limits or reference to obtain more admissions.
Explaining a refusal supplies no instrumental remedy.

## 6. Retain limits and privacy

Detailed real results, values, coordinates, paths and new charts stay in ignored `local/`.
The public receives this fictional example and a generic status of the authorized diagnostic.
The diagnostic reads no image, searches for no moving object and produces no new candidate.
It qualifies neither UTC, identity, WCS, photometry, instrument nor motion.
UTC is a time reference; WCS relates pixels to sky coordinates.
Photometry measures light.
`T1` and the archive survey stay open.

**Short check.** Can a required control refused in `E0` block all eight registrations of its group? Yes.
Do its eight consequences become eight established physical causes? No.
Does a missing value equal zero? No.

[Tutorial chapter 80](TUTORIEL.md#80-explain-a-refusal-without-repeating-the-measurement) gives the supported learning path.
No WCAG audit, certificate, verified school level or beginner trial is claimed.
