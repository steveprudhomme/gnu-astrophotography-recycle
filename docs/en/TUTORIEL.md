# Illustrated tutorial — build and understand GNU Astrophotography Recycle

[French source](../TUTORIEL.md).

**Partial English translation.** This page covers the introduction and chapters 1–25 only, from source commit `f6053ce` (lines 1–1159). Later chapters remain in the French source. This development log preserves historical versions, results and limits. Its commands have not been rerun for this translation; compatibility with the latest version is not implied.

**Starting out, even at age 10? First open [Build the application, step by step (French)](../DEMARRER-DE-ZERO.md).** That guide is part of this tutorial. It includes images for each main task, explained terms, installation from scratch, commands to copy, expected results and troubleshooting for every available module. This file is the detailed development log. The contracts provide further detail.

This log preserves the history of the modules and checks.
The figures distinguish diagrams, synthetic results and authorized real media.
Since 18 November 2026, the [sixteen FITS files from series 3 and 4 (French)](../../examples/data/seestar-series34/README.md) have been public, including their headers.
Other archives remain private. The new recipe's software tests use synthetic data.

**New complete guide: [reproduce the three possible passages from scratch (French)](../REPRODUIRE-SATELLITES.md).**
It explains installation, copies, hashes, references, supplied calibration, native measurements, orbital searches and how to read the results.
It includes nine real or calculated figures, with text descriptions.
The [log (French)](../../JOURNAL-CANDIDATS.md) preserves three plausible matches; no identity is confirmed.
The [scientific manuscript (French)](../article-satellites/README.md) includes illustrations, a French summary, an English abstract and a UQAM-APA bibliography.

![Real excerpt with proposed STARLINK-1301 match: image alone, then measurement and prediction](../images/satellites/S03-08-comparison.png)

**Read without the image.** S03-08 contains a bright streak. The measured line is close to the prediction for STARLINK-1301.
The first view contains no added line. The second overlays calculations on the same real photograph.
The match remains plausible, without a confirmed identification or a qualified clock.

Plans `97060a4`, `6e4f821` and `8b49410` were published before their respective implementation.
The recipe is separate from the historical engines. It does not rerun analysis of the whole archive.
The reproduction report and publication checks are recorded in [ROADMAP.md (French)](../../ROADMAP.md).

A rerun was verified from a completely fresh Git copy of commit `d0653a4`: six phases completed, sixteen hashes preserved and nine identical figures.
The measurements, rankings and 935 proposals agree with the guide using freshly downloaded references.
The 51 targeted checks pass. These are software checks, not independent scientific validation.
The recipe takes about 31 seconds with cached references on the verification machine; installation and downloads are excluded.
The [detailed evidence](../../journal/reproduction-verification.json) preserves the times for each phase.

The final check corrected the stellar CSV hash to match the LF line endings actually stored by Git.
The first rerun, `5a2b32b`, preserved the same results but did not prove that byte identity after download.
The new evidence directly compares the copied CSV with the bytes in the Git commit and preserves the explanation of the correction.
The star centres, FITS files, rankings and figures do not change.

[PR no. 14](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/14) is merged into `main`.
Its merge commit, `b94cc9b`, matches the GitHub reference fetched locally after integration.
The tests are local; no automated GitHub check is claimed.
The manuscript remains a working document that has not been peer reviewed.

Direct access: [installation](#2-installation-and-running), [frame registration](#12-register-three-local-frames-with-held-out-checks), [Gaia comparison](#13-compare-the-three-frames-with-gaia-without-refitting-the-models), [GitHub publication](#14-update-github-and-verify-publication), [timing preparation](#15-prepare-timestamp-qualification-on-local-copies), [campaign worksheet](#16-prepare-the-timing-campaign-worksheet).

## 1. Plan before coding

The first batch turns the exploratory inventory into a reusable command. Steps P1-A to P1-I are recorded in [ROADMAP.md (French)](../../ROADMAP.md). The plan was recorded in commit **`6c79043` before implementation**. The tracking rules are in [AGENTS.md (French)](../../AGENTS.md).

![Diagram of the planned processing, from read-only archives to separate reports](../images/plan-inventaire.svg)

*Architecture diagram, not a screenshot or a scientific result.*

The inventory scans files, calculates their hashes, records each HDU and produces reports in a separate folder. An HDU is a FITS header/data unit. Times remain raw until their convention is validated. Personal data are excluded from this public tutorial.

## 2. Installation and running

Install the dependencies by following [INSTALL.en.md](../../INSTALL.en.md). The selected combination is Python 3.13.6, Astropy 7.2.0, NumPy 2.4.1 and pytest 7.4.4. The first trials used the already installed NumPy 2.4.0. The isolated installation reported that this version had been withdrawn from recommended releases because of a compatibility defect. The dependency file was corrected, and the 25 tests also pass in the corrected environment. [Selected NumPy version on PyPI](https://pypi.org/project/numpy/2.4.1/).

From PowerShell at the project root, create the example's five synthetic files:

```powershell
.\.venv\Scripts\python.exe examples/make_demo.py ".\local\demo-tutoriel"
.\scripts\gar-inventory.bat ".\local\demo-tutoriel" --output ".\local\demo-rapport"
```

The generator creates two 2D images, an identical copy, an RGB stack and a FITS file with an empty primary HDU and an image extension. It uses no personal observations. The folder names are examples; choose new names if they already exist. Neither the generator nor the inventory overwrites its outputs.

The Windows launcher uses `.venv` if it exists, otherwise the available Python. The equivalent command from the sources is:

```powershell
$env:PYTHONPATH = Join-Path $PWD 'src'
.\.venv\Scripts\python.exe -m gar inventory ".\local\demo-tutoriel" --output ".\local\demo-rapport-02"
```

For your archives, replace the source with their folder and keep the output in `local/`, outside the archives. SHA-256 reads every file in full to calculate its hash; the images are not loaded into memory. A report may contain paths, dates and coordinates: it stays local.

## 3. Understand the results

The synthetic run produced:

```text
5 fichiers, 6 HDU, 1 doublon(s).
```

![Chart from the actual manifest of the five synthetic FITS files](../images/exemple-inventaire.png)

*PNG illustration made with Matplotlib from the manifest counts, then visually checked. The module also produces its [actual SVG chart](../images/exemple-inventaire.svg). These figures use synthetic data from `examples/make_demo.py`, not the user's archive. Matplotlib is not required for the inventory.*

The empty primary HDU and its extension are two HDUs. This explains the six HDUs for five files. The four 2D images include the copy and the extension; the chart counts occurrences, not only unique images. The duplicate is identified by its full hash; it is neither deleted nor moved.

Open the products in the output folder:

- `report.md`: summary and limits; `summary.svg`: chart.
- `inventory.csv`: one row per HDU, readable in a spreadsheet; some text is protected against interpretation as formulas.
- `manifest.json`: reference document, with hashes, each HDU, selected metadata, comments, provenance and incidents.

A raw date without a confirmed convention is not a mid-exposure time. The presence of `CTYPE1`/`CTYPE2` is not WCS validation. WCS describes a mapping between image pixels and sky coordinates. A Bayer keyword on an RGB stack does not make that image a mosaic. Read [contract 1.0 (French)](../CONTRAT-INVENTAIRE.md) before using the columns.

## 4. Check and know the limits

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The inventory is covered by **25 cases**: byte preservation, no pixel loading, integer types with `BZERO`, empty primary HDUs and extensions, no implicit inheritance, duplicates, gzip and tiled compression, invalid/truncated files, Bayer on RGB, unsafe outputs, empty folders, denied access, changes during reading, links/junctions, CSV/JSON, non-finite values and Windows calls with spaces and accents. Sessions add 42 cases, timing diagnostics 33, WCS diagnostics 36, verified copies 11, star comparison nine, registration 21, Gaia frame checks 20, timing preparation 26, the moving-object prototype 18, the limits benchmark 19, the registration/moving-object chain 17, spatial checks 20 and series preparation 19, giving **316 passing tests in total**.

The tests revealed a quotation-mark problem in the Windows launcher test call. That call was corrected, then the suite ran successfully again. In the controlled work environment, junction and permission tests required access to the temporary folder. This does not demonstrate an application requirement for administrator rights. Standalone distribution on a standard account remains to be validated.

The real pilot was processed separately: all its independent hashes are identical before inventory, in the manifest and after inventory. Detailed evidence stays in `local/`: no real image, coordinate or private file list enters this public tutorial. This pilot ran with the environment already installed. The full suite was then checked in the corrected isolated environment. Editable package creation, the `gar --version` command and dependency consistency (`pip check`) were also checked.

Passing inventory tests proves neither clock accuracy, WCS validity nor the photometric quality of the pixels. Indicative grouping is available through the separate command described below. Alignment, detections, light curves and scientific exports remain to be developed. Complete dependency locking, the redistribution audit and the portable package remain open tasks.

## 5. Choose a working method for the next steps

For each new batch: plan the steps, update `ROADMAP.md`, commit the plan, implement, test, add verifiable visuals to this tutorial and update the other Markdown files. Then commit the implementation. GitHub publication is a separate action; personal reports remain excluded from Git.

## 6. Group frames into candidate sessions

A **frame** is one image obtained during an **exposure**, the time when light is collected. A session groups frames under stated configuration and time rules.

Plan S1 to S9 was recorded in **`1523035` before development**. The previous batch's commits, `6c79043` and `de15e8f`, were published on GitHub before this new batch. The `gar sessions` command uses only the manifest already saved on the computer. It moves no file and creates no report, cache or folder on the USB drive or other observation medium.

It separates targets, filters, configurations, folders and declared dates, then gaps exceeding the threshold. It keeps raw times without assigning UTC or a time zone to an unknown field. Stacks, binary copies and unusable dates become explicit exclusions.

### Produce a public example without personal observations

The folders below must be new; replace their names if they already exist:

```powershell
.\.venv\Scripts\python.exe examples/make_sessions_demo.py ".\local\demo-seances-input"
.\scripts\gar-inventory.bat ".\local\demo-seances-input" --output ".\local\demo-seances-inventory"
.\scripts\gar-sessions.bat ".\local\demo-seances-inventory\manifest.json" --output ".\local\demo-seances-report"
```

The first generator creates nine synthetic FITS files: six frames with varying targets, filters, dates and gaps, one frame without a date, a copy and a stack. The inventory actually produces the manifest used by grouping. The verified result is:

```text
5 séance(s) candidate(s), 6 HDU retenues, 3 exclues.
```

![Five groups actually calculated from the synthetic observations](../images/exemple-seances.png)

*PNG illustration made with Matplotlib from the actual synthetic example result, then visually checked. The module also produces its [SVG chart](../images/exemple-seances.svg). The dates and targets in this illustration are fictional; this is not a screenshot.*

The first two frames of field A stay together. Field B and the LP filter form separate groups. The gap of nearly an hour, then the change of date, create two more groups. The binary copy, stack and undated frame are excluded. The command returns **`2`** to invite review of these three expected exclusions. This does not mean the reports were not produced.

### Examine and adjust the result

Open `report.md`, `sessions.csv` and `sessions.json` in the output folder. The JSON keeps every member and every exclusion reason; the CSV summarizes the groups. `sessions.svg` gives the HDU count per group in JSON order, up to 30 groups.

To try a 15-minute separation threshold on the same manifest:

```powershell
.\scripts\gar-sessions.bat ".\local\demo-seances-inventory\manifest.json" --gap-seconds 900 --output ".\local\demo-seances-seuil-900"
```

Time coverage is the difference between the first and last timestamps, without adding the final exposure duration. The sum of exposures is a different value. If a duration is missing, the total remains `null`; the known partial sum is kept separately. Identical timestamps on different HDUs are flagged for review, without arbitrary merging.

### Checks and precautions

The 42 new cases cover configuration, date and folder changes, gaps and thresholds, duplicates, extensions, unknown durations, unsupported dates, incorrect manifests, refused destinations and the Windows call. One test explicitly forbids opening any FITS file during `sessions`. The previous batch's tests still run, giving 67 passing cases.

The pilot was checked on its **local manifest only**: all retained members reconcile with the inventory, without loss or duplication, and the manifest hash is unchanged. Details stay private. Changes in `SITELAT`/`SITELONG` can create several groups. This does not prove that the telescope actually moved. Grouping uses exact values and does not implicitly correct a GPS position.

Splitting at midnight can divide a real session. Date-only values, time-zone suffixes, leap seconds and fractions of a second beyond six decimal places are explicitly unsupported by this first parser. They are not silently converted or rounded. These are grouping limits, not scientific validation of times. See the [candidate-session contract (French)](../CONTRAT-SEANCES.md).

## 7. Diagnose timestamps without certifying the clock

Batch T1 to T9 was planned in commit **`e21a5e8` before development**. It uses only local manifests, without reopening FITS files or creating anything on the external medium. The diagnostic separates the standard, header declarations and instrumental evidence still missing. Its [references and limits (French)](../CONTRAT-HORODATAGES.md) explain this distinction.

### Reproduce a fictional case with known anomalies

Choose new folder names:

```powershell
.\.venv\Scripts\python.exe examples/make_timing_demo.py ".\local\demo-timing-input"
.\scripts\gar-inventory.bat ".\local\demo-timing-input" --output ".\local\demo-timing-inventory"
.\scripts\gar-timing.bat ".\local\demo-timing-inventory\manifest.json" --output ".\local\demo-timing-report"
```

The generator creates eleven small synthetic FITS files: nine individual images, a copy and a stack. It deliberately introduces a missing date, a date without a time, an unsupported leap second, conflicting durations, a gap, a duplicate date and a short interval. One frame declares UTC and an exposure start; this is not a measurement of its accuracy.

Result actually produced and verified:

```text
10 HDU candidates, 6 retenues pour cadence, 0 heure scientifiquement qualifiée.
```

![Actual diagnostic of fictional timestamps, with no clock qualification](../images/exemple-horodatages.png)

*PNG illustration made with Matplotlib from the synthetic result, then visually checked. The module also produces this [SVG chart](../images/exemple-horodatages.svg). This is neither a screenshot nor a measurement of personal archives. The bars represent overlapping checks; they must not be added together.*

The example gives three dates unusable by this parser, one duration conflict, one gap, one short interval and one duplicate date. The six retained frames are used only for the cadence diagnostic. Cadence means the timing pattern between frames. The copy and stack do not artificially increase it. The program cannot certify a fictional clock simply because it writes six decimal places.

### Read the results

Open `report.md`, `timing.csv`, `timing.json` and `timing.svg` in the output folder. The JSON keeps statuses, comments, sequences and intervals. The CSV shows the main fields and protects text that could be interpreted as formulas. The manifest's SHA-256 hash lets you check which input was analysed.

`written_quantum_seconds` describes the written step, **not a measured uncertainty**. `clock_accuracy_seconds` remains unknown; `mid_exposure_utc` remains empty and `time_validated` false. Standard-related indications are separate from `timesys_declared`; no time zone or mid-exposure time is applied automatically. The comment “Image created time” alone does not prove an exposure's start or end.

The command returns **`2`** after producing reports to remind the reader that scientific qualification is absent, even without an anomaly. Code `1` remains reserved for input, parameter or writing errors. No option can turn a comment or regular cadence into certification.

To change the gap threshold without rereading the observations:

```powershell
.\scripts\gar-timing.bat ".\local\demo-timing-inventory\manifest.json" --gap-seconds 900 --output ".\local\demo-timing-seuil-900"
```

### Check and interpret the conclusion

The full suite passes **100 tests**. The 33 new cases check, among other things, the separation of resolution and accuracy, declared time scales, comments, unsupported forms, conflicting durations, duplicates, gaps and comparison boundaries. They also cover malformed raw header cards, repeated paths in a manifest, output protection and the Windows call. A check explicitly forbids opening any FITS file during this command.

The pilot's private manifest is unchanged, and all its identifiers reconcile. No external observation was reopened. The diagnostic found no anomaly in the compared sequences, but the available information is insufficient to qualify the times. Personal values and reports remain local.

The official sources consulted did not confirm a convention and error bound applicable to this firmware. Progress will require an applicable instrumental description or an independent comparison of synchronization and triggering, with uncertainty. File names, Windows modification times or a long regular series cannot replace this evidence. Fields not selected by the inventory are not declared absent from the FITS files.

## 8. Prepare proposals for the Seestar community

At the founder's request, a [standalone FITS proposal note (French)](../PROPOSITIONS-SEESTAR-S50.md) was prepared for the founder to share personally. The documentation plan was recorded in `2f3302c` before final drafting.

Preparation involved checking findings in existing local reports, consulting official FITS, Siril and AAVSO references, then separating sample-limited facts, uncollected fields and improvement suggestions. No FITS file on the USB drive was reopened or modified. The note contains no coordinates, instrument identifiers or personal observation dates.

![Conceptual priorities of the community proposals](../images/priorites-seestar.png)

*Summary diagram created for the note; neither a screenshot nor a telescope test result.*

The priority requests concern a versioned dictionary, timing and processing applied to pixels. Other proposals concern Bayer/RGB, filters, per-frame WCS, stacks, uncertainties and integrity. Each proposal includes a benefit and a way to check it; no automatic acceptance of scientific data is promised.

Links, privacy notices and illustrations were checked. This documentation work changes no application code; the software's 100-test suite does not need to run again for this note. Sending it to the community remains the founder's action.

### Add the English version

At the founder's request, the [complete English translation](../SEESTAR-S50-FITS-RECOMMENDATIONS.en.md) was added after plan `76c7e56`. It preserves the eight proposals, their limits, references and the distinction between findings and requests. French remains available; each version links to the other.

![English conceptual summary of the recommendations](../images/seestar-priorities.en.png)

*Translated illustration, visually checked; a conceptual diagram, not a measurement or screenshot.*

The checks cover translation fidelity, unchanged FITS keywords, links and PNG/SVG image readability. No application code or observation data change. The translation is recorded in a local documentation commit for review and sharing by the founder.

## 9. Diagnose the retained WCS information

Batch W1 to W9 was recorded in **`a7044f1` before coding**. The French and English community notes were published before this new batch. The WCS work resumed on 16 November 2026 after an interruption in test execution. It uses only local manifests. No FITS file on the external medium is reopened, moved or modified; no file is created there.

### Understand the collection limit

Manifest 1.0 does not capture all units, distortions, alternative matrices and reference-frame information. The diagnostic therefore does not create a pixel-to-sky transformation using implicit values. A numerically consistent CD matrix remains distinct from an astrometric solution checked against stars. Pointing RA/DEC values are not treated as a WCS.

### Reproduce the public example

Choose new folders:

```powershell
.\.venv\Scripts\python.exe examples/make_wcs_demo.py ".\local\demo-wcs-input"
.\scripts\gar-inventory.bat ".\local\demo-wcs-input" --output ".\local\demo-wcs-inventory"
.\scripts\gar-wcs.bat ".\local\demo-wcs-inventory\manifest.json" --output ".\local\demo-wcs-report"
```

The generator creates eight small synthetic FITS files with pointing alone, incomplete axes, a consistent CD block, a singular matrix, a SIP declaration, a missing parameter, a copy and an empty primary HDU with an image extension. The inventory produces the manifest actually used by the diagnostic. Some information in these synthetic FITS files, including units and SIP coefficients, is not collected by the current inventory. The example illustrates this loss of context without declaring those fields absent from the files.

Verified result:

```text
8 fichiers, 9 HDU, 1 doublon(s).
9 HDU examinées, 0 WCS scientifiquement validée.
```

![Categories actually produced for the synthetic WCS case](../images/exemple-wcs.png)

*PNG illustration made with Matplotlib from the synthetic result and visually checked. The module also produces this [SVG chart](../images/exemple-wcs.svg). The categories are mutually exclusive and total nine HDUs. This is neither a screenshot nor a measurement of personal archives.*

Three linear blocks pass the limited numerical checks; they remain in the “incomplete context” category. The copy, empty primary HDU and problematic declarations are explicitly counted. A partial SIP WCS is not turned into a simplified WCS by removing its distortion.

### Read the reports

`wcs.json` keeps observed parameters, statuses, reasons and an indicative next action. `wcs.csv` is the viewing table, `wcs.svg` the chart and `report.md` the summary. The program returns **`2`** after producing the diagnostic to remind the reader that no WCS is scientifically validated. Code `1` indicates an input, destination or writing error.

The conditioning threshold can be changed explicitly:

```powershell
.\scripts\gar-wcs.bat ".\local\demo-wcs-inventory\manifest.json" --max-condition 1000000000 --output ".\local\demo-wcs-seuil"
```

This threshold does not define angular accuracy. A reference pixel outside the image can be legitimate. Another linear parameterization can be valid even if this module does not analyse it. Read the [statuses and limits (French)](../CONTRAT-WCS.md) before using the numbers.

### Check and decide what comes next

The **136 tests** pass, including 36 new cases: missing fields, pointing alone, reversed axes, invalid parameters, incomplete/singular/ill-conditioned matrices, extreme numerical limits, partial SIP, references outside the image, observed or unknown declination units, extensions, copies, protections and the Windows call. One test explicitly forbids opening any FITS file during the diagnostic.

The pilot's private manifest remains unchanged and all its identifiers reconcile. Its primary-axis fields provide no observable WCS in this collection. This does not settle whether a solution exists elsewhere or in other fields. No catalogue, solver or pixel was used. Private details stay in `local/`.

Editable installation of version `0.4.0a1`, the `gar --version` display, `gar wcs` help and dependency consistency with `pip check` were also checked.

The next scientific steps will require full WCS context and local image copies, then comparison of stars with a catalogue or solving if needed. They will have a new plan. The original archives remain intact, and times remain unqualified until independent timing evidence is supplied.

## 10. Prepare a local sample and collect full headers

The prior plan was recorded in **`34930d0`**, on 16 November 2026. The real selection is limited to three frames in time order and a compatible stack, selected from local reports. Matching target/filter/count does not prove exactly that the frames belong to the stack.

The new module opens each source only in `rb`, then checks hashes before copying, on the copy and after rereading the source. The three frames were also compared with their historical hashes. Copies and all reports stay in `local/`, without moving files or writing to the USB drive. The program then reads the headers **of the copies**, without resaving images.

### Reproduce with synthetic data

Choose three new folders:

```powershell
.\.venv\Scripts\python.exe examples/make_workset_demo.py ".\local\demo-workset-input"
.\.venv\Scripts\python.exe -m gar workset ".\local\demo-workset-input\selection.json" --output ".\local\demo-workset-report"
```

The generator reuses the synthetic WCS case and selects three synthetic files: pointing alone, a simple celestial model and a SIP model. The verified result is:

```text
3 copies vérifiées ; en-têtes complets collectés.
```

![Actual results of the synthetic copying and full-header collection example](../images/exemple-workset.png)

*Chart produced from the synthetic report and visually checked. No personal file or information is illustrated. Constructing two models does not demonstrate their accuracy against stars.*

### Examine the full collection

`copies/` contains the identical FITS files, `headers/` the text representations of each header, and `workset.json` the full ordered header cards, comments, hashes and construction results. Fields not historically collected, such as units, distortion coefficients and software information, become viewable without returning to the originals. The texts are Astropy representations; the copied FITS files are the exact byte reference.

The model is tried with the full context available in the local HDUs, without automatic correction (`fix=False`). Library-normalized units or defaults are not confused with written declarations. Software information alone does not prove the exact firmware version. No clock accuracy, sky coordinate or residual measurement is invented.

### Results and checks

The **147 tests** pass, including 11 new cases on copies, incorrect historical hashes, copy differences, a changed source, junctions, refused destinations, extensions and card preservation. The first failures involved a test helper's reserved name and its argument check; they were corrected before any real copying.

In the authorized private sample, the four copied files are identical to their sources in the before/after checks. Three copies have no declared primary celestial axes. The stack allows a SIP model to be constructed, without catalogue validation. Full reports and cards stay private. The clock and astrometric accuracy remain to be qualified.

Read the [local-sample contract (French)](../CONTRAT-WORKSET.md) for selections, destinations and partial folders after an error. This batch adds neither astrometric solving nor WCS transfer between images.

Editable installation of version 0.5.0a1, `gar --version`, `gar workset` help and `pip check` were checked. Only code, tests and synthetic illustrations are intended for GitHub.

## 11. Compare the original WCS with reference stars

The plan was committed in **`d349984`**, then detection and selection parameters were frozen in **`fe3b1c4`**, before real measurements. The exploratory thresholds require at least 30 matches, median ≤2″, 95th percentile ≤4″, at least six of nine cells and all four quadrants. None of these thresholds is a scientific-submission standard.

### Prepare references and protect privacy

No suitable catalogue was available in the project folder. The first acquisition attempt was blocked before execution by automatic review because the sky area came from private observations. The founder then explicitly authorized sending it to ESA's Gaia archive. Only the field coordinates and size were used to extract public data. No image, header or terrestrial position was sent.

The Gaia DR3 excerpt, query and its hash are kept locally. Later analysis is offline. Proper motions are accounted for at the image's approximate date, without certifying its clock. Proper motion is a star's apparent change of position over time. The [astrometry contract (French)](../CONTRAT-ASTROMETRIE.md) specifies columns, epoch and limits.

### Reproduce a complete synthetic trial

After installing the new dependencies, choose new folders:

```powershell
$env:PYTHONPATH = Join-Path $PWD 'src'
.\.venv\Scripts\python.exe examples/make_astrometry_demo.py ".\local\demo-astrometry-input"
.\.venv\Scripts\python.exe -m gar astrometry ".\local\demo-astrometry-input\workset\workset.json" --file-index 1 --catalog ".\local\demo-astrometry-input\catalog.csv" --output ".\local\demo-astrometry-report"
```

The generator creates 36 stars and an **entirely synthetic** catalogue. A known WCS bias of 0,5 arcsecond eastward is injected; the checking tool must not subtract it. The actual result is a median of about 0,501″ for 36 matches, nine cells and four quadrants.

![Positions and residuals in the synthetic case with a known 0,5 arcsecond bias](../images/exemple-astrometrie.png)

*Figure created from the synthetic report and visually checked; no personal observation is shown. The injected bias remains visible because no new model is fitted. The [application-produced SVG](../images/exemple-astrometrie.svg) is also available.*

### Read the diagnostics

The program calculates sky positions from the original WCS, including SIP when present. Detected stars and references are selected with the recorded parameters, then matched by mutual, unique nearest neighbours within an 8″ radius. No source is removed after matching to improve residuals. A residual is the difference between a measured and reference position. The initial radius remains a selection: errors exceeding it are not represented by residuals alone.

`astrometry.json` contains criteria, parameters, selection counts, metrics, hashes and provenance. `matches.csv` keeps identifiers and residuals per star. `residuals.svg` shows match positions and their east/north differences; `report.md` gathers results and limits. For the pilot, a private PNG chart is kept in the local output and is not published.

Statistics include bias, radial RMS, median, 95th percentile and coverage. RMS is the square root of the mean squared difference. The median's bootstrap interval is conditional on this sample. It replaces neither an absolute uncertainty for each position nor a full model of correlations. Independence from stars that may have been used to build the initial WCS is not established. Limits involving distance/radial velocity, parallax, centroids and approximate date remain explicit.

### Checks and pilot result

The **156 tests** pass, including nine new cases: a field with known geometry, preserved bias, an incorrect WCS with chance matches, low counts/coverage, unique matches, unchanged inputs, missing columns, saturation and no network connection during comparison. A first trial revealed incompatible representations of sky reference frames. The correction compares propagated positions in the same ICRS frame, without changing the WCS.

On the private stack, the preregistered criteria are satisfied and SHA-256 is identical before/after. Detailed values, catalogue and check images remain private. The conclusion is **exploratory geometric compatibility with the selected references**, without submission certification, clock qualification or automatic WCS transfer to individual frames.

Code `0`: exploratory criteria satisfied; `2`: result produced but criteria not satisfied; `1`: analysis impossible. A poor WCS can give a few chance matches, which explains the count and coverage requirements alongside residuals.

Editable installation 0.6.0a1, command help, `gar --version` and `pip check` were checked. Public synthetic charts and private real charts were visually inspected. Large pilot residuals are not removed to make the presentation look better.

## 12. Register three local frames with held-out checks

Registration places images in a common coordinate system using stars. Plan recorded in **`6480df2` before coding**, on 16 November 2026. This batch uses only the four already verified local copies: no USB-drive access and no new catalogue acquisition. Real reports, their coordinates and headers stay under `local/`, ignored by Git. The examples below are entirely synthetic.

### Reproduce synthetic registration

At the project root, choose two new folders:

```powershell
.\.venv\Scripts\python.exe examples/make_registration_demo.py ".\local\demo-recalage-input"
.\.venv\Scripts\python.exe -m gar register ".\local\demo-recalage-input\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\demo-recalage-report"
```

The generator produces 180 spaced random stars, three frames with a **synthetic** Bayer response and a three-plane reference. Injected rotations are −12°, +3° and +18°, with known translations kept in `truth.json`. The frames contain no copied WCS. Averaging 2×2 blocks reduces the colour mosaic; centres are converted back to native pixels. This operation calibrates neither colours nor fluxes.

The program holds out a quarter of each frame's detections **before** triangle searching and fitting. Only the other detections determine rotation and translation. The model is then frozen, and held-out check stars are matched to the reference to measure differences. The prior criteria require at least 20 fitting matches, 10 checks, median ≤0,75 pixel, P95 ≤1,5 pixel, six of nine cells and all four quadrants.

Results actually produced by this example:

| Synthetic frame | Recovered rotation | Matched checks | Median (pixel) | P95 (pixel) | Cells |
|---|---:|---:|---:|---:|---:|
| 1 | −11,9994° | 44 | 0,122 | 0,212 | 9/9 |
| 2 | +2,9982° | 45 | 0,105 | 0,338 | 9/9 |
| 3 | +18,0005° | 39 | 0,105 | 0,220 | 8/9 |

All three cases satisfy the criteria. They demonstrate operation on these injections, without guaranteeing this performance for real observations.

![Registration actually measured on three synthetic images, with stars held out for checking](../images/exemple-recalage.png)

*Figure calculated from the synthetic report and visually inspected, not a screenshot. Left: spatial distribution and residual vectors amplified ×20. Right: check residuals, including the number of points outside the plot if any. The 0,75 pixel circle is a guide, not a requirement for each star. The [directly produced SVG](../images/exemple-recalage.svg) is also available. No personal observation is published.*

The SVG needs no extra tool. To reproduce the PNG, use an interpreter with Matplotlib, an optional plotting tool separate from analysis dependencies:

```powershell
python examples/plot_registration.py ".\local\demo-recalage-report\registration.json" ".\local\demo-recalage-report\registration.png" --synthetic
```

Use `--synthetic` only for genuinely synthetic data. Omit it for a real report: the chart then marks itself private and must stay in `local/`.

### Read the composition and its limits

`registration.json` contains models, parameters, held-out detection indices, matched/unmatched counts, hashes and provenance. `matches.csv` separates fitting and checking. `registration.svg` and `report.md` present results per frame; a failed frame remains explicitly flagged. Codes: `0` when all criteria are satisfied, `2` for a report with a failure, `1` for impossible analysis.

The explicit transformation is `p_reference = R @ p_pose + t`, followed by the reference's original celestial WCS, with SIP. No reflection, free scale or deformation is fitted; no FITS file is rewritten. The program does not copy the stack WCS into frame headers. To use an accepted composition from Python:

```python
import json
from gar.registration import composed_sky
with open("local/demo-recalage-report/registration.json", encoding="utf-8") as stream:
    report = json.load(stream)
position = composed_sky(report["frames"][0], 384, 384)
print(position)
```

Inputs are x, y in native pixels with a zero origin. Rejected models and points outside the overlap are blocked. Reference error is inherited. Checks held out from fitting do not demonstrate that the images are independent of the stack. Matching within 3 pixels selects observable residuals, even without removal after matching. The [registration contract (French)](../CONTRAT-RECALAGE.md) details triangles, selections, supported distortions and limits.

### Checks and private trial

The **177 tests pass**, including 21 new cases: positive/negative rotations up to 145°, perturbing only held-out check stars without affecting the model, reflection/different-field/low-count/coverage failures, a synthetic Bayer mosaic, saturation, pixel and hash preservation, refusal of external paths before probing, no network, outputs and preservation of SIP distortion in the composition.

The three real copies separately satisfy the preregistered criteria. The four hashes are unchanged, and residual maps were inspected locally. Numbers, positions, models and illustrations of the real field remain private. No threshold was relaxed after reading the results. Editable installation 0.7.0a1, `gar register` help, version and dependency consistency are checked before delivery.

Registration checks replace neither a full absolute astrometric error budget nor clock qualification. Future moving-object or flux measurements will need their own plans, tests and criteria. No velocity, scientific submission or UTC accuracy is claimed.

## 13. Compare the three frames with Gaia, without refitting the models

Plan **`93c13cb`** fixes the steps and criteria before coding and real measurement. Real inputs are exclusively the already local copies, frozen registration and catalogue. No USB access and no new network query. Field coordinates, headers and real reports remain private under `local/`; the public illustrations below are synthetic.

### Reproduce the chain with synthetic data

With dependencies installed, choose three new folders:

```powershell
.\.venv\Scripts\python.exe examples/make_gaia_frames_demo.py ".\local\demo-gaia-poses-input"
.\.venv\Scripts\python.exe -m gar register ".\local\demo-gaia-poses-input\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\demo-gaia-poses-recalage"
.\.venv\Scripts\python.exe -m gar gaia-frames ".\local\demo-gaia-poses-input\workset.json" --registration ".\local\demo-gaia-poses-recalage\registration.json" --catalog ".\local\demo-gaia-poses-input\catalog.csv" --output ".\local\demo-gaia-poses-report"
```

The generator produces three synthetic Bayer frames, a reference and a Gaia-shaped catalogue, **without any real Gaia observation or download**. The catalogue describes true positions. The reference WCS receives a known eastward bias of 0,5″ before registration. The synthetic copies receive a declared date to allow propagation of references. The frames still have no WCS copied into their headers.

Registration must first keep a quarter of detections out of fitting. The Gaia comparison reproduces this partition and uses the composition already calculated, without new fitting. All thresholds remain those of the plan: ≥20 held-out matches, median ≤2″, P95 ≤4″, six cells and four quadrants. This check does not define timing or scientific-submission thresholds.

Results actually obtained on this example:

| Synthetic frame | Matched checks | Median (″) | P95 (″) | East bias (″) | Cells |
|---|---:|---:|---:|---:|---:|
| 1 | 44 | 0,510 | 0,775 | +0,517 | 9/9 |
| 2 | 45 | 0,502 | 0,774 | +0,492 | 9/9 |
| 3 | 39 | 0,463 | 0,773 | +0,456 | 8/9 |

All three cases satisfy the criteria and the injected bias remains visible. Differences between frames reflect, among other things, different centroids and check samples. They do not demonstrate real motion. A centroid is the estimated centre of a detected source.

![Comparison actually calculated on three synthetic frames and a fictional catalogue, without bias correction](../images/exemple-gaia-poses.png)

*Chart from the synthetic JSON, visually inspected; not a screenshot. Left: secondary-summary matches are grey and held-out checks coloured. Right: all check residuals use the same scale between frames; the eastward bias has not been subtracted. Colours indicate ≤2″, ≤4″ or beyond. Thresholds apply to median/P95, not each point. The [application SVG](../images/exemple-gaia-poses.svg) is available without an extra plotting dependency.*

To reproduce the PNG with an interpreter that has optional Matplotlib:

```powershell
python examples/plot_gaia_frames.py ".\local\demo-gaia-poses-report\gaia-frames.json" ".\local\demo-gaia-poses-report\gaia-frames.png" --synthetic
```

Omit `--synthetic` for real observations and keep their figure in `local/`. SVG files do not need Matplotlib.

### Understand the populations and outputs

The check covers **all held-out detections in the overlap**, including those with no match in the stack. The Gaia match count can therefore exceed the frame/stack check count, without adding fitting stars to the verdict. Points outside the overlap and unmatched detections are counted separately.

`gaia-frames.json` distinguishes `control` (main verdict) from `all_diagnostic` (secondary summary including fitting stars, without a verdict). It keeps criteria, matches, east/north residuals, spherical separations, bias, RMS, median/P95, conditional bootstrap interval, shared references, SHA-256 and provenance. The CSV's two samples overlap: do not add their rows. `gaia-frames.svg` and `report.md` present the main check for each frame.

Gaia selection keeps G 9–17,5, RUWE <1,4, available proper motions and 16″ isolation. The epoch is noon TCB on the frame's approximate calendar date. Matching is mutual and unique within 8″. No model or bias is refitted; no large residual is removed after matching. **The radius nevertheless selects the observable errors.** References are limited to the overlap with a 10-pixel margin in both images. Read the [Gaia frame contract (French)](../CONTRAT-GAIA-POSES.md) for provenance checks and limits.

Return codes: `0` if every frame satisfies the main criteria; `2` if the report contains a failure; `1` if comparison is impossible or inconsistent. An insufficient count remains a failure, without lowering the threshold after reading the result.

### Checks and private assessment

The **197 tests pass**, including 20 new cases: preserved injected bias, fitting stars excluded from the verdict, incorrect composition, wrong field, low count/coverage, known proper motion, SIP distortion and right-ascension wraparound at zero, incomplete catalogue or duplicate identifiers, inconsistent provenance/partition/centroids/WCS, no network or new fitting, preserved inputs and previously rejected registration. Gaia selection and propagation are shared with `gar astrometry`, whose tests are preserved.

Verification command from the installed environment:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp="local/pytest-gaia-poses-verification"
.\.venv\Scripts\gar.exe --version
.\.venv\Scripts\gar.exe gaia-frames --help
.\.venv\Scripts\python.exe -m pip check
```

Choose a new test folder: pytest can clean its temporary folder. Editable installation 0.8.0a1, help and dependencies are checked before delivery. The real pilot inputs remain unchanged. The three frames separately satisfy the fixed criteria, and their maps are inspected locally. Detailed values, models and field images remain private; only synthetic data are publicly illustrated.

Some references are shared between frames. Their presence in Gaia does not prove independence from the stack's initial solver. Results provide neither a full absolute error budget, clock qualification nor MPC certification. The median's bootstrap is not each position's absolute uncertainty. Timing qualification remains necessary before any future moving-object velocity measurement.

## 14. Update GitHub and verify publication

Documentation update planned in **`835eac9`**. Before this update, application implementation `9bcf431` was verified directly on GitHub as present on `main`. Code, the 197 tests from batch 0.8 and measurements are unchanged here. The work completes access to illustrated examples and corrects old documentation statuses. No USB access, no reopening of observations and no publication of real reports.

![Conceptual diagram: from documentation plan to published and verified commit, with private data kept locally](../images/publication-github.png)

*Procedure diagram, without a screenshot or scientific result. The [SVG](../images/publication-github.svg) is also available. Result figures in previous sections come from synthetic examples that were actually calculated.*

### Examine the files to publish

From the repository root, examine status and differences:

```powershell
git status --short
git diff --stat
git diff --check
```

The last check examines whitespace and line endings, not privacy. Read the differences and check that real data, headers, coordinates, paths and reports remain excluded from Git. Do not add all of `local/`; `.gitignore` does not remove data already tracked. For this documentation batch, check Markdown links, SVG XML and PNG display. The 197 tests belong to the previous application batch, without new scientific qualification.

### Record, then send the reviewed files

Example for this update, with an explicit selection:

```powershell
git add README.md GOVERNANCE.md ROADMAP.md docs/DOSSIER-LANCEMENT.md docs/TUTORIEL.md docs/images/publication-github.png docs/images/publication-github.svg
git diff --cached --check
git diff --cached --stat
git commit -m "docs: actualiser le tutoriel illustre et le statut alpha 0.8"
git push origin main
```

Stop at each error and resolve its cause before the next step. Authentication belongs to Git/GitHub; no token is copied into published documents or commands. If other remote changes are reported, examine them before synchronizing. Do not use a forced push to replace them.

### Confirm remote publication

```powershell
git rev-parse HEAD
git ls-remote origin refs/heads/main
git status --short
```

After a successful push, the first two commands must show the same commit identifier for this batch. A clean local status alone does not prove publication. Also check the expected documents and illustrations on [GitHub](https://github.com/steveprudhomme/gnu-astrophotography-recycle). Publishing files in `main` creates neither a GitHub Release, a PyPI package nor certified portable software.

## 15. Prepare timestamp qualification on local copies

Prior plan **`a157beb`**, recorded before coding and examining the copies. This batch extends the partial-manifest diagnostic by reading the **full headers of the already verified copies**. No USB access, no opening of historical sources, no pixels loaded and no instrumental measurement. The result is a preparation dossier, not a clock certificate.

### Produce a complete synthetic dossier

Choose two new folders:

```powershell
.\.venv\Scripts\python.exe examples/make_time_evidence_demo.py ".\local\demo-preuves-temps-input"
.\.venv\Scripts\python.exe -m gar time-evidence ".\local\demo-preuves-temps-input\workset.json" --output ".\local\demo-preuves-temps-report"
$LASTEXITCODE
```

The final expected result is **2**: the dossier is produced but the time remains unqualified. This code does not mean installation failed. Code 1 instead indicates an input or analysis that cannot be processed. The generator creates four synthetic FITS files directly under `local/`; it copies no external source.

| Synthetic file | Injected case | Expected and obtained preparatory result |
|---|---|---|
| 1 | Readable creation date, missing time scale and start/end | Insufficient information, actual accuracy unknown |
| 2 | Start/end, UTC, unit, fictional firmware and declared errors | Detailed declarations; no independent evidence, time unqualified |
| 3 | Duplicate DATE-OBS, end before start, differing durations, negative error | Ambiguities and contradictions retained in alerts |
| 4 | Three-plane cube and stacking counter | Separate from individual frames, no mean time assumed |

Summary actually produced: four files/HDUs, three individual candidates, two readable non-duplicate `DATE-OBS` values, two readable start/end pairs, two declared time scales and **zero qualified HDUs**. Eight evidence requirements remain to be completed. A readable pair can be contradictory: the “readable start and end” bar includes case 3 here and does not mean a valid interval.

![Counts actually produced for the synthetic dossier, with declarations present and no qualified clock](../images/exemple-preuves-temps.png)

*Figure calculated from the synthetic JSON and visually inspected; no screenshot or personal observation. The bars overlap and must not be added together. They are not confidence scores. The [application SVG](../images/exemple-preuves-temps.svg) is also available.*

To reproduce the PNG with an interpreter that has optional Matplotlib:

```powershell
python examples/plot_time_evidence.py ".\local\demo-preuves-temps-report\time-evidence.json" ".\local\demo-preuves-temps-report\time-evidence.png" --synthetic
```

Omit `--synthetic` for a real dossier and keep its figure in `local/`. The application SVG does not need Matplotlib.

### Read the six products and their limits

- `time-evidence.json`: cards, comments, duplicates, absences from the selected list, per-HDU diagnostics, hashes and provenance.
- `cards.csv`: selected cards with indices and text protected against spreadsheet formulas; the JSON keeps the original values.
- `time-evidence.svg` and `report.md`: counts and points to examine, retaining the unqualified status.
- `evidence-template.json`: template of eight requirements, configuration, protocol, uncertainties and results still unknown.
- `measurement-plan.md`: measurement steps to prepare, with a link to the detailed protocol.

The program distinguishes declarations from evidence. It does not infer exact firmware from `PROGRAM`, replace a missing time scale with UTC to convert dates or turn written decimals into actual accuracy. Numeric JD/MJD coordinates and origins are preserved without interpretation. Extensions do not silently receive the primary HDU's information.

A start/end difference is calendar-based and naive only; it is not a certified physical elapsed time. Comparison with `TELAPSE` requires an explicitly declared seconds unit. Differing durations or negative errors are flagged without concluding that the instrument failed. `DATE-AVG` is not automatically an arithmetic mid-exposure time. The [timing-evidence contract (French)](../CONTRAT-PREUVES-TEMPS.md) defines these limits precisely.

### Prepare independent evidence

![Conceptual diagram of relationships to measure between an independent reference, physical event, exposure and timestamp](../images/schema-qualification-temps.png)

*Diagram of a future trial, showing no real delay, instant or measurement. Arrows indicate relationships to characterize. [SVG version](../images/schema-qualification-temps.svg).*

The [preparatory protocol (French)](../PROTOCOLE-QUALIFICATION-TEMPS.md) requires the intended use and criteria to be fixed before testing. It calls for a traceable independent reference, timing of events actually emitted/observed, measurement of start/end, offset, drift, scatter and duration, then a budget including dependencies and uncertainties. The proposed 30 repetitions per configuration are a planning choice to adapt and preregister, not a certification standard.

The template must be completed and reviewed separately. The command does not ingest it or approve any measurement, even if someone fills in its fields. Applicability to older archives must be demonstrated with evidence relevant to their configuration and period. A future trial does not qualify them retroactively. Timing and export statuses remain false, and no UTC mid-exposure time or scientific velocity is produced.

### Checks and private dossier

The **223 tests pass**, including 26 new cases: detailed declarations without qualification, dates outside the supported subset, duplicates, start/end order, units and errors, firmware not inferred from PROGRAM, distinctions between frame/cube/table/extension, integrity, ignored sources, no pixels/network, changes during reading, template not ingested and CSV protection. Hashes and access properties are checked on synthetic FITS files.

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp="local/pytest-preuves-temps-verification"
.\.venv\Scripts\gar.exe --version
.\.venv\Scripts\gar.exe time-evidence --help
.\.venv\Scripts\python.exe -m pip check
```

Choose a new test folder: pytest can clean its temporary folder. Editable installation 0.9.0a1, help and dependencies are checked before delivery. The private dossier was produced from the four local copies; they and the workset remain unchanged. The examined headers are not independent evidence, and their details stay in `local/`. Public synthetic figures and the private real dossier are inspected separately; no real content is intended for GitHub.

## 16. Prepare the timing campaign worksheet

Prior plan **`0ad755c`**. The 0.9 software dossier already exists. This supplement prepares documents for a future trial, without repeating the audit, reopening a FITS file or consulting a historical source. No analysis code or application version changes. Unspecified equipment and versions remain **to be confirmed**. Missing information does not imply that equipment is available or absent.

![Conceptual diagram of documents and decisions to prepare before a campaign, then a separate archive review](../images/fiche-campagne-temps.png)

*Diagram of a procedure not yet carried out, without a screenshot or instrumental measurement. Blocks indicate work to do and human decisions to document; they do not describe an approved trial. [SVG version](../images/fiche-campagne-temps.svg).*

### Copy and complete the templates

The [operational worksheet (French)](../CAMPAGNE-TEMPORELLE.md) provides full commands for copying to a new local folder. The five public sources are:

- [configuration.example.json](../../examples/timing-campaign/configuration.example.json): configuration, use, reference, criteria and historical status; unknown values are null.
- [planned-runs.example.csv](../../examples/timing-campaign/planned-runs.example.csv): unexecuted proposal for three blocks of ten repetitions; durations and positions within the session remain blank.
- [measurement-log.blank.csv](../../examples/timing-campaign/measurement-log.blank.csv): log header, without any measurement row.
- [uncertainty-budget.blank.csv](../../examples/timing-campaign/uncertainty-budget.blank.csv): proposed contributions, without values or combined uncertainties.
- [review.blank.md (French)](../../examples/timing-campaign/review.blank.md): review questions before testing and after results, all unanswered.

After copying as described in the worksheet, these commands let you view the local configuration and schedule:

```powershell
Get-Content -LiteralPath '.\local\ma-campagne-temps-01\configuration.json'
Import-Csv -LiteralPath '.\local\ma-campagne-temps-01\planned-runs.csv' | Format-Table
Import-Csv -LiteralPath '.\local\ma-campagne-temps-01\measurement-log.csv' | Measure-Object
```

The initial log must contain **zero measurement rows**. The three blocks propose 30 repetitions in total, without inventing dates, exposure durations or references. Adapt this schedule to an actually confirmed configuration before freezing it. This number is neither an instrumental standard nor an accuracy guarantee. Keep rejected rows and their reasons during a future trial.

### Prepare supporting evidence and review

Enter the intended use, measurand, tolerance and its definition. A measurand is the quantity to be measured. Then document the available independent reference, its traceability, uncertainty and the method linking the physical event to the timestamp. Firmware/application versions and mode must be confirmed with supporting evidence. PROGRAM/CREATOR values from the older dossier are not turned into verified firmware.

Fix criteria, exclusions, session duration and blocks before testing. Keep a frozen version and its hash with the responsible person and review time. A change after examining results must remain an explicit revision. The budget includes units, uncertainty types, coverage and dependencies to examine. Blanks do not mean zero, and contributions are not combined automatically.

Decisions for the tested configuration/period and for older archives remain separate. Ticking a review box or changing a Boolean in a file is not a software check, performance evidence or permission to unlock exports. Older archives remain unqualified without an applicable link to the evidence.

### Preparation results and checks

JSON/CSV templates and their columns are checked: three consistent blocks, no measurement row, no invented result and false qualification statuses. The PowerShell copy commands were executed in a new local verification folder: five files copied, three blocks proposed, zero measurements. Links, PNG/SVG illustrations and files intended for Git are checked. **The 223 tests belong to application batch 0.9; this documentation supplement claims no new execution.**

A private working dossier is prepared from only the timing report already produced locally, whose hash is preserved before/after. The report remains unchanged; no FITS file or historical source path is opened. Completed templates, operator information, equipment evidence and local status stay in `local/`, excluded from Git. Preparation performs no acquisition and does not declare the campaign ready to qualify a clock.

## 17. Search for moving objects in invented images

Plan **`a072ff1`**, dated 17 November 2026, precedes coding and evaluations. Qualification of real times still awaits independent evidence. We can train and test an algorithm with known fictional positions and times. No real image or USB drive is used. The [guide for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#13-mission--retrouver-les-points-qui-bougent) explains this task in simple words.

### Generate, search, then count

Choose two new folders:

```powershell
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\python.exe -m gar moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

The generator creates 18 sequences of eight images: six situations repeated with three noise seeds. A seed is a number that lets us reproduce exactly the same random draw. Images are 256×256 pixels and already share a coordinate system; the seconds are invented. Easy cases deliberately avoid nearby stars; difficult cases are evaluated separately.

Detection searches for points, removes those that appear fixed and tries straight-line trajectories. It builds all its candidates **before reading the true positions**. The answer file does not improve trajectories. It then lets us count recovered objects, missed objects and false candidates. Hashes of images, manifest and truth are kept before/after.

| Situation, across three seeds | Injected | Recovered | False candidates |
|---|---:|---:|---:|
| Two isolated bright moving objects per sequence | 6 | 6 | 0 |
| Control without a moving object, with defects and independent flashes | 0 | 0 | 0 |
| Moving object absent from two images | 3 | 3 | 0 |
| Faint and very slow moving objects | 6 | 1 | 0 |
| Passage near a star | 3 | 3 | 0 |
| Small common coordinate error | 3 | 3 | 0 |

![Counts actually calculated on eighteen synthetic sequences, with missed objects retained](../images/exemple-mobiles-bilan.png)

*Synthetic chart, not a screenshot. The 0/0 control has no injected object; its recall is undefined, not 100%. Difficult cases remain visible. [Detailed SVG by sequence](../images/exemple-mobiles-bilan.svg).*

The main criteria require recovery of the six nominal moving objects and three intermittent ones, zero false candidates on controls, position P95 ≤0.75 pixel and vector velocity error ≤0.03 fictional pixel/s. They are satisfied on this suite: P95 about 0.075 pixel and maximum velocity error about 0.0012 pixel/s. In total, 16/21 injections are recovered; the five missed ones are in the faint/slow scenario. This does not prove universal recall or a zero real false-positive rate.

The first generator placed the control's separate flashes along a line. This construction was corrected to make them spatially independent. The initial trial is kept locally, and illustrated results use the corrected suite without changing thresholds.

### Read the files and create the images

`moving.json` keeps parameters, selections, candidates, errors, rates and hashes. `candidates.csv` gives measured trajectories in pixels and fictional seconds. `moving.svg` and `report.md` explain results and limits per sequence. Code 0: main criteria satisfied on the complete suite; code 2: criteria not satisfied or incomplete suite; code 1: analysis impossible.

Install the optional plotting tools in the same environment, then make the figures:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/figures-tested.txt
.\.venv\Scripts\python.exe examples/plot_moving_demo.py local/demo-mobiles-input/manifest.json local/demo-mobiles-report/moving.json local/demo-mobiles-figures
```

![Last synthetic image with the measured positions of the two candidates](../images/exemple-mobiles-image.png)

![Animation of eight synthetic images with measured trajectories](../images/exemple-mobiles-animation.gif)

*The three figures are calculated from synthetic pixels and the frozen report. The GIF contains eight images; coloured lines connect positions already measured. No personal observation image is used or modified. The first plotting attempt used a Python without the `gar` package. The guide now explicitly uses the Python installed in `.venv`, with its plotting tools, to avoid mixing environments.*

### Understand limits and check reconstruction

The [prototype contract (French)](../CONTRAT-MOBILES-SYNTHETIQUES.md) details preregistered parameters, fixed-source removal, radii and resource limits. Moving objects that are too slow may be removed with stars; faint points may remain below the threshold. The model does not handle all blends, accelerations, streaks or coherent defects. It adds neither full position/velocity uncertainty, sky-coordinate conversion nor real timing qualification.

The **241 tests pass**, including 18 new cases: known trajectory, stationarity, slowness/speed outside the domain, missing images, low counts, no truth leakage, one-to-one matching, full checks on pixels, invalid markers/times/hashes/paths, forbidden network, preservation and subsets without a complete verdict. The animation and charts are inspected separately. Versions, help, installation, dependencies and reconstruction are checked before publication.

Reconstruction in a clean copy revealed a missing instruction: the parent folder of `--basetemp` did not yet exist. The first run there therefore produced 47 passing tests and 194 setup errors before analysing the affected cases. The guide now creates `local/parcours` with `New-Item` before testing. Full verification is repeated after this correction. It uses a new local dependency installation and only synthetic examples, without USB access.

After correction: **241 tests passed in 32.77 seconds**, consistent dependencies (`pip check`), then **24 successful task commands** in this independent installation, including figures and the GIF. Outputs and traces stay private in `local/`. The copy was rebuilt from only Git-tracked files, without reusing the existing environment or reports. This check is not a trial on a fresh Windows system or with a child.

The new [complete beginner guide (French)](../DEMARRER-DE-ZERO.md) starts with installing Python/Git, obtaining code, building the application and trying **every available module**. It links folders to recipes, explains return codes, gives expected results and a troubleshooting table. Its images are identified diagrams or actual synthetic results, without fake screenshots. Steps are checked in new working folders.

## 18. Test the limits without changing the rules

Plan **`6f3e6c5`**, dated 17 November 2026, was committed, published and verified on GitHub before coding. It freezes the engine and experimental conditions. The [task for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#13-bis-mission--trouver-les-limites-du-chercheur) explains each step simply. The [protocol and complete tables (French)](../LIMITES-DETECTEUR.md) preserve details and limits.

### What we change in the images

A useful experiment changes one condition and observes what happens. Here, recipes make **120 sequences, 960 images and 110 moving objects**, with five new seeds. A seed lets us reproduce a draw. The same stars and noise for each seed support comparisons between conditions. This creates neither statistical independence between all cells nor validation by another team.

We change brightness, speed, noise, then common field motion. We keep the detector's rules. Cases with drift or rotation deliberately fall outside its aligned-image assumption: no registration is performed in this trial. The program must not claim scientific qualification simply because it finished calculating.

### Three commands to reproduce the results

Use Python and the plotting tools from `.venv`, at the project root. Choose new folders and allow about 260 MB for images, plus products:

```powershell
.\.venv\Scripts\python.exe examples/moving_limits.py make local/limites-entree
.\.venv\Scripts\python.exe examples/moving_limits.py run local/limites-entree/suite.json local/limites-rapport
.\.venv\Scripts\python.exe examples/plot_moving_limits.py local/limites-entree/suite.json local/limites-rapport/limits.json local/limites-figures
```

`make` generates, `run` measures, and the last program draws. These recipes returning 0 means the requested task completed; it does not promise recovery of 110 moving objects. Existing output is refused. Results are in `report.md`, `limits.json` and `sequences.csv`. The four subfolders retain native reports. Their original-complete-suite verdicts remain false because these are not the original 18 sequences. `progress.json` indicates completed batches; stopping keeps partial products and produces no complete summary. Restart in a new output folder.

### Read the images and retain failures

![Map of actual recovery and false-candidate counts on the synthetic set](../images/limites-detecteur-grille.png)

*Each cell represents five fictional repetitions. Peaks in ADU above the background, speeds in pixels per invented second; no magnitude or universal detection boundary. ADU are the image's digital intensity units.*

At 0.03 pixel/s, all moving objects are missed, even bright ones: the stationary filter and speed bound limit the search. At a 12 ADU peak, only one is recovered among the grid's 20 injections. The small sample does not describe a monotonic sensitivity curve. At peaks 30 and 120, the other three speeds each give 5/5. No false candidate in the grid.

![Same peak and speed, four fictional noise levels](../images/limites-detecteur-bruit.png)

At a 30 ADU peak and 0.5 pixel/s speed, noise sigma 2 and 4 give 5/5; sigma 8 and 16 give 0/5. Noise here is Gaussian and added to the model, without S50 sensor calibration. Peak/noise ratio is not a photometric signal-to-noise ratio.

![Descriptive geometry summary; unaligned cases are outside the domain](../images/limites-detecteur-geometrie.png)

The six geometric conditions each recover 5/5 moving objects. However, drift 0.15 produces **200 false candidates**, and its combination with rotation produces **194**, across five sequences each. These are mainly stars carried by field motion. The points exist in the pixels but are not the injected moving objects being sought. Zeros in other conditions, including small rotations, do not prove general tolerance of alignment errors.

![Last image for seed 101: aligned images and drifting field, measured candidates](../images/limites-detecteur-comparaison.png)

![Animation actually calculated on eight synthetic images of the same field](../images/limites-detecteur-animation.gif)

*Comparison fixed to seed 101, without choosing a favourable realization afterwards. Green circle: known answer, drawn after detection; blue cross: matched candidate; orange cross: false candidate in the exercise. Right: 40 drifting stars become 40 false candidates in this sequence. No real FITS file and no fabricated screenshot.*

The ten controls without moving objects give zero false candidates, including with hot pixels, independent flashes and a short streak on two images. Their recall is undefined (0/0). Ten controls and five repetitions per condition cannot demonstrate a universal success probability or a zero real false-alert rate.

### Checks, provenance and next steps

Text hashes of the two frozen sources are checked before/after. FITS files, manifests, truth, protocol and reports are kept with their hashes. The engine builds candidates before reading answers. Position/velocity errors cover matched objects only. Missed ones remain counted, without invented numeric errors. False-candidate rates use fictional time coverage of 70 seconds, not an instrumental exposure duration.

The 19 new cases and the whole suite pass: **260 tests in 26.38 seconds** during batch verification. They check, among other things, known geometry, reproducible paired generation, engine freezing, aggregation, integrity and interruptions preserving partial products. The first figures cut off legends. Their layout was corrected and images re-examined, without changing results. The GIF's eight images and command reproduction are checked before publication; all FITS sets and reports stay under `local/`.

Final verification reran the **27 guide commands** from committed code `615712e`, without tracked changes, in new synthetic folders and with the same Python environment. The 960 images were regenerated with identical hashes. The four native reports, metrics and five figures (four PNGs and the GIF) are identical. The aggregate summary records new provenance. It is not presented as byte-for-byte identical despite that different provenance. An extra check matches each seed's 40 drift false candidates to the corresponding clean control's 40 distinct stars, with maximum extrapolation difference below 0.065 pixel. Traces stay in `local/`, and public files are reviewed before sending.

The application remains 0.10.0a1, without new dependencies or engine changes. The priority revealed is to **test registration before moving-object searches**, in a later synthetic batch with criteria fixed in advance and held-out check stars. Neither this conclusion nor software tests qualify real timestamps, sky positions or Seestar performance. USB read permission was not used: this batch works only on local synthetic files.

## 19. Connect registration to searches for synthetic moving objects

Plan **`286af43`**, dated 17 November 2026, was committed, published and verified on GitHub **before coding**. The batch connects existing functions with frozen sources and the same dependencies; the application remains 0.10.0a1. The [protocol details (French)](../RECALAGE-MOBILES-SYNTHETIQUES.md) give all conditions, hashes and criteria. The [task for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#13-ter-mission--stabiliser-les-positions-avant-de-chercher) explains the same exercise in simple words and images.

### Generate, then compare

New seeds 607, 701, 809, 907, 1009 give 40 sequences of eight images: 320 images and 30 moving objects. Four main conditions: aligned, drift at 0.15 fictional pixel/s, total rotation of 2 degrees, and their combination. An 8-degree rotation remains descriptive. Two controls without moving objects and a case with only 12 stars complete the set. The same fields and noise per seed make comparisons paired, without independence between all cells. Images are simplified single-plane images, not a calibrated S50 simulation.

In new folders under `local/`, allow about 86 MB for FITS files, plus products:

```powershell
.\.venv\Scripts\python.exe examples/moving_registration.py make local/recalage-mobiles-entree
.\.venv\Scripts\python.exe examples/moving_registration.py run local/recalage-mobiles-entree/manifest.json local/recalage-mobiles-entree/truth.json local/recalage-mobiles-rapport
.\.venv\Scripts\python.exe examples/plot_moving_registration.py local/recalage-mobiles-entree/manifest.json local/recalage-mobiles-entree/truth.json local/recalage-mobiles-rapport/comparison.json local/recalage-mobiles-figures
```

**Expected result: code 2 for analysis, codes 0 for generation and drawing.** Analysis finishes the 40 sequences, but not all global criteria are satisfied. This code 2 must neither be ignored nor presented as installation failure. Results and reasons are in `comparison.json`, `comparison.csv` and `report.md`. The forty individual files keep models and candidates before evaluation. `progress.json` distinguishes complete calculation, interruption and completed sequences. Stopping does not produce a complete summary.

The before branch searches native detections. The after branch reuses **the same detections**, transformed towards the measured stars in the first image. No FITS file is resampled or written. Models are estimated without the exact motions, from the registration module's stellar detections. Checks are separated before hypotheses/fitting in each frame, then compared after freezing. They do not form an independent catalogue over the whole series. The shared measured reference carries correlated errors. One rejected frame blocks its sequence's after branch, without a fallback identity transformation or quiet removal of that frame.

### See rejections before comparing performance

![The five main rejections and five negative cases remain visible](../images/recalage-mobiles-disponibilite.png)

Of the 20 main sequences, **15 are usable after registration**, and their 15 moving objects are recovered without false candidates. The other five are blocked: matched checks cover only three quadrants instead of the required four. The ten controls pass the check and give zero candidates afterwards. The five negative cases with 12 stars are all blocked: nine fitting matches and three check matches, below minima 20 and 10. An unavailable branch is not zero false candidates; corresponding fields remain `null` or empty.

![Fitting stars and checks, with one quadrant lacking a matched check](../images/recalage-mobiles-refus.png)

*Annotation of synthetic pixels actually generated: first main rejection in manifest order, aligned sequence 907, image 3/8. Residuals are small, but check coverage remains insufficient. No criterion was relaxed after measurement.*

### Compare the same sequences on both sides

![Paired before/after comparison, with the number of available sequences indicated](../images/recalage-mobiles-comparaison.png)

For the main drift and combined conditions, the **seven comparable sequences** go from **557 false candidates to zero**, while keeping their seven moving objects. Three after branches remain unavailable in these two conditions. The overall reduction across all ten planned sequences is therefore **undefined**, not 100%. The before total for the ten is 795. Claiming “795 → 0” would compare different sets. Tables keep both the summary of all sequences and paired counts.

The five main rejections are distributed as follows: one aligned, one drift, one rotation and two combined. The three drift/combined rejections are included in this total. The descriptive 8-degree rotation gives 5/5 available, with moving objects retained. Check lists differ between frames and conditions. This result does not prove that a larger rotation improves registration.

On the fifteen available main moving objects, position-error P95 is about **0.0761 pixel**, with maximum vector velocity error about **0.000895 fictional pixel/s**. These numerical criteria are satisfied conditionally on matched objects. Requirements covering the twenty sequences, their twenty moving objects and their overall absence of false candidates are not demonstrated. Negative cases and controls satisfy their criteria. The eight preregistered criteria and their false verdict are retained in the report, without new engine tuning.

### A coordinate animation, with unchanged pixels

![Accepted example: raw and registered positions on the same fixed background](../images/recalage-mobiles-superposition.png)

![Eight sets of measured positions overlaid on the first image's background](../images/recalage-mobiles-animation.gif)

*Example `combined-s607` fixed in the plan: 79 false candidates before, zero after, moving object retained. The background is the first image and stays fixed; only symbols for measured positions change. These are not FITS files registered by interpolation. Grey: detections; orange: false candidates; blue: matched candidate; green: injected truth, added to the drawing only after searching. The full summary retains rejections from other seeds.*

### Check and preserve limits

Frozen engines, FITS files, manifest, truth and individual reports are checked by hashes. Truth coordinates are read only after the models and candidates of all 40 sequences. Their role is evaluation and drawing. No USB access or analysis network, no real observation opened. Outputs stay in `local/`; only selected synthetic figures are copied into public documentation.

The **277 tests pass in 26.55 seconds**, with 17 new cases: geometry, overlap, rejection, held-out checks, pixel integrity, native branch measured only once, truth separation, partial campaigns, unmet criteria and comparable counts. A first test example changed only 5% of errors and did not force P95 above its limit. The synthetic test case was corrected without changing the threshold or experimental data. Legends obstructing the first figures were moved, and figures re-examined. Reproduction of commands and results from committed code is checked before publication.

Final verification from **`6235af5`**, without tracked changes, in new folders and with the same Python environment: **30 commands** in the guide yield expected codes, including code **2** for the new analysis. The 320 regenerated images have identical hashes. The 40 frozen individual reports, models and candidates are identical, and paired counts in the final summary reconcile with the same measurements. The four PNGs and GIF are identical to the five public illustrations. Report provenance changes, not the experimental result: 15 main sequences available, five blocked, overall reduction undefined and global criteria false. No trial with a child or on fresh Windows is claimed; traces and data stay under `local/`.

The result calls for studying **a better-distributed selection of check stars** in another batch with a new plan and evaluation set. Held-out checks and spatial requirements must remain. Rejections must not be lifted simply because the model looks accurate on available stars. Faint/slow cases, calibration, the clock and the absolute sky-coordinate error budget remain open. This batch qualifies no real scientific use.

## 20. Hold out better-distributed checks and prepare the Seestar pilot

Plan **`bbe9776`**, dated 17 November 2026, was committed, published and verified on GitHub before coding. The [detailed recipe (French)](../CONTROLES-SPATIAUX.md) compares historical and spatial partitions on the same new images with the same thresholds. It belongs to experimental examples. Usual commands and frozen engines remain unchanged, and the application remains 0.10.0a1. The [task for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#13-quater-mission--répartir-les-étoiles-de-contrôle) explains the principle with images.

### Hold out checks before searching for the model

A held-out check set must allow checks in several parts of the field. The spatial method sorts measured centres into intersections of the four quadrants and 3×3 cells. It shuffles indices within compartments with a fixed seed, then visits quadrants and cells in turn, skipping empty compartments. The check count remains the integer quarter of detections, with at least one point; the others are used for fitting.

![Partition actually calculated on the same synthetic stars](../images/controles-spatiaux-selection.png)

*Blue: detections used for fitting; orange: checks held out before matching, hypotheses and fitting. Titles show check matches measured after freezing. No known answer or residual was used to select checks.*

Historical functions for detection, hypotheses, fitting, matching, metrics and moving-object search are reused. No threshold is lowered and no partition retried after rejection. Checks remain held out per frame and share a measured reference. This does not make all errors statistically independent. One rejected frame still blocks its sequence's after branch.

### Reproduce the comparison

New seeds 1103, 1201, 1301, 1409, 1511 give **50 sequences, 400 images and 30 moving objects**. The eight conditions of batch 13 are supplemented with a genuinely empty quadrant and a narrow band, without a moving object. All images are synthetic, single-plane, without Bayer or a calibrated S50 model. Fields and noise are paired between conditions for a given seed.

From the root, with plotting tools installed, choose new folders and allow about 108 MB for FITS files, plus reports:

```powershell
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py make local/controles-spatiaux-entree
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py run local/controles-spatiaux-entree/manifest.json local/controles-spatiaux-entree/truth.json local/controles-spatiaux-rapport
.\.venv\Scripts\python.exe examples/plot_spatial_controls.py local/controles-spatiaux-entree/manifest.json local/controles-spatiaux-rapport/spatial.json local/controles-spatiaux-figures
```

**Expected codes: 0, 0, 0 on this set.** Analysis reports `critères exploratoires : True` (“exploratory criteria: True”). Code 2 would mean a report produced with an unmet criterion; 1 means analysis is impossible. The older batch keeps its code 2 and five main rejections on its own set. New data do not retroactively correct that result.

`spatial.json` contains both methods per condition/seed, models, check indices and metrics, candidates, errors on matched objects, counts and transitions. `comparison.csv` and `report.md` give a readable summary. The fifty individual files retain both methods before evaluation. They are frozen before the first reading of truth coordinates. `progress.json` keeps progress and interruptions. An incomplete batch is not presented as finished; an unavailable branch is not zero false candidates. Inputs and outputs stay under `local/`, without links, overwrites or analysis network access.

### Count the gain without mixing sets

![Availability on the same images, with all three types of negative cases retained](../images/controles-spatiaux-disponibilite.png)

On the twenty main sequences of **this new set**, the old partition makes 17 available and the spatial one 20. The spatial method recovers all twenty moving objects without false candidates. The seventeen main sequences accepted on both sides retain their seventeen moving objects, without new false candidates. The other three change from rejected to available. The descriptive 8-degree rotation and one control each gain one available sequence. No accepted sequence becomes rejected in this trial.

The spatial method's twenty main moving objects give position-error P95 **≈0.0776 pixel**, maximum vector velocity error **≈0.00110 fictional pixel/s**. The ten controls are accepted without a candidate; the fifteen negative cases remain blocked. All eight criteria fixed before measurement are satisfied. This demonstrates a result on these images, not a universal success probability or actual telescope accuracy.

The previous batch 13 comparison remained at **15/20 on its older seeds**. Do not claim “15 → 20” between different sets. Here, comparison on the same new images is **17 → 20**. Errors are conditional on matched sources and accepted subsets differ. No universal accuracy improvement is inferred from the availability gain alone.

### Real gaps remain rejections

![Three insufficiency cases actually present in the synthetic images](../images/controles-spatiaux-negatifs.png)

*Seed 1103, second image of the negative cases: twelve stars, empty quadrant and narrow band. Orange: checks actually selected. A better visit order across areas creates neither stars nor covered area. All fifteen negative sequences remain rejected.*

![Eight synthetic images showing selections before fitting](../images/controles-spatiaux-animation.gif)

*Combined sequence and seed 1103 fixed in the plan. The first image is the common reference, without a fitted partition. Following images show per-frame checks on their synthetic pixels. These are synthetic images actually calculated, not screenshots.*

### Software checks and correction of an illustration

The **297 tests pass in 46.51 seconds**, including twenty new cases: determinism, unique and complementary indices, coverage and actual gaps, separation before fitting, perturbed checks with a frozen partition, shared detection, transitions and paired comparison, partial campaigns, read-only access and truth after both methods across the whole campaign. Hashes of historical engines and the previous recipe are checked; FITS files and frozen reports are preserved.

Visual inspection found an incorrect sequence match in the negative-case drawing. Circles came from a different case than the displayed background. The drawing program was corrected before publication, and figures re-examined. Calculated results, criteria and pixels were not changed. Initial drawings remain in local trials. The set, models/candidates, measurements, figures and teaching commands are reproduced from committed code before publication.

This reproduction succeeded from **`74b57b0`**, without tracked changes, in new folders and the same environment: **33 commands** with expected codes, **400 images** identical by hash, fifty frozen individual reports and two methods identical in models/candidates/summary. The three measurement/selection PNGs, eight-image GIF and conceptual PNG are identical to public illustrations. The older recipe keeps code 2 and its rejections; the new one gives 0 on the new set. Provenance changes with the clean commit, not results. Traces stay local; no user trial with a child or on fresh Windows is claimed.

### When should we move to Seestar images?

![Prepare the series, run an exploratory trial, then qualify scientific measurements](../images/passage-seestar-pilote.png)

*Conceptual diagram, not an instrumental result or screenshot. It describes entry conditions, without a promised date.*

Real observations already support inventory and stellar checks on local copies. The existing local manifest confirms only the small sample already documented. No real FITS file or USB path was opened in this batch. It is insufficient for our tracking chain. The [Seestar transition document (French)](../PASSAGE-AUX-IMAGES-SEESTAR.md) proposes **the next batch to prepare a compatible real series**, first consulting local manifests and available copies. If the series is suitable, plan and run a separate exploratory pilot. Otherwise, specify the files to copy before proceeding.

A real trial need not wait for every project feature. It must establish Bayer/mono/RGB pixel handling, frame order, registration and checks. Scientific times and the error budget remain to be qualified before physical velocities or submissions. Real observations must never be relabelled synthetic to bypass protections. USB permission remains read-only and was not used here. Only selected synthetic/conceptual illustrations are published.

## 21. Prepare eight real frames and publish authorized examples

Plan **`594c19e`**, dated 17 November 2026, was committed, published and verified before coding and copying. Supplement **`ae07304`** was then published before distribution code, after the maintainer's explicit authorization to share real images under Creative Commons Public Domain, implemented through **CC0 1.0 Universal**. The [detailed preparation (French)](../PREPARER-SERIE-SEESTAR.md) gives the contract. The [task for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#nouvelle-mission--préparer-huit-poses-seestar) lets you repeat the steps on synthetic images without a USB drive.

### Select without looking at pixels

We used only the existing local manifest to group sessions with the module already delivered. Eligible groups are ranked by decreasing member count, then identifier. The first chronological block of eight distinct 2D primary HDUs with positive declared intervals ≤30 s is retained. Configurations remain separate; incompatible stacking counters and unsafe paths are refused. No new recursive scan of the drive and no selection based on attractive images or a detected moving object.

The source root is explicitly supplied in the private plan. The planning command does not probe it or automatically reopen the inventory's old path. It produces `plan.json`, `selection.json` and a local report, or an explicit shortage of data (code 2). Observation dates, paths, coordinates and names stay in ignored directories.

### Copy only the eight listed files

After plan publication, the medium and declared folder were checked. `gar workset` read only selected sources in `rb`, into new local destinations in `xb`. For all eight frames, historical hashes, source-before hashes, copy hashes and source-reread-after hashes agree. Source size and modification date are checked during copying. Full headers are collected from the copies. No FITS file is rewritten, no cache/report/folder is created on the medium, and no source is moved or deleted.

`prepare_seestar_series.py audit` then opens only those local copies. It checks hashes, agreement with the plan, primary HDU, dimensions, observed configuration, declared dates and durations, then pixel reading and finite values. Missing fields remain unknown. The ≥65 000 count is descriptive, without assumed calibrated saturation. All eight files completed this check, with `copies_prepared: true`. This status validates neither a shared field checked against stars, registration, time nor a moving object.

### Repeat the six commands with synthetic data

Use new folders from the root and the plotting tools already installed:

```powershell
.\.venv\Scripts\python.exe examples/make_series_demo.py local/serie-demo-archives
.\.venv\Scripts\gar.exe inventory local/serie-demo-archives --output local/serie-demo-inventaire
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py plan local/serie-demo-inventaire/manifest.json --source-root local/serie-demo-archives --output local/serie-demo-plan
.\.venv\Scripts\gar.exe workset local/serie-demo-plan/selection.json --output local/serie-demo-copies
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py audit local/serie-demo-plan/plan.json local/serie-demo-copies/workset.json --output local/serie-demo-audit
.\.venv\Scripts\python.exe examples/plot_series_preview.py local/serie-demo-audit/series.json local/serie-demo-apercu
```

**Expected result: six codes 0**, twelve synthetic frames inventoried, eight selected/copied/checked, synthetic preview produced. Selection rejections give code 2 without inventing a selection. Reading/integrity problems can leave an incomplete report, which must be kept. Choose a new output after resolving the problem, without cleaning sources.

![Preview actually calculated on synthetic copies in the public exercise](../images/exemple-preparation-serie.png)

*Twelve images were invented for this exercise; eight are retained. Tests use no personal observations, even to check code branches intended for real inputs.*

### Look at a real series, with its distribution authorization

![Eight real Seestar frames rendered in grey and distributed under CC0](../images/reels/seestar-serie-cc0.png)

![First real frame of the same series, CC0 example](../images/reels/seestar-pose-01-cc0.png)

*Real observations, not synthetic pixels or screenshots. The [CC0 notice (French)](../images/reels/LICENCE.md) lists exactly these two PNGs and describes their provenance. A 2×2 average followed by an asinh stretch, fixed from the first frame, provides the shared grey display. Exact FITS files are unchanged. These images validate neither scientific demosaicing/calibration nor any moving-object candidate.*

Real previews are private by default. Following the maintainer's explicit authorization, `--public-cc0` produced two renders with neutral titles and RGB re-encoding without inherited EXIF, text or PNG metadata. Only the two PNGs were copied into the dedicated public folder, with a CC0 1.0 notice and hashes of those PNGs. FITS files, full headers, dates/coordinates, paths and reports stay under `local/`. Sky pixels are deliberately public, without a promise to anonymize the field. Code and other documents retain GPL-3.0-or-later licensing.

### Checks and retained limits

The **316 software tests pass in 56.97 seconds**, including 19 new cases: planning without source access, deterministic chronological selection, incompatible groups, duplicates, dates/gaps, fewer than eight frames, unsafe paths, source changes, strictly local audit, differing headers, interruption and CC0 export without metadata. Tests of real-input mode also use invented images. These software checks are distinct from the real copying findings and do not qualify astronomical measurements.

Reproduction succeeded from clean commit **`2e57d18`**: six new teaching commands succeeded in new folders, twelve synthetic images identical by hash, eight prepared copies and an identical synthetic public preview. The previous 33 commands retain their verification documented in the previous batch, since their sources are unchanged. They are not presented as rerun for this supplement. The real plan and audit are identical, the eight copies unchanged, and the two CC0 PNGs reproduced identically. This verification blocks opening and probing the source volume: no new USB access. Older source hashes come from the copy log, not a new reading of the medium. Both public PNGs are RGB without embedded metadata. The notice, links and files intended for Git are checked. Detailed evidence stays under `local/`.

**What about candidates and GIFs?** Animations in earlier sections show simulations. In the latest synthetic spatial-check trial, twenty deliberately added moving objects were recovered on twenty main sequences, without false candidates in those cases. No search has yet run on this batch's eight real Seestar frames: `motion_searched` remains false. There is therefore no candidate or real-motion GIF from this series yet. This does not mean a search concluded that no object exists.

The real series now exists locally for the next batch: adapt Bayer processing and coordinates, register with held-out checks, then search and review candidates with an explicitly unqualified chronology. The synthetic recipe cannot directly accept the larger Seestar FITS files and must not relabel them synthetic. The [transition-to-real-data document (French)](../PASSAGE-AUX-IMAGES-SEESTAR.md) distinguishes this completed preparation from the exploratory pilot still to run. No scientific result or export is claimed.

## 22. First search trial on the eight real frames

**We now have a first real result: seven accepted alignments to the first frame, a completed search with zero candidates and a real before/after GIF produced locally.** The trial does not demonstrate the absence of every moving object. It concerns these eight images and planned thresholds. The clock, detector's real sensitivity, photometry and absolute astrometry remain unqualified.

Plan [**`8f5a64b`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/8f5a64b819d301f7c495b5e9903f3c622cf30639) was committed, published and verified before coding. The [new recipe (French)](../PILOTE-MOBILES-SEESTAR.md) keeps engines and older protocols unchanged. The [guide for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#nouvelle-mission--aligner-les-étoiles-et-chercher-un-mobile) proposes nine commands to reproduce a moving object, a control without one and a useful rejection. Every file in these exercises is invented.

### Understand what we are doing

Across eight photographs, the telescope can move: all stars slide together. We calculate the rotation and displacement that bring their positions back into the first photograph. About a quarter of stars are held out as checks before calculation. They serve neither hypotheses nor fitting. If checks cannot verify the result, searching is blocked.

The 2×2 average gives an intensity plane for searching, not a calibrated colour. Blocks containing a non-finite pixel or one ≥65 000 are masked. Detected positions return to native coordinates through `2*x+0,5`. Only those positions are transformed to measure trajectories; exact FITS files are never rewritten. GIF interpolation is only a display tool.

![Synthetic exercise for the new recipe: raw on the left, aligned display on the right](../images/exemple-pilote-seestar.gif)

*Animation calculated from invented images; no fake screenshot. The circle shows the measured candidate. The real series GIF is a separate file kept locally. The 0.6-second-per-frame cadence is artificial.*

### Three commands to start, then two controls

From the project root, with dependencies already installed and new folders:

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/pilote-exercice
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/pilote-exercice/plan/plan.json local/pilote-exercice/workset/workset.json local/pilote-exercice/audit/series.json --output local/pilote-exercice-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/pilote-exercice-analyse/pilot.json local/pilote-exercice-figures
```

The three expected codes are 0. The generator creates eight synthetic 512×512 Bayer images, a hundred stars and a moving object, with drift and rotation. It prepares copies, then audits them. Truth stays in a separate file that analysis does not open. The expected result is one candidate and seven accepted alignments. Drawing produces a GIF, a check chart and eight candidate thumbnails.

Repeating the guide's full commands with `--case control` gives zero candidates after a completed search, codes 0/0/0. With `--case insufficient`, twelve stars are insufficient: analysis code 2, search blocked, candidate `null`, raw GIF only; codes are 0/2/0. A rejected result is not zero candidates. Reading/integrity errors may keep an `incomplete` report, code 1. Preserve that trial before choosing another output. The first generation attempt passed a path instead of selection content to `prepare_workset`. That call was corrected on synthetic data and the partial folder kept, without an engine-threshold change.

![Held-out checks in the new synthetic exercise](../images/exemple-pilote-seestar-controles.png)

![Eight synthetic thumbnails for reviewing the candidate trajectory](../images/exemple-pilote-seestar-candidat.png)

*The chart does not replace coverage and count requirements. Thumbnails use the same field and measured positions. Invented answers are read only by result verification, never by searching or drawing.*

### What the real trial actually checked

The program re-audited the plan, workset and eight already local copies, then compared that new audit with the supplied one. Headers, dates, dimensions and hashes match; no archive path is opened. The real run blocked every opening or probing of an external volume, every FITS write and every network connection. No new USB access was attempted.

The seven models pass planned criteria without lowering a threshold: 64 to 77 matched checks per frame, nine cells and four quadrants, P95 about 0.69 to 1.09 native pixel below the 1.5 limit. The shared field is restricted by inverse transformations of every frame, with a 16-native-pixel margin. The trajectory search is complete: **zero candidates**, not a blocked analysis. The real GIF shows eight raw images and their aligned display; no moving-object circle is added.

Times are only differences between declared dates, not corrected UTC times or mid-exposure times. Trajectory fields use declared seconds. The program calculates no physical velocity or astronomical identification. Copies are hashed before/after analysis and drawing and remain intact. The earlier preparation report is preserved: its historical status does not replace the new verdict in `pilot.json`.

### Checks and limits

The 19 new synthetic tests cover recovery of the known moving object, a control without candidates, count rejection, return to native coordinates, inverse transformation, the true shared domain, masks, inconsistent headers/audit/hashes, no archive/truth/network access, read-only access, partial outputs and refusal to overwrite. A first test run could not create temporary folders because of Windows permissions. A new local output and required creation permissions allowed execution. This environment problem is not presented as scientific failure.

Final verification succeeded from clean commit **`80ada2e`**: **335 tests in 83.31 seconds**, nine new commands with expected codes, including 2 for rejection. The eight nominal FITS files, their models/positions/candidate and three public figures are identical. The three cases respectively give one candidate, zero and a blocked search. The reproduced real pilot retains seven models, positions and zero candidates. Its three private figures, including the eight-frame GIF at 600 ms, are identical. All eight copies remain intact, and guards record no attempt at external access or FITS writing. Report provenance follows the clean commit, without a claim of byte-for-byte identity with the first development report.

The 39 earlier teaching commands retain their previous evidence; not all were rerun for this batch. Public checks cover 175 files and 32 Markdown anchors. The two CC0 PNGs remain identical and without embedded metadata. Real GIFs and reports stay under `local/`, with provenance. Only the three new synthetic figures are copied into documentation. CC0 authorization for the two existing real PNGs does not publish new GIFs or coordinates. No trial with a child or on a fresh computer is claimed.

A zero result in eight images measures neither a false-positive rate nor the probability of recovering an object. Brightness, accessible speeds, masks, Bayer and nearby stars limit this exploration. A later protocol may evaluate injection recovery on real copies and dependence on thresholds, preserving this first trial unchanged. No discovery or scientific submission is claimed.

## 23. Publish authorized real examples under CC0

On 17 November 2026, the maintainer reaffirmed that their images may be published in the public domain and used as examples. This authorization also covers the pilot GIF and its illustrations. Plan **`5c662ae`** was committed, published and verified before distribution code. The [CC0 notice (French)](../images/reels/LICENCE.md) now lists exactly five media: the two earlier PNGs, real before/after GIF, its first view and real check chart. Older PNGs and their hashes are preserved.

### Look at the real sky, then understand the drawing

![Eight real Seestar frames before and after alignment, published under CC0](../images/reels/seestar-pilote-cc0.gif)

*Real observation, not an invented exercise or screenshot. Left: raw frames; right: their aligned display. Eight views, 0.6 second per view, looping. This is a chosen playback cadence for viewing, not the telescope's cadence. Stars are aligned by already checked models; this trial detected no moving object.*

Imagine placing transparent sheets in the same position to compare their points. The right-hand display does something similar. It uses interpolation to draw pixels in their new places. That drawn image is not used to measure trajectories. The previous batch's search used measured positions without rewriting FITS files. Publishing the GIF does not rerun searching or change its result: **zero candidates at planned thresholds**.

![Checks on real held-out stars, CC0 illustration](../images/reels/seestar-pilote-controles-cc0.png)

Left: each point measures a frame's P95 check-star errors in original-photograph pixels; it remains below the red limit. Right: the bar counts matched checks, above the minimum ten. Rules also require good distribution across the field. This chart comes from the real pilot report, without invented values or disclosure of private positions or headers.

### Prepare an authorized render

Normal mode keeps a private title for real observations. If the owner authorizes CC0 distribution, the explicit option prepares a public render from the report and already local copies:

```powershell
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/mon-pilote/pilot.json local/mon-pilote-cc0 --public-cc0
```

The names above are examples: you need your own prepared real results and a new output folder. This is not a command to add to the synthetic exercise. It refuses synthetic reports and images marked as invented. You can already view the CC0 media supplied in this repository without possessing the private FITS files. Exercise commands and answers remain unchanged.

The program checks hashes, reads copies in read-only mode and creates titles reading “images réelles — CC0 1.0” (“real images” under that licence). It removes inherited PNG metadata. The GIF keeps information needed for its colours, eight views, durations and loop, but no private comment, EXIF or XMP. The `figures.json` log stays local: do not copy it with public images. The notice gives names, hashes, provenance, transformations and licence only for distributed media.

### Check before publishing

The three new tests use only invented pixels, even when simulating an unmarked real input: refusal of a synthetic report, refusal of a mislabelled report whose images are synthetic, export without private metadata and input preservation. The **338 tests pass in 78.93 seconds**. New real PNGs are RGB without embedded metadata; the GIF has eight 600 ms views and a loop. The two initial PNGs, pilot report and eight copies are unchanged. Guards detect no attempted external access or FITS writing; no new analysis runs.

Reproduction succeeded from clean commit **`305eeed`**: three new CC0 media identical by hash, two earlier PNGs unchanged, three default-private renders identical to batch 16. The notice's five hashes and 36 Markdown anchors are checked. Report and eight copies are intact, without a new search. CC0-render guards record no attempted external access or FITS writing. The 178 public files are reviewed before publication; logs stay under `local/`.

Engine sources, search verdict and older evidence remain unchanged. Tests and synthetic examples are distinct from CC0 observations. FITS files, observation dates, paths, coordinates and reports remain ignored. Authorized sky pixels are deliberately public; they are not presented as anonymized. This verification claims no comprehension trial with a child or trial on a fresh computer.

## 24. Search for points added to the Seestar background

**This new trial recovers 10 artificial moving objects out of 36 on the real background, with 26 misses and zero unavailable cases.** It discovers no object: the control without additions exactly reproduces the natural pilot's zero candidates. Plan [**`9344495`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/9344495d49d8051e74663ab41e49de6ce05286eb) was committed and published on `codex/injections-seestar` before coding. The [detailed method (French)](../INJECTIONS-SEESTAR.md) and [task for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#nouvelle-mission--retrouver-des-points-ajoutés-exprès) explain the five new commands.

### Why add a point whose position we know?

Imagine hiding a small point in several photographs and moving it forward. We know where we put it, but the point finder does not receive those answers. It finds candidates first. Only then do we check what it recovered, what is missing and what is unmatched. This method helps explain the limits of a “zero candidates” result on a natural series.

![Control, faint point and brighter point on an entirely synthetic background](../images/exemple-injections-animation.gif)

*Entirely synthetic images and additions for the public guide. Green: injection answer added to the drawing after searching and scoring; cyan: actually matched candidate. No green circle is an invented detection. Playback at 0.6 second per frame is artificial; interpolation serves only display.*

### Preserve registration, thresholds and originals

We retain the pilot's eight already accepted models, detector and association, checked by hashes. This trial therefore measures recovery **conditionally on frozen registration**, not the whole chain's ability to recalculate good alignment in the presence of a moving object. Injection positions are mapped back into each frame through the inverse of the same models. This construction does not test their astrophysical error.

Three peaks (3/6/12 times first-frame noise), four speeds (0.03/0.15/0.5/1.2 native pixel per declared second), and three fixed starts/directions give 36 single-addition series, plus a control. Peak is not calibrated signal-to-noise. The Gaussian point has sigma 2.2 native pixels, truncated at five sigma. It is added to 2×2 float32 intensity planes in new local `.npy` files. No FITS file is rewritten, and no synthetic marker or false time is added to observations. Masks and confusion with stars are retained, without repositioning after results.

A neighbourhood outside the shared field with a 32-native-pixel margin makes the case unavailable. Searching then keeps the pilot's same thresholds, shared domain and associations, without silent truncation. The addition model simulates neither Bayer response, additional photon noise, a calibrated instrumental PSF nor an intra-exposure streak. PSF describes how an image spreads a point source. Times remain declared and unqualified.

### Repeat the five steps on an invented background

From the root, with dependencies installed and new outputs:

```powershell
.\.venv\Scripts\python.exe examples/make_injection_background.py local/injections-exercice-fond
.\.venv\Scripts\python.exe examples/injection_recovery.py generate local/injections-exercice-fond/pilot/pilot.json local/injections-exercice-suite
.\.venv\Scripts\python.exe examples/injection_recovery.py analyze local/injections-exercice-suite/manifest.json local/injections-exercice-analyse
.\.venv\Scripts\python.exe examples/injection_recovery.py score local/injections-exercice-suite/manifest.json local/injections-exercice-suite/truth.json local/injections-exercice-analyse/analysis.json local/injections-exercice-bilan
.\.venv\Scripts\python.exe examples/plot_injection_recovery.py local/injections-exercice-bilan/score.json local/injections-exercice-figures
```

The five expected codes are **0**. The synthetic background includes a hundred stars outside three injection corridors, noise and invented drift/rotation. Generation writes 296 derived planes, a manifest and separate truth. Analysis does not receive the truth file and freezes every result before scoring. Scoring matches at most one candidate per injection over at least five points, RMS ≤1 native pixel and vector velocity error ≤0.05 pixel per declared second. Drawing then reveals answers for faint/bright cases at speed 0.5 and position 1, preselected before measurement.

Synthetic result: **12/36 recovered, 24 missed, zero unavailable**, control without candidates. All three bright additions at speed 0.5 are recovered, and no overly slow addition at 0.03 is recovered. Faint missed cases remain published. Clear corridors simplify this exercise; it does not represent all confusion in the real background.

![Summary calculated on the new entirely synthetic background](../images/exemple-injections-carte.png)

*Each cell uses the three planned positions. Blocked cases remain displayed and are not turned into zero-result searches. Three paths on the same images are neither independent observations nor a universal detection probability.*

### Result on the real background and preserved files

All 36 injections are testable. Peaks 3: none recovered; peaks 6: one at speed 0.5 and one at 1.2; peaks 12: two at 0.15, three at 0.5 and three at 1.2. No addition at 0.03 is recovered. Total: **10 recovered, 26 missed, zero unavailable**. The control keeps exactly the initial pilot's detections and trajectories, with zero candidates. No unmatched candidate appears in this batch. On a real background, a possible unmatched candidate would remain of unknown origin, not an established false positive.

The two backgrounds, noise and declared times differ: 12/36 and 10/36 are not a statistical comparison of two sensors' efficiency. The full table is in the method document. Reports, positions, derivatives and mixed animations remain private under `local/`, explicitly titled “fond réel + ajouts artificiels” (“real background + artificial additions”). The three new public figures are entirely synthetic; the five existing real CC0 media remain unchanged. No USB reading or analysis network connection, no FITS writing; copies and natural report are intact.

### Checks and next decisions

The 19 new tests are entirely synthetic: nominal recovery and overly slow speed, amplitude/mask and inverse transformation, unique matching, no truth/archive/network access, determinism, refusal of models/paths/hashes/pickle, limits and interruptions. An incomplete or modified analysis cannot be scored. Every blocked case keeps candidates `null`, even within unknown global counts. Code 2 signals unavailable cases or failure of the synthetic exercise's criteria. Code 1 preserves errors/incompleteness. Choose a new output after correction, without deleting trials.

The full suite passed **357 tests in 123.13 seconds from clean commit `7c663f7`**. Internal review strengthened relative-time checks against copies' declared dates. A test refuses disagreement, and batch data remain consistent. Inspection of the first thumbnails showed faint points poorly. Display contrast was made readable with limits fixed at first-frame background −3 sigma and +15 sigma, shared by all three views. Detector, measurements and results remain unchanged. Drawing checks and the suite are rerun after these adjustments.

Reproduction from that clean commit succeeded: five new commands with codes 0, **296 derivatives and 37 individual results identical per background**, the same summaries and three identical figures for each background. The exercise's eight FITS files, eight real copies, natural pilot and five CC0 media are intact. No attempted external access or FITS writing; 186 public files and 39 Markdown anchors checked. The 48 previous commands retain their evidence without all being rerun. Provenance changes with the new commit and output paths, not results. Aggregate reports are not all presented as byte-for-byte identical.

This first summary shows misses under planned conditions, without claiming a limiting magnitude or universal efficiency. Any new PSF, trajectory or threshold change will require a preregistered protocol. Thresholds are not lowered to make this batch succeed. Integration goes through [PR no. 1](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/1) from the dedicated branch to `main`, with internal review of 22 files and preservation of protocol commits. Tests are local; no automated GitHub check is configured at this stage. No trial with a child, on a fresh computer or independent scientific review is claimed. Measurements remain exploratory and mixed data private.

## 25. Diagnose the 26 misses with frozen positions

**The real background's 26 misses are reconciled: nine additions are outside the planned speed range; the other 17 lack enough nearby positions recorded at detection.** No threshold changed and no search reran. Plan [**`b69ca08`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/b69ca0894acb40c404856ecf482eaf014e799332) was committed, published and checked on `codex/diagnostic-manques` before coding. The [detailed diagnostic (French)](../DIAGNOSTIC-MANQUES.md) gives the rules. The [new task for ages 10 and up (French)](../DEMARRER-DE-ZERO.md#nouvelle-mission--comprendre-les-points-manqués) explains the two commands.

### Follow three gates without repeating the work

We read already frozen arrays: detections mapped to the reference by the accepted model, points in the shared field and points retained after the stationary filter. We check hashes and ordered subsets, with a numerical tolerance of 10⁻⁹ pixel that moves no position. Removed counts must agree. Detection, filtering and association functions are not called.

For each image, we compare distances to the known addition after searching. The main 1.5-native-pixel neighbourhood reuses the existing association radius; the 3-pixel context reuses the existing stellar radius. Five images and 40 declared seconds remain support conditions. Proximity does not prove that the recorded point is the addition. If the two radii indicate different limiting stages, the diagnostic retains the ambiguity.

![Diagnostic calculated from arrays of the entirely synthetic set](../images/exemple-diagnostic-manques.png)

*The synthetic set retains 24 misses and twelve recoveries. The real background retains 26 misses and ten recoveries; this public figure does not represent it. A main finding is not a demonstrated physical cause and does not hide evidence from other stages.*

### Two commands after scoring the exercise

From the root, with the previous injection exercise completed and new outputs:

```powershell
.\.venv\Scripts\python.exe examples/diagnose_injection_misses.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques
.\.venv\Scripts\python.exe examples/plot_miss_diagnostics.py local/exercice-diagnostic-manques/diagnostic.json local/exercice-diagnostic-figures
```

The two expected codes are **0**, with nine out-of-domain speeds and fifteen cases with limited support from detection in this synthetic set. The first command checks the score and every frozen candidate before opening answers. It checks the existing mathematical matching, then writes `diagnostic.json`, `diagnostic.csv` and `report.md`. The second loads pixels only to draw, with frozen model and display contrast. It writes a diagram and a sheet of eight views per category. The first lexical identifier is chosen under the rule published before diagnosis.

![Overly slow synthetic addition, with stationary removal visible in the arrays](../images/exemple-diagnostic-vitesse.png)

![Synthetic addition without enough support in the recorded positions](../images/exemple-diagnostic-detections.png)

*Green circle: injection answer, not a detection or physical size. Cyan: nearby retained point; orange: nearby removed point; grey: nearby control point. Markers and matrix use 1.5 pixel; the 3-pixel context stays in the report. Pixel interpolation serves viewing, never searching. Figures are calculated, without fake screenshots.*

### Findings on the 17 in-domain misses

At both radii, nine additions have zero images with a nearby recorded point, four have two, three have three and one has four. None reaches five images. Counts remain identical in the shared field and after filtering in these 17 cases. No further support loss is observed at those stages. No control point is recorded within three pixels of their positions. This demonstrates neither absence of confusion nor insufficient brightness. A more distant source can influence pixels, and the detector's internal criteria are not replayed.

The nine overly slow speeds remain classified outside the protocol, with any other losses visible. The bright slow synthetic example shows nearby presence in eight images, then stationary removal; the protocol category does not hide this finding. The score remains ten artificial additions recovered and 26 missed, without a new trajectory. The natural control remains exactly at zero candidates. Real reports, distances and mixed views stay local. Only the aggregate summary and three new entirely synthetic figures are public, with the five existing CC0 media unchanged.

### Tests, preservation and limits

The **381 tests** include 24 new entirely synthetic cases: known stages, count/duration, ambiguous neighbourhoods, out-of-domain speed and duration, merely possible control proximity, inconsistent filtered arrays, incomplete/modified scores and refusal of external paths. Guards replace search, pixel-reading and network functions. They would fail if the diagnostic called them. The real run records zero search or pixel-analysis calls, zero external/network access and zero FITS/NPY writes. Reports, derivatives, copies and candidates remain intact.

Two initial tests shared the same coordinate list between stages. Independent copies corrected those invented scenarios without changing the engine or results. The 24 tests, then the full suite, pass. An inconsistency or error gives code 1 and may preserve `incomplete` with its progress. An incomplete diagnostic cannot be drawn as complete. Existing outputs are not overwritten. Code 0 means only that diagnosis is complete, even if some causes remain unknown.

Reproduction succeeded from clean commit **`234c439`**: **381 tests in 120.42 seconds**, two new commands with codes 0, the same diagnostics for 36 injections per background, the same summaries (24 synthetic misses, 26 on the real background) and three identical figures per background. Scores, candidates, derivatives, copies and five CC0 media are intact. No search/pixel-analysis call for the diagnostic, external/network access or FITS/NPY writing is recorded. The 193 public files and 43 Markdown anchors are checked.

The 53 earlier commands retain their evidence without all being rerun; no new real injection is generated. New diagnostic provenance changes with the commit, without presenting all reports as byte-for-byte identical. Integration goes through [PR no. 2](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/2) to `main`, with internal review of 20 files and a merge preserving the planning commit. Tests are local; no automated GitHub check is configured. Remote checking then verifies publication. The version remains 0.10.0a1. No trial with a child, on a fresh computer or independent scientific validation is claimed.
