# Try a more closely spaced comet window

[Version française](../POSES-COMETE-RAPPROCHEES.md).

**Goal.** Select eight closely spaced local frames, then check their registration with historical rules.
A **frame** is an image taken during an exposure.
A **window** is the ordered group of eight frames used here.
**Registration** places their stars in a common coordinate system through rotation and translation.
This guide accompanies `0.17.0-alpha.56`, Python equivalent `0.17.0a56`.
**Status: fictional exercise and real trial completed; real registration refused, without an executed comet search.**

The [REG-15 plan](../../ROADMAP.en.md#reg-15--closely-spaced-comet-window-1-january-2027) was published before coding.
The coordinator reread the private Google Drive guide; its private content is not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to French and English.
The learning path targets accompanied beginners aged 10 and up; no child trial is claimed.

## 1. Understand the new question

REG-14 checked evidence for the previous comet window.
Its saved models did not meet positive-control prerequisites.
That refusal did not mean the detector searched for and missed the comet.

REG-15 tries a different selection, defined before reading pixels.
Less widely spaced frames may show more similar stellar geometry.
This hypothesis guarantees neither good registration nor comet recovery.
Admission gates stay unchanged.

A **positive control** checks whether a method recovers a known signal under its intended conditions.
Here, registration must first be admissible.
Admission only permits a separate recovery trial to be proposed.

![Fictional diagram: local manifest, first eight ordered frames, sealed selection, verified copies and historical registration](../images/poses-comete-rapprochees.svg)

**Read without the image.** The program reads times retained in the local manifest.
It orders entries, retains the first eight distinct frames and checks their compatibility.
It fixes selection before pixels.
It checks copies, then runs historical stellar detection and registration functions.
Every result or refusal remains retained.
The diagram is fictional; it shows no real photograph.

## 2. Select without looking at the future result

The **manifest**, also called a *workset*, describes already local copies and their retained header cards.
A **header card** links a name to a value, such as `DATE-OBS` for declared time.
The program uses only the already known comet manifest.
Its old external source paths remain labels; they are not opened.

1. Order entries by `DATE-OBS`, then by their hash.

**Expected result.** Order depends on retained metadata, without using scores or pixels.

2. Retain the first eight distinct frames.

**Expected result.** The rule produces a fixed selection; it does not choose the window that will succeed best.

3. Check the selected headers and times.

**Expected result.** An incompatibility or missing required value retains an explicit refusal.

A **hash** summarizes file bytes to check that the file remains identical.
Hash-identical aliases are grouped when their retained headers are identical.
Lexical copy-path order breaks alias ties without inspecting pixels.
The eight identities, order and local paths are sealed before image reading.
The program does not change selection after a refusal or unfavourable score.

Header cards must describe primary two-dimensional images with even axes and common dimensions.
Configuration stays common: instrument, target, filter, Bayer pattern, exposure, gain and time mode.
The **Bayer pattern** describes the arrangement of colour filters on the sensor.
Declared times must increase, share one date and have gaps of at most `1800` seconds.
A readable time does not qualify UTC, Coordinated Universal Time.

## 3. Keep historical rules

The first frame defines the **reference**, the shared coordinate system.
Its identity model is not a successful independent control.
Each of the other seven frames receives one trial with the same historical detector and fitting function.
Reserved stars act as **controls**; they check the model without participating in its fit.

| Historical gate | Retained value |
|---|---:|
| Training matches | At least `20` |
| Control matches | At least `10` |
| Median control departure | At most `0.75` native pixel |
| Control-departure percentile 95 | At most `1.5` native pixels |
| Cells occupied by controls | At least `6` |
| Quadrants occupied by controls | All `4` |

A **native pixel** belongs to the original image coordinate system.
The **median** is the middle value among ordered departures.
The **95th percentile** places 95% of the considered departures below a value.
Cells and quadrants check that controls are spread across the field.

A missing metric remains unknown; it does not become zero departure.
A refusal keeps its reason.
The program does not choose a more favourable reference after the outcome.
It enables no weak registration and supplies no target region to the engine.
It searches for no mover and queries no catalogue.

## 4. Repeat the entirely fictional exercise

**Audience.** Accompanied beginners who want to understand selection before a trial.
**Prerequisites.** A repository copy, PowerShell and the [installation guide's environment](../../INSTALL.en.md).
Use the repository root as the working directory.
Choose a new output directory; keep previous trials.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/close_comet_window_demo.py --output local/reg15-window-demo
```

**Expected result.** The command completes with exit code `0` and creates a new directory containing entirely synthetic data.
The stellar field is invented; no personal photograph supplies a background.
The program selects eight frames from the fictional manifest, then actually runs the historical functions.
It adds no comet and checks no natural recovery.

2. Display the fictional check results.

```powershell
$result = Get-Content -LiteralPath local/reg15-window-demo/run/result.json -Raw | ConvertFrom-Json
$result | Select-Object eligible_for_separate_recovery_trial, copies_unchanged, decoded_frames, comet_recovered, recovery_trial_executed
$result.replay | Select-Object status, detector_calls, fit_calls, registration_passed
```

**Expected result.** Fields display `True`, `True`, `8`, `False` and `False`.
Replay displays `registration_complete`, `8`, `7` and `True`.
These values describe eligibility for a future trial, eight intact copies and no executed recovery.
The first reference does not count as an independent control.

3. Display the frozen replay hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg15-window-demo/run/replay.json
```

**Expected result.** `Hash` matches `replay_sha256` in the result, ignoring letter case.
`run/selection.json` retains selection written before pixels.
`run/replay.json` retains the frozen replay; `run/progress.json` retains recorded stages.
The result schema is `gar-close-comet-run-1`.
Exit code `2` retains registration refusal; invalid input returns code `1`.

The [demonstration source](../../examples/close_comet_window_demo.py) and [bounded runner](../../examples/run_close_comet_window.py) remain available.
The [REG-15 tests](../../tests/test_close_comet_window.py) use entirely fictional data.
The same commands, values, units and limits apply to the French path.

## 5. Limit resources and troubleshoot

| Item | Retained limit |
|---|---:|
| Windows tried | `1` |
| Frames | `8` |
| Manifest read | At most `8` MiB |
| One copy | At most `32` MiB |
| Combined copies | At most `256` MiB |
| Monitored duration | At most `600` seconds |
| Process memory | Less than `4` GiB |
| Free RAM | More than `1` GiB |
| Free disk | More than `3` GiB |

The historical loader checks files before decoding pixels.
Copy hashes are checked before and after.
Copies are never changed; outputs stay in a new local directory.
A stop retains its trace; no automatic retry is planned.

| Symptom | Action and checkable result |
|---|---|
| Python not found | Return to installation; check the local environment |
| Output directory exists | Choose another new directory; keep previous results |
| Manifest or source differs | Retain the refusal; do not replace the hash |
| Incompatible metadata | Keep the reason; do not select images for their future success |
| Copy absent or hash differs | Keep the block; do not access USB |
| Detection or registration refused | Read the reason; do not lower a threshold |
| Registration admitted | Prepare recovery separately; do not announce a recovered comet |
| Resource stop | Retain progress and reason; do not retry automatically |

## 6. Outcome and scientific scope

**Fictional exercise executed.** Eight stellar detections and seven registration trials complete.
All seven models satisfy historical gates and copies remain intact.
This success on a fictional stellar field demonstrates no comet recovery.

**Real trial completed, registration refused.** The closely spaced window was selected and sealed before pixels.
The historical stellar detector and registration trials were executed.
Models remain refused: training and control counts, plus their spatial coverage, do not meet the gates.
Matched controls are present, but their count remains insufficient.
Acceptable residual departures do not compensate for insufficient counts or coverage.
Copies and manifest remain intact; no threshold or cap changed.
Exit code `2` retains this expected refusal; the guard reports no resource stop.
No moving-object profile, comet search or recovery trial was executed.
This result does not mean the comet was searched for and missed.
All `115` targeted and historical tests pass; they check software, not astronomical recovery.

Models, thresholds, caps and previous results remain preserved.
Real data, paths, times, coordinates and detailed results stay private.
Registration admission confirms neither recovery nor physical identity.
A refusal does not prove the comet is absent.
Moving-object search, injections, weak registration, catalogues and COM-01 are not executed here.
**Absolute astrometry** links positions to celestial coordinates; it remains unqualified.
UTC also remains unqualified.
Software checks and internal review do not constitute independent scientific validation.



**Proposed REG-16, not executed.** Examine reserved-star counts from retained JSON and historical rules.
Check whether available control stars can satisfy the unchanged gates.
Do not confuse source-star partition with reference-star identity.
This descriptive check adds no threshold and reruns no fit.
Its mandate and plan must precede execution.

The [tutorial's chapter 121](TUTORIEL.md#121-try-more-closely-spaced-comet-frames--reg-15) accompanies this exercise.
The [roadmap](../../ROADMAP.en.md) distinguishes preparation, trials and still-open results.
Short sentences and the diagram demonstrate neither WCAG compliance, ISO certification nor child understanding.
