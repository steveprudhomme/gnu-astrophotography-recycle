# Prepare five hypotheses for T1

[Version française](../PROTOCOLE-HYPOTHESES-T1.md).

**Historical context.** The status below describes S2D-12 preparation. The [later H1 outcome](DEPARTS-NUMERIQUES-T1.md) describes its separate synthetic execution. The initial JSON stays preserved without retrospective editing. The [later H2 profile](PROFILER-INFORMATION-CENTRE-T1.md) also has its own plan and outcome; it does not rewrite this preparation.

**Status: not executed (`not_executed`).** This page prepares comparisons; it reports no new experiment.
No synthetic or real astronomical data image was generated, opened or fitted for this preparation.
The [S2D-12 plan](../../ROADMAP.en.md#t1-s2d-12--prepare-testable-hypotheses-without-executing-them) precedes this document.
Its prior clarification fixes the H2 profiling procedure and the H4 factorial design.
The [JSON protocol](../protocols/t1-hypotheses.json) has schema `1.0` and the same status.
This descriptive document is neither a program nor permission to run the experiments.
The application version remains `0.17.0-alpha.16`, or `0.17.0a16` for the package.

The [guided introduction](PREPARER-HYPOTHESES-T1.md) first presents the ideas with a fictional diagram.
This page is the technical protocol reference.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages.
The supported age-10 goal is neither a verified school level nor a user test.

## 1. Define the question

A **hypothesis** proposes a possible mechanism and an observation that could contradict it.
A **negative control** checks expected behaviour without the perturbation under study.
A **positive control** checks that the procedure recognises a known difference.
A **nuisance parameter** is necessary for the model but differs from the centre being studied.
An **objective** measures disagreement between data and model; a smaller number does not guarantee a correct physical explanation.
An **interaction** means that one factor changes the effect of another factor.
An **indecisive** result means that the planned comparisons cannot distinguish the mechanisms.

Recorded refusals remain software decisions.
Explaining them does not establish why the instrument or field produced the observed values.
The five hypotheses can coexist.
Detailed real observations and available fields remain in a private note under ignored `local/`.
The public receives only the proposed mechanisms and this protocol's fictional numbers.

| ID | Proposed mechanism | Main comparison |
|---|---|---|
| H1 | The calculation depends on its internal start | Same problem, five centre starts |
| H2 | Different shapes or backgrounds permit nearby centres | Fixed centre, reoptimised nuisance parameters |
| H3 | The noise proxy governs a covariance branch | Same problem, three scalar noise factors |
| H4 | Pixel-removal effects depend on position and model | Cross mask and asymmetry factors; use paired comparisons |
| H5 | Geometry amplifies training-point errors | Coordinate perturbations, then one control alone |

## 2. Preserve sources and decisions

The following files are read as text and hashed, without importing their calculators.
Their SHA-256 hashes also appear in the JSON `source_pins` field.
A changed hash blocks comparison with this protocol.

| Source | File | SHA-256 |
|---|---|---|
| D7 | [Measurement by group](../../examples/guided_stellar_prf_by_parity.py) | `7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4` |
| D8 | [Registration by group](../../examples/register_stellar_parities.py) | `dbea9018f7572e6fd32a1ddd03bcabbfa7627a1791571e250c43712baacb4c7d` |
| D10 | [FITS adapter](../../examples/measure_stellar_parity_fits.py) | `ecbf42fda5ff3efa531c011c8ca3f22a0198c27177fe480f69ae80358f6d5d53` |
| D11 | [Refusal diagnosis](../../examples/diagnose_stellar_parity_refusals.py) | `a2b6ca4a7080546623a24cf84d0810121b91d51663e6dfc1486821c3393184bf` |

Provenance includes plan `ff23e9607b3853984b1fcc6285bac708ff5ad545` and clarification `a1895b7f40e7a7701267a77ea8bf759009790e34`.
An execution plan must later pin transitive sources, dependencies, inputs and expected outputs.
The two explicitly selected private reports can identify available fields; embedded paths must not be followed.
A missing value stays missing.

Guides, roles, aliases, reference E0, engines, thresholds and historical results stay unchanged.
Do not replace a star or reference after seeing results.
Do not select the best start to replace a production measurement.
Do not readmit an old measurement.
Each future diagnostic profile needs a distinct identifier and a new output directory.
No common centre or covariance between groups is created.
A constructed E0 identity is not an independent control.

Historical limits include centre uncertainty `0.5` pixel and sensitivity distance `0.5` pixel.
The weighted residual proxy keeps `5`, minimum peak over noise keeps `5`, and maximum condition keeps `1e8`.
The triangle keeps its minimum height of `20` pixels.
Training RMS and each control residual keep `1.5` pixels.
These limits explain the contracts here; they are not adjusted.

## 3. Fix numerical comparisons

Two consistency markers are proposed: centre distance `1e-3` pixel and relative objective difference `1e-6`.
They are neither historical admission limits nor instrumental precision.
Distance is Euclidean, within one group at a time.
Relative difference is `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
H1 and H2 compare weighted sums of squares at unchanged scalar noise.
H3 also compares the **raw** sum of squares: changing noise mechanically changes the weighted objective.

Record convergence, active bounds, centre, shape, coefficients, raw/weighted objective, rank, condition, covariance and valid count separately.
A missing covariance or failed fit never becomes zero.
Report numerical disagreement before interpretation.
A small objective alone establishes neither stellar identity, a correct physical model nor absolute precision.

## 4. Describe the future common bank

**No generation in this delivery.** The future bank has `72` images of `81×81` pixels.
Native coordinates are `x=column`, `y=row`, with indices `0` to `80`.
Background is `8000` ADU; ADU is the numerical signal unit here.
A separate formula using `erf` integrates the separable Gaussian, without calling the production PRF.
Both standard deviations equal the stated width; correlation is zero.
The flux coefficient applies to the group's integrated function, without an implicit factor-of-four correction.
Each pixel takes its native group's value, without assigning a physical colour.

| Factor | Fixed values |
|---|---|
| Centre phase `(x,y)` | `(40.25,40.75)`, `(40.65,40.10)` pixels |
| Width | `1.6`, `2.8` pixels |
| Flux coefficient per group | `80000`, `200000` ADU |
| Group 00/01/10/11 offsets `(x,y)` | `(-0.2,0.1)`, `(0.3,-0.2)`, `(0.1,0.4)`, `(-0.3,-0.1)` pixels |
| Noise | Independent normal per pixel, sigma `250` ADU |
| Realisations | `r=0..7`, plus one noiseless control per condition |
| Generator and seeds | PCG64; `2026121612+100*c+r` |

Conditions are ordered by phase, width, then flux: `c=4*p+2*w+f`, with indices `0/1`.
Thus eight conditions `c=0..7` each have eight noisy images and one noiseless image: `8×9=72`.
A noiseless image has no noise seed.
The guide is `floor(phase+0.5)` on each axis, before group offsets.
It stays unchanged within comparisons; each group's true position includes its offset.
Count every realisation, including refused profiles.
A paired comparison retains exactly the same noise, without a new draw.
This small domain tests possible mechanisms; it does not estimate Seestar performance.

## 5. H1 — Change only the internal start

**Question.** Does the same problem give different solutions from different calculation starts?
For all `72` images and four groups, prepare five internal centre starts:
`(0,0),(-1,0),(1,0),(0,-1),(0,1)` pixels around the guide.
This diagnostic concerns the primary variant; it replaces none of its historical states.
Initial width remains `3.5` pixels, with zero initial correlation, as in D7.
Guide, window, mask, pixels, proxy, bounds and solver settings stay fixed.
Moving the guide would be a different intervention: it could change selected pixels and background.

**Controls.** Noiseless model-compatible examples are negative controls, without presumed success.
A small set of **declared** objectives and centres, separate from pixels, must check classification of a known difference.
Fix the negative control to centres `(0,0)/(0,0)` and objectives `1/1`.
Fix the positive to centres `(0,0)/(0.01,0)` and objectives `1/2`.
This positive control checks the comparator; it does not show that the solver finds multiple minima.

**Possible support.** Converged solutions differ beyond both markers on identical data.
A start-dependent failure is another numerical signature, recorded separately.
**Contrary observation.** All finite converged starts agree within both markers.
This weakens H1 only within this grid; it does not prove a global minimum.
**Indecisive.** Different centres with equivalent objectives can also indicate H2.
Active bounds or failures prevent a direct claim of multiple local minima.
Retain all five results without selecting the best.

## 6. H2 — Profile the centre with free nuisance parameters

**Question.** Is the centre poorly constrained because shape and background compensate for its displacement?
Use only `c=0/7`, `r=0` and noiseless: four bases, four groups.
Conditions `c=0/7` are opposite corners: phase, width and flux change together, preventing separate attribution between these corners.
Main comparisons remain paired within each base.
Impose offsets `[-0.5,-0.25,0,0.25,0.5]²` pixels around the baseline fitted centre.
The grid has `25` cells per group, or `400` planned cells.
The grid origin is the baseline fitted centre, never selected after searching for a better profile.

At each cell, reoptimise x/y width, correlation, response, constant and two background slopes.
Use the same initial nuisance vector from the single baseline fit.
Keep baseline bounds, weights, linear projection and tolerances.
Do not initialise a cell from its neighbour.
A cell beyond centre bounds stays non-executable, without clipping it to a bound.
At zero offset, the objective must reproduce baseline within `1e-6`; otherwise stop interpretation.

Compare the actual profiled objective map with its local quadratic prediction.
For a valid covariance, the prediction must correctly remove residual inflation before comparison; inflated covariance is not raw information.
With `I=max(1,Q0/nu)` and centre covariance block `Cc`, predict `ΔQquadratic=I*transpose(δ)*inverse(Cc)*δ`.
This local approximation is not an equality required over the entire grid; retain discrepancies and the profile shape.
The `1e-6` marker checks zero-offset reproduction in particular, not universal quadratic validity.
Nuisance parameters are reoptimised in the profile; artificially fixing them would measure a different conditional precision.
Do not turn this grid into a confidence interval or cause probability.

**Controls.** Noiseless bases check model/profile consistency, without guaranteeing a quadratic shape at large offsets.
A declared quadratic objective with a broad coupled direction checks profiling algebra and classification.
Fix `Q(x,y,u)=1+(x-u)²+y²+0.01u²`: `u=x/1.01`, hence `Qprofile=1+(0.01/1.01)x²+y²`.
These expressions define an algebraic control; they report no executed fit.
**Possible support.** A broad reproducible direction agrees with centre–nuisance coupling in the conditional covariance.
**Contrary observation.** A narrow reproducible profile contradicts the reported large local uncertainty.
Inspect derivatives and numerical checks before a physical explanation.
**Indecisive.** Coarse grid, nonquadratic profile, bounds, missing Jacobian, unconverged nuisance solution or H1 disagreement.
Limited information alone does not establish weak light response.

## 7. H3 — Separate proxy and residual floor

**Question.** Does the scalar noise proxy increase formal covariance in the branch where it contributes?
D7 uses a single proxy `s` per group, held fixed between variants.
At fixed data, background median and optimum, let `J0` be the raw Jacobian, `S0` raw sum of squares, and `nu` degrees of freedom.
The weighted Jacobian is `J0/s`; the weighted sum of squares is `S0/s²`.
The D7 rule therefore gives:

```text
C = inverse(transpose(J0)*J0) * s² * max(1, S0/(s²*nu))
  = inverse(transpose(J0)*J0) * max(s², S0/nu)
```

This identity requires full rank, `nu>0`, a positive proxy and valid numerical checks.
It compares the same optimum and active-bound set; an active bound limits covariance interpretation.
Multiplying every weight by a constant does not change the optimum in exact arithmetic.
Numerical solver differences can still occur: also relate them to H1.

The branch `s²>S0/nu` depends on the proxy; `s²<=S0/nu` retains the residual floor.
In the second branch, lowering `s` does not reduce covariance.
A branch change must follow the piecewise formula, without inventing a linear trend.
First inspect recorded fields without replacing any decision.
The future comparison would use `[0.5,1,2]×proxy` on all bases and groups.
Background median, data and all other settings stay fixed.

**Controls.** A declared scalar example below the floor checks invariance.
A declared example above it checks covariance scaling with the proxy squared.
Fix scalar controls to `J0=1`, `nu=1`, `S0=4` and factors `[0.5,1,2]`.
A baseline proxy `1` predicts covariances `[4,4,4]`; proxy `8` predicts `[16,64,256]`.
These values are declared algebraic answers, not covariances measured from images.
**Possible support.** The proxy branch applies and predicted scaling appears without centre or raw-objective disagreement.
**Contrary observation.** All compared factors stay below the floor; lowering the proxy explains no covariance gain.
**Indecisive.** Invalid rank, bounds, changed optimum or missing fields.
The proxy is not calibrated physical noise; reducing a formal error alone never proves a better measurement.

## 8. H4 — Cross mask and asymmetry

**Question.** Does pixel removal affect the centre differently with pixel position and a known asymmetry?
Use the four bases `c=0/7`, `r=0` and noiseless.
Conditions `c=0/7` are opposite corners: phase, width and flux change together, preventing separate attribution between these corners.
Main comparisons remain paired within each base.
Cross the four M states with the two A states; each cell keeps all other factors identical.

| Factor | State | Intervention |
|---|---|---|
| Mask | M0 | No added anomaly |
| Mask | M1 | NaN at pixel `(43,40)` |
| Mask | M2 | `65000` ADU at pixel `(43,40)` |
| Mask | M3 | NaN at pixel `(47,44)` |
| Asymmetry | A0 | No added component |
| Asymmetry | A1 | Same-width Gaussian, coefficient `10%`, offset `(+2,0)` pixels |

Add A1 before the identical noise; then apply the named M pixel anomaly.
The main component and its centre stay unchanged.
Do not call this centre the “mixture centre”.
This design plans `4×8=32` images/cells, including four already counted M0/A0 bases and `28` additional derivatives.
Thus the `72` common bases do not become `32` bases; these are different counts.

In every cell, compare the native mask with one `3×3` dilation.
The full invalid mask includes nonfinite pixels and values `>=65000` ADU.
Dilation precedes parity selection: a neighbour in another group can remove a pixel from the studied group.
Keep noise proxy and background median fixed across the two masks within a cell, as in D7.
Record per-group counts and shapes; information loss can increase uncertainty without creating bias.

At fixed A, compare M1/M2 for invalid type, then M1/M3 for position with equal counts checked.
At fixed M, compare A0/A1 for the known model-mismatch effect.
Define mask vector `d(M,A)=dilated_centre-native_centre`.
Then compare `d(M,A1)-d(M,A0)`: this paired difference describes the prepared interaction.
It is neither a probability nor a statistical significance test.

**Controls.** M0/A0 is the negative baseline; M1 and M2 at the same location must be equivalent after exclusion.
This check requires identical selections and backgrounds; retain disagreement before interpretation.
Known single-pixel removal checks counts; A1 supplies known asymmetry without moving the main component.
**Possible support.** The mask effect depends on position or A beyond the numerical marker.
Effects already present at A0 show that information loss can suffice within this domain.
**Contrary observation.** Model-compatible controls remain stable in this domain; this does not exclude other masks or models.
**Indecisive.** Unequal counts, failed convergence, invalid covariance or effects compatible with multiple mechanisms.
A real `dilated_mask` refusal establishes neither saturation, stellar blending nor a physical PSF defect.
PSF means the apparent response shape for a point source.

## 9. H5 — Separate geometry and local control disagreement

**Question.** Can small training-point errors produce larger control errors?
This future comparison uses fictional coordinates only, without images.
Fix F=`(0,0),(100,0),(0,100)` and C=`(25,25),(150,100)` pixels.
Fix rotation `0.2` degree and translation `(1,-1)` pixels.
Use `reference=R*current+T`; thus construct `current=transpose(R)*(reference-T)`.
The three F points fit registration; the two C points never participate in fitting.
The first control is inside the triangle, the second outside, only in this fictional bank.

Perturb x or y of one current F point at a time: `[-0.1,-0.03,0,0.03,0.1]` pixel.
Keep references and controls fixed; retain every resulting vector, including repeated zero offsets.
In a separate family, shift one current C by `(1.6,0)` pixels, without perturbing F.
Repeat separately for each of the two controls.
Do not fit an affine transform to remove a control refusal.

**Controls.** Exact rigid registration without perturbation is negative: transformed coordinates and objective must agree within numerical markers.
The individually shifted control is positive: its residual remains `1.6` pixels, beyond the historical `1.5`-pixel limit.
Training on F must not absorb the control shift.
**Possible support.** F perturbation changes control vectors as this geometry predicts.
A stronger response outside the triangle can make the mechanism possible, without attributing it to real data.
**Contrary observation.** The fixed envelope cannot reproduce a specified discrepancy; this excludes only that envelope.
The `0.1`-pixel offsets are not an instrumental error interval.
**Indecisive.** Local control error, an incorrect declared correspondence or an inadequate rigid model can yield a compatible vector.
The extrapolation marker stays descriptive and adds no threshold.
Without independent truth, this bank confirms neither real identity nor rigidity.

## 10. Prepare gates and budgets before any experiment

The following steps are conditions for a **separate future lot**, not commands to execute now.

1. Publish an execution plan with sources, dependencies, inputs, products, complete order and predefined batches.

**Expected result.** G0: verifiable permission for that lot; no retrospective effect on historical sources.

2. Check available fields and H3 algebraic branches.

**Expected result.** G1: missing fields reported; no invented data or covariance.

3. Check independent generation, conventions and comparison controls.

**Expected result.** G2: controls permit interpretation; failure blocks it.

4. Examine H1, then permit compatible H2/H3/H4 interpretations.

**Expected result.** G3: five starts retained; disagreements resolved or explicit limits, without best-start substitution.

5. Examine H2/H4 and H5 with their own controls.

**Expected result.** G4: support, contrary observation or “indecisive in this domain” for each comparison.

6. Check preservation, completeness and confidentiality before a publishable conclusion.

**Expected result.** G5: every interruption or unrun case retains its reason, with intact hashes.

The provisional workload counts H1: `72×4×5=1440` primary cases; H2: `4×4×25=400` cells.
H3 plans `72×4×3=864` primary cases; H4 plans `32×4×2=256` mask cases.
H5 plans `3×2×5=30` training perturbations, one baseline registration and two individual control shifts: `33` cases.
The preregistered choice tests the two controls in turn, each alone; the six repeated zeros are not independent.
These numbers are neither successes nor additional images to generate today.
The future plan must also count controls, reusable baselines and complete D7 states needed for traceability.

Plan sequential calculations and an external guard for the real PID.
Limit each batch to `600` seconds; keep peak memory `<4` GiB, available RAM `>1` GiB and free disk `>3` GiB.
Seal small consecutive batches before execution, ordered by condition, realisation, group and intervention.
Do not choose batch sizes after reading scientific results.
Insufficient budget or interruption retains partial results and blocks a complete-study claim.
Check shared quota between stages; stop at the first safe point at `50%` remaining or slightly below, without artificial consumption.

## 11. Record what remains unknown

A future result can support a mechanism in this domain, contradict it, remain indecisive or identify a technical incident.
A smaller formal error alone does not establish a better measurement.
These comparisons provide no cause probability, reliability statistic or instrumental performance estimate.
An internal control does not become an absolute reference on the sky.
Real details, paths, coordinates, reports and new media stay private.
This protocol authorises no new FITS/NPY read, real-image experiment, USB access or astronomical query.
It obtains no UTC, physical orientation, colour, identity, WCS, absolute astrometry, photometry or motion qualification.
T1 and the general search remain open.
Preparation ends with a reviewable protocol, not an established cause or a correction.
