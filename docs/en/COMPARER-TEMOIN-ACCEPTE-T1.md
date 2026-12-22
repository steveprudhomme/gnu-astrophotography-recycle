# Compare profiles with a control, using two fictional regions

[French source](../COMPARER-TEMOIN-ACCEPTE-T1.md).

**Purpose.** Compare two invented regions with the same rules, without confusing their references.
This guide accompanies `0.17.0-alpha.26`, package equivalent `0.17.0a26`.
The [S22 plan](../../ROADMAP.en.md#t1-s2d-22--compare-refusals-with-a-historically-accepted-control) precedes code and fixes limits.
**Status: limited fictional demonstration and real comparison complete.** Execution remains distinct from scientific qualification of measurements.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

## 1. Understand both roles

A control is a comparison point; it does not automatically provide the true answer.
In the private real trial, historical rules accept the control in groups `00` and `01`.
It is selected in historical order before examining new results, without ranking by brightness.
Accepted by these rules means neither a true position nor verified instrumental precision.
[S21](ESSAYER-PROFIL-RHO-REEL-T1.md) retains its refusals and their results; they are not renamed accepted.

In the public fictional workshop, two regions have roles `reference` and `witness`.
These names are process labels, not astronomical truths.
The program actually computes four initial references, also called `baselines`, without forcing an accepted/refused decision.
Each region keeps its own pixels, guide, mask, background and weights.
The guide is the centre around which pixels are retained; the mask identifies excluded pixels.

![Fictional conceptual diagram: two regions retain their references before comparison by group and offset](../images/temoin-accepte-t1.svg)

**Read without the image.** An invented image contains two regions and four computed initial references.
Each role checks its two zeros before other cells.
Both roles can produce a maximum of one hundred fictional cells, beyond the four initial fits.
Comparison pairs identical groups and offsets without mixing references or replacing unknowns with zero.
The diagram explains the process without showing measured pixels or an application screenshot.

Cost `Q` adds squared weighted differences between model and image.
Weighting means applying a retained weight to each difference during comparison.
Each reference retains its own historical cost `Q0`.
A zero imposes its initial centre without an offset.
Reconstructed and zero costs are compared with their `Q0`: `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, equality included.
A decrease beyond the marker also blocks further work; it creates no adopted new reference.
The marker is not instrumental precision.
Each group follows a `5 × 5` grid, with `[-0.5,-0.25,0,0.25,0.5]` pixels per axis.
Order remains `00`, then `01`, with increasing outer horizontal and inner vertical offsets.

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

## 3. Run only the fictional workshop

The [installation guide](../../INSTALL.en.md) explains creating `.venv` and installing the project.
The project's declared Python minimum, `3.12`, does not replace the precise verified recipe below.
Keep these versions to reproduce this trial; no compatibility with another version is assumed.
If provenance differs, retain its refusal instead of bypassing the gate.

| Component | Observed version | Role |
|---|---|---|
| Python | `3.13.6` | Execute instructions |
| NumPy | `2.4.1` | Handle numerical arrays |
| SciPy | `1.18.1` | Solve fits |
| Astropy | `7.2.0` | Read the FITS format |
| Photutils | `3.1.1` | Provide tools for light sources |
| Pillow | `13.0.0` | Provide image tools |
| pytest, for tests | `7.4.4` | Check software contracts |

Use this version's source and the `.venv` interpreter from the project root.
An interpreter runs Python instructions; `.venv` contains that tool and libraries specific to the project.
A SHA-256 hash is an identifier computed from file bytes.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Prepare their parents before the monitored process without widening computation permissions.
Monitor the actual process: `600` seconds per phase and peak below `4` GiB.
Keep free RAM above `1` GiB.
Keep more than `3` GiB free on C:; check each completion before the next phase.
GiB is a unit of size for memory or files.
These commands do not replace external monitoring.
Publish and seal code, tests and environment before selected trials.

1. Create the fictional image and its references.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py demo --output local/atelier-temoin
$LASTEXITCODE
```

**Check.** `demo` creates only `demo.fit`, `synthetic-receipt.json` and manifest `plan.json`, with four references actually computed.
No grid cell is executed in this first command.

2. Prepare the two-role plan from the fictional manifest.

```powershell
$manifeste = 'local/atelier-temoin/plan.json'
$empreinteManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py prepare $manifeste --expected-manifest-sha $empreinteManifeste --output local/atelier-temoin/prepare
$LASTEXITCODE
```

**Check.** Complete preparation writes `prepare/plan.json` without opening pixels.
S21 options are absent in the demonstration; no real report must replace them.

3. Compute the prepared plan hash.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-temoin\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** The hash identifies plan bytes; it is not scientific qualification.

4. Check both fictional zeros for role `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --output local/atelier-temoin/reference-zero
$LASTEXITCODE
```

**Check.** A passed gate retains `zero.json` and `zero-seal.json`.
If the gate fails, retain the boundary and go directly to step 6.

5. If the gate passes, compute other cells for role `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero --output local/atelier-temoin/reference-profile
$LASTEXITCODE
```

**Check.** The ledger retains `profile.json` and `profile-seal.json`, with failures explicit.
On a source or resource incident, stop and retain logs.

6. Assemble role `reference` states.

```powershell
$profilReferenceArgs = @()
if (Test-Path 'local/atelier-temoin/reference-profile/profile.json') {
    $profilReferenceArgs = @('--profile', 'local/atelier-temoin/reference-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero @profilReferenceArgs --output local/atelier-temoin/reference-summary
$LASTEXITCODE
```

**Check.** The argument list remains empty if no profile exists; no convergence is fabricated.
The summary retains `summary.json`, `report.md` and `surface.svg`.

7. Check both fictional zeros for role `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --output local/atelier-temoin/witness-zero
$LASTEXITCODE
```

**Check.** The same gates apply, including after a decrease beyond the marker.
If the gate fails, retain the boundary and go directly to step 9.

8. If the gate passes, compute other cells for role `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero --output local/atelier-temoin/witness-profile
$LASTEXITCODE
```

**Check.** Every cell starts from its original reference, never a fitted zero or neighbour.

9. Assemble role `witness` states.

```powershell
$profilTemoinArgs = @()
if (Test-Path 'local/atelier-temoin/witness-profile/profile.json') {
    $profilTemoinArgs = @('--profile', 'local/atelier-temoin/witness-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero @profilTemoinArgs --output local/atelier-temoin/witness-summary
$LASTEXITCODE
```

**Check.** The ledger retains computed, pending and blocked states without confusing them.

10. Compare both fictional summaries.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py compare local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --reference local/atelier-temoin/reference-summary --witness local/atelier-temoin/witness-summary --output local/atelier-temoin/comparison
$LASTEXITCODE
```

**Check.** Comparison reads JSON only and verifies hashes, roles, plans and seals.
It writes `comparison.json`, `report.md` and `comparison.svg`.

11. Read the retained fictional outcome.

```powershell
Get-Content 'local/atelier-temoin/comparison/comparison.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content 'local/atelier-temoin/comparison/report.md'
```

**Check.** Identical groups and offsets are paired; an absent pair stays unknown without zero substitution.

12. If available, inspect fictional view data.

```powershell
if (Test-Path 'local/atelier-temoin/witness-zero/fixed-views.json') {
    Get-Content 'local/atelier-temoin/witness-zero/fixed-views.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
}
```

**Check.** `fixed-views.json` and `fixed-views.svg` describe four references in the control-zero folder.
Rendering them neither rereads FITS nor runs another fit.

## 4. Read views without confusing display and calculation

Data are values retained from the image.
The fixed model is a prediction computed with initial parameters without refitting them.
The residual shows differences between data and model; computation retains historical weights.
A PRF evaluation computes model-predicted light; it is not another fit.
Views use at most four additional fixed PRF evaluations without changing analysis pixels.
The same deterministic display scales serve compared cases, with mask and parity indicated.
A display scale turns values into visible levels without replacing calculation data.
A shared scale can hide weak contrast; a figure does not establish precision.
Parity identifies the pixel group in the native frame.
No interpolation, the creation of intermediate values, changes these analysis pixels.

Absolute costs are not comparable as though brightness, backgrounds and noise were identical.
Each reference retains its own `Q0`, weights and marginal covariance block `Cc`.
Covariance is a table describing linked parameter variations.
The local Gauss–Newton prediction is used only where prerequisites exist; otherwise it stays unknown.
No new covariance, pixel precision, probability or identity is computed.

## 5. Keep real-trial differences explicit

Role `reference` reads retained S21 results only, without repeating their fits.
On real data, `zero` and `profile` commands with that role are refused before pixels.
Its summary requires the old S21 `zero` directory and also checks the old `profile` if that option is supplied.
Only role `witness` runs limited new calculations after selection and provenance proof.
A provenance proof checks sources and libraries actually loaded.
Only the version-literal difference is explained in memory; normalized bytes are never written or executed.
Old receipts retain their date and scope without requalification.

Real data come from the same preselected local copy, without USB, catalogue or astronomical network.
Real views, paths, timestamps, coordinates and new numerical details remain private.
This guide publishes fictional examples only; just general real-comparison status and limits may be announced.
Shared or different behaviour helps guide checks; it identifies no single cause.
No historical refusal is readmitted and this comparison identifies no object.

## 6. Handle a problem

| Symptom | Action and result to check |
|---|---|
| A folder already exists | Choose a fresh folder; retain previous logs |
| A hash, role or provenance differs | Retain the reason; no pixel may precede these gates |
| Zero cost differs too much, even downwards | Preserve the boundary; do not replace its reference |
| A diagnostic or pair is missing | Keep unknown state; do not fabricate zero |
| Source, data, cache or resource incident occurs | Stop the phase; retain remaining states and reasons |
| An image appears different on screen | Check retained units and scales without changing analysis pixels |

A failed gate closes this trial without another step, new start, alternative source or repeated fits.
A complete ledger can describe blocked states; that does not complete their execution.
Code `2` signals a boundary or incomplete output; code `0` does not certify scientific success.
Results prove neither a true position, global minimum, single cause nor general performance.
Experimental commands stay separate from `gar`; the DITA manual retains its existing scope.

**Short check.** Historical acceptance does not mean a true position.
Both roles keep their own references; an absent result does not become zero.

## 7. Outcome on 22 December 2026

**Tests and fictional demonstration.** The clean copy passes `28` tests.
Initial passes found incomplete example data in test doubles.
These examples were corrected before freezing; scientific code stayed unchanged during those corrections.
Initial errors are not described as successes.
Plan `461981e4b4e00a7d4397d26141089fbd67fd50e6` and source `ac17aee44a5a0ab256499b540348b3e56efa6d52` are published before selected trials.

| Item observed in the fictional demonstration | Count |
|---|---:|
| Initial references actually computed | `4` |
| Computed cells, both roles combined | `100` |
| Pairs by group and offset | `50` |
| Passed zero gates | `4` |
| Positive nonzero differences relative to the respective Q0 | `96` |
| Active bounds | `0` |

All four fictional references are accepted by calculation without a forced decision.
The demonstration therefore does not reproduce real refusals; it checks this process on two invented regions.
The four fixed views are retained in JSON and SVG; they add no fit.
Initial reference fits remain separate from the hundred profile cells.
These computed states certify no global minimum, instrumental precision or true position.

**Retained fictional collection incident.** A summary was launched before final collection of the preceding profile result.
Both processes then return `0` and sealed products are revalidated.
The incident remains logged; no fit or decode is added or repeated, and no source is changed.
A phase's completion must always be collected before launching a dependent phase.

**Private real-comparison status: complete.** Internal reviews report no blocker within this limited scope.
Results and views stay private; no new real numerical value, path, timestamp, coordinate or medium is published here.
Historical S21 refusals remain unchanged without repeating their fits.
Historical source and thresholds stay preserved; no new measurement is readmitted.
The coordinator provides this status; it qualifies neither covariance, position, precision, global minimum, identity nor general performance.
Comparison helps prepare later checks; it demonstrates no single physical cause.
The general search retains its criteria; this limited experiment does not automatically authorize it.
