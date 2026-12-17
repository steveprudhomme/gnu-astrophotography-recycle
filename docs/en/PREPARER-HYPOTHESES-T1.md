# Prepare testable hypotheses for T1

[Version française](../PREPARER-HYPOTHESES-T1.md).

**Purpose.** Prepare comparisons before seeking an explanation for T1 refusals.
This step prepares a protocol; none of the planned experiments is executed here.
It generates no images and performs no fitting.
The application version remains `0.17.0-alpha.16`; its package equivalent remains `0.17.0a16`.
Document schema `1.0` is not a new software version.

The path is intended for a beginner, from age 10 with support.
An adult can read the commands with them, then ask them to explain the expected result in their own words.
The supported age goal and the lower secondary school reference remain separate.
No beginner trial, verified school level or accessibility conformity is claimed.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages.

**Conditions.** Use the public project documents, without observations, USB, a catalogue or an astronomical service.
Open PowerShell at the project root for the read operations in section 4 only.
Python and measurement tools are not required for these reads.
The [detailed protocol](PROTOCOLE-HYPOTHESES-T1.md) is the reference for grids, controls, gates and stops.
The [S2D-12 plan](../../ROADMAP.en.md#t1-s2d-12--prepare-testable-hypotheses-without-executing-them) sets the scope.

## 1. Separate three questions

| Question | What we can say | What still needs checking |
|---|---|---|
| What does the report contain? | A value, a decision and its reason are recorded. | An absent value stays absent, never zero. |
| Which rule explains the refusal? | The software applies its retained criteria. | This explanation does not establish a physical cause. |
| Which hypothesis should we compare? | A possible explanation predicts different results under a specific intervention. | A contrary or inconclusive result must also be planned. |

A hypothesis is a possible explanation that controls can test.
A control is a comparison case planned before the experiment.
A negative control must stay stable; a positive control must show the expected deliberate change.
An intervention changes one identified element while the others stay fixed.

**Entirely fictional paper example.** A card declares a length of `9 mm` and a rule limit of `7 mm`.
Its refusal explains a rule; it does not prove that the ruler was tilted.
That tilt would be a hypothesis, with a comparison to prepare before another reading.
An unchanged length would be a contrary result; an unreadable scale would make the comparison inconclusive.
These numbers are for learning only; they describe neither T1 nor a measurement performed here.

![Bilingual conceptual diagram: separate declared value, rule and hypothesis, then retain all three possible outcomes](../images/hypotheses-t1.svg)

**Read without the image.** The fictional card shows `9 mm`, with a fictional rule of `7 mm`.
Three boxes separate the declaration, the refusal rule and a hypothesis to examine.
The path then passes through a plan fixed before testing, with one intervention and controls.
The three planned outcomes are: compatible with the prediction, contrary, or inconclusive within the studied domain.
The last box says “prepared, not executed” for H1 to H5.
Arrows show an order of thought, without a measured result or an application screenshot.

## 2. Also predict contrary results

The five hypotheses can coexist.
The table presents mechanisms to compare on future controls, without assigning a cause to real observations.

| ID and question | Prepared comparison | Compatible observation | Contrary observation or limit |
|---|---|---|---|
| H1 — Does the numerical start influence the fit? | Change only the internal centre start; retain the guide, window, mask, weights and bounds. | Starts give different centres or objectives beyond the tolerances. | Agreement on this grid does not establish a unique optimum everywhere. |
| H2 — Do the data weakly constrain the centre? | Explore the centre while reoptimizing shape and background, called nuisance parameters. | Several centres have nearby objectives and low local curvature. | Clear curvature limits this hypothesis in this domain; unstable optimization makes the reading inconclusive. |
| H3 — Does the noise proxy change formal uncertainty? | First examine the algebraic branch, then plan a uniform proxy change. | Covariance follows the expected branch at a fixed optimum. | A residual floor can prevent its decrease; a displaced centre also requires an H1 review. |
| H4 — Do the mask or an asymmetric shape change the result? | Cross four mask states with two asymmetry states; compare one factor while holding the other fixed. | Each intervention has a reproducible effect within its own controls. | A shared effect does not separate the mechanisms; no instrumental defect is established. |
| H5 — Does geometry amplify an error at the control? | Perturb one reference component, then the control alone, on fictional coordinates. | Control vectors follow the predicted geometric perturbations. | A local or rigid-model disagreement can remain possible; no real cause is inferred. |

An objective measures the model-to-data difference under a calculation rule.
A fit seeks parameters that reduce this objective.
For H2, every cell starts from the same nuisance parameters as the baseline, without continuing from a neighbouring cell.
The profile at zero displacement must reproduce the baseline objective before any interpretation.
Here, covariance describes formal model uncertainty, without guaranteeing absolute uncertainty on the sky.
A proxy is an indicator; it does not replace instrumental qualification.

H3 uses a single scalar proxy per group, retained between historical variants.
A uniform weight change retains the optimum in exact arithmetic.
Below the residual floor, decreasing the proxy does not reduce covariance.
A smaller formal error alone therefore establishes no improvement.

For H4, `3×3` dilation applies to the whole native invalid mask, before parity selection.
It can remove neighbours belonging to another group.
This effect alone establishes neither saturation nor blended sources.
For H5, the extrapolation marker stays descriptive, without a new threshold.

## 3. Keep criteria separate

| Reference | Retained value | Use |
|---|---:|---|
| Formal centre uncertainty | `0.5 pixel` | Historical admission criterion |
| Sensitivity distance | `0.5 pixel` | Historical admission criterion |
| Weighted residual proxy | `5`, without pixel units | Historical admission criterion |
| Registration control residual | `1.5 pixel` | Historical admission criterion |
| Distance between compared centres | `1e-3 pixel` | Preparatory diagnostic tolerance |
| Relative objective difference | `1e-6`, dimensionless | Preparatory diagnostic tolerance |

Other historical criteria also stay intact.
The two diagnostic tolerances replace no admission criterion and have no instrumental scope.
Relative objective difference is `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
Every numerical disagreement must be reported before interpretation.
No best start will be selected to readmit an earlier refusal.
No star or reference will be replaced to obtain a favourable result.
No threshold will be tuned after reading the experiments.
A small grid establishes neither a cause probability nor statistical significance.

The future common bank plans `8` conditions and `8` noisy realizations per condition, plus one noiseless control per condition.
This gives `72` planned synthetic base images, each `81×81` pixels; none is created in this delivery.
H4 also plans `32` cells on four bases, including `28` additional derivatives; these counts do not all add to the bases.
Its four mask states are crossed with two asymmetry states; each paired comparison changes only one factor.
The target centre remains that of the main component, without replacing it with the total blend centre.
For H5, the prepared geometric envelope is a diagnostic, without an instrumental-error meaning.
PCG64 names the planned generator; its seed fixes a reproducible sequence.
The formula is `2026121612 + 100*c + r`, with `c=0..7` and `r=0..7`.
Details and subsets for each intervention remain in the detailed protocol and its JSON.
All future realizations must remain counted, including refusals and incidents.

## 4. Read the protocol without running an experiment

JSON is a text format that organizes values and lists.
The commands below read only `docs/protocols/t1-hypotheses.json`.
They follow no path contained in that document.
They generate no images and call no fitting calculator.

1. Load the public protocol.

```powershell
$protocole = Get-Content .\docs\protocols\t1-hypotheses.json -Raw | ConvertFrom-Json
```

**Check.** The command ends without a reading or JSON syntax error.
A successful read is not scientific validation of the protocol.

2. Read the status and versions.

```powershell
$protocole | Select-Object schema, schema_version, status, application_version, experiments_executed, synthetic_images_generated | ConvertTo-Json
```

**Check.** `schema` is `gar-t1-hypotheses-protocol` and `schema_version` is `1.0`.
`status` is `not_executed`; `application_version` is `0.17.0-alpha.16`.
`experiments_executed` is `false` and `synthetic_images_generated` is `0`.
These are declarations in the prepared protocol, not experiment results.

3. Read the five identifiers and their statuses.

```powershell
$protocole.hypotheses | Select-Object id, status | Format-Table -AutoSize
```

**Check.** The list contains exactly `H1`, `H2`, `H3`, `H4`, `H5`, all with `not_executed`.

4. Read the common bank and planned interventions.

```powershell
$protocole.common_bank | ConvertTo-Json -Depth 12
$protocole.hypotheses | ConvertTo-Json -Depth 20
$protocole.numerical_comparison | ConvertTo-Json -Depth 8
$protocole.execution_gates | ConvertTo-Json -Depth 12
```

**Check.** Separate the `72` planned base images from the generated-image counter of `0`.
The `28` additional H4 derivatives also remain ungenerated.
Compare interventions and their controls with the detailed protocol before any future, separately authorized execution.
A gate is a required condition before proceeding.
A missing field or different status requires an explanation; do not invent an expected value for it.

## 5. Stop when the comparison does not answer

| Document symptom | Useful action |
|---|---|
| File not found | Check the project root and exact path; do not search for a replacement observation. |
| JSON syntax error | Retain the message and report the unreadable document before any interpretation. |
| Unexpected identifier, status or value | Compare the revision with the published plan and request a protocol review. |
| Required control or field unavailable | Retain the absence and stop the corresponding interpretation. |
| Several hypotheses remain possible | Write “inconclusive within this domain”, with the observed limits. |

A future execution requires a separate work lot, with inputs and procedures fixed before results.
Historical engines, guides, roles, aliases, reference `E0`, scores and decisions stay preserved.
This preparation qualifies neither UTC, physical orientation, identity, motion nor an instrumental cause.
Real details stay private; public status is limited to preparation.
T1, the archive survey, photometry and submissions remain separate work.

**Short check.** Explaining a rule does not establish a cause.
A contrary control must remain visible.
`not_executed` means that no result from the prepared experiment is available.
If controls do not separate the mechanisms, the conclusion stays inconclusive within this domain.

## 6. Document checks performed on 16 December 2026

The PowerShell commands in section 4 were executed on the public protocol.
They find five identifiers not executed, `experiments_executed=false`, `synthetic_images_generated=0` and `72` planned bases.
The four command blocks are identical in French and English.
The ten local link targets in both guides exist, including both detailed protocols.
Both tutorials preserve their previous bytes exactly before the chapter 81 addition.

The SVG is well-formed XML, with a title, description and alternative text in both languages.
Its local Chrome render of `760×1280` pixels was visually inspected, without clipped text.
A local review page also arranges the image and its description in a `380`-pixel column.
The description retains its text size when the image shrinks.
The first narrow framing clipped the content; the explicit column corrected the review render.
Calculated text contrasts are `13.14:1` on the light background and `14.13:1` on white.
This check covers SVG colours, without a global audit.

Traces and renders remain in `local/s2d12-control/docs/`, without private observations.
These document checks are not scientific experiments, a GitHub reader review or a beginner trial.
The static figure has no interactive command; no reader keyboard trial is claimed.
