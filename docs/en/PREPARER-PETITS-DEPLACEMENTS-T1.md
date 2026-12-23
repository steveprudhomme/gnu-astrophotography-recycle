# Prepare smaller displacements without executing the trial

[French source](../PREPARER-PETITS-DEPLACEMENTS-T1.md).

**Purpose.** Prepare records for a future trial from retained reports without opening an image or computing new fits.
This guide accompanies `0.17.0-alpha.28`, package equivalent `0.17.0a28`.
The [S24 plan](../../ROADMAP.en.md#t1-s2d-24--prepare-a-smaller-displacement-trial) fixes grids and limits before new costs.
**Status: fictional and private protocols complete, without an image trial executed in this stage.** Future execution remains unauthorized.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Preparation is not measurement

An offset indicates how far an imposed centre moves from its initial reference.
`dx` is horizontal offset; `dy`, vertical offset.
A pixel is an image cell; no image is opened during this preparation.
[S23](DECRIRE-ECHELLES-T1.md) already describes these offsets from reports.
Here the same four problems keep references, groups and centres; only proposed offsets shrink.

The protocol is a set of records describing what might be tried later.
It does not authorize running those calculations: `execution_authorized` remains false.
New observations and observed/predicted ratios stay unknown, with reason `not_executed`, meaning not run.
Even a proposed zero does not become a new centre measurement.

![Conceptual diagram: four proposed grids shrink without authorizing any image computation](../images/petits-deplacements-t1.svg)

**Read without the image.** Four grids retain five axis positions, with factors fixed before new costs.
Their steps shrink; every level preserves offset signs and zeros.
The same offset coordinates can recur between levels; repetitions remain identified.
The diagram represents proposals for one problem, not sky positions or observed images.

## 2. Read factors and repetitions

A factor multiplies a retained offset to obtain a proposed offset.
`alpha` names this factor in the formulas below.
Multiplying by one half divides the offset by two without searching for a better direction.

| Level | Factor `alpha` | Proposed step, in pixels |
|---|---|---:|
| First | `1/2` | `0.125` |
| Second | `1/4` | `0.0625` |
| Third | `1/8` | `0.03125` |
| Fourth | `1/16` | `0.015625` |

Every level keeps five axis positions, therefore twenty-five cells per problem.
Two roles and two groups form four problems; their references are not mixed.
Every level has one hundred proposals; four levels total four hundred future proposals.
Sixteen zeros are included in this total; the other three hundred eighty-four proposals are nonzero.
None of these fits is executed now.

A key is the full label `(role,group,dx,dy)` identifying a proposal within a specific problem.
Levels produce `73` distinct offset pairs per problem, therefore `292` distinct keys across four problems.
The other `108` occurrences are explicitly retained repetitions.
Each repetition points to the first proposal through `first_proposal_id`.
These are not `292` sky positions or independent observations.
Keeping repetitions helps check a future process; it creates no new measured information.

## 3. Separate forecast and observation

Distances and inherited axis offsets are multiplied by `alpha`, preserving unknowns and reasons.
Squared distances follow the square of this factor.
The local Gauss–Newton prediction is an approximation of cost change already recorded in S23.
Its forecast for a smaller offset uses `prediction_GN × alpha²`.
The square `alpha²` means multiplying the factor by itself.
This forecast is algebraic: it comes from a formula, not a new model calculation or image.

An initial reference is the result retained before grid offsets.
Cost describes weighted model/data differences; weighting means retaining a weight for each difference.
Block `inherited_state` keeps the historical state, which may contain its already computed costs.
Those historical values are not new observations.
Block `preview` describes forecasts without producing future observations.
Preparation measures no new observed cost, even when a forecast is available.
A ratio compares observed change with prediction; without a new observation, that ratio stays unknown.
A missing historical prerequisite retains its unknown reason, without zero substitution.

Forecasts do not prove that a future profile will follow the local curve.
They establish neither correct covariance, pixel precision nor a refusal cause.
Covariance is a table describing linked parameter variations; no new covariance is calculated or inverted here.
No new locality or admission threshold is set.

## 4. Prepare the fictional protocol from S23

The [installation guide](../../INSTALL.en.md) describes the project environment.
The observed recipe uses Python `3.13.6` and its standard library, the tools supplied with Python.
The declared project minimum, `3.12`, does not replace this recipe; no other version is certified.
The `.venv` interpreter executes the current driver; it loads no historical engine or image reader.

The [fictional S23 path](DECRIRE-ECHELLES-T1.md) must already have retained `analysis.json` and all cited JSON.
These artifacts come from version `0.17.0-alpha.27`; metadata is read without loading an old driver or executing an old gate.
If the workshop is missing, produce it in a separate source copy of version `0.17.0-alpha.27`, following its guide.
Do not rerun an old fixed-version driver under the current version.
Retain all lineage relative paths and hashes; moving the analysis alone is insufficient.

The base is the folder containing the retained workshop; the default is the current repository root.
`GAR_BENCHMARK_BASE` identifies this local-data base without selecting an old engine.
For another retained copy on C:, replace the first line of step 1 with its absolute path.
Inputs, references and outputs remain under that base's `local/`; new-driver source stays at the current version.
The following commands concern only the fictional workshop.

Choose a fresh folder without symbolic links or reparse points, then prepare its parent before the monitored process.
Keep the base on C:, without USB, D:, catalogue or analysis network access.
Monitor the actual process: `600` seconds, peak below `4` GiB and free RAM above `1` GiB.
Keep more than `3` GiB free on C:.
GiB is a size unit for memory or files.
Collect each completion before using output; commands do not replace this monitoring.

1. Set the fictional base, input and hash.

```powershell
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$analyseS23 = Join-Path $baseAtelier 'local/echelles-t1/analysis.json'
$sortie = Join-Path $baseAtelier 'local/petits-deplacements-t1'
$empreinteAnalyse = (Get-FileHash $analyseS23 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** Analysis and all cited JSON must remain accessible in the retained base.
A SHA-256 hash is an identifier computed from file bytes.

2. Prepare the protocol from verified JSON.

```powershell
.\.venv\Scripts\python.exe examples/prepare_small_displacement_trial.py prepare $analyseS23 --expected-analysis-sha $empreinteAnalyse --output $sortie
$LASTEXITCODE
```

**Check.** The command retains `protocol.json`, bilingual `report.md` and `grids.svg` in the fresh folder.
Code `0` means a complete verified protocol without authorization to run the future trial.
Code `2` signals error or incomplete output; retain the message, even before folder creation.

3. Read protocol status.

```powershell
Get-Content (Join-Path $sortie 'protocol.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, execution_authorized | ConvertTo-Json
```

**Check.** `execution_authorized` must remain false; all new fits, decodes, PRF evaluations and gradients stay at zero.
A PRF describes the light model; no new evaluation of that model occurs here.

4. Read the bilingual report.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** New observations and observed/predicted ratios stay unknown with reason `not_executed`.
Forecasts and repetitions are described separately; no new cost is announced.

5. Open the proposed grids in a local viewer.

```powershell
Invoke-Item (Join-Path $sortie 'grids.svg')
```

**Check.** The figure describes planned offsets; it shows neither observed images, measured results nor a validated quadratic domain.

## 5. What a future trial would still require

Four references remain historical, with unchanged centres, backgrounds, weights, masks, bounds and decisions.
Each future cell would start from its original nuisance parameters, shape/background parameters fitted at an imposed centre.
No neighbour start, reoptimized zero or best cell would be selected.
Zero gates would remain bilateral at historical marker `1e-6`, equality included; a decrease beyond it would also block further work.

The contract plans at most `400` new fits and `16` native decodes for a separate future trial.
Decoding reads image-file values; no decoding occurs in this preparation.
This budget retains repetitions; it does not describe four hundred independent positions.
Another mandate and an executor plan published before code remain required before any image trial.
S24 provides no command authorizing those future calculations and changes no historical-driver restriction.

| Situation | Action and result to check |
|---|---|
| A cited report is missing or its hash differs | Retain refusal and reason without substituting another report |
| A historical descriptor is unknown | Retain the unknown and prerequisite without fabricating zero |
| The same key recurs | Retain its repetition; do not call it a new independent observation |
| A future observation is `null` | Read reason `not_executed`, not a measured zero value |
| An input changes after publication | Invalidate output and retain incident evidence |
| A forecast looks favourable | Retain all planned levels without selecting by agreement |

`null` is JSON notation for an absent value.
Real results and protocols stay private; only general status and limits may be published.
No instrumental precision, position, identity, readmission or general performance is certified.
Preparation starts neither a new image analysis nor the general search.
The command remains experimental and separate from `gar`; the DITA manual retains its scope.

**Short check.** A complete protocol is not an executed trial.
A repeated key is not an independent observation; a forecast is not a new measured cost.

## 6. Outcome on 23 December 2026

**Tests and fictional preparation.** The clean copy passes `36` tests.
Coverage was expanded before publication from `33`, then `34`, to these `36` cases.
Path and memory checks, together with labels, were strengthened before selected preparations.
Historical engines and measurements stay unchanged; results are not tuned after preparation.
Source `bf079a784fea597ee2d338619297fc2aa3baa771` is published and verified before these operations.
Fictional preparation finishes with code `0` and retains `protocol.json`, `report.md` and `grids.svg`.

| Item retained in the fictional protocol | Count |
|---|---:|
| Future proposals | `400` |
| Included future zeros / other proposals | `16 / 384` |
| Distinct `(role,group,dx,dy)` keys across four problems | `292` |
| Distinct offset pairs per problem | `73` |
| Identified repeated occurrences | `108` |
| Proposals executed in this stage | `0` |
| New fits / decodes / PRF evaluations / gradients | `0 / 0 / 0 / 0` |

For the `400` proposals, new observed costs, differences, relative costs and ratios stay unknown with `not_executed`.
Field `execution_authorized` remains false; no new covariance is computed or inverted.
Historical states in `inherited_state` remain retained; their values do not become new measurements.
Forecasts in `preview` remain algebraic without a newly fitted model, locality threshold or announced future success.
Repetitions remain identified; keys are not sky positions or independent observations.

**Private real-preparation status: complete.** Protocols and all new real descriptors stay private.
No new real numerical value, path, timestamp, coordinate or medium is published here.
The coordinator supplies this status without real products being read by the documentation agent.
Reviews are internal; no external scientific validation is claimed.

**Scope.** Complete preparations are not executed image trials.
The future budget of `400` fits and `16` decodes is unused in this stage.
Another mandate and an executor plan published before code remain required to run this separate trial.
Hypotheses concerning precision, covariance, locality, refusal cause and future success still need checking.
No historical measurement is readmitted and no new instrumental qualification or general-search authorization is given.
