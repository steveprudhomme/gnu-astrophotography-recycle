# Measure five guided stars and check their registration

[Version française](../MESURER-ETOILES-PRF.md).

**Goal.** Estimate five stellar-profile centres, then check registration using two controls kept separate.
The [T1-S2D-3 plan](../../ROADMAP.en.md#t1-s2d-3--measure-five-guided-references-and-check-registration) fixes roles, variants and refusals before calculation.
The public pathway uses entirely invented images; no Seestar photo is needed.
**An admitted centre remains conditional on the model; it confirms no identity or comet motion.**

Imagine five points on a transparent sheet and the same points on another sheet.
Three points position the second sheet; two others then check its placement.
The two controls do not move the sheet to improve their own result.
The first sheet provides the reference; comparing it with itself is not an independent trial.

The pathway aims at beginners aged 10 and up, with help preparing tools.
This goal remains distinct from a child trial, verified school level or accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.

**Checked open pathway.** Clean export `a78c181` finishes both commands with two `0` codes, on 13 December 2026.
Prepared dependencies are reused; no fresh Windows installation was verified.
This open reproduction remains separate from the reserved receipt required before real measurements.

**Decision after the reserved benchmark: qualification refused.** The profile recovers 118 nominal centres out of the required 120.
It admits 14 nonreference registrations out of the required 21.
Sources and data are intact; failures remain retained without changing criteria.
**No real image will be measured with this profile.** The open success described below does not lift this block.

## 1. Understand the terms

| Term | Meaning in this exercise |
|---|---|
| Guide | Approximate position fixed before calculation, without searching for a new peak |
| Fitted centre | Position selected by the model to describe available pixels |
| PRF | Model integrating light over a pixel’s entire area |
| ADU | Decoded FITS number, without calibrated physical brightness |
| Bayer parity | Pixel group defined by even or odd row and column indices |
| Per-parity response | Model coefficient for a pixel group, without photometric calibration |
| Photometric calibration | Conversion of image numbers into brightness measurements using reliable references |
| Background | Underlying background value and possible slope beneath the source |
| MAD | Median of absolute distances of values from their median |
| Proxy | Practical indicator that does not replace a complete physical model |
| Residual | Difference between data and model, or between two compared positions |
| RSS | Sum of squared weighted residuals |
| Degrees of freedom | Number of used samples minus the model’s parameter count |
| Rigid registration | Rotation and translation superimposing points without changing scale |
| Conditional covariance | Uncertainty matrix calculated while retaining some fixed assumptions |
| Sensitivity | Variant showing how the centre changes under a different fixed rule |
| Extrapolation | Checking a point outside the triangle that builds registration |
| Qualification receipt | Evidence linked to sources and parameters, required before the authorised real trial |
| UTC | International time scale for dating; it is not qualified here |
| Absolute astrometry | Measurement of sky coordinates tied to a sky reference |

Coordinates start at `0`; `x` increases rightwards and `y` downwards.
Distances, radii and centres use native pixels, before display enlargement.
The [PRF qualification guide](QUALIFIER-PRF.md) explains pixel area, unit flux and shape covariance.
That shape covariance differs from the conditional uncertainty of a fitted centre.

## 2. Retain roles and label provenance

Guides remain fixed before fitting; a poor result does not permit replacing them afterwards.
The new protocol separates three fitting stars `F` and two control stars `C`.
Historical names remain provenance labels, even if their letter resembles an earlier role.
In the real plan, fixed roles are `F={U3,F2,C2}` and `C={U1,C1}`.
Thus, historical name `C2` belongs to the fitting group in this new protocol only.
The synthetic exercise uses exactly `F={F1,F2,F3}` and `C={C1,C2}`.
Its five guides are supplied at all eight epochs, including `C1`.
This new demonstration does not rewrite earlier plans retaining an unprovided choice.

Controls neither build nor correct registration.
In the real plan, controls lie outside the fitting triangle; the report keeps this extrapolation visible.
Reference `E0` is an identity by definition: it superimposes on itself.
Its zero residuals therefore do not constitute two successful independent controls.
A refused reference makes its dependent comparisons unavailable.

## 3. Understand fixed pixels and weights

Each stamp has 49×49 native pixels around integer `floor(coordinate + 0.5)`.
Rounding places the stamp; discs remain centred on the supplied fractional guide.
`floor` means the integer below or equal; a half-integer goes to the greater integer here.
The program masks nonfinite values and values reaching 65000 ADU.
Bayer refers to the sensor’s colour filters; here, four parities simply remain separate.
One variant dilates that combined mask with a 3×3 square, once.
Dilation also excludes neighbouring squares; no absent pixel is replaced through interpolation.

The background annulus spans 16 through 24 pixels and requires at least 100 usable values per parity.
For each parity, the proxy is calculated once: `max(1 ADU, 1.4826×MAD)`.
Those weights remain fixed across all variants of the same profile.
The earlier S2C diagnostic’s raw MAD remains unchanged; this recipe has its own declared proxy.
The [Astropy MAD explanation](https://docs.astropy.org/en/stable/api/astropy.stats.mad_std.html) links this factor to a Gaussian approximation.
Here, the proxy does not fully describe photon noise, correlated noise or sensor defects.

Guard `weighted RSS / degrees of freedom ≤ 5` belongs to this new profile.
It is not a calibrated χ²; the proxy is not a complete noise model.
A model refusal does not prove that a star is absent.

## 4. Find the fit and its nine variants

The single starting point is the supplied guide, with `sigma_x = sigma_y = 2` and `rho = 0`.
The model fits five outer parameters: two offsets, two logarithmic widths and `rho`.
Bounds are ±6 pixels per coordinate, widths 0.5 through 4 pixels and `rho` from -0.8 through +0.8.
At each trial, an inner calculation solves Bayer responses and backgrounds with the planned bounds.
The four responses are positive or zero; backgrounds and slopes remain free.
An inner failure retains a refusal; no new starting point or peak replaces it.

| Variant | Rule and full parameter count |
|---|---|
| Primary | Radius 12; four responses, four backgrounds, two common slopes and five outer parameters: 15 |
| Small disc | Radius 10; same 15-parameter model |
| Large disc | Radius 14; same 15-parameter model |
| Dilated mask | Radius 12; same 15-parameter model, expanded mask |
| Constant backgrounds | Radius 12; four responses, four backgrounds and five outer parameters: 13 |
| Separate parities, four variants | Fixed primary shape; free centre, response, background and two slopes: 6 per parity |

The four parity variants start at the primary centre and retain its fixed shape.
They therefore depend on the primary and are not four independent experiments.
Other variants restart from the supplied guide.
All nine states remain visible; only a favourable case is never selected.
If the primary is refused, the other eight states are `not_run_primary_refused`.

The inner calculation uses [`lsq_linear`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.lsq_linear.html), with exact dense BVLS.
The outer calculation uses [`least_squares`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html), with TRF and linear loss.
These names describe tools; parameters and criteria remain those of the published protocol.

| Calculation limit | Fixed value |
|---|---|
| Inner tolerance and maximum iterations | `1e-10`, 100 |
| Outer Jacobian | Three points, `diff_step=1e-4`, scaled columns |
| Outer tolerances | `1e-8` |
| Maximum outer evaluations | 300 per variant |
| Maximum actual residual calls, including Jacobian | 4000 per variant |

The Jacobian groups residual changes when each parameter changes slightly.
An exhausted iteration count remains a refusal; it does not trigger a wider search.

## 5. Read refusals and conditional covariance

The stamp must remain entirely within the image; masked pixels remain excluded.
Each relevant parity must retain at least 25 fitting pixels.
Degrees of freedom must remain positive.
A zero response, active bound or nonconvergence causes refusal.
The normalised Jacobian must have full rank and condition at most `1e8`.
Poor conditioning means that some parameter changes are difficult to distinguish in pixels.
The model peak in each valid parity must reach five times its background proxy.

Covariance uses the full Jacobian of 15, 13 or 6 parameters, depending on the variant.
An SVD decomposition separates numerical directions before returning to parameter units.
SVD here designates that matrix decomposition, not another stellar model.
Inflation is `max(1, RSS/degrees of freedom)`.
Covariance must remain finite and positive; its largest centre spread must be at most 0.5 pixel.
That spread is `sqrt(lambda_max(Ccentre))`, from the centre’s two-coordinate covariance.
Every variant must succeed and remain within Euclidean distance 0.5 pixel of the primary centre.

These uncertainties remain conditional on the profile, retained pixels, weights and fixed assumptions.
They do not automatically include model errors, clock, calibration or an incorrect stellar identity.
A precise model centre can therefore remain biased in a real image.

## 6. Repeat the synthetic exercise

Prepare Python with the [installation guide](../../INSTALL.en.md) and [beginner pathway](DEMARRER-DE-ZERO.md).
Open PowerShell in the project folder, which contains `.venv/` and `examples/`.
Choose outputs that do not exist; retain earlier trials.
Guards require 3 GiB of disk plus 512 MiB and estimated memory plus 1 GiB.
The estimate includes fitting workspace below 256 MiB; only one frame remains resident.
An insufficient or unknown resource retains its refusal, without lowering the guard.

1. Create a new synthetic workshop.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --make-demo local/etoiles-prf-demo
$LASTEXITCODE
```

**Check.** The workshop contains `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` and `plan.json`.
All exercise guides are supplied; the answer file chooses no position.

2. Measure the synthetic plan’s guided stars.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --plan local/etoiles-prf-demo/plan.json --output local/etoiles-prf-mesures
$LASTEXITCODE
```

**Check.** Output contains `measurement.json`, `stars.csv`, `registrations.csv`, eight views and `registration.png`.
Intermediate states `progress-00.json` through `progress-07.json` retain progress after each frame.
The final report remains necessary to read integrity checks after all products.
Those states have `interpretation_authorized=false`; they do not yet constitute an admitted report.

3. Display report states before images.

```powershell
$bilan = Get-Content .\local\etoiles-prf-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
```

| Field | Meaning to check |
|---|---|
| `execution_complete` | Eight reads, processing, products and required checks completed |
| `accepted_star_count` | Number of admitted profiles among 40 requested profiles |
| `accepted_nonreference_registration_count` | Number of admitted comparisons excluding reference identity |
| `reference_identity_accepted` | Reference self-comparison state, separate from other checks |
| `all_inputs_unchanged` | Final integrity of checked inputs and sources |
| `all_generated_products_invalidated` | Global product invalidation after an integrity failure |
| `qualification_admitted` | Presence of an admitted reserved receipt; the open exercise can run without it |

Code `0` describes a complete bounded run, even if some profiles are refused.
It does not guarantee 40 admitted centres; read counts and every cause.
The plan has eight epochs: at most 7 comparisons outside `E0`, with reference identity kept separate.
Code `2` retains a partial result; code `1` signals refusal or a global error.
Code `2` without a new report can also mean a syntax error; read `usage:`.
The code alone does not guarantee that a report could be written.
If integrity fails, retain all CSV, PNG and progress files as invalidated evidence.
Their earlier numbers do not become admitted results because they were written before the final check.
A centre can also be retained to diagnose a refused profile; read its state before using it.

### Read the open pathway’s result

The report admits 40 profiles out of 40, with their 360 variants, and seven nonreference registrations.
Identity `E0` is admitted separately; its two zero residuals remain defined by construction.
Checked data and sources remain unchanged; no product is invalidated.
`qualification_admitted` is `false` in this open plan, which presents no reserved receipt.
Comet, motion, identity, clock and astrometry flags remain `false`.

| Quantity in this synthetic exercise | Rounded observed maximum | Limit |
|---|---|---|
| Formal centre spread, all variants | `0.002800` pixel | `0.5` pixel |
| Three-star RMS outside reference | `0.001543` pixel | `1.5` pixel |
| Two-control residual outside reference | `0.004238` pixel | `1.5` pixel |

These small numbers describe the open exercise and its assumptions; they do not measure physical Seestar precision.

![Five entirely synthetic stamps at E0: guide cross and admitted conditional-centre circle for F1, F2, F3, C1 and C2](../images/etoiles-prf-exemple-epoque-0.png)

**Read without the image.** All five first-frame profiles carry an admission circle around their conditional centre.
A yellow cross marks the supplied guide; a refused centre would be marked by a pink cross.
Shape and text carry state; colour supplements it.
Each stamp enlarges its pixels by nearest neighbour and sets its contrast separately.
A white area therefore does not establish saturation alone.
This image copies an executed synthetic rendering without modification; it is not a screenshot.

Creation takes about `2.964` seconds and measurement `17.511` seconds in the prepared environment.
Rounded durations depend on the machine and do not predict archive processing.
Estimated arrays use 48 MiB in this exercise; this is not measured peak memory.

### Find roles in the code

| File | Role to examine |
|---|---|
| [guided_stellar_prf.py](../../examples/guided_stellar_prf.py) | Fit profiles, retain nine variants and check registration |
| [measure_guided_stars.py](../../examples/measure_guided_stars.py) | Check evidence and copies, read frames and write progress and report |
| [validate_stellar_prf.py](../../examples/validate_stellar_prf.py) | Separate reserved generation, sealed predictions and comparison with answers |

## 7. Separate checked registration from a moving-object measurement

The five reference profiles and five current profiles must be admitted.
The historical rigid function uses only the three fitting correspondences.
Minimum triangle height remains 20 pixels.
The three-point RMS and every control residual must remain at most 1.5 pixel.
RMS summarises registration distances through their quadratic mean.
Formal registration covariance is not calculated in this step.
Individual covariances therefore do not constitute a complete transformation error budget.

![Stellar checks calculated on eight synthetic frames: E0 identity squares and admitted E1 through E7 circles below the 1.5-pixel limit](../images/etoiles-prf-exemple-controles.png)

**Read without the image.** Each epoch has two control residuals; `E0` uses squares for its identity by definition.
The seven other epochs have admitted circles; a cross would indicate refusal.
The maximum nonreference residual is about `0.004238` pixel, below the `1.5`-pixel limit.
Display caps values above 4 pixels; JSON retains exact values.
The report confirms two synthetic controls outside the triangle here, with a negative barycentric coefficient for each.
These coefficients locate a point relative to three vertices; a negative coefficient indicates extrapolation.
This figure renders the synthetic pathway, not a screenshot or evidence of motion.

The two controls remain separate and never refit the model.
All refusals and epochs remain retained, even when a comparison is unavailable.
This step produces no time trend, sky velocity or comet measurement.
Identities, UTC clock and absolute astrometry remain unconfirmed.

## 8. Separate the open exercise from the reserved benchmark

The public exercise serves development and reproduction; its results do not replace those of the reserved benchmark.
The reserved benchmark uses new scenes and independent subpixel integration, separate from the production PRF.
Specification, seeds, guides, roles and criteria are sealed before generation.
Complete predictions are then recorded and hashed before reading answers.
New real results remain prohibited if required reserved criteria fail.

Nominal cases require 120 recoveries out of 120, with maximum centre error at most 0.5 pixel.
The vector median bias norm must remain at most 0.15 pixel.
Recovery requires an admitted centre sufficiently close to its answer; a refusal counts as nonrecovery.
The 64 starless controls must give zero accepted centres.
The 21 nominal nonreference registrations must succeed; reference identity is excluded from that count.
These counts describe this benchmark, not a general archive false-positive rate.
Stress cases retain biases, admissions and refusals, without automatically extending the qualified domain.

### Find the benchmark’s generic commands

This reference describes the steps actually used, with example paths under `local/`.
The complete block was checked for syntax under PowerShell 7.6.9; it was not replayed after answers were read.
Historical commands ran under private monitors, using local paths retained outside Git.
This direct block does not reproduce those duration, resident-memory and Windows commit monitors.

Before rendering, provide at least `3.5` GiB free, meaning 3 GiB plus 512 MiB, and the required memory reserve.
Use a new destination, frozen sources and a prepared installation; keep the same PowerShell session.
Windows prerequisites and configuration paths must work before launch; no fresh Windows installation is demonstrated.
Integrated trials report an Astropy warning: `XDG_CONFIG_HOME` is not supported on Windows.
The prepared environment remains reused; these blocks do not replace a configuration check.
Retain interrupted folders; partial output must not be overwritten.
The steps below provide a reproducibility record; no validation rerun is authorised here on already revealed answers.

1. Seal the specification before producing arrays.

```powershell
$ErrorActionPreference = 'Stop'
$python = '.\.venv\Scripts\python.exe'
$base = 'local/etoiles-prf-reserve'
if (Test-Path -LiteralPath $base) { throw 'Output exists. / Sortie existante.' }
New-Item -ItemType Directory -Path $base -ErrorAction Stop | Out-Null
& $python examples/validate_stellar_prf.py --prepare-reserved --seal-only --output "$base/spec"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Seal failed. / Arret apres echec du sceau.' }
```

**Check.** `specification.json` and `specification-seal.json` are written in subfolder `spec/`.

2. Render arrays from the sealed specification.

```powershell
& $python examples/validate_stellar_prf.py --render-reserved "$base/spec/specification.json" --output "$base/rendered"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Render failed. / Arret apres echec du rendu.' }
```

**Check.** `rendered/manifest.json`, arrays and the answer file are created; do not open answers.

3. Predict nine batches sequentially without consulting their answers.

```powershell
$scenes = @('A1','A2','A3','S1','S2','S3','S4','S5','negatives')
foreach ($scene in $scenes) {
    & $python examples/validate_stellar_prf.py --predict "$base/rendered/manifest.json" --scene $scene --output "$base/predictions-$scene"
    $LASTEXITCODE
    if ($LASTEXITCODE -ne 0) { throw "Prediction failed: $scene / Prediction interrompue." }
}
```

**Check.** Every folder has `predictions.json` and `predictions-seal.json`.
The loop waits for each process before the next; it launches no parallel calculations.
During predictions, do not open `answers.json` or `specification.json` to select or correct a centre.

4. Compare after retaining all nine prediction files.

```powershell
$predictions = @($scenes | ForEach-Object { "$base/predictions-$_/predictions.json" })
& $python examples/validate_stellar_prf.py --compare "$base/rendered/manifest.json" --predictions $predictions --output "$base/comparison"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Stop: read comparison receipt. / Arret : lire le recu de comparaison.' }
```

**Check.** Folder `comparison/` retains `qualification-receipt.json` and `verdicts.json`.
Comparison also seals the complete prediction set before reading answers.
Code `0` means the stage completed with its required criteria; a complete prediction can retain refused profiles.
Code `2` retains refused qualification or an incomplete state; code `1` means refusal or a global error.
Any nonzero code stops these blocks; retain evidence and read the report before further action.
In the present verdict, comparison returns `2`; the block’s intentional stop retains the failed receipt.
A syntax error can also return `2` before any report; read `usage:`.

**Reserved state to record separately.** A first generation is interrupted after seven arrays from scene `A1`.
A 2 MiB allocation fails; its cause is not established at this checkpoint.
That interrupted rendering produced no predictions; no answers were opened.
That first trial and its evidence remain retained.

A sequential retry uses the same specification and generator, with unchanged criteria.
It completes rendering with code `0`, in about `288.788` seconds.
The 128 NPY arrays comprise 64 scene images and 64 starless controls.
NPY here is NumPy’s numerical-array format, read without `pickle`-serialised objects.
Maximum difference between independent 64×64 and 128×128 integrations is about `2.548e-5` per unit flux, below `1e-4`.
Successful rendering permits predictions; it does not constitute profile qualification.

All nine prediction batches are complete, recorded and sealed before opening answers for comparison.
Data and sources remain intact during those stages.
The final receipt retains `qualification_passed=false`.

### Read the reserved verdict

| Nominal scene | Recovered centres | Admitted nonreference registrations |
|---|---|---|
| A1 | `40/40` | `7/7` |
| A2 | `38/40` | `0/7` |
| A3 | `40/40` | `7/7` |
| Total | `118/120` | `14/21` |

Two `A2` profiles are refused; they count as nonrecoveries.
The refused `A2` reference blocks all seven dependent comparisons.
Maximum error among the 118 admitted nominal centres is about `0.045114` pixel, below `0.5` pixel.
The vector median bias norm, calculated from those admitted centres, is about `0.000151` pixel, below `0.15` pixel.
Those numbers do not compensate for two refusals; the criterion requires 120 recoveries out of 120.
Controls give zero admitted centres out of 64; this does not constitute a general false-positive rate.
Required blocking of `S5` inconsistencies and the refused `S4` reference is verified.

### Retain dangerous admissions too

In `S5`, two centres are admitted on the wrong star, about 20 pixels from the expected centre.
They concern `C2` at epoch `2` and `F2` at epoch `3`.
Their comparisons are refused; profile admission alone therefore does not establish the correct correspondence.
Other stress cases retain their biases, admissions and refusals without qualifying an additional domain.

**Authorised next step.** Retain this verdict and frozen sources, without tuning or rerunning the same reserved answers.
A future profile requires a separate contract; this profile will not run on real images.

## 9. Troubleshoot by symptom

| Symptom | Action and result to check |
|---|---|
| Existing destination | Retain the trial and choose a new name |
| Insufficient background for a parity | Read counts; do not invent pixels or modify guides |
| Refused primary | Read its cause; the eight unrun sensitivities remain explicit |
| High `RSS/degrees of freedom` | Retain refusal; this guard is not a calibrated χ² |
| Disagreeing parities | Retain every centre and the sensitivity refusal |
| Refused reference | Retain dependent comparisons as unavailable |
| Large control residuals | Retain refusal; controls do not correct registration |
| Saturated or nonfinite pixels | Read the mask; no replacement or interpolation occurs |
| Changed source or input | Retain all products as invalidated evidence |

**Short check.** Do zero `E0` residuals prove independent registration validation? Answer: no.
`E0` is the reference compared with itself; other epochs carry useful controls.

## 10. Find sources

SciPy Developers. (n.d.). *lsq_linear — SciPy v1.18.0 Manual* [API documentation]. Retrieved 13 December 2026, from [bounded linear calculation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.lsq_linear.html).

SciPy Developers. (n.d.). *least_squares — SciPy v1.18.0 Manual* [API documentation]. Retrieved 13 December 2026, from [nonlinear least squares](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html).

Astropy Developers. (n.d.). *mad_std — Astropy v8.0.3* [API documentation]. Retrieved 13 December 2026, from [MAD and Gaussian approximation](https://docs.astropy.org/en/stable/api/astropy.stats.mad_std.html).

Displayed page versions are explanatory references; the report retains locally used versions.
Criteria, variants and budgets come from the project protocol, not certification of those libraries.
The target remains WCAG 2.2 AA with reading criterion 3.1.5 AAA.
No beginner trial, global audit or formal ISO review is claimed.
