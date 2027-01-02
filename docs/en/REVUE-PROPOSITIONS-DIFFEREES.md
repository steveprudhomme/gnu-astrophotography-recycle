# Review deferred proposals in small batches

[Version française](../REVUE-PROPOSITIONS-DIFFEREES.md).

**Goal.** Continue visual review of deferred proposals without rerunning the search.
A **proposal** is a retained signal to examine, not an identified object or discovery.
A **frame** is an image taken during an exposure.
A **batch** groups at most twelve cards to generate and read together.
This guide accompanies `0.17.0-alpha.54`, equivalent to package `0.17.0a54`.
**Status: fictional exercise and real batch review completed; reduced scope and unknowns retained.**

The [REG-13 plan](../../ROADMAP.en.md#reg-13--deferred-proposal-review-in-batches-1-january-2027) was published before coding.
The coordinator reread the private Google Drive guide; its private contents are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The path targets accompanied beginners aged 10 and up; no child trial is claimed.

## 1. Understand what remains to read

REG-12 retains every proposal and observations from its first sample.
REG-13 uses this trace to prepare the deferred cards.
**Deferred** means that the proposal is retained but its visual review remains to be done.
This status means neither absence of an object nor scientific rejection.

| State | What it indicates | What it does not prove |
|---|---|---|
| Proposal in registry | The report retains it | Its images were visually inspected |
| Generated card | Its media exist | A person or Codex read them |
| Inspected atlas | A reduced view was consulted | Full native-resolution inspection |
| Inspected detailed sheet | The named sheet was consulted | A new measurement or identity |
| Retained observation | A note is bound to media | A discovery or independent validation |

An **atlas** groups reduced views from at most four cards.
It helps with overview reading; detailed sheets remain available.

![Fictional diagram: checked history, fixed partition, capped batches, eight epochs per card, atlases and linked observations](../images/revue-propositions-differees.svg)

**Read without the image.** The program checks proposals and previous observations.
It removes from remaining work only proposals whose observations have verified provenance.
It fixes every batch before reading pixels.
Each batch contains at most twelve cards and keeps all eight epochs per card.
Atlases show unmarked native views and marked aligned views.
Notes name the viewed media, resolution and unknowns.
The diagram is fictional; it shows no real observation.

## 2. Check history before continuing

The program reads four **JSON** files, which contain named values.
They retain the frozen REG-11 search, REG-12 result, its observations and the copy contract.
A **hash** summarizes file bytes to check that they stay unchanged.
Previous observations must be bound to the registry and hashes of the inspected sheets.

A generated card alone cannot establish completed review.
Incomplete history or missing provenance blocks preparation.
Refusals remain visible; the program does not replace them with success.

The new manifest retains the exact REG-12 manifest text and checks its hash.
It avoids a fifth external file while keeping the historical binding.
The embedded historical text counts toward the combined JSON budget.
A **manifest** is a list that fixes expected inputs and parameters.
Source models, positions and decisions stay unchanged.

## 3. Fix all batches before images

A **partition** divides remaining work into batches without repetition.
The program retains historical ranking: streaks by identifier, then support, residual and identifier.
**Support** counts epochs with a retained proposal position.
The **residual** describes departure from the recorded model; this ranking does not recompute it.

Verified REG-12 observations determine only proposals already inspected.
Every other proposal remains in the sealed partition.
**Sealed** means that batch membership is fixed and its hash retained before pixels are read.
Image outcomes do not change selection for the next batch.

One mandate and published plan cover the extension and its successive batches.
No new approval is requested for each routine action already authorized.
An interrupted batch retains its trace and resume point; no automatic retry is planned.

## 4. Read views with their limits

The REG-12 gallery engine stays unchanged.
Each batch supplies only proposals planned for its display.
The complete registry remains retained; this subset is not a new search.

Each card represents all eight epochs.
An epoch without a retained position remains visible as context.
This means neither no detection in the catalogue nor no object in the image.
The program invents no position to fill that context.

Sheets retain three views: unmarked native, marked native and display-only aligned.
The crop stays fixed; contrast is shared across a card's epochs.
Interpolation and contrast change the view, not source measurements.
GIF playback keeps an artificial cadence of `700` milliseconds per epoch.
This cadence does not indicate a physical speed.

The atlas reduces views to show several proposals together.
It presents all eight unmarked native and eight marked aligned views for each card.
A **marker** indicates a retained position; marker movement does not prove that the luminous source moves.
A faint detail may become unreadable in a reduced atlas.
If a detail stays ambiguous, open its sheet and retain the unknown.

Atlas review is not full native-resolution inspection.
It proves no absence of faint movers and does not replace astronomical measurement.
Exact detection sharing or a descriptive neighbour provides no physical identity.

## 5. Repeat the entirely fictional exercise

**Audience.** Accompanied beginners who want to understand review continuation.
**Prerequisites.** A local repository copy, PowerShell and the Python environment from the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
If output exists, choose another new directory and keep previous results.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/review_batches_demo.py --output local/reg13-review-demo
```

**Expected result.** Output contains `summary.json`, two batches `B001` and `B002`, and their media.
The declared history and positions in this exercise are entirely fictional.
They are neither detector outputs nor proof of a previous real inspection.
The exercise calls neither a detector nor a registration fitter.

The example contains `29` declared proposals.
Its history simulates `12` previously inspected cards, with fictional sheet hashes.
These are declared test data, not evidence of previous inspection.
The remaining `17` proposals form a `12`-card batch and a `5`-card batch.
The `26` copies of one point proposal do not represent that many objects or recoveries.

2. Display the exercise summary.

```powershell
$summary = Get-Content -LiteralPath local/reg13-review-demo/summary.json -Raw | ConvertFrom-Json
$summary.partition | Select-Object source_proposal_count, remaining_count | Format-List
$summary.batches | Select-Object batch_id, generated, status, copies_unchanged | Format-Table
```

**Expected result.** The summary shows `29` source proposals and `17` remaining proposals.
Batches `B001` and `B002` show respectively `12` and `5` generated cards, `complete` and unchanged copies.
Each batch decodes the same eight images once; the exercise therefore performs sixteen working decodes in total.
These cards are generated; the generator does not claim to have visually inspected them.

3. Display the frozen partition hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg13-review-demo/B001/batch-plan.json
```

**Expected result.** `Hash` matches `partition_sha256` in `B001/result.json`, ignoring letter case.
The partition is frozen before pixels are read.

### Find files and fields

`summary.json` uses schema `gar-fictional-review-batches-summary-1`.
`declared_history_not_actual_inspection=true` recalls the declared nature of fictional history.
`partition` retains `source_proposal_count`, `previous_inspected_ids`, `remaining_count` and `batches`.
Each batch keeps `batch_id` and `proposal_ids`; membership stays fixed before pixels.

`B001/result.json` uses schema `gar-review-batch-run-1`; `B002/result.json` follows the same structure.
`batch` describes the requested batch; `partition` retains the complete division and `partition_sha256` its hash.
The partition is also in `B001/batch-plan.json`.
`B001/progress.json` retains recorded stages or the last stage reached.

`gallery.gallery.generated_count` counts generated cards, not inspected cards.
`gallery.atlases` retains their files, proposals and epochs.
`display_crop_pixels=104` and `source_crop_pixels=208` describe atlas display reduction.
`full_native_resolution_inspection=false` prevents presenting the atlas as full native-resolution inspection.

`B001/gallery/index.md` links detailed sheets and GIFs.
`B001/gallery/batch-gallery.json` also links atlases.
Files `card-01.png` and `card-01.gif` start the batch; numbering is local to each batch.
Atlases are named `atlas-01.png`, then the next numbers.
An atlas entry gives `file`, `proposal_ids`, `epochs` and its two views.

`decoded_frames=8` applies to one batch.
`detector_calls=0` and `registration_fit_calls=0` indicate no new search or fit.
`copies_unchanged`, `copy_hashes_before/after` and `json_inputs_unchanged` retain integrity checks.
`media_sha256` keeps generated-media hashes.
`coordinator_visual_review_performed=false` and `human_review_performed=false` distinguish generation from inspection.
Later observations stay separate from frozen results.

Code `0` indicates batch media generated with unchanged copies.
Code `2` retains a media refusal or changed input.
An invalid input causes failure with code `1`.
None of these codes qualifies an object or proves discovery.

The [demonstration source](../../examples/review_batches_demo.py), [batch runner](../../examples/run_review_batch.py) and [tests](../../tests/test_review_batches.py) remain available.
The same commands, examples, units and limits apply to the French path.

## 6. Inspect a batch and retain a note

1. Read the sealed batch identifiers.

**Expected result.** The reader knows the planned cards and twelve-card cap.

2. Open every atlas in the batch.

**Expected result.** All eight epochs remain visible for each proposal, with retained-position or context status.

3. If a detail stays ambiguous, open its detailed sheet.

**Expected result.** The note distinguishes the reduced atlas view from the sheet actually consulted.

4. Compare the unmarked view with the marked view.

**Expected result.** The circle does not become the only evidence of supposed motion.

5. Record observations and unknowns.

**Expected result.** The note names the consulted media and hash, without changing the source proposal.

A note can describe a compact neighbourhood, possible confusion or contrast limitation.
It distinguishes observation from hypothesis.
An ambiguous proposal stays ambiguous; the program does not automatically reject it.

## 7. Bound resources and troubleshoot

| Item | Retained limit |
|---|---:|
| Windows | `1` |
| Frames per loading | `8` |
| Cards per batch | At most `12` |
| Cards per atlas | At most `4` |
| Sealed external JSON inputs | `4` |
| Execution manifest | At most `1` MiB |
| One JSON size | At most `8` MiB |
| Combined JSON size | At most `32` MiB |
| One FITS copy size | At most `32` MiB |
| Combined copies per loading | At most `256` MiB |
| Monitored duration per batch | At most `600` seconds |
| Process memory | Less than `4` GiB |
| Free RAM | More than `1` GiB |
| Free disk | More than `3` GiB |

These resource bounds apply to monitored trials; the fictional command alone does not provide that guard.
Batches run successively; they do not launch parallel calculations.
The eight copies load once per batch, read-only.
Hashes are checked before and after; copies are never rewritten.
New real media, coordinates, times and notes remain private under `local/`.
Public figures are fictional and have a text description.

| Symptom | Action and checkable result |
|---|---|
| Python not found | Return to installation; check the local environment |
| Output already exists | Choose a new directory; keep previous results |
| History without provenance | Keep the block; do not declare the card inspected |
| Hash differs | Retain the pre-pixel refusal; do not replace the hash |
| Unknown or changed batch | Read the sealed partition; do not choose different proposals after results |
| Detail unreadable in atlas | Open the sheet; name the resolution actually consulted |
| Epoch without retained position | Read context; invent neither a position nor object absence |
| Resource stop | Keep progress and reason; do not retry automatically |

## 8. Outcome and scope

**Fictional exercise executed.** Both batches complete with unchanged copies.
They generate cards and atlases without detection or fitting.
One atlas and one detailed sheet were opened to check reading.
Every generated GIF retains eight frames at `700` milliseconds each, according to file checks.
Their structures were checked; no complete animated playback is claimed.
Previous history remains declared test data, not evidence of a previous real inspection.
Copied records do not represent that many objects or recoveries.

**Real batch review completed.** Every deferred proposal in the selected window was examined through atlases.
The fixed partition is covered once, without repeating the previously inspected REG-12 sample.
Each viewed atlas retains bindings to proposals and media hashes.
Scope remains internal inspection of reduced-resolution atlases, not full native-resolution inspection.
Detailed sheets remain available; they are not all presented as opened.

At the consulted resolution, no distinct natural mover is established.
Contexts show persistent compact or neighbouring sources, noise and contrast variation.
Visible linear structures remain unidentified.
No new distinct candidate or identified physical object is claimed.
These observations prove no absence of faint movers.
They remain in private Codex coordinator notes, linked to the consulted atlases.

Copies, JSON inputs, models, proposals and source decisions stay intact.
No detector, fit or new temporal association is rerun.
Thresholds and caps stay unchanged, without USB access or analysis network.
One launch was refused before FITS access: the embedded manifest had lost its original line endings.
Preserving its exact bytes corrected the binding without changing partition or scientific parameters.
The refusal trace remains retained.

All `574` targeted and historical tests pass.
One expected warning concerns a deliberately truncated fictional FITS, not real copies.
Software checks do not constitute independent astronomical validation.

A complete partition, complete gallery and complete visual review are different states.
Even every atlas consulted does not become full-resolution inspection or a sensitivity measurement.
The Codex coordinator's observations are internal assistant review.
They constitute neither human inspection nor independent scientific validation.
Proposals, their positions and source decisions remain retained.

UTC means Coordinated Universal Time; it remains unqualified here.
**Absolute astrometry** links positions to celestial coordinates; it also remains unqualified.
No external identification, new search, threshold change or COM-01 execution belongs to this step.

**Proposed REG-14, not executed.** Prepare a natural positive control on the local known-comet window.
A **positive control** checks whether a method recovers a known signal under its planned conditions.
Use already authorized local evidence to check eligibility and fix parameters before the trial.
Do not start a new catalogue query, USB access or general survey.
This preparation claims no comet recovery; its mandate and plan must precede execution.

The [tutorial's chapter 119](TUTORIEL.md#119-continue-review-in-batches-without-a-new-search--reg-13) accompanies this exercise.
The [current roadmap](../../ROADMAP.en.md) distinguishes proposed, executed and still-open steps.
Short sentences and the diagram demonstrate neither WCAG compliance, ISO certification nor child understanding.
