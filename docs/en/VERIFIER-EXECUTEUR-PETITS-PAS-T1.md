# Verify the executor on a retained fictional image

[French source](../VERIFIER-EXECUTEUR-PETITS-PAS-T1.md).

**Purpose.** Verify the calculation path on the retained fictional image without using private photos.
This guide accompanies `0.17.0-alpha.29`, package equivalent `0.17.0a29`.
The [S25 plan](../../ROADMAP.en.md#t1-s2d-25--prepare-the-executor-using-a-fictional-image) fixes scope before code and selected trials.
**Status: executor blocked on the fictional image, not ready for photos.** The four-hundred-fit path is not validated.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Understand what will be checked

An executor is the program that applies a protocol’s records.
The [S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) describes proposed offsets without executing them.
An offset moves the fixed center of a model, a calculated representation of light.
A fit seeks the other model parameters with this fixed center.
A pixel is an image cell; a decode reads values retained in an image file.

The protocol keeps `execution_authorized=false`, which means execution is unauthorized under its preparation scope.
S25 adds a separate receipt: `fictional_execution_authorized=true` and `real_execution_authorized=false`.
This receipt describes authorization for the fictional path only; it does not transform the S24 protocol.
Every real protocol is refused before image hashing, headers, pixel reads or numerical imports.
A header is the part of a file that describes its image.
A numerical import loads a calculation tool; this barrier precedes even that loading.

![Conceptual diagram: retained protocol, separate fictional authorization, two zero gates before each profile, stop at the first failure](../images/executeur-petits-pas-t1.svg)

**Read without the image.** The retained fictional image and unchanged protocol first pass provenance checks.
A separate receipt limits authorization to fictional data.
For each level and role, two zero checks must pass before the other forty-eight fits.
The order stays fixed; the first failure stops the path and retains unknowns.
The drawing describes a path and its budgets, not an application screenshot or measured results.

## 2. Keep the same problems and rules

A role distinguishes `reference` from `witness`, the control already accepted in the previous study.
A group distinguishes references `00` and `01` within each role.
A zero gate checks a calculation without displacement against its historical reference.
Checks stay bilateral: an excessive cost increase or decrease blocks the path.
Cost summarizes weighted differences between data and model; retained weights give those differences their importance.
The comparison keeps the historical `1e-6` reference, including equality.

Each cell starts from its reference’s original parameters, never from a neighboring cell or reoptimized zero.
Parameters fitted with a fixed center are called nuisance parameters; they describe the shape and background, among other properties.
Backgrounds, weights, masks, centers, bounds, tolerances and historical decisions stay unchanged.
A covariance describes linked parameter variations; no new covariance is calculated or inverted.

| Item fixed before new costs | Fictional contract |
|---|---|
| Levels, in this order | `1 / 2 / 3 / 4` |
| Roles within each level | `reference`, then `witness` |
| Groups within each role | `00`, then `01` |
| Step within each level, in pixels | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Each level and role | `2` zeros, then `48` cells if gates pass |
| Maximum fits | `400`, including `16` zeros and `384` other cells |
| Maximum native decodes | `16`, one per phase |
| Retained distinct keys and repetitions | `292 / 108` |

A key is the label `(role,group,dx,dy)`; `dx` and `dy` give horizontal and vertical offsets.
Repeated keys stay repetitions; they do not become independent observations.
The order uses outer `dx` and inner `dy`, both increasing.
The native reader preserves pixels without interpolation, demosaicing or flipping.
Interpolation calculates values between cells; demosaicing reconstructs colors from the sensor pattern.
No best cell or new admission limit is selected after the results.

## 3. Find the fictional inputs and environment

The [installation guide](../../INSTALL.en.md) describes the project environment.
The observed recipe uses the versions below; minimum Python `3.12` does not replace this precise recipe.

| Tool | Observed version |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, for tests | `7.4.4` |

These tools read images, calculate models or check the program.
Another version is not assumed compatible; retain a refusal of different provenance.
Provenance links a file to its verified sources, versions and hashes.

The [fictional S22 workshop](COMPARER-TEMOIN-ACCEPTE-T1.md) and S24 protocol must already exist with their complete lineage.
Lineage is the chain of cited reports, with their relative paths and hashes.
Do not recreate the image, move only the protocol or rerun an old command with a fixed version.
Old metadata are read again; old application version gates are not run or bypassed.
The check explains a version literal `26 → 29` only in memory to verify the functional source.
Compared bytes are neither written nor executed; paths of the modules actually loaded are checked.
Normalization in memory is a temporary comparison, not authorization to modify an old driver.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base, with inputs, references and outputs under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new driver and its environment stay those of the current version.
Do not use USB, D:, a catalog or an analysis network.

The following commands wait for each process and stop the loop at the first failure code.
With this version, they reproduce a blocked diagnosis at the first profile, not a successful complete path.
They do not alone measure memory, disk space or elapsed time.
Arrange monitoring of each actual process before starting this path with a helper.
Each phase keeps a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:.
GiB is a unit for file sizes or memory.
At the first incident, retain outputs and do not launch another phase.

## 4. Run the phases in their fixed order

If an output already exists, choose another fresh directory; do not overwrite or delete the earlier trial.
Directories stay free of symbolic links or reparse points, which redirect to other locations.

1. Set fictional paths and the retained protocol hash.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol, cited reports and single fictional image stay accessible under the retained base.
A SHA-256 hash is an identifier calculated from a file’s bytes.

2. Read the historical authorization without changing the protocol.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**Check.** `execution_authorized` stays false; fictional S25 authorization will be described in new receipts.
Reading a complete protocol does not prove that its proposals were calculated.

3. Run zeros then profiles under resource monitoring.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**Check.** Each `zero` command finishes before its `profile` command; both gates must pass.
Both roles finish before the next level; no additional initial reference fit is requested.
Each `zero` directory retains `zero.json`, `zero-seal.json` and `progress.jsonl`.
Each `profile` directory retains `profile.json`, `profile-seal.json` and `progress.jsonl`.
A seal links a product’s bytes to its inputs; `progress.jsonl` retains events line by line.
If a phase fails, retain `failure.json` and partial counters; no valid seal replaces that incident.
Do not repeat a fit to obtain success or change sources after the selected path starts.

4. Summarize retained states, including after a stop.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**Check.** `summary.json` and `report.md` describe available states without an image, new model or numerical package.
Code `0` indicates a complete, verified output; code `2` indicates a boundary or incomplete output.
This code does not qualify scientific precision.
The summary retains all four hundred planned states, even if the path stops.
After a failure, run only this documentary summary without continuing calculations.

5. Read the bilingual report.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**Check.** States `computed`, `blocked`, `interrupted` and `unprocessed` distinguish calculation, blocking, interruption and absence of processing.
Each uncomputed state retains its reason; an unknown value is never replaced with zero.
An output becomes invalid if an input or source changes after the path.

## 5. Solve a problem without changing the experiment

| Symptom | Action and result to check |
|---|---|
| The protocol describes real data | Retain the refusal; do not read any real image |
| A report is missing or its hash differs | Retain the provenance refusal without substituting another report |
| A zero gate fails | Stop; following cells stay blocked with their reason |
| A resource limit is crossed | Stop; retain events, counters and partial output |
| A value is unknown | Read its reason; do not turn it into a zero result |
| The result seems promising | Keep all cells; do not choose a better reference |
| A library differs | Retain the provenance refusal; do not remove the check |
| The historical grid refuses a small step | Retain the stop; do not change the grid or rerun the profile |

**Small check.** The protocol stays non-authorizing; the S25 receipt authorizes only the retained fictional image.
A passed gate checks a local prerequisite; it proves neither a global minimum, correct covariance nor instrumental precision.

## 6. Place this work within the moving-object search

S21 and S22 already used local copies of real photos; their new details stay private.
S23 and S24 described reports and prepared a protocol without producing new candidates.
S25 checks a fictional executor; this stage does not start an archive search.
The [public journal](../../JOURNAL-CANDIDATS.en.md) retains three plausible associations with known satellites without a confirmed identity or new discovery.
The [README](../../README.en.md) presents paths already available and their limits.
Finding a new asteroid, comet or satellite is not guaranteed.
A private-photo trial will still need its own authorization, contract and separate checks.
The command stays experimental outside `gar`; this path does not change its DITA manual.

## 7. Verified negative outcome of 23 December 2026

**Executor blocked.** The first fictional profile encounters an integration limit; this executor is not ready for photos.
The selected path stays stopped; no following level or role is launched.
No fit is repeated.
This software blockage does not demonstrate a physical failure of the Seestar S50.

**Test scope.** The suite of `44` tests passes; the clean copy passes the same `44` tests.
These tests use input-output doubles without native fitting of the selected image.
A double replaces a real function with controlled behavior to check part of a program.
These doubles did not reproduce the historical grid guard; their success therefore does not validate this native integration.

**Observed cause.** Both zero gates at the first level, role `reference`, pass with code `0`.
The corresponding profile stops with code `2`: `Cellule non prévue. / Unregistered profile cell.`
The retained S16 function accepts only grid `[-0.5,-0.25,0,0.25,0.5]`.
It refuses offset `[-0.25,-0.125]` before the optimizer, the calculation that seeks model parameters.
The prepared small displacements therefore do not meet that old function’s contract.
No guard is bypassed and no source is changed after this finding.

Sources `b0a404fba7d63e1f233f1715d09f526889e27b87` were published before selection and remain frozen throughout it.
The S24 protocol keeps `execution_authorized=false`; the S25 receipt keeps `real_execution_authorized=false`.
The summary finishes with code `2`, retaining a valid ledger of all planned states.
`complete=true` describes this ledger; `execution_complete=false` indicates that planned calculations are unfinished.

| Observed fictional ledger | Count or state |
|---|---:|
| Planned and recorded states | `400` |
| Calculated: `computed` | `3` |
| Interrupted: `interrupted` | `1` |
| Unprocessed: `unprocessed` | `46` |
| Blocked: `blocked` | `350` |
| Recorded attempts, including one refused before the optimizer | `4` |
| Fits returned with a calculated result | `3` |
| Native decodes | `2` |
| Known residual calls / total | `62 / unknown` |
| New candidates | `0` |

A residual is a difference between data and model; the call total stays unknown for the interrupted attempt.
Not all recorded attempts are executed optimizations.
Unknowns are not zero costs; budgets are not completed calculations.
The outcome preserves historical thresholds, engines, references and refusals without new admission or precision qualification.
The journal’s three plausible associations stay unchanged, with known satellites and no confirmed identity.
No real photo is read; no additional detection or archive search is performed.

**Next work to plan.** A new function contract must accept the prepared displacements without changing the historical grid.
This work will need a plan published before code, then tests that actually exercise the encountered guard.
Neither that new function nor a private-photo trial is implemented or authorized by this outcome.
