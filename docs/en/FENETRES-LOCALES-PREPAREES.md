# Identify a local window to prepare a trial

[Version française](../FENETRES-LOCALES-PREPAREES.md).

**Purpose.** Find a window whose retained evidence permits preparation of a future registration trial.
A **window** here groups eight nearby frames already described in local reports.
A **frame** is an image taken during an exposure.
REG-08 reads JSON files only; it opens no FITS.
It accompanies `0.17.0-alpha.49`, package equivalent `0.17.0a49`.
**Status: preparation complete; one local window proposed, without a new registration trial.**

The [REG-08 plan](../../ROADMAP.en.md#reg-08--identify-documented-local-windows-1-january-2027) precedes code.
The coordinator reread the private Google Drive guide; its contents and private link are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to this French and English route.
The learning objective targets beginners aged 10 with assistance; no child trial or school level is declared verified.

## 1. Understand the three evidence levels

A **JSON** file contains named values that the program can read again.
A **catalogue** here groups centre measurements within an image.
A **centre** is a measured position; it is not an identified star.

| Retained evidence | What it supports | What remains unknown |
|---|---|---|
| Centre count only | A count was recorded for one frame and profile | Distribution, correspondences and registration |
| Measured positions | Their count and distribution can be examined | Stellar identities, pairs and control errors |
| Previous-model metrics | The six recorded criteria can be reread within their window | Current matrix, copy, clock and astrometry validity |

A **metric** is a value describing an outcome, such as a position error.
A **profile** specifies a method and its parameters.
Counts from different profiles or frames are not added to reach `30`.
With retained positions, REG-08 examines at most the first `80` centres.
Without positions, their distribution stays unknown.
Well distributed centres are not yet paired control stars.

![Entirely fictional diagram: counts, positions and metrics remain distinct before preparation of an eight-frame window](../images/fenetres-locales-preparees.svg)

**Read without the image.** A count box retains a number without positions.
A position box shows where centres lie without proving their correspondences.
A metric box describes an earlier model bound to its window and reference.
Selection requires eight frames and seven nonidentity models satisfying the six recorded criteria.
It prepares a future contract; it starts no image computation.
This diagram explains the rules; it represents no photograph or real output.

## 2. Follow evidence without opening images

A **checkpoint**, or resume file, retains references to previously recorded work.
REG-08 reads small checkpoints from both local archives, then only their explicitly listed window reports.
It reads no large surveys and searches for no additional files through recursive traversal.
A **manifest** lists authorized files and their expected hashes.
A **hash** is a computed summary of a file; it helps check that the file’s bytes stay identical.
Paths and hashes are fixed before computation.
Paths to FITS files remain information; they are not followed.

Archives, sessions, profiles and references keep their separate contexts.
A **reference** is the image providing the registration coordinate system.
REG-08 does not combine metrics from models belonging to different windows.
An identical selection can appear more than once, but its evidence is not merged.

The REG-02 catalogue is linked to its manifest through frame hashes.
A similar position, time or name is insufficient to link two frames.
Missing evidence stays unknown; it does not become a zero measurement.
Refused REG-07 comparisons remain refused.

## 3. Reread recorded criteria

**Registration** seeks a rotation and shift to superimpose two images.
**Training** pairs calculate the model; **control** pairs then measure its errors.
REG-08 recalculates no pair or model.

| Historical criterion | Retained limit |
|---|---:|
| Training pairs | At least `20` |
| Control pairs | At least `10` |
| Median control error | At most `0.75` native pixel |
| Error percentile 95 | At most `1.5` native pixels |
| Cells occupied by controls | At least `6` |
| Quadrants occupied by controls | `4` |

The **median** divides errors into two halves.
The **percentile 95** is a value below which 95% of the considered errors lie.
A **cell** is one spatial grid box; a **quadrant** is one quarter of the image.
Errors must use native units, those of the original image pixels.
The historical `3`-pixel radius, `1000`-candidate cap and other thresholds remain unchanged.

An **identity** reference retains its own coordinate system; it is not a successful control.
An **exploratory** model remains insufficient for strict selection, even when some numbers appear favourable.
Missing, nonfinite or inconsistent values retain their refusal or uncertainty reason.
Rereading criteria revalidates neither model matrices, stars, time nor celestial coordinates.

## 4. Understand preparatory selection

The proposed window must contain eight distinct frames.
Its identity reference stays separate from the other seven models.
These seven models must satisfy the six recorded criteria, with strict flags and expected context associations.
A **flag** is a field announcing a state, such as a strict or exploratory outcome.
The program also checks each model’s link to its frame, reference and window.
Saved training and control indices must form two separate groups without duplicates.
They are not selected again.

Among windows eligible for this preparation, selection follows lexical context order, then window identifier.
This order compares text using a fixed rule; it does not rank astronomical objects.
No moving-object score, new residual or threshold adjustment selects the window.
If no window has the necessary evidence, the result retains no selection and its reasons.

**Possible outcome.** A preparatory selection designates a window for a future contract.
Current copy availability and metadata still require rechecking.
This outcome authorizes neither fitting, new detection nor broad analysis.
COM-01 remains unexecuted within REG-08.

## 5. Repeat the entirely fictional exercise

Positions and model metrics are declared fictional inputs, not detector or fit outputs.
Counts and centre distribution are computed from those fictional positions.


**Audience.** Assisted beginners who want to understand trial preparation.
**Prerequisites.** A local repository copy, PowerShell and the Python environment described in [INSTALL.md](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new; retain previous results.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/window_readiness_demo.py --output local/reg08-demo
```

**Expected result.** Directory `local/reg08-demo` contains fictional inputs and their JSON result.
Expected exit code is `0` when the exercise completes.
This code certifies no astronomical recovery.

2. Open the saved result.

```powershell
Get-Content -LiteralPath local/reg08-demo/result.json
```

**Expected result.** `W-rich`, `W-concentrated` and `W-incomplete` distinguish sufficient, insufficient and missing evidence.
`W-rich` is prepared; the other two windows retain `not_prepared`.
The example reads no photograph and calculates no model.

3. Compare retained reasons for the fictional windows.

**Expected result.** A favourable count does not replace distributed controls.
An exploratory or incomplete model does not become strict by omitting its reason.

4. Check the limits of preparatory selection.

**Expected result.** The result prepares a future contract without starting image processing.
The [demonstration code](../../examples/window_readiness_demo.py) and [tests](../../tests/test_window_readiness.py) remain available.
The French version uses the same commands, units and limits.

### Find evidence in JSON

`windows` retains examined windows, with their `context`, `window_id` and state.
Within each window, `frames` separates `catalogue` and `saved_model`.
`catalogue.status=positions_retained` indicates that catalogue positions are retained.
`measured_count` counts those positions; `considered_count` respects the first-centre limit.
`grid_cells` and `quadrants` describe catalogue centres, never paired controls.
`count_and_spread_possible` is a count-and-distribution possibility; `controls_qualified` stays `false`.
Without positions, `positions_not_retained_in_selected_reports` retains this absence.

`saved_model.gates` retains six criteria and their states: `pass`, `fail`, `unknown` or `malformed`.
These states mean satisfied, refused, unknown or incorrectly formed.
`saved_partition_valid` indicates a check of recorded groups, not a new partition.
`reference_identity` stays separate from `saved_strict_evidence`, the evidence of recorded strict criteria.
`eligible_for_preparation` concerns preparation only.

`proposed_selection` retains a preparatory selection, or `null` when none exists.
`next_contract_required` and `copy_and_metadata_recheck_required` identify future checks.
`selection_rule` retains `lexical_context_then_window_id`, the fixed selection order.
`fit_performed`, `new_candidate_search` and `COM01_executed` stay `false`.

For real results, `complete_relative_to_checkpoint_entries` describes accounting for selected entries only.
`read_inputs_unchanged` concerns read files; `unread_reports` counts unread reports.
`unread_contents_verified=false` prevents declaring their contents verified.
`no_observation_path_followed=true` indicates that no observation path was followed.

## 6. Find the reading contract

| Item | REG-08 limit |
|---|---:|
| Window reports | At most `512` |
| One report size | At most `8` MiB |
| Combined size | At most `64` MiB |
| Processing | One report at a time |
| Monitored duration | At most `600` seconds |
| Process memory | Below `4` GiB |
| Free RAM | Above `1` GiB |
| Free disk space | Above `3` GiB |

The [REG-08 reader](../../examples/run_window_readiness.py) checks paths and hashes of read files before and after computation.
Absent or oversized reports retain an unread state.
Their contents and hashes are not declared verified.
The outcome accounts for entries in selected checkpoints, not the entire archive.
New outputs remain private under `local/`, within a new directory without symbolic links or junctions.
Real positions, indices, per-frame counts, identifiers and paths are not published.
Previously examined data supply an exploratory outcome, not an independent blind trial.
A resource or provenance stop remains recorded; no cap is raised to bypass it.

## 7. Troubleshoot by symptom

| Symptom | Action and checkable result |
|---|---|
| Python command not found | Repeat installation; check that the local environment exists |
| Output directory already present | Choose another fresh directory; retain previous results |
| Different hash or provenance | Retain stop; identify the differing file without replacing it |
| Known count, absent positions | Retain the count; keep distribution unknown |
| Identity reference | Keep it separate; do not count its criteria as successful |
| Exploratory model | Retain this state; do not convert it into a strict model |
| Missing criterion or invalid value | Retain the reason; do not replace it with zero |
| No selected window | Read missing evidence; prepare its collection within a separate contract |
| Proposed window | Check its context; await the next contract before image computation |

## 8. Outcome and checks

### Entirely fictional check

The demonstration was run successfully on declared JSON inputs without images or fitting.
Each fictional window contains eight frames and a declared identity reference.

| Case | Retained catalogue centres | Centre cells / quadrants | Saved-model evidence | Window state |
|---|---:|---:|---|---|
| `W-rich` | 40 | 9 / 4 | Seven declared models satisfy recorded criteria | `prepared_evidence` |
| `W-concentrated` | 40 | 1 / 1 | Declared controls occupy only one cell and quadrant | `not_prepared` |
| `W-incomplete` | 40 | 9 / 4 | One model is missing | `not_prepared` |

`W-concentrated` is refused because of declared control metrics, not a catalogue-density ranking.
`W-incomplete` shows that distributed catalogue centres cannot replace a missing model.
`proposed_selection.window_id` is `W-rich`; both future-check flags stay `true`.
`fit_performed`, `new_candidate_search`, `COM01_executed` and `observations_requalified` stay `false`.
These checks exercise preparation rules, not astronomical detection or registration accuracy.

### General real outcome


The monitored JSON trial completed; the coordinator reports `250` passing targeted and historical tests.
One local eight-frame window is retained to prepare the next trial.
Its seven nonidentity models satisfy the six recorded metrics, flags, reference binding and partition checks.
Other favourable evidence is retained; the first lexical context and window identify the proposed selection.

One oversized report remains explicitly unread, with unknown contents; no limit was raised.
Read inputs stay unchanged and real observation details remain private.
REG-07 refusals remain unchanged; REG-02 catalogue and historical-model profiles stay distinct.
No FITS, USB, analysis network, fitting or new candidate search was used.
No matrix, clock, stellar identity or registration was revalidated.
Copies and metadata still require rechecking; COM-01 remains unexecuted.

**Proposed next step REG-09, not executed.** Locate selected copies through local manifests and hashes.
Check their metadata, then seal a bounded replay contract for that window.
This preparation alone authorizes no image processing or broad analysis.
Software checks do not constitute independent scientific validation.
A diagram or translation demonstrates no WCAG compliance, ISO audit or beginner trial.

[Tutorial chapter114](TUTORIEL.md#114-prepare-a-local-window--reg-08) accompanies the exercise.
The [current roadmap](../../ROADMAP.en.md) retains proposed, executed and still-open steps.
