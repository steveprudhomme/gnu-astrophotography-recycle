# Prepare a limited comparison of internal starts

[Version française](../DEPARTS-REELS-LIMITES-T1.md).

**Purpose.** First check reproduction of a retained case, then compare five starts without choosing a winner.
This path accompanies `0.17.0-alpha.19`, package equivalent `0.17.0a19`.
The [S2D-15 plan](../../ROADMAP.en.md#t1-s2d-15--check-h1-on-two-preselected-real-primary-cases) defines a strictly limited exploratory real experiment.
It concerns two primary problems already designated from known blocks, without searching for replacements.
This known selection is neither a blind study nor a general performance estimate.
This public page offers only an entirely fictional workshop, with the same sequence of checks.
Section 3 describes the contractual workload; section 6 separates public results from the fictional workshop.

The path is intended for a beginner, from age 10 with support.
An adult can explain the diagram before reading the commands.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Use PowerShell at the project root, with the specified `.venv` interpreter and sealed environment.
The separate tool `examples/probe_real_stellar_starts.py` creates no `gar` command.
The commands below create and use only `demo.fit`, its fictional receipt and fictional plan.
They provide no real observation path, coordinate or result.
No USB access, catalogue, additional observation copy or D: write is required.

## 1. Reproduce before comparing

The [five-start guide](DEPARTS-NUMERIQUES-T1.md) explains the difference between guide and internal start.
The guide selects a pixel window; the start gives the calculation its initial value.
The guide, pixels, native mask, weights, noise proxy, bounds and solver stay fixed.
The five starts are `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` and `(0,1)` pixels, in this order.

Before interpreting their differences, three results must reproduce the same case:

1. The diagnostic clone with start `(0,0)`.
2. A direct call to parent calculation D7.
3. The complete case recorded in the retained receipt.

A clone is a controlled copy of a calculation function.
The H14 method changes only the two initial centre constants within the syntax tree of `_fit_case`.
After restoring those constants, this whole tree must match the parent, excluding text positions.
Parameters stay `primary`, radius `12`, planar background; other initialization components stay identical.
Sources and shared objects are not modified.

Equivalence covers complete results, without removing an inconvenient field.
Structures, reasons, statuses and integer counts must be identical.
Finite numbers follow `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
A disagreement blocks all interpretation, retaining differences and cases not executed.
A refused measurement stays refused, even when it converges and can be compared.

![Entirely fictional diagram: two problems, full zero-parent-receipt check, five starts and twenty planned pairs](../images/departs-reels-limites-t1.svg)

**Read without the image.** The workshop creates a fictional FITS of `96×98` pixels, without a real observation.
Two fictional problems use native groups `00` and `11`.
The gate compares the zero clone, direct parent and complete fictional receipt.
Each problem retains its five starts; the probe plans ten clones, two direct controls and twenty pairs.
A reproduction failure stops interpretation; no winner or mean centre is selected.
Boxes show a checking order, without a measured result or application screenshot.

## 2. Keep reading and provenance explicit

FITS is a scientific image format; the reader starts with its descriptor, without pixels.
The descriptor specifies dimensions and numerical format, among other fields.
Unchanged reader S1 checks limits, then retains the complete native array.
`BSCALE/BZERO` are value-conversion factors; they must be applied only once.
Dimensions and descriptor must remain identical after decoding.
Global coordinates stay `x=column`, `y=row`, without resetting the origin for parity.
D7 uses its cutout around the same guide, without changing this global reference frame.
No flip, demosaicing, resampling, colour conversion or PNG view intervenes in this reading.

Plan, receipt and FITS fingerprints are checked before and after.
A SHA-256 fingerprint identifies file bytes; it gives them no scientific quality.
The plan explicitly names its only inputs; no other embedded path is followed.
Inaccessible copy, different fingerprint, missing field or ambiguous case: stop, without substitution.

The current profile pins sources and actually loaded modules, with their effective `__file__` location.
A module loaded from another copy is not accepted.
Historical functional sources must match recorded fingerprints.
For `gar.__init__`, only a `__version__` literal difference can be explained by comparing fingerprints in memory.
No normalized file is written or executed; no historical source is corrected to pass the check.
Additional current imports are pinned, with the absence of an old fingerprint made explicit.

This current diagnostic profile does not requalify any old S1, D9 or D10 receipt.
Global D10 gates are neither called, bypassed nor replaced.
An explicitly accepted provenance difference does not erase the old receipt’s limits.

## 3. Fix the public workshop and its workload

| Fixed fictional item | Value |
|---|---|
| FITS dimensions | `96×98` pixels |
| Phase | `(48.2,48.4)` pixels |
| Gaussian width | sigma `2.1 pixels` |
| Coefficient / background | `200000 / 8000 ADU` |
| Added noise | None |
| Group `00/01/10/11` offsets | `(-0.1,0.2)`, `(0.2,-0.1)`, `(0.15,0.05)`, `(-0.2,-0.15)` pixels |
| Selected groups / guide | `00/11` / `(48,48)` pixels |

ADU is the unit of numerical values; here, phase describes the fictional centre before group offsets.
The independent H14 `erf` generator uses none of the earlier `72` reserved bases.
The demo creates an explicit two-case receipt, after two direct D7 calls and one fictional decode.
This receipt is not a fake D10 ledger of `800` measurements.

| Planned workload | Fictional demo | Probe of a limited plan |
|---|---:|---:|
| Primary problems | `2` | `2` |
| Fits through clones | `0` | `10` |
| Direct D7 calls | `2` | `2` |
| Total fits | `2` | `12` |
| Native decodes | `1` | `1` |
| Compared pairs | None | `20` |

The two demo calls are not included in the probe’s twelve fits.
The probe retains ten pairs per problem, without another sensitivity, dilated mask, profile or registration.
No `R/T`, association, candidate or large processing is produced.
These workloads describe the contract, without publishing an observed real count.

## 4. Reproduce only the fictional workshop

**Additional conditions.** Publish and seal code before execution.
Reproduce this workshop from a clean copy of commit `6c117c0b2daa89686e81372cc9b2dcd6710d0f18`, canonical version `0.17.0-alpha.19`.
The version check refuses this frozen recipe when combined with newer application metadata.
Fixed versions are Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` and Pillow `13.0.0`.
Libraries, interpreter, numerical configuration and pinned sources form part of the evidence.
Choose two new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.

Each phase stays sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB, more than `1` GiB available and more than `3` GiB free on C:.
Commands do not replace this external monitoring.
The three variables below request one calculation thread; this request does not guarantee its application.

1. Create the fictional demo in a new output.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py demo local/departs-limites-demo/fixture
$LASTEXITCODE
```

**Check.** A complete demo returns `0` and writes `demo.fit`, `synthetic-receipt.json` and `plan.json`.
The plan designates only these fictional inputs.

2. Calculate the fingerprint of the only fictional plan to use.

```powershell
$empreinte = (Get-FileHash .\local\departs-limites-demo\fixture\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** The fingerprint contains `64` hexadecimal characters linked to the plan bytes.
Do not replace this plan with a real observation plan when following this public exercise.

3. Compare starts from the fictional plan.

```powershell
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py probe local/departs-limites-demo/fixture/plan.json --expected-plan-sha $empreinte --output local/departs-limites-demo/probe
$LASTEXITCODE
```

**Check.** A complete probe returns `0` and writes `probe.json`, bilingual `report.md`, `starts.svg` and `progress.jsonl`.
Code `0` indicates a complete ledger, without global scientific qualification.
Code `2` signals an incident or incomplete product; retain messages, possible `failure.json` and partial products.

4. Read fictional counts and reproduction gates.

```powershell
$probe = Get-Content .\local\departs-limites-demo\probe\probe.json -Raw | ConvertFrom-Json
$probe | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, historical_decisions_changed, best_start_selected, mean_centre_computed, old_receipts_requalified, D10_gates_invoked, D10_gates_bypassed | ConvertTo-Json
$probe.counts | ConvertTo-Json -Depth 8
$probe.reproduction | ConvertTo-Json -Depth 12
Get-Content .\local\departs-limites-demo\probe\report.md
```

**Check.** The expected schema is `gar-real-stellar-start-probe-1`, including for the fictional probe.
`reproduction.all_zero_direct_historical_match` must be `true` before any interpretation.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` and `D10_gates_bypassed` remain `false`.
An absent field stays absent, never zero.

## 5. Limit the conclusion

Pairs compare Euclidean centre distance with `1e-3 pixel` and `weighted_rss` with `1e-6` relative.
Relative difference is `abs(a-b)/max(1,abs(a),abs(b))`; equality at a tolerance stays within agreement.
These diagnostic markers replace no historical admission threshold.
Convergence, bounds, refusals, covariance and missing fields stay separate from start differences.
All comparable cases stay retained, including refused but converged cases.

Agreement would weaken H1 only within the tested domain, without establishing H2 or a physical cause.
Disagreement can coexist with other mechanisms and remain inconclusive.
No best start, mean centre, readmission, global optimum, instrumental precision, identity or motion is inferred.
The real experiment has no absolute true centre; no distance to real truth or cause probability is produced.
Real positions, descriptors, results and media stay private; their public status stays generic.

| Symptom | Useful action |
|---|---|
| Different source, module, copy or fingerprint | Stop; retain the difference, without seeking a replacement. |
| Ambiguous guide or reference | Refuse selection; do not add a spare guide. |
| Different descriptor or dimensions after decoding | Retain the incident and stop interpretation. |
| Nonequivalent zero clone, parent and receipt | Retain results, differences and unexecuted cases; do not interpret H1. |
| Existing output, time exceeded or incomplete product | Retain earlier products and the incident; use only an authorized new output. |

No tuning is allowed after the real experiment begins.
Historical engines, scores and decisions remain preserved; the rest of T1 and the archive survey await their gates.

**Short check.** An old receipt is not requalified by this new diagnostic.
A version explained in memory does not become a modified source.
Agreement between starts does not establish a physical cause.

## 6. Public results of the fictional workshop

Executions use freeze `6c117c0`, with historical sources and engines retained.
All `33` targeted tests pass on the first run, with no skipped check.
The fictional demo and probe are complete and return `0`, after sequential phases.
The demo performs two direct calls and one fictional decode; its calls are not counted within the probe.

| Item observed in the fictional probe | Count |
|---|---:|
| Fits through clones / direct controls | `10 / 2` |
| Total fits | `12` |
| Problems / pairs | `2 / 20` |
| Native decodes / decode attempts | `1 / 1` |
| Pairs in agreement | `20` |
| Each of the six other pair categories | `0` |
| Clone-case decisions: accepted / refused | `10 / 0` |
| Pairs with active bounds / limited interpretation | `0 / 0` |

Both full zero-clone/direct-parent/fictional-receipt gates are satisfied.
Internal review confirmed these counts and both complete gates, without repeating fits.
`reproduction.all_zero_direct_historical_match`, `complete`, `products_valid`, `sources_unchanged` and `inputs_unchanged` are `true`.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` and `D10_gates_bypassed` are `false`.
These counts concern only the new fictional workshop; they are not a success rate on real observations.
They establish neither H2, physical cause, precision, identity nor motion.

**Public status of the limited real experiment: complete.** Its evidence, data and detailed results stay private.
This status describes technical completeness, without requalifying old receipts.
It qualifies neither a UTC clock, identity, motion nor instrumental precision.

PowerShell reads of fictional outputs were checked, without rerunning calculations.
The previous `83` chapters are retained byte for byte; all four PowerShell blocks are identical across all four supports.
All ten local guide targets exist; S2D-15 anchors match their headings.
The SVG is well-formed XML; its local `760×1230`-pixel and `380`-pixel-column renders were inspected.
Text is not clipped; the description retains its size when the image shrinks.
Text contrasts are `13.14:1` on the light background and `14.13:1` on white.
Document evidence stays in `local/s2d15-control/docs/`.
This review is not a GitHub reader keyboard trial, global accessibility audit or beginner trial.
