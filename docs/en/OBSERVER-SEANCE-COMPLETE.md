# Observing a complete session without inventing a candidate

[Version française](../OBSERVER-SEANCE-COMPLETE.md).

**Goal.** Find every copy of a session in an inventory, then read eight epochs chosen before viewing the images.
This T1-S1 stage prepares a future measurement of a condensation's motion.
It does not yet measure its centre, displacement or speed, and establishes no astronomical identity.
Plan `7450b900552b70d8a68b16ec20e9444ec09e1862` precedes the code and new pixel reading.

Imagine a notebook containing all photos from a session.
First we check that the copies match its list exactly.
Then we take eight landmarks in photo order, from start to finish.
A difficult photo does not disappear because its alignment fails.

This guide is for beginners from age 10, with help preparing the tools.
This goal is neither a verified school level, a child trial nor accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) explain these distinctions.

![Entirely synthetic bilingual conceptual diagram: reconcile 24 frames, fix eight indices, preserve views and refusals, read a sheet and its GIF without measuring motion](../images/schema-seance-complete.svg)

**Read without the image.** The drawing uses 24 invented frames.
With numbering starting at 1, selected frames are 1, 4, 8, 11, 14, 17, 21 and 24.
All eight raw views remain represented.
The first frame serves as the identity reference; it is not a measured registration check.
A refused alignment receives an explanatory panel at the same epoch.
The GIF and fixed sheet contain the same eight epochs.
This diagram explains a method; it represents neither a photo, screenshot nor real result.

## 1. Understanding the words

| Word | Meaning in this guide |
|---|---|
| Frame | Individual image taken during an exposure |
| Session | Group of frames according to target, configuration and declared dates |
| Inventory | List of files and their information |
| Workset | Batch of local copies with their provenance report |
| Reconcile | Check that the expected list and copies match, without hidden omissions |
| Epoch | A frame chosen to represent a position in the chronological list |
| SHA-256 hash | Code calculated from file contents to check their integrity |
| Registration | Calculation placing stars in a reference frame's coordinate system |
| Check star | Star reserved to check registration, without participating in its fit |
| Native pixel | Cell of the original image; registration residuals use these units |
| Interpolation | Calculation of values to display the image in another coordinate system |

Here, “complete” means complete **relative to the supplied inventory**.
This does not demonstrate that the inventory contains every physical observation in the archive.
Checking every copy does not mean analysing pixels from every frame.
Only the eight predefined epochs are decoded for this guide.

## 2. Preparing tools and outputs

Follow the [getting-started guide](DEMARRER-DE-ZERO.md) with the figure tools already installed.
You need Python, NumPy, Astropy, SciPy and the graphics tools from the project's prepared environment.
Open PowerShell **at the root of the project copy** used for the exercise.
The script uses this copy's sources; it does not replace historical engines.

Arguments `--inventory`, `--workset` and `--output` must point into this root's `local/` directory.
Choose a destination that does not yet exist. Preserve previous trials.
Links, junctions and paths leaving this scope are refused before reading them.
The program does not consult historical paths on source drives.

Resource checks precede pixels:

- estimate of eight float64 planes per frame, limited to 256 MiB;
- disk reserve of 3 GiB, with an additional provision of 512 MiB for the output;
- enough available physical memory for the estimate and a reserve of 1 GiB;
- refusal of an unknown resource, then another check before rendering.

One MiB is 1 048 576 bytes. One GiB is 1 024 MiB.
These estimates and reserves do not guarantee a maximum process memory peak.
The coordinator monitors the real trial; this does not qualify scientific results.

## 3. Making the entirely synthetic exercise

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --make-demo local/seance-fictive
$LASTEXITCODE
```

Supplement `af83be737667f3231c87b4db5031285d8ab875b2` precedes this public generator.
The command creates 24 entirely synthetic FITS of 512 × 512 pixels, spaced 120 invented seconds apart.
No moving object is added. Star positions and pixels do not come from private observations.
The original generation functions are reused without changing their sources.

**Check:** the directory contains `inventory.json`, `workset.json` and the synthetic copies.
`$LASTEXITCODE` must give `0` when generation finishes.
The exercise requires a new destination; it does not replace an older trial.

## 4. Observing the invented session

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --inventory local/seance-fictive/inventory.json --workset local/seance-fictive/workset.json --source-root-label Z:/fictional-archive --output local/seance-fictive-observation
$LASTEXITCODE
```

`--source-root-label Z:/fictional-archive` gives the invented origin a lexical label.
“Lexical” means that the program compares path text; it does not visit a `Z:` drive.
This option authorizes no source-drive reading.

The program reconciles copies with the inventory before pixels.
It groups by target, configuration, declared date and interruption longer than 1800 seconds.
It chooses the eligible session with the longest duration; a tie is broken by sorted key.
Hashes and ordinary primary 2D headers of all chosen copies are checked before decoding.
It then reads the eight fixed epochs, one at a time, and rechecks resources and inputs.

**Read:** open `observation.json` and `epochs.csv` in `local/seance-fictive-observation`.
The first preserves coverage, provenance, checks and states; the second makes the eight epochs easier to read.
`source_profile` preserves sources and versions actually imported, with `own_checkout_imports_verified` to check this copy.
`all_inputs_unchanged` summarizes input integrity; also read the per-copy details.
If rendering succeeds, the three media are `first.png`, `contact-sheet.png` and `comparison.gif`.
Open the first view, then the fixed sheet; the GIF is optional.
Their presence does not mean that a moving object was recovered.

| Report field | Preserved value | Meaning |
|---|---|---|
| `input_kind` | Nature explicitly declared in the report | Read provenance; a label alone does not prove physical origin |
| `motion_measured` | `false` | No condensation displacement measured |
| `automatic_search_run` | `false` | No automatic moving-object search run |
| `natural_positive_validated` | `false` | No natural positive control validated |

## 5. Understanding the eight epochs

The program orders frames by their declared times, after configuration and provenance checks.
It fixes eight indices before pixels:

```text
floor(k*(n-1)/7+0.5), k=0..7
```

Here, `n` is the session's frame count; the index starts at zero.
The formula selects positions in the list, rather than necessarily equal time intervals.
With 24 invented frames, the indices are `0, 3, 7, 10, 13, 16, 20, 23`.
They correspond to the eight numbers written below the diagram.
Fewer than eight frames or a duplicate in this selection causes refusal of this batch.

The first chronological frame is the reference.
Its identity model simply means “do not change coordinate systems”.
A zero difference from itself is neither a measured check residual nor evidence of precision.
Each of the other seven epochs has a fit result or an explained refusal.

## 6. Reading checks and images

Registration reuses `registration.detect` and `archive_processing.fit_registration`, without modification.
Stars are held out before hypothesis selection and fitting.
The six strict criteria remain as follows:

| Criterion | Limit |
|---|---|
| Fitting matches | At least 20 |
| Check matches | At least 10 |
| Median check residual | At most 0.75 native pixels |
| P95 check residual | At most 1.5 native pixels |
| Occupied cells of the 3 × 3 grid | At least six |
| Occupied quadrants | All four |

A **residual** is the difference between two matched positions after registration.
The median divides discrepancies into two equally sized groups.
**P95** is a value that 95% of discrepancies do not exceed.
An accepted model meets these internal criteria; it does not become absolute truth.
The condensation's region is not yet excluded from registration.
These checks therefore do not establish an independent measurement of that condensation's motion.

When decoding is available, each epoch presents a raw view and a place for the aligned view.
If the model is refused, that place explains unavailability; the epoch and its raw view remain present.
There is no fallback to a weak check or epoch removal to improve the presentation.
If pixels or reference contrast are unavailable, the report preserves the reason; some media may be absent.

Display uses an **asinh** stretch, which helps read faint and strong values together.
Bounds are percentiles 5 and 99.7 of finite unsaturated values in the first view.
These bounds stay fixed: contrast is not adjusted separately for each epoch.
A more readable display is not a photometric measurement or sensor calibration.
Interpolation concerns aligned display only; future measurements must return to native pixels.

The first view measures at most 960 pixels on each side.
Each panel measures at most 480 × 270 pixels; the sheet preserves eight rows.
The GIF has eight views, each lasting 600 milliseconds.
A shared palette of 256 grey levels is used without dithering.
This playback speed is artificial; it does not reproduce observation intervals.
The fixed sheet provides the same information without animation.

**Small check.** Does an unavailable aligned panel allow removing its row?
**Answer.** No. Refusal is part of the result; all eight epochs remain represented.

## 7. Keeping refusals and unknowns

Code `0` means complete inspection according to this recipe's checks.
Code `2` preserves a partial inspection or explained refusal.
Code `1` indicates global refusal or error; partial products may remain.
An argument error may also give `2` with help in the messages, before any inspection.
Read the report and messages: a code does not replace each epoch's status.
A correctly described strict refusal may remain in a complete inspection with code `0`.
The state `strict_model_refused` does not become an accepted alignment.

| Epoch state | Simple reading |
|---|---|
| `reference_identity` | First frame used as reference, without a measured check against itself |
| `strict_model_accepted` | The model's six strict criteria are met |
| `strict_model_refused` | The model does not meet the criteria; the aligned panel is unavailable |
| `unavailable` | An error or prerequisite prevents this observation; read the reason |

| Problem | Useful action |
|---|---|
| Output already exists | Choose a new name; preserve the previous output |
| Missing, ambiguous or modified copy | Find verified inputs; do not recalculate a hash to hide the change |
| Incompatible metadata or ambiguous times | Keep the refusal; do not correct a header to obtain a session |
| Header or format outside the contract | Keep the reason; do not force decoding |
| Insufficient estimate or reserve, unknown resource | Keep the refusal; review resources before a new output |
| Too few stars or insufficient checks | Read the criteria; preserve the unavailable panel |
| Error while writing | Preserve partial products; choose a new output after resolution |

An unknown value is not a measured zero.
Refused registration means neither absence of motion nor absence of an object.
A complete output may contain correctly preserved refusals.

## 8. What this stage allows us to conclude

This record is a **session observation**, separate from the candidate gallery.
It runs no trajectory search, shift-and-stack or catalogue comparison.
It creates no candidate and measures no condensation centre, displacement or speed.

A visible patch and a target name in the header are insufficient to confirm a comet.
The identity reference is not a measured positive control.
Times remain declared; these views qualify neither UTC, absolute geometry nor photometry.
A GIF, accepted registration or geocentric reference does not validate a natural positive control.

Real-session details, media and reports remain private under `local/`.
The public exercise and diagram use only invented data.
This guide authorizes neither USB reading, new copying from a source archive nor an external query.
The [earlier positive-control preparation](CONTROLE-POSITIF-REEL.md) preserves its refusals and limits.

After these views, a separate T1-S2 stage must fix a guided measurement in native pixels.
It must separate stellar checks from the condensation before held-out measurements.
Automatic recovery on the whole session will remain a separate evaluation.
T1-S1 therefore does not complete scientific milestone T1.

## 9. Checking the learning path

The development exercise was run in new synthetic directories with an already prepared interpreter.
Both calls use the CLI above; only this trial's directory names are dedicated to teaching.
They return `0`, then `0`.
The report gives `status: complete`, `inspection_complete: true` and `input_kind: synthetic_fixture`.
All 24 copies are reconciled, eight epochs are decoded and hashes remain unchanged.
The first epoch is `reference_identity`; the next seven are `strict_model_accepted` in this example.
All three motion, automatic-search and positive-control indicators remain `false`.

The first image measures 960 × 960 pixels; the sheet measures 960 × 2160 pixels.
The GIF measures 960 × 270 pixels and contains eight views of 600 ms each.
The synthetic sheet was inspected: both columns and all eight rows remain present.
These results describe this exercise without promising the same acceptances for a real observation.
Another generation into the existing synthetic directory was refused with code `1`.
After the helper was frozen, inspection alone was repeated on the same synthetic copies in a new output.
It gives the same code `0` and the same states.
Both PNGs retain identical hashes; the final GIF preserves eight views of 600 ms with its shared palette.
`own_checkout_imports_verified` and `all_inputs_unchanged` are `true` in this replay.

The public SVG is a conceptual drawing separate from the exercise's calculated images.
Its XML, links and text are checked; it embeds no observation image.
Both guides preserve the same commands, numbers and limits.

**Small check.** Why does an identity reference have no measured strict check?
**Answer.** It defines the coordinate system; comparing a frame with itself does not check an independent fit.

Exercise verification concerns invented files and software checks.
It demonstrates neither real sensitivity, astronomical identity, clock qualification nor a child's understanding.
