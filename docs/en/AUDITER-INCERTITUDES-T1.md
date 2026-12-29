# Audit evidence for uncertainty conditions

[French source](../AUDITER-INCERTITUDES-T1.md).

**Purpose.** Link declared conditions to retained JSON evidence without recalculating uncertainty or certifying covariance.
This guide accompanies `0.17.0-alpha.35`, package equivalent `0.17.0a35`.
The [S31 plan](../../ROADMAP.en.md#t1-s2d-31--audit-evidence-for-uncertainty-conditions) fixes the contract before code.
**Status: fictional and real JSON audits complete.** New real details stay private; no covariance is certified.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Distinguish a declaration from evidence

Uncertainty describes a margin of doubt associated with a measurement; this audit produces no new uncertainty.
A covariance is a table of linked parameter variations; its presence is insufficient to establish validity.
A model represents light through calculation; its parameters and diagnostics are already retained in reports.
S31 reads those JSON files without opening an image or rerunning the model.

A historical declaration such as `met`, `not_met`, `unknown` or `success=true` describes what an old report recorded.
It stays separate from evidence actually available today.
Each cited value must retain its JSON file, SHA-256 hash and field pointer.
A hash identifies file bytes; the pointer shows where to find the value in that document.
The reason explains the finding; scope states what it actually supports.
A raw value cites a JSON field; a derived value also cites its formula and input sources.
A calculated distance or numerical comparison is therefore not presented as an old raw field.

![Conceptual diagram: source and pointer, evidence states, explicitly converted bounds, retained diagnostics and uncertified covariance](../images/auditer-incertitudes-t1.svg)

**Read without the image.** A value stays linked to its file, hash and field.
States retain reason and scope, with historical declarations kept separate.
Bound distances are described in their coordinates; stopping diagnostics are read without a new gradient.
Old matrices stay retained without inversion or re-estimation.
The drawing represents an evidence contract, not certification or an application screenshot.

## 2. Read states without certifying covariance

| Evidence state | Guided reading |
|---|---|
| `documented` | A value or finding can be linked to its source with its scope |
| `not_established` | Available evidence does not establish the condition |
| `unknown` | Necessary information, criterion or justification is missing |

Read each state with its value, reason and sources; its name alone is insufficient.
A value can be documented without scientific validity being established.
An unfavorable finding can also be documented; this does not turn its condition into success.
Historical flag `met` does not become new evidence of stationarity or precision.
Stationarity means a zero local cost slope here; no gradient is recalculated to check it.
A gradient describes local changes along directions.
Field `covariance_validated` stays false; no state in this audit certifies covariance.
These states declare a covariance neither mathematically valid nor mathematically invalid.

Missing fields retain their reason; they are not replaced with zero or a favorable assumption.
If a conditioning criterion or its justification is missing, do not invent a threshold to conclude.
Conditioning describes a calculation’s sensitivity to small changes.
A matrix is a table of numbers; copying an old table does not check it again.
Rank and parameter count stay those of the report; their equality is not a new rank estimate.
Rank describes how many independent directions a matrix calculation distinguishes.
Old matrices, scales and declarations are retained without decomposition, inversion or new covariance.

## 3. Read bound distances in the correct coordinates

A bound is a limit imposed on calculation; no new bound is chosen here.
Bounds and tolerances come from `adapter_records[0].original_options`.
Original and final parameters stay retained with their native masks.
Original `5`-parameter masks stay raw; they are not remapped to the `3` fixed-center nuisance parameters.
An active mask shows what the calculation declared about a limit; it does not replace a distance.
An indicator reporting no active bound does not demonstrate that the parameter is far from bounds.

For coordinate `t`, lower bound `L` and upper bound `U`, signed distances are `t-L` and `U-t`.
The sign locates the value relative to the limit; no proximity threshold is added.
A numerical distance and the validity of a regular-interior interpretation stay separate questions.
That interpretation needs its own justification; the audit does not certify it.

| Retained coordinate | Explicit conversion | Reading limit |
|---|---|---|
| Width in logarithmic coordinates | `sigma=exp(log_sigma)` | Logarithmic bounds are also converted with `exp` |
| Shape parameter `rho` | Own coordinate retained | No exponential conversion of `rho` |

A width describes the light-profile shape; `rho` describes a link between its axes.
Here, `log` means natural logarithm; `exp` is its inverse operation.
Converting width bounds makes the change from optimization coordinates to model width explicit.
Native coordinates stay present; converted distances do not replace old values.
Original and final widths come from recorded shapes; only their bounds use the exponential conversion here.
For logarithmic bounds `L` and `U`, converted distances are `sigma-exp(L)` and `exp(U)-sigma`.
Widths stay in model pixels; `rho` stays dimensionless.
These widths do not become an astronomical size or calibrated precision.
Distances are given for original and final parameters without a new admission test.

## 4. Read stopping without recalculating a gradient

Optimality is a retained local indicator of the earlier calculation; `gtol` is its recorded stopping tolerance.
The audit compares these stored values without producing a new gradient.
This fixed-center refit comparison concerns nuisance parameters, which describe shape and background here.
It proves neither the center gradient nor stationarity of the original fit.
Do not attribute a tolerance or optimality from a later refit to initial references.
A `ftol` stop concerns cost change, not independent evidence of a zero slope.
Cost summarizes weighted differences between data and model; retained weights give those differences their importance.
`success=true` keeps its historical scope; it does not qualify instrumental uncertainty.
If the tolerance or indicator is missing, retain that absence and its reason.

Expected coverage retains `400` cells, including `384` signed cells and `16` separate zeros.
It stays linked to `4` references and `48` traces of `4` levels without choosing a favorable case.
Zeros stay raw; no cost is corrected, subtracted or recentered.
Their order follows S30; compare with S27 using identifiers and values, not just list positions.
A complete software table demonstrates neither cause, global minimum, instrumental precision nor new admission.

## 5. Audit fictional reports already retained

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new reader executes no historical module, numerical package or model.
It inspects no FITS or image path; no pixel, fit, gradient or matrix is recalculated.

The fictional [S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md), [S29 analysis](ASYMETRIE-NATIVE-T1.md) and [S30 traces](SUIVRE-DIRECTIONS-T1.md) must already exist.
Retain their JSON files, protocols, receipts, relative paths and hashes; moving one report is insufficient.
Lineage links each result to all its retained sources.
These products come from versions `0.17.0-alpha.31`, `0.17.0-alpha.33` and `0.17.0-alpha.34`.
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

1. Set the five retained fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$suivisS30 = Join-Path $baseAtelier 'local/suivre-directions-t1/tracks.json'
$sortie = Join-Path $baseAtelier 'local/auditer-incertitudes-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteSuivis = (Get-FileHash $suivisS30 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** Summary, protocol, receipt, asymmetry, traces and all cited JSON files stay accessible without modifying old results.

2. Audit retained evidence with the new reader.

```powershell
& .\.venv\Scripts\python.exe examples/audit_uncertainty_evidence.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --tracks $suivisS30 --expected-tracks-sha $empreinteSuivis --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `audit.json` and bilingual `report.md` if analysis finishes.
Code `0` describes a complete verified output; code `2` indicates an incomplete analysis or refusal.
A refusal can precede directory creation; retain its message without seeking another selection.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'audit.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-uncertainty-evidence-audit-1`; no covariance is validated by that schema.
All four references, cells and traces stay present without selecting a favorable extreme.

4. Read the bilingual report and reasons for states.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Each finding retains its sources and scope; historical declarations and evidence stay distinct.
The guide’s diagram stays conceptual; no new real medium is published.

## 6. Troubleshoot without inventing evidence

| Symptom | Action and result to check |
|---|---|
| A source or its hash differs | Retain the refusal; do not substitute other evidence |
| A criterion is missing | Retain the unknown or unestablished condition with its reason |
| A historical flag says `met` | Read evidence and its scope separately |
| No bound is declared active | Also read distances; do not conclude a sufficient margin |
| Stopping says `success` or `ftol` | Retain the finding; do not announce a zero slope |
| An old matrix exists | Keep its provenance; do not declare it certified |

**Small check.** A documented value is not automatically an established scientific condition.
An inactive bound and distance to a bound are not the same information.
New real reports and details stay private; only their general status can be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This audit creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

## 7. Fictional outcome of 29 December 2026

**Fictional audit complete.** The clean copy passes `90` tests.
The preliminary pass had `88` successes and one test-dataset error.
That dataset is corrected and a tiny-value check is added before freezing.
Sources `89e0eb358f632c9d188a165bed804f18c41b9ac4` are published before selected audits and stay frozen throughout them.
Fictional audit finishes with code `0`; two internal fictional reviews are complete without a reported blocker.
These reviews are not external scientific validation.

| Observed result on fictional JSON files | Count |
|---|---:|
| Audited references | `4` |
| Audited cells, including zeros | `400` |
| Index entries of retained traces | `48` |
| Zeros kept separate | `16` |
| Linked hashes checked and unchanged | `147` |

Raw values link to cited fields; derived values retain formulas, sources and scopes.
Zeros are retained with their identifiers and values; their order follows S30.
Historical declarations stay separate from evidence; field `covariance_validated` stays false.
A complete audit establishes neither stationarity, correct covariance nor instrumental precision.
Historical matrices, scales and ranks stay retained without new decomposition, inversion or estimation.
No new model, fit, gradient or proximity threshold is produced.
Historical results, sources, errors, references and decisions stay unchanged.

**Public real status: JSON audit complete.** No other real detail is published in this guide.
New real reports, values and media stay private; they are not opened to write this page.
The journal’s three plausible associations stay unconfirmed; no new candidate or discovery is announced.
