# Build registration, then check it

[French source](../RECALAGE-CONTROLE.md).

**Goal.** Build image placement with training stars, then check it with separate controls.
This REG-01 contract retains the six historical criteria and provides an explicit stop when conditions are insufficient.
It accompanies `0.17.0-alpha.42`, equivalent to package version `0.17.0a42`.
**Status: component delivered; real control blocked before fitting.** No new real registration or comet recovery success is announced.

This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level or a child trial.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable without a global conformity claim.
The [REG-01 plan of 1 January 2027](../../ROADMAP.en.md#reg-01--controlled-registration-contract-1-january-2027) precedes code.
The coordinator reread the private project guide on 1 January 2027.
No private Drive link or guide content is redistributed.

## 1. Understand the overlay and controls

Imagine two sheets carrying the same points.
One group helps rotate and move an overlay to align the sheets.
Another group then checks placement without moving the overlay to improve its own result.
If those controls fail, refusal is retained.

**Registration** places stars from two images in one coordinate system.
**Rigid registration** uses rotation and translation without stretching the overlay.
A **pair** associates two positions assumed to represent the same star in the source and reference images.
An **identifier** is a label distinguishing a declared star in each image.
**Training pairs** build the model; **control stars** check it afterward.
A **native pixel** is a cell of the original image before enlargement for viewing.

![Conceptual diagram: supplied pairs, disjoint training and controls, rigid model then checks and retained decision](../images/recalage-controle.svg)

**Read without the image.** Supplied pairs are checked before fitting, then separated into training and controls.
Only training builds rotation and translation.
The model and controls then enter the checks; no control returns to fitting.
The decision retains a controlled model or explained refusal.
Numbers state contract conditions, not a result measured on photos.
The drawing is conceptual, without a screenshot or observation data.

## 2. Read the contract before computation

| Field | REG-01 contract |
|---|---|
| Objective | Prevent placement without sufficient controls from being presented as usable |
| Deliverable | Separate module, fictional tests, reproducible example and outcome from retained reports |
| Acceptance criterion | Six criteria met, or explained stop before fitting when a necessary condition fails |
| Steps | Check pairs, separate roles, fit, check and retain the decision |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Supplied pairs with provenance and roles declared before computation |

The new module `src/gar/controlled_registration.py` does not detect stars or match them automatically.
It receives supplied pairs; their physical identity remains an assumption to check.
It does not manufacture positional truth from the model it evaluates.
Source and reference identifiers must be unique; training and controls share no declared star.

Distinct labels alone do not prove physical independence of stars or correct matching.
Pair provenance must explain how pairs were obtained.
A pair derived from the evaluated model does not become independent truth through a new label.
An image compared with itself provides no independent registration control.

Before fitting, positions must be finite and inside their two images.
A finite value is an ordinary number without infinite or undefined values.
Points needed for geometry must not all lie on one straight line.
Controls must be spread across the image; a small tight group does not control the whole field.
No control is removed after its result and no variant is chosen through its errors.

## 3. Retain the six historical criteria

A **residual** is the difference between associated positions after registration.
The **median** divides sorted differences into two equal groups.
The **P95** is a value that `95` % of differences do not exceed.
Distances remain in native pixels; they do not give absolute precision on the sky.
An association is counted if its difference stays within the historical `3`-pixel radius.
Residuals of all controls stay retained, including those outside this radius.
Counting does not remove bad controls from error calculations.

| Criterion | Retained limit |
|---|---|
| Training associations within the historical radius | At least `20` |
| Control associations within the historical radius | At least `10` |
| Median control residual | At most `0.75` native pixel |
| P95 control residual | At most `1.5` native pixels |
| Occupied cells in the `3×3` grid | At least `6` |
| Occupied quadrants | All `4` |

A `3×3` grid divides the image into nine cells.
Quadrants are its four large areas: upper left, upper right, lower left and lower right.
Coverage checks control distribution without replacing error checks.
Every criterion remains necessary; a small residual cannot compensate for missing controls.
Historical detectors, brightness thresholds, masks and engines remain unchanged.

### Why count before fitting?

The producer is the program recording the detection list.
A detection is a point reported by the detector without automatically confirmed star identity.
Disjoint groups require at least `20 + 10 = 30` distinct associations.
If the producer’s complete catalog contains fewer than `30` detections, that partition is impossible from its positions alone.
Reaching `30` guarantees neither correct matches, geometry nor acceptable errors.
This bound is a necessary condition, not model qualification.
The new contract retains group minima without imposing the historical split fraction.
Stopping before fitting does not mean a new model was calculated and then refused.

## 4. Repeat the entirely fictional example

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The example uses invented positions without a Seestar photo, FITS or external catalog.
The script remains an example; it is not a new `gar` subcommand.
Choose a fresh output directory under `local/`, then retain earlier trials.

1. Run the fictional demonstration.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/controlled_registration_demo.py --output local/reg01-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` when the example is produced.
Output contains `result.json`, with an accepted case and perturbed controls producing refusal.
Training positions stay identical across these cases; controls do not choose the model.
The overall report states `input_kind: synthetic`; each result follows schema `gar-controlled-registration-1`.
Its cases are `accepted` and `perturbed_controls`.
Controls in the second case are shifted by `2` pixels without moving training positions.

2. Read report states and metrics.

```powershell
Get-Content -LiteralPath local/reg01-demo/result.json
```


**Check.** Acceptance requires all six criteria; perturbed controls stay retained with their differences.
An explained refusal is an expected result in this exercise.
Fictional success does not qualify star identity or registration of real photos.
`model_usable` describes conditional acceptance; `fit_performed` states whether fitting actually took place.
`criteria` retains limits; `metrics` retains differences and `gates` the six decisions.
If stopping precedes fitting, metrics can be missing; their absence is not a measured zero.

3. Retain output before any new trial.

**Check.** An existing destination is refused; no past report is deleted or replaced.
Use a new directory name for another authorized demonstration.
This rule does not permit repeating real trials after their result to choose the best case.

## 5. Read the real portion’s scope

The real portion rereads only counts from S36 models already retained in their JSON reports.
JSON is a text format organizing data into fields.
Indices must form the complete contiguous partition recorded by the producer.
Contiguous means no gaps here, from index `0` to the last record.
Arbitrary lists do not prove this completeness; provenance must establish it.
This bound concerns recorded detections, not every star in the sky.
No new FITS, catalog, detector or real fit is needed for this bound.
Report hashes before and after reading check that it stays unchanged.
A hash is a code calculated from a file’s bytes.

The outcome separates necessary bound, actually measured model and qualification.
A reference identity and missing metric do not become passed controls.
Positions are not reconstructed from historical models to invent controls.
New real details stay private; only general status may be published after review.
This mission starts neither COM-01, a new comet-image reading nor an archive survey.
The [S36 outcome](CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) retains unavailable searches and private raw views.

## 6. Troubleshoot without changing criteria

| Symptom | Action and checkable result |
|---|---|
| Existing output | Choose a fresh directory; retain the previous output |
| Repeated identifier or mixed groups | Retain refusal; check provenance and roles before another contract |
| Position outside image or nonfinite | Retain the error; do not invent a valid position |
| Concentrated controls or aligned points | Retain geometry refusal; do not declare the field controlled |
| Too few detections | Retain the necessary stop before fitting |
| Excessive residual | Retain refusal; do not remove a control after its result |
| Unknown pair identity | Retain the assumption; do not announce confirmed matching |
| Accepted fictional case | Read its scope; do not infer natural recovery |

This guide makes no threshold change, new weak profile or historical readmission.
The [roadmap rules](REVISION-ROADMAP.md) distinguish delivery, fictional trial, real trial and scientific qualification.
Supplied positions do not prove their physical independence.

## 7. Outcome of 1 January 2027

**Component delivered; real control blocked before fitting.** The `50` tests of the new component and historical registration pass.
This outcome retains the distinction between known fictional positions and real pair identities still to establish.

### Reproduced fictional example

`result.json` states `input_kind: synthetic`.
Case `accepted` has status `accepted_conditional_on_pairs`; all six criteria pass under the supplied-pair assumption.
Case `perturbed_controls` has status `refused` after controls are shifted by `2` pixels.
Model matrices remain identical between the two cases: controls did not participate in fitting.
All their differences stay retained; no bad control is hidden to improve statistics.

This success checks the fictional case and expected refusal.
It proves neither physical independence of supplied pairs, absolute precision nor capability on real photos.

### Real outcome limited to retained counts

Assuming the producer recorded the complete catalog, stored counts remain below the necessary bound for a `20 + 10` partition.
Real control is therefore blocked before any new fit; no new real model is calculated.
This insufficient count does not prove an absence of stars in the sky.
The reference is distinguished from frames to check; self-comparison is not independent control.
Missing metrics stay unknown without replacement by zeros.
Detailed real counts, reports and paths stay private; the input report remains unchanged.

No FITS was reread for this outcome, and historical engines and thresholds stay unchanged.
COM-01 is not executed; natural comet recovery remains blocked and unqualified.
The REG-01 delivery criterion is met through the component and documented stop without qualifying real registration.

### Proposed next step, not executed

`REG-02` proposes obtaining enough actually measured stars with positions not manufactured from the evaluated model.
Its future contract retains historical engines and thresholds.
This proposal is neither an executed new selection, a new detector nor implicit permission to restart COM-01.
The [current roadmap](../../ROADMAP.en.md) retains its conditions and dependencies.
