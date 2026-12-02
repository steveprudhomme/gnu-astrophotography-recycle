# Preparatory timing-qualification protocol

[Version française](../PROTOCOLE-QUALIFICATION-TEMPS.md).

**Status: proposed protocol; this batch performed no instrumental trial.** Local copies serve to prepare the dossier.
No acquisition, telescope action or consultation of the USB medium takes place.
A future campaign will need its own prior plan, characterized reference equipment and review of results.

![Conceptual diagram of the chain to characterize, from independent reference to FITS timestamp](../images/schema-qualification-temps.png)

*Diagram of a future trial, without measured instants or latency and without a screenshot.
Arrows indicate relationships to characterize, not an already validated chain. [SVG version](../images/schema-qualification-temps.svg).*

## 1. Fix the intended use before measuring

Describe the intended measurement: physical exposure start or end, a midpoint defined by an explicit model, or the recorded timestamp's relationship to that event.
Define time scale, units, required tolerance and what counts as failure before consulting results.
For a moving object, separate the timing contribution from the astrometric model's positional error.

**Hypothetical** sensitivity examples, with uniform motion and a timing offset of the stated size:

| Assumed speed (″/s) | Offset 1 s | Offset 0.1 s | Offset 0.01 s |
|---:|---:|---:|---:|
| 0.1 | 0.1″ | 0.01″ | 0.001″ |
| 1 | 1″ | 0.1″ | 0.01″ |
| 10 | 10″ | 1″ | 0.1″ |

These `v × Δt` products illustrate a planning model, without measured S50 performance or a universal threshold.
Choose an allowable angular budget and speed range before deriving a timing requirement.
Do not confuse maximum bound, standard deviation, bias and coverage interval.

## 2. Identify the applicable scope

Record model, private device identifier, explicitly verified firmware, application version, mount/acquisition mode, available durations, synchronization settings and trial date.
`PROGRAM` or a number in a header is insufficient to establish this whole chain.
Keep documentary sources and versions with an assessment of their exact applicability.

For older archives, gather contemporary evidence: recorded configuration, synchronization logs, external reference, firmware history and processing already applied.
If it is missing, mark historical applicability **not demonstrated**.
A result obtained today on a reconfigured device neither corrects nor retroactively certifies those files.

## 3. Define an independent reference

Choose a reference with a documented connection to the time scale and documented uncertainty.
Check the complete path: reference clock → electrical/optical event → recorded detection.
A time displayed by the application, or a phone sharing its synchronization, does not demonstrate independence.
Display, transmission and capture delays must be characterized.

A timed light device is a candidate method, to design and validate before use.
Independently record actual transition times and their uncertainty; do not equate a software command with optical emission.
Explain how observed transitions bound exposure start and end, and describe cadence ambiguities.
Equipment choice and device validation remain open. This document declares no setup ready to qualify a clock.

## 4. Preregister the acquisition plan

Baseline proposal to adapt, then freeze **before testing**: at least 30 repetitions per selected configuration, in blocks at the start, middle and end of a session covering the intended use duration.
Include exposure durations actually supported/used, restarts and relevant synchronization conditions.
Justify every departure without presenting this count as a certification standard.

Define quality criteria for the reference, saturation, transition detection, ambiguous associations and lost files.
Preserve failures and exclusions; do not select only favourable measurements.
Future real trials will have working copies and local outputs separate from originals.
Modifying an archive is not a qualification method.

## 5. Measure timing relationships

Connect each file to reference events.
Test “start”, “end”, “average” and “creation/recording” assumptions separately, without choosing a convention from date regularity alone.
Examine absolute offset, its evolution over time, scatter of differences and effective duration.

Document possible sensor-readout/sequencing effects and source positions in the image; do not assume unestablished sensor behaviour.
Distinguish exposure duration, elapsed time between observations and a stack's cumulative integration.
Keep raw values and every correction in a traceable derivative, never in original FITS files.

## 6. Build and review the uncertainty budget

For each contribution, state value/unit, origin, model/distribution, uncertainty type and sensitivity.
Include the reference, transition emission/detection, quantization, triggering, duration, drift and relevant dependencies.
Describe biases and corrections separately from random scatter.
Written timestamp granularity alone is not triggering uncertainty.

Propagation must account for significant covariances.
A simple combination in quadrature requires justified assumptions of no correlation.
Distinguish combined standard uncertainty from expanded uncertainty with a stated factor/coverage.
The [GUM, sections 5–6](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf) provides the metrological framework.
The project does not yet calculate this instrumental budget.

Evaluate validity limits by configuration, session duration, relevant temperature/conditions and synchronization quality.
A small mean residual or small scatter does not exclude a shared systematic offset.
Astrometric accuracy is not evidence of synchronization.

## 7. Decide separately for each use and period

Prepare a dossier with raw data, hashes, reference log, configuration, method, exclusions, reproducible analyses, budget and comparison with preregistered criteria.
Review must distinguish insufficient evidence, exploratory use and justified suitability for a precisely bounded use/configuration/period.
Acceptance by a scientific organization remains separate.

Applicability to older archives is a separate decision.
Without it, keep their times unqualified even if the new trial is satisfactory.
Do not produce scientific velocity, certified UTC mid-exposure time or a submission based only on the preparatory dossier.

## 8. Products available now

The [preparation contract](CONTRAT-PREUVES-TEMPS.md) describes `gar time-evidence`.
It produces collected declarations, their limits, an evidence template and a plan to complete.
The software does not take the completed template as input or issue automatic qualification.
Real evidence and reports remain private; public illustrations are conceptual or synthetic.

To move from protocol to a preparation that can be filled in, use the [operational campaign worksheet](CAMPAGNE-TEMPORELLE.md) and its five public templates.
They cover configuration, a reference to confirm, blocks, an empty log, budget and both reviews.
Copy them into `local/` before adding personal information.
Filling these files does not turn them into evidence read by `gar`.

Time-field distinctions draw on [FITS 4.0](https://fits.gsfc.nasa.gov/standard40/fits_standard40aa-le.pdf) and [Rots et al.](https://arxiv.org/abs/1409.7583).
The procedure, proposed repetition count and criteria to preregister are project preparation choices.
They are not a Seestar instrumental standard.
