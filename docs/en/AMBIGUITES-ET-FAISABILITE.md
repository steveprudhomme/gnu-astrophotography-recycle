# Understand ambiguities and possible pairs

[Version française](../AMBIGUITES-ET-FAISABILITE.md).

**Purpose.** Count possible associations without reusing a centre, then constrain a separate trial when its conditions hold.
REG-06 uses saved votes; it creates no new triangle vote or measured centre.
It accompanies `0.17.0-alpha.47`, package equivalent `0.17.0a47`.
**Status: certificates delivered; real conditional trial not triggered.**
Retained graphs permit no additional pair through tie resolution alone; COM-01 remains unexecuted.

The [REG-06 plan of 1 January 2027](../../ROADMAP.en.md#reg-06--ambiguity-bounds-and-conditional-trial-1-january-2027) precedes code and trials.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This route targets beginners aged 10 with assistance, without claiming a verified school level or a child trial.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) apply to explanations and images.

## 1. Imagine links between two lists

Imagine two lists of measured centres, one per image.
A line drawn between centres means that votes allow this association in the studied graph.
A **graph** is this collection of points and links.
A point is a **vertex**; a link is an **edge**.
The two lists make this a **bipartite** graph: a link always connects the two sides.

An **injective matching** chooses links without reusing a centre on either side.
Its **cardinality** is the number of chosen links.
A **maximum-cardinality matching** reaches the largest possible number of links.
Several choices of the same size can exist.
An **ambiguity** here means that several choices remain possible, not that a physical object is identified.

![Entirely fictional diagram: three links possible without reuse, including one essential edge, then gates separating graph proof and conditional trial](../images/ambiguite-faisabilite.svg)

**Read without the image.** Fictional centres A and B can each connect to X or Y.
C connects only to Z.
Two three-link choices exist: A–X, B–Y, C–Z or A–Y, B–X, C–Z.
Edge C–Z belongs to both choices; it is essential.
This graph proof establishes no stellar identity.
The second part of the diagram requires the separate profile’s conditions before any fit.

## 2. Read the contract

| Field | REG-06 contract |
|---|---|
| Purpose | Establish association capacity, uniqueness and limits from retained votes |
| Deliverable | Checkable certificates, retained ambiguities, then conditional trial or explained stop |
| Completion criterion | Checked proofs and traced trial, or explicit refusal; success is not required |
| Steps | Reproduce the strict rule, study graphs, check conditions, retain outcome |
| Owner | Coordinator for code, computations and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues, REG-04 votes, REG-05 trace and provenance manifest |

The [REG-05 trace](TRACER-BUDGET-TRIANGLES.md) showed that the cap alone cannot explain every missing support.
A sufficiently large bound did not guarantee associations without reuse.
This step checks that constraint using links actually retained.
A mathematical proof about these links does not turn their geometric origin into independent physical identification.

## 3. Phase A: prove what graphs allow

The strict REG-04 rule stays unchanged.
A strict pair requires a unique reciprocal maximum of row and column.
The new diagnosis must exactly reproduce those pairs before continuing.

Two graphs are then studied separately.
The first retains all positive votes.
The second retains links simultaneously reaching a row and column maximum, including ties.
Ties become visible for diagnosis; they replace no previously admitted pair.

For each graph, computation provides a maximum-cardinality matching and an equally sized vertex cover.
A **vertex cover** touches every edge at one or both ends.
Together these form a **certificate**: proof that the stated maximum size is exact.
The matching proves that this size is possible; the cover prevents a larger size.
The program checks that every edge is covered.

Within the maxima graph, an edge is **essential** when every maximum-cardinality matching must contain it.
To check this, the program removes that edge and recalculates the possible cardinality.
If cardinality falls, the edge is essential.
Otherwise, another equally sized witness shows that the edge can be avoided.
A **witness** is an example choice proving a possibility within the graph.
This witness is not a newly admitted physical pair.

### Read the bound without confusing possibility and proof

The REG-05 bound counts centres supported before the cap, separately on each side.
The smaller count remains an upper bound, not a guarantee.
Exact cardinality also considers links and the prohibition on reusing a centre.
A sufficient cardinality still guarantees neither spatial distribution, an admissible model nor true identity.
Ties can leave several maximum matchings.

## 4. Phase B: a separate conditional profile

Phase B is authorized only when all its prerequisites hold.
The maxima graph must allow at least `30` pairs and more pairs than the historical strict rule.
It must also contain at least `10` essential edges.
Failure at this gate remains a refusal, without manufacturing additional links.

1. Before any fit, reserve `10` essential controls using the REG-03 spatial rule.
2. Check their presence in `6` cells and `4` quadrants.
3. Enumerate maximum matchings, limited to `1000` assignments.
4. If enumeration is incomplete, retain stop without choosing an assignment.
5. For each assignment, fit only training pairs.
6. Require at least `20` training associations within the native `3`-pixel radius.
7. Compare only training errors, then freeze the unique best choice.
8. After freezing, evaluate controls with unchanged `fit_controlled`.
9. If control refuses, retain that refusal without trying another choice.

An **assignment** here is a maximum matching proposed by the graph, not a moving-object trajectory.
Essential controls remain identical across all assignments.
Their positions produce no selection or tuning score.
However, they participated in earlier votes and geometric assignment.
This separation therefore proves neither absence of bias nor independent physical identity.

The score is the **training sum of squared residuals**, or SSE.
A **residual** measures the difference between a measured position and the position given by the model.
Squaring these differences and adding them gives the SSE.
A smaller SSE indicates better agreement on training data without qualifying controls.
No point is removed to improve this score.
Scores are considered equal with `rtol=atol=1e-12`.
This accounting tolerance handles floating-point computation; it is not a new astronomical admission threshold.
A tie for best score remains a refusal to choose.

The six historical gates remain `20` training pairs, `10` controls, median ≤ `0.75` pixel, p95 ≤ `1.5` pixels, `6` cells and `4` quadrants.
The median divides errors into two halves. The p95 gives the level reached by approximately `95` % of errors.
The association radius stays at `3` pixels.
The result remains conditional on geometric associations, even when all gates pass.

## 5. Repeat the entirely fictional example

**Prerequisites.** Use the [installed local copy](../../INSTALL.en.md) with its Python environment.
Run the following commands from the repository root in PowerShell.
The output directory must be new and under `local/`.
The demonstration is a development example, not a new public `gar` command.
Its votes and positions are fictional; they are not a Seestar photo or observation.

1. Open PowerShell at the project root.
2. If `local/reg06-demo` does not exist, run this block.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/vote_feasibility_demo.py --output local/reg06-demo
$LASTEXITCODE
```

3. Check retained files in the new directory.

```powershell
Get-Content -LiteralPath local/reg06-demo/result.json
```

**Expected result.** `result.json` contains `input_kind=synthetic`, proofs in `analysis` and the conditional outcome in `trial`.
Expected exit code is `0` for this completed example; an error does not become scientific success.
`truth.json` separately retains fictional truth after `result.json` is saved.
The program must retain ambiguities and refusals, even when a drawing suggests an association.
Existing output must be refused; do not delete old results to hide a trial.
Fictional truth is used after results are saved, never to choose an assignment.

### Find evidence within the JSON

`analysis.strict_pairs` retains strict-rule pairs.
`analysis.positive_graph` gives the positive-vote graph certificate.
`analysis.mutual_graph.certificate` gives the maxima certificate, with `cardinality`, `witness`, `cover_source` and `cover_reference`.
`essential` retains essential edges and certificates after removal.
`alternatives` retains witnesses avoiding other edges of the initial witness.
`unique_maximum` indicates whether this graph’s maximum is unique.
These fields establish no physical identity.

`trial.status` retains the conclusion of profile `training_only_tie_v1`.
`controls_used_for_selection=false` indicates that controls do not separate hypotheses.
`enumeration_complete`, `scores` and `selected_assignment` appear when the corresponding stage was reached.
An absent field is not a zero value or a successful stage.
`COM01_gate_passed` and `physical_identity_established` remain `false`.
The real report uses schema `gar-vote-feasibility-1` and keeps historical results separate.
`not_analyzed_no_saved_matrix` means that no saved matrix permits this analysis.
This status proves no absence of a star or physical vote.
An accepted example does not qualify the identity of real centres.

## 6. Preserve limits of real computation

Real computation reads only the four sealed JSON files specified by the plan.
Hashes, meaning file signatures, are checked before and after reading.
Provenance links must agree; a difference stops the trial.
Each JSON stays limited to `4` MiB and private outputs use a fresh directory without links.
Monitoring retains `600` seconds and a process below `4` GiB.
It requires free RAM above `1` GiB and more than `3` GiB of free disk space.

Votes, measured positions, reference, caps and historical results remain retained.
The REG-04 limits of `80` centres and `1000` triangle correspondences stay unchanged.
The `1000`-assignment cap is a separate limit, specific to phase B enumeration.
These limits apply to different objects and are not added together.
No FITS, USB, new detector, trajectory, external catalogue or COM-01 processing enters this batch.
The data have already been examined: the result remains exploratory.
Real details, coordinates, identifiers and reports stay private.

## 7. Troubleshoot without forcing a result

| Symptom | Action and checkable result |
|---|---|
| Different strict pairs | Retain stop without correcting historical votes |
| Inconsistent cover or cardinality | Retain certificate failure |
| Cardinality too small | Retain impossibility within this graph without manufacturing a pair |
| Insufficient essential edges | Keep phase B closed |
| Insufficient control distribution | Retain refusal before fitting |
| Truncated enumeration | Choose no assignment |
| Equal best SSE values | Retain ambiguity without using controls to break the tie |
| Final model refused | Retain refusal without a second assignment trial |
| Existing output directory | Choose another fresh directory for an authorized exercise |
| Apparently corresponding drawn star | Separate visual intuition from independent identity evidence |

## 8. Outcome of 1 January 2027

**Certificates delivered; real conditional trial not triggered.** The `145` targeted tests pass.
Sources are published at commit `64656fc` before real computation.
An exhaustive oracle compares the `512` possible graphs of size `3 × 3`.
Tests check certificates, essential edges, controls excluded from selection and refusals without another trial.
They also retain stops on tied scores or incomplete enumeration.

### Entirely fictional example

The example retains `29` strict pairs; maxima-graph cardinality reaches `30`.
It contains `29` essential edges but its maximum matching is not unique.
The `2` maximum assignments are completely enumerated before selection.
Training-only selection recovers the correct fictional edge without receiving truth.
The model reaches `accepted_conditional_on_pairs` with controls fixed before fitting.
This result proves no real physical identity or absence of bias.
Tests also perturb controls without changing assignment selection.

### General real outcome

Certificates are delivered and strict pairs exactly reproduced.
Within every analyzed retained positive graph, maximum cardinality equals the number of already retained strict pairs.
Resolving ties differently therefore cannot increase the capacity of these current graphs.
Maxima graphs are unique at graph level; this establishes no new physical identity.
The earlier local ambiguity provides no additional pair without reusing a centre.

Refused comparisons remain below required minima, even within the positive graph.
The separate profile retains `not_needed_or_ineligible`: no real hypothesis selection or new fit is performed.
The earlier conditional model and refusals remain retained.
This outcome says nothing about a star absent from the sky or links that were not retained.

The four JSON files stay unchanged and the trial finishes under monitoring.
No FITS, USB, analysis network or new parameter after the result is used.
Precise real counts, epochs, indices, coordinates and graphs stay private.
COM-01 is not executed and no natural recovery is qualified.

### Proposed next step, not executed

`REG-07` is proposed to establish exact capacity of the compatible graph before the cap.
REG-05 provided only a marginal bound at this stage, not constraints from every link.
No new trial, cap change or allocation is started before this proof.
The [current roadmap](../../ROADMAP.en.md) retains this proposal and criteria for the next contract.
