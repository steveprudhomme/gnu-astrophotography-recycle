# Describe displacement scales from retained reports

[French source](../DECRIRE-ECHELLES-T1.md).

**Purpose.** Describe the same displacements in several ways without rereading an image or fitting again.
This guide accompanies `0.17.0-alpha.27`, package equivalent `0.17.0a27`.
The [S23 plan](../../ROADMAP.en.md#t1-s2d-23--describe-displacement-scales-from-reports) fixes inputs, descriptors and limits before calculation.
**Status: limited fictional and real analyses complete.** Execution remains distinct from scientific qualification of measurements.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. One step, several descriptions

A displacement indicates how far an imposed centre moves from its initial reference.
A pixel is an image cell; no new image is opened here.
`dx` indicates horizontal offset; `dy`, vertical offset.
An initial reference is the result retained before grid offsets.
The grid remains S22's, with the same states; no new position is sought.

The same pixel step can occupy a different share of a wider source.
A width describes the spread of the light model without guaranteeing centre precision.
The file retains axis widths under names `sigma_x` and `sigma_y`.
These values do not become new measured instrumental errors.

![Conceptual diagram: the same offsets are described in pixels, relative to widths and through a retained formal distance](../images/echelles-locales-t1.svg)

**Read without the image.** The same retained state supplies three descriptions without changing its displacement.
Native distance uses pixels; axis ratios use widths specific to the reference.
Formal distance reuses a local prediction and an already recorded factor.
Missing information stays unknown with its reason; the diagram shows neither a real measurement nor a new image.

## 2. Read the three descriptors

A descriptor is a number describing a property without deciding whether the result is accepted.
Units indicate how to read that number.
A square root turns squared distance into distance; formulas write it as `sqrt`.

| Description | Retained formula | Unit and limit |
|---|---|---|
| Native distance | `sqrt(dx²+dy²)` | Native pixels; no image transformation |
| Axis displacements by width | `dx/sigma_x`, `dy/sigma_y` | Dimensionless; signs retained, reference-specific widths |
| Width-relative distance | `sqrt((dx/sigma_x)²+(dy/sigma_y)²)` | Dimensionless; this summary does not become position uncertainty |
| Formal distance | `sqrt(prediction_GN/I)` | Dimensionless; uses already retained values only |

The axis norm does not correct `rho`, a model shape parameter.
Squared native distance is `dx²+dy²`.
Six descriptive grouping values are fixed: `0`, `0.0625`, `0.125`, `0.25`, `0.3125`, `0.5` squared pixels.
They come from the grid; no value is chosen after inspection to manufacture a locality threshold.
A squared pixel here is the unit of a squared distance, not a newly measured image area.

`prediction_GN` is the cost change predicted by the already recorded local Gauss–Newton approximation.
`I` is the historical inflation factor retained with that prediction.
The new analysis recalculates neither that factor nor covariance.
Covariance is a table describing linked parameter variations; no matrix is inverted in this stage.
Formal distance becomes neither a probability nor validated instrumental uncertainty.

Cost `Q` adds squared weighted differences between model and data.
Weighting means applying a retained weight to each difference.
`Q0` is the initial reference cost; `deltaQ` is the difference from that cost.
The source-specific relative change uses `deltaQ/max(1,abs(Q0))`, where `abs` removes the sign.
Normalizing by `Q0` does not erase background, noise or brightness differences between sources.
The observed/predicted ratio stays unknown at the centre, with a nonpositive prediction or when a prerequisite is missing.
An absence never becomes zero to fill a table.

## 3. Prepare fictional reports without rerunning S22

The [installation guide](../../INSTALL.en.md) describes the project environment.
S23 analysis uses Python `3.13.6` and its standard library, the tools supplied with Python.
The declared project minimum, `3.12`, does not replace this observed recipe; no other version is certified.
The `.venv` interpreter runs Python code from the S23 copy.

The [fictional S22 path](COMPARER-TEMOIN-ACCEPTE-T1.md) must already have created its plan, comparison and cited JSON.
These artifacts come from version `0.17.0-alpha.26`; metadata is read without rerunning a historical version gate.
Under the current version, do not rerun S22 commands to recreate those results.
If the workshop is missing, create it in a separate source copy of S22 version `0.17.0-alpha.26`, following its guide.
Keep the directory structure and referenced files; moving only the plan and comparison is insufficient.
Summaries and JSON evidence must remain accessible with the same relative paths and hashes.

The base is the folder containing this retained workshop.
By default it is the current repository root.
`GAR_BENCHMARK_BASE` identifies this local-data base without selecting an old engine.
If the workshop comes from another copy on C:, replace the first line of step 1 with its absolute path.
The S23 driver stays in its own source; inputs, references and outputs remain under the chosen base's `local/`.
The following command paths refer only to the fictional workshop.

Choose a fresh output folder without symbolic links or reparse points.
Keep the base on C:, without USB, D:, catalogue or analysis network access.
Monitor the actual process: `600` seconds, peak below `4` GiB, free RAM above `1` GiB.
Keep more than `3` GiB free on C:.
GiB is a size unit for memory or files.
Collect analysis completion before using its output; commands do not replace this monitoring.

1. Set the fictional base, paths and hashes.

```powershell
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$planS22 = Join-Path $baseAtelier 'local/atelier-temoin/prepare/plan.json'
$comparaisonS22 = Join-Path $baseAtelier 'local/atelier-temoin/comparison/comparison.json'
$sortie = Join-Path $baseAtelier 'local/echelles-t1'
$empreintePlan = (Get-FileHash $planS22 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS22 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** `$baseAtelier` must identify the retained base on C:.
A SHA-256 hash is an identifier computed from file bytes.
For another retained copy, replace the first line with its absolute path without modifying JSON.

2. Analyze both verified JSON files.

```powershell
.\.venv\Scripts\python.exe examples/describe_stellar_locality.py analyze $planS22 --expected-plan-sha $empreintePlan --comparison $comparaisonS22 --expected-comparison-sha $empreinteComparaison --output $sortie
$LASTEXITCODE
```

**Check.** Code `0` means a complete verified ledger, not scientific success.
Code `2` retains an error or incomplete output; do not interpret it as qualification.
The driver writes `analysis.json`, `report.md` and `scales.svg` in the fresh folder.

3. Read retained output status.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code | ConvertTo-Json
```

**Check.** Status fields must confirm finished publication and no late input change.
A failed check retains its reason; do not replace missing data with zero.

4. Read the bilingual report.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** The report retains descriptive groups and unknowns without an automatic locality threshold.

5. Open the figure in a local viewer.

```powershell
Invoke-Item (Join-Path $sortie 'scales.svg')
```

**Check.** The figure supports the text; it shows neither a new image nor a validated confidence ellipse.

## 4. Retain unknowns and limits

| Situation | State to retain |
|---|---|
| Missing, nonfinite or nonpositive width | Unknown relative descriptor with its reason |
| Invalid historical prediction or factor | Unknown formal distance; no new covariance |
| Grid centre or nonpositive prediction | Unknown observed/predicted ratio without forced division |
| Missing historical prerequisite | Unknown information; no fabricated validation |
| Source or input changed after publication | Invalidated output; retain incident evidence |

The ledger keeps fifty pairs and one hundred original states without favourable ranking or new selection.
Bounds, diagnostics and prerequisites are described without computing a new gradient or fit.
Widths remain specific to each reference; grouping by native distance does not make them identical.
Here locality means examining a neighbourhood of the centre without setting a new acceptance boundary.
A descriptive pattern demonstrates neither a refusal cause nor general performance.
No covariance, probability, exact position, identification or readmission is adopted.

The driver uses only JSON metadata and standard libraries.
It loads no historical engine or driver, reads no FITS and produces no new light-model evaluation.
Real results stay private; only general status and limits may be published.
This preparation authorizes neither a new image analysis nor the general search.
The experimental command stays separate from `gar`; the DITA manual retains its scope.

**Short check.** Three descriptions of the same step are not three new observations.
Formal distance is not validated instrumental uncertainty; an absence does not become zero.

## 5. Outcome on 23 December 2026

**Tests and fictional analysis.** All `43` clean-copy tests pass on their first run.
Plan and source are published before selected analyses.
The source/test freeze is `d4e573d8586342f9793a7ef5b9bdf6624dfffbc4`.
Fictional analysis finishes with code `0`, without a guard incident.
It retains `analysis.json`, bilingual `report.md` and described figure `scales.svg`.

| Item retained in fictional analysis | Count |
|---|---:|
| Original states | `100` |
| Pairs | `50` |
| Classes by role, group and squared radius | `24` |
| Available noncentral observed/predicted ratios | `96` |
| Unknown central observed/predicted ratios | `4` |
| New fits / image reads | `0 / 0` |

The four central ratios stay unknown with their reasons; they do not become zeros.
Comparison retains the same states, bounds, diagnostics and references without new selection.
Analysis executes no historical version gate and imports no external numerical library.
No gradient, light model or new covariance is computed; no covariance matrix is inverted.
The described arithmetic operations come solely from already retained JSON values.

**Private real-analysis status: complete.** Internal JSON reviews report no blocker within this scope.
Real values and reports stay private; no new real numerical value, path, timestamp, coordinate or medium is published here.
The coordinator supplies this status without real products being read by the documentation agent.

**Scope.** The ledger describes scales; it establishes no new locality or acceptance threshold.
Formal distance is not validated instrumental uncertainty, and a descriptive pattern explains no single cause.
Historical engines, settings, refusals, measurements and covariance remain preserved.
No position, identity, precision, readmission or general performance is certified.
This report analysis authorizes neither a new image analysis nor the general search.
