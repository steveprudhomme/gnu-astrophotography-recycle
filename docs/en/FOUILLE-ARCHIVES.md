# Search your images for passing objects

[Version française](../FOUILLE-ARCHIVES.md)

**Workshop introduced in R29-C5 (`0.17.0-alpha.1`), retained in `0.17.0-alpha.2`.**
The [French contract](../CONTRAT-FOUILLE-ARCHIVES.md) and its [English version](CONTRAT-FOUILLE-ARCHIVES.md) describe the guarantees and limits.
R29-C1 now requires an exact source match or an explicit mapping table for older relative paths.
Older workshops without this information may be refused. Do not restore matching by the end of a path.
The [copy provenance guide](../PROVENANCE-COPIES.md) and `examples/check_archive_provenance.py` let you repeat the published standalone exercise.
The `--source-map` option takes an explicit JSON mapping table. Repeated keys are refused.
This workshop's recipe already declares the full identifiers. It does not need an extra table.

R29-C2 adds checks before loading: processor limits, local headers, storage format and combined loading budget.
The [loading budget guide](../BUDGET-CHARGEMENT.md) provides a standalone exercise without photos.
The `--maximum-load-mib` option defaults to 256 MiB and requires a positive integer.
The search checks the budget for each window. The gallery checks it separately for each displayed exposure.
Only ordinary, uncompressed 2D FITS images are accepted here.
The model does not measure the whole process's peak memory. Older checkpoints have a different signature and remain preserved.
Panels kept in memory by a large gallery may also need more memory.

R29-C3 also checks the declared hashes of every copy referenced by the candidate reports.
Deferred media still do not read their copies' pixels or actual hashes.
Links reuse the validated absolute paths. See the [consistent gallery guide](../GALERIE-COHERENTE.md).

R29-C4 adds the `temporal_seed_domain` diagnostic without changing track associations.
The [French guide](../PASSAGES-COURTS.md) and its [English version](PASSAGES-COURTS.md) explain why a short passage can remain missed with `search_complete=True`.

This guide shows how to run a search and examine its proposals.
The first workshop uses only invented images. You do not need a telescope or personal files.

A **FITS file** holds an image and information about how it was taken.
An **exposure** is an image recorded while the sensor collects light.
A **session** groups exposures taken under compatible conditions.
A **candidate** is a signal that the program suggests examining.
**Tracking** links several possible positions of an object.

We will create fictional exposures, run a search, open a gallery and read its limits.
A beginner can follow the explanations with an adult's help for installation.
The learning goal of age 10 and up is not a certified school level or a level verified with children.

## 1. Prepare the workshop

You need Windows, PowerShell and the project installed with its dependencies.
First follow the [getting started workshop](../DEMARRER-DE-ZERO.md), then the [installation instructions](../../INSTALL.md).

Open PowerShell in the project's main folder.
This folder contains `pyproject.toml`, `src`, `examples` and `docs`.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$demoScript = Join-Path $projectRoot 'examples\make_archive_demo.py'
& $python -m gar --version
```

**Expected result.** The program displays its version.
The following commands use this same Python, without changing the PowerShell execution policy.

**If the path cannot be found.** Check the current folder and finish the installation.
Do not replace this path with one on a drive that holds your observations.

All workshop outputs stay in `local/`, a private folder ignored by Git.
For the new commands, this folder is relative to the current folder, even with an installed package.
Search commands open only the copies named in their local manifests.
They do not scan the original storage drives.

## 2. Create two invented sessions

A **manifest** is a list that names files and keeps information about them.
The `workset.json` file describes the available copies and their hashes.
A **hash** is a code calculated from a file's contents.
Changed contents produce a different hash.

Choose a new folder:

```powershell
$demoRoot = Join-Path $projectRoot 'local\atelier-fouille-01'
& $python $demoScript $demoRoot
```

**Expected result.** Two folders appear: `development` and `reserved`.
Each holds 20 FITS files of 400 × 400 pixels, an inventory, a copy manifest and the fictional answers.

The images contain fixed stars, a moving point, a moving diffuse shape, a faint object and an isolated streak.
The two sessions use different random seeds.
A **seed** lets us generate exactly the same images again.

| File | Purpose |
|---|---|
| `inventory.json` | List of the session's exposures. |
| `workset.json` | List of copies and their hashes. |
| `truth.json` | Invented answers, kept separate. |
| `recipe.json`, in the workshop's main folder | Recipe fixed before analysing the two sessions. |

`development` is used to examine how the program works.
`reserved` checks the same choices on other images.
The search program does not receive `truth.json`.
The answers are used to assess results after the search.

**Small check.** Open both file lists and count the FITS files.
Find 20 exposures in each `copies` folder.
Do not move the files: their paths and hashes are needed to repeat the work.

**If the folder already exists.** Choose `atelier-fouille-02` for a new run.
The generator refuses to overwrite an earlier experiment.

## 3. Run a first archive search

**Registration** places the stars from several exposures in a shared coordinate system.
The program keeps coordinates in the original images for measured positions.
Aligned images and adjusted brightness also help with visual review.

Prepare the paths for the development session:

```powershell
$development = Join-Path $demoRoot 'development'
$inventory = Join-Path $development 'inventory.json'
$workset = Join-Path $development 'workset.json'
$surveyOutput = Join-Path $development 'fouille-01'
$galleryOutput = Join-Path $development 'galerie-01'
& $python -m gar archive-survey $inventory --workset $workset --output $surveyOutput --gallery $galleryOutput
$LASTEXITCODE
```

**Expected result.** A report appears in `fouille-01/survey.json`.
The gallery contains `index.html`, `index.md`, `gallery.json` and one report per candidate.
The number of proposals depends on the profile and version used.
Do not replace the observed result with an expected number of discoveries.

By default, the search uses three families: moving points, diffuse shapes and streaks.
The shift-and-stack search is not enabled by default.

| Exit code | What should you do? |
|---|---|
| `0` | Read the report: the inventoried records were processed within this exploratory search domain. |
| `2` | Read the refusals or partial processing recorded in the report. |
| `1` | Read the error message and correct the input, path or output. |

Exit code `0` does not certify the clock, sky measurements or candidate reliability.

## 4. Watch movement without confusing an image with proof

![Entirely fictional example: twenty thumbnails in a fixed field show a circled point moving relative to the other stars](../images/exemple-fouille-fictive.png)

**Read without the image.** Read the thumbnails from left to right, then from top to bottom.
The circle marks the proposed moving point's position in each exposure.
The point moves to the right and slightly downwards.
The other stars change position much less.
The field stays fixed: each thumbnail is not centred again on the moving point.

This contact sheet comes from fictional FITS files that were actually generated and analysed.
It is not a Seestar observation or a fabricated screenshot.
Contrast is adjusted for display; the original FITS pixels remain unchanged.
The displayed times are fictional and declared, without any measurement of a real clock.

[View the fictional GIF, the animated equivalent of this contact sheet](../images/exemple-fouille-fictive.gif).
It plays at 0.7 seconds per exposure. This timing does not represent a celestial object's real speed.
The contact sheet and this text explain the movement without playing the animation.

In the gallery from your own run, open the page:

```powershell
Invoke-Item -LiteralPath (Join-Path $galleryOutput 'index.html')
```

For each candidate report, consider these questions:

1. Does the signal remain visible in several exposures?
2. Does it move relative to nearby stars?
3. Does the path look consistent, or does it jump between different stars?
4. Is the signal near an image edge, a bright star or a defect?
5. Do the coordinates come from measured centres or predicted positions?

A streak in one exposure could be a satellite, an aircraft or an image defect.
A circle on a thumbnail is a program proposal, not an astronomical confirmation.

## 5. Read measurements and deferred images

Candidate reports give the `x` and `y` positions in the original images.
These coordinates start at zero.
A **pixel** is one cell in an image. A speed in pixels per declared second is not yet a speed across the sky.

The report keeps declared times, reasons for interest or doubt, the profile used and the copies' hashes.
An aligned view is provided only when the models and coordinates use a shared reference.
Models from different windows are not mixed to make an aligned animation.

By default, media are produced for the first 12 selected proposals.
Ranking uses the number of positions, then the type and identifier.
This ranking is not a probability of reliability.
All other proposals keep their reports and measurements: their media status is **deferred**.

Read the actual counts:

```powershell
$galleryReport = Get-Content -LiteralPath (Join-Path $galleryOutput 'gallery.json') -Raw | ConvertFrom-Json
$galleryReport | Select-Object candidate_count, rendered_candidate_count, deferred_candidate_count
```

To produce media for a deferred candidate, copy its exact identifier from its report.
Replace `IDENTIFIANT_A_COPIER` in this example:

```powershell
$chosenCandidate = 'IDENTIFIANT_A_COPIER'
$surveyFile = Join-Path $surveyOutput 'survey.json'
$extraGallery = Join-Path $development 'galerie-candidat-01'
& $python -m gar archive-gallery $surveyFile --output $extraGallery --candidate $chosenCandidate
```

**Expected result.** The new registry keeps all proposals.
Only the requested media are produced; the others remain deferred.
The copies must still be present and their hashes must match.
If a private experiment removed its temporary copies, copy them again using its verified procedure before this step.

To create only the reports, without opening pixels:

```powershell
$textGallery = Join-Path $development 'galerie-texte-01'
& $python -m gar archive-gallery $surveyFile --output $textGallery --media-limit 0
```

## 6. Understand what was covered

The **search domain** includes the shapes, speeds and conditions examined by a profile.
**Coverage** also describes the files, time intervals and image areas actually used.
A refused image must not silently disappear from the count.

```powershell
$surveyFile = Join-Path $surveyOutput 'survey.json'
$survey = Get-Content -LiteralPath $surveyFile -Raw | ConvertFrom-Json
$survey.summary
$survey.inventory_records | Group-Object status | Select-Object Name, Count
```

| Report field | Simple meaning |
|---|---|
| `inventory_records` | Number of records the program must account for. |
| `analysed_unique_frames` | Number of distinct exposures analysed. |
| `partial_unique_frames` | Number of exposures whose processing remains partial. |
| `candidate_count` | Number of proposals kept after grouping compatible occurrences. |
| `profile_frame_states` | Search states, reported separately for each profile. |
| `all_inventory_records_accounted_for` | Each inventoried record has a state. |
| `archive_fully_analysed` | All records in this inventory have the analysed state. |

A file may remain unprocessed because its copy is missing, its format is unsupported or registration fails.
Complete processing still applies only to the domains and criteria listed in the report.
A result without candidates does not prove that the archive contains no moving objects.

Grouping uses local manifests and the copies' headers.
An uncertain time may still allow visual examination or some streak searches.
It may prevent a time-based association or a precise identification.

## 7. Resume after a stop

A **checkpoint** keeps the results of completed windows.
A **window** is a limited group of exposures examined together.
The program processes sessions through overlapping windows. It does not limit the whole session to eight exposures.

To resume the same run, keep its code, parameters, copies and manifests unchanged:

```powershell
& $python -m gar archive-survey $inventory --workset $workset --output $surveyOutput --resume
```

This command does not add `--gallery`: an existing gallery must not be overwritten.
After resuming, use `archive-gallery` to create a gallery in a new folder if needed.

**If resuming is refused.** The message reports different inputs, parameters, intermediate results or source files.
Keep the previous folder and choose a new output for a new experiment.
Do not alter the checkpoint's hashes to bypass this refusal.

## 8. Choose another profile without deleting the earlier one

Normal mode requires reserved registration checks, separate from the stars used to fit the model.
Exploratory mode allows a weaker check, described separately.
Its result does not become a scientific qualification.
Historical engines and strict refusals remain preserved.

To try this mode on the same copies, choose new outputs:

```powershell
$exploratoryOutput = Join-Path $development 'fouille-exploratoire-01'
$exploratoryGallery = Join-Path $development 'galerie-exploratoire-01'
& $python -m gar archive-survey $inventory --workset $workset --output $exploratoryOutput --gallery $exploratoryGallery --exploratory-registration
```

The `--shift-stack` option enables an extra collective search on a limited grid of shifts.
The program shifts and adds images along several assumed paths.
A position predicted by this method is not a centre detected independently in each exposure.

```powershell
$deepOutput = Join-Path $development 'fouille-collective-01'
$deepGallery = Join-Path $development 'galerie-collective-01'
& $python -m gar archive-survey $inventory --workset $workset --output $deepOutput --gallery $deepGallery --shift-stack
```

This search may produce many proposals unmatched to the injected objects.
It is not enabled by default, and its grid does not cover all possible speeds.
The threshold of five times the noise applies to different statistics in different profiles.
Identical numbers therefore do not guarantee the same false alarms.

## 9. What the fictional trial taught us

**C5 verification, December 2, 2026.** The normal recipe, without the collective profile, analyses twenty of twenty frames in each split.
It produces 378 development proposals and 279 reserved-set proposals; three media entries are selected per split.
These counts are neither discoveries nor recovery or false-alert rates.
Profiles, seeds and thresholds remain frozen. The following summary preserves a different historical trial with the collective profile.

A preserved trial used strict mode with the collective search enabled.
Its two sessions of 20 exposures were generated before analysis.
No settings were then chosen to make a failure on the reserved set disappear.

| Observed result | Development | Reserved set |
|---|---|---|
| Exposures analysed | 20 of 20 | 20 of 20 |
| Proposals, all profiles | 3 040 | 2 850 |
| Moving point recovered | 20 positions of 20, point profile | 20 positions of 20, point profile |
| Moving diffuse shape recovered | 20 positions of 20, point profile | 20 positions of 20, point profile |
| Faint object proposed collectively | 8 predicted positions of 8 | 12 predicted positions of 12 |
| Isolated streak recovered | No | No |
| Proposals unmatched to the injected moving objects under the criterion below | 3 030 | 2 837 |

The diffuse profile itself produced no candidate in this trial.
The point profile recovered the diffuse shape. A generated shape does not guarantee which profile will find it.
The missed streak and the many unmatched proposals remain in the report.
They show why counting proposals is not enough to claim a reliable search.

Comparison with the answers required at least three shared exposures and 70% of positions within three native pixels of the injected object.
This criterion was fixed after the proposal counts were known, but before matching proposals to the answer positions.
It was not a criterion chosen before any results were read.
The planned match for an isolated streak used a five-pixel radius; none was proposed here.

These numbers describe this preserved fictional trial, with its code and parameters.
They do not measure false alarms in the real archive or the Seestar's general performance.
The current normal command does not enable the collective profile. Do not expect these same counts from it.

## 10. Repeat the workshop with one command

The generator has a shortcut that creates both sessions, then analyses them:

```powershell
$anotherDemo = Join-Path $projectRoot 'local\atelier-fouille-complet-01'
& $python $demoScript $anotherDemo --run --gallery-limit 12
```

Choose a new folder, even if the first workshop still exists.
The shortcut uses the three normal profiles.
For another explicit trial, `--exploratory` selects exploratory registration and `--deep` enables the collective profile.
Keep the previous outputs to compare results.

## 11. Move to real copies and identification

For observations, use an inventory and copy manifests already prepared through the project's procedure.
Do not replace copy paths with paths to the originals.
Paths, times, coordinates, reports and new real media remain private.

The usual private root is `local/`.
Another destination must be dedicated and explicitly allowed in the project's local registry.
The `--local-root` option is not permission to write to a source drive.
Disk capacity and memory limit batch size. Measure them before extending processing to the whole archive.

The `archive-survey` command can read references prepared offline through `--references`.
General candidates currently have pixel coordinates, without automatic qualified celestial composition.
A reference file alone therefore cannot identify them.
It does not automatically send images, times or coordinates to an external service.
An **ephemeris** gives an object's predicted position at a given date.
Comparing several positions and their uncertainties helps assess a possible match.

A geocentric match uses the centre of the Earth as the observer.
It may be too approximate for a measurement from a precise location on Earth.
Satellites also require orbital elements suited to the photo dates and checked orbit propagation.
This workshop does not provide a certified satellite identification.

Without a match, keep the status “unidentified”.
This status does not announce a new asteroid, a new comet or a discovery.
The [general tutorial](../TUTORIEL.md) and [tracking roadmap](../../ROADMAP.md#tracking-des-objets-mobiles) keep the results and remaining steps.

## 12. Check before sharing

Read the candidate reports. Distinguish fictional images, real observations and predicted positions.
Check that each animation has a fixed contact sheet and a written explanation.
Share only this workshop's fictional illustrations, or items whose publication has been specifically authorised.
Do not upload the `local/` folder to GitHub.

This guide and its two fictional media are project creations, under GPL-3.0-or-later.
The explanations follow the [project's accessible writing rules](../REDACTION-ACCESSIBLE.md).
Applying these rules does not replace a full WCAG audit or a comprehension trial with children.
