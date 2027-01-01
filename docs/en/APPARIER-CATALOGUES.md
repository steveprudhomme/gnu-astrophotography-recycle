# Pair catalogues, then check the model

[French source](../APPARIER-CATALOGUES.md).

**Goal.** Choose a reference before results, propose geometric pairs, then check a conditional model.
REG-03 uses centres already measured by REG-02 without reading a new image.
It accompanies `0.17.0-alpha.44`, equivalent to package version `0.17.0a44`.
**Status: conditional pairs delivered; a model meets the six numerical gates, but the set remains insufficient.** COM-01 is not executed.

The [REG-03 plan of 1 January 2027](../../ROADMAP.en.md#reg-03--reference-and-measured-pairs-1-january-2027) precedes code and the real trial.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable.

## 1. Understand triangles and pairs

Imagine two sheets of points, one rotated and shifted.
A triangle retains side lengths during this rigid motion.
These shapes can help propose which points correspond without proving physical identity.

A **catalogue** lists centres already measured in one image.
A **pair** associates two centres assumed to represent the same star in two catalogues.
The **reference** is the catalogue chosen as the comparison coordinate system.
An **epoch** gives a frame’s place in the supplied list; it does not qualify its UTC time.
**Rigid registration** uses rotation and translation without changing scale.
A **native pixel** is a cell of the original image before reduction or enlargement.

Coordinates come from each image’s measurements; they are not manufactured from a model.
REG-02 identifiers are local; an identical label in two images does not prove a common star.
The method reads no new FITS and compares no centre with an external sky catalogue.

![Conceptual diagram: reference fixed before results, geometric votes, unique pairs, ten controls then conditional model and checks](../images/apparier-catalogues.svg)

**Read without the image.** The reference is chosen before attempting matching.
Triangles of measured centres vote for pairs; only unique mutual maxima are retained.
Ties stay ambiguous and excluded from retained pairs.
A new partition reserves ten controls, then training alone builds the model.
Controls check that model, but their positions already participated in geometric assignment.
The result remains conditional on pairs without independent stellar truth or demonstrated absence of bias.
The drawing is fictional and conceptual; it represents neither a screenshot nor a real observation.

## 2. Read the contract before the trial

| Field | REG-03 contract |
|---|---|
| Objective | Propose explicit geometric correspondences, then check a model |
| Deliverable | Fixed reference, tentative pairs, ambiguities and conditional model or explained stop |
| Acceptance criterion | Reproducible result, six retained gates and documented limits |
| Steps | Choose reference, vote, retain unique pairs, reserve controls, fit and check |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues with measured native positions and unique identifiers |

The new module `src/gar/catalogue_pairing.py` stays separate from historical engines.
Existing thresholds, detectors and catalogues are not changed.
The new REG-03 partition does not erase the quarter partition recorded by REG-02.
Historical refusals retain their scope; the new reference does not rewrite them.

### Choose the reference once

A candidate catalogue must allow at least `20` training centres and exactly `10` distributed controls.
Distribution requires at least `6` occupied cells in the `3×3` grid and all `4` quadrants.
The largest catalogue is retained among eligible candidates.
Equal counts are resolved by epoch order.
This choice does not examine matching success or future model residuals.

If no reference is eligible, the batch stops.
If the chosen reference leads to later failure, it is not replaced to obtain a better result.
An eligibility condition proves neither true correspondences nor a controlled model.

## 3. Vote with triangles before the model

Historical `triangles` functions are reused with retained parameters.
At most the first `80` centres of each catalogue are examined in already recorded flux order.
A **vertex** is a triangle point; a **descriptor** summarizes its side lengths here.
These lengths remain unchanged by rigid rotation or translation.
The descriptor places the three lengths in a list of numbers.

Distance between the two side-length lists must remain at most `2` pixels with the same orientation.
This number does not measure separation between stars.
This tolerance compares triangles; it is not a future registration residual.
Candidates are sorted by distance then indices; at most `1000` compatible triangles contribute votes.
These caps limit the search; they do not mean the whole catalogue has been paired.
Each compatible triangle supports its vertex associations.

### Retain only unique mutual maxima

A **vote** supports a proposed association.
For a source centre, the best reference centre must have a unique maximum vote count.
That reference centre must also select only that same source centre.
Mutual means that the choice goes both ways here.
A tie in either direction stays ambiguous; it is not resolved after reading model residuals.
Ambiguous source indices remain retained in the report.

No fitted model chooses these pairs.
Geometric similarity can nevertheless produce an incorrect association or one dependent on selection choices.
The method therefore retains tentative-pair wording without announcing confirmed identity.

## 4. Reserve ten controls, then fit

The REG-03 partition is built on retained pairs before fitting.
It reserves exactly `10` controls when counts and distribution permit.
Other pairs serve training, with at least `20` associations required.
The rule visits quadrants and favors unvisited cells in the fixed deterministic order.
Deterministic means that identical inputs produce identical choices.

The **grid** divides the image into `3×3` cells.
**Quadrants** are its four large areas: upper left, upper right, lower left and lower right.
Control distribution must still meet spatial gates; ten clustered points do not control the whole field.
Training and control groups remain disjoint for model computation.
No control is removed after its error and no variant is chosen through its result.

Training alone supplies rotation and translation to `fit_controlled` without changing its recipe.
A **residual** then measures the difference between associated positions after transformation.
The **median** divides sorted differences into two equal groups.
The **P95** is a value that `95` % of differences do not exceed.
All controls remain in error statistics even when a difference exceeds the association radius.

| Retained gate | Limit |
|---|---|
| Training associations | At least `20` inside the historical `3`-pixel radius |
| Control associations | At least `10` within that radius |
| Median control residual | At most `0.75` native pixel |
| P95 control residual | At most `1.5` native pixels |
| Occupied control cells | At least `6` in the `3×3` grid |
| Occupied control quadrants | All `4` |

Triangle limits and association radius do not replace error gates.
If a necessary gate fails before fitting, no model is calculated for that epoch.
The reference retains a coordinate-system identity; it is not a measured self-comparison control.
Absent metrics stay unknown without replacement by zero.

| Epoch status | Meaning |
|---|---|
| `reference_identity_not_a_control` | Coordinate-system reference without measured self-control |
| `blocked_catalogue_count` | Insufficient count before matching without a computed model |
| `blocked_paired_count_or_coverage` | Insufficient pairs or coverage before fitting |
| `accepted_conditional_on_pairs` | Six numerical gates met under the pair assumption |
| `refused` | Model fitted but control refused; errors retained |

### Understand the control limitation

Control positions participated in geometric pair assignment.
They do not participate in fitting rotation and translation.
These two facts must stay distinct.
**Selection bias** is an effect of data selection on the resulting outcome.
This procedure demonstrates neither independent stellar truth nor an assessment free of selection bias.
Acceptance remains conditional on supplied pairs; it qualifies neither absolute precision nor astronomical identity.

## 5. Repeat the entirely fictional workshop

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The script creates invented catalogues without FITS, telescope or external catalogue.
It remains an example, not a `gar` subcommand.
Choose a fresh output under `local/` and retain past trials.

1. Create fictional catalogues and record proposals.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_demo.py --output local/reg03-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` and output contains `predictions.json` then `truth.json`.
`predictions.json` retains schema `gar-catalogue-pairing-1`.
True fictional identities are not supplied to the matcher; answers are retained separately after proposals.
The irregular reserved set allows later comparison without claiming a real observation.

2. Read proposals and their states.

```powershell
Get-Content -LiteralPath local/reg03-demo/predictions.json
```

**Check.** Read each epoch; a completed global state does not turn every model into success.
Existing output is refused without deleting or replacing a past result.

| Field | Meaning |
|---|---|
| `reference_epoch` | Reference chosen before matching |
| `capacity` | Counts and distribution evaluated before reference selection |
| `epochs` | Pairs, ambiguities, partition and state of each epoch |
| `independent_identity_validation` | `false`: no independent identity truth is established |
| `controls_participate_in_assignment` | `true`: controls participate in geometric assignment |
| `controls_participate_in_fit` | `false`: controls do not build the fitted model |
| `COM01_gate_passed` | `false`: this output neither starts nor qualifies a comet search |

3. Compare with answers only after retaining proposals.

**Check.** Fictional comparison distinguishes correct pairs, errors and ambiguities without correcting proposals afterward to pass.
The final outcome below retains fictional results and conditional real scope.

## 6. Keep real work exploratory and private

The real portion rereads only REG-02 catalogues already measured and sealed in JSON.
JSON is a text format organizing data into fields.
Before/after hashes check that the report remains unchanged.
A hash identifies file bytes to check integrity.
Links, existing outputs and out-of-scope paths are refused.
No FITS, USB, new detector or external catalogue is needed for this trial.

Monitoring retains `600` seconds, process memory below `4` GiB and free RAM above `1` GiB.
Disk retains more than `3` GiB free.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
An insufficient or unknown resource remains a refusal; a missing final receipt stays reported.

Real catalogues were already seen: matching remains exploratory without independent reserved qualification.
The report retains ambiguous proposals, refusals, reference identity and missing metrics.
Detailed real counts, coordinates, pairs and reports stay private; only general status will be published after review.
No pixel is registered to manufacture a new image in this mission.
No track, comet measurement, COM-01 search or general archive search is performed.
The [REG-01 limits](RECALAGE-CONTROLE.md) and [REG-02 partition](SELECTION-ETOILES-LOCALES.md) remain retained.

## 7. Troubleshoot without choosing the best result

| Symptom | Action and checkable result |
|---|---|
| No eligible reference | Retain the stop; do not invent a usable reference |
| Chosen reference then failure | Retain that choice; do not try a fallback reference after results |
| Tied maximum vote | Retain ambiguity; do not resolve it using the future model |
| Too few pairs or insufficient coverage | Retain refusal before fitting |
| Excessive control residuals | Retain refusal; do not remove unfavorable controls |
| Reference identity | Read it as a coordinate system without independent self-control |
| Conditionally accepted model | Retain pair limitations and possible selection bias |
| Existing output | Choose a fresh directory for another authorized exercise |
| Missing metric | Retain unknown; do not write zero |

Public illustrations are fictional with text descriptions; no new real view is published.
The [roadmap rules](REVISION-ROADMAP.md) distinguish delivery, trial and scientific qualification.

## 8. Outcome of 1 January 2027

**Conditional pairs delivered; the set remains insufficient.** The `72` targeted tests pass.
Sources published at commit `279c30c` stay frozen during computation.
Checked cases include distractors, unrelated fields, vote ties, no fallback reference and invalid inputs.
A distractor is an extra point that does not correspond to the expected source.

### Entirely fictional example

Proposals are retained in `predictions.json` before separate answers in `truth.json`.
Comparison recovers `59` exact pairs out of `60` expected fictional correspondences.
The missing pair stays missing; no edit adds it to improve the result.
A non-reference comparison meets all six gates and has status `accepted_conditional_on_pairs`.
Reference identity remains distinct from that controlled model.

These results check this invented example; they confirm no stellar identity on real observations.
Controls participated in geometric assignment but not in fitting the model.
The check remains conditional on pairs; absence of selection bias is not demonstrated.

### General real outcome

The reference is chosen by the fixed rule without seeking the reference giving the best result.
A conditional inter-frame model meets the six retained historical numerical gates.
The set remains insufficient; other comparisons remain refused for insufficient counts or pairs.
No missing metric or reference identity is presented as a passed control.

Physical identities are not independently verified, and controls participate in assignment without participating in the fit.
Numerical acceptance qualifies neither absolute precision, timing, unbiased assessment nor natural recovery.
The trial uses JSON only under monitoring, with inputs and historical engines retained.
Precise real counts, epochs, coordinates, matrices, pairs and reports stay private.
No FITS, USB or analysis network is used.

COM-01 is not executed and no track or comet motion is measured.
The REG-03 contract delivers conditional pairs and checks with refusals and limits retained.
A separate scientific stage remains necessary before any qualified natural recovery.
