# Replay historical registration on eight copies

[Version française](../REJEU-RECALAGE-HISTORIQUE.md).

**Purpose.** Measure stellar centres and check seven registrations to the first frame of an already selected window.
A **frame** is an image taken during an exposure.
A **window** here groups eight frames whose copies and headers were checked in REG-09.
REG-10 retains this window, its order and its first reference.
It accompanies `0.17.0-alpha.51`, package equivalent `0.17.0a51`.
**Status: bounded replay complete; seven relative registrations accepted, historical models reproduced exactly.**

The [REG-10 plan](../../ROADMAP.en.md#reg-10--bounded-historical-registration-replay-1-january-2027) precedes code.
The coordinator reread the private Google Drive guide; its contents and private link are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to the French and English paths.
The learning objective targets beginners aged 10 with assistance; no child trial or school level is declared verified.

## 1. Understand what changes

**Registration** finds a rotation and shift to superimpose two images.
A **stellar centre** is a measured image position; it is not a star identified through an external catalogue.
A **reference** is the image supplying the common coordinate system.

| Step | Work performed | Retained limit |
|---|---|---|
| REG-09 | Check copy bytes and headers | No pixels decoded and no registration executed |
| REG-10 | Decode images, measure their centres and calculate registrations | No moving-object search or COM-01 processing |
| Future step | Examine an astronomical signal under its own contract | No natural result announced by this replay alone |

**Decode** here means converting FITS bytes into pixel values that calculations can use.
A **FITS** file retains these pixels and their acquisition information.
The **sealed contract** fixes files, hashes, parameters and expected sources.
A **hash** is a computed summary of bytes used to check that a file stays identical.

![Entirely fictional diagram: eight fixed copies, detection, seven registrations, frozen outcomes then comparison with the saved report](../images/rejeu-recalage-historique.svg)

**Read without the image.** Eight copies and one fixed reference enter the replay.
The loader checks their headers, then decodes each image once.
The detector measures centres in all eight frames.
If a detection fails, fitting stays blocked.
Otherwise, seven independent registrations are attempted to the first frame.
New outcomes are frozen before comparison with previous models.
Passing the criteria concerns only relative stellar registration.
The drawing explains this method; it represents no photograph or real output.

## 2. Retain inputs and historical functions

REG-10 rereads four explicitly sealed JSON files: contract, preparation report, preparation manifest and historical window report.
A **JSON** file contains named values that the program can read again.
The program checks hashes and links between their identities.
Eight identities associate a hash with an **HDU** number, a FITS component.
For this window, the primary HDU is numbered `0`.

Order, local paths, metadata and first reference stay those of the contract.
No frame, reference or method is replaced after refusal.
External source paths remain labels; they are not followed.
No USB access or external astronomical catalogue is needed.

The REG-09 contract stays intact with its historical state `sealed_not_executed`.
The REG-10 mandate authorizes this separate replay; it does not rewrite that old file.
Exact source hashes prevent a modified engine from being presented as the retained engine.
Previous reports and models stay intact.

## 3. Follow computation without a moving-object search

Historical loader `_load_images` runs its preflight before pixel arrays.
It checks common native dimensions and its loading budget.
A **native pixel** is a pixel in the original image coordinate system.

Each FITS opens once to check the header, then once to decode pixels.
There are therefore two FITS openings per copy, but only one decoding of its image.
Files are opened read-only; no FITS is written.
Copy hashes are checked before and after.

Historical function `gar.registration.detect` is called once per frame.
Centres and statistics are retained in brightness order.
If a detection is refused, no fitting starts.
The refusal triggers no trial with another profile.

If all eight detections succeed, `gar.archive_processing.fit_registration` is called once for each of the seven other frames.
The first frame remains an identity reference, not a successful control.
Seven trials are planned before computation; they do not seek a more favourable window.
A per-frame exception is retained without a second profile or reference trial.
A resource error interrupts the mission; unexecuted states remain visible in progress.

The program never calls `process_window`.
It searches for no moving points, diffuse shapes or streaks.
It does not shift pixels through interpolation or run COM-01.
**Interpolation** calculates values between pixels; this step does not use it.

## 4. Check criteria without relaxing them

**Training** pairs calculate the model; **control** pairs then measure its errors.
The historical method reserves controls before model search.
They do not participate in fitting.
These controls are not an independent validation of physical stellar identity.

| Historical item | Retained value |
|---|---:|
| Centres used for triangles | At most `80` |
| Tolerance between triangle lengths | `2` pixels |
| Hypotheses | At most `1000` |
| Association radius | `3` pixels |
| Training pairs | At least `20` |
| Control pairs | At least `10` |
| Median control error | At most `0.75` native pixel |
| 95th-percentile error | At most `1.5` native pixels |
| Cells occupied by controls | At least `6` |
| Quadrants occupied by controls | `4` |

The **median** separates errors into two halves.
The **95th percentile** is a value below which 95% of the considered errors fall.
A **cell** is a box in the spatial grid; a **quadrant** is one quarter of the image.
Other historical parameters also stay unchanged.
A refused outcome retains its errors and reasons; no threshold is raised to make it pass.

Passing six criteria concerns relative stellar registration of this window.
It qualifies neither **UTC** times, absolute astrometry nor a natural object.
UTC means Coordinated Universal Time.
**Absolute astrometry** connects measurements to celestial coordinates; this replay does not validate it.
No result from this trial alone announces a discovery.

## 5. Compare after freezing new outcomes

Previous models do not supply the new calculation.
Centres come from decoded pixels; historical functions calculate seven new outcomes.
These outcomes are frozen before comparison with the saved report for the same window.

The summary distinguishes exact equality, maximum numerical differences and verdict changes.
A difference triggers neither refitting nor selection of a better outcome.
Agreement with the cache checks replay reproducibility; it creates no independent astronomical truth.
Historical outcomes are never replaced.

## 6. Repeat the entirely fictional exercise

**Audience.** Assisted beginners who want to follow registration without using the user's photographs.
**Prerequisites.** A local repository copy, PowerShell and the Python environment described in [INSTALL.md](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new; retain previous results.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/registration_replay_demo.py --output local/reg10-demo
```

**Expected result.** A local directory contains eight fully synthetic stellar FITS files and replay reports.
Eight `512 × 512` images contain `64` fictional Gaussian sources and noise.
A **Gaussian source** is a small spot whose brightness decreases around its centre.
True positions and shifts belong only to this simulation.
They remain separate from computed answers and select no real outcome.
File `truth.json` is saved after the outcome; it supplies neither detector nor registration.
Previous comparison models are declared to simulate a saved report; they do not come from an earlier fit.
The exercise contains no photograph or new astronomical measurement.
Fictional preparation reads eight headers before replay; these reads stay distinct from replay’s sixteen FITS openings.

2. Display states of all eight frames.

```powershell
(Get-Content -LiteralPath local/reg10-demo/run/result.json -Raw | ConvertFrom-Json).replay.frames |
    Select-Object epoch, detection_status, model_status
```

**Expected result.** Each frame retains measured centres or a refusal reason.
A missing state never becomes a success.

3. Display the complete result.

```powershell
Get-Content -LiteralPath local/reg10-demo/run/result.json
```

**Expected result.** The first frame remains a separate identity reference.
Each of the seven other frames has an outcome or explicit refusal.

4. Display the frozen-result hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg10-demo/run/replay.json
```

**Expected result.** Field `Hash` matches `replay_sha256`, ignoring letter case.
Retain any difference; never replace the expected hash.

5. Read `comparison.frames` in the displayed complete result.

**Expected result.** The summary reports agreements and differences without replacing the new or old calculation.
The same commands, units and limits apply to the English path.
[Demonstration sources](../../examples/registration_replay_demo.py) and [tests](../../tests/test_registration_replay.py) remain available.

### Find evidence in the JSON

`run/result.json` uses schema `gar-bounded-registration-run-1`.
It retains `replay`, comparison and integrity checks.
`replay.status=registration_complete` means planned trials were accounted for, not that all of them passed.
`replay.registration_passed` indicates whether all seven outcomes meet retained criteria.
`detector_calls` counts detection calls; `fit_calls` counts fitting calls.

In `replay.frames`, each frame retains `detection_status` and `model_status`.
`native_centres` and `statistics` describe centres measured by the historical detector.
`reference_identity` separates the reference from other frames' `accepted`, `refused` and `refused_exception` states.
`criteria_check.gates` retains six reread criteria without threshold changes.
`fit_performed=null` means that actual fitting remains unknown after an exception.
This value is neither success nor zero.

`run/replay.json` retains the outcome frozen before comparison.
Its hash is recorded in `replay_sha256`.
`comparison.frames` describes `exact_model_equal`, `maximum_numeric_difference` and `numeric_leaves_compared`.
Old and new flags stay separate; no difference selects a better outcome.
The maximum difference summarizes common numeric values; it mixes their units and does not alone measure an error in pixels.
`run/progress.json` retains successive states or the stop without automatic resumption.

`eligible_for_next_step` describes only this step's software gate.
It does not itself authorize further astronomical searches.
`new_candidate_search`, `COM01_executed`, `clock_qualified` and `absolute_astrometry_qualified` remain `false`.
The REG-09 contract stays intact; `old_contract_unchanged` and `copies_unchanged` record checks.

## 7. Respect limits and troubleshoot

| Item | REG-10 limit |
|---|---:|
| Windows executed | `1` |
| Frames | `8` |
| Sealed JSON files | `4` |
| One JSON size | At most `8` MiB |
| Combined JSON size | At most `32` MiB |
| One FITS copy size | At most `32` MiB |
| Combined copy size | At most `256` MiB |
| Pixel decoding | Once per copy |
| Monitored runtime | At most `600` seconds |
| Process memory | Below `4` GiB |
| Free RAM | Above `1` GiB |
| Free disk | Above `3` GiB |

The [REG-10 reader](../../examples/run_registration_replay.py) retains progress and outcomes in a fresh local output.
Unexecuted states retain their reasons; no automatic retry is planned.
Real reports, images, centres and observation details stay private under `local/`.
Public illustrations are fictional and described in text.

| Symptom | Action and checkable result |
|---|---|
| Python command not found | Repeat installation; check that the local environment exists |
| Output directory already present | Choose another fresh directory; retain previous results |
| Copy or source differs from contract | Retain pre-pixel refusal; never replace its hash |
| Loading budget refused | Retain reason; never raise limits |
| Detection refused | Read reason; check that fitting remains unexecuted |
| Fit refused | Retain metrics; change no profile or reference |
| Resource stop | Retain progress; never retry automatically |
| Model differs from cache | Read comparison; retain both outcomes |
| Six criteria pass | Restrict conclusion to relative registration; announce no discovered object |

## 8. Outcome and checks

**Fictional trial executed.** Eight detections and seven fits succeeded on eight synthetic images.
Each image supplies `64` fictional centres; all seven computed models are accepted.
The first frame stays an identity reference.
Previous comparators are declared for this exercise; their differences are not a regression on real photographs.

**Bounded real trial complete.** Eight local copies were each decoded once.
Eight detector calls and seven registration calls completed; all seven models meet the six historical criteria.
The first frame stays an identity reference and does not count as a successful control.
Models reproduce exactly the values and types in the historical report; numerical differences are zero.
The new result was frozen before this comparison.
Copies, JSON inputs, previous contract, engines, thresholds and hypothesis limit stay intact.
Monitored time and memory limits were respected.
All `388` targeted and historical tests pass.
These software tests do not constitute astronomical qualification.
Detailed reports, images and real observation information stay private.
No new candidate, USB access, external catalogue, pixel shift or COM-01 processing belongs to this trial.

**Proposed next gate: REG-11.** Check the common field, then run a bounded search for passages in this window.
The **common field** is the sky area present in every selected frame.
This proposal retains historical engines and thresholds without an external catalogue.
The trial requires a new mandate and a published plan; no additional passage search has yet run.
Software checks and internal review do not constitute independent scientific validation.
A diagram or translation demonstrates no WCAG compliance, ISO audit or beginner trial.

[Tutorial chapter116](TUTORIEL.md#116-replay-historical-registration--reg-10) accompanies the exercise.
The [current roadmap](../../ROADMAP.en.md) distinguishes proposed, executed and still-open steps.
