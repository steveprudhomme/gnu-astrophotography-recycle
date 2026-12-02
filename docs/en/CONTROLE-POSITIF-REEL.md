# Preparing a control with a known moving object

[Version française](../CONTROLE-POSITIF-REEL.md).

A **positive control** is a trial where we know that an object being sought is present.
It checks whether the program recovers it. Preparing it does not mean that it succeeded.
This batch preserves the thresholds and engines. It runs no detection, alignment or trajectory search.

The [initial plan](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/3799e33efbe9eca366099ad35312bf837b5c672c) precedes the code.
The [addition about copies](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/a3b66df0ba95153cf96d64f6431add1aeea0a1f8) also precedes its implementation.

## Understanding the words

A **comet** has a nucleus and may develop a diffuse envelope of gas and dust.
In our images, we would look for a bright central landmark, sometimes called the apparent nucleus.
A visible central patch does not necessarily resolve the solid nucleus. [NASA's introduction to comets](https://science.nasa.gov/solar-system/comets/facts/) explains these structures.

An **ephemeris** is a table predicting positions and movements for chosen dates.
**Astrometry** measures the positions of objects in the sky. Qualification gathers evidence that this measurement suits its intended use.
A **geocentric** reference describes what would be observed from the centre of the Earth.
It differs from a reference calculated for your exact location.
**UTC** is an international time reference. We do not assume that the telescope's clock has been checked.

A **frame** is an image taken during an exposure. **Cadence** describes the intervals between frames.
The preserved profile requires eight frames, spaced 240 to 360 seconds apart, over 1800 to 2700 declared seconds.
Its nominal speed domain remains **5 to 120 arcseconds per hour**.
An arcsecond is a very small unit of angle in the sky.

## Preparing the workshop

Follow the [beginner's path](DEMARRER-DE-ZERO.md), with the drawing tools.
Open PowerShell in the project. Choose output names not yet used in `local/`.
This directory keeps working files off GitHub.
A **hash** is a code calculated from a file's contents; it helps check its integrity.

## 1. Making an entirely fictional example

```powershell
.\.venv\Scripts\python.exe examples/make_positive_control_demo.py local/controle-entree
```

The command invents eight Bayer images, an inventory and a local reference.
A **Bayer** image preserves measurements from the sensor's coloured cells before a colour image is created.
The invented diffuse point moves at 250 arcseconds per hour. Its reference is also invented.
Seed 2026112801 fixes the random numbers. No call to NASA or any other service is made.

**Check:** the directory contains `plan/plan.json`, `copies/copies.json` and `reference/reference.json`.
The comet name used in this exercise is a teaching label; its images and positions are fictional.

## 2. Assessing the preparation

```powershell
.\.venv\Scripts\python.exe examples/prepare_positive_control.py assess local/controle-entree/plan/plan.json local/controle-entree/copies/copies.json local/controle-preparation --reference local/controle-entree/reference/reference.json
```

Copies and linked files are checked before the review.
An intact copy and a group eligible for the engine are two different conditions.
The program keeps verified, refused and unknown states separate.

**Check:** `preparation.json` indicates `blocked_outside_rate` and `positive_control_validated: false`.
Exit code **2 is expected**. It preserves a preparation that does not yet validate the control.
Code 1 indicates an error. A file with `status: complete` may contain a correctly established refusal.

## 3. Drawing the conditions and views

```powershell
.\.venv\Scripts\python.exe examples/plot_positive_control.py local/controle-preparation/preparation.json local/controle-figures
```

The drawing rereads the evidence. It performs no download or moving-object search.

![Fictional example: cadence and copies checked, incompatible speed and positive control not validated](../images/exemple-controle-positif-conditions.png)

**Read without the image.** Cadence, copies and the configuration contract give “yes”.
Compatible speed and validated positive control give “no”.
Clock, astrometry and nucleus are not qualified. This does not prove a faulty clock or an absent nucleus.

![Fictional speed of 250 for all eight frames, above the preserved domain of 5 to 120 arcseconds per hour](../images/exemple-controle-positif-rates.png)

**Read without the image.** All eight points equal 250. Dotted lines bound the domain from 5 to 120.
All points lie above this domain. We preserve the refusal without changing a limit.

![Eight entirely fictional views with a diffuse patch moving through a star field](../images/exemple-controle-positif-views.png)

**Read without the image.** The diffuse patch moves right. Stars keep their positions in this construction.
The views are raw, with shared contrast and no alignment. They are calculated images, not screenshots.
The visible presence of an invented point does not demonstrate its detection by the engine.

**Small question.** Can a clearly visible object be refused before a search?
**Answer.** Yes. Its speed or image configuration may fall outside the specified conditions.

## 4. Keeping an absent reference unknown

```powershell
.\.venv\Scripts\python.exe examples/prepare_positive_control.py assess local/controle-entree/plan/plan.json local/controle-entree/copies/copies.json local/controle-sans-reference
.\.venv\Scripts\python.exe examples/plot_positive_control.py local/controle-sans-reference/preparation.json local/controle-sans-reference-figures
```

The first command returns 2, then the drawing returns 0.
The review preserves `nominal_rate_compatible: null` and `rate_range_arcsec_hour: null`.
Here, `null` means unknown. A missing reference is never replaced by zero speed.

## 5. Choosing real frames from the exploratory inventory

An **inventory** is a list of files and their metadata.
This preparation reads the exploratory schema `exploratory-1`, with `inventory.json` and `summary.json` already stored locally.
Replace the two input paths below with those of your inventory.
The first version recognizes the explicit aliases of the two designations handled by the code; the reference target remains fixed.

```powershell
.\.venv\Scripts\python.exe examples/prepare_positive_control.py plan local/mon-inventaire/inventory.json local/mon-inventaire/summary.json local/mon-controle-plan
```

The command does not read the original drive. It keeps groups that are too short and exclusions in the private plan.
Groups are sorted by decreasing count, then date and directory.
For each group, it retains the first start allowing eight eligible frames.
It then minimizes differences from landmarks spaced 300 seconds apart and breaks ties by index.
This method prevents simple rounding from choosing an interval below 240 or above 360 seconds.

**Check:** `selected` contains eight frames; otherwise it equals `null` and the command returns 2.
The plan is fixed before speed calculations and pixel inspection.

## 6. Copying without modifying the drive

To reuse an already verified local batch, use the following command.
A **workset** is a batch of copies with its verification report and preserved headers.
Replace `local/ancien-lot/workset.json` with the report of the available batch.

```powershell
.\.venv\Scripts\python.exe examples/prepare_positive_control.py copy local/mon-controle-plan/plan.json local/mon-controle-copies --local-workset local/ancien-lot/workset.json
```

The program revalidates these copies without rewriting images or rereading the drive.
If you have no verified copies, remove `--local-workset local/ancien-lot/workset.json` from this command.
Only the eight selected paths are read on the drive. No directory on the drive is explored.
Source/copy/source hashes, sizes and expected metadata are checked.
The old inventory has no historical hash of all pixels. The report keeps this limit visible.
A comparison made today does not prove that the image is identical to one from an earlier inspection without a hash.

Configuration differences remain a refusal under the historical contract. No header is corrected to hide them.

## 7. Obtaining an external reference with authorization

The following command sends JPL Horizons only the fixed name and the eight chosen dates/times.
It transmits no image, field coordinate, terrestrial position or complete header.
The option `--allow-date-query` expresses authorization for this transmission. Without it, the command refuses the query.

```powershell
.\.venv\Scripts\python.exe examples/fetch_control_ephemeris.py local/mon-controle-plan/plan.json local/mon-controle-reference --allow-date-query
```

The calculation uses the geocentre. `DATE-OBS` dates are conditionally interpreted as UTC.
No time-zone or mid-exposure time correction is invented.
The raw response, parameters and hashes remain local. An ambiguous or malformed response is refused.
A fictional exercise cannot use this network command.

If you do not wish to transmit these dates, keep the preparation without an external reference.
The [JPL Horizons documentation](https://ssd-api.jpl.nasa.gov/doc/horizons.html) describes the API; the [manual](https://ssd.jpl.nasa.gov/horizons/manual.html) defines the results.

## 8. Assessing and drawing the real copies

```powershell
.\.venv\Scripts\python.exe examples/prepare_positive_control.py assess local/mon-controle-plan/plan.json local/mon-controle-copies/copies.json local/mon-controle-preparation --reference local/mon-controle-reference/reference.json
.\.venv\Scripts\python.exe examples/plot_positive_control.py local/mon-controle-preparation/preparation.json local/mon-controle-figures
```

These commands use only the copies and cached reference. The drive and network are no longer needed.
New real reports, dates, coordinates and views remain in `local/`.
Public images in this guide are entirely fictional.

## Result and limits of the real preparation

Eight intact copies are available, with an eligible cadence.
The historical configuration contract refuses their group. The geocentric reference also gives a speed outside the preserved domain.
Both refusals remain visible. No threshold, engine or header is modified.
Details of the series and reference remain private.

The natural positive control remains **unvalidated**. No detection, alignment or association call is made in this batch.
Qualification of times, absolute geometry and the central landmark remains necessary.
An ephemeris or object name in the header does not prove that the engine recovered that object.
A comet's diffuse shape does not represent every type of moving object.

## Reading errors and conditions

- `copies_verified: true`: new hash and metadata comparisons succeed.
- `profile_copy_contract_compatible: false`: copies remain intact, but the group contract refuses their configuration.
- `blocked_outside_rate`: the nominal reference speed falls outside the specified domain.
- `blocked_copy_metadata`: configuration prevents admission; the other reasons are also retained.
- `needs_reference`: no independent speed is available.
- `needs_qualification`: speed is compatible, but the remaining evidence does not yet allow a qualified trial.

An existing output is refused: choose a new name and preserve old directories.
A modified copy is refused before preparation. Do not recalculate a hash to hide this change.
The CSV file preserves states; its unknown values remain empty.

The learning path follows the [accessible writing guide](REDACTION-ACCESSIBLE.md).
Descriptions make figures understandable without perceiving colours. No child trial or complete audit is claimed.

## Checks performed

The 39 new fictional tests pass in 5.81 seconds, with a development seed distinct from the public exercise.
They also check consistency between positions and speed in the invented reference.
The nine offline commands in the learning path are run with exit codes `0,2,0,2,0,0,0,2,0`.
The JPL query is made separately once, after authorization. It is not repeated for drawings or resumptions.

The first reader expected a Julian-day column; JPL provides a UTC calendar date by default in this response.
Both documented formats are now supported. The initial response and refusal are preserved.
Resumption describes the new interpretation of the same file, without modifying the old receipt or making a new query.

The guards preserve 163 old files and the five monitored CC0 media.
No detection, alignment or association call is recorded. Assessments remain without network or drive access.
The 107 checked old Python files are identical, except for version metadata. Four Photutils sources remain pinned.
The audit checks 280 public files, their notices and links, and the nine offline commands.
The three public images are compared with the calculated fictional figures. The coordinator performs the review.

Reproduction from the clean commit `f189c22` confirms the nine expected exit codes.
The eight fictional sources and their eight copies are identical. The eight real copies remain intact and are reused.
The real and fictional selections, three decision reviews and their three CSVs have identical substantive content.
JSON paths and provenance metadata change with the directory and commit.
The nine PNGs are identical, including the three public images. The initial raw JPL response remains identical.
This reproduction uses neither drive, network, detection, alignment nor trajectory search.
The 163 monitored old files and CC0 media are preserved. The control's new sources remain identical.

Final global suite: **728 passing tests in 341.74 seconds**, including the 39 new fictional tests. No natural positive control is validated.

The [integration proposal No. 11](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/11) gathers the batch's 22 reviewed files.
The described tests are local. After integration, compare `main` on GitHub, its remote reference and the local copy.
