# Understanding missing maxima

[Version française](../ABSENCES-MAXIMA.md).

The [detector log](TRACE-DETECTEUR.md) examined the 17 artificial additions missed within the search domain. Among their 136 image–addition situations, 115 had no nearby raw maximum at either examined radius, and 21 had a nearby retained point. This batch follows the gates **before** the list of proposed maxima. The 115 situations form a cohort fixed by the previous batch, rather than 115 independent objects or experiments.

The plan [**`4a5bd4b`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/4a5bd4b9161056e2ac81d429c130e421801bc0be) was committed, published and checked before the code. Three agents work on diagnosis, verification and teaching, in separate files, with a coordinator responsible for integration. Their review remains internal.

## Understanding from age 10

Imagine a mountain map made of little squares. The program looks for **peaks**, then checks several rules. A bright square is not necessarily a peak: a neighbour may be higher. A peak may also be too close to the edge, on a forbidden square, or below the required bar.

![Gates before a proposed maximum, a conceptual diagram without real observations](../images/exemple-maxima-portes.svg)

*Conceptual diagram: this is not a screenshot or an image of the sky. We read the existing rules; we do not make them easier.*

- A **convolved response** is a new map calculated using a small shape template. Its height is neither calibrated brightness, a magnitude, nor a photometric signal-to-noise ratio.
- A **local maximum** is a square as high as the squares in the neighbourhood specified by the program.
- A **mask** marks squares whose centres the program must not propose, for example if their value is invalid or saturated.
- A **strict threshold** requires a value greater than the bar. An exactly equal value is not enough.
- A **plateau** contains peaks of equal height. The program groups them and breaks ties using its existing rules.

The program calculates all maps without receiving the answer positions. We then look at squares whose centres fall within the already specified circles: **1.5 native pixels**, then **3 native pixels**. Reduced coordinates convert to native coordinates through `2*x + 0,5`. A circle may contain several square centres; we keep their evidence separate.

## The gates followed

The parameters remain those of the frozen detector and Photutils 3.1.1: a mask for non-finite or saturated pixels, robust background and noise, the DAOStarFinder kernel, the internal effective threshold, a circular maximum with a radius of five reduced pixels, the library edge, strict comparison with the threshold, then plateaus and ties. Masked pixels in the search map are replaced using the same rule as the library before comparing neighbours.

Each image must reproduce the **complete, ordered list of maximum seeds** proposed by the library and the batch 20 trace. The final positions must also reproduce the frozen positions. A discrepancy blocks the review, without moving points or changing settings to pass.

| Gate finding | Cautious interpretation |
|---|---|
| No local maximum in the circle | No sampled centre in the circle passes the local comparison. |
| Removal by the mask | The affected maxima lie on centres forbidden by the mask. |
| Removal by the edge | The remaining maxima are too close to the library edge. |
| Value below or equal to the threshold | No remaining maximum strictly exceeds the effective threshold. |
| Grouping or tie-breaking | Plateau or tie selection retains no seed in the circle. |
| Proposed maximum | A seed is proposed there; this does not prove its identity. |
| Circle without a sampled centre | The report preserves this absence of a sample, without inventing a value. |

The **first zero count** identifies a stage in this order, rather than an exclusive physical cause. We also retain simultaneous obstacles: a neighbour may be higher while the examined response is also below the threshold. The radii may produce different findings. Measuring a neighbour demonstrates neither its identity nor that it alone explains the miss.

## Making and reading a new fictional benchmark

The benchmark contains twelve 96 × 96 images, six situations for each seed `2026111801` and `2026111802`: a bright isolated source, a faint source, a brighter neighbour, a masked source, the library edge, and a plateau/tie. The sources, positions and noise are invented independently of the observations. Noise is paired across situations with the same seed; these images are therefore not twelve independent trials. The names describe how they were made and do not guarantee a particular result.

From the root, with dependencies already installed and new output directories:

```powershell
.\.venv\Scripts\python.exe examples/make_peak_absence_demo.py local/exercice-maxima-images
.\.venv\Scripts\python.exe examples/trace_peak_creation.py local/exercice-maxima-images/manifest.json local/exercice-maxima-images/truth.json local/exercice-maxima-bilan
.\.venv\Scripts\python.exe examples/plot_peak_absences.py local/exercice-maxima-bilan/trace.json local/exercice-maxima-figures
```

The three expected exit codes are **0** for a complete, consistent benchmark. The first command prepares the images and separate answers. The second calculates the gates on the images before reading the answers. The third draws the already calculated evidence, without repeating detection or the maximum search. Detailed outputs are in `trace.json` and the readable `report.md`; figures are in the last directory.

![Counts calculated at the gates on twelve entirely fictional images](../images/exemple-maxima-portes-calcul.png)

*Each column is an image; each row is a gate. A zero may appear early even when other conditions also fail. The table uses 1.5 native pixels; the report also preserves the context at 3 pixels.*

![Fictional pixels and sampled values already preserved in the log](../images/exemple-maxima-situations.png)

*First seed fixed before the result. Green: an invented answer, not a detection. Pink: a proposed seed; yellow: a recorded higher neighbour. The small squares show the centres examined within 3 native pixels, blue above the threshold and orange otherwise. The number is the best value used for peaks divided by the effective threshold: it is not a photometric signal-to-noise ratio. A value above 1 does not guarantee a local maximum; a negative value in this calculated map does not describe negative physical brightness. No convolution is recalculated for the drawing.*

On this benchmark, the 1.5 radius gives eight first empty gates at the local maximum, two at the edge and two proposed maxima. The 3 radius gives five first empty gates at the local maximum, two at the edge, one at the threshold and four proposed maxima. The constructions therefore do not guarantee that their names describe the rejection reason, and the two radii may differ. These descriptive counts use paired images, without estimating a universal probability.

## Reusing results already stored locally

The replay uses a complete score, the batch 19 diagnosis and the complete batch 20 trace, with the linked individual files and their hashes:

```powershell
.\.venv\Scripts\python.exe examples/diagnose_peak_absences.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques/diagnostic.json local/exercice-trace-manques/trace.json local/exercice-maxima-manques
```

These names belong to the reference fictional exercise; observation paths are not published. New detailed real results remain ignored under `local/`. No external drive, new observation or real injection is needed. The 21 contextual situations and historical scores are preserved, without any new trajectory association.

## Descriptive review of the 115 absences on a real background

The 115 situations without a nearby raw maximum from batch 20 are preserved. Their first empty gates are distributed as follows:

| First empty gate in the circle | Radius of 1.5 native pixels | Radius of 3 native pixels |
|---|---:|---:|
| No local maximum | 69 | 47 |
| Response below or equal to the threshold | 46 | 68 |
| Total absences | 115 | 115 |

In **22 situations**, the first empty gate changes with the radius; the program is not configured differently, we simply look at a wider circle after the calculations. No blockage by the mask or edge is observed in these neighbourhoods.

Conditions examined separately add context: for each of the two radii, **105 situations have no sample strictly exceeding the threshold**, and ten have a response above the threshold but no nearby local maximum. These counts must not be added to the preceding rows: several obstacles can be true together. This does not demonstrate a single astrophysical cause, insufficient brightness alone, or a neighbour's identity.

In these ten situations, the trace records a strictly higher neighbour within the finder's comparison neighbourhood, at both reading radii. This is an observed numerical obstacle: its position and height do not demonstrate that it is an identified star or a single physical cause.

The 21 situations with a nearby retained centre remain as context. At 1.5 pixels, one of these situations has its initial seed outside the circle although its fitted centre is nearby; at 3 pixels, all 21 seeds are nearby. A measured centre and the seed of a maximum are therefore not interchangeable. Scores, candidates and templates remain unchanged; no new moving object is discovered. Individual details and traces on real backgrounds remain local.

## Errors and limits

Modified, incomplete or incompatible inputs, paths outside the local scope, discrepancies in seeds or positions, and existing outputs are refused. Keep the messages and partial products; correct the cause, then choose a new output directory. An incomplete trace must not be drawn as a finished result.

The diagnosis describes calculations and neighbourhoods. Alone, it does not prove why an astrophysical signal was missed, define a limiting magnitude, create a candidate, or qualify times or universal Seestar performance. New public figures are entirely fictional; the five already authorized CC0 real media remain unchanged. No trial with a child or on a fresh computer is claimed.

## Checks and reproduction

The **48 new fictional tests** pass in **32.61 s**: strict threshold, constant map, mask, edge, plateaus and ties, ordered seeds, higher neighbour, simultaneous obstacles, coordinates/radii, altered caches, historical context, partial outputs, and drawings without a new search. Internal review corrected the position-check flag in the replay and strengthened the context of the nine speed exclusions. A counterexample checks that the first empty gate can change with the radius while the independent threshold obstacle remains.

From the clean commit **`f1f159f`**, the complete suite gives **471 passing tests in 172.63 seconds**. The three commands in the learning path were run in new directories: exit codes 0, the same twelve fictional images and traces, two PNGs with identical hashes. The 17 real cases and 136 real traces are identical, with the 115 absences and 21 contextual situations unchanged. The 380 monitored inputs, traces and notices/media remain intact, including the five CC0 media. The guards record zero associations, stationary filters, injections, external/network accesses and FITS/NPY writes.

The public review checks 211 files and 45 Markdown anchors, with no private FITS/NPY arrays tracked by Git. The 58 old commands retain their evidence without a general rerun; no real injection is regenerated. Version, engines, thresholds and scores are unchanged. Publication uses a dedicated branch and PR, internal review, then checks of remote and local `main`; local tests, with no automatic GitHub check configured. No instrumental trial, child user trial or independent scientific validation is announced.

The [PR No. 4](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/4) allows review of the 23 changed files. Integration preserves the planning commit, with verification of the remote commit and the local `main` copy after merging.
