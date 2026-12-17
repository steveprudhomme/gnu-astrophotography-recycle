# Validate the guided pipeline on synthetic images

[Version française](../VALIDER-CHAINE-PAR-GROUPE.md).

Version: `0.17.0-alpha.14`, written `0.17.0a14` for Python.

**Goal.** Check per-group centre measurement and controlled registration together on fresh synthetic arrays.
The [S2D-9 plan](../../ROADMAP.en.md#t1-s2d-9--complete-guided-pipeline-on-fresh-synthetic-images) fixes the recipe and targets before code.
The input is a numerical image in NPY format, not a FITS file.
The pathway uses guides supplied before fitting; it does not automatically search for stars.
Earlier measurement models, adapter and registration remain frozen.
[Per-group centres](MESURER-PARITES-INDEPENDANTES.md) and [coordinate registration](RECALER-PAR-GROUPE.md) retain their historical results.

The pathway is for beginners, from age 10 with help preparing tools.
This goal is not a child trial or verified school level.
Imagine a squared sheet with five invented light spots.
Measure those spots, then relate positions across several sheets.
Controls check that relation without participating in its calculation.

## 1. Understand every step and count

| Term | Meaning in this workshop |
|---|---|
| NPY image | NumPy array of numbers representing synthetic pixels here |
| Guide | Starting position supplied before fitting |
| Profile | Fit describing one synthetic star in one image |
| Measurement group | One profile parity, with its own centre and shape |
| Parity | Group of even or odd row and column indices |
| Variant | Verification fit planned in advance for a group |
| Epoch | One image compared with the reference within a scene |
| Group registration | Rotation and displacement calculated with that group’s three F training points |
| Control C | Point checking registration without participating in its calculation |
| Answer | Invented true value retained to check the prediction |
| Manifest | File describing inputs and their provenance |
| Hash | Code calculated from bytes to check preservation |
| Seal | List of hashes linking predictions to the files described |

Groups are `parity_00`, `parity_01`, `parity_10`, `parity_11`.
They use `(row modulo 2, column modulo 2)`, with indices starting at zero.
Modulo `2` gives the remainder after division by two: `0` for even, `1` for odd.
These names establish no physical colour or stellar identity.

| Counted object | Recipe calculation | Planned total |
|---|---|---:|
| Images | `3` scenes × `8` epochs | `24` |
| Stellar profiles | `24` images × `5` stars | `120` |
| Measurement groups | `120` profiles × `4` groups | `480` |
| Variant states | `480` groups × `5` variants | `2400` |
| Registration states | `24` epochs × `4` groups | `96` |

A measurement group concerns one star; registration uses several stars within an epoch.
These two counts must therefore stay distinct.
Earlier counts from chapters 76 and 77 do not become this new benchmark’s results.

![Explanatory diagram: NPY images and guides feed four measurements, then F training points fit R/T checked by C](../images/chaine-par-groupe.svg)

**Read without the image.** Synthetic images and supplied guides enter the fit.
Each star retains four groups, with five variants each.
The adapter passes centres and admissions without repeating the fit.
Within each group, `F1/F2/F3` fit `R/T`; `C1/C2` then check residuals.
Four transforms remain separate.
The inset represents only a masked background annulus, not the central disc.
This drawing describes processing; it represents no generated image, admission or application screenshot.

## 2. Read the fresh image recipe

Scenes `A/B/C` each contain eight `384 × 384` images and five isolated stars.
`F1/F2/F3` are training points; `C1/C2` are controls.
Roles and guides are fixed before analysis.
Guides use only the planned base motion, rounded to pixels with `floor(v+0.5)`.
This expression rounds to the nearest integer, taking half units upward here.
No fitted centre or mean across groups supplies those guides.
Exact anchors, motions and seeds are in the plan linked above.
A seed is a number that makes a noise draw reproducible.

| Fixed parameter | Recipe |
|---|---|
| Background | Constant, `8000` ADU |
| Flux | Integrated coefficient `200000` ADU per group and star |
| Scene `A` | Gaussian width `2` pixels throughout; no added noise |
| Scenes `B/C` | Widths `1.6,2.1,2.8,2.3` pixels in the four groups’ order |
| `B/C` noise | Independent normal, standard deviation `250` ADU; one array drawn per image |
| x/y correlation | Zero in generated profiles |
| Independent integration | Gauss–Legendre `32/64`; retain order `64` |
| Maximum integration difference | `<=0.0001` ADU after summing five stars, before noise and masking |

ADU is the image’s numerical unit; it does not directly represent a photon count.
The integrated coefficient is not the sum of a group’s sampled pixels.
Gaussian, or normal, describes a bell-shaped form; standard deviation describes its spread.
Integration adds light over each pixel’s area.
The independent generator reuses neither production PRFs nor a historical generator or array.
PRF means the pixel-integrated response model here.
Group differences and motions are invented, without a physical Seestar colour model.

### Understand the deliberate C/E0 defect

A mask identifies pixels that must not enter calculation.
`NaN` is an undefined numerical value; it is not replaced with zero.
In `C/E0`, only `parity_10` pixels are masked in `F2`’s background annulus.
That annulus includes radii `16` to `24` pixels around the guide.
The central disc is not masked.
Masking a disc would also block healthy groups through historical dilation.
Dilating a mask extends the excluded area around relevant pixels.
The goal is insufficient background for this group of this reference star only.

The NPY reader permits exactly the declared mask.
It rejects all other `NaN`, infinity, saturation `>=65000`, incorrect file type, shape or length.
This NPY check qualifies no FITS reader.

## 3. Connect the parents without changing them

Processing calls frozen functions `fit_star`, `adapt_profiles` and `register_epoch`.
The first measures groups; the second extracts their results; the third registers coordinates.
Models retain five variants per group, their criteria and refusals.
A refused primary leaves four sensitivities not run; a sensitivity is a verification variant.
A not-run state is not a zero measurement.
A complete profile requires four accepted groups.

Each registration uses three F training points and checks two C controls, without substitution or association search.
Triangle height must stay at `>=20` pixels, training RMS at `<=1.5` pixel and each control at `<=1.5` pixel.
RMS is the square root of mean squared training residuals.
A residual is the distance between a transformed point and its reference.
`C1` is inside the reference triangle; `C2` is outside with a descriptive extrapolation marker.
This marker creates no new refusal threshold.
The formula is `reference = R × current + T`, with rotation and displacement without scale change.
Each group retains its own `R/T`, without averaging across groups.
The three training points’ internal centroid is a mean within one group, not a global position across groups.

`E0` reuses its exact measurements as reference.
Its admissible identities are constructed, not independent checks.
The refused `C/parity_10` reference blocks that registration at eight epochs without fallback training points.
Healthy groups remain examined; no refused result disappears.

Answers stay separate; all predictions are sealed before comparison.
During prediction, the program neither reads answers nor calls the generator again.

### Reproduce three phases, then read their results

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and this delivery’s sources.
Open PowerShell at the project root.
Choose a new tree under `local/`; retain every previous attempt.
Do not change sources or dependencies between phases.
Generate after the published source freeze, not during development.

Each monitored phase retains `600` seconds, peak below `4` GiB and available memory above `1` GiB.
It retains more than `3` GiB of disk space and follows the actual calculation process.
Commands alone do not replace external monitoring.
If `prepare` or `predict` returns `2`, stop the workshop.
Retain its message and partial files.
For `compare`, distinguish a failed target from a technical incident using fields and the message.

1. Declare the workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies to the session and child processes; outputs stay in its `local/` subfolder.

2. Prepare synthetic images in a new output.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py prepare local/chaine-groupes-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation returns `0` and creates `manifest.json`, `specification.json`, `truth.json` and arrays in `arrays/`.
No FITS is produced.

3. Measure and register without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py predict local/chaine-groupes-demo/inputs/manifest.json --output local/chaine-groupes-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass returns `0` and retains `predictions.json`, `prediction-seal.json` and progress files.
Expected refusals remain results; all predictions must be sealed before comparison.

4. Compare sealed predictions with separate answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py compare local/chaine-groupes-demo/inputs/manifest.json --predictions local/chaine-groupes-demo/predictions/predictions.json --output local/chaine-groupes-demo/comparison
$LASTEXITCODE
```

**Check.** Read `comparison.json` before interpreting the exit code.
A complete report can return `2` when targets fail.
If this file is missing, retain the message and partial files before attempting a read.

5. Read execution, measurements, registrations and scope separately.

```powershell
$comparaison = Get-Content .\local\chaine-groupes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, synthetic_image_pipeline_targets_passed, synthetic_image_pipeline_qualified, fits_reader_qualified, real_images_authorized | ConvertTo-Json
$comparaison.measurement_counts | Select-Object profiles_total, profiles_accepted, groups_total, groups_accepted, variants_total, variant_states | ConvertTo-Json -Depth 4
$comparaison.registration_state_counts | ConvertTo-Json
$comparaison | Select-Object AB_nonreference_accepted_groups, AB_nonreference_accepted_epochs, AB_true_probe_count, AB_maximum_true_probe_error_pixels, reference_identities | ConvertTo-Json
```

**Check.** FITS and real-data qualifications stay `false`.
Synthetic qualification repeats only this guided domain’s targets.
Measurement groups are not registration states.

6. Read errors and biases by scene and group.

```powershell
$comparaison.centre_metrics | ConvertTo-Json -Depth 6
```

**Check.** Each `A/B` group is evaluated separately with its admitted-centre count.
Do not combine these rows to present a small global bias as physical accuracy.

7. Examine the planned C-E0/F2/parity_10 defect.

```powershell
$predictions = Get-Content .\local\chaine-groupes-demo\predictions\predictions.json -Raw | ConvertFrom-Json
$cas = $predictions.results | Where-Object case_id -eq 'C-E0'
$groupe = $cas.profiles.F2.groups | Where-Object group_id -eq 'parity_10'
$groupe | Select-Object group_id, accepted, status, refusal_reasons | ConvertTo-Json
$groupe.cases | Select-Object case_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$cas.registration.groups | Select-Object group_id, accepted, status, reference_identity_by_definition, pixel_pipeline_qualified, real_images_authorized | ConvertTo-Json
$bloque = $cas.registration.groups | Where-Object group_id -eq 'parity_10'
[pscustomobject]@{R_is_null=($null -eq $bloque.R); T_is_null=($null -eq $bloque.T)} | ConvertTo-Json
```

**Check.** Read the primary and four expected not-run variants.
Internal index `2` identifies `parity_10` in the four groups’ fixed order.
Then read the registration group and its missing `R/T`.
The parent’s limited markers stay distinct from the assembled synthetic qualification.



### Synthetic-image benchmark reproduced on 16 December 2026

The clean export uses sources frozen at commit `e4ee982a`.
Its `773` Git contents are verified; the `16` public FITS files are excluded from this export.
The clean copy gives `91` passed checks before generating the new reserved inputs.
One symbolic-link check is skipped because that link is unavailable in this environment.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases retain unchanged sources and inputs; predictions are sealed before answers.
Monitoring follows the actual calculation process, not only the Windows launcher.
Commands show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Scene | Admitted profiles | Admitted measurement groups | Admitted variants | Admitted registrations | Unavailable registrations |
|---|---:|---:|---:|---:|---:|
| `A` | 40 / 40 | 160 / 160 | 800 / 800 | 32 / 32 | 0 |
| `B` | 40 / 40 | 160 / 160 | 800 / 800 | 32 / 32 | 0 |
| `C` | 39 / 40 | 159 / 160 | 795 / 800 | 24 / 32 | 8 |

| Scene / group | Admitted centres | Maximum error, pixel | Median-bias norm, pixel |
|---|---:|---:|---:|
| `A/parity_00` | 40 | 3.080662e-11 | 0.000000 |
| `A/parity_01` | 40 | 4.823324e-12 | 2.842171e-14 |
| `A/parity_10` | 40 | 4.500327e-11 | 1.421085e-14 |
| `A/parity_11` | 40 | 2.592683e-11 | 0.000000 |
| `B/parity_00` | 40 | 0.085299 | 0.006407 |
| `B/parity_01` | 40 | 0.145114 | 0.014643 |
| `B/parity_10` | 40 | 0.317870 | 0.026101 |
| `B/parity_11` | 40 | 0.191413 | 0.018398 |

In total, `119/120` profiles and `479/480` measurement groups are admitted.
Variants include `2395` admissions, `1` refusals and `4` not-run states.
Registrations count `88` admissions and `8` unavailable states.
Read `A/B` errors by scene and group, without a global statistic mixing noise and no noise.
Zeros in `A` belong to this noiseless calculation; they are not zero physical uncertainty.
Notation `e-11`, if present, means multiply by ten to the power minus eleven.
A `null` statistic is not zero; a small value is not zero physical bias.
File `C` rows remain descriptive for centre errors; their targets concern the local defect and its propagation.

Outside `E0`, `A/B` count `56` admitted registrations out of `56` and `14` admitted epochs out of `14`.
Maximum mapping error is `0.310254` pixel across `280` invented true probes.
This error replaces neither centre errors nor training/control residuals.
The `11` admitted `E0` identities are constructed and non-independent.
Deliberately introduced refusals are not a performance rate on real observations.

The report states `complete=true` and `exit_code=0`.
`synthetic_image_pipeline_targets_passed=true` and `synthetic_image_pipeline_qualified=true` describe only this guided NPY domain.
The registration parent retains `pixel_pipeline_qualified=false` for its own coordinate contract.
The new driver evaluates assembly on synthetic images without rewriting that parent marker.
`fits_reader_qualified=false` and `real_images_authorized=false` stay retained without a real-data receipt.
Replaying these now-known answers creates no new independent reserved exercise.



## 4. Distinguish targets from results

| Domain | Targets fixed before calculation, without presumed success |
|---|---|
| `A/B` measurements | `80` accepted profiles, `320` accepted groups and `1600` accepted variants |
| `A/B` centre errors | Maximum `<=0.5` pixel and median-bias norm `<=0.15` pixel per scene and group |
| `A/B` registration outside `E0` | `56/56` groups, `14/14` epochs and maximum error `<=0.5` pixel across `280` true probes |
| `C` measurements | Refuse `F2/parity_10/E0`, four variants not run; admit `39` other profiles and `159` other groups |
| `C` registration | Eight unavailable `parity_10` states; `24` other states accepted |
| Measurement totals | `119` accepted profiles and `479` accepted groups |
| Registration totals | `88` accepted, `8` unavailable; `11` constructed `E0` identities |

A centre error compares the fitted centre with its own group’s invented answer.
A mapping error compares transformed true positions with true reference positions.
Training and control residuals use measurements; they are not those two truth errors.
Median bias combines median `x` and `y` errors; its norm is the length of that vector.
Errors and biases remain separated by scene and group.
A small pooled statistic establishes no zero physical bias.
No intergroup covariance or complete physical uncertainty is qualified.

## 5. Troubleshoot and read scope

| Symptom | Action and result to check |
|---|---|
| Output already exists | Retain the attempt; choose a new output |
| Wrong mask or different hash | Retain the incident; do not interpret a normal report |
| Insufficient background in C/E0/F2 | Read the relevant group and four not-run states |
| Later measurements admitted, registration unavailable | Check the reference; it is not replaced |
| E0 seems perfect | Retain the non-independent identity marker |
| Comparison code `2` | Read `complete`, targets and message before concluding interruption |

`complete` describes execution; scientific targets are a separate state.
`synthetic_image_pipeline_targets_passed` reports this precise guided synthetic domain’s targets.
`synthetic_image_pipeline_qualified` repeats that verdict with only this scope.
Parent markers retain their limited contracts; they do not contradict the assembled verdict.
`fits_reader_qualified=false` and `real_images_authorized=false` remain explicit, without a real-data receipt.
Success qualifies neither automatic detection, sky accuracy, UTC clock, moving object nor real-refusal cause.
UTC is a time reference; this benchmark checks no clock.
A future real-copy trial still needs separate scope and criteria.
Milestone `T1` and the archive survey remain open.

**Short check.** Does an admitted NPY pipeline qualify FITS reading? Answer: no.
These are different scopes.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No beginner trial, accessibility audit or conformity certificate is claimed.
