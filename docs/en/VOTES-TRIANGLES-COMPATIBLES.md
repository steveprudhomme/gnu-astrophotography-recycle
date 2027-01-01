# Understand votes and compare compatible triangles

[French source](../VOTES-TRIANGLES-COMPATIBLES.md).

**Goal.** Recover REG-03 vote decisions, then compare a separate variant without forcing correspondences.
REG-04 rereads retained catalogues and matrices; no new centre is measured.
It accompanies `0.17.0-alpha.45`, equivalent to package version `0.17.0a45`.
**Status: exact audit delivered; variant without gain, conditional model and refusals retained.** Candidate budget is reached; COM-01 is not executed.

The [REG-04 plan of 1 January 2027](../../ROADMAP.en.md#reg-04--missing-votes-and-compatible-triangles-1-january-2027) precedes code and the trial.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable.

## 1. Understand what changes

Imagine a proposal list with supporting points, called votes.
A proposal may be missing because it has no support, several choices tie or choices are not reciprocal.
We first explain those decisions without changing the historical result.
We then compare a new way of collecting votes in a separate report.

A **catalogue** lists measured centres in an image.
A **pair** links two centres assumed to represent the same star in two images.
A **vote** supports such a proposed association.
A **vote matrix** is a table with one row per source centre and one column per reference centre.
A **maximum** is the largest examined number; unique means not shared by several choices.
A **mutual** choice goes both ways: each centre selects only the other.

![Fictional diagram: read a vote matrix, distinguish five decisions and compare a variant retaining the global cap](../images/votes-triangles-compatibles.svg)

**Read without the image.** The invented matrix shows no support, row tie, column tie, nonreciprocity and retained pairs.
Numbers are fictional votes, not a count of observed stars.
The audit retains unique mutual maxima.
The variant examines every compatible neighbor as a candidate, then retains at most one thousand triangle correspondences per comparison.
The same catalogues, reference and gates are retained; gains and regressions stay visible.
The drawing represents neither a screenshot nor a real result.

## 2. Read the contract

| Field | REG-04 contract |
|---|---|
| Objective | Explain missing pairs and compare a new vote-collection rule |
| Deliverable | Exact audit, separate variant, complete results and conditional model or explained refusal |
| Acceptance criterion | REG-03 decisions reproduced, fictional control checked and all results retained |
| Steps | Audit matrices, test fictional data, compare variants, retain each outcome |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues and REG-03 results without new pixel reading |

Improvement is not required to complete the trial.
A gain, regression and unavailability are all results to retain.
The new module `src/gar/catalogue_pairing_all.py` replaces neither historical engines nor their reports.
No threshold, measured centre, reference choice or historical result is rewritten.

## 3. Audit the saved matrix

The audit recalculates only maxima from recorded votes.
It must recover exactly the REG-03 pairs and ambiguities without refitting the historical model.
A difference blocks comparison and stays explicit; it does not become a new favorable interpretation.

| Class | Plain meaning |
|---|---|
| No vote (`no_vote`) | No positive support in the retained row |
| Row tie (`row_tie`) | Several columns share that row’s maximum |
| Column tie (`column_tie`) | Several rows share the candidate column’s maximum |
| Nonreciprocity (`non_mutual`) | The selected centre uniquely prefers another source centre |
| Retained pair (`retained_pair`) | Maxima are positive, unique and reciprocal |

A missing matrix does not become a row of zeros.
A zero row describes only retained votes, not every possible triangle.
Reference, an undersized catalogue and a centre outside the `80` cap remain distinguished.
An unexamined centre is not an examined centre without a vote.
Missing geometric support does not prove an absence of stars in the sky.

### Read an entirely fictional example

Letters `A` to `D` identify invented reference centres.

| Source | A | B | C | D | Meaning |
|---|---:|---:|---:|---:|---|
| S0 | 0 | 0 | 0 | 0 | No vote |
| S1 | 5 | 5 | 0 | 0 | Row tie (`row_tie`) |
| S2 | 8 | 0 | 0 | 0 | Column tie with S3 |
| S3 | 8 | 0 | 0 | 0 | Column tie with S2 |
| S4 | 0 | 6 | 0 | 0 | B prefers S5: nonreciprocal choice |
| S5 | 0 | 9 | 0 | 0 | Pair with B |
| S6 | 0 | 0 | 7 | 0 | Pair with C |

A row’s largest number is therefore insufficient.
For S4, B looks best within the row, but B prefers S5.
For S2 and S3, the shared maximum prevents arbitrary selection of either one.
This table explains the rule; it is neither an observation nor physical-identity truth.

## 4. Compare two triangle collections

A **vertex** is a triangle point.
The **descriptor** places the three side lengths in a list of numbers.
Rigid rotation or translation preserves those lengths.
The tolerance compares the two side-length lists, not star separation or model residuals.

| Item | Retained REG-03 | REG-04 variant |
|---|---|---|
| Neighbors examined | One nearest reference triangle per source triangle | Every compatible neighbor as a candidate |
| Three-length distance | At most `2` pixels | Same limit |
| Orientation | Matching | Same condition |
| Centres considered | At most the first `80`, recorded flux order retained | Same cap and order |
| Triangle correspondences retained | At most `1000` total per comparison | Same total cap |
| Pair selection | Unique mutual maxima, ties refused | Unchanged rule |

All compatible describes examined candidates, not an unlimited retained vote count.
The variant sorts by distance, then source and reference indices.
It retains the best `1000` candidates in total for the comparison, never `1000` per source triangle.
A **heap** is a structure retaining that limited selection during computation here.
When a better candidate arrives, the worst retained candidate can be replaced under the fixed rule.
The program does not build the complete Cartesian list of every combination.

The heap bounds that selection, not every program allocation.
Calculation duration remains monitored separately.
More candidate neighbors guarantee neither more correct pairs nor a better model.
The REG-03 reference stays fixed; no fallback chooses the reference yielding the best result.
Each profile retains its complete report; no mixing manufactures a seemingly better batch afterward.

## 5. Retain controls and gates

Pairs may differ between profiles; their partitions and models are therefore saved separately.
Historical REG-03 partitions stay unchanged.
The same rule reserves exactly `10` spatial controls before one fit.
Other pairs serve training, with at least `20` necessary associations.
No control is removed after its residual and no variant chooses controls through their errors.

A **residual** is the difference between associated positions after transformation.
The **median** divides sorted differences into two equal groups.
The **P95** is a value that `95` % of differences do not exceed.

| Retained numerical gate | Limit |
|---|---|
| Training associations | At least `20` inside the historical `3`-pixel radius |
| Control associations | At least `10` within that radius |
| Median control residual | At most `0.75` native pixel |
| P95 control residual | At most `1.5` native pixels |
| Occupied control cells | At least `6` in the `3×3` grid |
| Occupied control quadrants | All `4` |

A native pixel is a cell of the original image; no new pixel is read in this batch.
Training alone fits rotation and translation; all controls remain in error statistics.
Control positions nevertheless participated in geometric pair assignment.
The check remains conditional on pairs without independent identity truth or demonstrated absence of bias.
**Selection bias** is an effect of data selection on the resulting outcome.
A reference identity or missing metric does not become a passed control.
The [REG-03 limits](APPARIER-CATALOGUES.md) still apply.

## 6. Repeat the fictional workshop

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The script creates a new irregular fictional geometry with extra points lacking expected correspondences.
These extra points are called distractors.
True fictional identities are not supplied to the matcher.
The script remains an example, not a `gar` subcommand.
Choose a fresh destination under `local/` and retain historical trials.

1. Create fictional catalogues and record proposals.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_all_demo.py --output local/reg04-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` and output contains `baseline.json`, `predictions.json`, then `truth.json`.
The proposal file follows schema `gar-catalogue-pairing-all-1`.
The fictional REG-03 case is created for comparison; it does not rerun real data.
An existing destination is refused; no past result is overwritten.

2. Read the audit and comparison report.

```powershell
Get-Content -LiteralPath local/reg04-demo/predictions.json
```

**Check.** Distinguish the historical-decision audit, new profile and answer comparison.
Answers are compared after proposals are retained without changing pairs afterward to pass.
The final outcome retains both profiles’ results, including absence of gain.

| Field or state | Meaning |
|---|---|
| `reference_epoch` | Retained REG-03 reference without fallback |
| `baseline_audit` | Decisions reproduced from historical matrices |
| `matrix_not_saved` | Unrecorded matrix; read `original_status` without inventing zeros |
| `vote_decisions_reproduced` | Saved pairs and ambiguities exactly recovered |
| `assignment.compatible_edges_seen` | Compatible triangle correspondences examined |
| `assignment.triangles_used` | Correspondences retained for votes, at most `1000` |
| `assignment.cap_hit` | More compatible candidates seen than the retained cap |
| `comparison` | Old/new states, pair counts and model usability |
| `COM01_gate_passed` | `false`: no comet search qualified by this report |

`triangles_used` counts triangle correspondences, not stars.
A completed global state does not turn every model into success.


## 7. Keep real work bounded and exploratory

The real portion reads only the two sealed REG-02 and REG-03 JSON reports.
JSON is a text format organizing data into fields.
Each input is limited to `4` MiB; before/after hashes check integrity.
A hash identifies a file’s bytes.
No FITS, USB, new external catalogue, new centre or analysis network is used.
Private paths, matrices, coordinates and detailed counts remain outside GitHub.

Outputs stay fresh under `local/`; links are refused.
Monitoring retains `600` seconds, process memory below `4` GiB, free RAM above `1` GiB and free disk above `3` GiB.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
An insufficient or unknown resource remains a refusal; a missing final receipt stays explicitly missing.

Real data were already seen; this trial stays exploratory without independent reserved validation.
Every gain, refusal and regression is retained without choosing a reference or result afterward.
No pixel registration, track, comet measurement or COM-01 processing is executed.
Possible numerical success does not qualify identity, timing or absolute astrometry.

## 8. Troubleshoot without forcing pairs

| Symptom | Action and checkable result |
|---|---|
| Missing matrix | Retain absence; do not write zero votes |
| Audit differs from REG-03 result | Retain inconsistency; do not replace the historical decision |
| Centre beyond cap | Retain it as unexamined rather than without votes |
| Tied maximum | Retain ambiguity; do not choose arbitrarily |
| Fewer pairs or refused model | Retain regression and limits |
| More pairs | Check errors and scope; do not announce better identity |
| Insufficient resource | Retain stop; do not lower the reserve |
| Existing output | Choose a fresh directory for another authorized exercise |

Public illustrations are fictional with text descriptions.
The [project roadmap](../../ROADMAP.en.md) retains scientific priority and conditions for next steps.

## 9. Outcome of 1 January 2027

**Exact audit delivered; variant without gain, candidate budget reached.** The `99` targeted tests pass.
Sources published at commit `1d9615b` stay frozen during calculations.
Tests include the second compatible neighbor, orientation, deterministic cap, refused inconsistent audit and retained regression without fallback.

### New entirely fictional demonstration

The set contains `58` expected fictional correspondences and `5` distractors per catalogue.
Both methods retain `58` exact pairs each and conditional acceptance.
Comparison uses the same new set for both profiles.
No fictional gain is announced.
Proposals are saved before separate answers; no pair is corrected after comparison to improve the result.

This success describes the invented exercise without independent stellar truth on real observations.
Controls participate in geometric assignment, not in fitting the model.
Scope remains conditional on pairs; absence of selection bias is not demonstrated.

### General real outcome

The audit exactly recovers saved REG-03 vote decisions.
The variant produces no gain or regression in pairs or status.
The same pairs, partitions, previous conditional model and refusals remain retained.
Different vote matrices can retain the same mutual maxima and therefore the same pairs.

The candidate budget is reached; additional compatible triangles do not contribute retained votes.
A catalogued centre without retained votes is not an absent star.
Geometry, filters and budget are possible explanations, not demonstrated causes here.
The result cannot automatically attribute the missing support to just one of these hypotheses.

The trial finishes under monitoring on JSON only, with unchanged inputs.
Precise real counts, epochs, coordinates, matrices, pairs and new reports stay private.
No FITS, USB, analysis network, new centre or COM-01 processing is used.
No new natural recovery, independent physical identity or absolute precision is announced.

### Proposed next step, not executed

`REG-05` is proposed to trace the budget before deciding any distribution change.
No new partition, additional method or cap increase is executed in this batch.
The [current roadmap](../../ROADMAP.en.md) retains future contracts and criteria.
