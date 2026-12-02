# Illustrated tutorial — build and understand GNU Astrophotography Recycle

[French source](../TUTORIEL.md).

**Partial English translation.** This page covers the introduction and chapters 1–14 only, from source commit `f6053ce` (lines 1–552). Later chapters remain in the French source. This development log preserves historical versions, results and limits. Its commands have not been rerun for this translation; compatibility with the latest version is not implied.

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

Direct access: [installation](#2-installation-and-running), [frame registration](#12-register-three-local-frames-with-held-out-checks), [Gaia comparison](#13-compare-the-three-frames-with-gaia-without-refitting-the-models), [GitHub publication](#14-update-github-and-verify-publication), [timing preparation (French)](../TUTORIEL.md#15-préparer-la-qualification-des-horodatages-sur-les-copies-locales), [campaign worksheet (French)](../TUTORIEL.md#16-préparer-la-fiche-opérationnelle-de-campagne-temporelle).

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
