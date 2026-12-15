# Try a larger initial stellar width

[Version française](../ESSAYER-DEPART-STELLAIRE-LARGE.md).

**Goal.** Check one hypothesis: start fitting with `sigma_x=sigma_y=3.5` pixels instead of `2`.
The initial centre remains at the supplied guide; `rho`, linking the shape’s two directions, remains initially `0`.
The [T1-S2D-4 plan](../../ROADMAP.en.md#t1-s2d-4--try-a-wider-stellar-start-with-a-new-reserved-benchmark) fixes this change before new calculations.
**This wider start is a hypothesis, not a demonstrated improvement.**

Imagine a flexible template placed on a light spot.
Its starting shape can be narrow or more spread out before the same rules fit it.
The new profile starts only once with the more spread-out shape.
It does not retrospectively select the better result between two starting points.

The pathway aims at beginners aged 10 and up, with help preparing tools.
This goal remains distinct from a child trial, verified school level or accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.

**Checked open pathway.** Clean export `9845646` finishes both commands with two `0` codes.
Integrated checks total 402 passes, including 123 new tests, with two Windows-link skips.
They run without warnings in the prepared environment.
**New reserved benchmark: required criteria satisfied.** The receipt admits `120/120` nominal centres, `21/21` nonreference registrations and zero centres among 64 starless controls.
This internal qualification concerns the declared protocol; it validates neither a physical model nor stellar identity.
**14 December 2026 resume.** The local pass completes with code `0` and verified final integrity.
Stellar criteria are not satisfied; dependent comparisons remain unavailable and `T1` remains open.
Detailed real measurements stay private.

## 1. Understand the change

| Term | Meaning here |
|---|---|
| Guide | Approximate position fixed before calculation |
| Initialisation | Values supplied to the model before its first fit |
| Optimiser | Calculation that searches for model parameters |
| Convergence | Numerical stopping condition reached; other profile criteria still apply |
| Residual | Difference between a data value and its model value |
| Sigma | Gaussian-shape spread parameter, expressed here in native pixels |
| `rho` | Dimensionless parameter describing the link between the shape’s x and y directions |
| Native pixel | Original image square before display enlargement |
| PRF | Model integrating light over a pixel’s entire area |
| Bound | Limit the fit cannot exceed |
| Sensitivity variant | Another fixed calculation examining centre stability |
| Open set | Cases known during development |
| Reserved benchmark | Other data whose answers are compared after predictions are sealed |
| Qualification receipt | Report linked to the exact profile, sources and parameters |

`sigma_x` and `sigma_y` describe the grid’s two directions.
Their initial `3.5` value does not become an imposed final width.
It denotes neither search radius nor full width at half maximum, called FWHM.
The guide remains the starting centre; no peak search is added.

The earlier S2D-3 profile remains retained with its failure of `118/120` required recoveries.
Its two zero-response radius-10 variants remain refused.
That observation does not establish the complete numerical cause of stopping.
The earlier [stellar PRF guide](MESURER-ETOILES-PRF.md) retains results and explains the common model.

## 2. Compare the change with fixed rules

| Item | Retained S2D-3 profile | New S2D-4 profile |
|---|---|---|
| Initial `sigma_x`, `sigma_y` widths | `2`, `2` | `3.5`, `3.5` |
| Initial centre | Supplied guide | Supplied guide |
| Initial `rho` | `0` | `0` |
| Starts per main variant | One | One |
| Width bounds | `0.5` through `4` pixels | `0.5` through `4` pixels |
| Guide-offset bounds | `±6` pixels per coordinate | `±6` pixels per coordinate |
| `rho` bounds | `-0.8` through `+0.8` | `-0.8` through `+0.8` |
| Native window | `49×49` pixels | `49×49` pixels |
| Masked saturation | `65000` ADU | `65000` ADU |
| Required variants | `9` | `9` |

ADU means a FITS numerical value, without calibrated physical brightness.
Nine variants retain radii 12, 10 and 14, dilated mask, constant backgrounds and four separate Bayer parities.
A parity groups pixels by even or odd row and column indices.
Parity variants still start at the primary centre and retain its fixed shape.
They therefore do not restart with a new `3.5`-width shape.

Weights, mask, background, solvers, tolerances, call budgets and criteria retain S2D-3 values.
Conditional covariances retain 15 parameters, 13 for constant backgrounds and 6 per individual parity.
Conditional means some assumptions, including weights and model, remain fixed in this uncertainty calculation.
Guard `weighted RSS/degrees of freedom ≤5` remains a proxy, without calibrated χ².
RSS means the sum of squared weighted residuals; degrees of freedom subtract parameters from used samples.
Every variant must remain within `0.5` pixel of the primary.
Three-star RMS and every two-control residual remain limited to `1.5` pixel.
RMS is a quadratic mean of distances.

## 3. Recognise the new profile and its evidence

The identifier is `guided_stellar_prf_wide_start_v1`.
The report kind is `conditional_guided_stellar_measurement_wide_start`.
The prepared version is `0.17.0-alpha.10`, with Python equivalent `0.17.0a10`.
Plans and receipts retain strict schema `1.0`; a shared schema number does not make profiles interchangeable.
The earlier S2D-3 receipt does not qualify the new profile.
New sources and parameters must match the current receipt before any real measurement.

New code stays separate in `guided_stellar_prf_wide_start.py` and `measure_guided_stars_wide_start.py`.
Earlier files, refusals and results are not rewritten.
A more spread-out start can lead elsewhere; all its admissions and failures must be retained.

## 4. Separate three datasets

| Set | Role and limits |
|---|---|
| New open tests using `erf` integrals | Examine guide offsets and nine variants using independent values |
| Open pipeline exercise | Reproduce commands on historical synthetic FITS in new outputs |
| New reserved set | Decide profile qualification after freezing, with another constellation and seed |

Function `erf` here permits separate Gaussian-integral calculations in new open tests.
Their seed is `2026121311`; the new reserved set uses `2026121310`.
A seed fixes generator choices to make a construction reproducible.
These seeds and new references do not reuse the preceding reserved answers.
Eight families, criteria, amplitudes and saturation cases remain those of the declared protocol.
Different results between two reserved sets do not attribute their difference to initialisation alone.
Each reserved set decides only the profile and data sealed for that trial.

Reserved predictions must be complete, recorded and hashed before reading answers.
The decision threshold remains `120/120` recoveries, error at most `0.5` pixel and vector median bias at most `0.15` pixel.
It also requires zero admitted centres among 64 starless controls and `21/21` nominal nonreference registrations.
A refusal counts as nonrecovery; small errors among admitted centres alone do not compensate for refusals.
Reference `E0` remains identity by definition, separate from independent controls.

## 5. Prepare and run the open exercise

Prepare tools with the [installation guide](../../INSTALL.en.md) and [beginner pathway](DEMARRER-DE-ZERO.md).
Open PowerShell in the project folder, with `.venv/` and `examples/` present.
Choose outputs that do not exist; retain earlier trials.
Provide at least `3.5` GiB of free disk, meaning 3 GiB plus 512 MiB, and the required memory reserve.
Estimated arrays, including fitting workspace, remain below 256 MiB; available memory must cover the estimate plus 1 GiB.

1. Create a new synthetic workshop for the new profile.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --make-demo local/etoiles-prf-large-demo
$LASTEXITCODE
```

**Check.** The workshop contains `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` and `plan.json`.
Synthetic roles remain `F={F1,F2,F3}` and `C={C1,C2}`, with all guides supplied.
The answer file selects no guide.

2. Measure profiles into new output.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --plan local/etoiles-prf-large-demo/plan.json --output local/etoiles-prf-large-mesures
$LASTEXITCODE
```

**Check.** Products retain S2D-3 names, with `measurement.json`, two CSV files, eight views and the registration figure.
Progress files do not constitute admission before the final integrity check.

3. Display profile identity and report states.

```powershell
$bilan = Get-Content .\local\etoiles-prf-large-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object profile_id, record_kind, execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
$bilan.parameters | Select-Object initial_sigma_pixels, initial_rho, sigma_bounds_pixels, centre_offset_bounds_pixels, rho_bounds
```

**Check.** `profile_id` identifies the new profile and `initial_sigma_pixels` is `3.5`.
The width bound remains `[0.5, 4]`; profile identity does not constitute scientific admission.

### Read the observed open result

The report admits 40 profiles out of 40 and their 360 variants, then seven nonreference registrations.
Identity `E0` is admitted separately; its zero residuals remain defined by construction.
Checked sources and data remain intact; no product is invalidated.
`qualification_admitted` is `false` for this open plan, which presents no reserved receipt.
That field describes this open plan without a receipt; the new reserved verdict is presented separately below.
Comet, motion, identities, clock and astrometry remain unqualified.

| Quantity in this open exercise | Rounded observed maximum | Limit |
|---|---|---|
| Conditional centre spread, all variants | `0.002800` pixel | `0.5` pixel |
| Variant distance from primary centre | `0.005682` pixel | `0.5` pixel |
| Three-star RMS outside reference | `0.001543` pixel | `1.5` pixel |
| Nonreference control residual | `0.004238` pixel | `1.5` pixel |

These numbers describe open synthetic images and model assumptions; they do not measure physical Seestar precision.

![Five entirely synthetic stamps from the new profile: guide crosses and admitted conditional-centre circles at E0](../images/etoiles-prf-large-exemple-epoque-0.png)

**Read without the image.** Each of five profiles `F1`, `F2`, `F3`, `C1` and `C2` has an admission circle and guide cross.
A pink cross would signal a refused centre; shapes and text give state, with colour as a supplement.
Pixels are enlarged by nearest neighbour and contrast is set separately for every stamp.
A white area does not establish saturation alone.
This image copies a synthetic output of the new pathway without modification; it is not a screenshot.

![New synthetic pathway registrations: E0 identity squares and admitted E1 through E7 circles below the 1.5-pixel limit](../images/etoiles-prf-large-exemple-controles.png)

**Read without the image.** Two residuals per epoch remain below the `1.5`-pixel limit.
The nonreference maximum is about `0.004238` pixel; `E0` squares remain identities defined by construction.
Circles represent admission and crosses would represent refusal.
The plot caps values above 4 pixels; JSON retains exact values.
Images describe this open pathway; they do not demonstrate improvement on the new reserved set.

Creation takes about `2.598` seconds, then measurement `15.266` seconds in the prepared environment.
Estimated arrays use 48 MiB; this is not observed peak memory.
Durations depend on the machine and do not predict archive analysis.
They do not constitute a controlled speed comparison between the two initialisations.
Prepared dependencies are reused, with Astropy configuration and cache redirected through its context API.
This API is the software interface temporarily setting those locations, without assuming `XDG_CONFIG_HOME` works on Windows.
The pathway uses only generated synthetic FITS; it does not verify a fresh Windows installation.

A first incomplete export is retained; the canonical export corrects line-ending checks for 56 earlier CRLF files.
Its 745 files match published Git bytes; reported calculations come from that checked export.
CRLF and LF name two line-ending encodings; this file distinction changes no scientific criterion.

## 6. Read states without concluding too early

Code `0` describes a complete run; it does not guarantee 40 admitted profiles.
Admissions, seven possible nonreference comparisons and `E0` identity remain separate.
Code `2` retains a partial result; code `1` signals refusal or a global error.
A syntax error can also return `2` before any report; read `usage:`.
A changed source or input invalidates all products, even those already written.

Centres remain conditional on the model; successful convergence does not confirm stellar identity.
Registration measures no comet motion and qualifies neither UTC clock nor absolute astrometry.
UTC is an international time scale; astrometry relates positions to sky coordinates.
A new reserved failure prohibits real measurement and remains a result to retain.
No later tuning can qualify that same reserved set after its answers are read.

## 7. Troubleshoot by symptom

| Symptom | Action and result to check |
|---|---|
| Earlier receipt refused | Keep profiles separate; check current receipt identity |
| Existing destination | Retain the trial; choose a new name |
| Zero response or refused variant | Read its cause; add no start or changed limit |
| Refused control or reference | Retain unavailable or refused comparisons |
| Convergence reported but profile refused | Read parity consistency and residual criteria; do not change their limits |
| Comparison unavailable | Retain the unavailable state; do not invent a registration residual |
| Refused memory allocation | Retain the trial; examine resources without assigning an unproved cause |
| Admitted centre on wrong star | Retain the identity limitation; profile alone confirms no correspondence |

Direct public commands do not include private duration, resident-memory and Windows commit monitors.
Recorded scientific trials will state the guards and versions actually used.
A prepared environment can be reused; this demonstrates no fresh Windows installation.

**Short check.** Does a `3.5` start extend the final width bound beyond `4` pixels? Answer: no.
It changes only the new profile’s starting point.

## 8. Trace the new reserved benchmark

### Read the new reserved verdict

All nine batches and their aggregate are sealed before opening answers; predictions are complete.
The receipt retains `qualification_passed=true`, `all_inputs_unchanged=true` and `all_sources_unchanged=true`.

| Nominal scene | Recovered centres | Admitted nonreference registrations |
|---|---|---|
| A1 | `40/40` | `7/7` |
| A2 | `40/40` | `7/7` |
| A3 | `40/40` | `7/7` |
| Total | `120/120` | `21/21` |

Maximum error among 120 admitted nominal centres is about `0.041392` pixel, below `0.5` pixel.
The vector median bias norm is about `0.000285320` pixel, below `0.15` pixel.
Starless controls give zero admitted centres out of 64; this does not measure a general archive false-alert rate.
Refused reference `S4` blocks its comparisons; planned wrong associations in `S5` block theirs.
Independent rendering takes about `281.302` seconds; generation time is not archive-analysis time.

Stress cases also retain biased admissions.
In `S3`, seven centres are admitted, but only six remain within `0.5` pixel of the answer.
Centre `C1` at epoch `1` is admitted with about `0.551683` pixel error.
In `S5`, two admitted profiles target another star, about 20 pixels from the expected centre.
They concern `C2` at epoch `2` and `F2` at epoch `3`; their comparisons are refused.
These results qualify no additional stress domain and confirm no identity.

The new reserved success does not rewrite the earlier S2D-3 failure.
Different data prevent attributing the change from `118/120` to `120/120` to initialisation alone.
A real pass requires the reviewed current receipt pinned to its plan, with identical sources, parameters and libraries.
At the 13 December checkpoint, the real pass remained deferred before pixel decoding.
Its report remains separate from the synthetic benchmark.

### Retain the 13 December resource incident

| Gate | State on 13 December | Finding |
|---|---|---|
| Reserved numerical qualification | Admitted | Required criteria, predictions and hashes satisfied |
| Numerical import and stable resources | Blocked | OpenBLAS failure during an import check |
| Measurement of eight real copies | Deferred | No real FITS opened, no real measurement launched |

The verifier recounts the receipt and hashes using the standard library, without numerical imports.
The engine had admitted the exact `_receipt` guard before pixels.
Another import check stops with `Memory allocation still failed after 10 retries` in OpenBLAS.
OpenBLAS is a numerical-calculation library; its import must work before measurement.
The exact cause of this refused allocation is not established.
This incident does not change the receipt’s mathematical verdict or create any real result.

**Planned recovery, after resources stabilise:**

1. Check the prepared environment and imports without opening FITS.
2. Recheck current receipt hashes, parameters and libraries.
3. Admit the pinned plan under the same resource guards.
4. Resume only the bounded pass on eight authorised copies.

**Check.** Controls remain admitted before any decoding; each frame then retains state and final integrity.
Already sealed predictions and answers are not rerun; no threshold or source changes.
This table preserves the incident state on 13 December.
Its allocation cause remains unproved, even when a later import works.

### Resume on 14 December without changing the model

The [published resume plan](../../ROADMAP.en.md#14-december-resume--complete-ts2d4-08-on-eight-local-copies) fixes the same eight copies and 40 guides.
The active checkouts now match the published version; package and module report `0.17.0a10`.
An image-free check imports the numerical libraries and admits the exact receipt.
The check decodes no pixel and changes no parameter.

Think of two checks before a trip: the route is prepared, and the vehicle must also be ready.
Here, the receipt checks the declared synthetic protocol; resources allow the computer to run it.
A working import alone establishes no real stellar centre.

1. If resources are sufficient, verify frozen sources and receipt hashes.
2. If every proof matches, admit the pinned plan before pixels.
3. Run only the authorised eight-copy pass under the existing guards.
4. Read final integrity and profile states before using a centre.

**Check.** Each frame must retain five profile states or an explicit processing reason.
Completion, admission and identity remain different findings.
The bounded local pass completes with code `0` and verified final integrity.
Stellar profiles do not satisfy their required criteria; dependent comparisons remain unavailable.
Detailed counts, positions and real views remain private; milestone `T1` stays open.

| Gate on 14 December | Finding |
|---|---|
| Resources and image-free imports | Checks admitted before pixels |
| Exact reserved receipt | Admitted, with the same sources, parameters and libraries |
| Local-pass execution | Complete, final integrity verified |
| Stellar admission criteria | Not satisfied; dependent comparisons unavailable |
| Comet, motion, identity, UTC and absolute astrometry | Not qualified |

The [resume tutorial](TUTORIEL.md#73-resume-stellar-measurement-without-changing-the-rules) explains how to read those states.
An optimiser can report convergence while the profile fails parity consistency or a residual criterion.
This is a general distinction between a numerical stop and profile admission.
A refused reference profile makes dependent comparisons unavailable.
No registration residual is measured for an unavailable comparison.
A separate diagnostic is needed before another experiment; the existing criteria remain fixed.
No threshold, reference or guide is changed; the known reserved benchmark is not replayed.

### Find the generic procedure

These generic commands describe the procedure; their complete block has not yet been executed in this documentation form.
Syntax is checked under PowerShell 7.6.9 without generation, prediction or comparison.
The coordinator’s trials use private monitors; these direct commands do not reproduce all their protections.

Provide `3.5` GiB free disk and memory reserve, with Windows prerequisites and configuration paths already checked.
Keep the same PowerShell session and choose a folder that does not exist.
Calculations stay sequential: no heavy test, rendering or other prediction runs in parallel.
The coordinator must publish and verify the source freeze before predictions.
Do not open answers before authorised comparison; during prediction, read neither answers nor specification to choose a centre.

1. Seal every parameter before rendering arrays.

```powershell
$ErrorActionPreference = 'Stop'
$python = '.\.venv\Scripts\python.exe'
$base = 'local/etoiles-prf-large-reserve'
if (Test-Path -LiteralPath $base) { throw 'Output exists. / Sortie existante.' }
New-Item -ItemType Directory -Path $base -ErrorAction Stop | Out-Null
& $python examples/validate_stellar_prf_wide_start.py --prepare-reserved --seal-only --output "$base/spec"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Seal failed. / Arret apres echec du sceau.' }
```

**Check.** Folder `spec/` contains `specification.json` and `specification-seal.json`.

2. Render arrays from that sealed specification.

```powershell
& $python examples/validate_stellar_prf_wide_start.py --render-reserved "$base/spec/specification.json" --output "$base/rendered"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Render failed. / Arret apres echec du rendu.' }
```

**Check.** `rendered/manifest.json` describes produced arrays; file `answers.json` remains closed for prediction.

3. Predict nine batches, one process after another.

```powershell
$scenes = @('A1','A2','A3','S1','S2','S3','S4','S5','negatives')
foreach ($scene in $scenes) {
    & $python examples/validate_stellar_prf_wide_start.py --predict "$base/rendered/manifest.json" --scene $scene --output "$base/predictions-$scene"
    $LASTEXITCODE
    if ($LASTEXITCODE -ne 0) { throw "Prediction failed: $scene / Prediction interrompue." }
}
```

**Check.** Each folder retains `predictions.json` and `predictions-seal.json` before any answer opening.

4. Compare the nine retained predictions.

```powershell
$predictions = @($scenes | ForEach-Object { "$base/predictions-$_/predictions.json" })
& $python examples/validate_stellar_prf_wide_start.py --compare "$base/rendered/manifest.json" --predictions $predictions --output "$base/comparison"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Stop: read comparison receipt. / Arret : lire le recu de comparaison.' }
```

**Check.** `comparison/qualification-receipt.json` and `comparison/verdicts.json` retain criteria, verdict and integrity.
Comparison also hashes the prediction aggregate before reading answers.
Code `0` describes a completed stage with its criteria; a complete prediction can retain refused profiles.
Code `2` signals refused qualification or a partial result; code `1` signals refusal or a global error.
Every nonzero code stops these blocks; retain evidence and read the report.
A syntax error can also return `2` before any report; read `usage:`.
Successful rendering does not constitute a qualification receipt.
Retain every interrupted folder without overwriting it or assigning an unproved memory cause.

## 9. Find references

GNU Astrophotography Recycle. (2026). *T1-S2D-4 — try a wider stellar start with a new reserved benchmark* [Protocol]. [Roadmap](../../ROADMAP.en.md#t1-s2d-4--try-a-wider-stellar-start-with-a-new-reserved-benchmark).

GNU Astrophotography Recycle. (2026). *Measure five guided stars and check their registration* [Retained-profile guide]. [S2D-3 model, variants and limits](MESURER-ETOILES-PRF.md).

Primary library references remain in the [stellar-profile](MESURER-ETOILES-PRF.md#10-find-sources) and [integrated-PRF](QUALIFIER-PRF.md#7-find-sources) guides.
The target remains WCAG 2.2 AA with reading criterion 3.1.5 AAA.
No beginner trial, global audit or formal ISO review is claimed.
