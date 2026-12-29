# Read native indicators without changing costs

[French source](../ASYMETRIE-NATIVE-T1.md).

**Purpose.** Accept intended native numerical representations, then examine retained costs without converting old ledgers.
This guide accompanies `0.17.0-alpha.33`, package equivalent `0.17.0a33`.
The [S29 plan](../../ROADMAP.en.md#t1-s2d-29--native-numerical-indicator-compatibility) fixes this separate contract before code.
**Status: fictional and real JSON analyses complete.** New real details stay private; no instrumental qualification is inferred.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Understand the representation change

The [S28 outcome](ASYMETRIE-COUTS-T1.md) stays blocked and retained with its reader, tests, error and stop.
Its validator required integers where native fictional ledgers also contained floats.
An integer such as `0` and a float such as `0.0` have the same value with different numerical types.
The new reader `inspect_cost_asymmetry_v2.py` accepts both intended representations without rewriting those ledgers.
It does not rerun the old blocked reader or change any historical guard.

A bound indicator is a retained value describing the state of limits in the earlier calculation.
The new contract concerns only its numerical representation, not physical bounds or results.
It keeps historical indicator-list lengths.
It authorizes no nearby value, conversion, rounding or correction of an old record.

![Conceptual diagram: exact integers and floats accepted, other types refused, ledgers preserved and formulas unchanged](../images/asymetrie-native-t1.svg)

**Read without the image.** Finite integers and floats exactly equal to the intended values are accepted.
Integer and floating zero have the same value without requiring conversion.
Booleans, strings, nonfinite or merely nearby values are refused.
No indicator or ledger is converted, rounded or rewritten; formulas and separate zeros stay retained.
The drawing represents the contract, not calculated results or an application screenshot.

## 2. Read the exact numerical domain

A domain is the set of inputs a function accepts.
A finite value is neither infinity nor an undefined value.
A boolean represents true or false; it stays distinct from a numerical indicator.

| Indicator representation | New contract decision |
|---|---|
| Integers `-1`, `0`, `1` | Accepted exactly |
| Floats `-1.0`, `0.0`, `1.0` | Accepted exactly without conversion |
| Booleans `true` or `false` | Refused within indicator lists |
| Strings such as `"0"` | Refused |
| Nonfinite values such as `NaN` or infinity | Refused |
| A value merely near an accepted value | Refused without rounding |

This table does not change legitimate booleans in the authorization receipt; it concerns bound indicators only.
Equal value does not suffice to accept a string or boolean.
The three authorized values stay identical; no tolerance widens their domain.
The correction belongs to the new reader, not historical files.

## 3. Keep the same pairs and formulas

Cost summarizes weighted differences between model and data; retained weights give those differences their importance.
An offset moves the fixed model center; its other parameters are already fitted in S27.
`h=(dx,dy)` is an offset; `-h` is its exact opposite.
`dx` is horizontal; `dy` is vertical; a pixel is an image cell.
Both sides share the same level, role, group and their own reference `Qref`.
A role distinguishes reference and witness; a group distinguishes their retained references.
Raw changes stay `ΔQ(+h)=Q(+h)-Qref` and `ΔQ(-h)=Q(-h)-Qref`.
Absolute costs from different references are never subtracted.

| Component | Retained formula | Simple meaning |
|---|---|---|
| Odd | `O=(ΔQ(+h)-ΔQ(-h))/2` | Half-difference, flips sign when sides switch |
| Even | `E=(ΔQ(+h)+ΔQ(-h))/2` | Half-sum, unchanged when sides switch |
| Directional quotient | `D=O/r`, with `r=sqrt(dx²+dy²)` | Odd component divided by offset length |

`sqrt` means square root; “odd” and “even” describe a sign change, not a count of objects.
The directional quotient is not a measured gradient; no slope is fitted.
A gradient describes local changes along directions; this finite quotient does not provide that qualification.
Ratios `abs(O)/abs(E)` and `E/GN` stay conditional; `abs` gives a size without its sign.
`GN` denotes the retained Gauss–Newton prediction, a mathematical approximation rather than a new independent measurement.
An impossible division or missing prerequisite stays unknown with its reason, never replaced with zero.

The expected `192` pairs cover `384` nonzero cells; `16` zeros stay separate.
These items come from `400` S27 cells; no new fit is requested.
Zeros are neither subtracted nor used to recenter changes.
Repetitions keep their lineage and do not become independent observations.
Lineage links results to their retained sources, paths and hashes.
Relative numerical consistency `1e-10` does not become scientific admission or instrumental precision.
AST identity of formulas and pair association is checked separately.
An AST is a structure representing program instructions.
No threshold, best offset, covariance, locality domain or physical cause is selected or demonstrated.

## 4. Analyze the same fictional JSON files with the new reader

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new reader loads no historical module, numerical package or model.
It opens no FITS or pixel and calculates no new gradient, fit or covariance.
A covariance describes linked parameter variations; no new covariance is produced.

The [fictional S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md) must already exist with all its cited JSON files.
These products come from `0.17.0-alpha.31`; they are read without running an old fixed-version command.
If the workshop is missing, produce it in a separate copy of that version using its guide and own environment.
Retain summary, protocol, receipt, relative paths and hashes; moving only the summary is insufficient.
Do not convert ledgers to satisfy the old S28 reader.
The image path can stay as metadata; this reader neither inspects nor opens it.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new reader and environment stay those of the current version.
Choose a fresh output separate from S28 without USB, D:, catalog, symbolic links or reparse points.
These links redirect to other locations.

Arrange monitoring of the actual process before starting with a helper; commands do not alone measure its resources.
Keep a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
At the first incident, retain its reason and partial products without edits or another attempt to obtain success.

1. Set the three retained fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-native-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The same S27 JSON files and complete lineage stay accessible; no old result is modified.
A SHA-256 hash is an identifier calculated from file bytes.

2. Analyze opposite costs with the separate reader.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry_v2.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `analysis.json` and bilingual `report.md` if analysis finishes.
Code `0` indicates a complete verified analysis; code `2` indicates an incomplete analysis or refusal.
A refusal can precede directory creation; retain its message without launching the old reader.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-cost-asymmetry-v2-analysis-1`; counters distinguish cells, pairs and zeros.
Reader success does not qualify the instrument, a global minimum or an object’s identity.

4. Read the bilingual report and its unknowns.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Formulas, conditional quotients, separate zeros and unknown reasons stay retained without rewriting inputs.
This guide’s diagram stays conceptual; no new real medium is published.

## 5. Troubleshoot without widening the contract

| Symptom | Action and result to check |
|---|---|
| An indicator is merely near an accepted value | Retain the refusal; do not round |
| A string or boolean appears in a mask | Retain the refusal; do not convert |
| A list’s size differs | Retain the error; do not reconstruct the mask |
| A pair is missing or a hash differs | Retain the refusal; do not substitute other evidence |
| A quotient stays unknown | Retain its reason; do not invent zero |
| An odd component seems important | Keep both sides; do not infer a cause or better direction |

**Small check.** Accepting `0` and `0.0` does not require transforming one into the other.
The S28 reader and failure stay retained; only the new reader applies this separate contract.
New real reports and details stay private; only their general status can be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This analysis creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

## 6. Outcome of 29 December 2026

**Fictional analysis complete.** The clean copy passes `52` tests.
Coverage first included `51` cases; a mixed-category check brings the total to `52` before freezing.
Native representations are accepted without conversion, rounding or ledger rewriting.
Two internal fictional reviews are complete without a reported blocker; this is not external scientific validation.
Sources `ac7b97e6cec098557c0dd3684264ef439e39029e` are published before selected analyses and stay frozen throughout them.

| Observed result on fictional JSON files | Count or state |
|---|---:|
| Analysis exit code | `0` |
| Opposite pairs analyzed | `192` |
| Zeros kept separate | `16` |
| New fits | `0` |
| New pixel decodes | `0` |
| Linked hashes checked and unchanged | `143` |

AST identity confirms the same formulas and pair association as S28.
Changes stay raw with their own reference; zeros are neither subtracted nor recentered.
Quotients stay conditional and unknown reasons are retained.
This success concerns native-contract reading and intended arithmetic without a new model or measured gradient.
It demonstrates neither a physical cause, global minimum, correct covariance nor instrumental precision.
The old S28 reader, error and stop stay retained without another historical attempt.

**Public real status: JSON analysis complete.** No other real detail is published in this guide.
New real reports, values and media stay private; they are not opened to write this page.
Historical decisions, references and thresholds stay unchanged; this status readmits or qualifies no measurement.
The journal’s three plausible associations stay unconfirmed; no new candidate or discovery is announced.
