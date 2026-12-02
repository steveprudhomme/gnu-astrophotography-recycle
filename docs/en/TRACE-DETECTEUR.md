# Look at the detector's internal decisions

[Version française](../TRACE-DETECTEUR.md).

The [previous diagnosis](DIAGNOSTIC-MANQUES.md) found where support was already missing: 17 artificial additions on the real background had a nearby point in only zero to four images, instead of the five required. It did not examine pixels or distinguish the detector's internal criteria. This new recipe **replays the unchanged detector to trace its decisions**; it searches for no new trajectory and replaces no candidate.

Plan [**`08219f0`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/08219f018968d05479248fab4277144f8c93d45a), including the three-agent mandate, was committed and published before coding. The coordinator brings together diagnosis, verification and teaching material, in distinct files. Their review is internal: it is not independent scientific qualification.

## Understand from age 10

Imagine an inspector examining a photo without knowing where we drew our point. It first proposes small bright peaks, the **raw maxima**. It then calculates a centre and numbers describing their shape. **Sharpness** describes how much the peak stands out from its neighbourhood; **roundness** describes its symmetry under this program's rules. A number that cannot be calculated remains unknown. Finally, the project keeps centres far enough from edges.

![Detector gates, conceptual diagram without real observations](../images/exemple-trace-portes.svg)

*Conceptual diagram: neither a screenshot nor an observation. Numerical tests remain those of the existing detector; we add a notebook, not new rules.*

This notebook must recover the detector's same final list and, on existing caches, the same list recorded by the pilot. Otherwise, the operation stops: we do not fabricate an explanation from a different result.

## What the trace measures

The recipe preserves the nonfinite or saturated pixel mask, robust background and noise calculation, input threshold of five times that noise, FWHM of three reduced pixels and separation of five reduced pixels, and other parameters already used. DAOStarFinder's internal effective threshold is also recorded: it must not be confused with a source's pixel peak. Default shape criteria of **Photutils 3.1.1** remain unchanged. The final margin remains eight reduced pixels; the limit of 500 points remains an explicit rejection.

The raw list comes from maxima proposed by this library without supplying answer positions. Values and cumulative rejections are preserved: nonfinite values, centre outside the image, sharpness, roundness measures and project margin. Use of an internal interface is isolated and tied to the version and hashes of installed sources; it does not claim to work silently with another version.

We then compare these traces with known added positions. The small radius stays **1.5 native pixels**, context stays **3 native pixels**. Conversion from reduced to native coordinates remains `2*x + 0,5`. This means twice the reduced coordinate plus half a native pixel. A raw-maximum seed and its calculated centre are different positions; their distances are preserved separately. A shifted centre does not automatically become the sought addition.

| Recorded finding | What it permits us to say |
|---|---|
| No nearby raw maximum | No proposed peak is nearby under this radius; its cause is not established. |
| Nonfinite values | An internal measurement fails the numerical check. |
| Shape rejected | One or more sharpness or roundness criteria fail. |
| Margin rejected | The centre is too close to an edge under the project's final rule. |
| Nearby retained point | A point passes gates near the addition; this does not demonstrate its identity. |
| Conflicting neighbourhoods or positions | Evidence keeps the distinction or ambiguity without choosing a convenient cause. |

Absence of a nearby raw maximum **does not by itself prove** an excessive threshold, weak signal, separation rejection or confusion. Proximity is descriptive. Several criteria can fail together; they are not turned into exclusive physical causes.

## A new small, entirely synthetic bench

Batch 20's separate bench uses twelve images of 96 × 96 pixels: six situations for each seed `2026111701` and `2026111702`. Noise, positions and sources are invented without using observations. Situations probe a faint point, bright point, point defect, elongated source, edge and masked pixels. A scenario's intention guarantees no particular rejection: the report keeps what the detector actually produces.

From the project root, with guide dependencies installed and new outputs:

```powershell
.\.venv\Scripts\python.exe examples/make_detector_trace_demo.py local/exercice-trace-images
.\.venv\Scripts\python.exe examples/trace_detector_decisions.py local/exercice-trace-images/manifest.json local/exercice-trace-images/truth.json local/exercice-trace-bilan
.\.venv\Scripts\python.exe examples/plot_detector_trace.py local/exercice-trace-bilan/trace.json local/exercice-trace-figures
```

The generator writes NumPy images and their hashes, a manifest and separate answers. Tracing examines all images' pixels before reading answers. Drawings read completed traces and images for display; they do not rerun the detector. All three expected codes are **0** for this complete bench. The readable report is `local/exercice-trace-bilan/report.md`; detailed evidence is in `trace.json`.

![Twelve synthetic images at the detector's gates](../images/exemple-trace-portes-calcul.png)

*Each column represents an invented image, each row a step. Numbers count points within 1.5 native pixels of the known position. The raw-maximum seed and its centre are followed separately; their presence need not form a decreasing sequence within this neighbourhood.*

![Six calculated synthetic situations, first planned seed](../images/exemple-trace-situations.png)

*First seed fixed before results, without selection for appearance. Green: known invented position, not a detection; orange: proposed peak; cyan: retained centre; pink: removed centre. Pixels are displayed without interpolation, with the same stretch in units of each image's noise. The green circle is not an object's physical size.*

All three commands completed on this bench: the twelve replays reproduce the usual final list. At both radii, both bright points are retained; both point defects have sharpness rejection, both elongated sources roundness rejection, both edges margin rejection. Both faint and both masked cases have no nearby raw maximum. These four absences are not turned into proven physical causes. The same noise is shared across a seed's six situations; these counts are not twelve independent repetitions.

## Trace already frozen results

The real batch reuses only complete scores, batch 19's diagnosis, derivatives and copies under `local/`. The command explicitly accepts both previously prepared reports:

```powershell
.\.venv\Scripts\python.exe examples/trace_scored_misses.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques/diagnostic.json local/exercice-trace-manques
```

This example uses the reference synthetic guide's names; observation-specific paths remain private. No external medium is consulted. The 37 individual results and their hashes are checked before reading answers. New detailed reports and mixed views on real backgrounds remain local.

This replay rereads pixels to understand detections: it differs from batch 19's diagnosis, which did not analyse them. It recalculates neither registration, stationary filtering nor association and generates no new real injection. The nine out-of-domain speeds, ten recoveries and natural control with zero candidates remain preserved historical results.

## Descriptive assessment of the real background's 17 misses

The 17 artificial additions are followed across eight images, giving **136 image-addition situations**. Each replayed final list matches previously recorded positions. At both comparison radii, the notebook counts **115 situations without a nearby raw maximum** and **21 with a nearby retained centre**. No nearby shape or margin rejection is observed in these neighbourhoods for this batch.

This places most absences **before observed shape criteria**, without saying which upstream cause produces them. We have not proved an excessive threshold, insufficient brightness alone, a separation effect or absence of confusion. The proposed maximum and its centre remain different measurements; a nearby retained point is not necessarily the addition. The 136 situations reuse the same eight backgrounds: they are not 136 independent trials.

Scores remain unchanged: ten additions recovered, 26 missed including nine outside the speed range; the natural control stays at zero candidates. New individual reports are not published. These findings create no new trajectory and demonstrate no unique physical cause.

## Errors and limits to preserve

Choose a new folder for each test: existing outputs are not overwritten. An input error, incompatible version, different hash or divergent replay positions causes rejection. Partial outputs, if produced, remain incomplete and must not be drawn as a finished assessment. Correct the cause, then choose a new output; do not erase traces of a disappointing test.

Diagnosis is descriptive, per image and per addition. An addition's eight images are not eight independent experiments; new counts do not estimate a universal detection probability. No new candidate, limiting magnitude, qualified time or discovery is announced. The synthetic bench and internal review do not replace independent instrumental or scientific validation.

## Checks of the new batch

The **42 new entirely synthetic tests** pass in **25.32 seconds**: equality with the engine, observable gates and unknown absences, native/reduced coordinates, native tolerance of 10⁻⁹ pixel, divergences, altered protocols and diagnoses, integrity, partial outputs and drawings without redetection. Internal review strengthened checks of the complete protocol, native-pixel comparison and validation of drawn evidence. Windows rejection of temporary folders required an authorized rerun, without threshold changes. Calculated figures were inspected; no comprehension test with a child is claimed.

## Reproduction from committed code

From clean commit **`f6ec207`**, the full suite counts **423 passing tests in 139.60 seconds**. The guide's three commands return 0 in new outputs: twelve synthetic images, twelve traces and two identical PNGs. Protected replay of the 17 local cases reproduces 136 traces and frozen positions, with the same 115/21 assessment at both radii. The 360 monitored inputs and notices/media stay intact, including five real CC0 media. No association, stationary-filter or injection call, external/network access or FITS/NPY writing is recorded. Pixels are indeed reread by the detector trace; this check does not claim to block them as in batch 19.

Public review covers 202 files and 44 Markdown anchors, without private FITS/NPY tracked by Git. The 55 old commands keep their evidence without a general rerun; no real injection is regenerated. Only new synthetic figures are published. The version at that historical stage remained 0.10.0a1, with internal software review and local tests; no GitHub automated check is configured. Publication uses a dedicated branch and PR, with `main` checked after integration.

[PR No. 3](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/3) brings together the 24 changed files, with the prior plan preserved in history. Integration into `main` is followed by remote-commit verification and local synchronization.

The [batch 21 extension](ABSENCES-MAXIMA.md) then follows gates creating these maxima: local comparison, mask, edge, strict threshold and plateaus/ties. It preserves the cohort of 115 absences, 21 contextual situations and these traces intact. The first zero count and simultaneous obstacles are descriptive; neither a unique physical cause nor a threshold change follows automatically.
