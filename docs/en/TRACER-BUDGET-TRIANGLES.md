# Trace support before and after the cap

[French source](../TRACER-BUDGET-TRIANGLES.md).

**Goal.** Distinguish missing compatibility from support lost at the cap without a new pair or model.
REG-05 rereads retained catalogues and results; it must exactly reproduce REG-04 votes before any conclusion.
It accompanies `0.17.0-alpha.46`, equivalent to package version `0.17.0a46`.
**Status: exact trace delivered without a new pair or model.**
The cap affects some centres without explaining every missing support; COM-01 remains unexecuted.

The [REG-05 plan of 1 January 2027](../../ROADMAP.en.md#reg-05--trace-support-before-and-after-the-cap-1-january-2027) precedes code and the real trial.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable.

## 1. Understand retained support

Imagine proposals ranked before selecting those that fit a limited box.
A proposal can be compatible but not retained when the box is full.
We therefore follow numbers before and after selection without changing box size.

A **catalogue** lists centres already measured in an image.
A **triangle correspondence** associates two compatible triangles, one in each catalogue.
**Support** states that such a correspondence involves a centre.
One centre can receive several supports; these numbers do not count distinct stars.
The **cap** limits triangle correspondences retained for voting.
The **trace** describes the already defined computation without proposing new pairs.

![Entirely fictional diagram: follow triangles, compatibility and support before/after the cap, then exactly check retained votes](../images/tracer-budget-triangles.svg)

**Read without the image.** Source and reference centres are traced separately.
Counters distinguish raw triangles, valid triangles, side-length compatibility and orientation.
Compatible support is counted before the cap; retained votes give support after the cap.
Loss can be complete or partial.
The final matrix must exactly reproduce REG-04; a difference stops diagnosis.
The drawing and numbers are invented; they represent neither a real observation nor a screenshot.

## 2. Read the contract before tracing

| Field | REG-05 contract |
|---|---|
| Objective | Explain where support is absent or lost in the fixed computation |
| Deliverable | Per-source/reference counters, reproduced votes and summary limited to computation |
| Acceptance criterion | Checked fictional trace and exact REG-04 reproduction, or explicit stop on mismatch |
| Steps | Check provenance, trace stages, compare saved votes, retain limits |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues, REG-04 results and provenance manifest |

Separate module `src/gar/triangle_budget_trace.py` makes no new pairing choice or model fit.
The reference, measured centres, historical pairs, partitions and models remain retained.
The six numerical control gates remain unchanged.
No transformation manufactures positions or missing support.
COM-01, tracks and pixels remain outside this mission.

## 3. Follow counters in order

Both sides are examined: each source centre and each reference centre.
A **vertex** is a triangle point; its three side lengths form the descriptor.
The descriptor is a list of three numbers here.
Distance between these lists measures neither star separation nor registration error.

| Counter | What it describes |
|---|---|
| Possible raw triangles | Triangles the considered centres can form before filters |
| Valid triangles | Triangles remaining after historical filters |
| Side-length-compatible neighbors | Correspondences meeting the three-length tolerance |
| Same-orientation neighbors | Compatible support before the cap |
| Retained support | Sums of retained votes after the cap |
| Partial loss | Support before the cap minus retained support when some support remains |
| Saved vote class | Descriptive decision already established from the REG-04 matrix |

Rules stay fixed: the first `80` centres, unchanged filters and matching orientation.
Euclidean distance of the three side lengths remains at most `2` pixels.
Euclidean means the three length differences are combined into one distance here.
Candidates retain sorting by distance, then indices.
At most `1000` triangle correspondences are retained in total per comparison.
This cap is not multiplied by the number of centres or source triangles.

Only support compatible in lengths and orientation enters before/after-cap comparison.
Selection retains only the best candidates under this rule during computation.
This bounded selection memory does not guarantee constant memory for the whole program.
Duration remains monitored separately.
No new distribution or cap increase is decided after reading results.

## 4. Read causes without making them physical

An **algorithmic cause** describes the first stage without support in this precise comparison.
It does not prove why a star would be absent from images or unidentifiable in the sky.

| Descriptive cause | Meaning |
|---|---|
| Outside centre cap | Centre beyond the `80` considered positions |
| No raw triangle | Too few considered centres to form a triangle involving this centre |
| All triangles filtered | Possible triangles, none passing historical filters |
| Incompatible lengths | No neighbor compatible in the three side lengths |
| Incompatible orientation | Length-compatible neighbors, none with matching orientation |
| Support entirely lost at cap | Compatible support before selection, no retained vote afterward |
| Retained support | Votes remain; partial loss can still occur |

Retained support does not mean a pair is unique, mutual or physically true.
A vote can exist without a retained pair, for example with a tie.
[REG-04 vote classes](VOTES-TRIANGLES-COMPATIBLES.md) remain separate from this support trace.

### Entirely fictional counter example

| Invented centre | Before cap | After cap | Loss | Meaning |
|---|---:|---:|---:|---|
| A | 4 | 0 | 4 | Complete support loss |
| B | 7 | 3 | 4 | Partial loss; some support remains |

This table shows only two invented centres, not a comparison’s total.
Numbers do not change the global `1000` cap.
Neither centre is declared an absent star or confirmed identity.

## 5. Require exact reproduction

The trace rebuilds the retained matrix under the REG-04 recipe without selecting new pairs.
It requires exact vote equality, not approximate numerical closeness.
It also checks `compatible_edges_seen`, `triangles_used` and `cap_hit`.
These fields describe compatible candidates seen, retained correspondences and cap overflow.
A difference stops diagnosis; historical files are not rewritten to hide it.

A missing matrix stays missing.
Reference and comparisons refused before a matrix receive no new triangle computation.
Their unknown or inapplicable state does not become a row of zeros.
An unexamined centre stays separate from an examined centre without support.

The tracer searches for no new pair, partition or model.
It refits no historical model and changes no historical threshold, filter or score.
An exact computation diagnosis does not prove centres’ physical identity.
Historical control positions participated in geometric assignment; tracing does not remove that possible selection bias.

### Read a pair bound without matching

Count centres with positive `support_before_cap` separately on source and reference sides.
Each centre is counted once regardless of its support quantity.
A unique pair cannot reuse an already associated centre.
The pair count therefore stays at most equal to the smaller of these two counts.
The formula is explanatory, not a command or new pair assignment.

```text
borne_paires = min(N_source_soutenus, N_reference_soutenus)
```

Another entirely fictional example: `24` source centres and `40` reference centres have support before the cap.
The bound is `24`, below the necessary total `20 + 10 = 30`.
Another budget cannot create missing upstream support with the same centres and compatibilities.
Even a bound reaching `30` does not prove that thirty associations without reuse exist.
Links, ambiguities, identities and distribution conditions remain to check.
This reading uses retained counters; it does not manufacture pairs to reach the bound.

## 6. Repeat the fictional workshop

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The factory uses new invented geometry without requiring FITS, telescope or external catalogue.
It prepares pairs and models from invented positions to build the exercise input.
The tracer does not fit them; it rereads those fictional results.
The script remains an example, not a `gar` subcommand.
Choose a fresh destination under `local/` and retain past trials.

1. Create the example and produce its trace.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/triangle_budget_trace_demo.py --output local/reg05-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` when the report is created.
Output contains `previous.json`, then `trace.json` with schema `gar-triangle-budget-trace-1`.
The first file retains fictional input; the second describes tracing only.
The demonstration checks fictional counters without a new astronomical result.
An existing destination is refused; no previous output is overwritten.

2. Read the trace report.

```powershell
Get-Content -LiteralPath local/reg05-demo/trace.json
```

**Check.** Distinguish support before the cap, retained support, complete loss and partial loss.
Comparison requires the same votes and counters as REG-04.
An observed loss does not authorize increasing the budget after results.
The final outcome retains exact reproduction and limits without a method change.

| Field or state | Meaning |
|---|---|
| `not_traced_no_saved_matrix` | Missing historical matrix; read `saved_status` without new computation |
| `exact_replay` | REG-04 votes and counters exactly reproduced |
| `trace.source`, `trace.reference` | Separate per-centre counters on each side |
| `raw_triangle_incidence` | Number of raw triangles involving this centre |
| `usable_triangle_incidence` | Number of valid triangles involving this centre |
| `length_compatible_support` | Length-compatible support before orientation filtering |
| `support_before_cap`, `support_after_cap` | Support compared before and after the cap |
| `support_lost`, `partial_loss` | Lost quantity and presence of partial loss |
| `saved_vote_class` | Class read from the saved matrix |
| `source_causes`, `reference_causes` | Algorithmic-cause summaries per side |
| `pairing_performed`, `fit_performed` | `false` for the tracer without a new pair or model |
| `COM01_gate_passed`, `physical_cause_established` | `false`: no qualified recovery or physical cause |

An `outside_centre_cap` centre receives no invented counters; it retains that cause and an unknown class.
Incidence counts triangles involving the centre here, not distinct stars.
The reference side reads the transposed matrix: its columns become rows.
Transposing exchanges rows and columns.
The same reference centre can appear in several comparisons; those traces are not distinct stars to add together.


## 7. Keep real work local, bounded and private

The real portion reads only three sealed JSON inputs: REG-02 catalogue, REG-04 result and REG-04 provenance manifest.
JSON is a text format organizing data into fields.
**Provenance** states which files and versions produced a result.
The manifest must link expected reports with their hashes.
A hash identifies file bytes; it is checked before and after reading.
Each JSON stays limited to `4` MiB.

No FITS, USB, other centre, analysis network or archive scan is used.
Links and existing outputs are refused; new results stay under `local/`.
Monitoring retains `600` seconds and process memory below `4` GiB.
It requires free RAM above `1` GiB and free disk above `3` GiB.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
An insufficient or unknown resource remains a refusal; missing final evidence stays explicitly missing.

Already seen data retain exploratory scope.
Real coordinates, identifiers, detailed counters and traces stay private; only general status will be published after review.
No matching, fitting, pixel, track or COM-01 processing is added.
[REG-04 results](VOTES-TRIANGLES-COMPATIBLES.md) remain retained with their conditional model and refusals.

## 8. Troubleshoot without changing results

| Symptom | Action and checkable result |
|---|---|
| Missing matrix | Retain unknown or inapplicable status; do not compute a new case |
| Different votes or counters | Retain stop; do not correct historical evidence |
| Centre outside considered positions | Retain as unexamined, not without support |
| Positive pre-cap support, zero afterward | Retain complete loss without inferring an absent star |
| Support remains positive despite loss | Retain support and partial loss |
| Retained votes but no pair | Also read the saved vote class |
| Inconsistent provenance or hash | Retain refusal; do not substitute another report |
| Existing output | Choose a fresh directory for another authorized exercise |

Public illustrations are fictional with text descriptions.
The [project roadmap](../../ROADMAP.en.md) separates diagnostic delivery and scientific qualification.

## 9. Outcome of 1 January 2027

**Exact trace delivered without a new pair or model.** The `120` targeted tests pass.
Sources published at commit `0c20de2` stay frozen during computation.
Tests check classes, provenance, refused inconsistent votes and absence of a new fit during tracing.

### Entirely fictional example

New fictional geometry exactly reproduces REG-04 votes and candidate counters.
Traces distinguish retained support from support lost at the cap.
A controlled test examines `1105` candidates while retaining the unchanged `1000` cap.
It retains a case where a centre loses all its support at that stage.
Other classes and partial losses are also checked by tests.

The factory prepares fictional inputs with historical tools, which can calculate a fictional model.
The tracer then works on these inputs without new pairing or fitting.
`pairing_performed`, `fit_performed`, `COM01_gate_passed` and `physical_cause_established` remain `false` in the trace.
These results qualify no identity or physical cause on the real sky.

### General real outcome

Votes, candidate counts and cap indicator exactly reproduce REG-04.
Inputs stay unchanged and the trial finishes under monitoring on JSON only.
Observed causes include support entirely lost at the cap, incompatible lengths, incompatible orientation and retained support.
Partial losses are retained too.

The cap affects some centres but does not explain every missing support.
A measured centre without retained support is not an absent star.
The trace describes a cause within fixed computation; it proves neither identity, physical absence nor new astronomical precision.

Reading centres supported before the cap also gives a necessary upper bound on possible pairs.
For some comparisons, this bound stays below training and control minima.
Reallocating only the budget would therefore be insufficient with the same centres, filters and compatibilities.
A sufficiently large bound still proves neither unique pairs, sufficient distribution nor an admissible model.
Precise real counts, epochs, indices, coordinates and traces stay private.

No FITS, USB, analysis network, new centre, pairing or real fit is used.
Previous pairs, partitions, models and scores remain retained.
COM-01 is not executed and no natural recovery is qualified.

### Proposed next step, not executed

`REG-06` is proposed to examine remaining ambiguities and pair feasibility without forcing matches.
No new tuning, cap change or partition is executed in this batch.
The [current roadmap](../../ROADMAP.en.md) retains next contracts and limits.
