# Search for passages in eight local frames

[Version française](../RECHERCHE-PASSAGES-BORNEE.md).

**Purpose.** Search for passage proposals in the eight-frame window whose relative registration was checked by REG-10.
A **frame** is an image taken during one exposure.
A **window** here contains the eight retained frames, in their preserved order.
A **proposal** is a signal to review, not an identified object or a discovery.
This guide accompanies `0.17.0-alpha.52`, the equivalent of package `0.17.0a52`.
**Status: fictional exercise and bounded real trial completed; unconfirmed real proposals retained privately.**

The [REG-11 plan](../../ROADMAP.en.md#reg-11--bounded-passage-search-1-january-2027) was published before coding.
The coordinator reread the private Google Drive guide; its private content is not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The path targets accompanied beginners aged 10 and up; no child trial is claimed.

## 1. Understand the new question

REG-10 checked how to superimpose the stars in this window.
REG-11 asks whether signals meet the historical search rules.
**Frozen models** are the rotations and shifts retained after REG-10.
They supply the common coordinate system without a new stellar fit.
The first frame remains the **reference**, the image defining that coordinate system.

| Historical search | Proposed signal | Essential limit |
|---|---|---|
| `point` | Small sources linked across several frames | Linear movement within a bounded domain |
| `diffuse` | Broader sources linked across several frames | Smoothed profile distinct from `point` |
| `streak` | An elongated segment within one frame | Satellite, aircraft or artifact to review |

A **profile** fixes a method and its parameters before calculation.
An **artifact** is a signal caused by the image or processing rather than the object being sought.
Two profiles can propose the same phenomenon; adding their counts does not count distinct physical objects.

![Fictional diagram: eight copies and frozen models, common field, three historical profiles, retained results and refusals](../images/recherche-passages-bornee.svg)

**Without the image.** The eight copies and REG-10 models are checked.
The program reduces images, then calculates their common geometric area.
The `point` and `diffuse` profiles associate centres within this area.
The `streak` profile examines each frame in its own coordinate system.
Proposals, completed searches without proposals and refusals are kept separately.
This drawing explains the method; it shows no photograph or real detection.

## 2. Preserve inputs and registration

The program checks four **JSON** files, which contain named values.
It links the REG-10 result, its frozen replay, its manifest and the REG-09 contract.
A **hash** summarizes a file's bytes to check that it stays identical.
Hash links fix the expected inputs.

The order of eight copies, their identities and the first reference stay unchanged.
The program uses only previously selected local paths.
It does not scan an archive or follow historical external source paths.
Copies are read, never modified; no USB access is needed.

The historical loader checks headers before decoding pixels.
**Decoding** turns FITS bytes into values usable for calculation.
The REG-11 run decodes each copy once.
One opening checks the header; another loads pixels.
Copy hashes are checked before and after.

REG-10 models explicitly supply this new search.
They are neither recalculated nor selected according to proposal counts.
Relative registration success does not qualify timing or absolute sky coordinates.

## 3. Define the area actually searched

A **native pixel** belongs to the original image's coordinate system.
The program averages `2 × 2` blocks to form the historical reduced plane.
If a block contains a nonfinite value or saturated pixel, the block stays masked.
**Saturated** here means a value of at least `65000`.
The mask excludes these blocks from calculation; it does not replace instrumental calibration.

Reduced centre `(x, y)` corresponds to native centre `(2*x + 0.5, 2*y + 0.5)`.
An **inverse transformation** gives where a common position falls in each original image.
The **common field** contains positions that stay within all images after this check.
A margin of `16` native pixels excludes edges, as in the historical pipeline.

The program records the size and fraction of this geometric intersection.
It adds no threshold to accept that fraction.
Geometry alone does not guarantee that every pixel is usable.
Saturated or nonfinite blocks remain excluded in each image.
If the intersection is empty, multi-frame profiles are blocked.
The `streak` profile then retains its individual results or refusals.

## 4. Keep historical search rules

The `point` and `diffuse` profiles detect centres in reduced planes.
The program maps these centres analytically to the common coordinate system.
It does not move pixels through interpolation.
Common centres are used to link positions across frames.
The program also retains the mapping back to native coordinates.
A mapped position does not become a new independent measurement.

| Association rule | Retained historical value |
|---|---:|
| Required frames | At least `3` |
| Positions per frame | At most `500` |
| Hypotheses | At most `100000` |
| Speed | From `0.0001` to `0.15` reduced pixel per declared second |
| Displacement | At least `1.5` reduced pixels |
| Association radius | `1.5` reduced pixels |
| Root mean square error | At most `0.75` reduced pixel |
| 95th percentile of errors | At most `1.5` reduced pixels |
| Separation of seed pair | At least half the total duration |

A **hypothesis** is a possible path tried by the program.
The **seed pair** supplies the initial movement tried.
Three detections close in time can remain outside the seeding domain.
**Root mean square error** summarizes departures from the calculated path.
The **95th percentile** puts 95% of considered errors below a value.

Brightness thresholds stay at five times noise according to each historical statistic.
Smoothing in `diffuse` changes its statistic; the two thresholds do not represent identical sensitivity.
All other historical parameters, filters and caps stay unchanged.
Stationary stars are not removed before association.
A declared second comes from the recorded timestamp; it is not a qualified UTC second.

One reduced pixel equals two native pixels for search distances and speeds.
For example, `1.5` reduced pixels equals `3` native pixels.
Registration models remain expressed in native pixels.
Do not mix the two units when reading a report.

`streak` searches for positive elongated components in each reduced plane.
An isolated segment remains unidentified.
The program enables no shift-and-stack, new profile or external identification.
**Shift-and-stack** combines images along a trial movement.
This separate search does not run in REG-11.

## 5. Repeat the fully fictional exercise

**Audience.** Accompanied beginners who want to follow a search without opening the user's photographs.
**Prerequisites.** A local repository copy, PowerShell and the Python environment in the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new; keep previous results.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/passage_search_demo.py --output local/reg11-passage-demo
```

**Expected result.** The directory contains eight fully synthetic frames and search reports.
No user's photograph is used in this exercise.
The known answer stays separate from prediction.
File `truth.json` is written after calculation.
The search program does not read this answer to select a path.
The artificial point is placed away from stars for this favourable exercise.
This choice does not measure sensitivity in a crowded real field.

2. Display a result summary.

```powershell
$result = Get-Content -LiteralPath local/reg11-passage-demo/search/result.json -Raw | ConvertFrom-Json
$result.search | Select-Object status, proposal_count, search_complete, stellar_detector_calls, registration_fit_calls
```

**Expected result.** The summary displays `complete`, `1`, `True`, `0` and `0` for this verified fictional exercise.
These values mean one proposal, completed search and no new stellar detection or registration call within the REG-11 search.
The complete result also retains common coverage, profile states and their proposals or refusals.
An incomplete search stays visible; it does not become a complete negative result.

3. Display the frozen-result hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg11-passage-demo/search/search.json
```

**Expected result.** Field `Hash` matches `search_sha256` in the complete result, ignoring letter case.
The progress report stays in `search/progress.json`.
The [demonstration sources](../../examples/passage_search_demo.py) and [tests](../../tests/test_passage_search.py) remain available.
The same commands, units and limits apply to the French path.

### Find evidence in the JSON

`search/result.json` uses schema `gar-bounded-passage-run-1`.
Field `search` contains the frozen search, also retained in `search/search.json`.
Field `search_sha256` records its hash.
`search/progress.json` keeps recorded steps or the last step reached.

`search.common_field` gives `reference_reduced_pixels`, `reference_reduced_shape` and `fraction_of_reference`.
`native_margin_pixels` stays `16`; `saturation_excluded_separately` distinguishes geometry from invalid pixels.
`search.profiles.point`, `diffuse` and `streak` retain their states, counts and per-frame rows.
Association details and refusal reasons remain available in the complete result.

`search.candidates` keeps proposals with `kind`, `proposal_id`, `review_status` and their points.
Native coordinates are `x` and `y`; multi-frame proposals also keep common coordinates.
`detection` retains the historical engine's raw result.
`proposal_count` counts proposals; `proposals_are_distinct_objects=false` prevents presenting them as that many distinct objects.

`stellar_detector_calls=0` and `registration_fit_calls=0` concern only this REG-11 search.
The fictional preparation separately runs REG-10 to supply required models.
`pixels_interpolated=false` and `shift_stack_requested=false` specify processing that did not run.
`decoded_frames=8`, `copies_unchanged` and `copy_hashes_before/after` record loading and integrity.
`json_inputs_unchanged` records checking of the four JSON inputs.

Exit code `0` means a complete search with unchanged copies.
Code `2` retains a partial/refused search or changed inputs.
Invalid input causes failure code `1`.
None of these codes identifies a natural object.

## 6. Limit resources and troubleshoot

| Item | Retained limit |
|---|---:|
| Windows | `1` |
| Frames | `8` |
| Sealed JSON files | `4` |
| Size of one JSON file | At most `8` MiB |
| Combined JSON size | At most `32` MiB |
| Size of one FITS copy | At most `32` MiB |
| Combined copy size | At most `256` MiB |
| Monitored duration | At most `600` seconds |
| Process memory | Less than `4` GiB |
| Free RAM | More than `1` GiB |
| Free disk | More than `3` GiB |

The [REG-11 runner](../../examples/run_passage_search.py) retains progress in a new local output directory.
An interruption keeps recorded states; no automatic retry is planned.
Real models, images, centres, proposals and observation details stay private under `local/`.
Public figures are fictional and have a text description.

| Symptom | Action and checkable result |
|---|---|
| Python not found | Return to installation; check the local environment |
| Output directory already exists | Choose another new directory; keep historical results |
| Hash or source differs | Keep the pre-pixel refusal; do not replace the hash |
| REG-10 registration refused | Keep the block; do not recalculate a more favourable model |
| Common field empty | Keep the multi-frame refusal and read `streak` results separately |
| Detection or hypothesis cap reached | Keep the incomplete state and reason; do not raise the cap |
| No proposal | Read domains that actually completed; do not conclude that objects are absent |
| Proposal retained | Review its origin and limits; do not announce a discovery |
| Resource stop | Keep progress and reason; do not retry automatically |

## 7. Outcome and scientific scope

**Fictional exercise executed.** All three profiles complete; `point` retains one proposal, while `diffuse` and `streak` propose none.
The proposal matches the known point in all eight frames.
The maximum departure from the known answer is less than `0.14` native pixel in this exercise.
This comparison follows prediction; it tunes no threshold.
An artificial recovery checks one software case; it does not alone measure sensitivity on real photographs.

**Bounded real trial completed.** All three historical searches completed on the eight selected local copies.
Unconfirmed proposals are retained in private reports.
They are not presented as identified objects or discoveries.
The proposals reproduce those already recorded for this window; no new distinct signal is established.
This comparison concerns raw records, not astronomical identification.
Copies and JSON inputs remain intact; engines, thresholds and caps stay unchanged.
The search called no stellar detector or new registration fit.
Resource monitoring completed without USB access or analysis network.
All `489` targeted and historical tests pass; they check software, not independent astronomical qualification.
One guard launch was refused before the program or FITS access; its output path was then corrected.
Scientific calculation ran only once, without parameter changes.
A JSON check recounted common coverage from frozen matrices.
It checked coordinates and residuals without another FITS read.

A natural proposal needs image and measurement review.
No proposal concerns only profiles, domains and conditions actually searched.
Refusals and unprocessed areas remain in the outcome.

UTC means Coordinated Universal Time; it is not qualified here.
**Absolute astrometry** links a measurement to celestial coordinates; it also remains unqualified.
No orbital comparison, physical identification or COM-01 execution belongs to this trial.
Proposals are neither calibrated probabilities nor announced discoveries.
Software checks and internal review do not constitute independent scientific validation.

**Proposed REG-12, not executed.** Examine frozen proposals, their previous records and possible artifacts in a bounded visual review.
Do not rerun the detector, change thresholds or identify objects.
This next step needs its own mandate and published plan.

The [tutorial's chapter 117](TUTORIEL.md#117-search-for-passages-in-eight-frames--reg-11) accompanies this exercise.
The [current roadmap](../../ROADMAP.en.md) distinguishes proposed, executed and still-open steps.
Simple words, translations and the diagram demonstrate neither WCAG compliance, an ISO audit nor child understanding.
