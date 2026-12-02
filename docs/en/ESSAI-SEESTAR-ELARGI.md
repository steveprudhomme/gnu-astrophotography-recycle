# Examining several Seestar series

[Version française](../ESSAI-SEESTAR-ELARGI.md).

This workshop teaches how to process several series with the same rules.
A **frame** is an image taken during an exposure. Here, a **series** contains eight chosen frames.
A **candidate** is a proposed trajectory. It still needs checking; its identity is not known automatically.

The [initial plan](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/29665f336818ed048701ad0f0bb1c185101b8b68) fixes selections before searches.
An [addition published before its code](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/4d3f67741de71c448d955bd5a32c0e376a273272) adds the public copying command.

## Understanding the comparison

Imagine four short films of the sky. The program looks for points changing position between their images.
It uses two profiles, meaning two identified sets of rules.
The reference compares peaks within a neighbourhood of five reduced cells. The variant uses three.
A reduced cell groups 2 × 2 original pixels. The [neighbourhood guide](VOISINAGE-REDUIT.md) explains this difference.
The brightness threshold remains five times the noise. The profiles' other rules remain unchanged.

A **window** is part of a session. We fix two starts: zero and 2400 seconds from the first frame.
In each window, we choose the frames nearest the eight landmarks spaced five minutes apart.
The same frame cannot belong to both windows of a session.
A refusal remains preserved. The program does not choose a more favourable window after the result.

## Preparing the tools

Follow the [installation path from the beginning](DEMARRER-DE-ZERO.md), with the drawing tools.
Open PowerShell in the project. Use output names not yet used, in `local/`.
This directory keeps working data off GitHub.
A **hash** is a code calculated from a file. It allows checking that a copy has the same contents.

## 1. Making an entirely fictional exercise

```powershell
.\.venv\Scripts\python.exe examples/make_survey_demo.py local/atelier-series-entree
```

The command makes two sessions of sixteen images. It prepares four series and their verified copies.
Stars and the moving point are invented. The specified motion is 30 arcseconds per hour.
An arcsecond is a very small unit of angle in the sky.
The added point's height is 240 in native pixels. This number is not an astronomical magnitude.

**Check:** the directories contain `plan/plan.json`, `worksets.json` and the copies.
A **workset** is a batch of verified copies with its preserved headers.
Seeds 2026112701 and 2026112702 fix the random numbers for this exercise.

## 2. Searching for trajectories

```powershell
.\.venv\Scripts\python.exe examples/seestar_survey.py run local/atelier-series-entree/plan/plan.json local/atelier-series-entree/worksets.json local/atelier-series-analyse
```

The program aligns images using stars, then preserves the alignment models.
Both profiles use the same images and models. They receive no expected position for the fictional point.
Each series produces a candidate report and a hash. The review also preserves refusals.

**Check:** `survey.json` indicates `status: complete` and `inputs_unchanged: true`.
Exit code 2 indicates an unavailable selection or search. Code 1 indicates an error.
Code 0 indicates that the intended searches finished, even without a candidate.

## 3. Drawing the results

```powershell
.\.venv\Scripts\python.exe examples/plot_seestar_survey.py local/atelier-series-analyse/survey.json local/atelier-series-figures
```

The drawing checks linked files. It does not rerun detection, alignment or trajectory search.
Aligned images are calculated for display. Measurements still come from the original working pixels.

![Entirely fictional review: each profile proposes one candidate in each of the four series](../images/exemple-essai-elargi-bilan.png)

**Read without the image.** Rows S01 to S04 each have one candidate in both columns.
The same object may appear in both profiles and several windows. These eight occurrences are not eight distinct objects.

![First fictional frame with raw and aligned views, with a circle around the candidate measurement](../images/exemple-essai-elargi-premiere.png)

**Read without the image.** Both panels show the same frame. The numbered circle marks a measurement retained in a trajectory.
Shared contrast helps reading. It does not turn brightness into a calibrated measurement.

![Eight fictional thumbnails: the circled point moves right and up near a fixed star](../images/exemple-essai-elargi-mobile.png)

**Read without the image.** The upper point moves across frames. The stronger point below stays almost fixed after alignment.
The circle follows the candidate measurement. This illustration is calculated on invented images, without a fabricated screenshot.

[Open the fictional GIF of the eight frames](../images/exemple-essai-elargi-animation.gif).
The animation is optional. Static views and descriptions also provide the result.
A view lasts 600 milliseconds in the GIF; fictional frames are spaced five minutes apart.

**Small question.** Why can we not add both columns to count objects?
**Answer.** Both profiles examine the same images and may propose the same moving point.

## 4. Preparing real copies from an existing manifest

A **manifest** is a list of files with their metadata and hashes.
This command consults that local list. It does not explore the original drive.
Replace `local/mon-inventaire/manifest.json` with your archive manifest.

```powershell
.\.venv\Scripts\python.exe examples/seestar_survey.py plan local/mon-inventaire/manifest.json local/mes-series-plan
```

The plan ranks the first two sessions by decreasing frame count, then identifier.
In each window, it chooses the frame nearest each landmark.
It breaks ties by date, then frame identifier.
It requires eight individual primary images, distinct contents and spacing of 240 to 360 seconds.
Total duration must remain between 1800 and 2700 declared seconds.

**Check:** `selection_available` equals `true` for usable windows.
This selection does not yet prove that sources are present or that their alignment will succeed.

To reuse existing copies, create the file `local/mes-copies-connues.json`.
This local file may contain:

```json
{
  "survey_copy_cache_version": "1.0",
  "worksets": ["local/une-serie-verifiee/workset.json"]
}
```

The following command copies only the selected paths. It opens sources read-only.
It checks their contents before and after copying. It writes results only into the new local directory.

```powershell
.\.venv\Scripts\python.exe examples/copy_survey_worksets.py local/mes-series-plan/plan.json local/mes-series-copies --cache local/mes-copies-connues.json
```

If you have no known copy, remove `--cache local/mes-copies-connues.json` from this command.
The program prefers a local copy with the same hash. It does not silently replace a modified local copy.
Without a matching known copy, it reads only the exact path of the selected source.
Do not create this file or a report on the USB drive.

## 5. Analysing real series and keeping their figures private

```powershell
.\.venv\Scripts\python.exe examples/seestar_survey.py run local/mes-series-plan/plan.json local/mes-series-copies/worksets.json local/mes-series-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_survey.py local/mes-series-analyse/survey.json local/mes-series-figures
```

These two commands work on local copies. The original drive is no longer needed.
New real reports, coordinates, headers and images remain in `local/`.
The five old real media authorized under CC0 retain their notice; this exception covers no new files.

## Result of the first real trial

The four planned windows contain 32 distinct frames from two sessions of the same field.
All four alignments and both profiles' searches are available.
Each series gives **zero candidates in each profile**. No artificial point was added to the real images.

This result does not demonstrate that the archives contain no moving object.
We examine eight spaced frames in each window, rather than all frames in the manifest.
The two sessions provide no evidence across several independent fields or nights.
No known natural moving object served as a positive control. We therefore cannot measure real sensitivity here.
Without an independent reference, we also do not measure the false-alarm rate.
The profile seeks nominal speeds from 5 to 120 arcseconds per hour.
In particular, it requires six measurements covering at least 1800 seconds. Not every type of motion is therefore covered.

## Reading reports and resolving an error

In `summary.csv`, a count of `0` means a search completed without a candidate.
An empty cell corresponds to an unknown count. Consult the refusal reason in the JSON report.
`elapsed_seconds` gives the time measured to prepare and compare a pair of profiles.
`input_bytes` gives the cumulative size of the eight copies. It does not count all repeated reads or disk traffic.
These local measurements do not yet allow predicting the cost of an entire archive.

- Existing destination: choose a new name; preserve old results.
- Missing source or different hash: keep the series unavailable; check the source without modifying it.
- Refused alignment: preserve its checks; do not replace the model using an object's expected position.
- Limit exceeded: keep the refusal; do not truncate sources or increase the limit after the result.
- Candidate present: examine its thumbnails and other evidence. A GIF alone does not confirm an astronomical identity.

The learning path applies the [accessible writing guide](REDACTION-ACCESSIBLE.md).
Times, scale and photometry remain to be qualified. No complete audit or trial with a child is claimed.

## Checks and reproduction

The complete suite gives **689 passing tests in 367.19 seconds**, including 21 new fictional tests.
The guide's seven commands return zero. The three static images are inspected; the GIF has eight views of 600 ms.

Reproduction from the clean commit `86410ab` confirms the same selections and models.
The 32 fictional sources, their 32 copies and the 32 new real copies are identical.
The eight comparison reports give the same measurements and proposals for the sixteen searches.
Their complete contents differ in paths and computation times; equal durations are not required.
The 58 media are identical, including the four public files.
The 461 monitored old files and five CC0 media remain intact.
This reproduction does not read the USB drive or rewrite any real pixel.

The audit checks 271 public files, their notices and links, and the seven commands.
The 102 checked old Python files remain unchanged, except for version metadata.
Four Photutils sources remain pinned. Public, Python and installed versions agree.
The coordinator performs the review; it is not an independent validation.

The [integration proposal No. 10](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/10) gathers the batch's 22 reviewed files.
The described tests are local. After integration, compare `main` on GitHub, the remote reference and the local copy.
