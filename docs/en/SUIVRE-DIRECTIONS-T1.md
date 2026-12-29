# Follow nominal directions and retained parameters

[French source](../SUIVRE-DIRECTIONS-T1.md).

**Purpose.** Compare parameters already recorded across four levels without recalculating a model or choosing a better direction.
This guide accompanies `0.17.0-alpha.34`, package equivalent `0.17.0a34`.
The [S30 plan](../../ROADMAP.en.md#t1-s2d-30--follow-retained-directions-and-parameters) fixes the contract before code.
**Status: fictional and real JSON traces complete.** New real details stay private; no instrumental qualification is inferred.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Distinguish a nominal trace from a celestial trajectory

A model represents light through calculation; its parameters describe its shape and image background.
S30 only reads parameters already recorded in S27 and S29 comparisons.
These traces are not celestial-object trajectories and create no new candidates.

`h=(dx,dy)` is an offset of the fixed center; `dx` is horizontal and `dy` vertical.
A pixel is an image cell; no pixel is read here.
The S24 factor, called `alpha`, reduces offsets at each of four levels.
The nominal identifier is `n=h/alpha`, calculated using the retained positive side and exact factor.
“Nominal” means a starting-offset label here, not a unit-length direction.
Dividing by the factor does not normalize vector length.

![Conceptual diagram: distinct collinear identifiers, four levels, retained parameters, signed differences and repeated occurrences](../images/suivre-directions-t1.svg)

**Read without the image.** Nominal identifiers `(0.5,0.5)` and `(0.25,0.25)` share an orientation but stay distinct.
Each trace keeps its four levels, both sides and recorded parameters.
Differences are signed without a new score or threshold.
Repeated occurrences stay present and are compared without rejection.
The drawing represents the contract, not a celestial trajectory, application screenshot or invented measured parameters.

## 2. Keep identifiers and occurrences

Two vectors are collinear when they follow the same line; their lengths can differ.
The reader therefore does not merge collinear identifiers.
They can reach the same offset at different levels; their occurrences stay retained.
A repetition does not become an independent observation.

| Contract item | Count or order |
|---|---|
| Levels | `1 / 2 / 3 / 4` |
| Corresponding factors | `1/2 / 1/4 / 1/8 / 1/16` |
| Positive nominal directions per role/group | `12` |
| Role/group/nominal-identifier traces | `48` |
| Levels per trace | `4` |
| Retained pairs | `192` |
| Covered nonzero cells | `384` |
| Zeros kept separate | `16` |
| Position occurrences, including zeros | `400` |
| Distinct role/group/offset keys | `292` |
| Retained repeated occurrences | `108` |

A role distinguishes reference and witness; a group distinguishes their retained references.
The positive side stays fixed by `dx>0`, or by `dx=0` and `dy>0`.
This choice orders pairs; it does not choose a better physical direction.
Each side is associated with its exact opposite at the same level, role and group.
Zero costs stay raw without subtraction, correction or recentering.

## 3. Read parameters without turning them into new measurements

| Retained parameters | Simple reading and limit |
|---|---|
| `sigma_x`, `sigma_y` | Profile-width parameters along its axes |
| `rho` | Parameter describing a link between the shape’s axes |
| First coefficient | Multiplies the PRF profile without calibrated flux or magnitude |
| Other three coefficients | Constant correction and two background slopes |
| Constraint indicators | Retained state of limits without a new bound |
| Stop, optimality and counters | Earlier calculation diagnostics without new qualification |

A PRF describes the model’s light profile; it is not recalculated here.
The three background terms multiply `1`, `x-xguide` and `y-yguide`; the historical median is added separately.
The guide is the calculation’s reference position; it stays retained.
Profile amplitude and background terms stay model parameters without calibrated photometry.
Calibrated photometry links values to a verified brightness measurement; this analysis does not provide it.
A magnitude is an astronomical brightness measure; no new magnitude is calculated.

Final values and their own initial values are all retained.
A signed difference keeps subtraction order; its sign does not classify a cause.
Comparisons concern opposite sides, their own reference and levels within the same trace.

| Recorded comparison | Subtraction order |
|---|---|
| `differences_plus_minus` | Positive side minus negative side |
| `differences_from_baseline` | Each side minus its own reference |
| `differences_previous_level` | Current level minus previous, same side and trace |

At the first level, no previous comparison exists; its absence keeps a reason and does not become zero.
Differences become neither a jump score, threshold nor branch-change classification.
A comparison can guide a hypothesis; it does not demonstrate a physical or numerical cause.

The reader reuses components `O`, `E`, directional quotient `D` and conditional ratios [described in S29](ASYMETRIE-NATIVE-T1.md).
`O` is the half-difference of opposite changes; `E` is their half-sum.
`D` divides `O` by offset length; it is not a measured gradient.
No slope, covariance or best direction is fitted.
A covariance describes linked parameter variations; no new covariance is calculated.
Missing fields and impossible divisions keep their reason without an invented zero or substituted value.

For repeated positions, recorded values are compared exactly within their own problem.
A difference between occurrences stays a recorded finding, not a reason for rejection.
Historical thresholds, references, sources, errors and refusals stay unchanged.

## 4. Analyze fictional reports already retained

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new reader executes no historical module, numerical package or model.
It inspects no FITS or image path and calculates no new fit or gradient.

The [fictional S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md) and [S29 analysis](ASYMETRIE-NATIVE-T1.md) must already exist.
Retain their JSON files, protocols, receipts, relative paths and hashes; moving one report is insufficient.
Lineage links results to all their retained sources.
These products come from versions `0.17.0-alpha.31` and `0.17.0-alpha.33`.
They are read without executing an old fixed-version command.
If a workshop is missing, follow its guide in a separate copy of its version with its own environment.
Do not rerun the blocked S28 reader or convert an old ledger.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new reader and environment stay those of the current version.
Choose a fresh output without USB, D:, catalog, symbolic links or reparse points.
These links redirect to other locations.

Arrange monitoring of the actual process before starting with a helper; commands do not alone measure its resources.
Keep a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
At the first incident, retain its reason and partial products without edits or another attempt to obtain success.

1. Set the four retained fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$sortie = Join-Path $baseAtelier 'local/suivre-directions-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** Summary, protocol, receipt, S29 analysis and all cited JSON files stay accessible without modifying old results.
A SHA-256 hash is an identifier calculated from file bytes.

2. Trace recorded parameters with the new reader.

```powershell
& .\.venv\Scripts\python.exe examples/trace_recorded_directions.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `tracks.json` and bilingual `report.md` if analysis finishes.
Code `0` describes a complete verified output; code `2` indicates an incomplete analysis or refusal.
A refusal can precede directory creation; retain its message without seeking another selection.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'tracks.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-recorded-direction-traces-1`; counters distinguish traces, levels, pairs and zeros.
A complete output qualifies neither the instrument, photometry nor an object’s identity.

4. Read the bilingual report and its unknowns.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Parameters, signed differences, diagnostics and repetitions stay described without a new score, cause or decision.
The guide’s diagram stays conceptual; no new real medium is published.

## 5. Troubleshoot without choosing a result

| Symptom | Action and result to check |
|---|---|
| Two identifiers are collinear | Keep both traces; do not merge them |
| A field is missing | Retain its reason; do not replace it with zero |
| A hash differs | Retain the refusal; do not substitute other evidence |
| Two repeated occurrences differ | Retain values and finding without rejection or causal classification |
| A difference seems large | Keep all sides; do not set a threshold after reading |
| A coefficient seems bright | Keep the model parameter; do not announce a calibrated magnitude |

**Small check.** A nominal identifier is neither a unit direction nor a celestial trajectory.
A retained difference is not a score or demonstrated cause.
New real reports and details stay private; only their general status can be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This analysis creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

## 6. Outcome of 29 December 2026

**Fictional traces complete.** The clean copy passes `69` tests.
Test checks concerning path inspection are strengthened before freezing.
Sources `fe944f7ff401dd64a6133292c3120df7933ed700` are published before selected analyses and stay frozen throughout them.
Fictional analysis finishes with code `0`; two internal fictional reviews are complete without a reported blocker.
These reviews are not external scientific validation.

| Observed result on fictional JSON files | Count |
|---|---:|
| Retained nominal traces | `48` |
| Levels per trace | `4` |
| Compared pairs | `192` |
| Covered nonzero cells | `384` |
| Zeros kept separate | `16` |
| Distinct role/group/offset keys | `292` |
| Retained occurrences, including zeros | `400` |
| Repeated occurrences | `108` |
| Differences among compared repeated fictional fields | `0` |
| Linked hashes checked and unchanged | `145` |

These results describe fields actually compared on this fictional dataset, not general identity for all data.
Collinear identifiers stay distinct; no repeated occurrence becomes an independent observation.
Shapes, coefficients, constraints and diagnostics are read from reports without a new model or fit.
Signed differences stay descriptive without a jump score, classified branch change or demonstrated cause.
Coefficients do not become calibrated photometry; no new gradient or covariance is calculated.
Zeros stay raw and separate; no threshold, best offset or new admission is selected.
S27/S28/S29 historical sources, errors, results and refusals stay retained.

**Public real status: JSON traces complete.** No other real detail is published in this guide.
New real reports, values and media stay private; they are not opened to write this page.
This status qualifies no instrumental precision, celestial trajectory or object identity.
The journal’s three plausible associations stay unconfirmed; no new candidate or discovery is announced.
