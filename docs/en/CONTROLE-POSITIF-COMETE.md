# Check whether the comet positive control is feasible

[Version française](../CONTROLE-POSITIF-COMETE.md).

**Goal.** Check prerequisites before a recovery trial on the already selected local comet series.
A **frame** is an image recorded during an exposure.
A **positive control** checks whether a method recovers a known signal under its intended conditions.
A **recovery** means that the search finds that signal with sufficient supporting evidence.
This guide accompanies `0.17.0-alpha.55`, Python equivalent `0.17.0a55`.
**Status: verification complete; positive control ineligible, without rerunning a recovery trial.**

The [REG-14 plan](../../ROADMAP.en.md#reg-14--natural-positive-control-eligibility-1-january-2027) precedes coding.
The coordinator reread the private Google Drive guide; its private content is not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The path targets beginners aged 10 and up with support; no child trial is claimed.

## 1. Distinguish a blocked search from a missed comet

A search must be able to run before its result can inform object recovery.
**Registration** places images in a common coordinate system using stars.
A **model** retains the rotation and translation used for that system.
Reserved stars act as **controls**: they check the model without contributing to its fit.
The first frame defines the reference; its identity model is not a successful control.

| Situation | Permitted conclusion | Unestablished conclusion |
|---|---|---|
| Registration refused | The dependent search remains blocked | The comet was missed |
| Search executed without recovery | The signal was not recovered in the tested domain | No object exists in the images |
| Compatible proposal | The signal needs verification | Its identity is confirmed |
| Qualified positive control | The known recovery has the intended evidence | Every mover will be recovered |

![Fictional diagram: retained evidence, checked copies, historical controls, eligibility or blocking, recovery still separate](../images/controle-positif-comete.svg)

**Read without the image.** The program rereads local evidence and checks copy hashes.
It checks historical registration gates.
A refusal or unknown value prevents admitting the window as a positive control.
An eligible window only permits proposing a separate trial.
This diagram is fictional; it shows no real observation.

## 2. Preserve evidence and rules

The four **JSON** inputs are files of named values.
They retain the S36 plan, its blind result, obstruction report and technical result.
A **hash** summarizes file bytes to check that the file remains identical.
The sealed manifest fixes expected inputs before execution.

The selection preserves eight identities, their order, declared times and explicit local paths.
Hashes are checked before and after, without decoding pixels.
Reading bytes to calculate a hash does not produce a new image measurement.
The program does not access USB or query a catalogue.
It changes no model, engine, threshold, cap or historical result.

| Historical gate | Retained value |
|---|---:|
| Training matches | At least `20` |
| Control matches | At least `10` |
| Median control residual | At most `0.75` native pixel |
| Residual percentile 95 | At most `1.5` native pixels |
| Occupied cells | At least `6` |
| Occupied quadrants | `4` |

A **match** links a measured star to a star in the reference coordinate system.
A **native pixel** belongs to the original image coordinate system.
The **median** divides ordered values into two halves.
**Percentile 95** places 95% of considered residuals below a value.
Cells and quadrants describe the controls’ spatial distribution.

A missing metric remains unknown.
Zero control stars do not give zero residual: no corresponding residual was measured.
Distinguish a large measured residual from an undefined value.
The program lowers no gate to obtain a favourable result.

## 3. Repeat a fictional exercise

**Prerequisites.** A local checkout, PowerShell and the [installation guide’s environment](../../INSTALL.en.md).
Use the repository root as the working directory.
Demonstration values are declared fictional; they do not come from the user’s photographs.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/comet_readiness_demo.py | ConvertFrom-Json | Set-Variable -Name reg14Exemple
```

**Expected result.** Variable `reg14Exemple` contains two fictional cases; `synthetic_only` is `True`.

2. Display the eligible fictional case.

```powershell
$reg14Exemple.ready | Format-List status, eligible_for_separate_trial, recovery_trial_executed
```

**Expected result.** `status` is `ready_for_separate_trial`, eligibility is `True`, and trial execution is `False`.

3. Display the blocked fictional case and its unknown median.

```powershell
$reg14Exemple.blocked | Format-List status, eligible_for_separate_trial, comet_missed
$reg14Exemple.blocked.frames[1].evidence.gates.median_max_pixels | Format-List status, observed
```

**Expected result.** `status` is `blocked_prerequisites` and eligibility is `False`; `comet_missed` remains empty (`null`).
The median retains state `unknown` and its value remains empty (`null`), rather than zero.

A successful fictional case checks software; it does not qualify the real comet.
The [demonstration sources](../../examples/comet_readiness_demo.py) and [tests](../../tests/test_comet_readiness.py) explain these cases.
The [bounded reader](../../examples/run_comet_readiness.py) retains real checks in a new local output directory.
Its `--manifest`, `--sha256` and `--output` parameters specify sealed inputs and output.
Do not replace a changed hash to bypass a refusal.

## 4. Troubleshoot and understand the result

| Symptom | Action and checkable result |
|---|---|
| Python not found | Return to installation; check the local environment |
| Hash differs | Retain the refusal; find the original input |
| Copy missing | Retain its state; do not scan an external drive |
| Control absent | Keep the unknown value; do not write zero as a residual |
| Model refused | Retain the block; do not rerun a more favourable fit |
| Window eligible | Prepare the separate trial; do not announce recovery |

| Retained budget | Limit |
|---|---:|
| Frames | `8` |
| JSON | `4`, at most `8` MiB each and `32` MiB combined |
| Copies | At most `32` MiB each and `256` MiB combined |
| Monitored duration | At most `600` seconds |
| Process memory | Less than `4` GiB |
| Free RAM | More than `1` GiB |
| Free disk | More than `3` GiB |

An interruption retains its trace; no automatic retry is planned.
Real reports, paths, dates, coordinates and details stay private under `local/`.
Public illustrations and examples are fictional.

## 5. Outcome and next gate

**Fictional exercise executed.** The eligible and blocked cases give the expected states.
Both retain `recovery_trial_executed=false`, `comet_missed=null` and `natural_recovery_qualified=false`.
Metrics are supplied for the exercise, without images or fitting.

**Real verification completed, positive control blocked.** Local copies and evidence match sealed inputs.
Retained models do not satisfy strict registration prerequisites.
Missing controls and their undefined residuals remain explicitly retained.
Dependent profiles are therefore not evaluated as an executed recovery trial.
This result does not mean that the comet was missed.

Before/after hashes agree; copies and JSON inputs remain intact.
No FITS is opened for decoding; no new detection or fitting is run.
Exit code `2` here retains the expected refusal; the guard reports no limit overrun.
It means neither a scientific error relabelled as success nor absence of a comet.
Code `0` describes complete eligibility with intact copies, not recovery.
An invalid input causes failure with code `1`.
Thresholds and caps remain unchanged, without USB access or external catalogue.
All `85` targeted tests pass; they check software and provenance, not astronomical recovery.

Detailed conclusions and real paths stay private.
No new candidate, qualified natural motion or successful positive control is claimed.

UTC means Coordinated Universal Time; it remains unqualified here.
**Absolute astrometry** links a position to celestial coordinates; it also remains unqualified.
Software eligibility confirms no physical identity.
Checks and internal review do not constitute independent scientific validation.

**Proposed REG-15, not executed.** Examine a local comet window with closer times, using the existing manifest.
Fix that selection before the trial, without adapting thresholds or querying a new catalogue.
The mandate and plan for this step must precede execution.

The [tutorial’s chapter 120](TUTORIEL.md#120-check-the-comet-positive-control--reg-14) accompanies this exercise.
The [roadmap](../../ROADMAP.en.md) distinguishes preparation, trials and still-open results.
Short sentences and the diagram demonstrate neither WCAG compliance, ISO certification nor child understanding.
