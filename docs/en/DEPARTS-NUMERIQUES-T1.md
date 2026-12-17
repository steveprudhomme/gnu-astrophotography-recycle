# Compare five numerical starts on a synthetic bank

[Version française](../DEPARTS-NUMERIQUES-T1.md).

**Purpose.** Compare five internal starts of the same calculation, retaining all their results.
This path accompanies `0.17.0-alpha.18`, package equivalent `0.17.0a18`.
This step examines H1 from the [prepared protocol](PROTOCOLE-HYPOTHESES-T1.md#5-h1--change-only-the-internal-start).
The [S2D-14 plan](../../ROADMAP.en.md#t1-s2d-14--compare-internal-starts-on-an-independent-synthetic-bank) fixes the domain and stops.
Section 3 describes the planned workload; section 7 separates the results actually observed.

The path is intended for a beginner, from age 10 with support.
An adult can explain the diagram before reading the commands.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Use PowerShell at the project root, with the specified `.venv` interpreter and sealed environment.
The separate tool `examples/probe_stellar_start_points.py` creates no `gar` command.
The exercise uses only synthetic NPY images; NPY is a numerical-array format.
No real observation, FITS, USB or astronomical request is required.
Archives, historical engines, thresholds and results stay preserved.

## 1. Change a start without moving the guide

A fit seeks parameters that reduce the difference between a model and data.
Its internal start is an initial value given to the calculation before this search.
The guide remains the fixed reference used to select the same data window.
Changing the start moves neither this guide nor the pixels within that window.

Imagine five people starting a search at five places on the same map.
We retain all five answers, even if they differ or some people do not finish.
This comparison does not establish that they found the best place on the whole map.

The five internal offsets are `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` and `(0,1)` pixels, in this order.
The guide, window, mask, retained pixels, weights, noise proxy, median, bounds, initial shape and solver stay fixed.
The solver is the numerical method that seeks parameters.
A bound is a limit imposed on a parameter.
A mask indicates excluded pixels.

![Bilingual conceptual diagram: a fixed guide, five internal starts, five retained results and ten compared pairs](../images/departs-numeriques-t1.svg)

**Read without the image.** The guide and data occupy the same fixed box.
Five cards show offsets `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` and `(0,1)` pixels.
All five results remain available; all ten unordered pairs are compared.
Agreement, disagreement, failure and bound limits stay separate.
The diagram contains no observation, application screenshot, measured centre or selected result.

## 2. Control the code change

Parent calculation D7 and its PRF adapter are pinned by their fingerprints.
D7 names a retained historical calculation; the PRF describes the response of a light point within pixels.
A SHA-256 fingerprint identifies file bytes, without giving them scientific quality.
The tool builds a diagnostic clone of `_fit_case` from its syntax tree.
This tree represents code structure independently of its presentation.

One initial assignment with five components is expected.
Only the two initial centre constants change from `0.0` to the planned offset.
The other three components remain identical.
After restoring both constants, the entire tree must match the parent, excluding text positions.
Each clone uses a separate copy of the global dictionary; no shared object may be modified.
The parent, its parameters, sources and arrays are checked before and after.
A disagreement stops interpretation.

Direct controls also call parent D7 for `c=0`, then `7`, realization `r=0`, then noiseless, and four groups.
These `16` results are compared with the already retained zero-start results, without another clone call.
Structures, statuses, reasons and integer counts must match exactly.
Finite numbers use `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
An inconsistent direct control blocks its batch and later batches, with reasons retained.

## 3. Plan the bank and count the work

The generator uses separable Gaussian integrals with `math.erf`, independently of the production PRF.
The design is public and known; this path is not a blind study.
Separating answers prevents their use during predictions.
It does not turn a known plan into a blind experiment or instrumental qualification.

| Fixed item | Value |
|---|---|
| Synthetic bases | `72`, float64 arrays of `81×81` pixels |
| Background | `8000 ADU` |
| Centre phases | `(40.25,40.75)` and `(40.65,40.10)` pixels |
| Widths | `1.6` and `2.8` pixels |
| Coefficients per group | `80000` and `200000 ADU`, without an added factor of four |
| Group `00/01/10/11` offsets | `(-0.2,0.1)`, `(0.3,-0.2)`, `(0.1,0.4)`, `(-0.3,-0.1)` pixels |
| Normal noise | sigma `250 ADU` |
| Condition order | `c=4*p+2*w+f`, indices `p,w,f` from `0` to `1` |
| PCG64 seeds | `2026121612+100*c+r`, with `c=0..7`, `r=0..7` |
| Guide | `floor(phase+0.5)`, before group offsets |

ADU is the unit of numerical image values; `floor` takes the lower integer.
Each condition has eight noisy realizations, then one noiseless control.
The true centre belongs to each group; it is not a common centre across groups.
No H4 derivative is added to these bases.

| Planned work | Count |
|---|---:|
| Batches, order `c=0..7` | `8` |
| Problems, one base and one group | `72×4 = 288` |
| Primary fits per batch | `9×4×5 = 180` |
| Primary fits through clones | `1440` |
| Direct parent controls | `16` |
| Total reserved fits | `1456` |
| Pairs per problem | `10` |
| Total pairs | `2880` |

These are primary cases, without the five variants of a complete D7 profile.
Every base, start and pair must remain counted.
Targeted synthetic tests and comparator controls stay separate from this reserved workload.

## 4. Prepare, predict, seal, then compare

**Additional conditions.** Publish code and seal the environment before the first reserved batch.
Fixed versions are Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Photutils `3.1.1` and Astropy `7.2.0`.
Fingerprints of the interpreter and distribution executables, plus the BLAS configuration, form part of the evidence.
BLAS supplies low-level numerical calculations.
Requesting one computation thread through an environment variable does not guarantee its application.

Choose new outputs under `local/`, without symbolic links or reparse points.
Retain previous outputs and fixed sources throughout the eight batches.
Each phase is sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB, more than `1` GiB available and more than `3` GiB free on C:.
The commands below do not replace this external monitoring.

1. Prepare the synthetic bank in a new output.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and creates `manifest.json`, `generation.json`, `truth.json` and `72` files `images/*.npy`.
The manifest describes inputs; `truth.json` retains answers separately.
Do not open or hash truth during predictions.
Its declared fingerprint is sufficient before results are sealed.

2. Predict all eight batches in their fixed order.

```powershell
foreach ($condition in 0..7) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**Check.** Each complete batch creates `predictions.json`, `prediction-seal.json` and `progress.jsonl`, then returns `0`.
The seal links prediction content to its fingerprint before answer access.
Each batch reads only the manifest and its nine explicitly chosen NPY files, without reading or hashing truth.
Code `2` or an interruption stops the sequence; retain messages and partial products.

3. Compare all eight sealed predictions before interpreting answers.

```powershell
$predictions = @(0..7 | ForEach-Object { "local/departs-numeriques/predict-$_" })
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py compare local/departs-numeriques/bank --predictions $predictions --output local/departs-numeriques/comparison
$LASTEXITCODE
```

**Check.** The comparator checks all eight seals before opening truth.
A complete comparison returns `0` and creates `comparison.json`, bilingual `report.md` and `starts.svg`.
Code `0` means a technically complete ledger; H1 can remain inconclusive.

4. Read comparison counts and limits.

```powershell
$comparaison = Get-Content .\local\departs-numeriques\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, truth_opened, truth_opened_after_eight_verified_seals, native_modules_imported_by_compare, blind_study, best_start_selected, mean_centre_computed, historical_decisions_changed, instrumental_precision_qualified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 8
$comparaison.comparator_controls | Select-Object control_id, expected_categories, observed_categories, answers_match, solver_called | ConvertTo-Json -Depth 8
$comparaison.problems | Select-Object -First 1 | ConvertTo-Json -Depth 12
Get-Content .\local\departs-numeriques\comparison\report.md
```

**Check.** The expected schema is `gar-stellar-start-comparison-1`.
`blind_study`, `best_start_selected`, `mean_centre_computed` and `historical_decisions_changed` remain `false`.
An absent field stays absent, never zero.
The bank schema is `gar-stellar-start-bank-1`; the prediction schema is `gar-stellar-start-prediction-1`.

## 5. Interpret pairs without selecting an answer

Centres use Euclidean distance, with a `1e-3 pixel` tolerance.
Objectives use `weighted_rss`, with relative difference `abs(a-b)/max(1,abs(a),abs(b))` and tolerance `1e-6`.
Equality at a tolerance stays within agreement.
The `RSS/nu` ratio does not replace this objective.
These diagnostic tolerances change no historical admission threshold.

| Exact label | Reading |
|---|---|
| `agreement` | Centre and objective are within tolerances. |
| `centre_and_objective_disagreement` | Centre and objective differ beyond tolerances. |
| `equivalent_objective_different_centres` | The objective remains equivalent, with different centres. |
| `centre_equivalent_objective_disagreement` | Centres are equivalent, with different objectives. |
| `start_dependent_failure` | Convergence fails for one of the two starts. |
| `both_failed` | Both starts fail; their centre difference is not interpreted. |
| `missing_fields` | Required fields are missing; no value is invented. |

`active_bounds_present` stays separate from these categories.
An active bound, failure or mixed pattern can limit interpretation and leave H1 inconclusive.
A converged but refused result stays compared when its required fields are present.
Its historical refusal remains retained, without readmission.

The negative control declares five centres `(0,0)` and five objectives `1`.
The positive control declares four centres `(0,0)`, one centre `(0.01,0)`, four objectives `1` and one objective `2`.
These controls cover all ten pairs and check classification; they do not demonstrate several solver minima.

Distances to truth are descriptive, for each start separately, without a new admission threshold.
No best start, mean centre, global optimum, uniqueness, probability or instrumental precision is inferred.
Agreement on this grid qualifies no real image, identity, orientation, clock or motion.
H2, experimental H3, H4 and H5 remain separate work; T1 and the archive survey stay open.

## 6. Retain incidents

| Symptom | Useful action |
|---|---|
| Modified source, array or parent | Stop interpretation; retain the difference. |
| Inconsistent direct control | Retain reasons and stop this batch, then later batches. |
| Missing or different seal | Refuse comparison before reading truth. |
| Time exceeded, interruption or incomplete product | Retain code `2`, messages and partial products. |
| Output already exists | Choose another new output; do not delete the previous one. |
| Missing fields, bounds or failures | Retain states and limits; do not select a favourable result. |

Any technical correction after reserved execution begins requires a documented incident, a new freeze and explicit limits.
Answers never guide changes to parameters, selection or thresholds.

**Short check.** Five starts produce ten pairs, without naming a winner.
A refused result does not become admitted because another start looks better.
Local agreement does not establish a global optimum.

## 7. Results observed on the synthetic bank

Freeze `7c241e5` was published before preparation and reserved predictions.
An initial test run gave `31` passes and one failure.
The test expected zero-count categories to be omitted; only this expectation was corrected, without modifying the program.
After publication, all `32` targeted tests pass, with no skipped check.

Preparation created `72` synthetic NPY files, with code `0`.
All eight sequential predictions and the final comparison return `0`.
All `16` direct controls match the parent under the fixed criterion.
All eight predictions were sealed before truth was opened.

| Item observed in `comparison.json` | Count |
|---|---:|
| Primary fits through clones | `1440` |
| Direct parent controls | `16` |
| Problems | `288` |
| Compared pairs | `2880` |
| Pairs in agreement | `2880` |
| Each of the six other pair categories | `0` |
| Primary-case decisions: accepted / refused | `1425 / 15` |
| Pairs with active bounds / limited interpretation | `0 / 0` |
| Maximum centre difference within a pair | approximately `1.25959639e-4 pixel` |
| Maximum relative objective difference within a pair | approximately `1.52839404e-9` |

Internal review confirmed these counts and all `16` controls, without repeating fits.
The `15` refusals remain retained among compared cases; agreement does not readmit them.
All carry `weak_valid_pixel_peak_in_parity`, meaning a valid peak too low under the group criterion.
All `1440` cases converge, with rank `9` and covariance present; these observations do not qualify absolute precision.
Declared comparator controls recover their categories, with `answers_match=true` and `solver_called=false`.
The negative gives ten agreements; the positive gives six agreements and four centre-and-objective disagreements.
These controls verify the comparator, not several solver minima.

`complete`, `products_valid`, `sources_unchanged` and `inputs_unchanged` are `true` at the final integrity check.
`truth_opened_after_eight_verified_seals` is `true` and `native_modules_imported_by_compare` is `false`.
The comparator uses the standard library; native numerical calculations remain limited to tests, preparation and predictions.
`blind_study`, `best_start_selected`, `mean_centre_computed`, `historical_decisions_changed` and `instrumental_precision_qualified` are `false`.

These agreements weaken H1 within this synthetic grid, for these five starts and the fixed tolerances.
They do not refute H1 in another domain or explain real T1 blocks.
They establish neither a global optimum, uniqueness, instrumental precision nor a physical cause.

**Descriptive distance.** For `c0-r0/parity_00`, start `(0,0)` is approximately `0.186355 pixel` from the synthetic true centre.
The recorded maximum across all `1440` primary cases, accepted or refused, is approximately `0.778286 pixel`.
This distance to truth is not the formal uncertainty used for admission.
This recorded distance illustrates a different question from agreement between starts; it adds no threshold or precision qualification.

PowerShell reads of synthetic outputs were checked, without rerunning calculations.
The previous `82` chapters are retained byte for byte; all four PowerShell blocks are identical across all four supports.
All ten local guide targets exist; H1 and S2D-14 anchors match their headings.
The SVG is well-formed XML; its local `760×1160`-pixel and `380`-pixel-column renders were inspected.
Text is not clipped; the description retains its size when the image shrinks.
Text contrasts are `13.14:1` on the light background and `14.13:1` on white.
Evidence stays in `local/s2d14-control/docs/`.
This document review is not a GitHub reader keyboard trial, global accessibility audit or beginner trial.
