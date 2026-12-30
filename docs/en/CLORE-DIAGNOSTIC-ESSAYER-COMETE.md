# Close the diagnosis, then test the local comet

[French source](../CLORE-DIAGNOSTIC-ESSAYER-COMETE.md).

**Goal.** Finish examining the two refused measurements, then try automatic search on eight preselected local copies.
This workflow delivers a closure sheet and a visible result, including possible refusals.
It accompanies `0.17.0-alpha.40`, equivalent to package version `0.17.0a40`.
The [S36 plan](../../ROADMAP.en.md#t1-s2d-36--close-the-two-refusals-then-test-the-local-comet) precedes code.
**Status: accounting diagnosis closed; real trial completed with point and diffuse searches unavailable.** Raw views are retained.

The tutorial targets beginners aged 10 and older with support.
This goal is not a verified school level or a child trial.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) guide both versions without a global conformity claim.

## 1. Understand the two parts

Imagine a calculation written in a notebook, then eight photos to examine.
Checking the notebook addition does not show that the photo represents the expected object.
We first finish that check, then keep it separate from the image trial.

| Part | Expected result | Limit |
|---|---|---|
| A — Closure | Sheet of four retained cases: two refusals and two accepted controls | Arithmetic consistency without uncertainty validation |
| B — Local trial | Automatic proposals, comparison after search, sheet and GIF or explained refusal | Exploratory trial without discovery or confirmed identification |

A **frame** is an image taken during an exposure.
An **epoch** means one of the eight selected frames here.
A **native pixel** is a cell of the original image before enlargement or display registration.
A **SHA-256 hash** identifies file bytes to check integrity.
**Registration** places stars from several images in the same coordinate system.

![Entirely fictional diagram: four-case closure, eight copies, search without a supplied region and visible result with its limits](../images/diagnostic-comete-t1.svg)

**Read without the image.** The first block completes the four-case arithmetic check.
The second retains eight hash-identified local copies.
The third seeks points, diffuse shapes and streaks without receiving the expected region.
The fourth compares saved proposals with that region.
The last retains views and their strict, weak or refused status.
The drawing describes the method; it represents no screenshot, real photo or obtained result.

## 2. Prepare the workshop

Follow the [installation guide](../../INSTALL.en.md) and open PowerShell at this project copy’s root.
The commands below create only fictional data in fresh directories under `local/`.
`GAR_BENCHMARK_BASE` sets the base to the current project copy.
This directory keeps trials and evidence outside GitHub.
Scripts remain experimental; they are not `gar` subcommands.

Keep past trials, engines, thresholds and parameters unchanged.
The real workflow uses only the eight already designated T1 copies, without USB, another FITS or astronomical query.
These frames differ from the eight frames of the [earlier positive control](CONTROLE-POSITIF-REEL.md).
Its Horizons reference is not substituted for these new epochs; its configuration and rate refusals remain retained.
The previously refused PRF profile is not readmitted by this workflow.

Have the actual process resources monitored before launch, then during execution.
The budget remains `600` seconds, peak memory below `4` GiB and more than `1` GiB of free RAM.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
Drive C: retains more than `3` GiB free, with a `512` MiB provision for outputs.
`float64` means a numeric format occupying eight bytes per value here.
The estimate for all eight `float64` planes remains at most `256` MiB before pixels.
Links that redirect elsewhere are refused; no source archive is scanned.
An insufficient or unknown resource remains a refusal without lowering the reserve.
If the process is stopped, retain partial products and report any missing final receipt.

## 3. Part A — finish checking the notebook

**Covariance** is a table describing linked variations between parameters.
The centre block is its small part for the two centre coordinates.
This stage rereads the retained table; it calculates no new covariance.
It checks dimensions, finite values, matching blocks and retained symmetry.
Dimensions give the number of rows and columns.
A finite value represents an ordinary number without infinite or undefined values.
A symmetric table has the same numbers on each side of its diagonal.

A scalar is one number here, the recorded centre error.
The lower triangle contains the diagonal and cells below it.
The error-scalar formula follows this lower triangle, as the historical routine does.
It does not silently fix an inconsistent table.
The accounting comparison retains relative tolerance `1e-10` and absolute tolerance `1e-12`.
These tolerances check numerical agreement; they change no scientific threshold.
The sourced historical rule remains `error > .5` and each original decision stays retained.

No new profile, fit, Jacobian, gradient, inversion or stopping diagnostic is calculated.
A Jacobian describes model changes with its parameters here; we do not reconstruct it.
Unrecorded execution options stay not found.
A static rule describes code; it does not prove options actually used.

1. Create the fictional closure notebook.

```powershell
$ErrorActionPreference = 'Stop'
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --make-demo local/demo-cloture-t1
$LASTEXITCODE
```

**Expected result.** Code is `0` and `local/demo-cloture-t1/plan.json` exists.
Cases are invented; they contain no new real measurement.

2. Check fictional case consistency.

```powershell
$planCloture = 'local/demo-cloture-t1/plan.json'
$shaCloture = (Get-FileHash $planCloture -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --plan $planCloture --expected-plan-sha $shaCloture --output local/demo-cloture-t1-resultat
$LASTEXITCODE
```

**Expected result.** The fresh output contains `closure.json` and bilingual `report.md`.
The schema is `gar-stellar-diagnosis-closure-1`.
Code `0` indicates complete delivery; it can retain scientific refusals.
Code `2` signals an error, incomplete output or integrity problem.

## 4. Part B — search before comparing

The engine receives only pixels, identifiers and declared seconds between frames.
It receives no target name, expected region, ephemeris or target header.
An **ephemeris** is a table of predicted positions for selected dates.
Proposals are saved before comparison with the already known region.
Since the data were already seen, this trial remains exploratory; it is not blind validation.

The existing engine searches for moving points, diffuse shapes and streaks.
A streak can also come from an aircraft, another satellite or an artifact.
Image addition after shifting, called *shift-and-stack*, remains disabled.
Parameters are fixed before the trial; no threshold or profile is adapted to the result.

Exploratory mode retains strict criteria and its existing weak branch.
Weak registration becomes neither a passed strict control nor demonstrated absolute precision.
Historical T1-S1 strict refusals remain unchanged.
An unavailable profile never becomes a completed search with zero proposals.

3. Create the eight fictional images.

```powershell
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --make-demo local/demo-comete-t1
$LASTEXITCODE
```

**Expected result.** Code is `0` and `local/demo-comete-t1/plan.json` exists.
The factory creates eight fictional `512×512` FITS frames with `48` stars and an invented diffuse shape.
`truth.json` retains answers separately; the engine does not read this file.
No personal image or external reference is used in this factory.

4. Run the fictional trial with its identified plan.

```powershell
$planComete = 'local/demo-comete-t1/plan.json'
$shaComete = (Get-FileHash $planComete -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --plan $planComete --expected-plan-sha $shaComete --output local/demo-comete-t1-resultat
$LASTEXITCODE
```

**Expected result.** Output contains `trial.json`, `blind-result.json`, `region-comparison.json` and `report.md`.
The main report schema is `gar-local-comet-trial-1`.
`blind-result.json` retains proposals before comparison; its name does not make already seen data blind.
Code `0` indicates complete delivery, even with scientific refusals; code `2` signals an error or incomplete output.

### Understand comparison after search

The historical region of the first frame retains a radius of `160` native pixels.
The fictional exercise uses its own `40`-pixel radius without replacing this historical region.
The real plan requires `post_search_region_source`, the link and hash of the historical document describing its region.
This evidence must match the first selected copy; it supplies no target to the engine.
The fictional exercise can omit this real evidence.
The region only compares proposals after saving; it is not supplied to the detector.
If a track includes this frame, comparison uses its native centre.
Otherwise, a calculated position at the initial time is an extrapolation: a prediction outside the available measurements.
This prediction does not become an actually measured position in the first frame.

A compatible region can contain several proposals, an artifact or a confused match.
Compatibility confirms no identity, qualified natural recovery or new discovery.
One region does not provide eight independent true positions.
Times remain declared; no angular speed, UTC qualification or absolute astrometry is inferred.

## 5. Read both sheets and the visible result

5. Read the closure sheet.

```powershell
Get-Content local/demo-cloture-t1-resultat/report.md
```

**Check.** Distinguish established, consistent, not found and not demonstrated.
A consistent calculation proves neither valid covariance, reached optimum nor a physical cause of refusal.
An optimum is a point where the model finds no further local improvement under its conditions here.

6. Read the trial outcome.

```powershell
Get-Content local/demo-comete-t1-resultat/report.md
```

**Check.** Retain unavailable profiles, proposals outside the region, ambiguities and reached limits.
No interesting candidate is guaranteed.

7. Open `raw-montage.png` in the fresh fictional output.

**Check.** All eight raw epochs remain represented, even if registration is refused.
The `raw.gif` animation presents the same views at an artificial cadence of `700` milliseconds.
The fixed sheet remains available without animation.

![Sheet of eight entirely fictional images: invented stars and a diffuse shape shifted between epochs](../images/comete-fictive-s36.png)

**Entirely fictional example.** The eight panels come from the S36 factory, without a Seestar photo or identified star in the sky.
The PNG is an exact copy of `raw-montage.png`, without editing.
**Read without the image.** Four rows of two views show epochs `0` to `7` in reading order.
The larger diffuse shape moves slightly right and down; fine points remain fixed in this factory.
This change is invented; its visibility does not measure performance on your photos.

Files `aligned-montage.png` and `aligned.gif` exist only if all models permit this display.
Their strict or weak status stays visible; a refused model is not replaced by forced alignment.
Each frame uses its `5` and `99.5` percentiles for display.
A percentile is a limit calculated from the rank of sorted values.
This contrast varies per frame for readability; it does not measure physical brightness variation.
Renders do not change pixels supplied to the engine.

| Symptom | Action and checkable result |
|---|---|
| Changed copy or different hash | Retain refusal; do not replace the expected hash |
| Inconsistent table | Retain the error; do not repair values |
| Weak registration | Read its limitation; do not label it strict |
| Refused registration | Retain raw views and reason |
| Unavailable profile | Retain this state; do not announce zero detections |
| Multiple proposals inside the region | Retain ambiguity; do not choose a favorable identity |
| Insufficient resource | Retain the trace and any missing final receipt |

New real reports and media stay private under `local/`; public illustrations are fictional.
The [journal](../../JOURNAL-CANDIDATS.md) retains three plausible unconfirmed known-satellite associations and its weak unidentified trace.
A comet trial does not turn these past hypotheses into discoveries.
The [S35 outcome](LECTURE-MEMOIRE-T1.md) retains its evidence; this chapter does not repeat its document recovery.

## 6. Outcome of 30 December 2026

**Software checks completed.** The clean copy passes `55` tests; both fictional workflows finish with code `0`.
Sources published at commit `ccb0b3a` stay frozen during trials.
Separate internal reviews pass; they do not constitute independent scientific validation.

### Verified fictional results

| Check | Retained result |
|---|---|
| Closure | `4` consistent cases: `2` original refusals and `2` original admissions retained |
| Search proposals | `50` proposals saved before comparison |
| Region comparison | `20` compatible proposals, with ambiguity retained |
| Comparison with separate answers | At least `1` track covers the `8` centres with maximum deviation of `3` pixels |
| Media | `4` files: raw and registered sheets, raw and registered GIFs |

Fictional answers are compared after proposals are frozen; they are not supplied to the engine.
Fictional GIFs retain `8` views at `700` milliseconds each.
Multiple compatibilities are not resolved to announce a favorable identity.
These results describe the invented exercise; they do not prove performance on real photos.
The public sheet above is the unchanged copy of the fictional result, without a personal image.

### Real closure: accounting diagnosis closed

Retained numbers agree with their historical rule; original decisions and refusals stay retained.
This accounting check finishes the planned diagnosis without a new fit.
Unrecorded execution options stay not found.
Uncertainty validity, optimum and physical cause remain not demonstrated.
The closure report and detailed evidence stay private.

### Real trial: completed, with searches unavailable

The technical trial is completed and reviewed; the search result remains partial.
Point and diffuse-shape searches are unavailable because no registration models were admitted by their controls.
These profiles therefore did not evaluate their ability to recover the comet on this set.
This unavailability proves neither object absence nor failed recovery after an executed search.

Raw views are retained for local inspection; registered views remain unavailable.
No comet motion is measured or qualified by these views.
Integrity checks and guards pass; new real evidence and media stay private.
Separate internal reviews confirm delivery and its limits without confirmed astronomical identification.

Thresholds, parameters, engines and historical trials remain unchanged.
No tuning or new trial takes place after the result.
CP28, PRF and strict-control refusals remain retained.
No qualified natural recovery, new discovery or measurement readmission is announced.
