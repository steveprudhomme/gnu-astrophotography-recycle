# Prepare a bounded trial on a retained Seestar copy

[French source](../ESSAI-SEESTAR-PETITS-PAS-T1.md).

**Purpose.** Explain an authorized trial on one local copy, with an entirely fictional public reproduction.
This guide accompanies `0.17.0-alpha.31`, package equivalent `0.17.0a31`.
The [S27 plan](../../ROADMAP.en.md#t1-s2d-27--bounded-trial-on-one-seestar-copy) fixes scope before code and selected trials.
**Status: fictional control and bounded real trial complete.** New real details stay private.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Understand what the new scope authorizes

A protocol describes planned calculations; a receipt describes authorization and the exact files concerned.
The S24 protocol keeps `execution_authorized=false`, even when the new receipt authorizes a separate path.
S25 and S26 real-data refusals stay unchanged; no old gate is bypassed.
The new executor is `run_real_small_displacement_trial.py`.
It reuses the [S26 function](ESSAYER-FONCTION-PETITS-PAS-T1.md) without changing its domain or numerical body.
A domain is the set of inputs a function accepts.

The real scope concerns only the retained local Seestar copy, its S24 protocol and four retained references.
It creates no new image, initial reference, injection, covariance or association.
A reference is a result retained before offsets; a covariance describes linked parameter variations.
Before real data, the control uses the single retained fictional image with its own receipt and budgets.
The fictional control must finish before the bounded real trial.

![Conceptual diagram: unchanged protocol, separate file-bound receipt, prior fictional control, gates before profiles and private real results](../images/essai-seestar-petits-pas-t1.svg)

**Read without the image.** The historical protocol keeps false authorization.
A separate receipt binds its hash, the exact copy path and that copy’s hash.
The fictional control precedes the bounded real trial; each keeps its separate budget.
Zero gates precede profiles and the first incident stops following phases.
New real reports and media stay private; the drawing represents no real result or screen.

## 2. Keep the same calculations and limits

A pixel is an image cell; an offset moves the fixed center of the light model.
A fit seeks other model parameters with this fixed center.
A decode reads values from an image file; pixels are neither interpolated nor flipped.
Each cell starts from original parameters, never from a neighbor or reoptimized zero.
Centers, backgrounds, weights, masks, guides, tolerances and methods stay retained.

| Fixed item | Contract of each path |
|---|---|
| Levels | `1 / 2 / 3 / 4` |
| Corresponding steps, in pixels | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Roles within each level | `reference`, then `witness` |
| Groups within each role | `00`, then `01` |
| Each level and role | `2` zeros, then `48` cells if gates pass |
| Maximum fits | `400`, including `16` zeros and `384` other cells |
| Maximum native decodes | `16` |
| Historical bilateral reference | `1e-6`, including equality and decrease |

A zero gate checks a calculation without displacement against its own historical reference.
Cost summarizes weighted differences between data and model; retained weights give those differences their importance.
An excessive cost increase or decrease blocks the path; no threshold is changed after results.
Roles distinguish reference and witness; groups distinguish their two references.
Offsets use outer `dx` and inner `dy`, both increasing.
`dx` is horizontal; `dy` is vertical.
Repetitions stay identified; they do not become independent observations.
No best cell, new admission or instrumental precision is inferred from an exit code.

## 3. Find the fictional workshop and prepare its receipt

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` and Pillow `13.0.0`.
Tests use pytest `7.4.4`; check provenance of these tools for this path.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
Provenance links files to their verified sources, versions and hashes.

The [fictional S22 workshop](COMPARER-TEMOIN-ACCEPTE-T1.md) and [S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) must already exist.
Retain their complete lineage: cited reports, relative paths and hashes.
Moving only the protocol does not retain this evidence chain.
Do not rerun old fixed-version commands or create a new image to obtain success.
Receipt, source and JSON checks precede FITS hashing, its header and pixels.
A header is the part of a file that describes its image.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new executor and environment stay those of the current version.
Public commands below concern fictional data only; they select no private photo.

1. Set fictional paths and the protocol hash.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$atelierS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1'
$autorisation = Join-Path $atelierS27 'authorization.json'
$runs = Join-Path $atelierS27 'runs'
$synthese = Join-Path $atelierS27 'summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol and all its reports stay accessible; the output directory must be fresh.
A SHA-256 hash is an identifier calculated from file bytes.

2. Write the fictional receipt from retained metadata.

```powershell
$metadata = Get-Content $protocoleS24 -Raw | ConvertFrom-Json
if ($metadata.input_kind -ne 'synthetic') { throw 'Fictional protocol required' }
if ($metadata.execution_authorized -ne $false) { throw 'S24 authorization must stay false' }
New-Item -ItemType Directory -Path $atelierS27 -ErrorAction Stop | Out-Null
$recu = [ordered]@{
    schema = 'gar-real-small-displacement-authorization-1'
    input_kind = 'synthetic'
    protocol_sha256 = $empreinteProtocole
    frame = [ordered]@{
        local_copy = $metadata.source_manifest.frame.local_copy
        sha256 = $metadata.source_manifest.frame.sha256
    }
    scope = 'S27_fixed_400_cell_trial'
    execution_authorized = $true
    maximum_new_fits = 400
    maximum_native_decodes = 16
    protocol_execution_authorized = $false
}
[IO.File]::WriteAllText($autorisation, ($recu | ConvertTo-Json -Depth 5) + "`n", [Text.UTF8Encoding]::new($false))
$empreinteAutorisation = (Get-FileHash $autorisation -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The receipt contains only contract keys; `frame` repeats the exact retained relative path and hash.
The code only reads JSON and writes a new receipt; it does not calculate a FITS hash.
`input_kind=synthetic` describes fictional data; the separate real type stays reserved for the exact local scope.
A receipt grants no general authorization over archives or other images.
The S24 protocol stays unchanged with false authorization.

## 4. Run the fictional control under monitoring

Commands wait for each completion and stop the loop at the first failure code.
They do not alone measure resources; arrange monitoring of actual processes before starting with a helper.
Each phase keeps a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
Use fresh outputs without USB, D:, symbolic links or reparse points.
These links redirect to other locations; no additional copy or astronomical query is needed.

3. Run authorized zeros then profiles of the fictional control.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**Check.** Both gates of each `zero` must pass before `profile`.
Each role finishes before the next; each level finishes before the next.
Directories retain `zero.json`, `zero-seal.json`, then `profile.json` and `profile-seal.json`.
A seal links product bytes to exact sources, inputs and authorization.
At the first incident, retain partial counters and outputs; do not repeat or modify the recipe.
Fictional success does not automatically qualify real references.

4. Summarize states, including after a stop.

```powershell
& .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --runs $runs --output $synthese
$LASTEXITCODE
```

**Check.** The summary retains all four hundred states and reasons without an image, new model or numerical import.
`summary.json` and `report.md` retain this outcome; their `gar-real-small-displacement-*` schemas distinguish the new executor.
Code `0` indicates a complete verified output; code `2` indicates an incident or incomplete path.
After a failure, only this documentary summary can follow; no following profile is launched.
An unknown value is never replaced with zero; partial counters do not become known totals.

5. Read the bilingual report.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**Check.** The report describes the fictional path and limits; it reproduces no private report.
A late source, input or authorization change invalidates the output.

## 5. Troubleshoot and preserve scope

| Symptom | Action and result to check |
|---|---|
| The receipt is missing or its hash differs | Retain the refusal before any image read |
| The copy path, kind or SHA does not match | Retain the refusal; do not substitute another image |
| A zero gate fails | Stop dependent phases and retain the reason |
| A resource is insufficient | Stop; retain events and partial counters |
| A value stays unknown | Retain its reason without inventing a zero cost |
| A result seems favorable | Retain all cells; do not readmit a historical measurement |

**Small check.** A separate scope changes neither the S24 protocol nor S25/S26 refusals.
The real trial uses only the explicitly selected copy; its receipts, reports and media stay private.
Only its general status can be published without a new real value, position, observation date or figure.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This stage does not seek new candidates or start an archive search.
The experimental command stays outside `gar`; the DITA manual keeps its scope.

## 6. Fictional control outcome

**Fictional path complete.** The clean copy passes `87` tests.
The sixteen control phases and their summary finish with code `0`.
Two internal receipt reviews are complete without a reported blocker; this is not external scientific validation.

| Observed result on the fictional control | Count |
|---|---:|
| Computed cells: `computed` | `400` |
| Passed zero gates | `16` |
| Native decodes of the fictional image | `16` |
| Complete diagnostics | `400` |
| Residual calls | `10888` |
| Retained Jacobians | `1439` |

A residual is a difference between data and model; a Jacobian describes local changes of those differences.
The diagnostic retains calculation checks; it does not confirm an object’s identity.
S26 and S27 products are compared on the same retained fictional data.
The `400` results, `400` diagnostics and `400` sets of adapter records are exactly identical, with `0` differences.
This comparison checks this fixed control; it does not prove general identity for all images.
The new receipt changes explicit authorization without changing retained calculation results here.

The four fictional initial references were already accepted, even with role `reference`.
They do not reproduce refused real references.
The [S26 outcome limits](ESSAYER-FONCTION-PETITS-PAS-T1.md) still apply: no instrumental precision or stationarity is qualified.
Stationarity means a zero local cost slope here; a numerical stop does not prove it.
No new covariance, best cell or new admission is inferred from this control.

**Public real status: bounded trial complete.** Historical refusals, decisions and thresholds stay preserved.
No instrumental qualification or new candidate is inferred from this status.
New real receipts, reports, numbers and media stay private; they are not opened to write this guide.
Historical refusals, thresholds and results stay unchanged; no new candidate or discovery is announced.
