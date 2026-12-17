# Try the per-group FITS connection with synthetic files

[Version française](../ESSAI-FITS-PAR-GROUPE.md).

**Goal.** Check native FITS reading, then measure and register an entirely synthetic workshop using frozen parents.
The [S2D-10 plan](../../ROADMAP.en.md#t1-s2d-10--limited-guided-trial-on-real-local-fits-copies) fixes scope before code.
This procedure uses only files created by `qualify-reader` and `demo`.
It requires no personal FITS, USB access or astronomical service.
New real-trial results, cutouts, headers, coordinates and paths remain private.
Historical public-data exceptions do not extend to these new products.

The pathway is for beginners, from age 10 with help preparing tools.
This goal is not a child trial or verified school level.
Early secondary school remains a separate writing reference, without a verified reading level.
Imagine a squared sheet stored in an envelope.
Before measuring its drawings, check that reading preserves cells and their values.
Then check measurements and relations across sheets without changing earlier methods.

## 1. Distinguish three proofs and one authorization

| Item | What it means | What it does not mean |
|---|---|---|
| S2D-9 report | Guided synthetic NPY domain tested against its criteria | Real-observation receipt |
| `qualify-reader` report | Four software FITS cases checked with current sources and dependencies | Every FITS format or an instrument qualified |
| Measured `demo` workshop | Open execution on invented FITS files | New independent reserve or presumed success |
| Plan’s limited authorization | Explicit permission for the preselected copies only | General-survey or new-real-detail publication permission |

NPY is a NumPy array format; FITS is an astronomical format containing headers and data.
A header contains information describing the file.
A hash is a code calculated from bytes to check preservation.
The new connection requires current intact evidence without rewriting the historical NPY verdict.
Parents `fit_star`, `adapt_profiles` and `register_epoch` stay frozen.
They measure, pass groups, then register their coordinates.
No `gar` command is added.

## 2. Understand native reading

| Term or convention | Meaning in this workshop |
|---|---|
| `x` | Column index, starting at zero |
| `y` | Row index, starting at zero |
| NumPy shape | `[NAXIS2,NAXIS1]`: rows, then columns |
| `BSCALE`, `BZERO` | Declared scale and offset converting stored values |
| Decoded value | `BSCALE × stored value + BZERO`, applied once |
| `float64` | A 64-bit floating-point numerical representation |
| Parity | Group of even or odd row and column indices |
| Alias | Another name for the same measurement or star without changing its role |

The reader reuses historical header-preflight and image-reading functions.
It preflights before pixels, then performs one readonly pixel read per frame.
It uses no memmap, a direct mapping between an array and its file.
Astropy applies scaling once; the connection then copies values to `float64`.
Do not apply that scaling a second time.
No flip, transpose, demosaicing, interpolation, rotation or colour conversion is added.
Transposing exchanges rows and columns; demosaicing reconstructs a colour image from a mosaic.
Reading preserves native indices rather than inferring physical orientation from the header.

Four groups are `parity_00`, `parity_01`, `parity_10`, `parity_11`.
They use `(row modulo 2, column modulo 2)`.
Modulo `2` gives the remainder after division by two: `0` for even, `1` for odd.
These names establish no physical colour or stellar identity.
This connection does not qualify `BAYERPAT` or physical orientation.

![Fictional diagram: four reader checks, open FITS workshop, then per-group measurements and registration without publishing real results](../images/essai-fits-par-groupe.svg)

**Read without the image.** Four small synthetic files check axes, values and parities.
The open workshop then produces eight synthetic FITS and their guides.
The reader preserves native values and applies scaling once.
Four groups then pass through frozen models without a global centre or transform.
The limited real-trial branch remains private; no real result is represented.
This drawing is neither a photograph, measured result nor application screenshot.

## 3. Check four small cases before the workshop

Four check files have `64` rows and `80` columns.
The asymmetric pattern distinguishes axes; a reversal must not produce the same array.
The formulas below describe only these invented checks.

| Synthetic case | Stored values or pattern | Expected decoded values |
|---|---|---|
| Signed integer, neutral scaling | `p=3*x+181*y-5000`, scaling `(1,0)` | `p` |
| Signed integer, active scaling | Same `p`, scaling `(2,100)` | `2*p+100` |
| Floating-point | `3*x+181*y+0.125` | Same formula |
| Unsigned 16-bit integer | `3*x+181*y+32768` | Same formula without applying offset twice |

Chosen values are exactly representable in these cases.
The report checks equality, dimensions, axes, parities and descriptors before/after.
A descriptor collects structure information used to check reading.
These checks replace neither instrumental calibration nor examination of other FITS variants.
They change no measurement threshold.

## 4. Measure the open workshop without presuming admissions

`demo` creates eight `288 × 288` FITS, each with five stars and supplied guides.
Background is `7000` ADU and integrated flux coefficient `230000` ADU.
ADU is the image’s numerical unit, without direct photon conversion.
This coefficient is not the sum of sampled pixels alone.
Gaussian width is `2.2` pixels; normal noise has standard deviation `150` ADU.
Gaussian, or normal, describes a bell-shaped form; standard deviation describes its spread.
Seeds, anchors and motions are fixed in the plan.
A seed makes a noise draw reproducible.
The generator uses a separable `erf` integral independent of the production PRF.
`erf` is a mathematical function used here to integrate the Gaussian over each pixel.

| Scope object | Calculation | Planned count, without presumed admission |
|---|---|---:|
| Frames | `8` files | `8` |
| Profiles | `8 × 5` stars | `40` |
| Measurement groups | `40 × 4` | `160` |
| Variant states | `160 × 5` | `800` |
| Registration states | `8 × 4` | `32` |

A profile describes one star in one frame; each group has its own centre and shape.
A variant is a verification fit planned in advance.
A not-run state is not a zero measurement.
Three training points `F1/F2/F3` fit each registration; controls `C1/C2` check it without entering calculation.
Registration relates coordinates by rotation and displacement without scale change.
Four groups retain their own `R/T`; no mean across groups is produced.
The three training points’ centroid remains an internal group mean, without a global cross-group position.

The triangle must retain minimum height `20` pixels, RMS `<=1.5` pixel and each control `<=1.5` pixel.
RMS is the square root of mean squared training residuals.
A residual is the distance between a transformed point and its reference.
Measurement-model criteria also stay unchanged.
A refused reference blocks its group without replacement even when later measurements pass.
`E0` reuses its own measurements; its identity is constructed and non-independent.
A control’s extrapolation marker is descriptive, without a new refusal threshold.

### Retain aliases and roles

The plan retains a table mapping source labels to canonical labels required by parents.
Aliases change neither guide, star nor training/control role.
They are recorded to allow tracing back to source labels.
The connection does not modify historical models’ global variables.
A synthetic example’s names do not select substitutes in personal data.

## 5. Run three phases on synthetic files

**Conditions.** Open PowerShell at the project root with the prepared interpreter and dependencies.
[Chapter 78](TUTORIEL.md#78-check-measurements-and-registration-together-on-invented-images) describes the required NPY report.
Use a complete positive report tied to the same parents and dependencies.
This report does not become a receipt authorizing real images.
Choose new outputs; retain earlier runs.
Freeze sources before creating reader cases or workshop files.
Do not change sources, dependencies, guides or thresholds between phases.

External monitoring follows the actual calculation process, not only its Windows launcher.
Each phase is limited to `600` seconds, with a peak below `4` GiB and more than `1` GiB available RAM.
S1 checks also require at least `3` GiB + `512` MiB free disk space.
Available memory must cover the S1 estimate plus `1` GiB.
Commands below do not replace that monitoring.
If a limit or technical check fails, stop and retain the incident.

1. Declare the workshop’s authorized root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This session’s outputs stay under `local/`, in new folders.

2. Check the reader’s four synthetic cases.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py qualify-reader local/fits-par-groupe-demo/reader
$LASTEXITCODE
```

**Check.** A complete check returns `0` and creates `reader-report.json` in the specified output.
If code is `2`, stop before `demo` and retain the message and partial files.

3. Create the open workshop in a new output.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py demo local/fits-par-groupe-demo/demo
$LASTEXITCODE
```

**Check.** Complete generation returns `0` and creates `plan.json` with eight synthetic FITS files and their guides.
These images contain no real observation.

4. Measure the workshop with the two separate proofs.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py measure local/fits-par-groupe-demo/demo/plan.json --reader-report local/fits-par-groupe-demo/reader/reader-report.json --qualification local/chaine-groupes-demo/comparison/comparison.json --output local/fits-par-groupe-demo/measurement
$LASTEXITCODE
```

**Check.** A complete execution returns `0` and produces `measurement.json` in the specified output.
Read scientific refusals; code `0` does not mean every group was accepted.
Code `2` indicates a technical incident or incomplete output; retain evidence and stop.

5. Read the report for the reader’s four checks.

```powershell
$lecture = Get-Content .\local\fits-par-groupe-demo\reader\reader-report.json -Raw | ConvertFrom-Json
$lecture | Select-Object complete, reader_contract_passed, exit_code, sources_unchanged | ConvertTo-Json
$lecture.fixtures | Select-Object name, passed, inputs_unchanged, parity_checks | ConvertTo-Json -Depth 4
```

**Check.** All four cases and their parities must pass; scope stays limited to the synthetic patterns described.

6. Read execution status and quantities actually produced.

```powershell
$mesure = Get-Content .\local\fits-par-groupe-demo\measurement\measurement.json -Raw | ConvertFrom-Json
$mesure | Select-Object complete, execution_complete, products_valid, exit_code, input_kind, inputs_unchanged, sources_unchanged, evidence_unchanged | ConvertTo-Json
$mesure.actual_counts | ConvertTo-Json
$mesure | Select-Object common_centre_defined, global_transform_defined, reference_identity_independent, real_scientific_qualification, identities_confirmed, motion_validated | ConvertTo-Json
```

**Check.** Distinguish produced quantities from admissions; real scientific qualification markers stay `false`.

7. Examine one profile and reference registrations.

```powershell
$pose = $mesure.frames | Where-Object epoch -eq 0
$pose.profiles.F1.groups | Select-Object group_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$pose.profiles.F1.groups[0].cases | Select-Object case_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$pose.registration.groups | Select-Object group_id, accepted, status, refusal_reasons, reference_identity_by_definition, independent_control_test_performed | ConvertTo-Json -Depth 4
```

**Check.** Groups stay separate; a constructed `E0` identity is not an independent check.
For a refusal, read its group and variant reasons.
Do not replace a not-run state with zero.

### Synthetic results checked on 16 December 2026

Stabilized sources `0baa5b93` were published before the three phases.
The clean export verifies `778` Git contents; it excludes the `16` historical public FITS files.
Targeted tests give `36` passes; the clean copy gives `127` passes and one skipped check.
That check requires a symbolic link unavailable in this Windows environment.
These checks use synthetic data; no inventory test becomes scientific validation.
All three monitored phases return `0`, with sources, inputs and evidence preserved.
Monitoring follows the actual calculation process; commands alone do not provide that guard.
Examples use the `.venv` interpreter; the clean export uses its prepared path with the same phases and arguments.

| Synthetic check or result | Observed report |
|---|---:|
| Reader cases accepted | `4 / 4` |
| Reader parity checks accepted | `16 / 16` |
| Frames processed | `8 / 8` |
| Profiles accepted | `40 / 40` |
| Measurement groups accepted | `160 / 160` |
| Variants accepted | `800 / 800` |
| Group registrations accepted, including reference | `32 / 32` |
| Constructed `E0` reference identities | `4`, without an independent check |

The report gives `input_kind="synthetic"`, `complete=true`, `execution_complete=true`, `products_valid=true` and `exit_code=0`.
`inputs_unchanged`, `sources_unchanged` and `evidence_unchanged` are `true`.
The `32` registrations include `28` states outside `E0` and `4` constructed identities.
No common centre, global transform, confirmed identity or validated motion is produced.
`real_scientific_qualification=false` stays explicit.
These open-workshop admissions establish neither instrumental precision nor performance on real observations.
Known answers do not create a new independent reserve.

A resource pause preceded checks; execution resumed after available disk space was restored.
Two private-launcher incidents are retained locally.
Their corrections concern output folders and the exact list of monitored files.
No engine or threshold changed.

**Public status of the limited real trial.** The authorized trial was executed and is complete.
Sources, copies and evidence are intact.
The report, refusals and new cutouts stay private.
No real scientific qualification, identity or motion is established.
Milestone `T1` stays open.






## 6. Troubleshoot and retain result scope

| Symptom | Action and result to check |
|---|---|
| Code `2` at a step | Stop the workshop; retain message and partial files |
| Reader report not current or different | Retain the incident; do not bypass the check |
| NPY qualification missing or not positive | Return to existing chapter 78 evidence without inventing a receipt |
| Different hash, incomplete plan or existing output | Retain the incident; use a valid plan and new output |
| Scientific profile refusal, code `0` | Read its group, reasons and not-run states |
| Refused reference | Read unavailable groups; do not change reference after results |

A technical incident invalidates products; unprocessed frames retain their reason without fabricated profiles.
A complete report can return `0` with scientific refusals.
This code is neither physical qualification nor permission to publish real details.
New real admission counts, cutouts, headers, coordinates and personal paths remain private.
A public update is limited to procedure, synthetic results and the authorized trial status.

Control residuals are internal checks, not absolute sky errors.
UTC, representative time and exposure midpoint remain unqualified.
UTC is a time reference; a declared time does not establish a speed.
No identity, comet, new candidate, track, WCS or photometry is qualified.
WCS relates pixels to sky coordinates; photometry measures light.
Milestone `T1` and the archive survey stay open.

**Short check.** Astropy applied `BSCALE/BZERO`; should you apply them again? Answer: no.
The four reader checks specifically test that native reading.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No accessibility audit, beginner trial or conformity certificate is claimed.
