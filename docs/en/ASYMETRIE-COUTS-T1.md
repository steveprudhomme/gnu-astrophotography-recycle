# Examine both sides of retained costs

[French source](../ASYMETRIE-COUTS-T1.md).

**Purpose.** Compare costs already recorded for opposite offsets without opening an image or rerunning a fit.
This guide accompanies `0.17.0-alpha.32`, package equivalent `0.17.0a32`.
The [S28 plan](../../ROADMAP.en.md#t1-s2d-28--examine-retained-cost-asymmetry) fixes calculations before selected analysis.
**Status: documentation preparation; analyses and verified outcomes pending.** No favorable result is assumed.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Understand what is compared

A model represents light through calculation; its cost summarizes weighted differences from data.
Retained weights give those differences their importance.
An offset moves the fixed model center; its other parameters were already fitted in S27.
S28 only reads these recorded results without a new model or fit.

`h=(dx,dy)` denotes an offset; `-h=(-dx,-dy)` is its exact opposite.
`dx` is horizontal; `dy` is vertical; a pixel is an image cell.
Both sides must belong to the same level, role and group with their own initial reference `Qref`.
A role distinguishes reference and witness; a group distinguishes their retained references.
Raw changes are `ΔQ(+h)=Q(+h)-Qref` and `ΔQ(-h)=Q(-h)-Qref`.
Symbol `Δ` indicates a change; these values come from reports without a new correction.
Absolute costs from different references are never subtracted.

![Conceptual diagram: odd half-difference, even half-sum, separate zeros and conditional quotients without invented measured costs](../images/asymetrie-couts-t1.svg)

**Read without the image.** The opposite changes share their own reference.
Their half-difference gives `O`, which flips sign when sides switch.
Their half-sum gives `E`, unchanged by that switch.
Zeros stay separate without subtraction or recentering; an impossible division stays unknown.
The diagram explains formulas, not an observed image or measured cost values.

## 2. Read the odd and even components

Here, “odd” and “even” describe a sign change, not counts of objects.

| Name | Formula | Simple reading |
|---|---|---|
| Odd component | `O=(ΔQ(+h)-ΔQ(-h))/2` | Half the difference between sides |
| Even component | `E=(ΔQ(+h)+ΔQ(-h))/2` | Half the sum of sides |
| Offset length | `r=sqrt(dx²+dy²)` | Distance from the fixed center, in pixels |
| Directional quotient | `D=O/r` | Odd component divided by length |
| Asymmetry ratio | `abs(O)/abs(E)`, if `E` is nonzero | Odd size compared with even size |

`sqrt` means square root; `abs` indicates absolute value, a size without its sign.
Quotient `D` is not a measured gradient; no slope is fitted across several points.
A gradient describes local changes along directions; this finite quotient does not provide that qualification.
An odd component can motivate a hypothesis; it does not demonstrate a physical or numerical cause.

The even component is compared with the retained Gauss–Newton prediction only if that prediction is available and symmetric.
This prediction is a mathematical approximation of cost change, not a new independent measurement.
Ratio `E/GN` stays conditional; a missing prerequisite or zero denominator retains its unknown reason.
An unknown ratio is never replaced with zero.
No asymmetry threshold, locality domain or best offset is selected after results.

## 3. Keep zeros and repetitions separate

The side called positive is fixed by `dx>0`, or by `dx=0` and `dy>0`.
This choice orders pairs; it does not choose a better physical direction.
A problem’s twelve pairs cover its twenty-four nonzero cells.

| Item retained in the contract | Count |
|---|---:|
| Source cells | `400` |
| Opposite pairs | `192` |
| Covered nonzero cells | `384` |
| Zeros kept separate | `16` |
| Pairs per problem | `12` |
| Level/role/group problems | `16` |

Zero costs stay present; they are neither subtracted nor used to recenter changes.
Repeated positions across levels keep their lineage; they do not become independent observations.
Lineage links each result to retained sources, paths and hashes.
Relative tolerance `1e-10` checks only numerical consistency of evidence.
It does not become a scientific admission threshold or instrumental precision.
Sources, references, costs, parameters, states and historical refusals stay unchanged.

## 4. Analyze retained fictional reports

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new driver loads no historical module or numerical package.
It opens no FITS, pixel or model and calculates no gradient or covariance.
A covariance describes linked parameter variations; no new covariance is produced.

The [fictional S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md) must already be retained with all its cited JSON files.
These products come from `0.17.0-alpha.31`; they are read without running an old fixed-version command.
If the workshop is missing, follow that guide in a separate copy of that version with its own environment.
Moving only the summary does not retain its complete lineage.
The protocol and its receipt stay unchanged; no new image authorization is created.
The image path can stay as metadata without the image being opened.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new driver and environment stay those of the current version.
Choose a fresh output without USB, D:, catalog, symbolic links or reparse points.
These links redirect to other locations.

Arrange monitoring of the actual process before starting with a helper; commands do not alone measure its resources.
Keep a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
At the first incident, retain its reason and partial products without edits or another analysis to obtain success.

1. Set the three fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-couts-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The summary, protocol, receipt and all cited JSON files stay accessible under the retained base.
A SHA-256 hash is an identifier calculated from file bytes.

2. Analyze opposite costs from verified JSON files.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `analysis.json` and bilingual `report.md` if analysis finishes.
Code `0` describes a complete verified analysis; code `2` indicates an incomplete analysis or refusal.
A refusal can occur before directory creation; retain its message.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-cost-asymmetry-analysis-1`; counters distinguish cells, pairs and zeros.
A success code qualifies neither the instrument, a global minimum nor an object’s identity.

4. Read the bilingual report.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Components, quotients, unknowns and separate zeros stay described without a new measurement or cost correction.
No new scientific SVG is produced; this guide’s diagram stays conceptual.

## 5. Troubleshoot without reinterpreting a refusal

| Symptom | Action and result to check |
|---|---|
| A pair is missing or appears twice | Retain the refusal; do not seek another neighbor |
| A hash differs | Retain the refusal; do not substitute other evidence |
| A value is nonfinite | Retain the refusal and reason without inventing zero |
| `E` is zero | Keep the asymmetry ratio unknown |
| A prediction is missing or asymmetric | Retain the reason; do not calculate a forced ratio |
| An odd component seems important | Keep both sides; do not infer a cause or better direction |

**Small check.** The even component stays unchanged when sides switch; the odd component flips sign.
A retained zero is not a correction; a directional quotient is not a measured gradient.
New real reports and details stay private; only their general status can be published.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This analysis creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

## 6. Outcome

**Pending.** Tests and selected analyses must finish before their verified results are added.
Contract counts are not yet observed analysis counters.
Internal reviews stay distinct from external scientific validation.
