# Understand control-star capacity

[Version française](../CAPACITE-CONTROLES.md).

**Goal.** Check whether saved groups can provide enough controls, without fitting the models again.
A **control star** is a source reserved to check a model after fitting.
This guide accompanies `0.17.0-alpha.57`, Python equivalent `0.17.0a57`.
**Status: fictional exercise and real audit completed; real reserve insufficient, without new fitting.**

The [REG-16 plan](../../ROADMAP.en.md#reg-16--saved-control-capacity-1-january-2027) was published before coding.
The coordinator reread the private Google Drive guide; its contents are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The learning path targets accompanied beginners aged 10 and up; no child trial is claimed.

## 1. Separate three questions

REG-15 tried a more closely spaced comet window.
Saved models remain refused even when their position errors meet the limits.
REG-16 rereads centres, partitions and models already recorded.
It reads no FITS and searches for no new object.

| Question | What the report describes | What this does not prove |
|---|---|---|
| Reserve | Number of sources held out | All will match |
| Matches | Sources paired under the frozen model | These sources identify an astronomical object |
| Coverage | Distribution of controls across the field | The model is always eligible |

A **centre** is a source position retained from the image.
A **partition** separates indices of training and control sources.
**Indices** are their numbers in the saved catalogue.
**Disjoint** groups share no source index.
An **exhaustive** partition assigns each index once.

![Fictional diagram: retained centres, one-quarter reserve, frozen-model matches and capacity distinct from success](../images/capacite-controles.svg)

**Read without the image.** The program rereads the centre count and retained indices.
It checks the historical reserve, then recounts matches under the same matrix.
A reserve that is too small can make a gate impossible to satisfy.
A sufficient reserve guarantees neither matches, coverage nor comet recovery.
The diagram is fictional; it shows no real observation data.

## 2. Read the one-quarter rule

The historical rule reserves `max(1, N//4)` centres, where `N` is the source-centre count.
`N//4` means integer division: keep only the whole-number part of the result.
The rule keeps at least one centre; this audit selects no new partition.

| Entirely fictional example | Reserve under the rule | Ten controls possible by count alone? |
|---|---:|---|
| `N = 39` | `9` | No: at most nine sources are available |
| `N = 40` | `10` | Yes in capacity; their matching still needs checking |

Under this rule, forty source centres are necessary to reserve ten controls.
This count follows from arithmetic; it is not a new detector threshold.
It is not sufficient for model admission.
The historical gate still requires at least twenty training matches and ten control matches.
Error and coverage limits remain necessary too.

A reserve contains available sources, not guaranteed matches.
A control may find no compatible reference source.
A good median error does not compensate for a count that is too low.
A missing value remains unknown; it does not become zero error.

## 3. Reread models without fitting them

The program receives frozen REG-15 models.
A **matrix** describes the saved rotation; a vector describes translation.
The program changes neither rotation nor translation.

It uses `mutual` to recount matches under these models.
This recount calls neither `solve`, `rigid_fit` nor a detector.
It links no new moving-object tracks.
Saved and recounted values remain separate so that inconsistencies can be reported.

The first frame is an identity reference, not a successful independent control.
Source groups remain disjoint.
However, the engine matches each group separately against reference indices.
The same reference can therefore appear in both groups.
Reference count alone does not prove a global disjoint bound.
The report examines this overlap without claiming physical identity.

## 4. Repeat the entirely fictional exercise

**Audience.** Accompanied beginners who want to understand refusal without opening the user's photographs.
**Prerequisites.** A local repository copy, PowerShell and the environment in the [installation guide](../../INSTALL.en.md).
Start from the repository root.
The output directory must be new.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/control_capacity_demo.py --output local/reg16-capacity-demo
```

**Expected result.** The new directory contains `39.json`, `40.json` and `reused-reference.json`.
Centres and models are declared for the exercise; they do not come from astronomical observations.
No FITS is read and no fit is performed.

2. Compare the two capacities.

```powershell
$cases = '39', '40' | ForEach-Object { Get-Content -LiteralPath ('local/reg16-capacity-demo/' + $_ + '.json') -Raw | ConvertFrom-Json }
$cases | Select-Object status, all_recorded_capacity_bounds_allow_counts, minimum_source_centres_for_ten_reserved_controls
```

**Expected result.** Both statuses are `audit_complete`; capacities are `False`, then `True`.
The calculated minimum is `40` in both cases.
These statuses describe counts, not admission or recovery.

3. Read the reused-reference case.

```powershell
$reuse = Get-Content -LiteralPath local/reg16-capacity-demo/reused-reference.json -Raw | ConvertFrom-Json
$reuse.frames[1] | Select-Object reference_indices_shared_between_groups, reference_union_count, reference_capacity_alone_is_not_global_bound | Format-List
```

**Expected result.** The shared-reference list is nonempty; the union contains `30` indices.
`reference_capacity_alone_is_not_global_bound` is `True`.
This case deliberately repeats coordinates between source groups; it does not imitate a real stellar field.
It illustrates only how separate matching behaves.

Files use schema `gar-control-capacity-1`.
`frames[0]` describes the identity reference, without an independent control.
Other rows separate `reserved_control`, `recomputed_matches`, `recorded_matches` and `counts_verified`.
`maximum_possible_control_matches` gives the bound allowed by the reserve.
`count_capacity_possible` remains necessary, not a guarantee of admission.
`new_fit_performed=false`, `new_partition_created=false` and `recovery_trial_executed=false` retain the limited scope.

All exercise data are fictional.
They illustrate count capacity, not astronomical sensitivity.
The [demonstration sources](../../examples/control_capacity_demo.py) and [tests](../../tests/test_control_capacity.py) remain available.
The English learning path uses the same commands, units, examples and limits.

## 5. Bound reading and troubleshoot

The [REG-16 reader](../../examples/run_control_capacity.py) checks sealed JSON inputs.
A **JSON file** stores named fields, lists and values here.
A **hash** summarizes file bytes to check that they remain identical.
The reader checks bindings between the REG-15 result, frozen replay and manifest.
FITS paths present in these documents are not followed.

| Item | Retained limit |
|---|---:|
| Input JSON files | `3` |
| Per JSON | At most `8` MiB |
| Combined size | At most `32` MiB |
| Monitored duration | At most `600` seconds |
| Process memory | Less than `4` GiB |
| Free RAM | More than `1` GiB |
| Free disk | More than `3` GiB |

| Symptom | Action and checkable result |
|---|---|
| Hash or source differs | Keep the refusal; do not replace the hash |
| Indices outside the catalogue or shared | Retain the partition inconsistency |
| Missing model or value | Keep unknown status; do not invent zero |
| Reserve insufficient | Retain the bound; do not repeat an identical fit |
| Reserve sufficient | Also read matches, coverage and the other gates |
| Different counts | Keep both values and check their provenance |
| Resource stop | Keep the trace; do not retry automatically |

## 6. Outcome and limits

**Fictional exercise executed.** Cases `39` and `40` give the expected capacities; the repeated-coordinate case confirms shared references.
No fit, new partition or recovery trial is performed.

**Real audit completed.** Saved partitions are valid, disjoint and exhaustive for source indices.
Their reserve follows the historical rule.
Counts recomputed under frozen models exactly match saved counts.
The control reserve remains insufficient for the historical gate.
Status `audit_complete` describes a completed audit, not an accepted registration.
Exit code `2` retains insufficient capacity here; monitoring reports no resource stop.
Code `0` indicates only sufficient count capacity, never admission or recovery.
Invalid provenance fails with code `1`.

The engine can reuse references between groups, as the fictional exercise shows.
This possible behaviour must not become a claim of overlap in every real case.
Reference count alone therefore does not prove a general disjoint capacity bound.

Saved detector statistics were also reread.
For this window, removing only final filters would not provide enough centres to reserve the required controls.
This bound does not establish the physical cause of missing sources.
It does not measure comet sensitivity either.
No threshold or filter was changed for this audit.

All `88` targeted and historical tests pass.
They check software and provenance, not astronomical recovery.
Inputs, centres, partitions, models and decisions remain intact.
No FITS was opened and no detector or fit ran during the real audit.
No USB or analysis network was used.

The audit changes no centre, index, model, threshold, cap or past result.
It reruns no detector, fit, moving-object search or comet recovery.
Real data, paths, times, coordinates and detailed results stay private.
No USB, external catalogue, new selection or COM-01 belongs to this step.
UTC and absolute astrometry remain unqualified.
**Absolute astrometry** links positions to celestial coordinates.
Software checks and internal review do not constitute independent scientific validation.

**Proposed REG-17, not executed.** Prepare a separate stellar-extraction experiment with the brightness gate at five times noise.
Retain the six admission gates and historical engine.
Fix parameters before reserved synthetic validation; no new real experiment runs here.
Obtaining more reliable centres does not mean changing labels or reusing training sources as controls.
Another richer local window also needs selection fixed before trial, without blind retries.
No option promises to provide more stars.
The REG-17 mandate and plan must precede execution.

The [tutorial's chapter 122](TUTORIEL.md#122-understand-control-capacity--reg-16) accompanies the exercise.
The [roadmap](../../ROADMAP.en.md) distinguishes executed trials, proposals and unknowns.
Short sentences and the diagram demonstrate neither WCAG compliance, ISO certification nor child understanding.
