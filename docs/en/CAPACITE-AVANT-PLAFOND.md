# Measure possible correspondences before the cap

[Version française](../CAPACITE-AVANT-PLAFOND.md).

**Purpose.** Check whether links excluded by the cap could increase the number of distinct pairs.
REG-07 reads local JSON catalogues and reports; it reads no FITS.
It accompanies `0.17.0-alpha.48`, package equivalent `0.17.0a48`.
**Status: diagnosis delivered; before-cap capacity is insufficient for the examined refused comparisons.**
This step searches for no model or moving object.

The [REG-07 plan of 1 January 2027](../../ROADMAP.en.md#reg-07--exact-capacity-before-the-cap-1-january-2027) precedes code.
The coordinator reread the private Google Drive guide; its contents and private link are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to this FR/EN route.
The learning objective targets beginners aged 10 with assistance; no child trial or school level is declared verified.

## 1. Understand the question

Imagine two lists of measured centres, one per image.
A **centre** is a measured position; it is not an identified star.
A **catalogue** here groups centre measurements within a **JSON** file, a format containing named values.
A link connects two centres that triangles make compatible.
Two **compatible triangles** respect historical filters, lengths and orientation.
An **orientation** here indicates the direction of travel around three vertices.

A **vote** is support that a triangle pair gives to a link between centres.
The **cap** limits operational votes to contributions from `1000` triangle correspondences.
These operational votes are used by existing pairing rules.
REG-05 counted centres supported before this cap, separately on each side.
This **marginal bound** ignores centres that share the same partner.
REG-06 established exact capacity of links retained after the cap.
REG-07 now examines possible links before this selection, without changing the selection itself.

A **graph** is a collection of points and links.
A graph point is a **vertex**; a link is an **edge**.
An **injective matching** chooses links without reusing any centre on either side.
Its **cardinality** is its number of links.
The **exact capacity** is the largest possible cardinality in this graph.

![Entirely fictional principle diagram: two pairs after the cap; more links before the cap, but still only two possible pairs](../images/capacite-avant-plafond.svg)

**Read without the image.** After fictional selection, A connects to X and C connects to Y: two pairs are possible.
Before this selection, B also connects to X, while C can also connect to Z.
All three centres are supported on each side, but A and B share X.
Choosing three links without reusing a centre remains impossible.
Before and after capacities are therefore `2`, while the before-cap marginal bound is `3`.
This drawing explains a constraint; its numbers describe no photograph or demonstration output.

## 2. Read the contract and limits

| Field | REG-07 contract |
|---|---|
| Objective | Count possible distinct correspondences before the cap |
| Inputs | Six sealed local JSON files: REG-02 catalogues and REG-04, REG-05, REG-06 evidence |
| Deliverable | Graphs, certificates and before/after comparison, with explicit stop on a mismatch |
| Completion criterion | Votes and counters reproduced; witnesses and covers checked |
| Owner | Coordinator for code, calculation and publication; documentation agent for the five assigned supports |
| Exclusions | No new operational vote, admitted pair, control, fit or moving object |

The first `80` centres and reference stay identical.
Historical triangle filters remain active.
Distance between the three lengths stays limited to `2` pixels, with matching orientation.
The calculation compares all three lengths together; it does not set three independent limits.
The heap still retains at most `1000` candidates; this **heap** is the structure retaining priority candidates.
No new cap or scientific threshold is introduced.

A **registration model** describes the rotation and shift used to superimpose two images.
**Training** calculates the model; **controls** then measure its errors without participating in its calculation.
Registration requirements remain `20` training pairs and `10` controls.
Limits remain a median of `0.75` pixel and a 95th percentile of `1.5` pixels.
A **95th percentile** is a value below which 95% of the considered errors lie.
Controls must cover `6` cells and `4` quadrants; the historical radius remains `3` pixels.
REG-07 applies no new fit to these requirements.

## 3. Build proof without admitting pairs

For each compatible triangle pair, the diagnosis marks its three links within a Boolean matrix.
A **Boolean matrix** contains only true or false: a link exists or does not exist.
Its size remains at most `80 × 80`, or `6400` cells.
It counts link presence without creating a new operational vote matrix.

Replay retains the historical `1000`-candidate heap in parallel.
Votes, candidate count and cap state must exactly reproduce REG-04.
Before and after incidences must reproduce REG-05.
An **incidence** here counts a centre’s participation in triangle pairs.
After-cap capacity must reproduce the REG-06 positive certificate.
A difference stops diagnosis; no historical result is corrected to continue.

A **certificate** combines a witness matching and an equal-size vertex cover.
A **witness** is a choice of links showing that this size is possible.
A **vertex cover** touches every link at one or both ends.
It prevents any matching from having more links than the cover’s own size.
The agreement between both sizes therefore proves the graph’s exact capacity.

All links within the after-cap graph must belong to the before-cap graph.
Certificates must respect this relationship: after capacity ≤ before capacity ≤ before-cap marginal bound.
Witnesses remain graph proofs, never admitted stellar pairs.
Individually compatible links guarantee no common geometric model.

## 4. Repeat the entirely fictional exercise

**Audience.** Assisted beginners who want to read a diagnosis without opening astronomical images.
**Prerequisites.** A local repository copy and the Python environment described in [INSTALL.en.md](../../INSTALL.en.md).
Run commands from the repository root in PowerShell.
The output directory must be new; previous results stay retained.

1. From the root, run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/precap_capacity_demo.py --output local/reg07-demo
```

**Expected result.** A `local/reg07-demo` directory contains `result.json` derived only from fictional geometries.
Expected exit code is `0` for a completed run.
A completed run does not mean that a physical object was recovered.

2. Open the result with this command.

```powershell
Get-Content -LiteralPath local/reg07-demo/result.json
```

**Expected result.** Cases `translated` and `reflected` let you compare different geometries.
`translated` names the shifted case; `reflected` names the case reflected as in a mirror.
A mirror can preserve lengths without preserving orientation.
The orientation filter remains active for both cases.
The file describes graphs and their proofs without a new fitted model.

3. Compare before and after capacities within each case.

**Expected result.** After capacity never exceeds before capacity.
Capacity can stay identical despite more links before the cap.
No case name replaces reading values and limits within the report.

4. Compare each witness with its vertex cover.

**Expected result.** Sizes are equal and every graph link touches the cover.
Witness vertices are not reused on either side.
The [demonstration code](../../examples/precap_capacity_demo.py) and [tests](../../tests/test_precap_capacity.py) remain available.
The French edition uses the same commands and results.

### Find evidence within the JSON

In the demonstration, `cases` retains both cases, each with its `label` and `diagnosis`.
`diagnosis.before_graph` describes before-cap links; `1` indicates a present link and `0` an absent link.
`before_certificate` and `after_certificate` each provide `cardinality`, `witness`, `cover_source` and `cover_reference`.
`before_marginal_bound` retains the marginal bound; `capacity_gain` measures the capacity difference.
`compatible_triangle_pairs` counts compatible pairs; `retained_triangle_pairs` counts those retained after the cap.
`cap_hit` indicates that compatible-pair count exceeds the historical cap.

`votes_reproduced_exactly` and `incidences_reproduced_exactly` must be `true` for a completed diagnosis.
`after_graph_subset_before` checks inclusion and `certificates_checked` confirms proof checks.
`necessary_count_possible` indicates only whether before capacity reaches `required_pairs`, which is `30`.
`decision` retains `count_possible_not_admitted` or `insufficient_same_centres_and_compatibility`.
`fit_performed`, `pairing_admitted`, `physical_identity_established` and `COM01_gate_passed` remain `false`.

The real report uses schema `gar-precap-capacity-1`, with `epochs` and their optional `diagnosis`.
`not_examined_no_saved_matrix` remains an unexamined case, not a zero capacity.
Historical results are not replaced.
File `inputs.json` retains fictional inputs; `truth.json` separately retains the known answer after diagnosis is saved.
The known answer is not used to select links or a model.

## 5. Read the decision without exceeding proof

| Before-cap capacity | Permitted conclusion |
|---|---|
| Below `30` | This compatibility and these same centres cannot supply `20 + 10` pairs |
| At least `30` | The graph still permits the count condition; no model is authorized |
| No comparable saved graph | Keep the case unexamined without replacing it with zero |
| Failed replay or certificate | Retain stop and its reason |

Sufficient capacity demonstrates neither stellar identity, spatial distribution nor registration accuracy.
This step selects no new way to allocate candidates.
Any further trial requires its own contract before computation.
COM-01 remains unexecuted; no natural recovery or new candidate is announced.

## 6. Preserve data and resources

Real computation uses only the six JSON files explicitly specified in the plan.
Each file is limited to `4` MiB; the manifest is limited to `1` MiB.
A **hash** is a file signature used to check that the file stays identical.
Hashes and provenance links are checked before and after computation.
Provenance describes which files and sources produced a report.

New outputs stay private, within a new directory under `local/`, without symbolic links or junctions.
Real graphs, indices, positions, per-frame counts and paths are not published.
Previous results and originals stay intact.
No FITS, USB or analysis network is used.

Monitoring retains `600` seconds, a process below `4` GiB and free RAM above `1` GiB.
It requires more than `3` GiB of free disk space.
Insufficient resources retain a stop; they do not justify changing the cap.
Real data have already been examined: their outcome remains exploratory.

## 7. Troubleshoot by symptom

| Symptom | Action and checkable result |
|---|---|
| Python command not found | Repeat installation; check that the local environment exists |
| Output directory already present | Choose another fresh directory; retain previous results |
| Different hash or provenance | Retain stop; identify the differing file without replacing it |
| Votes or incidences not reproduced | Retain refusal before any scientific interpretation |
| Witness size differs from cover size | Retain certificate failure |
| More links but no more pairs | Examine shared partners; retain certified capacity |
| Capacity at least `30` | Retain numerical possibility; start no fit |
| Capacity below `30` | Close this path for the same centres and rules |

## 8. Outcome and checks

### Entirely fictional check

The demonstration uses `35` shifted centres, then a reflected triangle of `3` centres.
Positions use native pixels without images or astronomical measurements.

| Case | Before capacity | After capacity | Before marginal bound | Compatible triangles | Retained triangles |
|---|---:|---:|---:|---:|---:|
| `translated` | 35 | 35 | 35 | 6374 | 1000 |
| `reflected` | 0 | 0 | 0 | 0 | 0 |

In `translated`, the cap is reached but capacity does not fall.
In `reflected`, lengths are preserved but orientation prohibits the triangle pair.
Both cases retain `fit_performed=false` and `pairing_admitted=false`.
These results check the fictional diagnosis; they do not predict the outcome of Seestar photographs.

### General real outcome

**Diagnosis complete; examined refused comparisons remain insufficient before the cap.** The `193` targeted tests pass.
The plan precedes code; sources are published at commit `729d392` before real computation.
REG-04 votes, REG-05 incidences and REG-06 after-cap certificates are reproduced.
Before-cap certificates are checked without a new admitted pair.

The cap removes some possibilities, but another allocation is insufficient for these same centres and rules.
An apparently sufficient marginal bound was unattainable because centres shared partners.
Exact capacity accounts for these collisions; separate counts were insufficient.
Every examined refused comparison remains below the necessary `30` pairs, even before the cap.
This conclusion closes the “allocate the `1000` candidates differently” path for these comparisons.
It does not apply to all Seestar photographs or every object present in the sky.

The graph associated with the earlier conditional model already meets the count condition.
No new model or control is calculated; historical results stay intact.
All six inputs stay identical and computation finishes under monitoring.
No FITS, USB or analysis network is used.
Precise counts, frames, indices, coordinates and real graphs stay private.
COM-01 remains unexecuted; no new candidate or natural recovery is qualified.

### Proposed next step, not executed

Prepare a selection of local windows or frames with more distributed and compatible centres.
A **window** here is a group of nearby frames chosen for a limited trial.
Any further analysis needs a separate contract before computation, with retained thresholds and caps.
This selection is not executed within REG-07; no pair is forced to reach the count.

Private evidence will remain under `local/`, without redistribution of observation information.
Software checks do not constitute independent scientific validation.
A diagram or translation demonstrates no WCAG compliance, ISO audit or beginner trial.

[Tutorial chapter113](TUTORIEL.md#113-measure-capacity-before-the-cap--reg-07) accompanies the exercise.
The [current roadmap](../../ROADMAP.en.md) retains proposed, executed and still-open steps.
