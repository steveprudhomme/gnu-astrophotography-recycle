# Find a comet window in saved reports

[Version française](../FENETRES-COMETES-RAPPORTS.md).

**Goal.** Find a window whose saved evidence permits preparation of a separate trial.
A **window** here contains eight frames; a **frame** is an image taken during one exposure.
REG-20 reads local JSON reports only; it opens no image, including its header.
This guide accompanies `0.17.0-alpha.62`, Python equivalent `0.17.0a62`.

The [REG-20 plan](../../ROADMAP.en.md#reg-20--readiness-from-local-reports-2-january-2027) links requirements, operations and checks.
The coordinator reread the private Google Drive guide; its contents are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The path supports beginners from age 10 with help; no child trial or verified school level is claimed.

## 1. Understand the question

REG-19 found too few centres in one refused frame.
The final filters did not explain that shortage by themselves.
REG-20 now reviews already documented windows, without repeating their analysis.
A favourable window still needs separate preparation before any new scientific trial.

A **report** saves an earlier outcome and its context.
A **JSON** file contains named values that a program can read again.
A **manifest** lists permitted files or identities.
A **hash** summarizes file bytes to check that they remain identical.
A **context** binds an outcome to its window, profile and reference.

![Fictional conceptual diagram: reports linked to a manifest, retained contexts, distinct counts, then six gates and three possible outcomes](../images/fenetres-cometes-rapports.svg)

**Read without the image.** The manifest defines the identities examined.
Each report retains its window and reference; its metrics do not move to another window.
Centre counts, reserved capacity and matched controls are different evidence.
The six gates and context evidence lead to possible preparation, a block or an unknown.
None of these paths starts image analysis.
This diagram explains the method; it depicts no photo, discovery or real measurement.

## 2. Define the reports examined

The real selection is sealed before the audit.
It contains 41 JSON files, about 3.70 MiB, already available locally.
The manifest describes 166 frame identities; this list does not count astronomical objects.
The index references 40 completed window reports.
The selection retains the 36 reports whose identities all belong to the comet manifest.
It adds the two historical REG-14 and REG-15 contexts, with their required documents.

Three reports remain outside the comet manifest.
One oversized report is not examined; that exclusion does not become negative evidence.
The large consolidated report, about 442 MB, is not read again.
Selected reports, exclusions and hashes remain recorded in the private preparation.
Unmeasured data and excluded documents remain outside the conclusion.

FITS paths inside JSON files remain labels.
The program does not resolve or follow them, or check physical copies.
It scans no USB medium.
A comet label in metadata does not confirm its physical presence in every frame.

## 3. Separate counts from controls

A **centre** is a measured position; it is not an identified star.
**Training** centres help compute a model.
**Control** centres are held out to check that model after fitting.
A **match** links a source centre to a reference centre.
REG-20 creates no new match or centre partition.

| Evidence | Meaning | Limit |
|---|---|---|
| Saved measured count | An earlier outcome gives the number of centres | Their identity and scientific fitness still need checks |
| Index-inferred count | The program derives a count from saved index lists | This is not a new pixel measurement |
| Reserved capacity | The saved partition can contain enough controls | Those controls are not necessarily matched |
| Matched controls | Matches and their errors are saved | The other five gates and context remain necessary |

The historical rule reserves about one quarter of source centres.
Under this rule, ten reserved controls require at least forty source centres.
Forty centres are a necessary count condition, without guaranteed admission.
Source training and control indices must stay disjoint in their saved partition.
A missing value remains unknown; it does not become zero.

A **reference** defines the coordinate frame of a window.
Its identity transformation preserves that frame; it is not a successful independent control.
An **exploratory** model remains distinct from one admitted by strict gates.
Two reports can describe the same frames in different contexts.
The program retains these contexts and reports duplicates; it does not merge their metrics.

## 4. Read the six historical gates

| Saved gate | Preserved limit |
|---|---:|
| Training matches | At least 20 |
| Control matches | At least 10 |
| Median control error | At most 0.75 native pixel |
| Error percentile 95 | At most 1.5 native pixels |
| Cells occupied by controls | At least 6 |
| Quadrants occupied by controls | 4 |

The **median** divides values into two halves.
**Percentile 95** is the value below which 95% of the considered errors fall.
A **native pixel** belongs to the original image, before reduction.
A **cell** is a grid square; a **quadrant** is one quarter of the field.

Preparation requires eight distinct identities and seven non-identity models with valid strict evidence.
Admission flags, reference binding and partitions must also be consistent.
One favourable count does not suffice.
A control from another window cannot complete an insufficient group.

The program also reads saved metadata for compatibility, ordering and declared time gaps.
A **declared** time is the document value; reading it does not prove its UTC accuracy.
This audit revalidates neither physical copies, matrices, the clock nor absolute astrometry.
**Absolute astrometry** connects positions to sky coordinates.

## 5. Run the fictional exercise

**Prerequisites.** Use a local repository copy with its Python environment installed.
The [installation guide](../../INSTALL.en.md) describes checked prerequisites.
Open PowerShell at the repository root.
This exercise uses fictional files; no personal observation report is needed.
It is not a new public `gar` command.

1. Check that the output folder does not exist.

```powershell
Test-Path local/reg20-demo
```

   Expected result: `False` on the first run.
2. Run the fictional demonstration.

```powershell
.venv/Scripts/python.exe -B examples/comet_report_audit_demo.py --output local/reg20-demo
```

   Expected result: an `audit.json` report in that new folder.
3. Open the report as text.

```powershell
Get-Content local/reg20-demo/audit.json
```

   Expected result: fictional windows, their evidence and classification reasons.

The [demonstration program](../../examples/comet_report_audit_demo.py) uses invented values only.
The [selected-report reader](../../examples/run_comet_report_audit.py) processes explicitly permitted private JSON files.
The report uses schema `gar-comet-report-audit-1`.
The [audit rules](../../src/gar/comet_report_audit.py) retain gates and contexts.

| Field | How to read it |
|---|---|
| `status` | `audit_complete` means a completed audit, not recovery |
| `windows` | Evidence and retained reasons for each context |
| `classifications` | Counts of possible preparations, blocks and unknowns |
| `coverage` | Manifest identities represented and available count evidence |
| `unique_ordered_selections` | Distinct ordered selections, without model merging |
| `duplicate_contexts` | Additional contexts describing previously encountered selections |
| `proposed_selection` | First eligible context, or `null` if none is retained |
| `images_read`, `detector_calls`, `fit_calls` | `0`: no image processing |

`null` here means no proposed selection; it is not a zero measurement.
The real audit also produces `audit.json`; the guard writes `guard.json`.
Real files and observation paths remain private.


### Retain limits and refusals

Reading stays limited to 8 MiB per JSON and 32 MiB in total.
A **MiB** is 1,048,576 bytes; a **GiB** is 1,024 MiB.
The [REG-18-G guard](SURVEILLANCE-PROCESSUS.md) monitors the actual Windows process.
It keeps 600 seconds, resident memory below 4 GiB, free RAM above 1 GiB and free disk above 3 GiB.
Reads are sequential; sampled memory readings do not guarantee a hard hardware cap.

| Symptom | Action | Outcome to retain |
|---|---|---|
| Folder already exists | Choose another new folder | Earlier output intact |
| Changed hash or source | Stop and examine provenance | Explained refusal |
| Oversized or missing JSON | Keep the reason and excluded scope | No invented measurement |
| Missing control value | Retain the unknown | No default admission |
| Model bound to another reference | Keep its original context | No metric transfer |
| No eligible window | Read coverage and causes | No inferred absence of objects |

## 6. Read the outcome and its scope

**Fictional demonstration checked.** Three invented contexts use the same eight identities; their models remain separate.

| Fictional case | Checked classification | Interpretation |
|---|---|---|
| 39 declared centres | `blocked` | Nine reserved controls, below the required ten |
| 40 declared centres | `ready_for_separate_preparation` | Six fictional gates and context satisfied |
| One missing model | `unknown` | Missing evidence retained |

The exercise gives one distinct ordered selection and two additional contexts; it does not represent twenty-four distinct frames.
Fictional counts come from declared indices, not new pixel measurements.
The proposed selection is `fiction-40`; it still requires copy and metadata checks before another contract.
Fields `images_read`, `detector_calls` and `fit_calls` are `0`; `reserved_replayed` is `false`.
**31 targeted tests pass.** They check the audit and process guard, without validating natural recovery.

**Real audit completed.** The 41 selected JSON files total 3,884,323 bytes; they remain unchanged after reading.
The [code published before the audit](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/ac44e31d379255cb4c7a6b123e9687d5dd7bf528) fixes the method used.

| Outcome within the selected scope | Count |
|---|---:|
| Contexts examined | 38 |
| Distinct ordered selections | 37 |
| Additional context for a previously encountered selection | 1 |
| Established eligible preparations | 0 |
| Blocked contexts | 36 |
| Unknown contexts | 2 |
| Manifest identities | 166 |
| Identities represented in selected reports | 148 |
| Identities with a consistent source partition | 140 |
| Identities with a measured source count in the same context | 7 |
| Identities not represented in these windows | 18 |

The proposed selection is `null`: these reports establish no eligible window.
Counts inferred from known partitions range from 5 to 36; none reaches forty.
These counts come from saved indices; they are not new centre measurements.
Saved matched controls range from 0 to 8, below the required ten.
Missing values remain unknown and other gates retain their own states.
Frame occurrences in several windows are not added as distinct objects.
The duplicate context is retained, without merging models or metrics.

The three reports outside the manifest and the unexamined oversized report remain excluded.
The conclusion covers declared inputs; it does not cover all archives or all local images.
The 18 unrepresented identities remain a coverage gap, without any inferred detection outcome.

The guard confirms the actual process, final reading and job cleanup.
The real audit takes about 1.34 seconds, with an observed memory peak of about 117 MiB.
Readings remain sampled and do not guarantee a hard hardware cap.
Fields `images_read`, `detector_calls` and `fit_calls` are `0`; no USB or replay is used.
The 95 earlier tests with fictional images were not rerun for this mandate.
The private outcome remains in `local/reg20-real/audit.json`; sources, earlier results and the reserved lock are preserved.

**Established.** No selected context supplies all evidence needed for strict preparation.
**Unknown.** Data outside coverage and the comet’s physical presence or recovery are not assessed.
**Proposed next step.** Prepare a review of the 18 unrepresented identities from existing metadata and logs.
Identify causes of missing documentation and define a possible future batch, without executing it.
This proposal changes no threshold and promises no additional stars.



A favourable outcome only prepares a later contract.
A blocked outcome identifies insufficient evidence or failed gates.
An unknown outcome retains what is missing for a decision.
These states start no image read or moving-object search.
No eligible window does not prove that a comet, asteroid or satellite is absent.
Beginner trials, independent scientific review and overall accessibility compliance remain separate.
The [tutorial’s chapter 127](TUTORIEL.md#127-find-a-comet-window-in-saved-reports) repeats the short path.
