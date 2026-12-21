# Prepare a real rho-profile trial with a fictional example

[French source](../ESSAYER-PROFIL-RHO-REEL-T1.md).

**Purpose.** Learn the process on an invented image before a limited trial on private real copies.
This guide accompanies `0.17.0-alpha.25`, package equivalent `0.17.0a25`.
The [S21 plan](../../ROADMAP.en.md#t1-s2d-21--h2-trial-limited-to-the-two-historical-real-primaries) precedes code and fixes limits.
**Status: pending.** No demonstration or real-trial result is assumed here.

This path targets beginners from age 10 with support.
An adult can help read commands and messages.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Understand the two gates

An initial reference is a result retained before small centre offsets; files also use the word `baseline`.
Cost `Q` adds squared weighted differences between model and image.
Weighting means applying a retained weight to each difference during comparison.
`Q0` is the historical reference cost.

The zero fixes the initial centre without an offset.
The two groups stay ordered `00`, then `01`, with their respective backgrounds unchanged.
A first gate checks cost reconstructed with historical coefficients.
A second checks zero cost after fitting shape and background.
Both comparisons require `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, including equality.
A decrease beyond the marker also blocks further work; it creates no adopted new reference.
The floor `1` concerns low costs; this marker does not measure instrumental precision.

![Fictional conceptual diagram: two checked zeros precede other cells, with a retained blocking branch](../images/profil-rho-reel-t1.svg)

**Read without the image.** The demonstration invents an image and actually computes its references.
It checks two zeros included in the maximum fifty cells.
If gates pass, forty-eight additional cells can be computed.
If a gate fails, these cells remain blocked with their reasons.
The summary keeps computed, pending and blocked states without fabricating convergence.
The diagram shows the planned path without a Seestar image or observed result.

## 2. Retain the same computation

The [preceding fictional profile](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) explains the separate `rho` rule.
`rho` describes a shape parameter; its nominal step `1e-4` is dimensionless, without directly moving the centre.
Both log-widths retain their historical rules.
A log-width encodes width using its logarithm; this representation keeps width positive.
TRF, the nonlinear solver, fits shape at the imposed centre.
BVLS, the linear solver, solves background and response coefficients for each residual.
A residual is a weighted difference between model and data.

SciPy is the numerical library used here.
The Jacobian describes how residuals change when a parameter changes.
Each Jacobian keeps six actual residual calls, with SciPy bound adjustments.
The cache, temporary calculation memory, supplies only `f0`, a residual already computed at the exact same point.
Numbers use `float64`, a 64-bit encoding that allows recovery of this numerical point.
No hidden call replaces an absent base.
Each cell starts from its original reference, never a fitted zero or neighbour.

S16/S19 source, engines, thresholds, masks, weights and historical references remain preserved.
FITS is a file format that stores an image with its information.
The native reader applies `BSCALE` and `BZERO` only once: these FITS keywords describe value scale and offset.
It does not demosaic, flip or resample the image.
Coordinates keep their native origin; no alternative file is selected to pass a gate.

## 3. Run only the public fictional path

**Conditions.** Use this version's source and the `.venv` interpreter from the project root.
The [fictional S20 path](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) provides its plan, summary and lineage.
These JSON documents are workshop prerequisites; no real report replaces them.
An interpreter runs Python instructions, the language of this project.
Folder `.venv` contains that tool and libraries specific to the project.
A SHA-256 hash is an identifier computed from file bytes.
GiB is a unit of size for memory or files.
Publish and seal code, tests and environment before selected trials.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Prepare their parents before the monitored process without widening computation permissions.

Monitor the actual process: `600` seconds per phase, peak below `4` GiB, free RAM above `1` GiB.
Keep more than `3` GiB free on C:, then check each completion before the next phase.
Commands do not replace external monitoring.
The workshop FITS is invented; no public step reads a private Seestar photo.

1. Create the fictional image and its references.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py demo --output local/atelier-rho-reel
$LASTEXITCODE
```

**Check.** `demo` creates only `demo.fit`, `synthetic-receipt.json` and manifest `plan.json` with references actually computed.
It executes no grid cell; the following phases stay separate.

2. Read both created fictional documents.

```powershell
Get-Content .\local\atelier-rho-reel\synthetic-receipt.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
Get-Content .\local\atelier-rho-reel\plan.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
```

**Check.** The receipt declares `gar-real-rho-synthetic-receipt-1`.
The first `plan.json` is a fictional manifest, not the prepared trial plan.
No fabricated D10 receipt or Seestar result is created.

3. Prepare the plan from fictional evidence.

```powershell
$manifeste = 'local/atelier-rho-reel/plan.json'
$recu = 'local/atelier-rho-reel/synthetic-receipt.json'
$planS20 = 'local/carte-centre-rho/plan/plan.json'
$syntheseS20 = 'local/carte-centre-rho/summary/summary.json'
$hManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
$hRecu = (Get-FileHash $recu -Algorithm SHA256).Hash.ToLowerInvariant()
$hPlanS20 = (Get-FileHash $planS20 -Algorithm SHA256).Hash.ToLowerInvariant()
$hSyntheseS20 = (Get-FileHash $syntheseS20 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py prepare $manifeste --expected-manifest-sha $hManifeste --s15 $recu --expected-s15-sha $hRecu --s20-plan $planS20 --expected-s20-plan-sha $hPlanS20 --s20-summary $syntheseS20 --expected-s20-summary-sha $hSyntheseS20 --output local/atelier-rho-reel/prepare
$LASTEXITCODE
```

**Check.** Complete preparation writes `prepare/plan.json` without accessing pixels.
The eight named options identify four inputs and their hashes.
The name `--s15` stays exact; this workshop supplies the fictional receipt without a real report.

4. Compute the prepared plan hash.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-rho-reel\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 identifies its bytes with `64` hexadecimal characters; it is not scientific qualification.

5. Run both zero checks.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py zero local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --output local/atelier-rho-reel/zero
$codeZero = $LASTEXITCODE
$codeZero
```

**Check.** A passed gate writes `zero.json` and `zero-seal.json`, with code `0`.
If the gate fails, retain states and go directly to step 7.
Do not run other cells to search for a better result.

6. If both gates pass, compute the other cells.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py profile local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero --output local/atelier-rho-reel/profile
$LASTEXITCODE
```

**Check.** A complete ledger retains `profile.json` and `profile-seal.json`.
Numerical failures stay recorded states; they are not erased.
After a source or resource incident, stop and retain logs.

7. Assemble available states.

```powershell
$profilArgs = @()
if (Test-Path .\local\atelier-rho-reel\profile\profile.json) {
    $profilArgs = @('--profile', 'local/atelier-rho-reel/profile')
}
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py summarize local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero @profilArgs --output local/atelier-rho-reel/summary
$LASTEXITCODE
```

**Check.** `$profilArgs` is an argument list; it remains empty if no profile file exists.
The summary can therefore retain a boundary after a blocked gate without inventing a profile.
False `execution_complete` and code `2` mean that not all calculations are executed.
A complete state ledger is neither complete execution nor scientific success.

8. Read the retained fictional outcome.

```powershell
Get-Content .\local\atelier-rho-reel\summary\summary.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content .\local\atelier-rho-reel\summary\report.md
```

**Check.** The outcome retains `summary.json`, `report.md` and described figure `surface.svg`.
Outputs and codes remain to be checked during monitored execution; no result is assumed here.

## 4. Understand phases without using private data

| Phase | Role and result to check |
|---|---|
| `prepare` | Check JSON evidence and fix both problems before pixels |
| `zero` | Check and seal both reproductions in the retained order |
| `profile` | Require that seal before forty-eight other cells |
| `summarize` | Read receipts without a numerical engine, retaining explicit missing or blocked states |

Cells follow a grid of five rows and five columns per problem.
The grid uses `[-0.5,-0.25,0,0.25,0.5]` pixels; zeros belong to the fifty cells.
The centre remains imposed during fitting; no best position is selected.
Historical factor `I=max(1,Q0/(N-9))` and marginal covariance block `Cc` remain unchanged.
`N` counts retained values; covariance is a table describing linked parameter variations.
The local Gauss–Newton prediction stays unknown if prerequisites are missing, without invented zero or table.
It does not become an exact nonlinear Hessian, the complete cost-curvature table.

A provenance proof checks the code and libraries actually used.
Explaining the version literal alone stays an in-memory comparison; normalized bytes are never executed.
Old receipts keep their date and scope without new qualification.
A real trial reads only the authorized local copy, without USB, catalogue or astronomical network.
New real reports, values and media stay private; only general status and limits can be published.

## 5. Handle a problem

| Symptom | Action and result to check |
|---|---|
| Output folder already exists | Choose a fresh folder; retain previous logs |
| A hash or version proof fails | Retain the reason; no pixel access may precede these gates |
| Zero cost differs too much, even downwards | Preserve the boundary; following cells remain blocked |
| A diagnostic value is missing | Preserve its absence and reason; do not substitute zero |
| Source, data, cache or resource incident occurs | Stop the phase and retain remaining cells with reasons |
| Code is `2` | Read retained states; do not announce fifty successful calculations |

A gate failure ends this trial without a different step, alternative file, fallback start or repeated fits.
These exploratory surfaces prove neither an exact position, displacement, global minimum nor physical cause.
No historical refusal is automatically readmitted; this experiment identifies no candidate or satellite.
Experimental commands stay separate from `gar`; the DITA manual gains no new application command.

**Short check.** A decrease beyond the marker also blocks further work.
A computed fictional result remains fictional; a complete ledger can describe blocked cells.

## 6. Stage status

Tests, fictional demonstration and real trial remain pending.
No success, gate rejection or new real numerical value is inferred from the plan.
Public outcomes will state only the real trial's status and limits after private evidence is reviewed.
