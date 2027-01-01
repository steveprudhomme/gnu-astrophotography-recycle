# Measure centres with a local sky background

[French source](../SELECTION-ETOILES-LOCALES.md).

**Goal.** Measure centres separately in each image, then reserve controls before any model.
The REG-02 profile uses local background and noise with a retained historical comparison.
It accompanies `0.17.0-alpha.43`, equivalent to package version `0.17.0a43`.
**Status: measured catalogues delivered; reference insufficient and registration not qualified.** No matching or comet motion is announced.

The [REG-02 plan of 1 January 2027](../../ROADMAP.en.md#reg-02--separate-local-stellar-selection-1-january-2027) precedes code and real pixels.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This tutorial targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) guide both languages.

## 1. Understand the new stage

Imagine a sheet with one side more brightly lit than the other.
A small point stands out differently depending on the light around it.
We therefore estimate background near each region before seeking points.
This does not automatically turn a found point into a recognized star.

| Word | Meaning in this workflow |
|---|---|
| Frame | Image taken during an exposure |
| Native pixel | Cell of the original image before reduction or enlargement |
| Background | Estimated value around luminous sources |
| Noise | Variations used to measure a signal’s contrast |
| Mask | List of cells excluded from computation |
| Detected centre | Estimated position for a luminous shape; its identity remains to establish |
| Catalogue | List of centres measured in one image |
| Control | Centre reserved for a future check without building the future model |

A **pair** links two positions assumed to represent the same star in two images.
This stage produces catalogues, not such pairs.
The same index can identify different stars from one image to another.
Positions are not manufactured by transforming positions from a historical model.

![Conceptual diagram of the separate profile: masked pixels, local background and noise, detection with retained factor, native centres and reserved controls](../images/selection-etoiles-locales.svg)

**Read without the image.** Each image is processed separately.
Pixel blocks are reduced; invalid or saturated cells are excluded.
Local background is subtracted, then signal is divided by local noise before detection.
Centres return to native coordinates; a distributed quarter is reserved before any model.
Counts and coverage provide only a necessary gate for the next stage.
The drawing is fictional and conceptual; it represents neither a Seestar photo nor a real result.

## 2. Read the contract and its limits

| Field | REG-02 contract |
|---|---|
| Objective | Measure eligible centres when background varies |
| Deliverable | Catalogues, historical comparison, spatial partition and reproducible outcome |
| Acceptance criterion | Reproducible positions and explicit count/coverage gate, or documented refusal |
| Steps | Mask, reduce, estimate background and noise, detect, convert centres, reserve controls |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Selected verified copies; parameters fixed before real pixels |

The new module `src/gar/local_star_selection.py` stays separate from the historical detector.
The old profile runs as comparison without changes or tuning after results.
Threshold factor `5` remains retained.
The noise statistic changes: this same factor does not guarantee identical sensitivity.
An increased centre count proves neither better identities nor usable pairs.

This stage performs no automatic matching, registration, track or comet search.
It qualifies neither UTC timing, astrometry nor photometry.
Astrometry measures positions in the sky; photometry measures brightness.
Real catalogues and coordinates stay private.

## 3. Follow the fixed recipe

### Reduce and mask

The mean of each native `2×2` block gives one reduced cell.
A whole block is masked as soon as one pixel is nonfinite or reaches `65000`.
The plane must be `2D`, with even sides of at least `128` pixels and at most `20000000` pixels in total.
A nonfinite value is infinite or undefined; an invented correction does not make it a valid pixel.
A masked cell does not count as a zero measurement.

### Estimate local background and noise

`Background2D` estimates background over meshes of `64×64` reduced cells.
A mesh is a computation region; it is not a new photo.
The median estimator uses the middle of sorted values.
A `3×3` median filter smooths neighboring values of that estimate.
Sigma clipping excludes extreme values from estimation: factor `3`, with at most `5` passes.
Meshes with more than `10` % masked cells are excluded under the recipe.
A nonfinite estimate or nonpositive noise remains masked.
These operations do not rewrite the original FITS.

Normalization compares signal with noise around it.
This formula explains computation; it is not an application command.

```text
signal_normalise = (image_reduite - fond_local) / bruit_local
```

The DAO detector then uses threshold `5` on this normalized image.
DAO names the point-source detector used by the project here.
Locally measured contrast is not calibrated physical brightness.

### Retain the other parameters

| Parameter | Retained value |
|---|---|
| Reduction | Mean of `2×2` blocks |
| Native saturation | `65000` |
| Initial DAO FWHM | `2` reduced cells |
| Detection separation | `4` reduced cells |
| Margin | `10` native pixels |
| Isolation | `8` native pixels |
| DAO shape filters | Same default values |

**FWHM** describes a shape’s width at half its height.
Conversion from reduced centre to native centre follows `2×centre + 0.5` on each axis.
Units and reduction remain explicit; a reduced centre is not directly a native coordinate.

## 4. Reserve controls before the model

Centres are sorted by normalized flux, then visited under a deterministic spatial-distribution rule.
Deterministic means that identical inputs produce identical choices.
Normalized flux serves ranking; it is not a calibrated magnitude.
A magnitude is a way to express brightness on a defined scale.

For a nonempty catalogue, the rule reserves one quarter of centres, rounded down, with at least `1` centre.
Rounding down retains only the integer part; an empty catalogue retains `0` controls.
The reserve is fixed before any fit.
It visits cells in a `3×3` grid and the four quadrants in the fixed order.
Other centres form the potential training group.
Identifiers and roles are local to each image.
Selecting two catalogues proves no correspondence between their centres.

| Necessary gate | Retained limit |
|---|---|
| Training centres | At least `20` |
| Control centres | At least `10` |
| Occupied control cells | At least `6` in the `3×3` grid |
| Occupied control quadrants | All `4` |

The total bound `20 + 10 = 30` remains necessary.
The fixed quarter partition must also reach its own training and control counts.
Having `30` centres therefore does not guarantee `10` reserved controls.
Even if these gates pass, pairs still need establishment and a future model needs checking.
The six [controlled-registration criteria](RECALAGE-CONTROLE.md) remain unchanged.
No control is selected after model errors or removed to improve results.

## 5. Repeat the fictional demonstration

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
Demonstration data are invented; they do not come from personal photos.
The script remains an example, not a `gar` subcommand.
Choose a fresh destination under `local/` and retain earlier directories.

1. Create and measure the fictional example.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/local_star_selection_demo.py --output local/reg02-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` and output contains `report.json`.
The report retains catalogues, counts and partition.
It compares the historical profile and new local method without guaranteeing an increased centre count.
The overall report states `input_kind: synthetic`.
Result `local` follows schema `gar-local-star-selection-1`; `historical_selected` retains the historical comparison.
`historical_selected: null` means comparison unavailable, not zero centres.
Answers in `injected_truth_native` are invented; they are not supplied to the selector during detection.

2. Read the demonstration report.

```powershell
Get-Content -LiteralPath local/reg02-demo/report.json
```

**Check.** Distinguish measured centres, reserved roles and the necessary gate.
Eligibility does not mean physical pairs are proven or registration already succeeded.
Fictional results do not qualify real copies.

| Field in result `local` | Meaning |
|---|---|
| `detected` | Centres reported before finite-value, margin and isolation filters |
| `selected` | Centres retained after those filters |
| `catalogue` | Local identifiers, native positions and normalized fluxes |
| `partition` | Training indices, control indices, coverage and gates |
| `partition.eligible_for_pairing` | Necessary count and coverage gate |
| `partition.pair_identity_verified` | `false`: no shared inter-image identity is verified |
| `partition.registration_qualified` | `false`: no registration is qualified |


3. Retain the obtained output.

**Check.** An existing destination is refused; no previous output is overwritten.
Use another name only for a new authorized exercise without tuning the method to the best result.

## 6. Understand the local-copy portion

Only the eight already selected S36 copies can feed the real portion.
The manifest retains authorized paths and hashes before pixels.
A hash identifies a file’s bytes to check integrity.
Hashes are checked again after processing without changing copies.
No USB, other FITS, archive scan or external catalog is used.
The target name and comet region are not supplied to the detector.

Loading retains at most one native plane at a time.
Monitoring retains the budget: `600` seconds, process memory below `4` GiB and free RAM above `1` GiB.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
Disk space remains above `3` GiB, with a `512` MiB provision.
An insufficient or unknown resource remains a refusal; the reserve is not lowered to finish.
Outputs stay fresh under `local/`; links redirecting elsewhere are refused.
If processing is stopped, retain partial results and any missing final evidence.

Private catalogues are measured independently in each image.
This does not show that their identifiers represent the same stars from frame to frame.
No position is obtained by transforming a model position to manufacture its own truth.
This batch executes neither COM-01 nor whole-archive processing.

## 7. Troubleshoot without changing the method

| Symptom | Action and checkable result |
|---|---|
| Existing output | Choose a fresh destination; retain the previous one |
| Changed copy or different hash | Retain refusal; do not replace the expected hash |
| Invalid background or noise | Retain the mask; do not invent a favorable estimate |
| Overmasked mesh | Retain exclusion and reason |
| Too few controls or insufficient coverage | Retain failed gate, even with a larger catalogue |
| More detected centres | Check quality and scope; do not infer identical sensitivity |
| Similar identifiers in two images | Keep catalogues separate; do not invent association |
| Insufficient resource | Retain stop and evidence; do not lower the reserve |

The [project roadmap](../../ROADMAP.en.md) separates component delivery and scientific qualification.
The [REG-01 outcome](RECALAGE-CONTROLE.md) retains its historical bound without turning it into real success.
Public illustrations are fictional; new real details and media stay private.

## 8. Outcome of 1 January 2027

**Measured catalogues delivered; registration not qualified.** The `72` targeted tests pass.
Historical engines and method parameters remain unchanged during the trial.
Factor `5` is retained; the different local statistic does not guarantee identical sensitivity to the historical profile.

### Entirely fictional example

`report.json` states `input_kind: synthetic`.
The strong demonstration retains `64` measured centres on the invented background.
Its partition contains `48` training centres and `16` controls, with `9` occupied cells and `4` quadrants.
The necessary gate passes; `pair_identity_verified` and `registration_qualified` remain `false`.
No inter-image pair or transformation is inferred from this eligibility.

In this case, `historical_selected` is `null` because the global profile supplies no admitted selection.
This value retains refusal; it never means zero centres actually measured.
A separate negative test with weaker fictional sources retains its insufficient gate.
Real-method parameters are not tuned to turn that weak case into success.
These results describe invented data without sensitivity or identity qualification on the real sky.

### General real outcome

Catalogues from authorized copies are measured and delivered privately.
The local profile retains more centres in each examined frame; the reference remains insufficient.
The set therefore still fails the necessary gate for the next stage.
An increased count guarantees neither true associations nor model controls.

The authorized trial finishes under monitoring with copy integrity preserved.
An initial launcher path error stays retained; correcting it changes no method parameter.
Precise real counts, coordinates, paths, catalogues and new evidence stay private.
No matching, new registration model, track or comet recovery is performed.
COM-01 is not executed; no natural positive control or new discovery is announced.

The REG-02 contract delivers measurement and its explicit gate, with insufficiency retained.
A separate stage must establish enough actually verified pairs and check their model before a qualified comet search.
This future stage is not executed by this guide.
