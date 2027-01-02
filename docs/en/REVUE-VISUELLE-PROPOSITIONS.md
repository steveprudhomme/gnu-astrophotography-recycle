# Review proposals without rerunning the search

[Version française](../REVUE-VISUELLE-PROPOSITIONS.md).

**Goal.** Read proposals retained by REG-11 and inspect a visual sample fixed before image reading.
A **proposal** is a signal to review, not an identified object or discovery.
A **frame** is an image taken during one exposure.
This guide accompanies `0.17.0-alpha.53`, package equivalent `0.17.0a53`.
**Status: fictional exercise and bounded real review completed; unconfirmed proposals and deferred cards retained.**

The [REG-12 plan](../../ROADMAP.en.md#reg-12--bounded-visual-proposal-review-1-january-2027) was published before coding.
The coordinator reread the private Google Drive guide; its private content is not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The path targets beginners aged 10 and up with support; no child trial is claimed.

## 1. Understand what review can show

REG-11 searched eight local frames for passages.
Its proposals reproduce signals already recorded for this window.
REG-12 keeps those proposals and models, then prepares them for reading.
A **frozen model** is a previously recorded rotation and translation; review does not recalculate it.

| Item | What it shows | What it does not prove alone |
|---|---|---|
| Complete registry | All retained proposals | All images visually inspected |
| Shared detection | One recorded index used by several proposals | One physical object |
| First-frame neighbour | The nearest same-profile detection | A fixed star or identity |
| Static sheet | All eight frames in shared crops | A new measurement |
| GIF | The same sequence of views | A real physical speed |

A **detection** means a position already supplied by the report.
A **profile** is a search method and its retained parameters.
An **artifact** is a signal produced by the image or processing.
A misleading association can link different sources and create an impression of motion.
Review retains observations and unknowns; it does not automatically reject a proposal.

![Fictional diagram: complete registry, selection of at most twelve cards, eight frames per card and cautious review](../images/revue-visuelle-propositions.svg)

**Read without the image.** The program rereads frozen proposals.
It retains the complete registry, describes shared detections and fixes a sample of at most twelve cards.
Each card shows all eight frames, including those without a retained proposal position.
The unmarked native view accompanies the marked copy and the registered view.
The coordinator inspects cards and notes what remains unknown.
The diagram explains the method; it shows no photograph or real conclusion.

## 2. Preserve inputs

The reader checks four **JSON** files, which contain named values.
It links the REG-11 result, frozen search, manifest and REG-09 contract.
A **hash** summarizes file bytes to check that the file remains identical.
Hash links fix expected inputs.

The order of eight copies, their identities and models remain unchanged.
The program uses only the eight local paths already selected.
It does not scan an archive or follow old external source paths.
Copies are read, never modified; no USB access is used.

The historical loader checks headers, then decodes each copy once.
**Decode** means turning FITS bytes into values usable for display.
Copy hashes are checked before and after.
Review calls no detector, stellar fit, new temporal association or catalogue request.

## 3. Read descriptions without creating a new gate

### Shared detections

A detection identity combines its profile, frame and recorded index.
If two proposals use this exact identity, the registry retains their sharing.
The program does not merge them into an object.
Indices from different profiles are not confused.

### Neighbour in the first frame

For a multi-frame proposal, the program describes the nearest same-profile detection in the first frame.
Distances use the common reference system, in **native pixels**.
A native pixel belongs to the original image coordinate system.
The **common reference system** lets positions be compared across frames using retained models.

This description adds no distance threshold or admission rule.
A nearby feature does not prove that the proposal comes from a fixed star.
Different neighbours can flag an association to examine, without alone establishing a false positive.
Source positions remain intact.

## 4. Understand selection and display

Selection is fixed before reading pixels, with at most `12` cards.
The historical media cap remains unchanged.

1. Sort streaks by identifier.
2. Fill remaining slots with proposals supported by the most frames.
3. Break ties by increasing residual, then lexical identifier.

A **residual** is the departure from the previously calculated path; review does not refit it.
Lexical order follows identifier characters.
Ranking represents neither probability nor scientific admission.
Other proposals remain in the registry with visual review deferred.

Each card contains all eight frames, including those without a retained proposal position.
No retained proposal position does not mean that the detector catalogue is empty.
It does not establish that no object exists in the pixels.
Labels distinguish a retained position from context without a retained position.

| View | Use | Limit |
|---|---|---|
| Unmarked native | See the signal without an overlaid circle | Crop resampled for display |
| Marked native | Locate supplied positions | Circles are not uncertainty values |
| Registered | Compare matching field regions | Display interpolation, not a new measurement |

A **crop** is the region shown around a proposal.
It remains shared across frames; each image is not recentered on the proposed point.
**Contrast** makes intensities easier to read; it stays fixed from the first usable crop.
**Interpolation** calculates values to draw a view; it changes neither the FITS nor measurements.
GIF playback uses an artificial cadence of `700` milliseconds per frame.
This cadence is neither the actual frame interval nor a physical speed.

## 5. Repeat the entirely fictional exercise

**Audience.** Supported beginners who want to learn card reading without opening the user's photographs.
**Prerequisites.** A local repository copy, PowerShell and the Python environment from the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new; keep previous results.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/proposal_review_demo.py --output local/reg12-review-demo
```

**Expected result.** The exercise supplies entirely fictional images and positions.
It searches for no new detection and recalculates no model.
The output stays in `local/reg12-review-demo`.

2. Display a result summary.

```powershell
$result = Get-Content -LiteralPath local/reg12-review-demo/review/result.json -Raw | ConvertFrom-Json
$result | Select-Object status, decoded_frames, detector_calls, registration_fit_calls | Format-List
$result.registry | Select-Object proposal_count, selected_proposal_ids, deferred_count | Format-List
$result.gallery | Select-Object generated_count | Format-List
```

**Expected result.** The program displays `complete`, eight decodes, zero detector calls and zero fits.
The registry contains `3` proposals, selected in order `P0003`, `P0002`, `P0001`; none is deferred in this exercise.
The gallery contains `3` generated cards.
These positions are supplied by the example; they are not detector outputs.

3. Display the frozen registry hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg12-review-demo/review/review.json
```

**Expected result.** The `Hash` field matches `registry_sha256` in the complete result, ignoring letter case.
The registry is frozen before reading pixels.
The `review/progress.json` file keeps recorded stages.

The [demonstration sources](../../examples/proposal_review_demo.py) and [tests](../../tests/test_proposal_review.py) remain available.
The same commands, examples, units and limits apply to the French path.

### Find reports and fields

`review/result.json` uses schema `gar-bounded-proposal-review-run-1`.
Its `registry` field contains the frozen registry, also saved as `review/review.json`.
`registry_sha256` records its hash.
`registry.proposals` retains every proposal, including those whose visual review is deferred.
`selected_proposal_ids` gives the fixed sample; `deferred_count` keeps the remaining count visible.
Each row retains `recorded_epochs`, `context_only_epochs`, `reference_neighbours` and `other_proposals_sharing_detections`.
Epoch indices start at zero; a displayed frame number starts at one.

`gallery.generated_count` counts produced cards, not inspected cards.
`review/gallery/index.md` links the sheets and GIFs.
`review/gallery/gallery.json` retains each card's media paths and display settings.
Each entry includes `represented_epochs`, `epoch_contexts`, `playback_milliseconds`, `display_resampled` and `native_measurements_recomputed`.
In `epoch_contexts`, `retained_position_count=0` means that no source proposal position was supplied for that epoch.

`detector_calls=0` and `registration_fit_calls=0` confirm that this review performs no new detection or registration fit.
`human_review_performed=false` means the generator does not claim human inspection.
The coordinator's later visual notes remain separate from the frozen registry.

Exit code `0` means selected media were generated and copies stayed intact.
Code `2` retains a media refusal or changed input.
Invalid input produces failure code `1`.
None of these codes identifies an object.

## 6. Inspect a card cautiously

1. Read the proposal and its recorded positions.

**Expected result.** Frames with and without retained positions are distinguished.

2. Open the static sheet.

**Expected result.** All eight frames are available with native and registered views.

3. Compare the unmarked view with the marked view.

**Expected result.** The circle does not hide the only evidence consulted.

4. Read the GIF after the static sheet.

**Expected result.** The reader knows its artificial cadence and the frames without retained positions.

5. Record observations and unknowns.

**Expected result.** The note names viewed media and changes no source position.

A note can describe a visible shape, confusion between sources or a contrast limit.
It must distinguish observations from proposed explanations.
An isolated trail may come from a satellite, aircraft or artifact.
Internal reading does not confirm its identity.

## 7. Limit resources and troubleshoot

| Item | Retained limit |
|---|---:|
| Windows | `1` |
| Frames | `8` |
| Visual cards | At most `12` |
| Sealed JSON inputs | `4` |
| One JSON file | At most `8` MiB |
| Combined JSON size | At most `32` MiB |
| One FITS copy | At most `32` MiB |
| Combined copy size | At most `256` MiB |
| Monitored duration | At most `600` seconds |
| Process memory | Less than `4` GiB |
| Free RAM | More than `1` GiB |
| Free disk | More than `3` GiB |

The [REG-12 reader](../../examples/run_proposal_review.py) uses a new local output directory.
Historical search thresholds and caps remain unchanged; no search is rerun.
Real media and detailed conclusions remain private under `local/`.
Public illustrations are fictional and have a text description.

| Symptom | Action and checkable result |
|---|---|
| Python not found | Return to installation; check the local environment |
| Output already exists | Choose another new directory; keep previous results |
| Hash or source differs | Keep the pre-pixel refusal; do not replace the hash |
| Deferred card | Read its registry entry; do not claim its images were inspected |
| Frame without a position | Read the context; do not invent a detection |
| Circle hides a feature | Read the unmarked native view |
| Apparent motion in GIF | Check crop, registration, contrast and contexts without retained positions on the static sheet |
| Resource stop | Keep the trace and reason; do not retry automatically |

## 8. Outcome and limits

**Fictional exercise executed.** All three sheets were opened and inspected.
`P0003` shows the synthetic trail in the fourth frame, with the other frames retained as context.
`P0002` shows a fixed bright source while supplied markers drift.
`P0001` shows the moving Gaussian point; frames three and six remain visible without retained positions.
All three GIF files contain eight frames at `700` milliseconds each.
Their frame counts and durations were checked from the files.
This demonstrates display reading, not detector recovery or measured astronomical sensitivity.

**Bounded real review completed.** The registry retains every source proposal.
The selected sample's media were generated, then its static sheets were inspected by the Codex coordinator.
All eight epochs are represented, including context without a recorded position.
An isolated linear trace is visible in one frame; it remains unidentified.
Reviewed point associations remain ambiguous near compact or neighbouring sources.
This review establishes no distinct natural mover.
Other proposals remain visually deferred.

Copies, JSON inputs, models and source proposals remain intact; no detector or fit is rerun.
Thresholds and caps stay unchanged, without USB access or analysis network.
The coordinator's visual notes remain in a private file separate from the frozen registry.
They describe internal Codex inspection, not human inspection or independent validation.
The generator retains `human_review_performed=false`.
GIF files receive structure and cadence checks; no complete animated playback is claimed.
All `547` software tests pass.
One expected warning comes from a truncated fictional FITS test, not an error on real copies.

A produced card, an opened card and an understood proposal are different states.
A complete registry does not constitute complete visual review.
A descriptive neighbour does not qualify a fixed star or identity.
Internal review does not constitute independent scientific validation.

UTC means Coordinated Universal Time; it remains unqualified here.
**Absolute astrometry** links positions to celestial coordinates; it also remains unqualified.
No external identification, new search, threshold change or COM-01 execution belongs to this step.

**Proposed REG-13, not executed.** Extend visual review to deferred proposals in successive batches of at most twelve cards.
Fix each batch's membership before reading, without rerunning detectors or changing thresholds and caps.
Retain unknowns. This extension needs its own mandate and published plan.

The [tutorial's chapter 118](TUTORIEL.md#118-review-proposals-without-rerunning-the-search--reg-12) accompanies this exercise.
The [current roadmap](../../ROADMAP.en.md) distinguishes proposed, executed and still-open steps.
Short sentences and the diagram demonstrate neither WCAG compliance, ISO certification nor child understanding.
