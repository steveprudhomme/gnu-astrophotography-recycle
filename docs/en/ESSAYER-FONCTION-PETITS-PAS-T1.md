# Try a distinct function for smaller displacements

[French source](../ESSAYER-FONCTION-PETITS-PAS-T1.md).

**Purpose.** Check a new offset contract on the retained fictional image without modifying historical functions.
This guide accompanies `0.17.0-alpha.30`, package equivalent `0.17.0a30`.
The [S26 plan](../../ROADMAP.en.md#t1-s2d-26--add-a-distinct-function-for-smaller-displacements) fixes the domain and limits before code.
**Status: fictional path complete and reviewed; private-photo trials unauthorized.** No instrumental qualification is inferred.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Understand the blockage and new contract

An offset gives a displacement of the fixed center of a model, a calculated representation of light.
`dx` gives the horizontal offset; `dy` gives the vertical offset.
A pixel is an image cell; a fit seeks the other model parameters with this fixed center.
A function’s domain is the set of values it accepts.

The [S25 outcome](VERIFIER-EXECUTEUR-PETITS-PAS-T1.md) stays blocked and retained, with its sources, errors and results.
Its historical function refuses small offsets outside its old grid before seeking parameters.
S26 creates a separate function: `small_displacement_profile.fit_profile_cell`.
Its domain accepts exactly the twenty-five pairs at each S24 level, without arbitrary values.
The new executor `run_small_displacement_trial_v2.py` calls this function; it does not rerun the blocked S25 path.
S16 grid `GRID`, guard and results stay unchanged.
A guard is a check that refuses an input outside its intended contract.

![Conceptual diagram: retained old blockage, exact new domain, separately checked numerical operations, gates before fictional profiles](../images/fonction-petits-pas-t1.svg)

**Read without the image.** The old blocked path stays historical and unchanged.
A new function receives only the offset pairs planned for each level.
Its numerical body is compared separately with the historical body after domain validation.
Zero gates precede profiles; the first incident stops the path.
The diagram describes the contract and budgets, not an application screenshot or measured results.

## 2. Distinguish the new domain from retained calculations

The contract retains historical numerical operations after domain validation.
The check compares their AST, a structure that represents program instructions.
Body AST identity does not check the domain; the old and new guards must also be tested directly.
This check proves neither instrumental precision, a global minimum nor correct covariance.
A covariance describes linked parameter variations; no new covariance is calculated or inverted.

Historical function names are reused locally in the new module without replacing their global variables.
The residual, rho adapter, TRF/BVLS methods, tolerances, bounds and starts stay those of the retained contract.
A residual is a difference between data and model.
The adapter sets the numerical step of parameter rho, which describes part of the profile’s shape.
This absolute step is `0.0001` to calculate a derivative, the local change of a function.
This calculation is not a new center measurement.
TRF and BVLS are the retained methods for seeking bounded parameters.
Each cell starts from original parameters, never from a neighbor or reoptimized zero.
Backgrounds, weights, masks, centers, guides and historical decisions stay unchanged.

| Item fixed before costs | Fictional contract |
|---|---|
| Levels, in this order | `1 / 2 / 3 / 4` |
| Corresponding factors | `1/2 / 1/4 / 1/8 / 1/16` |
| Corresponding steps, in pixels | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Accepted pairs per level | `25` |
| Roles within each level | `reference`, then `witness` |
| Groups within each role | `00`, then `01` |
| Each level and role | `2` zeros, then `48` cells if gates pass |
| Maximum fits | `400`, including `16` zeros and `384` other cells |
| Maximum native decodes | `16`, one per phase |
| Distinct keys and repeated occurrences | `292 / 108` |

A role distinguishes the reference from its witness; groups distinguish the two references within each role.
A key identifies `(role,group,dx,dy)`; a repetition is not an independent observation.
Offsets use outer `dx` and inner `dy`, both increasing.
A zero gate compares a calculation without displacement against its historical cost, which summarizes weighted differences.
Retained weights give those differences their importance.
The gate stays bilateral at the `1e-6` reference, including equality; an excessive decrease also blocks profiles.
No best cell, new admission or locality limit is selected after results.

## 3. Find the fictional workshop without repeating old paths

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses the versions below; their provenance must be checked for this new path.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.

| Tool | Recorded version |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, for tests | `7.4.4` |

Provenance links files to their verified sources, versions and hashes.
The [fictional S22 workshop](COMPARER-TEMOIN-ACCEPTE-T1.md) and [S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) must already exist.
Retain their complete lineage: cited reports, relative paths and hashes.
Do not create a new image, new initial references or artificial historical success.
Moving only the protocol does not retain its lineage.
Old metadata are read without running an old fixed-version command or bypassing its gate.
Only version `26 → 30` can be explained in memory to compare the functional source.
No normalized byte is written or executed; loaded module paths are checked.

The S24 protocol keeps `execution_authorized=false`; new receipts authorize fictional data only.
They keep `real_execution_authorized=false` and do not transform the old protocol.
Every real protocol is refused before FITS hashing or headers, pixel reads or numerical imports.
A header describes the image; a numerical import loads a calculation tool.
No real photo, candidate search or catalog query belongs to this scope.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base, with inputs, references and outputs under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new executor sources and environment stay those of the current version.
Keep outputs fresh, without USB, D:, symbolic links or reparse points.
A symbolic link or reparse point redirects to another location.

## 4. Run the new path in fresh directories

Commands wait for each completion and stop the loop at the first failure code.
They do not alone measure resources; arrange monitoring of actual processes before starting with a helper.
Each phase keeps a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
Choose an output separate from S25 without overwriting its errors or results.

1. Set fictional paths and the retained protocol hash.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The single fictional image and all cited JSON files stay accessible under the retained base.
A SHA-256 hash is an identifier calculated from file bytes.

2. Read the historical authorization without changing the protocol.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**Check.** `execution_authorized` stays false; fictional authorization for the new scope is separate.
A complete protocol does not prove that its calculations are executed.

3. Run zeros then profiles under the new contract.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**Check.** Each `zero` finishes before `profile`; its two gates must pass before the other cells.
Each role finishes before the next; each level finishes before the next.
Directories retain `zero.json`, `zero-seal.json`, then `profile.json` and `profile-seal.json`.
A seal links product bytes to exact sources, inputs and predecessors.
At the first incident, retain partial counters and outputs; do not repeat or modify the recipe.

4. Summarize retained states, including after a stop.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**Check.** `summary.json` and `report.md` describe all four hundred states without an additional image, model or numerical import.
Schemas `gar-small-displacement-v2-*` distinguish these products from old receipts.
Code `0` describes a complete verified output; code `2` indicates an incomplete path or incident.
No code qualifies a discovery or instrumental precision.
After a failure, only this documentary summary can follow; no additional calculation is launched.

5. Read the bilingual report.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**Check.** Each computed, interrupted, unprocessed or blocked state keeps its status and reason.
An unknown is never replaced with zero; partial counters stay distinct from known totals.
A late input or source change invalidates the output.

## 5. Troubleshoot without changing the rules

| Symptom | Action and result to check |
|---|---|
| An offset is outside its level’s exact domain | Retain the refusal; do not expand the grids |
| A zero gate fails | Stop; do not launch any following profile |
| A real protocol is proposed | Retain the refusal before any image read |
| A hash or library differs | Retain the provenance refusal; do not remove its check |
| A resource is insufficient | Stop; retain events and partial counters |
| A cell stays unknown | Retain its reason without inventing a zero cost |
| A result seems favorable | Retain all cells and limits without choosing a new reference |

**Small check.** Changing a contract in a separate function does not change the historical function’s domain.
The domain and numerical body need separate checks; neither replaces a complete native trial.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This stage adds no candidate and does not yet authorize a private-photo trial or an archive search.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

## 6. Fictional path outcome of 29 December 2026

**Path complete.** The sixteen fictional phases and their summary finish with code `0`.
The ledger retains `complete=true` and `execution_complete=true`, with all planned cells computed.
Internal receipt reviews by two agents are complete without a reported blocker.
They are not external scientific validation.

**Tests and contract.** The clean copy passes `65` tests.
Coverage first included `64` cases; a wiring test brought the total to `65` before freezing.
Wiring is the link between the executor and the function actually called.
The check confirms AST identity of the S16 numerical body after domain validation.
The old and new function domains are tested separately; body identity does not replace this check.
Historical grid `GRID`, its guards, S25 sources and its stop stay retained.
Success of this new function does not retroactively correct the S25 outcome.

Sources `2d44b1ef4d5f8dc124b2480b9b8e9deadeadb772` are published before the selected path.
They stay frozen during calculations without edits or retries to obtain success.
New receipts distinguish the S26 function from the old blocked executor.

| Fictional path result | Count |
|---|---:|
| Phases completed with code zero | `16` |
| Planned and calculated cells: `computed` | `400` |
| Passed zero gates | `16` |
| Other calculated cells | `384` |
| Native decodes of the fictional image | `16` |
| Blocked / interrupted / unprocessed states | `0 / 0 / 0` |
| New candidates | `0` |

These numbers describe this fictional image and fixed contract without claiming general performance.
The four fictional initial references were already accepted, including those with role `reference`.
This dataset does not reproduce refused real references.
Repetitions stay identified; they do not become independent observations.
The `384` nonzero cost changes are positive; no bound is active in this fictional case.
A positive change indicates a cost above its own reference without proving a global minimum.

**Observed local agreement.** A ratio compares the observed cost change with its local Gauss–Newton prediction.
This prediction is a mathematical approximation, not a new independent measurement.
A ratio near `1` indicates agreement between those two values here.

| Fictional level | Smallest / largest nonzero ratio |
|---|---|
| `1` | `0.95368049 / 1.01569080` |
| `2` | `0.98294930 / 1.01131369` |
| `3` | `0.99253207 / 1.00641030` |
| `4` | `0.99637515 / 1.00336245` |

On these four fictional references, intervals narrow toward `1` as steps decrease.
This finding stays descriptive; no threshold, locality limit or physical precision is inferred.
Optimality values stay above criterion `gtol=1e-8`.
Optimality describes the local cost slope here; a numerical stop does not prove a zero slope.
Code zero checks the path and its products without proving instrumental precision or a global minimum.
No new covariance, best cell, admission or locality limit is selected.
Historical references, thresholds, methods and refusals stay unchanged.

**Scope.** No real FITS, USB device or catalog is used by this trial.
The S24 protocol keeps `execution_authorized=false`; S26 receipts keep `real_execution_authorized=false`.
The three plausible known-satellite associations stay unconfirmed without a new candidate or discovery.
A private-photo trial still needs its own authorization, contract and separate checks.
This fictional path does not start an archive search or guarantee finding new objects.
