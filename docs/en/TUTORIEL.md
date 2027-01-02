# Illustrated tutorial — build and understand GNU Astrophotography Recycle

[French source](../TUTORIEL.md).

**Translation scope: all 60 chapters.** Chapters 1–56 were translated from commit `f6053ce`; chapter 57 and current navigation were synchronized after PR #32. This development log preserves historical versions, results and limits. Its commands have not been rerun for this translation; compatibility with the latest version is not implied. Historical English companion sections and verification notes are retained in full alongside translations of the French sections; only their relative links are adjusted.

**Starting out, even at age 10? First open [Build the application, step by step](DEMARRER-DE-ZERO.md).** That guide is part of this tutorial. It includes images for each main task, explained terms, installation from scratch, commands to copy, expected results and troubleshooting for every available module. This file is the detailed development log. The contracts provide further detail.

This log preserves the history of the modules and checks.
The figures distinguish diagrams, synthetic results and authorized real media.
Since 18 November 2026, the [sixteen FITS files from series 3 and 4 (French)](../../examples/data/seestar-series34/README.md) have been public, including their headers.
Other archives remain private. The new recipe's software tests use synthetic data.

**New complete guide: [reproduce the three possible passages from scratch](REPRODUIRE-SATELLITES.md).**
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
The reproduction report and publication checks are recorded in [ROADMAP.md](../../ROADMAP.en.md).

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

The first batch turns the exploratory inventory into a reusable command. Steps P1-A to P1-I are recorded in [ROADMAP.md](../../ROADMAP.en.md). The plan was recorded in commit **`6c79043` before implementation**. The tracking rules are in [AGENTS.md (French)](../../AGENTS.md).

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

Plan **`a072ff1`**, dated 17 November 2026, precedes coding and evaluations. Qualification of real times still awaits independent evidence. We can train and test an algorithm with known fictional positions and times. No real image or USB drive is used. The [guide for ages 10 and up](DEMARRER-DE-ZERO.md#13-mission-find-moving-points) explains this task in simple words.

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

The new [complete beginner guide](DEMARRER-DE-ZERO.md) starts with installing Python/Git, obtaining code, building the application and trying **every available module**. It links folders to recipes, explains return codes, gives expected results and a troubleshooting table. Its images are identified diagrams or actual synthetic results, without fake screenshots. Steps are checked in new working folders.

## 18. Test the limits without changing the rules

Plan **`6f3e6c5`**, dated 17 November 2026, was committed, published and verified on GitHub before coding. It freezes the engine and experimental conditions. The [task for ages 10 and up](DEMARRER-DE-ZERO.md#13-bis-mission-find-the-search-tools-limits) explains each step simply. The [protocol and complete tables (French)](../LIMITES-DETECTEUR.md) preserve details and limits.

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

Plan **`286af43`**, dated 17 November 2026, was committed, published and verified on GitHub **before coding**. The batch connects existing functions with frozen sources and the same dependencies; the application remains 0.10.0a1. The [protocol details (French)](../RECALAGE-MOBILES-SYNTHETIQUES.md) give all conditions, hashes and criteria. The [task for ages 10 and up](DEMARRER-DE-ZERO.md#13-ter-mission-stabilize-positions-before-searching) explains the same exercise in simple words and images.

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

Plan **`bbe9776`**, dated 17 November 2026, was committed, published and verified on GitHub before coding. The [detailed recipe (French)](../CONTROLES-SPATIAUX.md) compares historical and spatial partitions on the same new images with the same thresholds. It belongs to experimental examples. Usual commands and frozen engines remain unchanged, and the application remains 0.10.0a1. The [task for ages 10 and up](DEMARRER-DE-ZERO.md#13-quater-mission-distribute-check-stars) explains the principle with images.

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

Plan **`594c19e`**, dated 17 November 2026, was committed, published and verified before coding and copying. Supplement **`ae07304`** was then published before distribution code, after the maintainer's explicit authorization to share real images under Creative Commons Public Domain, implemented through **CC0 1.0 Universal**. The [detailed preparation (French)](../PREPARER-SERIE-SEESTAR.md) gives the contract. The [task for ages 10 and up](DEMARRER-DE-ZERO.md#new-mission-prepare-eight-seestar-frames) lets you repeat the steps on synthetic images without a USB drive.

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

Plan [**`8f5a64b`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/8f5a64b819d301f7c495b5e9903f3c622cf30639) was committed, published and verified before coding. The [new recipe (French)](../PILOTE-MOBILES-SEESTAR.md) keeps engines and older protocols unchanged. The [guide for ages 10 and up](DEMARRER-DE-ZERO.md#new-mission-align-stars-and-search-for-a-moving-object) proposes nine commands to reproduce a moving object, a control without one and a useful rejection. Every file in these exercises is invented.

### Understand what we are doing

Across eight photographs, the telescope can move: all stars slide together. We calculate the rotation and displacement that bring their positions back into the first photograph. About a quarter of stars are held out as checks before calculation. They serve neither hypotheses nor fitting. If checks cannot verify the result, searching is blocked.

The 2×2 average gives an intensity plane for searching, not a calibrated colour. Blocks containing a non-finite pixel or one ≥65 000 are masked. Detected positions return to native coordinates through `2*x+0,5`. Here the comma marks the decimal part. In a Python expression, write 0.5 for one half. Only those positions are transformed to measure trajectories; exact FITS files are never rewritten. GIF interpolation is only a display tool.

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

**This new trial recovers 10 artificial moving objects out of 36 on the real background, with 26 misses and zero unavailable cases.** It discovers no object: the control without additions exactly reproduces the natural pilot's zero candidates. Plan [**`9344495`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/9344495d49d8051e74663ab41e49de6ce05286eb) was committed and published on `codex/injections-seestar` before coding. The [detailed method (French)](../INJECTIONS-SEESTAR.md) and [task for ages 10 and up](DEMARRER-DE-ZERO.md#new-mission-recover-deliberately-added-points) explain the five new commands.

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

**The real background's 26 misses are reconciled: nine additions are outside the planned speed range; the other 17 lack enough nearby positions recorded at detection.** No threshold changed and no search reran. Plan [**`b69ca08`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/b69ca0894acb40c404856ecf482eaf014e799332) was committed, published and checked on `codex/diagnostic-manques` before coding. The [detailed diagnostic (French)](../DIAGNOSTIC-MANQUES.md) gives the rules. The [new task for ages 10 and up](DEMARRER-DE-ZERO.md#new-mission-understand-missed-points) explains the two commands.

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

## 26. Trace the unchanged detector's internal gates

Plan [**`08219f0`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/08219f018968d05479248fab4277144f8c93d45a) and autonomous operation were committed, published and checked before coding. Three agents work in separate files: diagnostic recipes; tests and a new synthetic benchmark; documentation and drawings. The coordinator integrates results and checks publication. Their review remains internal and is not independent scientific validation.

### Why open a new log?

Batch 19 read frozen arrays without analysing pixels. It found that 17 in-domain additions already lacked nearby points at the detector output. Yet that output had passed internal criteria it could not see. Batch 20 **reruns the same detector to trace those criteria**, without changing thresholds or repeating trajectory associations.

![Conceptual diagram of internal gates, without real observations](../images/exemple-trace-portes.svg)

The log keeps raw maxima proposed by Photutils 3.1.1, their centres and shape measurements, non-finite values, cumulative rejection reasons and the final margin. A maximum is a locally high value. It preserves the mask, background/noise and engine parameters. The internal effective threshold is recorded separately from the input threshold. Neither is a source peak or limiting magnitude. Access to the internal interface is isolated and checked for this version.

Reconstructing the gates must recover the detector output. For pilot caches, this output must also match previously recorded positions to within 10⁻⁹ pixel for serialization. A discrepancy blocks the summary; no position is adjusted to pass. Maxima are proposed without giving answers to the finder, then traces are compared with known additions. Native radii of 1.5 and 3 pixels remain those of the diagnostic; the maximum's seed and measured centre remain distinct.

### Three commands on a new synthetic benchmark

Twelve 96 × 96 images, six situations and seeds 2026111701/2026111702 are independent of real positions. Noise is paired between situations with the same seed. We retain faint/bright, point-defect, elongated, edge and masked cases, without turning their names into mandatory expected results.

```powershell
.\.venv\Scripts\python.exe examples/make_detector_trace_demo.py local/exercice-trace-images
.\.venv\Scripts\python.exe examples/trace_detector_decisions.py local/exercice-trace-images/manifest.json local/exercice-trace-images/truth.json local/exercice-trace-bilan
.\.venv\Scripts\python.exe examples/plot_detector_trace.py local/exercice-trace-bilan/trace.json local/exercice-trace-figures
```

The three expected codes are 0 on the complete benchmark. The generator writes a manifest, twelve synthetic NumPy files and separate answers. The trace examines every image before reading answers and writes `trace.json` and `report.md`. Drawings use only complete traces and display pixels, without calling the detector again. `figures.json` keeps figure hashes. New outputs must not already exist.

![Nearby presences at each gate, calculated on twelve synthetic images](../images/exemple-trace-portes-calcul.png)

![The six synthetic situations for the first planned seed](../images/exemple-trace-situations.png)

*Images are calculated, without fake screenshots. Green circle: known invented position, not a detection; orange: proposed peak; cyan: retained centre; pink: rejected centre. Both figures come from the entirely synthetic benchmark. The gate diagram is conceptual. A peak and its centre can occupy different positions; nearby presence does not establish identity.*

The three commands completed with codes 0 on this new benchmark. All twelve final lists are identical to the usual detector's lists. At both radii: two bright sources retained, two sharpness rejections on defects, two roundness rejections on elongated sources and two margin rejections at edges. The two faint and two masked cases have no nearby raw maximum. Figures were visually inspected. Scenario names do not replace these measured findings or prove a general cause.

### Reuse existing local reports

```powershell
.\.venv\Scripts\python.exe examples/trace_scored_misses.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques/diagnostic.json local/exercice-trace-manques
```

These paths belong to the synthetic exercise, not observations. The recipe validates linked reports and 37 frozen results before reading answers, then works on already local derivatives. It recalculates neither models, association, stationary filtering nor real injection. Copies, scores and candidates are preserved. New detailed real reports remain ignored under `local/`. No USB or analysis network access is needed.

The real rerun of 17 misses represents 136 image-addition situations, with final lists identical to frozen positions. At both radii, 115 situations have no nearby raw maximum and 21 have a nearby retained centre. No nearby shape or margin rejection is observed in this batch. We therefore locate an upstream absence without demonstrating its cause. The same eight backgrounds are reused; these 136 situations are not independent experiments. The nine speed exclusions and ten recoveries remain unchanged, as does the natural control without candidates.

### Keep unknowns visible

No nearby raw maximum remains an observed absence at that gate. Alone, it demonstrates neither an overly faint signal, overly high threshold, separation effect nor confusion. Shape criteria can overlap. They describe numerical decisions, not necessarily a physical cause. Columns within one series are not independent trials, and this benchmark does not qualify Seestar sensitivity.

A modified or incompatible input, rerun discrepancy or error gives a rejection and may leave partial output. Keep that trial, correct its cause, then choose a new output. An incomplete state cannot be drawn as finished. The [new task for ages 10 and up](DEMARRER-DE-ZERO.md#new-mission-open-the-detectors-notebook) and [trace details (French)](../TRACE-DETECTEUR.md) explain terms, commands and limits. No comprehension trial with a child or trial on a fresh computer is claimed.

The 42 new synthetic cases pass in 25.32 seconds. The three agents' internal review strengthened, among other things, rejection of incomplete protocols, comparison in native coordinates and drawing consistency. Windows rejections of the first temporary folders were kept. An authorized rerun succeeded without changing the engine. The first three-command guide run gives codes 0. On the benchmark, both radii give two retained points, four shape rejections, two margin rejections and four nearby-maximum absences. Diagrams and figures were inspected; this summary is not instrumental qualification.

### Final verification and publication

From clean commit **`f6ec207`**, the **423 tests pass in 139.60 seconds**. The three new guide commands were extracted from the guide and executed in new folders: codes 0, twelve identical images and traces, two PNG figures identical by hash. The protected real rerun reproduces 17 cases and their 136 traces: still 115 nearby-raw-maximum absences and 21 retained points at both radii. Positions, older scores/candidates, derivatives, copies and five CC0 media remain intact; 360 entries and notices/media are checked.

Guards record zero association, stationary-filter or injection calls, zero external/network access and zero FITS/NPY writes. The detector rereads authorized pixels for this trace; drawings do not call it again. The 202 public files, 44 anchors, notices and links are reviewed. The 55 older commands retain their evidence without all being rerun; no new real injection is created. A dedicated branch, PR and internal review precede integration, then remote checking. Tests are local; no automated GitHub check is configured. The three agents do not provide independent scientific validation, and no trial with a child or on fresh Windows is claimed.

[PR no. 3](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/3) allows review of the 24 changed files. The merge preserves the plan commit published before coding. The coordinator then checks the commit on GitHub and the local `main` copy.

## 27. Follow gates before proposed maxima

Plan [**`4a5bd4b`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/4a5bd4b9161056e2ac81d429c130e421801bc0be) and the extension of the three-agent mandate were committed, published and checked before coding. Diagnosis, verification and teaching work in separate files. The coordinator integrates and publishes after review. The [batch details (French)](../ABSENCES-MAXIMA.md) and [new task for ages 10 and up](DEMARRER-DE-ZERO.md#new-mission-understand-why-no-peak-is-proposed) explain terms and commands.

Batch 20 retained 115 situations without a nearby raw maximum and 21 with a retained point, on the eight backgrounds of 17 cases. Batch 21 follows upstream gates without changing these cohorts, parameters or scores. The 115 situations are not 115 objects or independent experiments. An internal explanation can remain incomplete without becoming a scientific success.

![Gates before proposing a maximum, conceptual diagram](../images/exemple-maxima-portes.svg)

### Rerun every map before looking at answers

The new recipe preserves the detector's mask, background/noise, kernel and effective threshold. It follows comparison with the circular maximum, mask removal, library border, strict `valeur > seuil` comparison (value greater than threshold), plateau grouping and tie breaking. Internal Photutils 3.1.1 functions and the convolution source are identified by version and hashes. Replacement of masked pixels in the finder is preserved; no source is forced to match answers.

Proposed seeds must recover the complete ordered list from the library and previous trace. Final positions must recover already frozen positions to within 10⁻⁹ native pixel. A discrepancy blocks the summary; no displacement or relaxation is applied to pass. Maps are calculated without injected positions. Those positions are then used only to read samples within native radii of 1.5 and 3 pixels.

The report keeps per-gate counts, first empty gate, simultaneous obstacles, best-sample response and a higher neighbour when observable. A first zero count is a stage finding, not an exclusive physical cause. The convolved response is neither calibrated flux, photometric signal-to-noise nor a magnitude. Measuring a neighbour proves neither its identity nor its sole causal role.

### Three commands on a new synthetic benchmark

Twelve 96 × 96 images use seeds 2026111801/2026111802 and six constructions fixed before analysis: isolated bright source, faint source, brighter neighbour, masked source, library border and plateau/tie. Noise is paired per seed. Names do not guarantee verdicts; actual outputs are retained.

```powershell
.\.venv\Scripts\python.exe examples/make_peak_absence_demo.py local/exercice-maxima-images
.\.venv\Scripts\python.exe examples/trace_peak_creation.py local/exercice-maxima-images/manifest.json local/exercice-maxima-images/truth.json local/exercice-maxima-bilan
.\.venv\Scripts\python.exe examples/plot_peak_absences.py local/exercice-maxima-bilan/trace.json local/exercice-maxima-figures
```

The three expected codes are 0 for a complete, consistent batch. Answers are separate from the image manifest. Analysis reads them only after calculating maps. `trace.json` contains evidence and `report.md` its interpretation. Drawing produces `gates.png`, `examples.png` and a hash log, without calling the detector again or recalculating convolution. The gate diagram is conceptual. Both PNGs come from synthetic pixels and traces, without fake screenshots.

The first three-command guide run gives codes 0. On this benchmark, first empty gates at 1.5 native pixel are eight local-maximum gates and two borders, with two proposed maxima. At 3 pixels: five local-maximum gates, two borders and one threshold, with four proposed maxima. This preserves differences between radii and does not turn construction names into mandatory verdicts. Direct tests on invented maps check plateaus and ties separately, without claiming that the case named plateau necessarily illustrates them in its noisy pixels.

![Counts calculated at every gate on the entirely synthetic benchmark](../images/exemple-maxima-portes-calcul.png)

![Synthetic situations, invented positions and calculated samples](../images/exemple-maxima-situations.png)

*Green: invented answer, not a detection. Blue squares: response above threshold; orange: below or equal. Pink: proposed seed; yellow: recorded higher neighbour. The number is the best value used for peaks divided by the effective threshold, without a photometric unit. A value above 1 does not guarantee the local comparison. A negative value does not represent negative physical brightness. The matrix uses 1.5 pixel and the context view 3, clearly distinguished.*

### Reuse existing caches

```powershell
.\.venv\Scripts\python.exe examples/diagnose_peak_absences.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques/diagnostic.json local/exercice-trace-manques/trace.json local/exercice-maxima-manques
```

These paths are the reference synthetic examples. The recipe checks linked reports and frozen individual traces. New real details, positions, values and logs remain ignored under `local/`. No USB access, association, stationary filtering, registration or new real injection is needed. Copies, scores, models and candidates are preserved, with hash checks before and after.

Existing output is not overwritten. An inconsistency, modified input or error gives a rejection and may preserve incomplete products. Keep messages and choose new output after correction. An incomplete trace cannot be drawn as finished. Stages remain descriptive, and the three agents' review remains internal. No independent scientific qualification, trial with a child or trial on a fresh computer is claimed.

### Findings on the fixed real cohort

The 115 absences reconcile: first empty gates at 1.5 native pixel, **69 without a local maximum and 46 at threshold**; at 3 pixels, **47 without a local maximum and 68 at threshold**. Twenty-two situations change first gate with radius, without different program settings. No mask or border blocking is observed in these neighbourhoods.

Independent conditions give, at each radius, **105 situations without any sample above threshold**, and ten with a response above it but no nearby local maximum. These counts overlap with first gates: do not add them or turn them into exclusive physical causes. The 136 situations use the same eight backgrounds and are not independent trials.

A strictly higher neighbour is recorded in all ten above-threshold situations, at both reading radii. The trace measures it within the maximum finder's planned neighbourhood. It does not identify the object or make it a unique physical cause.

The 21 nearby retained centres remain as context. At the smaller radius, twenty seeds are nearby and one lies outside the circle despite a nearby fitted centre. At the larger radius, all 21 seeds are nearby. This positional difference is neither a new absence nor a candidate modification. Scores, models and original files remain intact. New individual real evidence stays local, without publication of private coordinates.

### Checks, reproduction and publication

The 48 new entirely synthetic tests pass in 32.61 s, including maps directly constructed for the strict threshold, constants, masks, borders, plateaus and ties. The three agents' internal review corrected a position-verification flag and strengthened checks on nine speed exclusions, without changing the detector. A counterexample retains the threshold obstacle despite a different first empty gate by radius. New figures were inspected, without fabricated screenshots.

From clean commit **`f1f159f`**, the **471 tests pass in 172.63 seconds**. Three guide commands, extracted from the guide and executed in new folders, return 0. Twelve synthetic images and traces and two PNGs are identical. The protected real rerun reproduces 17 cases, 136 traces, cohort 115 and context 21. The 380 monitored entries, traces and notices/media, including five CC0 media, remain intact. Zero association, stationary filtering, injection, external/network access and FITS/NPY writing. Local pixels are indeed reread for the authorized trace, never modified.

Public review covers 211 files, 45 anchors, notices and links. The 58 older commands retain their evidence without all being rerun; no new real injection. Errors give code 1 and can leave an incomplete state. Code 0 means only that diagnosis or drawing is complete. Application version, engines, thresholds and scores are unchanged. Dedicated branch, PR and internal review before integration, then remote/local checking. No automated GitHub check, child/fresh-Windows trial or independent scientific qualification is claimed.

[PR no. 4](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/4) gathers the 23 reviewed files. Merging into `main` preserves the plan published before coding. The coordinator then checks the remote commit and local synchronization.

## 28. Check detection at representative astronomical speeds

Plan [**`082e162`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/082e1623b6881eebb4c6903dd24f9964643c80ff) was committed, published and checked before coding. Three agents work on the experiment, benchmark and tests, then drawings and teaching. The coordinator integrates and checks publication. Review remains internal.

### The domain is a suitability condition

We preserve engines and bounds of 0.1–1.5 native pixel per declared second. Nominal scale is calculated as `206264,806247 × taille_pixel_mm / focale_mm`, from consistent declarations in copies. This means the angular conversion factor multiplied by pixel size in millimetres, divided by focal length in millimetres. At 2.9 µm and 250 mm, it is about 2.393″/native pixel; the lower bound corresponds to about 861″/h. Scenarios 10/30/60″/h are outside this domain, and 900″/h is a fast contrast case. These are neither ephemerides of known objects nor sky or timing calibration.

![Conceptual diagram of domain and units, without real observations](../images/exemple-realistes-domaine.svg)

A software test confirming these exclusions does not make the engine suitable for these slow motions. Stationary removal can also delete points moving little. We do not change these rules after results to make the experiment pass.

### Separate generation, searching and scoring

Each context has eight frames and 19 series: a control without additions, sixteen angular cases (four speeds, two peaks, two fixed paths) and two bright technical controls at 0.5 pixel/s without streaking. Peaks 6/12 times the initial reduced sigma are not magnitudes or photometric signal-to-noise ratios. Original masks and accepted registration models remain frozen. No star is removed using known answers.

The sixteen angular cases use a Gaussian with native sigma 2.2, averaged over seven positions during the declared exposure. Model flux is preserved; the peak can spread. This simplified streak simulates neither an exact instrumental PSF, Bayer colour nor added photon noise. It does not prove that DATE-OBS is a UTC mid-exposure time.

New float32 derivatives are written locally, without rewriting FITS files. Generation stores truth separately. Analysis does not receive it and freezes all 19 results with hashes. Scoring then opens answers and reuses the protocol's mathematical matching: five points, position RMS ≤1 native pixel and vector velocity error ≤0.05 declared pixel/s. Recovered, missed, unavailable and unmatched candidates remain distinct. An unmatched candidate on a real background is not automatically a false candidate.

### New synthetic guide and new real copies

The generator creates two independently invented Bayer backgrounds, seeds 2026111901/2026111902, with fictional 10 s cadence, drift and rotation. Generation parameters and both paths are fixed before analysis. The [guide for ages 10 and up](DEMARRER-DE-ZERO.md#new-mission-search-at-the-right-speed) gives nine commands: shared generation, then generation/analysis/scoring/drawing for each context. The [detailed instructions (French)](../MOBILES-REALISTES.md) also give output paths and limits.

For real data, the coordinator uses the local pilot and deterministic blocks from existing manifests. New authorization permits only reading selected files and making local copies, with historical/source-before/copy/source-after SHA hashes, sizes and dates checked. No new recursive scan or report/cache/folder on the medium. Later analyses and reproductions use copies, rejecting the context if audit or registration is insufficient. Blocks from one field are not automatically independent nights.

The [plan supplement `e823f6c`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/e823f6c) was published before continuing the experiment. Context C, although registered and naturally without candidates, covers 139.4 declared seconds, exceeding the frozen injection recipe's maximum 120. Contexts A/B cover 88.3/87.6 seconds. C's rejection is preserved with 18 unavailable injections, without shortening the series, relaxing the contract or selecting another block to pass. A first preparatory check stopped before generation and is preserved; resuming keeps the finding explicit. Sixteen new copies were prepared and rechecked, without writes to the medium. Subsequent work uses only copies.

New public figures are entirely synthetic. New real details, derivatives and media stay local. The five existing CC0 media are preserved. No applicable catalogue of known objects is available locally for this batch. The natural positive control is not performed, and no identity is assigned to additions. No private query is sent to SkyBoT or Horizons. A candidate list or GIF is not a discovery or scientific qualification.

### Draw frozen results

![Domain coverage and recovery calculated on the first synthetic context](../images/exemple-realistes-bilan.png)

![Synthetic motion examples, first view](../images/exemple-realistes-premiere-vue.png)

![Eight-view animation, entirely synthetic](../images/exemple-realistes-animation.gif)

Before results, drawing selects the control, 30/900″/h cases at peak 12 and first path, then the first technical control. Green circles reveal answers after scoring. Cyan crosses show only points from matched candidates. Pixels are interpolated for display, with shared contrast fixed to the first control, without changing measured positions. GIF playback at 600 ms per frame is artificial.

The three calculated outputs and hashes are kept in `figures.json`. The drawing program checks reports and links, frozen candidates before reading answers, paths, mathematical scoring and summaries. It reruns no detection, stationary removal, association or injection. Incomplete output is not accepted as complete, and existing output is not overwritten. Unavailable states remain indicated instead of becoming zeros.

### Findings on real backgrounds

Contexts A/B respectively recover **5/18 and 4/18 additions**, with 13/14 missed and none unavailable in these eligible contexts. Each recovers its two technical controls but **none of the twelve slow additions at 10/30/60″/h**. At 900″/h, A gives 3/4 (peak 6: 1/2; peak 12: 2/2) and B 2/4 (peak 6: 0/2; peak 12: 2/2). Controls reproduce natural pilots without candidates, and no unmatched candidate is recorded. C retains 18 unavailable injections, without a recovery measurement.

This result confirms the current domain's mismatch with the chosen slow speeds. It does not prove that images contain no moving object, or that a recovered technical control is an identified asteroid. Blocks reuse the same field and are not an independent population of nights. Overall real suitability is not validated. Data, new reports and mixed figures stay local, with copies and older results preserved.

### Checks, reproduction and publication

The 46 new synthetic tests pass in 37.02 s. Units/domain, streaking and model flux before masking, separate answers, integrity and unknowns are checked. The three agents' review strengthened final hashes of 19 candidate reports, unavailable groups and drawn summaries. C's duration rejection is preserved, without extending the 120 s limit or choosing a new block. The two synthetic benchmarks give 3/18 and 2/18, with 2/2 controls and 0/12 slow additions each, controls without candidates. Software operation is verified; slow-motion suitability is negative.

From clean commit **`61cac96`**, the **517 tests pass in 210.82 seconds**. Nine new commands are extracted from the guide and complete with codes 0 in new folders: sixteen identical synthetic FITS files, 152 derivatives and 19 candidate reports per background, the same scores and three figures per background. Both real backgrounds reproduce A5/18 and B4/18, 0/12 slow additions and 2/2 controls each, plus C's rejection with 18 unavailable. The two public PNGs and GIF exactly match the first reproduced synthetic background. Eight views and artificial 600 ms playback are checked.

Sixteen extra copies were taken from only sources selected in the manifest: `rb` mode, historical/source-before/copy/source-after hashes and unchanged size/date. No folder, report or cache created on the medium. All three natural pilots give zero candidates, and the 24 real copies remain intact. Every later analysis and reproduction blocks external/network access, FITS writes and writes to older NPY files. Only new local derivatives are written. Guards remain at zero; 379 older inputs and five CC0 media are preserved. The medium is not reread for reproduction.

Review of 220 public files and 46 anchors, without tracked private FITS/NPY files; 61 previous commands retain evidence without all being rerun. Error/incompleteness gives 1; unavailable cases or unmet synthetic criteria give 2 at affected stages. Code 0 can accompany negative scientific suitability. It means the procedure completed, not that slow motions are covered. Dedicated branch, PR and internal review, then remote/local checking. Local tests; no automated GitHub check, independent scientific qualification or child/fresh-Windows trial is claimed.

## 29. Adopt SemVer without changing frozen experiments

The maintainer requests SemVer on 17 November 2026. Plan **`f743e8b`** is committed, published and checked before adoption. [VERSION](../../VERSION) contains public version **0.10.0-alpha.1**. [VERSIONING.en.md](../../VERSIONING.en.md) defines the public surface, progression, Python mapping and delivery procedure. [CHANGELOG.md (French)](../../CHANGELOG.md) starts with unreleased changes, without inventing older releases. Instructions are added to AGENTS and CONTRIBUTING.

![Synthetic example for learning SemVer's three numbers](../images/semver-concept.svg)

Python notation `0.10.0a1` stays in the package and older reports, equivalent to public notation under PEP 440. The check compares VERSION with `pyproject.toml`, `gar.__version__` and installed metadata using `packaging.version.Version`, alongside SemVer syntax and link/XML checks. No tag, release or package is created here; no old result is rewritten. The 517 tests and descriptive scientific evidence remain those of clean code `61cac96`. The diagram is conceptual, not a screenshot.

Check performed: all four sources agree with the expected SemVer version and its Python normalization. Public review after document additions covers 224 files, notices, links and valid XML. Application sources, scientific recipes and tests are identical to commit `61cac96`. No new scientific validation is inferred from the notation change.

[PR no. 5](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/5) gathers the 27 changed files after internal review. Merging preserves the three plans published before their operations. The coordinator then checks the `main` commit on GitHub and the local copy, without creating a tag or release.

## 30. Give slow motion more time

Plan [0f06368](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/0f063684ec85495f4497348d18cbac566d41a2ea) precedes batch 23 code.
The new profile leaves the old engine intact. It requires eight photographs spread over 1800 to 2700 declared seconds.
The synthetic exercise uses five-minute intervals: 35 minutes between start and end.

![Diagram of the slow profile's five steps, with eight photographs spaced five minutes apart](../images/exemple-lents-etapes.svg)

**Read the diagram without the image.** Prepare and align eight photographs. Add twelve points in separate derivatives.
Search for candidates without reading answers. Then compare candidates with answers and explain every result.
The control receives no addition. It shows candidates already proposed in the background.

An arcsecond measures a very small angle. Nominal scale is about 2.393 arcseconds per native pixel.
At 30 arcseconds per hour, a point moves about 7.31 pixels in 35 minutes.
This longer comparison allows a slow search to be tried. It does not guarantee detection of a real object.

The separate profile does not first remove points near fixed stars.
It compares a fixed model with a linear path. The path must explain measurements sufficiently better, with at least six photographs.
Rules and the formula are in [Try the slow-moving-object profile (French)](../MOBILES-LENTS.md).
That guide contains the new exercise's nine commands in execution order.
Each step explains its files, checks and possible errors.

The two synthetic backgrounds use held-out seeds 2026112301 and 2026112302.
The summary distinguishes twelve additions, six bright cases, the control and unmatched candidates.
Parameters remain fixed before these trials. A failure or unavailable context retains its state.
Answers serve neither registration nor searching.

The public version of this compatible feature becomes `0.11.0-alpha.1` under SemVer.
The Python package uses equivalent notation `0.11.0a1`.
VERSION, `pyproject.toml`, `gar.__version__` and installed metadata agree.
Editable installation with isolation completes after a first non-isolated attempt blocked by missing setuptools.
Analysis dependencies remain unchanged. This change creates no tag or release.

For real data, selection uses the existing manifest. Only chosen sources may be copied in read-only mode.
Historical, before-copy, copy and after-copy hashes must match.
Later analyses read only local copies. New real details remain private.
A rejected series does not become an example replaced after results.

### Results of the new profile

The guide's nine commands give `0, 0, 0, 2, 0, 0, 0, 2, 0`.
Both `2` codes indicate failure of the planned criterion for bright additions.
The two held-out backgrounds each recover **5/12 additions**, with zero unavailable, control at zero and zero unmatched candidates.
The first recovers 5/6 bright and 0/6 faint. The second recovers 4/6 bright and 1/6 faint.
No setting changes after these results. Suitability remains partial.

![Entirely synthetic summary: five additions out of twelve recovered and bright-case criterion unmet](../images/exemple-lents-bilan.png)

The table shows three speeds and two amplitudes.
On the first background, bright cases give 1/2 at 10″/h, 2/2 at 30″/h and 2/2 at 60″/h.
Faint cases give 0/2 at each speed. The criterion requires six bright recoveries; it remains unmet.

![Eight synthetic views of the preselected path at 30 arcseconds per hour](../images/exemple-lents-huit-vues.png)

A circle indicates the known added position after searching. A cross marks a matched candidate measurement.
The third view shows a different neighbourhood: that photograph's model has a symmetry ambiguity.
The regular synthetic grid allows accepted registration with a near-half-turn of about 179.859°, despite a small generated rotation.
Models remain preserved. This finding limits the benchmark; it does not demonstrate the sole cause of each miss.

The [optional animation](../images/exemple-lents-animation.gif) has eight views at 600 milliseconds.
The [guide (French)](../MOBILES-LENTS.md) also provides a fixed first view, eight views and every count in writing.
No essential information requires watching the animation.

The two real backgrounds give **A6/12 and B9/12**, with 6/6 bright each and 0/6 then 3/6 faint.
In B, each faint speed gives 1/2. Natural controls keep zero candidates and remain identical to their starting results.
Zero unavailable and zero unmatched candidates are recorded in these two experiments.
The sixteen selected sources are copied in read-only mode, with hashes and dates preserved.
Analysis guards preserve 838 older files, without external access, FITS or older NPY writing, or analysis network access.
New real media remain private.

The 77 targeted tests pass in 23.37 seconds. Drawing also works with detection and association blocked.
Three public PNGs are inspected and the GIF checked. Table text keeps a calculated contrast above 12:1.
The profile recovers some added moving objects but does not pass the held-out criterion.
Real results turn this into neither scientific qualification nor identification of a natural object.

## 31. Write for beginners

The maintainer requests new writing references during batch 23.
The lasting rule is in [Write documentation that is easy to follow (French)](../REDACTION-ACCESSIBLE.md) and AGENTS.
It applies to new documents and revised sections.

The kit's 14 resources are downloaded into an ignored local folder.
Their inventory keeps links and hashes. The supplied script is not executed; documents are not redistributed.
Verification consults useful sources without claiming full reading or complete compliance with standards.

References are French WCAG 2.2, criterion 3.1.5, CAN-ASC-3.1:2025, Québec school resources and Simple French.
The guide distinguishes current programs from versions mandatory from the 2027–2028 school year.
WCAG criterion 3.1.5 is AAA; its reference level is not age 10.
Our teaching goal for ages 10 and up is more specific and still requires comprehension trials.

In practice, the guide defines terms, separates actions and gives results to check.
Every useful figure has alternative text and a written description.
Animations have still equivalents. Symbols and numbers complement colours.
Internal content review replaces neither an audit of the final display nor testing with the audience.

### Batch 23 checks before reproduction

The 77 new synthetic tests pass in 23.37 seconds. The full suite gives 594 passing tests in 230.44 seconds.
These tests check software. They do not turn missed held-out criteria into scientific validation.
The seven checked historical sources remain identical. Five already authorized real media retain their hashes.
Review covers 237 public files, links, licence notices and the SVG diagram.
Reproduction from clean commit `6f9950f` confirms the same results on all four backgrounds.
The nine commands retain their codes: `0, 0, 0, 2, 0, 0, 0, 2, 0`.
Both codes 2 signal unmet synthetic criteria. They are not replaced with success codes.
The sixteen invented FITS files are identical. Each context retains the same 104 derivatives and thirteen candidate reports.
Scores and four figures per background are identical, including public illustrations.
The first trial's 571 files remain intact. Reproduction does not reread the medium or repeat source copying.
Guards again confirm preservation of 838 older files and five CC0 media.
[PR no. 6](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/6) publishes the batch's 26 reviewed files.
Final additions after reproduction concern only Markdown documents.
Internal review checks results, licences and data to keep private.
Tests are local: no automated GitHub check is configured.
After integration, compare the `main` commit on GitHub, the remote reference and the local copy.

This final check distinguishes remote publication from a local commit alone.

## 32. Understand the slow profile's three bright misses

Plan `13ded75` is published before coding. Engines and thresholds from previous batches remain frozen.
The [new illustrated guide (French)](../DIAGNOSTIC-MOBILES-LENTS.md) describes the exercise's thirteen commands.
It starts with the two retained synthetic scores, then creates two new backgrounds without a regular grid.

The diagnostic reads already recorded raw and registered positions. It checks their transformation and linked files.
The thirteen candidate reports and derivatives are checked before opening answers.
No detection, registration or association call is needed for this diagnostic or its drawings.

Two misses have five nearby photographs over 1200 seconds. The third has six photographs over 1500 seconds.
The profile requires at least six photographs covering 1800 seconds. All three supports are therefore insufficient.
They are identical before and after the shared field, at radii of 1.5 and 3 pixels.
Absence of a nearby point alone does not reveal its physical cause.

The first background also shows a nearly reversed orientation for its third photograph.
The diagnostic compares models with known generation. It preserves accepted models, even incorrect ones.
The second background has two misses without that reversal; one explanation is therefore insufficient.

The new benchmark moves stars within their cells using held-out seeds 2026112401 and 2026112402.
It preserves the previous batch's cadence, rotation, twelve additions and engines.
An independent generation check occurs after models are frozen and before new additions.
It can reject a context without choosing another seed or replacing the model.

The compatible development version becomes `0.12.0-alpha.1`, with `0.12.0a1` for Python.
New sources carry required GPL notices. No tag or release is created.

![Measured support of six bright cases from the second older synthetic background: count and duration remain visible](../images/exemple-diagnostic-lents-supports.png)

**Description.** The two misses have nearby points in photographs 4 to 8, then 3 to 8.
That represents five photographs over 1200 seconds, then six over 1500 seconds.
The labels “oui” (yes) and “non” (no) make reading possible without distinguishing colours.
These neighbourhoods around answers do not replace a full trace of engine hypotheses.

![Comparison of retained models with known inverse rotation, with a half-turn in the third synthetic photograph](../images/exemple-diagnostic-lents-orientation.png)

**Description.** Seven angle differences remain near zero; the third photograph's approaches −180°.
The figure is calculated on the first older synthetic background. It is neither a screenshot nor a real observation.

### New benchmark without a regular grid

Both generation checks pass: rotation differences below 0.003° and maximum spatial errors below 0.024 pixel.
The profile recovers 5/12 then 6/12 additions, including 5/6 bright cases in each background.
Controls and unmatched candidates remain at zero. All additions are available.
Both scores return 2: bright-case criteria are still unmet. No setting changes after the held-out trial.

![Summary of the first new synthetic background, with five bright recoveries and one retained miss](../images/exemple-diagnostic-lents-asym.png)

**Description.** No faint addition is recovered in this background. At high amplitude, results are 1/2, 2/2 then 2/2.
These counts correspond to speeds of 10, 30 and 60 arcseconds per hour.
The miss at 10 has only five nearby photographs over 1200 seconds, despite orientation consistent with generation.
New backgrounds have different positions and noise; these trials do not measure the isolated effect of symmetry.

### Checks and operations

The 26 new tests pass in 20.69 seconds; the full suite gives 620 passing tests in 298.92 seconds.
The guide's thirteen commands execute with codes `0,0,0,0,0,0,0,2,0,0,0,2,0`.
Four extra diagnostics reread new backgrounds and the two older real summaries. Their scores remain unchanged.
The 1892 monitored older files and CC0 media remain intact, without medium or analysis network access.

A first guard also blocks copying a new synthetic FITS file, before analysis of held-out trials.
The first folder remains incomplete and preserved. The guard is refined for synthetic copies only; the second trial completes.
Engines, new method sources and criteria do not change during this retry.
The exercise's only FITS writes create new entirely synthetic images and copies in the new local folder.

### Reproduce from preserved code

Reproduction from clean commit `b2c7a97` gives the same thirteen return codes.
The six diagnostics and their six CSV files are identical. Sixteen new synthetic source images are identical.
Each new background retains the same 104 derivatives, thirteen candidate reports, score and four media.
Four PNGs from the older diagnostic and three public PNGs are identical to reproduced files.
Both older real scores retain their results. No new real search is performed.

Ten historical sources are identical to those in `8c1b9e6`. Public, Python and installed versions agree.
The audit checks 245 public files, licences and links. Thirteen commands match the arguments actually executed.
The coordinator performs review. It does not replace independent scientific validation.

[PR no. 7](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/7) publishes the batch's 20 reviewed files.
After reproduction, only Markdown notes change. Engines and new exercise sources remain identical.
After integration, compare the `main` commit on GitHub, the remote reference and the local copy.
The absence of automated GitHub checks does not replace local tests and retained evidence.

## 33. Follow the detector before missing positions

Plan `61fc2b8` is published before coding. This check uses only the two irregular synthetic backgrounds already retained.
The [slow-moving-object trace guide (French)](../TRACE-MOBILES-LENTS.md) contains four commands and their possible errors.
In each background, the first three photographs of case `r10-a12-p1` are the target.
The ten following photographs and sixteen controls provide comparison.

The program checks older files and reruns the detector without a forced position.
For each background, sixteen raw traces finish before answers are opened.
Their final positions must reproduce every recorded position to within 10⁻⁹ native pixel.
A difference causes rejection. Answers are used only for comparisons after this freeze.

![Decisions on the first synthetic background, with three nearby-maximum absences then five retained centres](../images/exemple-trace-lents-etapes.png)

**Description.** At both radii, photographs with additions 1 to 3 have no nearby raw maximum.
Photographs 4 to 8 have a retained centre. Controls have no nearby maximum within the compared circle.
The second background gives the same counts. Six absences and ten presences remain preserved.

The threshold is a minimum response level. A local maximum must also pass a comparison with neighbouring values.
The six initial images have a best main-circle response about 1.72 to 2.03 times the effective threshold.
Yet they have no nearby raw maximum. The trace records a higher neighbouring sample in each.
No nearby shape or margin rejection explains these six observed absences.

![Filtered values and threshold on the first synthetic background: exceeding the threshold is insufficient to propose a maximum](../images/exemple-trace-lents-reponses.png)

**Description.** The threshold line is 1. Added responses exceed it; control responses remain below.
Higher neighbouring samples appear in the first three photographs.
This neighbour is a calculated value, without an assigned astrophysical identity. These ratios are not calibrated magnitudes.

![Calculated comparison of synthetic photographs 1 and 4, with known circle and retained centre marked by a cross](../images/exemple-trace-lents-photos.png)

**Description.** The first row shows photograph 1, the second photograph 4.
In both, the circle indicates the known position after rerunning. The cross appears only when the centre is retained.
Filtered maps complement intensities; drawing these views needs no new detector call.
Pixels and neighbourhoods change between photographs while rules stay identical.

Traces also retain noise, thresholds, existing shape metrics and positions between cells.
These observations prove neither a unique physical cause nor source identity.
The development version becomes `0.13.0-alpha.1`, with `0.13.0a1` for Python.
Engines and thresholds remain unchanged. No tag or release is created.

### Checks and limits of rerunning

The 18 new synthetic tests pass in 31.10 seconds. The full suite gives **638 passing tests in 375.49 seconds**.
Tests use development data distinct from both studied backgrounds.
They check discrepancies, corruption, answer-reading order and drawings without detection calls.
A first test mixed sixteen raw traces and eight post-rerun pieces of evidence in its count.
It is corrected to separate these categories, without changing the detector or criteria.

The four commands for both contexts return 0. All 32 reruns reproduce every recorded native position.
Six absences and ten presences are preserved. Sixteen controls have no nearby maximum in the main circle.
The 2554 monitored older files and five CC0 media remain intact.
Guards record no external/network access, FITS/NPY writing, registration, association or injection.
Sixteen historical application sources and four pinned Photutils sources are unchanged.

Three PNGs are inspected. They come from the first synthetic background; descriptions do not rely only on colours.
The filtered map is limited to 0 to 3 times the threshold for display; full values remain preserved.
Thumbnail crosses mark only centres near the circle. Traces keep all positions.
Reproduction from clean commit `c7230a0` confirms four codes 0.
The 32 raw traces, sixteen post-rerun pieces of evidence, two summaries and two CSV files are identical.
Six PNGs are identical, including three public figures.
Six absences and ten presences remain preserved. Older scores and 2554 monitored files stay intact.
The audit covers 252 public files, notices, links and four commands compared with executed arguments.

[PR no. 8](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/8) publishes the batch's 19 reviewed files.
After reproduction, only Markdown documents change. No automated GitHub check is configured; tests are local.
After integration, compare the `main` commit on GitHub, the remote reference and the local copy.

## 34. Compare a three-cell neighbourhood with the reference

Plan `785b9de` is published before coding. A separate new profile reduces the neighbourhood from five to three reduced cells.
The threshold stays at five times noise. Kernels, effective thresholds and shape ranges are compared and must remain identical.
Masks, margins, caps, models and trajectory rules are preserved.
The [illustrated reduced-neighbourhood guide (French)](../VOISINAGE-REDUIT.md) describes nine commands and their errors.

Two new synthetic backgrounds are held out, seeds 2026112601 and 2026112602.
The irregular recipe and injection generator remain unchanged. Both detectors receive the same pixels.
A context's twenty-six candidate reports are sealed before opening answers for scoring.
No known position is supplied to the detector or association.

Held-out backgrounds go from 4/12 to 6/12, then from 3/12 to 8/12 recovered additions.
The variant recovers all six bright cases in each, without synthetic false candidates, unavailability or loss of any reference recovery.
Both held-out criteria are satisfied. Faint recovery remains partial: zero, then two out of six.

![Comparison calculated on the first held-out synthetic background: all bright cases recovered with the smaller neighbourhood](../images/exemple-voisinage-bilan.png)

**Description.** In this first background, neither profile recovers faint cases.
For bright cases, the reference recovers 1/2, 1/2 then 2/2 at the three speeds. The variant recovers 2/2 in every group.
Controls and unmatched candidates remain at zero. These results concern artificial additions.

![Synthetic photographs 1 and 4, compared with identical pixels and two neighbourhood sizes](../images/exemple-voisinage-comparaison.png)

**Description.** In the first photograph, a nearby cross appears for the variant. In the fourth, both profiles have one.
The circle marks the known answer after searching. A cross is a measurement, not an object identity.
Crosses are limited to measurements near the circle to keep the thumbnail readable.

The [synthetic GIF](../images/exemple-voisinage-animation.gif) shows eight photographs at an artificial 600 ms cadence.
Still images and tables also give the result without animation.

The two older irregular backgrounds give 5/12 versus 6/12, then 6/12 versus 8/12.
Older references reproduce their reports; no historical result is replaced.
The two older missed bright paths have eight measurements with the variant, including the six initial absences.
On both local real backgrounds, results stay 6/12 and 9/12 for both profiles, with six bright recoveries each.
No extra natural or unmatched candidate is recorded. No new real injection or USB reading is performed.

The compatible version becomes `0.14.0-alpha.1`, with `0.14.0a1` for Python. No tag or release is created.
Historical engines remain intact. Improvement on these examples does not qualify general scientific sensitivity.

### Comparison checks

The 30 new synthetic tests pass in 24.82 seconds. The full suite gives **668 passing tests in 298.80 seconds**.
Development data are distinct from the two new held-out backgrounds.
Tests check the changed parameter, detector signatures, caps and rejection of modified files.
They also check answers opened after reports, unknown counts and drawings without searches.

A first test assumed that the reference would miss a simple example. It was already visible.
The test preserves that visibility. A separate example checks the neighbourhood's effect on two nearby peaks.
Program parameters do not change after held-out trials.

The nine public commands and twelve context commands return 0: 21 commands in total.
Four historical references reproduce their candidates and scores.
The 2678 monitored older files and five CC0 media remain intact.
Guards record no external or analysis network access, real FITS writing or older-derivative modification.
Only sixteen new synthetic source images, their sixteen copies and new derivatives are created.
Public figures come from the first held-out background, selected before results.

### Reproduce from preserved code

Reproduction from clean commit `13b8faf` confirms all 21 return codes at zero.
Sixteen new synthetic source images and their sixteen copies are identical.
Each new background retains the same 104 derivatives. The 156 candidate reports and six CSV files are identical.
Six summaries give the same measurements and decisions. All 24 media are identical, including four public files.
Both held-out criteria remain satisfied. Real results stay unchanged and 2678 older files are preserved.

The 17 historical application sources and four pinned Photutils sources remain identical.
Public, Python and installed versions agree. The audit checks 261 public files, licences and links.
Nine documented commands match executed arguments. Three PNGs are inspected; the GIF has eight 600 ms views.
The coordinator performs review, without independent validation or a child trial.
After reproduction, only Markdown documents change. New profile sources remain identical.

[PR no. 9](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/9) publishes the batch's 21 reviewed files.
Tests are local; no automated GitHub check is configured.
Integration preserves plan and reproduction commits.
After integration, compare the `main` commit on GitHub, the remote reference and the local copy.

## 35. Examine four Seestar series without changing thresholds

Plan `29665f3` is published before coding. Supplement `4d3f677` publishes the copy command before implementation.
The [illustrated expanded-trial guide (French)](../ESSAI-SEESTAR-ELARGI.md) describes commands, results and errors.
A series contains eight frames. A window is a portion of a session chosen before searching.

Two windows start at markers zero and 2400 seconds in each of the local manifest's two sessions.
The program chooses eight frames near markers spaced 300 seconds apart, without shared frames between windows of one session.
Rejections remain preserved. No other window is chosen to improve the result.

Four series represent 32 distinct frames. Sixteen local copies are reused, and sixteen extra sources are copied from USB.
Sources are opened only for reading, at manifest-selected paths. No scanning or writing on the medium.
Historical/source/copy/source hashes agree, with size and modification date preserved.
Analysis then uses only local copies. Alignment models are shared by both profiles.
Neighbourhood stays five for the reference and three for the variant; thresholds, shapes, masks, margins and caps remain intact.

All four alignments and eight searches are available. Each series gives **zero candidates in each profile**.
This does not prove the absence of moving objects in every archive frame.
Two sessions of the same field are not evidence across multiple fields or independent nights.
No known natural moving object serves as a positive control. Real sensitivity and false-alert rate remain unknown.

### Repeat the public exercise

The guide provides three commands to generate, analyse and draw two entirely synthetic sessions.
An invented point moves at 30 arcseconds per hour. Its expected position is never given to searches.
All four series give one candidate in each profile. These occurrences do not count distinct objects.

![Synthetic summary of four series: one candidate per row in both profiles](../images/exemple-essai-elargi-bilan.png)

**Description.** Rows S01, S02, S03 and S04 each give 1 and 1.
Zero would mean a completed search without a proposal; “indisponible” (unavailable) would keep the count unknown.

![Eight entirely synthetic thumbnails showing a circled point moving near a fixed star](../images/exemple-essai-elargi-mobile.png)

**Description.** The upper point moves rightward and upward. The brighter star below stays nearly fixed after alignment.
Circles mark candidate measurements. Images are calculated, without invented screenshots.
The [optional synthetic GIF](../images/exemple-essai-elargi-animation.gif) shows eight frames at 600 ms per view.
Still images and this description also explain the motion without animation.

New real media remain private. Five already authorized CC0 media remain intact.
The compatible version becomes `0.15.0-alpha.1`, with `0.15.0a1` for Python, without a tag or release.
Calculation time and input volume are measured in the local report.
Volume is the size of copies; it does not measure all repeated reading.

### Guide checks

The 17 pilot tests pass in 60.04 seconds. Four extra copy tests pass in 47.00 seconds.
They use synthetic development sessions distinct from the public exercise's two seeds.
They check selection without sources, rejections, duplicates, read-only copying, unknown counts and drawings without searching.
A first test changes a hash without changing its frame identifier. Rejection is correct; the test is corrected.

A source change during verification also causes an integrity stop.
The retry uses frozen sources. The private plan is linked to current code, with exactly the same selected frames.
A helper initially keeps the old link and refuses the real search. Its incomplete folder is preserved.
These retries change no threshold or selection rule after observations.

The guide's seven commands finish with code zero. Four synthetic series each propose one candidate in each profile.
Four real series each give zero candidates in each profile, with searches available.
Guards preserve 461 older files and five CC0 media. No USB or network access occurs during analyses.
The only FITS creations are synthetic images and identical copies in new local folders.
The audit checks 271 public files, notices and links, plus seven commands.
The 102 checked older Python files remain identical, except version metadata; four Photutils sources remain pinned.

The final full suite gives **689 passing tests in 367.19 seconds**.
Reproduction from clean commit `86410ab` confirms seven return codes at zero.
The 32 synthetic sources, their 32 copies and 32 new real copies are identical.
The same selections and models give the same measurements and proposals in eight reports, for sixteen searches.
Full reports and CSV files may differ in paths and measured durations; their counts are identical.
All 58 media are identical, including four public files. The 461 monitored older files remain intact.
No USB reading occurs in this reproduction. Only identical copies and new synthetic images are created.
After reproduction, only Markdown documents change. Review remains the coordinator's, without independent validation.

[PR no. 10](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/10) publishes the batch's 22 reviewed files.
Tests are local; no automated GitHub check is configured in the repository.
Integration preserves both plans published before their code and reproduction evidence.
After integration, compare the `main` commit on GitHub, the remote reference and the local copy.

## 36. Prepare a positive control with a comet

Plan `3799e33` is published before coding. Supplement `a3b66df` clarifies the distinction between an intact copy and eligible configuration.
The [illustrated positive-control guide (French)](../CONTROLE-POSITIF-REEL.md) explains terms, commands and rejections.
A positive control must check recovery of an object actually present and known through an independent reference.
This batch prepares conditions. It runs no detection, alignment or trajectory search.

The maintainer reports a comet. The local exploratory inventory contains series identified by comet labels.
These header names are not an independent identification. Groups that are too short stay in the private report.
Selection fixes eight frames before images and the reference are examined.
It follows 240–360-second spacing and 1800–2700-second duration, without changing parameters.
A deterministic search avoids invalid intervals that simple rounding to markers could produce.

Eight selected sources are read in `rb` mode to create local copies.
Their contents match before/after copying. Sizes and metadata match the older inventory.
That exploratory inventory had no historical hash for all pixels; the report states this.
The first check stops after copying: the historical contract refuses the group's configuration.
Preparation is refined to keep this rejection separate from copy integrity.
The same copies are then reused, without rereading the medium or changing headers.

The maintainer explicitly authorizes a JPL query limited to the fixed name and eight selected dates.
No field or terrestrial coordinates, images or other headers are transmitted. Calculation is geocentric, from Earth's centre.
`DATE-OBS` times are conditionally interpreted as UTC, without time-zone or mid-exposure correction.
The raw response arrives, but its calendar format is initially rejected by the reader expecting Julian days.
The reader is corrected for both documented formats. The same response is reread offline, without a new query.
Original response and rejection are preserved; a new receipt describes this retry.

The reference gives a nominal speed outside the slow profile's 5–120 arcseconds/h domain.
This reason and configuration rejection remain visible. No threshold or engine is adapted to this series.
The natural positive control remains unvalidated. Clock, absolute geometry and central reference frame are unqualified.
Real views and reference details remain private.

![Entirely synthetic preparation: copies and cadence checked, incompatible speed and unvalidated control](../images/exemple-controle-positif-conditions.png)

**Description.** The first three conditions are satisfied. Compatible speed and control validation give “non” (no).
Clock, astrometry and central reference frame remain unqualified. This proves neither a wrong clock nor an absent object.

![Eight fictional speeds of 250 arcseconds/h, above the profile's preserved domain of 5 to 120](../images/exemple-controle-positif-rates.png)

**Description.** All points are at 250. Two dashed lines bound the current domain.
A visible object's presence is therefore insufficient to make this preparation eligible.
The guide also shows eight synthetic views and a case without a reference, whose speed stays unknown.

Five synthetic commands and four local real commands return codes `0,2,0,2,0,0,0,2,0`.
Code 2 is expected: preparation is complete but the control is not validated.
The 39 new synthetic tests pass in 5.81 seconds, with a development seed distinct from the public exercise.
They check cadence selection, paths, modified copies, references, parameter privacy and no searching.
Guards preserve 163 older files and monitored CC0 media. No medium/network access occurs during evaluation.
The only new images produced during the guide run are eight entirely synthetic sources and eight copies.
The compatible version becomes `0.16.0-alpha.1`, package `0.16.0a1`, without a tag or release.

Teaching review makes the invented reference's positions consistent with its stated speed.
An independent test compares angular displacement with that speed. This correction changes neither the real reference nor parameters.
Three public images are inspected and match calculated synthetic figures.
The audit checks 280 public files, notices and links, and nine offline commands.
The 107 older Python files remain identical, except version metadata; four Photutils sources remain pinned.

### Reproduce preparation without medium or network access

Reproduction from clean commit `f189c22` confirms nine codes `0,2,0,2,0,0,0,2,0`.
Eight synthetic sources and their eight copies are identical. Eight real copies remain intact and are reused.
Selections and decisions of all three preparations are identical, as are their three CSV files.
JSON paths and metadata vary with the folder and commit; no equality of those paths is claimed.
Nine PNGs are identical, including three public images. The initial raw JPL response stays identical.
The 163 monitored older files remain intact. No network, medium, detector, alignment or association is called.
After reproduction, only Markdown documents change. Sources and parameters remain unchanged.

Final overall suite: **728 passing tests in 341.74 seconds**, including 39 new synthetic tests. No natural positive control is validated.

[PR no. 11](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/11) publishes the batch's 22 reviewed files.
Tests are local; no automated GitHub check is configured in the repository.
Integration preserves both prior plans and reproduction evidence.
After integration, compare the `main` commit on GitHub, the remote reference and the local copy.

## 37. Plan archive searches and tracking

On 18 November 2026, the maintainer clarifies the goal: recover passages missed in the large FITS collection.
**Tracking** links an object's positions between frames. A candidate is a proposal to check.
The [roadmap's tracking section](../../ROADMAP.en.md#tracking-moving-objects) preserves this direction, its 14 tasks and four milestones.
Unchecked boxes indicate planned work. They do not describe a search already performed.

![Conceptual diagram of planned work: copies, sessions, four searches, candidate review, references and summary](../images/schema-tracking-archives.svg)

**Read without the image.** We start from local copies grouped into sessions.
Planned searches concern moving points, diffuse comets, streaks and, later, faint objects.
Candidates will have original views, measurements and GIFs when data allow a useful animation.
They will be reviewed, then compared with available references. The summary will retain examined, rejected and uncertain domains.
This drawing is a conceptual diagram made for documentation. It represents no real data or screenshot.

### Understand the planned steps

The first milestone targets a complete session containing a known object, with readable images and motion measured in pixels.
Later milestones diversify series, extend validated searches to the archive, then evaluate deeper searches.
The current profile's speed limits are software choices; they do not describe a physical telescope limit.

Point, diffuse-source and streak searches do not necessarily share criteria.
Future profiles will therefore have their own plans and checks. Historical engines and results remain preserved.
The plan also distinguishes an image useful for locating objects from one sufficiently qualified for scientific measurement.

A candidate without a match remains unidentified. Discovery will never be inferred from that absence alone.
To measure missed objects, the plan includes known real cases and separate synthetic additions.
**Coverage** will indicate which files, areas and motions were actually examined.
A result without candidates will remain limited to that coverage and measured sensitivity.

### Check this documentation update

Read the tracking section and check identifiers TR-01 to TR-14 and milestones T1 to T4.
Check links to references and this tutorial. The diagram has an accessible title and description.
The change concerns the roadmap, diagram, documentary sources and change log.
The version remains `0.16.0-alpha.1`. No scientific file or engine is modified; no external medium is consulted.
Processing, new data queries and validations will be planned batch by batch before implementation.

**Check performed.** All 14 tasks and four milestones are present in the expected order.
Local links, target headings and the SVG file pass documentation checks.
The diagram was also displayed in a local preview to check framing and readability.
The `git diff --check` command reports no whitespace error.
Code, versions and five already authorized real media remain identical.
These checks concern documentation. They validate neither detection nor a child's understanding.

## 38. Examine streaks in real series 3 and 4

The maintainer requests this limited trial during the general search pause. That pause remains in force.
The goal is to check whether streaks match known satellites, without naming them too quickly.
An **orbit** describes a satellite's path. **Orbital elements** allow that path to be predicted.

![Conceptual diagram: examine images, compare with references and preserve uncertainties](../images/schema-tracking-archives.svg)

**Read without the image.** We examine original pixels, times and observed direction.
We then compare streaks with calculated paths. Resemblance remains a hypothesis without sufficient checks.
This diagram presents a method; it does not show an identified satellite in these series.

### Check available information

Together, the two series contain 16 local frames. Their hashes agree with copy reports.
Each exposure lasts 10 seconds. Times are distinct and site information is constant.
The time scale is not explicitly declared. No complete sky model is recorded in these FITS files.
The pixel-to-sky link must therefore be established and checked before precise comparison.
Site coordinates remain private and are not transmitted.

### Obtain historical orbits

The maintainer authorizes SatChecker to receive only the observation date, without precise time.
The private recipe calls `/tools/tles-at-epoch/`, with the Julian day at midnight and explicit pagination.
A **Julian day** is a number representing a date in astronomy. Midnight avoids transmitting the observed time.
The first request asks for a 100-row page. After it times out, a second asks for only one row.
Both attempts time out without a usable response. Requests and errors stay in a local Git-ignored folder.
Even if received, one page would not be a complete catalogue: pagination and element dates would need checking.

### Examine other explanations

A streak may come from a satellite, aircraft, meteor or sensor effect.
Examine width, interruptions and intensity changes, then compare with neighbouring images and raw pixels.
None of these clues alone gives a certain identity.
A streak present in the raw FITS file cannot be attributed solely to display alignment.

**Result: no satellite identified.** Unavailable downloads do not prove absence of satellites in photographs.
These checks qualify neither the clock nor astrometry. No engine is modified, and no orbital calculation runs without a reference.
See the [sources for this trial (French)](../SOURCES.md#identification-ciblée-des-traînées) for orbits and visual ambiguities.

## 39. Try an adaptation of the method presented at AMOS

This trial concerns only series 3 and 4. The general search remains paused.
The [AMOS plan](../../ROADMAP.en.md#amos-trial-adapted-to-series-3-and-4) is published before the private prototype.
The study uses closely spaced images. Our exposures last 10 seconds, with nearly five minutes between selected frames.
We therefore cannot assume that a passage continues in the next frame.

![Conceptual diagram of the process: images, search, examination and references](../images/schema-tracking-archives.svg)

**Read without the image.** We align stars, then calculate a median reference image.
Subtracting this reference highlights changes. A **Hough** accumulator then searches for alignments of bright pixels.
This calculation proposes lines; it does not recognize their origin. The drawing is conceptual, without an identification result.

### Prepare, then check the prototype

Already accepted rotation and translation models are reused without new fitting.
Two-by-two-pixel blocks give mean intensity, masking invalid or saturated blocks.
Interpolated images serve exploratory proposals. Final positions should be remeasured on native pixels.
The median is calculated over eight aligned frames; subtracting it can also weaken some signals.

Before the real trial, three synthetic checks run: horizontal streak, diagonal streak and fixed stars with noise.
Both streaks are recovered. The fixed control proposes no line. This small check does not measure general performance.
The threshold is fixed at five times difference-image noise, with integer angles from 0 to 179 degrees.
A proposal requires at least 30 votes and a length of at least 24 reduced pixels.
These parameters remain identical after examining real results. They are not presented as the AMOS authors' parameters.

### Read the real result

The large streak in frame 8 of series 3 is recovered. Seven line fits are retained.
Several fits follow that same streak; they are not seven distinct objects.
The fainter streak in frame 3 is not recovered. No line is proposed in series 4.
These results show misses. A zero does not prove absence of streaks or satellites.

The prototype also preserves each difference pixel's maximum and the corresponding frame index.
These composites, differences and drawn lines stay private with numerical results. Input hashes remain unchanged.
Drawn lines are calculated annotations on real images, not objects added to FITS files.

**Identification is not performed.** Historical downloads remain unavailable and sky geometry needs checking.
A future comparison would use SGP4 to predict trajectories and compare them with streaks during exposures.
The prototype reuses part of the published steps. It reproduces neither the whole AMOS system nor its reported performance.

## 40. Compare a streak locally with historical orbits

This trial continues with series 3 and 4 only. The general search remains paused.
The comparison plan and assumptions are committed and published before calculation.

![Conceptual diagram: examine a proposal, compare with references, then preserve limits](../images/schema-tracking-archives.svg)

**Read without the image.** A measured line is compared with passages calculated at the same time and from the same assumed place.
The comparison gives ranked hypotheses. It does not automatically give a certain identity.
This drawing is conceptual; real images and hypothesis names stay in private reports.

### Download and count references

An IPv4 HTTPS client succeeds where the first downloads timed out. Only the authorized date is sent.
The 14 pages give 27 779 rows for 27 714 distinct satellite identifiers.
Some identifiers have several element sets; exact repeats also exist. These differences are kept in the summary.
Page counts agree with the announced total. This does not prove a complete catalogue of every possible satellite.

### Connect the measured line to the sky

Hashes show that series 3's first frame matches a frame already registered to a local sky reference.
Transforming frame 8 to that first frame allows this link to be reused without a new Gaia download.
The large streak measurement uses native pixels; 554 bright pixels support fitting after residual checks.
The streak reaches the field edge. Its visible length must not simply be divided by ten seconds to obtain speed.
The absolute error budget and clock remain unqualified.

### Calculate passages without sending the location

SGP4 2.27 is installed in a dedicated private folder, without changing the paused application's dependencies.
A published reference vector is reproduced. A round-trip direction-conversion check also passes.
These technical checks do not prove correctness of real times, location or orbits.
Transformations follow TEME, ITRS, then topocentric direction as described by Astropy.
**Topocentric** means viewed from the observing location here. Location coordinates stay on the computer.
Automatic downloads of Earth-related tables are disabled during calculation; already supplied tables are used.

Elements more than seven days from observation are excluded: 539 rows, leaving 27 240 sets.
Propagation errors are preserved. Element sets are not counted as that many distinct satellites.
The first screen covers 16 frames. For the large streak, 25 sets pass to the fine grid and nine remain in geometric ranking.
This first screen within ten degrees of the field is not an identification of other streaks in the series.

### Preserve the result's conditional nature

One hypothesis stands out for the large streak but remains unconfirmed.
DATE-OBS is interpreted as UTC for this trial. The window runs from ten seconds before to twenty seconds after, in 0.1-second steps.
Altitude is not supplied. Two separate calculations at 0 and 500 metres show its effect on the predicted passage.
These heights test sensitivity; neither is fitted to make the trajectory match the photograph.
The private figure overlays the measured native line and both predictions. Drawn trajectories are not added to FITS files.
Other faint streaks still need measuring before an equally precise comparison.

Private reports preserve the catalogue, named hypotheses, errors, transformations and figure.
The [orbital sources (French)](../SOURCES.md#calcul-orbital-local) describe tools used. No historical engine or earlier result is modified.

## 41. Finish targeted review before the general search

The maintainer requests completion of series 3 and 4, then a stop before restarting the whole archive.
The plan and stopping point are published before work. Historical engines remain intact.
The [step-by-step guide (French)](../REVUE-TRACES-CIBLEE.md) explains the method, new terms and how to read the summary.

### Targeted examination result

All 16 frames are examined. Four streaks are selected visually before the new orbital comparison.
Three give a plausible match. A fourth is too faint for a convincing association.
Names, times, coordinates and real views stay in the maintainer's private folder.
The other twelve frames have no clear additional streak in this review; their absence is not proved.

The line-integration supplement recovers both synthetic controls, including a faint line.
The noise-only image proposes no line. Yet real backgrounds produce 935 proposals, often linked to edges or stellar residuals.
The score is not a probability. This small check therefore does not validate Seestar performance.
Proposals and misses remain preserved. Parameters are not tuned after examination to improve results artificially.

### Check measurements and hypotheses

All four measurements use native pixels. A synthetic measurement case recovers endpoints within one native pixel.
Held-out stars check the geometric link between series. The complete absolute budget remains open.
Map height is converted locally with the documented HT2 grid; the round trip is checked.
Exact telescope height and precise horizontal reference frame remain unknown.
Orbital predictions are drawn without fitting them to the observed streak.

Compatible time intervals are calculated for start, middle and end conventions.
Two passages serve the first calculation, then a third distinct passage checks consistency.
That check has already been examined and shares catalogue and geometry. It is neither independent nor blind.
The UTC and exposure-start assumption remains compatible. This does not qualify the clock or justify modifying FITS files.

### Reproduce the reasoning with a fictional example

![Three entirely fictional intervals and their conditional intersection, without real Seestar data](../images/exemple-intervalles-fictifs.svg)

**Read without the image.** A accepts −5 to +3 seconds; B accepts −6 to +1.
Their intersection is −5 to +1. C accepts −4 to +2; all three leave −4 to +1.
These numbers are invented to explain calculation. They are not values from the maintainer's observations.

From PowerShell at the project root:

```powershell
.\.venv\Scripts\python.exe examples/trace_time_intervals.py local/mon-exemple-intervalles-01.svg
```

The program creates the SVG and prints intervals, intersection and `clock_qualified: false`.
An existing file causes an error asking for a new name. No observation or external query is used.
The example works with Python's standard library alone. It runs no survey engine.

### Close the targeted work

The private gallery gathers 16 views and four cards, with measurements, orbital hypotheses, limits and provenance.
Hashes of all 16 FITS files remain identical. The public figure is entirely synthetic; new real views are not published.
Checks cover calculation, files and display. No trial with a child or complete accessibility audit is claimed.
The general application suite is not rerun for this closure. Its previous execution remains interrupted and is not a success.

**Stop before the large analysis, as requested.** The general application batch remains paused, without a new published version, tag or release.

## 42. Resume the project after a pause

**Update of 28 November 2026.** The maintainer reactivates the project.
The stop described in the previous section now belongs to history.
We first resume checks on unfinished work. The public version remains `0.16.0-alpha.1`.

### Understand resuming

Imagine a notebook left open. Before continuing, find the page and reread notes.
For software, check files, rules and already preserved trials.
A **hash** is a code calculated from a file. It helps check that the file stays intact.
A **Git working copy** contains a branch's files. It allows a change to be isolated.

![Resume diagram: preserve work, publish the plan, check, then choose a local trial](../images/schema-reprise-projet.svg)

**Read without the image.** Preserve unfinished files and their hashes.
Publish the plan. Three reviews examine the engine, batch organization and gallery.
Synthetic tests complement those reviews. Their summary guides the correction or next trial.
This drawing explains work order. It is neither a screenshot nor a new observation.

### See the state of your copy

Open PowerShell in the project folder. Read the three commands before executing them.
These commands run no image processing.

```powershell
git status --short
git diff --stat
git log -1 --oneline
```

1. `git status --short` lists modified files. Empty output means this copy has no local change.
2. `git diff --stat` summarizes tracked differences. New untracked files are not yet included.
3. `git log -1 --oneline` shows this branch's last commit. Its identifier locates that state.

**Possible error:** “not a git repository” means the terminal is not in the repository.
Open the correct folder and try again. Do not delete displayed files to make a difference disappear.

### Check before real images

The [R29 plan](../../ROADMAP.en.md#resuming-work-on-28-november-2026) assigns three reviews: engine, pipeline and gallery.
The **pipeline** organizes steps and keeps a batch's progress.
The coordinator also reviews identification and application commands.
Initial tests use only synthetic images. Existing real evidence remains preserved.

The expected result is a summary: what works, what fails and what remains unknown.
If correction is needed, its plan is published before changing the program.
Before a new real batch, check copies, free space and trial rules.
Parameters are fixed before results. No original is modified.

**Small check.** Can you explain why “active project” does not mean “the whole archive already analysed”?
Expected answer: resuming starts with checks; the summary will identify images actually processed.
The [accessible-writing rules (French)](../REDACTION-ACCESSIBLE.md) apply here, without a claim of full compliance or a child trial.

### What the first check showed

Three agents reviewed distinct parts. The coordinator also reviewed identification and commands.
The **106 targeted synthetic tests passed in 6.48 seconds** on unfinished local work.
The first run failed on temporary-folder permissions. The rerun used a new local folder.
These tests do not prove that every situation is covered.

A simple example shows why provenance matters.
Two archives can each contain a file named `champ/pose.fit`.
The same name does not prove the same observation.
Review found an overly permissive match by path ending.
The first correction must refuse that match when a different complete identifier is already known.

Another example concerns covered duration.
The current profile searches for a point pair separated by at least half the window.
A passage visible only at the start can therefore be missed, even on three frames.
This limit must remain visible; the brightness threshold will not change to hide the miss.

The [resume summary and tasks](../../ROADMAP.en.md#restart-report-and-corrections-to-prepare) also preserve memory and gallery points.
Scenarios not yet reproduced are distinguished from the two examples checked in memory.
Resume application tests use six still-local `tests/test_archive_*.py` files.
They are not supplied by public version `0.16.0-alpha.1` alone. No missing public command is presented as reproducible.

## 43. Check provenance before choosing a copy

The [R29-C1 guide (French)](../PROVENANCE-COPIES.md) explains the rule, new terms and each expected result.
The same file name can occur in two archives.
The program must find declared provenance, then check the copy's hash.

![Fictional diagram: a copy from archive B does not replace the observation expected from A; old relative paths require an explicit declaration](../images/schema-provenance-c1.svg)

**Read without the image.** The inventory expects a frame from A. The manifest offers only the same-named frame from B.
The rule keeps the unavailable state. It does not choose B because its path ending resembles A's.
For an old relative path, an explicit table can designate A if provenance is actually known.
The diagram is entirely fictional. It shows no private file or observation result.

From PowerShell at the repository root:

```powershell
python examples/check_archive_provenance.py
```

Read the three decisions: `unavailable`, `refused`, then `matched`.
Code `0` means the fictional decisions are expected. No photograph is opened.
If the example file cannot be found, check the current folder and repository-copy version.
The guide gives other errors and useful actions.

The provenance component is published separately. Its connection to local batch `0.17` is tested and supplied as a patch.
That connection's starting files remain local: full public reproduction awaits C5.
Detection thresholds, historical data and originals remain unchanged.

## 44. Check space before loading images

The [R29-C2 guide (French)](../BUDGET-CHARGEMENT.md) explains the loading budget with defined terms and a photo-free example.
RAM holds data during calculations. One MiB is 1 048 576 bytes.
A window groups frames processed together.

![Fictional diagram: check headers, capacities and the estimate before loading pixels; default budget 256 MiB](../images/schema-budget-c2.svg)

**Read without the image.** The program reads information from local copies.
It checks frame count, size and format. It then estimates space planned for loading.
Pixels are requested only after acceptance. A rejection retains its reason.
This diagram explains a method; it shows neither a memory measurement nor a real observation.

From PowerShell at the repository root:

```powershell
python examples/check_archive_load_budget.py
```

The expected result has four decisions: `accepted`, then `refused` three times.
Code `0` indicates that fictional decisions are expected. No pixel array is created.
If the file cannot be found, check the current folder and repository version.
The guide provides other errors, their reasons and useful actions.

The default budget is 256 MiB. The model allows eight bytes per decoded pixel, one transient copy and a 16 MiB reserve.
This estimates loading, not a measurement or limit of all process memory.
Searching and the system can need more. Resource qualification for full processing remains separate.
Native capacities of eight frames and 20 000 000 pixels per frame remain unchanged.

The component and exercise are public. Connection to four local files is supplied as a patch, with hashes.
Complete starting files are not public yet: full public reproduction of this connection remains C5.
Originals, historical thresholds and older reports remain intact. C2 uses no USB access or astronomical catalogue.

## 45. Check consistency before drawing the gallery

The [R29-C3 guide (French)](../GALERIE-COHERENTE.md) defines new terms and explains expected results.
Two identifiers pointing to the same copy cannot declare different hashes.
A card link uses the already validated absolute path, even if the input used a relative path.

![Fictional diagram: consistent hashes for the same copy; contradictions are rejected before media creation](../images/schema-galerie-c3.svg)

**Read without the image.** Two identical declarations remain consistent. Different declarations for the same copy cause rejection.
A deferred card does not check the file's actual content.
This drawing is a fictional diagram, not a screenshot or observation.

From PowerShell at the repository root:

```powershell
python examples/check_gallery_integrity.py
```

Expected values are `accepted`, `refused` and `not_verified`, with return code `0`.
If the example cannot be found, check the current folder and repository version.
The guide explains other errors and useful actions. The example opens no observation file.
The component is public; full reproduction of its connection to the local pilot remains C5.

## 46. See what short passages can miss

The guide exists in [French](../PASSAGES-COURTS.md) and [English](PASSAGES-COURTS.md), with the same example and limits.
A seed pair is a pair of positions used to propose motion.
In a 100-second window, the frozen profile requires a pair covering at least 50 seconds.

![Bilingual fictional diagram: presence only at 0, 10 and 20 seconds, too short for a 50-second seed pair](../images/schema-passages-courts.svg)

**Read without the image.** Three positions over 20 seconds give no sufficiently long pair.
A `search_complete=True` result can therefore accompany this miss.
The new diagnostic explains the searched domain; it does not promise searches for every moving object.
The drawing illustrates fictional times, without a photograph or reconstructed screenshot.

From PowerShell at the repository root:

```powershell
python examples/check_short_passage_coverage.py
```

The first case prints `[]` for permitted pairs; the second prints `[[0, 2]]`, with code `0`.
These indices designate the first and third frames. The example does not search for positions.
If the file cannot be found, check the current folder and repository version.
The guide gives invalid inputs, useful actions and reproduction limits.
Component comments are FR/EN; general bilingual coverage is tracked separately.

## 47. Combine protections and try the synthetic survey

This step corresponds to R29-C5. Complete application files now combine C1 to C4.
Older patches remain evidence of preparatory stages. They need not be applied to this version.
The initial C5 delivery is `0.17.0-alpha.1`, written `0.17.0a1` by Python.
This edition also tracks `0.17.0-alpha.2` / `0.17.0a2`, preserving calculations and improving the registry and explanations.
A prerelease allows checks on software that is still experimental.

![Bilingual fictional diagram: local copies, checks before pixels, searches with resume and gallery; rejections remain preserved](../images/schema-integration-c5.svg)

**Read without the image.** Manifests name copies. Checks verify provenance, hashes, headers and budget.
Searching records each window. The gallery keeps cards, including those whose images are deferred.
The budget estimates loading; it does not measure all memory used.
A candidate still needs examination. The diagram is neither an observation nor a screenshot.

### Prepare tools

First complete [installation](../../INSTALL.en.md). Open PowerShell in the project folder.
A beginner can ask an adult for help with this preparation.
These commands access neither observations nor USB:

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
& $python -m gar --version
& $python -m gar archive-survey --help
```

**Expected result in this edition.** The version is `0.17.0a2`. Help includes `--source-map` and `--maximum-load-mib`.
If the command is unknown, check the installed version and finish installation from this project copy.
If Python cannot be found, check the current folder; do not search on the observation medium.

### Create and analyse invented images

A **recipe** fixes synthetic images before the trial. A **seed** allows them to be made again.
Answers are kept separately: searching does not receive them.
Choose a new folder. The program refuses to overwrite an earlier experiment.

```powershell
$demoRoot = Join-Path $projectRoot 'local\atelier-c5-01'
& $python .\examples\make_archive_demo.py $demoRoot --run --gallery-limit 3
$LASTEXITCODE
```

**Expected result.** `development` and `reserved` each contain twenty synthetic frames, manifests, analysis and a gallery.
`demonstration-summary.json` keeps observed counts. The script ends with code `0` if execution finishes.
Also read analysis states: this script code does not guarantee every frame is usable.
Rejections and negative results belong in the summary. Do not change thresholds to obtain a desired count.

```powershell
$summary = Get-Content -LiteralPath (Join-Path $demoRoot 'demonstration-summary.json') -Raw | ConvertFrom-Json
$summary.development.summary
Invoke-Item -LiteralPath (Join-Path $demoRoot 'development\gallery\index.html')
```

**Small check.** Find the analysed-frame count and deferred media.
Open a card. Compare its positions with the still sheet before opening the GIF.
GIF playback helps read motion; it does not represent real sky speed.

### Resume without repeating windows

A **resume** reuses results whose hashes agree.
It requires the same copies, parameters and Python sources:

```powershell
$development = Join-Path $demoRoot 'development'
& $python -m gar archive-survey (Join-Path $development 'inventory.json') --workset (Join-Path $development 'workset.json') --output (Join-Path $development 'analysis') --resume
$LASTEXITCODE
```

**Expected result.** Completed windows are reread and checked; code is `0` or `2` depending on retained coverage.
If parameters or code differ, resume is refused. Keep the older folder and choose new output.
Never edit a hash in `checkpoint.json` to bypass rejection.
To compare another profile, choose another output and its options before analysis.

The [complete guide](FOUILLE-ARCHIVES.md) explains each file and deferred media.
The contract exists in [French](../CONTRAT-FOUILLE-ARCHIVES.md) and [English](CONTRAT-FOUILLE-ARCHIVES.md).
FR/EN comments also explain units, checks, steps and limits in new modules.
Their structure comparison rules out calculation changes in files reviewed only for teaching.
Translation of the whole repository remains separate work. No child trial or complete audit is claimed.

### English companion: reproduce the fictional exercise

First complete [installation](../../INSTALL.en.md). Open PowerShell in the project folder.
The commands above use local fictional images and never access USB devices.
`--version` should display `0.17.0a2` in this edition; the original C5 delivery was `0.17.0a1`.
Help should list `--source-map` and `--maximum-load-mib`.
If Python or the command cannot be found, check installation and the current folder.

Run the generator with `--run --gallery-limit 3` in a new `local/atelier-c5-01` folder.
Each split contains twenty fictional frames, manifests, analysis and a gallery.
The recipe and random seeds are fixed; the search never receives the separate answer file.
The script's exit code `0` means execution finished; inspect the survey state separately for partial coverage.
Read `demonstration-summary.json`. Find analysed-frame and deferred-media counts, then open a review card and its static sheet.
GIF playback is artificial and does not represent actual celestial speed.

The resume command above reuses verified windows only with identical copies, parameters and Python sources.
Its code is `0` or `2` according to retained coverage. On rejection, preserve the output and choose a new folder.
Never edit checkpoint hashes to bypass a refusal. Choose any different profile before a separate run.
The [English contract](CONTRAT-FOUILLE-ARCHIVES.md) defines inputs, budgets, exit codes and scientific limits.
The bilingual diagram shows local copies, checks before pixels, window search with checkpoints and a gallery retaining refusals.
Loading estimates are not process-wide memory guarantees. Candidates remain proposals, not confirmed discoveries.

## 48. Check a small batch before searching for objects

The preparation guide exists in [French](../PREPARER-PILOTE-LOCAL.md) and [English](PREPARER-PILOTE-LOCAL.md).
It gives every command to repeat this step with invented images.
A pilot is a limited trial before larger processing.

![Bilingual fictional diagram: four windows cover eighteen frames, with a final overlap of six frames](../images/schema-preparation-pilote.svg)

**Read without the image.** For eighteen frames, windows cover 1–8, 5–12, 9–16 and 11–18.
Usual overlap is four frames. The final window shares six frames to cover the end.
The rule remains that of the existing engine. This drawing is not an observation or screenshot.

From PowerShell in the main project folder:

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python .\examples\prepare_archive_pilot.py --help
```

**Expected result.** Help describes `selection`, `--output` and `--local-root`. No FITS file is opened.
If the file cannot be found, check the current folder and repository update.
Then follow the guide's six steps: create the synthetic exercise, freeze choices, prepare and read rejections.

Preparation checks only inputs, headers and resources.
Hashing streams bytes without decoding a pixel array.
A manifest entry is chosen by exact index; no similar name replaces it.
Unknown or insufficient memory prevents passage. Reserves cannot guarantee future peak memory.
The summary preserves header errors and copies that have become unreadable.
A ready result still needs a separate plan before running the real search.
This step produces no candidate and qualifies no clock.

### English companion: check a small input set

The [complete English guide](PREPARER-PILOTE-LOCAL.md) explains every command using fictional images.
Run the help command above from the main project folder; it lists `selection`, `--output` and `--local-root` without opening FITS files.
If the script cannot be found, check the current folder and repository version.
Follow the six guide sections to create fictional inputs, freeze choices, prepare and inspect refusals.

The diagram shows fictional windows 1–8, 5–12, 9–16 and 11–18.
Usual overlap is four frames; the final six-frame overlap covers the tail under the existing rule.
Preparation verifies exact manifest entries, hashes, headers and available resources without decoding pixel arrays.
Missing or insufficient memory prevents passage; reserves cannot guarantee future peak memory.
Header errors and unreadable copies retain explicit refusals. Readiness requires a separate pilot plan before searching real images.
No candidate or clock qualification is produced here.

## 49. Read a partial result carefully

The new guide exists in [French](../LIRE-BILAN-PILOTE.md) and [English](LIRE-BILAN-PILOTE.md).
It proposes an exercise without FITS: write a small fictional summary, then find its states and limits.
A state is a label describing what the program did for an input.

![Bilingual fictional diagram: eight counted inputs, three analysed, three partial, one missing copy and one out-of-domain stack](../images/schema-lecture-bilan.svg)

**Read without the image.** A, B and C form a session of three analysed frames.
D, E and F form another three-frame session whose registration is rejected; only streaks are examined.
G has no copy. H is an excluded stack. All eight inputs are counted, but analysis remains incomplete.
This drawing is fictional. No candidate is fabricated to illustrate success.

The guide gives PowerShell commands and the expected result: state counts sum to eight, complete analysis is `False`.
If the file does not exist, first create the guide's small example in a new `local/` folder.
Do not try importing this abbreviated excerpt into the gallery: it is only for learning to read counts.

A program can finish its run while a profile could not operate.
Rejected registration can prevent moving-point and diffuse-source searches without preventing streak searches.
A disabled profile remains unevaluated, even if an older diagnostic branch mentions it as unavailable.
Zero candidates therefore do not demonstrate absence of moving objects.

The first operational trial keeps results and any new media in private folders.
It does not complete T1's milestone of a complete known session.
Resource reserves are monitored with method and limits. The small Python launcher's memory does not measure computation memory.
The next diagnostic must explain rejections without changing thresholds to obtain a desired result.

### English companion: read partial results carefully

The [English guide](LIRE-BILAN-PILOTE.md) provides a PowerShell exercise without FITS files.
Its fictional summary has eight records: three analysed, three partial, one missing copy and one unsupported stack.
Two distinct three-frame sessions respect the minimum required for temporal searches.
The state counts sum to eight, while `archive_fully_analysed` remains `False`.
If the file is missing, create the guide's example in a new `local/` folder first.
The abbreviated excerpt is a reading exercise and cannot be imported into the gallery.

A finished run can contain unavailable profiles. Failed registration can prevent point and diffuse searches while streak searches finish.
A disabled profile remains unevaluated even if an existing refusal diagnostic mentions it as unavailable.
Zero candidates therefore cannot establish no moving object. No candidate or GIF is invented to illustrate success.
The limited operational pilot does not complete T1's full-session milestone.
Real results remain private; monitoring records its method and limitations, including the difference between launcher and computation memory.

## 50. Track translation and code explanations

The work guide exists in [French](../BILINGUISME.md) and [English](BILINGUISME.md).
It defines a shared glossary and explains how to keep the same facts in both languages.
An inventory lists materials to review. Its presence does not mean translations are finished.

![Bilingual fictional diagram: inventory, context review, translation or comments, then verification of facts and limits](../images/schema-bilinguisme.svg)

**Read without the image.** The inventory creates a work list. Review precedes translation or comments.
Verification checks words, commands, units, results and limits.
An English file's presence does not prove it still matches French.
This diagram is an explanatory drawing, not a screenshot.

From PowerShell in the project folder:

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$output = Join-Path $projectRoot 'local\inventaire-tutoriel-01.json'
& $python .\examples\audit_bilingual_inventory.py --root $projectRoot --output $output
```

**Expected result.** A JSON file appears and counts are printed.
The number depends on the commit; it is not a quality score.
If output already exists, choose a new name. If Git or Python is missing, finish installation.
The guide explains reading the JSON and possible errors.

The script does not execute inventoried sources. It does not read FITS or binary-media contents.
An `FR:` or `EN:` marker helps locate an explanation; it does not guarantee a complete translation.
For future comments, compare instructions recognized by Python before and after.
Keep older hashes too: even a comment sentence changes a survey resume signature.
Older evidence is not rewritten. Work advances through published, verified batches.

### English companion: track translation and code explanations

The [English guide](BILINGUISME.md) defines shared terminology and the bilingual workflow.
Run the command above from the project folder with Python and Git installed.
It writes a new JSON inventory and prints counts tied to a commit, without executing sources or reading FITS/binary media.
If output already exists, choose a new name; if tools are missing, complete installation.

The diagram shows inventory, context review, translation or comments, then verification.
An English file or an `EN:` marker cannot prove translation quality or equivalence.
Future comments-only work compares Python instructions while preserving historical hashes and results.
A comment edit still changes survey resume signatures. Earlier evidence must remain intact.

## 51. Read explained code and preserve frozen engines

The review guide exists in [French](../REVUE-CODE-BILINGUE.md) and [English](REVUE-CODE-BILINGUE.md).
It explains comments, docstrings, Python structure and hashes before presenting checks.
A docstring is text associated with a module or function; some tools can display it.

![Bilingual fictional diagram: preserve sources, add explanations and compare instructions; hashes can change](../images/schema-revue-code-bilingue.svg)

**Read without the image.** Instructions can remain equal after explanations are added, but hashes change.
The version and registry correction are declared changes, checked separately.
This diagram is fictional; it represents no astronomical measurement.

The batch adds explanations across inventory, timing, WCS, search and report families.
Four historical sources also have hashes frozen in their recipes.
They remain exact. Their [bilingual reading copies](code-bilingue/README.md) can be read without execution or import.
Historical hashes are not replaced to make tests pass.

The guide also proposes an observation-free exercise for the private registry.
Version `0.17.0a2` refuses a fictional registry of the wrong type with a controlled message and code `1`.
The exercise creates a new folder under `local/` and does not modify the project's real registry.
If the version is older, finish updating before the exercise.

Guide tables give commands, expected results and error solutions.
Older resume can be refused with new hashes. Preserve its code and evidence, or choose new output.
Examples and tests remain a separate review area. The complete interface is not yet translated.

### English companion: read explanations and preserve frozen engines

The [English review guide](REVUE-CODE-BILINGUE.md) defines comments, docstrings, Python structure and hashes.
The fictional diagram shows preserved sources, added explanations and instruction comparison; hashes may still change.
The version and registry fix are intentional changes checked separately from comments.

Four historical runtime modules remain byte-identical because recipes freeze their hashes.
Their [bilingual reading copies](code-bilingue/README.md) must be read without execution or import.
Reference hashes are never replaced merely to make tests pass.

The guide's observation-free exercise creates a separate fictional registry under `local/`.
Version `0.17.0a2` rejects its wrong JSON type with a controlled message and exit code `1`.
Update first if an older version appears. The project's real registry remains unchanged.
Preserve exact earlier code and evidence for old checkpoints, or choose a new output folder.
Examples, tests and a fully translated interface remain separate work.

**Chapter 51 verification (translated from French).** Reproduction from `67ad1d1`: 1 079 passing tests. The three guide blocks work with the installed package in a new folder, without observations. Four warnings concern deliberately incomplete synthetic files.

**Chapter 51 verification.** Clean reproduction at `67ad1d1`: 1,079 tests pass. The three guide blocks work with the installed package in a new folder, without observations. The four warnings concern deliberately incomplete fictional files.

## 52. Choose the language of entry pages

**What you will learn.** Move from French to English, then return to the same guide.
A browser is enough. No observation or scientific command is needed.
The detailed guide exists in [French](../LIRE-EN-DEUX-LANGUES.md) and [English](LIRE-EN-DEUX-LANGUES.md).

![Bilingual explanatory diagram: two languages lead to the same commands and limits; pages still in French remain labelled](../images/schema-choix-langue.svg)

**Read without the image.** Selecting a language changes explanations. Commands, files and limits remain the same.
The diagram is an explanatory drawing, without a screenshot or real photograph.

1. Open [README.md (French)](../../README.md), the overview page.
2. Choose “English version” near the beginning.
3. Check that the opened page is called `README.en.md`.
4. Choose “Version française” to return.

**Expected result.** Both pages describe the same project. No file needs renaming.
If the link is missing, check the repository version. Keep older folders useful for reproduction.
The six translated entry pages cover overview, installation, contribution, governance, versions and licence notices.
The rest of the project is translated in batches. Software messages may still be French.

Open both installation pages side by side. Find a command and compare its exact text.
Do not translate options or file names. Explain the surrounding instructions in your own words.
Official licence text remains in COPYING; translated explanations do not replace it.
A plausible match remains a hypothesis in both languages.
This activity claims no child trial, scientific qualification or complete compliance.

### English companion: choose a language

The walkthrough is available in [English](LIRE-EN-DEUX-LANGUES.md).
Open the French overview, select “English version”, then use “Version française” to return.
Expected result: the page changes between `README.md` and `README.en.md`; no file needs renaming.
The diagram shows two languages leading to the same commands and limits. It is an explanatory drawing without observation data.

Six complete entry pages cover overview, installation, contributing, governance, versioning and licence notices.
Other guides and software messages may still be French. A missing language link can indicate an older repository copy.
Preserve exact earlier code and results when reproducing earlier experiments.
Compare a command in the two installation pages. Copy it exactly, then explain the surrounding instructions in your own words.
Official COPYING remains authoritative; translated explanations do not replace it.
A plausible match stays a hypothesis in both languages. This activity claims no child test, scientific qualification or complete accessibility conformity.

**Chapter 52 verification (translated from French).** From `999225e`, six pairs preserve their 21 code blocks and link/anchor targets. Cross-reviews are internal. No earlier scientific trial is rerun for this documentation batch.

**Chapter 52 verification.** At clean commit `999225e`, the six pairs preserve their 21 code blocks and valid local links/anchors. Cross-reviews are internal. Earlier scientific experiments are not replayed for this documentation batch.

## 53. Understand a preserved registration rejection

**What you will learn.** Read checks on an already recorded model, without repeating image analysis.
A registration model describes how to place one image in another's coordinate system.
The guide exists in [French](../DIAGNOSTIC-RECALAGE-ARCHIVES.md) and [English](DIAGNOSTIC-RECALAGE-ARCHIVES.md).
It proposes a small entirely invented report, without FITS or a USB drive.

![Bilingual explanatory diagram: six checks on the preserved model; one failed gate is enough for rejection, missing evidence stays unknown](../images/schema-portes-recalage.svg)

**Read without the image.** Already recorded numbers are compared with six fixed criteria.
A failed gate explains a numerical rejection. Missing information prevents that gate from being checked.
These findings do not automatically give the problem's physical cause.
The drawing and exercise are fictional; they represent no new observation.

Fitting stars calculate the model. Held-out check stars verify it.
Their count and distribution are distinct: ten nearby stars can leave much of the field unchecked.
A residual measures the difference between compared positions. Here, its unit is the native pixel.
The reference image's model is identity: it is already in its own coordinate system.
That identity does not measure absolute sky accuracy.

1. Create the small invented example described in the guide.
2. Run the diagnostic on its JSON reports, without opening an image.
3. Read each gate and the preserved verdict.
4. Compare the exercise's expected result and unknowns.

**Expected result.** The new summary explains recorded decisions. It replaces no older report.
A discrepancy between numbers and verdict remains flagged. It is not silently corrected.
One rejected model can block a whole window, even if other models in that window pass checks.
A window is a group of frames examined together; it is not necessarily a whole session.
The diagnostic creates no candidate and does not measure moving-object sensitivity.
If the output folder exists, choose a new name. Preserve older results.

### English companion: understand a stored registration refusal

The [English guide](DIAGNOSTIC-RECALAGE-ARCHIVES.md) uses invented JSON reports, without FITS or external devices.
Registration places an image in a reference image’s coordinates.
Training stars fit the model; held-out check stars evaluate it. Their count and spatial coverage are separate checks.
Residuals compare positions in native pixels. Reference identity is not an absolute sky-accuracy measurement.

The diagram shows six checks on stored metrics. A failed check explains a numerical refusal; missing evidence stays unknown.
Create the fictional example, run the report-only diagnostic, then compare gates and the stored verdict.
Expected result: a new report explains earlier decisions without replacing them or recomputing image measurements.
A contradiction remains visible. One refused model can block a whole window even when other models pass.
A window is a group of frames, not necessarily a complete session.
The diagram is explanatory and the exercise is fictional. No new candidate, moving-object sensitivity or physical cause is established.
Choose a new output name when a folder already exists. Keep earlier results.

**Chapter 53 verification (translated from French).** From `13260e5`, 109 synthetic tests pass. Four exact FR/EN blocks create the stated example and give code0. Application runtime sources remain unchanged. Dependencies were already prepared locally; their download is not repeated.

**Chapter 53 verification.** At clean commit `13260e5`, 109 synthetic tests pass. The four exact FR/EN blocks create the stated example and return exit0. Application runtime sources remain unchanged. Dependencies were already prepared locally; their download is not repeated.

## 54. Distinguish an unrequested search from a rejection

**What you will learn.** Read search states without overstating their scope.
The complete guide exists in [French](../PROFILS-NON-DEMANDES.md) and [English](PROFILS-NON-DEMANDES.md).
It creates three small synthetic arrays, without opening FITS files or observation media.
The intended prerelease is `0.17.0-alpha.3`, displayed as `0.17.0a3` by Python.

![Bilingual fictional diagram: same arrays without times; the disabled profile is unrequested, the enabled profile remains unavailable](../images/schema-profils-demandes.svg)

**Read without the image.** Two calls use identical arrays, without declared times.
The first leaves collective search disabled. The second requests it.
Their states become `not_requested` and `unavailable`, respectively.
Point and diffuse profiles remain unavailable; streak searching can finish.
These states prove neither presence nor absence of real objects. The drawing is a diagram, without a screenshot or observation.

A **profile** is a search with its rules. `shift_stack` shifts and adds images along a fixed list of motions.
A **prerequisite** is information or a step needed to continue.
In this exercise, times are missing: between-frame searches cannot proceed.
Streaks are searched in each image and follow their own conditions.

1. Create a new folder with the guide's first block.
2. Copy its small synthetic program with the second block.
3. Execute the third block and check code `0`.
4. Read both JSON files with the final block.

**Expected result.** Both windows remain `partial`, with zero candidates in this example.
The `shift_stack` profile is `not_requested` in `disabled.json` and `unavailable` in `enabled.json`.
The exercise's zero means its checks pass; it does not accept unavailable searches.
The program performs a small streak search on invented arrays, without registration or deep searching.
This exercise does not replace separate tests of rejected-registration branches.

The correction changes the state announced in early rejections. Calculations, thresholds, models and older candidates remain preserved.
Older outputs are not rewritten. Resume or hash comparisons can require a trial's exact older code.
If the folder exists, choose a new name. If the version differs, check the intended version before proceeding.
No new sensitivity result on a real object or child trial is claimed.

### English companion: unrequested and unavailable profiles

The [English guide](PROFILS-NON-DEMANDES.md) uses three computed arrays without FITS or observation devices.
It targets `0.17.0a3`. Two calls use the same fictional arrays without declared times.
The disabled collective profile stays `not_requested`; explicitly requesting it makes it `unavailable` because times are missing.
Point and diffuse profiles remain unavailable. Streak processing can finish under its separate rules.
The diagram is explanatory and contains no observation or screenshot.

Follow the four blocks to create a fresh folder, save the program, run it and read both JSON files.
Expected result: both windows stay `partial` with zero candidates in this example; the exercise returns exit0.
That exit code checks the fictional example, without accepting unavailable searches or measuring sensitivity.
The program does run a small streak search on generated arrays, without registration or deep search.
Separate tests cover registration refusals. Existing calculations, thresholds, models, candidates and historical reports are preserved.
A changed hash or checkpoint can require exact earlier code. Use a new folder if the output exists and check the intended version first.
No new real-object result or child-user test is claimed.

**Chapter 54 verification (translated from French).** From `6e47b4c`, 152 targeted tests and the guide's four exact blocks pass. The full suite on the same frozen sources has 1 213 passing tests; four warnings concern deliberately incomplete synthetic FITS files in rejection tests. The offline installed package reproduces both expected states. No new real trial.

**Chapter 54 verification.** At clean commit `6e47b4c`, 152 targeted tests and the four exact guide blocks pass. The full suite on the same frozen sources has 1,213 passing tests; four warnings concern incomplete fictional FITS rejection fixtures. The offline installed package reproduces both expected states. No new real-data trial.

## 55. Read recipes with French and English comments

**What you will learn.** Follow recipe steps with explanations in both languages.
A recipe is a program connecting several actions.
The [copy mapping table](code-bilingue/README.md) links eight preserved recipes to reading copies.
The detailed guide is in [French](../REVUE-CODE-BILINGUE.md#8-lire-huit-recettes-sans-les-changer) and [English](REVUE-CODE-BILINGUE.md#8-read-eight-recipes-without-changing-them).

![Bilingual fictional diagram: original stays exact, its copy explains steps, and a test compares instructions without executing the copy](../images/schema-recettes-commentees.svg)

**Read without the image.** The original retains its role in the application or older recipe.
The copy contains useful FR/EN explanations, with identical instructions.
A test compares parsed text without importing the copy. This is an explanatory drawing, without observations.

Open original and copy side by side. Start with the module's purpose, then read a function.
A function groups instructions under a name. Its comments explain units, checks, rejections and limits.
In `reproduce_series34.py`, find the branch calling `prepare` when the phase is `prepare`.
This activity is reading only; no FITS or download is needed.

Do not execute, import or replace originals with explained copies.
Run only original recipes under their documented instructions and authorizations.
The guide gives a test command: twelve pairs must pass, preserving hashes and instructions.
A difference must be explained. Keep the message without changing the reference hash.

The batch preserves application and recipe sources. The version remains `0.17.0-alpha.3`.
Other examples and tests remain to be reviewed and commented in batches.
Code comparison validates neither satellite identity, scientific method nor a child's understanding.

### English companion: read bilingual recipe explanations

The [English reading guide](REVUE-CODE-BILINGUE.md#8-read-eight-recipes-without-changing-them) links eight preserved recipes to annotated copies.
A recipe links several steps. Open original and reading copy side by side, then read the module purpose and one function.
Find the branch calling `prepare` when the selected phase is `prepare` in `reproduce_series34.py`.
This is a reading task without FITS or downloads. The diagram shows preserved originals, explained copies and a text-only instruction comparison.

Do not run, import or substitute the reading copies. Use original recipes within their documented instructions and authorisations.
The guide's test should pass twelve pairs by checking hashes and parsed instructions. Keep any failure message without replacing reference hashes.
Runtime sources stay intact and the application remains `0.17.0-alpha.3`.
Other examples and tests remain future review batches. Code comparison does not establish satellite identity, scientific validity or child comprehension.

**Chapter 55 verification (translated from French).** From `3572036`, twelve pairs pass. The guide's new exact command works with a new interpreter and pytest already available locally. All 72 link targets exist; 155 original sources stay intact and no copy is executed or imported.

**Chapter 55 verification.** At clean commit `3572036`, all twelve pairs pass. The new exact guide command works with a new interpreter and locally prepared pytest. All 72 link targets exist; the 155 original sources remain intact and no reading copy is executed or imported.

## 56. See which samples influence a calculation

**What you will learn.** Distinguish points selected to rank a hypothesis from points used in other calculations.
The guide exists in [French](../ECHANTILLONS-ORBITAUX.md) and [English](ECHANTILLONS-ORBITAUX.md).
It uses eleven arrays fixed before results, without images, catalogues or real orbits.

![Bilingual fictional diagram: points bracket entry and exit, while two neighbours influence direction at the central point](../images/schema-echantillons-orbitaux.svg)

**Read without the image.** Nine invented points carry indices 0 to 8.
Points 1 to 7 lie within the segment. Points 0 and 8 can bracket its entry or exit.
At point 4, direction depends on neighbours 3 and 5 in this example.
A point excluded from ranking can therefore still contribute elsewhere. The drawing is explanatory, without observations.

A **sample** here combines an invented time and position.
A **mask** selects some samples using yes/no values.
Declared error code, finite values, horizon and segment membership remain distinct conditions.
Being outside the segment is not automatically a numerical error.

1. Prepare the output variable with the guide's first block.
2. Run the small diagnostic with the second block.
3. Read cases, comparisons and contributions with the third block.

**Expected result.** Eleven cases are written into a new local folder.
A perturbed point can change a time bound; a perturbed neighbour can change direction.
Another perturbed point changes neither result. All three findings remain preserved.
Non-finite values are flagged and represented by `null` in JSON, with their locations.
Finite numerical results do not prove all calculation conditions are satisfied.

The diagnostic reruns an isolated interval function, with the same instructions as the original.
It runs neither an orbital recipe, SGP4 propagator nor image registration.
It selects no corrected mask and changes none of the three historical matches.
The guide cites primary NumPy technical documentation in UQAM-APA style.
Effects on real data remain unknown. This exercise validates no real object, clock or scientific result.

If output exists, choose a new name and keep previous evidence.
Historical sources and version `0.17.0-alpha.3` remain preserved.

### English companion: trace sample influence

The [English guide](ECHANTILLONS-ORBITAUX.md) uses eleven fixed invented cases without images, catalogues or real orbits.
Nine samples carry indices 0 through 8. Samples outside the segment can bracket entry or exit; neighbours 3 and 5 influence direction at sample 4 in this example.
The diagram shows these separate roles without observation data.

Follow three blocks to select a fresh output, run the mathematical diagnostic and read its report.
Expected result: eleven cases. A perturbed sample changes a time bound, a perturbed neighbour changes direction, and another perturbation changes neither.
All outcomes are retained. Nonfinite values are explicitly recorded and written as JSON null with their locations.
Finite numerical output does not establish that all calculation conditions hold.

Declared error, finite coordinates, horizon and segment membership remain separate conditions. Exclusion from ranking does not mean unusable for every purpose.
The isolated interval function retains the original instructions; no orbital recipe, SGP4 propagation or image registration runs.
No replacement mask, historical match, qualified clock or real scientific result is selected or confirmed.
The guide cites primary NumPy documentation in UQAM-APA style. Real-data impact remains unknown.
Preserve earlier outputs and sources; the application stays at `0.17.0-alpha.3`.

**Chapter 56 verification (translated from French).** From `112cea4`, 51 tests pass, including 39 new ones. Three exact blocks create 11 cases and two files identical to the first run. All 155 original sources remain intact; no astronomical input or orbital recipe is executed.

**Chapter 56 verification.** At clean commit `112cea4`, 51 tests pass, including 39 new tests. The three exact blocks create 11 cases and two files identical to the first run. All 155 original sources stay intact; no astronomical input or orbital recipe is executed.

## 57. Read project rules and journals in both languages

**What you will learn.** Find the same instructions, changes and hypotheses in French or English.
A translation changes explanations, not commands or trial results.
The entry pages already have language links. This group adds the rules and journals below.
The full tutorial and roadmap now have complete English mirrors. Dated reports retain their historical scope.

![Bilingual explanatory diagram: choosing a French or English page leads to the same commands and limits](../images/schema-choix-langue.svg)

**Read without the image.** Links let you choose a language and return to the French source.
File names, parameters, numbers and scientific limitations keep their meaning.
The drawing is explanatory; it contains no observation or screenshot.

| Your need | Français | English |
|---|---|---|
| Understand working rules | [AGENTS.md](../../AGENTS.md) | [AGENTS.en.md](../../AGENTS.en.md) |
| Read dated changes | [CHANGELOG.md](../../CHANGELOG.md) | [CHANGELOG.en.md](../../CHANGELOG.en.md) |
| Examine recorded hypotheses | [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md) | [JOURNAL-CANDIDATS.en.md](../../JOURNAL-CANDIDATS.en.md) |
| Write an accessible explanation | [French writing guide](../REDACTION-ACCESSIBLE.md) | [Writing guide](REDACTION-ACCESSIBLE.md) |

1. Open a French journal, then select its English link.
2. Find the same version number or candidate identifier.
3. Compare the results and their limits, without running an old command.
4. Return to French with the language link.

**Expected result.** The language changes; an unknown result or plausible match keeps that status.
A **version** names a software delivery. A **commit** identifies a recorded project state.
Older chapters and journals describe the trials of their versions and commits.
Their translation does not mean every earlier workflow was rerun on the current version.
To reproduce a historical trial, keep its exact code and documented inputs.

The AGENTS mirror helps you read the rules; it adds no authorisation.
Maintainer instructions and the operational source continue to apply.
Writing references retain their consultation dates and the school-programme versions distinguished in the source.
Translation does not establish a new standards audit or a comprehension test with children.

If a link is missing from an older copy, check its commit and consult the current published workflow.
Keep that older copy if it is needed to reproduce a trial.
Commands and some text embedded in figures may remain French; their English explanations accompany the workflow.

### English companion: read project rules and journals

Four complete mirrors cover [working rules](../../AGENTS.en.md), [dated changes](../../CHANGELOG.en.md), [candidate records](../../JOURNAL-CANDIDATS.en.md) and [accessible writing](REDACTION-ACCESSIBLE.md).
The full tutorial and roadmap now have complete English mirrors. Dated reports retain their historical scope.
The explanatory diagram shows language choices leading to the same commands and limits; it contains no observation or screenshot.

Open a French journal, select its English link, then compare the same version or candidate identifier and its limitations.
Expected result: the language changes while unknown results and plausible matches retain their status.
Versions name software deliveries; commits identify recorded project states. Historical chapters retain their original evidence and code requirements.
Translation does not mean every earlier workflow was rerun on the current application.
Preserve exact code and documented inputs when reproducing an older trial.

The English AGENTS mirror adds no authorisation. Maintainer instructions and the operational source continue to apply.
Writing references retain their consultation dates and distinctions between school-programme versions.
No new standards audit or child comprehension test is claimed.
A missing link may indicate an older checkout. Preserve it when needed for earlier experiments and consult the published current path separately.
Commands and text embedded in some figures may remain French; accompanying explanations are translated.

## 58. Choose a pathway and read examples in both languages

**What you will learn.** Choose the right guide, change language and compare a recipe with its explained copy.
A **recipe** is a program that chains steps together. A **reading copy** adds explanations to the same instructions.
You need a browser or editor to read. Each pathway explains installation.

![Bilingual explanatory diagram: French and English pages lead to the same commands and limits](../images/schema-choix-langue.svg)

**Read without the image.** Two language paths lead to the same steps and expected results.
The drawing is explanatory; it shows no observation or screenshot.
Words change language. File names and commands keep their spelling.

| Your goal | Français | English |
|---|---|---|
| Rebuild the application and try its available modules with a synthetic sky | [French beginner pathway](../DEMARRER-DE-ZERO.md) | [Beginner pathway](DEMARRER-DE-ZERO.md) |
| Reproduce the study of sixteen public photos and three plausible associations | [French satellite reproduction](../REPRODUIRE-SATELLITES.md) | [Satellite reproduction](REPRODUIRE-SATELLITES.md) |
| Understand code instructions and precautions | [French explained copies](../code-bilingue/README.md) | [Reading copies](code-bilingue/README.md) |

1. Choose a table row that matches your goal.
2. Open its guide in your preferred language.
3. Read the required tools and expected result before a command.
4. Keep the guide’s version number and limitations.
5. Use the language link to compare a difficult explanation.

**Expected result.** You find the same steps, images and limits in the other language.
Older evidence keeps its date. Its translation does not mean every historical command was rerun today.
Some figure labels remain French; their English descriptions convey the same meaning.

### Read a recipe without running its calculation

The copy table contains four engines and sixteen explained examples, making twenty pairs.
Eight new examples explain pixels, result tables and checks of provenance or budgets, among other topics.
Originals remain the files used for authorised calculations. Copies are intended for reading.

1. Open [the correspondence table](code-bilingue/README.md).
2. Choose `check_archive_load_budget.py` among the new examples.
3. Open its original and reading copy side by side.
4. Read the French comment, then the English comment for the same check.
5. Find the difference between an estimated budget and memory actually used.

**Small check.** Does an estimated budget prove the computer’s peak memory use? Answer: no.
The comment explains what the check measures and what it leaves unknown.
The same caution applies to the three satellite associations: they remain plausible, without confirmed identities.

After installation, the following check compares files. It does not run copies or astronomical recipes.
From the project’s main folder:

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Expected result.** All twenty pairs pass the hash and written-instruction check.
A **hash** is a code calculated from the file’s bytes.
The **AST** comparison reads the structure of Python instructions after removing explanatory docstrings.
It protects their written fidelity; it does not establish scientific validity.
If a check fails, preserve the message and verify the commit. Do not change a hash to hide a difference.

Other guides, the interface and graphic labels continue as separate tasks.
The aim from age 10 remains educational; no comprehension test with children is claimed.

**Chapter 58 verification.** From clean commit `090d04b`, all twenty pairs pass in 0.31 s through the exact block above. Prepared dependencies are reused; this check does not qualify a fresh installation. All 157 existing sources remain intact. No old astronomical calculation or reading copy executed.

## 59. Observe a measurement without changing the recipe

**What you will learn.** Distinguish a finite coordinate, a usable signal and calculation status.
A **finite value** is neither infinite nor `NaN`. Its presence does not prove a measurement is correct.
An **optimizer** searches for parameters for a numerical criterion. Its status describes how that search ended.

![Bilingual conceptual diagram: an isolated historical function receives four invented arrays; the diagnostic preserves noise, values, statuses and limits](../images/schema-mesure-ligne.svg)

**Read without the image.** Historical instructions remain intact.
Three cases use actual numerical calculations on synthetic arrays. A fourth imposes only an optimizer response.
The miniatures are explanatory drawings, with no real photograph or screenshot.

1. Open [the robustness guide](ROBUSTESSE-MESURE-LIGNE.md) and read its new terms.
2. Find the four fixed cases and their formula before calculation.
3. Keep warnings and negative results in the notebook.
4. Compare coordinates, signals and status separately.

In PowerShell, from the project copy with its tools prepared, choose a new output:

```powershell
.\.venv\Scripts\python.exe examples/diagnose_line_measurement.py --output local/mesure-ligne-tutoriel-01
$LASTEXITCODE
```

**Expected result.** Code 0 means all four cases are recorded in `diagnostic.json` and `summary.csv`.
The guide provides reading commands and possible errors. If the folder exists, keep the trial and choose a new name.

In this synthetic record, all four results have finite endpoints.
Yet the zero and `NaN` cases contain non-finite signals; historical strict JSON writing refuses them.
Diagnostic output describes them with `null`, their paths and their type. `null` does not mean zero.
The controlled case returns finite numbers with `success=False`, but does not call Powell.
It shows a simulated response, not an actual Powell failure producing those numbers.

**Small check.** Is a finite coordinate enough to declare a measurement valid? Answer: no; also read signals and status.
The ten non-finite measurement fields differ from the eleven non-finite values in the complete record, which includes `fun`.
Nominal-case numbers remain synthetic and measure no instrumental accuracy.

These arrays lie outside the manifest of sixteen public FITS files. No defect in those photos or the three associations is established.
Historical sources and calculations remain preserved; no noise or convergence fix is applied.
The guide distinguishes consulted SciPy manual **1.18.0** from executed library **1.18.1**, with UQAM-APA references.

**Chapter 59 verification.** From clean commit `f09865b`, 44 targeted tests pass. The guide’s three blocks and this chapter’s block produce two JSON/CSV pairs identical to the first trial. All 157 earlier sources and twenty reading copies stay exact. Prepared dependencies reused; no fresh installation or real observation qualified.

## 60. Review the calculation of four previously published streaks

**What you will learn.** Read noise, status and measurement numbers from a guided calculation on authorised local copies.
This check uses the four previously selected streaks. It searches for no new object.
The [complete guide](CONTROLE-MESURES-PUBLIEES.md) explains tools, expected files and possible errors.

![Historical real S03-08 illustration: excerpt alone, then earlier measurement and prediction; the new check does not produce this figure](../images/satellites/S03-08-comparison.png)

**Read without the image.** The previously published figure shows a streak and an earlier calculation overlay.
It helps you recognise the frame. It does not show the new optimizer status.
The three associations remain plausible; `S04-01` stays doubtful and unidentified.

1. Find the fixed selection: `S03-03`, `S03-08`, `S04-01`, `S04-04`.
2. Keep the exact initial points, even when they extend outside the frame.
3. Check the tools and resources described in the guide.
4. Choose a new output beneath `local/`.

From PowerShell in the project copy, after these checks:

```powershell
.\.venv\Scripts\python.exe examples/audit_published_line_measurements.py --output local/controle-mesures-tutoriel-01
$LASTEXITCODE
```

**Expected structure.** The program writes `audit.json`, `summary.csv` and `resources.json` locally.
Code 0 means the report is written; it confirms neither convergence nor identity.
The guide shows how to read identifiers and limits, without announcing new real results in public documentation.

A **hash** is a code calculated from a file. Before/after reading hashes help check its contents.
The program verifies all four sources before pixels and keeps only one image in memory at a time.
The loading budget is an estimate, separate from actual peak memory.
Reading preserves Astropy’s native decoding; no image, time, star or earlier measurement is corrected.

In a record, `all_numeric_finite` concerns the fields of `historical_result`.
Read optimizer status alongside its message and the other signals.
**Small check.** Does successful termination identify a satellite? Answer: no; it describes only numerical calculation.

New real reports and counts stay private under `local/`. Do not copy them to GitHub.
After a stop, save the message yourself in a private log; no automatic stop log is promised.
The other twelve frames, private archives, USB and astronomical services stay outside this check.
This pathway qualifies neither the clock, astrometry nor photometry.

**Chapter 60 verification.** At clean commit `a8f3569`, all 80 targeted synthetic tests pass in 4.31 s. The four published blocks run; numerical reports and CSV files match the first trial, without publishing their values. All 179 earlier Python files, the figure and selected sources are preserved. Prepared dependencies reused; no fresh installation, instrumental accuracy or identity qualified.

## 61. Understand the rules and read a synthetic workshop

**What you will learn.** Find a data rule, choose its language, then read the program that builds its example.
A **contract** describes what a tool accepts, produces and refuses. Here this word does not mean a document to sign.
A **frame** is an image taken during an exposure. **Synthetic data** are invented for an exercise.

![Bilingual diagram: preserve the original program, read its explained copy, then compare instructions without running it](../images/schema-recettes-commentees.svg)

**Read without the image.** The first box represents preserved code. The second gives explanations in both languages.
The last box represents a fidelity check. This is an explanatory diagram, without a photograph or screenshot.

1. Open the [guide selection](LIRE-EN-DEUX-LANGUES.md#6-read-the-data-rules).
2. Choose “Inventory” and read the expected products. An inventory is a list of files and their information.
3. Open the English mirror. Find `time_validated`: a list of dates does not qualify the clock.
4. Open the [explained-code table](code-bilingue/README.md) and choose `make_demo.py`.
5. Read the explanation of `make_demo`, then find `shutil.copyfile`. This instruction makes an exact duplicate for the exercise.
6. Read `make_workset_demo.py` as text: its selection refers to three synthetic images. Do not run the explained copy.

**Expected reading result.** You distinguish a tool contract, an invented example and a real observation.
The eight explained workshops cover inventory, sessions, work copies, WCS, astrometry, registration, reference comparison and dates.
**WCS** relates pixels to celestial coordinates. **Astrometry** measures positions in the sky.
**Registration** finds how to align images. An image built for learning does not prove accuracy on the sky.

From the main folder after preparing the tools, this check reads Python files without importing the copies:

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Expected result.** All 28 pairs pass. A **hash** is a code computed from a file’s bytes.
The **AST** represents instructions parsed by Python. The check ignores explanatory docstrings when comparing those instructions.
It checks their written fidelity; it proves neither scientific results nor that a reading copy can be run.
If a check fails, keep the message and check the commit used. Do not change hashes to conceal a difference.

**Short check.** In the timing workshop, is `TIMESYS='UTC'` a measurement of clock accuracy? Answer: no, it is a synthetic declaration.
Qualification requires independent evidence; the [time rules](CONTRAT-PREUVES-TEMPS.md) explain this distinction.
Earlier workshops are not rerun for this translation. Archives, USB and external catalogues are not consulted.
The age 10 goal guides these explanations; no comprehension trial with a child is claimed.

**Chapter 61 verification.** From clean commit `3980a3d`, the exact block above gives 28 tests passed in 0.40 s. All 181 earlier Python files and 128 media are preserved; 22 document pairs and 1249 links/anchors are checked. Prepared dependencies reused, without fresh-installation qualification. No astronomical workshop or explained copy executed.

## 62. Read a detection trial and check its limits

**What you will learn.** Find a guide in the right language, distinguish a synthetic trial from an observation and read its workshop comments.
An **injection** is a signal deliberately added to an image to check recovery.
A **control** provides a comparison. Here a **false candidate** is a detection that does not match the invented moving target.

![Earlier wholly synthetic figure: every condition recovers five moving targets, but two conditions also produce many false candidates](../images/limites-detecteur-geometrie.png)

**Read without the image.** This batch 12 chart describes the earlier prototype on generated images, without registration.
The five nonaligned conditions deliberately exceed its input assumption. This is not a new Seestar test.
The table restates both panels; each condition contains five sequences:

| Earlier synthetic condition | Moving targets recovered | False candidates |
|---|---:|---:|
| Aligned images | 5/5 | 0 |
| Drift 0.05 pixel/s | 5/5 | 0 |
| Drift 0.15 pixel/s | 5/5 | 200 |
| Rotation 0.5 degree | 5/5 | 0 |
| Rotation 2 degrees | 5/5 | 0 |
| Drift 0.15 pixel/s and rotation 2 degrees | 5/5 | 194 |

**Drift** shifts the whole field; **rotation** turns it.
Recovering moving targets therefore does not prevent stars from also being proposed as false moving targets.
Zeros in this table prove no general tolerance to rotation. The [complete guide](LIMITES-DETECTEUR.md) gives the protocol and limits.

1. Open the [method and rights selection](LIRE-EN-DEUX-LANGUES.md#7-read-trials-and-rights).
2. Choose detector limits. Read scope before results and compare with its English mirror.
3. Find “synthetic”, “refused” or “unvalidated”. Keep the same qualification in both languages.
4. Open the [explained-code table](code-bilingue/README.md), then `make_moving_demo.py`.
5. Read how the `control` and `missing` cases are built. These are invented choices, not observed objects.
6. For a real illustration, read its licence notice before reuse. Authorisation for sixteen specific FITS files does not publish every archive.

![Bilingual diagram: preserve the original and read its explained copy before comparing instructions](../images/schema-recettes-commentees.svg)

**Read without the image.** Comments help explain choices. A check then compares instructions without running the explained copy.
A **docstring** is explanatory text at the start of a Python module or function.
Reading copies keep links to originals. They replace neither programs nor their instructions.

After preparing the tools, from the main folder:

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Expected result.** All 36 pairs pass hash and instruction-structure comparison, after removing explanatory docstrings.
This check reruns neither historical figures nor astronomical searches.
If it fails, keep the message and check the commit. Do not replace a hash to conceal the error.

**Short check.** Does recovering 5/5 objects guarantee no false candidate? Answer: no; read both columns.
Guides and comments remain work in progress. Translation certifies neither child comprehension nor instrumental qualification.

**Chapter 62 verification.** From clean commit `f9a1af2`, the exact block gives 36 tests passed in 0.50 s. All 35 document pairs, 1697 links/anchors, 189 earlier Python files and 128 media are checked. Prepared dependencies reused; no fresh installation qualified. All 58 blocks in the 27 mirrors are compared without running their recipes or recalculating the historical figure.

## 63. Read the syntheses and choose a contribution template

**What you will learn.** Find the remaining synthesis mirrors and choose the language of a message prepared for GitHub.
An **issue** is a tracking message describing a problem or objective.
A **PR** proposes changes for review before integration into the project.
A **template** provides sections to fill in. Its presence approves no scientific result.

![Bilingual choice diagram: open the French or English page, then follow the same rules and commands](../images/schema-choix-langue.svg)

**Read without the image.** Two paths lead to the same information. A language link lets you move between them.
This existing diagram is an explanatory drawing; it is not a screenshot of GitHub forms.

| Need | Français | English |
|---|---|---|
| Find a source and its status | [Sources](../SOURCES.md) | [Sources](SOURCES.md) |
| Read historical planning | [Dossier de lancement](../DOSSIER-LANCEMENT.md) | [Launch dossier](DOSSIER-LANCEMENT.md) |
| Understand criteria and dated trials | [Validation pilote](../VALIDATION-PILOTE.md) | [Pilot validation](VALIDATION-PILOTE.md) |
| Prepare a report | [Modèle de problème](../../.github/ISSUE_TEMPLATE/bug.md) | [Problem template](../../.github/ISSUE_TEMPLATE/bug.en.md) |
| Prepare an objective | [Modèle de proposition](../../.github/ISSUE_TEMPLATE/proposition.md) | [Proposal template](../../.github/ISSUE_TEMPLATE/proposition.en.md) |
| Prepare a contribution | [Modèle de PR](../../.github/pull_request_template.md) | [PR companion](../../.github/pull_request_template.en.md) |

1. Open the launch dossier. Read its date before earlier versions and proposed milestones.
2. Open its English mirror. Find the same dated result and limitation.
3. Read both problem templates as files, without submitting an issue for this exercise.
4. Find “expected result” and “observed result”. These describe different things.
5. For a future contribution, open the English PR companion and copy its sections if you want to write in English.
6. Fill fields with a synthetic example and checks actually performed. Keep every unknown explicit.

**Expected result.** You know where to read the three syntheses and prepare three contribution types in either language.
The names of the two English issue templates distinguish them in GitHub’s chooser after merge into the default branch.
This project keeps the French PR template as default; the English companion is text to copy manually.
These placement and selection rules are described in [official GitHub documentation](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates).
The [official PR-template guide](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) also describes other selection mechanisms; this exercise does not implement them.

The following check preserves explained code copies without importing them. From the main folder after preparing the tools:

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Expected result.** All 36 pairs pass. This check creates no issue and executes no astronomical recipe.
If it fails, keep the message and check the commit used, without replacing hashes.
If a language link is missing, check your copy’s version. Template links target their merged versions on public branch `main`.
Review boxes are checked only after the stated check. They certify neither discovery nor instrumental accuracy.

The earlier “outputs outside the repository” instruction belongs to historical planning. Some current commands, such as `gar register`, require output beneath `local/` within the project copy, excluded from Git-tracked files. Follow the [command contract](CONTRAT-RECALAGE.md); do not move archives or change guards to satisfy an earlier sentence.

**Short check.** May you write “tested” for a command that was only translated? Answer: no; you must have run it and preserved its result.
Attach no secret or personal archive. Authorised public datasets keep their scope; their licence does not publish other observations.
The [bilingual status](BILINGUISME.md) separates translated paths from interface, scripts, manuscript and graphic labels still to examine.

Operating references consulted on 2 December 2026, without an issue-submission trial:

- GitHub. (n.d.). *About issue and pull request templates*. Retrieved 2 December 2026, from the [official template guide](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates).
- GitHub. (n.d.). *Creating a pull request template for your repository*. Retrieved 2 December 2026, from the [official creation guide](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository).

**Chapter 63 verification.** From clean commit `aabe06b`, the exact block gives 36 tests passed in 0.48 s. All 13 document pairs, 1519 links/anchors, 197 Python files and 128 media are checked. Templates have four distinct choice names, with fields and checkboxes preserved. The inventory finds 76 Markdown sources with mirror paths; this certifies no wholly bilingual software. Prepared dependencies reused; no fresh installation qualified, astronomical recipe or issue-submission interface tested.

## 64. Observe a complete session before measuring a moving object

**What you will learn.** Check that a session is complete in its list, choose eight epochs before images and retain difficult views.
An **epoch** here is a frame selected in chronological order. A **condensation** is a brighter area within a diffuse shape; its apparent centre is not necessarily a resolved solid nucleus.

![Synthetic bilingual diagram: reconcile 24 frames, freeze eight indices, then retain views and refusals in a fixed sheet and GIF](../images/schema-seance-complete.svg)

**Read without the image.** The drawing uses 24 invented frames. Frames 1, 4, 8, 11, 14, 17, 21 and 24 are chosen beforehand.
The first defines the reference. The seven others receive strict registration checks; a refusal keeps its place.
The fixed sheet contains the same epochs as the GIF. This diagram shows no private observation.

1. Read the [complete observation guide](OBSERVER-SEANCE-COMPLETE.md) after preparing the tools.
2. Distinguish inventory, copies and source label: the label is text, never access to an archive drive.
3. Create a wholly synthetic session in a new folder.
4. Inspect its eight epochs and open the first view, then the sheet.
5. Read refusals, hashes and checks before watching the animation.

From PowerShell in the project:

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --make-demo local/seance-tutoriel-64
$LASTEXITCODE
```

Then, using these invented images only:

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --inventory local/seance-tutoriel-64/inventory.json --workset local/seance-tutoriel-64/workset.json --source-root-label Z:/fictional-archive --output local/seance-tutoriel-64-observation
$LASTEXITCODE
```

**Expected result.** Codes are 0 for the described exercise. `observation.json` and `epochs.csv` preserve states and provenance.
Media are `first.png`, `contact-sheet.png` and `comparison.gif`. The GIF uses eight 600 ms views, an artificial cadence, with a shared palette and fixed contrast.
The guide explains code 1 (refused input/output) and code 2 (partial report). Choose a new name if output exists; preserve the earlier trial.

The checkout, its versions and inputs are identified by hashes. Resource reserves are checked before pixels.
The aligned view is interpolated for display only. Future measurement will use native pixels and separate checks.
An identity reference does not check registration against itself. A refused model does not become a motion measurement.

**Short check.** Does an eight-view animation suffice to declare a validated natural positive control? Answer: no.
Fields `motion_measured`, `automatic_search_run` and `natural_positive_validated` remain `false` in this stage.
Completeness is relative to the supplied inventory, not all physically acquired observations. New real counts and media stay private.


**S1 batch checks.** Plan `7450b90`, supplement `af83be7` and checkpoint `9f95309` are published. A clean copy of commit `16cf48c` reproduces the exercises with prepared dependencies. All 184 targeted tests pass, including 58 new wholly synthetic cases. The two guide commands and two chapter 64 commands return code 0; the textual index formula is checked separately. The three media files from both exercises have identical hashes. The 196 older Python files remain exact; only the version number changes in the older `__init__.py`. The diagram is reviewed after rendering. A Windows refusal on pytest temporary paths is preserved; the retry uses a private directory-creation fixture without editing public tests. These internal checks qualify neither a fresh Windows installation, complete accessibility, beginner comprehension, clock nor real moving-object recovery. The private folder preserves local execution and limits. GitHub review and integration remain to be checked before closing TS1-07; T1 is unfinished.


## 65. Assess a reference without measuring its motion yet

**What you will learn.** Read one frame, recognise a refused aperture and distinguish prepared references from a checked model.
An **aperture** is a disc of pixels. An **annulus** is a circular band around the same supplied centre.
A pixel **saturated under the rule** reaches 65000 ADU here; an ADU is a decoded-image numerical value.
These numbers do not establish calibrated brightness.

![Wholly synthetic example: eight stars, F and C letters for future roles, an exclusion circle and a triangle without a fitted model](../images/exemple-reference-guidee.png)

**Read without the image.** Stars and stationary condensation are invented.
The circle comes from the plan. Three F points and two C points prepare distinct roles; nothing is fitted yet.
Letters supplement colours. This calculated rendering is neither a screenshot, real observation nor discovery.

1. Read the [guided-reference guide](EXAMINER-REFERENCE-GUIDEE.md) after preparing tools.
2. Create a synthetic set under a new name.
3. Check that its code is `0`.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --make-demo local/reference-tutoriel-65
$LASTEXITCODE
```

1. Assess this copy using its plan.
2. Read states before interpreting images.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --plan local/reference-tutoriel-65/plan.json --output local/reference-tutoriel-65-diagnostic
$LASTEXITCODE
```

**Expected result.** The code is `0` for this exercise. The report retains hashes and refusals.
Products are `reference.json`, `stars.csv`, `apertures.csv`, `reference.png` and `apertures.png`.
The first view annotates references; the second shows six apertures and the background annulus.
The guide explains each field, radii, resource reserves and errors.

An assessment can be complete despite saturated apertures or too few references.
A background accepted by its rules can still contain a tail or gradient.
A region outside the triangle requires future extrapolation; the program retains that flag.
Historical engines and thresholds stay unchanged. This batch calculates neither condensation centre, motion nor identity.
New real data and counts stay private.

**Short check.** Can `prepared_for_guided_stellar_fit` alone establish a successful model? Answer: no.
Points are prepared; fitting and independent controls remain to be done.

**Software check.** All 129 S1/S2A tests pass together from clean code `4ac1f1e`, including 71 new synthetic cases.
The 198 older Python files remain exact; only the version number changes in the older `__init__.py`.
The prepared environment is reused, without qualifying a fresh Windows installation, child comprehension or natural-positive recovery.

## 66. Build the same manual in four formats

**Goal.** Edit an explanation once, then find it in all four editions of the manual.
**DITA sources** are structured texts that tools read before they make documents.
A **map** is their organised list. The manual has one French map and one English map.
This chapter covers the twelve-command manual; the complete tutorial remains a separate document.

### Prepare and build

1. Open the [manual guide](MANUEL-CLI.md#3-prepare-publishing-tools-if-needed).
2. Prepare the listed tools and their local configuration.
3. Open PowerShell at the root of your project copy.
4. If the following destination does not exist, run this command.

```powershell
powershell -File .\scripts\build-cli-manual.ps1 -Output .\local\manuals-man4-01
$LASTEXITCODE
```

**Expected result.** Code `0` means that all four formats were generated in both languages.
The `publication.json` report retains their states and file hashes.
A hash helps check that a file's bytes have not changed.
If a step fails, the final code is nonzero. Keep partial results and read the logs.
If the destination already exists, choose another name; do not erase the previous trial.

### Find the results

| Format | French, below the destination | English, below the destination |
|---|---|---|
| Printable PDF | `fr/pdf/manual.pdf` | `en/pdf/manual.pdf` |
| Offline HTML | `fr/html/index.html` | `en/html/index.html` |
| Man pages for a compatible reader | `fr/man/man1/gar.1` and twelve command pages | `en/man/man1/gar.1` and twelve command pages |
| GNU Info for a terminal | `fr/info/gar.info` | `en/info/gar.info` |

The `.texi` file is a generated intermediate for GNU Info. It is not a LaTeX source to maintain.
DITA-OT produces the PDF with Apache FOP. No LaTeX tool is required for this manual.
The scientific article retains its separate LaTeX workflow.

![Actual preview of page 5 in the generated English manual, with the complete diagram and its description](../images/apercu-manuel-dita-en.png)

**Read without the image.** DITA topics pass validation, then supply PDF, HTML, man and Info.
Each product then needs a reading check. The complete Markdown tutorial stays separate.
This image is a rendering of the actual PDF page, with no astronomical observation.

### Make a correction

1. Open the relevant topic under `docs/dita/fr/`.
2. Revise its mirror under `docs/dita/en/` with the same facts and commands.
3. If a figure changes, preserve its caption, alternative text and description.
4. Rebuild in a new destination.
5. Open both editions and check the correction in each format.

Do not edit generated products by hand. The guide explains prerequisites, styles and possible errors.
Project writing rules still apply: plain language, short steps, defined terms and described images.

### Understand what was checked

The delivery uses 56 XML documents, checked separately for syntax and against official DITA 1.3 XSDs.
All 41 publisher tests pass; a separate scenario genuinely executed the twelve commands on synthetic workshops.
Both PDFs contain 33 pages, a table of contents, 28 bookmarks and embedded fonts.
Pages were rendered for inspection; commands and accented characters were also checked.
HTML was opened offline at an emulated width of 390 pixels, with keyboard navigation.
All 26 man pages were rendered; 14 retain line-adjustment warnings for long links.
GNU Info allowed a menu and then an internal cross-reference to be followed in each language.

PDF link destinations were checked in their structure.
Clicking inside the PDF remains to be checked: the reader interaction tool was unavailable.
PDF running headers can name the next topic while a page continues the previous one; also read the content headings.
The [detailed matrix](../manual-cli/VERIFICATION.en.md) separates completed and open checks.
No child trial, complete WCAG audit, formal ISO review or PDF/UA compliance is claimed.

## 67. Measure a synthetic profile and check its stars

**Goal.** Follow an invented light distribution in eight frames, with three training stars and two control stars.
A **profile** is a mathematical shape that describes light.
Its centre is not automatically the physical nucleus of a comet.
The [complete guided-profile guide](MESURER-PROFIL-GUIDE.md) explains terms, criteria and errors.

### Prepare tools

Prepare the environment according to the [installation guide](../../INSTALL.en.md), then open PowerShell at the project root.
The following names must be new under `local/`; retain previous trials.
If you already completed the guide, retain its outputs and choose new consistent names for another trial.
[Disk and memory reserves](MESURER-PROFIL-GUIDE.md#2-prepare-tools-and-outputs) remain mandatory.

### Run four steps

1. Make eight fully synthetic frames.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-demo local/profil-guide-demo
$LASTEXITCODE
```

**Expected result.** Code `0`, eight invented FITS files and their plans.
Answers remain separate in `truth.json`; measurement does not read them.

2. Prepare catalogues and views.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --prepare local/profil-guide-demo/prepare-plan.json --output local/profil-guide-preparation
$LASTEXITCODE
```

**Observed result in this exercise.** Code `0`, `preparation.json`, `points.csv` and eight views.
Indices `D0`, `D1` and onwards are catalogue ranks, not stellar identities.
The same rank can designate different stars in different frames.

3. Seal synthetic choices before fitting.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-measurement-plan local/profil-guide-preparation/preparation.json --guidance local/profil-guide-demo/demo-guidance.json --output local/profil-guide-plan.json
$LASTEXITCODE
```

**Observed result.** Code `0` and new plan `local/profil-guide-plan.json`.
Each epoch has three `F` stars, two distinct `C` stars and a guided region.
The helper uses neither centre answers nor fit residuals to choose these indices.
It is restricted to synthetic data and refuses real observations.

4. Measure profiles with the sealed plan.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --measure local/profil-guide-plan.json --output local/profil-guide-mesure
$LASTEXITCODE
```

**Observed result.** Code `0`, `measurement.json` and CSV files for profiles, stars and displacements.
In this specific exercise, eight profiles and eight stellar checks are admitted.
Code `0` means that processing completed; it does not prove physical motion.

### Read the report before animation

5. Display report states.

```powershell
$bilan = Get-Content .\local\profil-guide-mesure\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, measurement_complete, all_inputs_unchanged, all_generated_products_invalidated, relative_profile_displacement_available, physical_nucleus_measured, motion_validated, natural_positive_validated
$bilan.summary.trend | Select-Object epochs, span_declared_seconds, slope_pixels_per_declared_second, conditional_ols_standard_error_pixels_per_declared_second
```

**Expected result.** `status` is `complete`; inputs are unchanged and no product is invalidated.
The trend uses eight epochs over 420 declared seconds.
`motion_validated`, `physical_nucleus_measured` and `natural_positive_validated` remain `false`.

![Plot calculated from fully invented images: eight centres E0 to E7 move upwards and rightwards in the stellar frame](../images/profil-guide-exemple-deplacement.png)

**Read without the image.** The last relative displacement is about `(+3.973, −2.027)` native pixels.
`x` increases rightwards; `y` increases downwards, so its negative change indicates upwards.
This image renders an actual executed synthetic pathway, not a screenshot or astronomical discovery.
The guide details slopes and formal errors; the physical error budget remains incomplete.

If `all_generated_products_invalidated` is `true`, retain all CSV, PNG and GIF files as evidence, without admitted interpretation.
JSON then disables displacements and trend; previously written files do not become reliable.
Even with invalidation `false`, read profile and control refusals.
Code `2` without a new report can also mean a syntax error; read the `usage:` message.

### Understand the added code

| File | Role to find in the code |
|---|---|
| [guided_profile_math.py](../../examples/guided_profile_math.py) | Average blocks, mask saturation, fit profiles and compare positions |
| [measure_guided_profile.py](../../examples/measure_guided_profile.py) | Check plans, copies, resources and hashes; prepare choices and write products |
| [validate_guided_profile.py](../../examples/validate_guided_profile.py) | Build distinct synthetic cases and then compare estimates with answers |

A 2×2 pixel average does not make a colour image.
The primary calculation and six comparisons remain present; the program does not keep only a favourable result.
`C` stars do not refit the model built with `F` stars.
The same five stars must be found; five arbitrary points are insufficient.
If a correspondence is missing, retain the refusal and stop this pathway without replacing that star.
An incomplete plan can be refused before pixels, without any profile fitting being attempted.
Historical engines and thresholds remain intact.

**Short check.** Does an available trend prove displacement of a physical nucleus? Answer: no.
The light distribution can change and not all shared errors are included.
This pathway was run from clean export `dc478a0`, reusing prepared dependencies, on 13 December 2026.
It establishes neither a fresh Windows installation, child trial, complete WCAG audit nor validated natural positive control.

## 68. Describe a reference without inventing its centre

**Goal.** Examine numbers around chosen positions, even if a position is absent or touches an edge.
The [reference guide](EXAMINER-REPERES-GUIDES.md) explains terms, supports, counts and errors.
This chapter describes an entirely synthetic workshop, without Seestar observations or USB access.
Prepare tools with the [beginner pathway](DEMARRER-DE-ZERO.md).

Imagine a square of graph paper that extends beyond a table.
Squares outside the table do not become squares containing zero.
The diagnostic keeps expected squares, present squares and reasons for absence separate.
It searches for no new star, measures no centre and calculates no displacement.

### Build the workshop and describe its choices

Open PowerShell in the project folder.
If output folders exist, retain that trial and choose new names in the commands.

1. Create the eight synthetic frames and their plan.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-guides-demo
$LASTEXITCODE
```

**Check.** The folder contains `inputs/`, `preparation/` and `plan.json`.
Synthetic preparation uses the historical detector; the following diagnostic only reuses its catalogue.
`inputs/truth.json` contains movement answers; the diagnostic does not read them.

2. Describe supplied positions without changing them.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-guides-demo/plan.json --output local/reperes-guides-diagnostic
$LASTEXITCODE
```

**Check.** Output contains `diagnostic.json`, `spots.csv`, eight views and a contact sheet.
Each frame retains seven labels: `F1`, `F2`, `F3`, `C1`, `C2`, `R1` and `R2`.
At epoch `3`, `C1` is deliberately unprovided; the program did not measure a star’s absence.
`R1` describes an edge; `R2` describes an invented saturated condensation, without a stellar identity.

3. Display states before looking at images.

```powershell
$bilan = Get-Content .\local\reperes-guides-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

### Understand what the numbers allow

**Actual report.** Both commands finish with code `0`; `status` is `complete` and `diagnostic_complete` is `true`.
Of 56 slots, 55 positions are described, 1 choice is unprovided and 0 choices remain unavailable.
Checked data and sources remain unchanged; `all_generated_products_invalidated` is `false`.
Centre, fitting, registration and motion flags remain `false`.

![Rendering of the fourth synthetic frame: C1 unprovided, R1 at an edge with outside-image squares, R2 saturated; no fitting](../images/reperes-guides-exemple-epoque-3.png)

**Read without the image.** `C1` retains an explanatory slot without an invented new coordinate.
For `R1`, 930 squares are present and 1471 are outside the image, out of 2401 expected squares.
In the central disc of `R2`, 123 pixels reach at least 65000 ADU.
The rendering enlarges pixels; magenta indicates outside-image squares.
Each stamp sets contrast separately: white does not automatically mean saturation.
This figure comes from the actual executed synthetic pathway; it is not a screenshot.

A stamp covers 49×49 native pixels around the nearest integer to the supplied choice.
The central disc has radius 8 pixels; the background annulus extends from 16 through 24 pixels inclusive.
The saturation threshold remains 65000 ADU, without excluding these values from finite central statistics.
Background uses finite unsaturated values; its MAD remains raw, without factor `1.4826`.
MAD is the median of absolute distances of values from their median.
Central-minus-background contrast is neither calibrated flux nor signal-to-noise ratio.
The four native Bayer-pattern parities remain separate, without making a colour image.

A `null` value remains unavailable; read counts and reason without replacing it with zero.
A small retained-catalogue distance proves neither identity nor correspondence between two frames.
Code `0` means a completed descriptive diagnostic, even with an unprovided position.
Code `2` with a partial report can mean a reading, resource, writing or integrity error.
Without a new report, it can also mean a syntax error; read `usage:`.
If `all_generated_products_invalidated` is `true`, retain all CSV and media as invalidated evidence.
Even with `false`, no centre, registration or motion is validated.

**Short check.** Does an unprovided choice always prevent this diagnostic from completing? Answer: no.
The program can describe that absence of a choice without claiming to find a star.
This does not pass the S2B gate, which requires the same five stellar correspondences before any fit.
A new estimator requires a next plan; historical engines and thresholds remain intact.
This pathway comes from clean export `32a3edf`, reusing prepared dependencies, on 13 December 2026.
This exercise establishes no fresh Windows installation, scientific qualification, child trial or global WCAG conformance.

## 69. Add a reference in a copy of the plan

**Goal.** Retain an earlier plan intact and describe an extra lead in a new synthetic plan.
The [common-reference guide](PREPARER-REPERES-COMMUNS.md) explains each part of the PowerShell block and new terms.
This pathway changes no Python command; the application remains at `0.17.0-alpha.7`.

Imagine a list of seven places to examine on eight maps.
We retain that list and add `U3` to a copy to preserve earlier choices.
The new name confirms no stellar identity and repairs no earlier correspondence.

### Repeat the copy and diagnostic

Open PowerShell in the project folder, with tools from the [beginner pathway](DEMARRER-DE-ZERO.md).
Keep the same session for the four steps and choose destinations that do not exist.

1. Create a new synthetic workshop.

```powershell
$ErrorActionPreference = 'Stop'
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-communs-demo
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Preparation failed. / Preparation refusee.' }
```

**Check.** `local/reperes-communs-demo` contains `inputs/`, `preparation/` and `plan.json`.
All images are invented; no real FITS or USB access is needed.

2. Copy the plan, adding only `U3`.

```powershell
$sourcePlan = '.\local\reperes-communs-demo\plan.json'
$nouveauPlan = Join-Path (Get-Location).Path 'local/reperes-communs-plan.json'
if (Test-Path -LiteralPath $nouveauPlan) { throw 'Plan exists. / Plan existant.' }
$empreinteInitiale = (Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash
$plan = Get-Content -LiteralPath $sourcePlan -Raw -Encoding UTF8 | ConvertFrom-Json
if ($plan.input_kind -ne 'synthetic') { throw 'Synthetic input required. / Donnees fictives requises.' }
if (@($plan.labels).Count -ne 7 -or @($plan.epochs).Count -ne 8 -or @($plan.labels) -contains 'U3') {
    throw 'Unexpected plan. / Plan inattendu.'
}
$plan.labels = @($plan.labels) + @('U3')
foreach ($epoque in $plan.epochs) {
    $ajout = [PSCustomObject]@{
        label = 'U3'
        position = [PSCustomObject]@{ x = 255; y = 50 }
        reason = 'Approximate synthetic guide chosen before diagnostics; not a fitted centre.'
    }
    $epoque.choices = @($epoque.choices) + @($ajout)
}
$texte = $plan | ConvertTo-Json -Depth 100
$utf8 = New-Object System.Text.UTF8Encoding($false)
$octets = $utf8.GetBytes($texte + [Environment]::NewLine)
$flux = [IO.File]::Open($nouveauPlan, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try { $flux.Write($octets, 0, $octets.Length) } finally { $flux.Dispose() }
if ((Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash -ne $empreinteInitiale) {
    throw 'Original plan changed. / Ancien plan modifie.'
}
Get-FileHash -LiteralPath $sourcePlan, $nouveauPlan -Algorithm SHA256
```

**Check.** Two hashes appear; the new file is `local/reperes-communs-plan.json`.
The seven earlier choices and the earlier plan remain retained.
`U3` has the fixed approximate choice `(255, 50)` at all eight epochs, without reading `truth.json`.
The generator draws a star near `(256, 50)`; this choice does not measure its centre.
At epoch `3`, `C1` remains deliberately unprovided.
`CreateNew` refuses overwriting, and writing uses UTF-8 without an initial BOM marker.
If the block refuses an existing destination, retain the file and choose a new name.

3. Describe choices with the unchanged S2C diagnostic.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-communs-plan.json --output local/reperes-communs-diagnostic
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Diagnostic failed. / Diagnostic refuse.' }
```

**Check.** Output contains `diagnostic.json`, `spots.csv`, eight views and a contact sheet.
Supports remain 49×49 pixels, radius-8 disc, inclusive 16–24 annulus and saturation at 65000 ADU.

4. Display processing states.

```powershell
$bilan = Get-Content .\local\reperes-communs-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

### Read the result without confusing a choice with a measurement

**Observed result.** The pathway finishes with code `0`, and `diagnostic_complete` is `true`.
Of 64 slots, 63 positions are described, 1 choice remains unprovided and 0 choices are unavailable.
Inputs and sources remain unchanged; no product is invalidated.
Centre, profile, registration and motion flags remain `false`.

![Synthetic sheet with eight labels: U3 joins the seven earlier choices; C1 remains unprovided at epoch 3](../images/reperes-communs-exemple-epoque-3.png)

**Read without the image.** `U3` occupies a new stamp after `R2`; the seven earlier slots remain present.
In all eight frames, its window has 2401 present squares out of 2401 expected squares.
Its central disc retains 197 finite values and 0 pixels flagged as saturated.
Central-minus-background median contrast ranges from 61 to 69 ADU, without becoming a signal-to-noise ratio.
A small retained-catalogue distance confirms neither centre nor identity.
This figure is an actual executed synthetic rendering, not a screenshot.
White depends on each stamp’s contrast; read counts to determine saturation.

Replaying the copy block with the same destination refuses writing with code `1` in the separate trial.
Both plans then retain their hashes; no choice is overwritten.
This pathway comes from clean sources `c7595f9`, reusing prepared dependencies, on 13 December 2026.
The canonical pathway is checked under PowerShell 7.6.9.
Windows PowerShell 5.1.22621.6133 also succeeds after preparing its process-only module path, without system changes.
Its first attempt could not find `Get-FileHash`; if that tool is missing, use the checked PowerShell 7 pathway.
Only the Python interpreter path was adapted to that prepared environment.
It establishes neither a fresh Windows installation nor a child trial or complete WCAG audit.

**Short check.** Does a complete `U3` diagnostic already permit fitting five common stars? Answer: no.
Roles, identities and rules for a future estimator require a separate plan.
If a hash changes, retain products as invalidated evidence without admitted interpretation.
Historical engines, thresholds and plans remain intact.

## 70. Check light calculated over a pixel’s area

**Goal.** Compare a pixel-integrated light model with an independent numerical method.
The [PRF qualification guide](QUALIFIER-PRF.md) defines terms, cases, criteria and limits.
This exercise uses only open synthetic arrays, without FITS, Seestar observations or USB access.

### Understand before running

Imagine rain falling on a grid.
A square receives rain over its entire area; a reading at the middle describes a different quantity.
PRF here describes light integrated over a pixel’s entire area.
The Gaussian model resembles a round or oval spot whose intensity decreases outwards.
Its total flux is `1` in this exercise, without a calibrated physical unit.

Covariance describes the spread and tilt of this mathematical shape.
It does not represent uncertainty in a measured position.
The program receives a fixed centre; no fitting searches for a star’s centre.
It uses the official `GaussianPRF` primitive from Photutils `3.1.1`.

The independent reference directly sums contributions using `32×32`, then `64×64` Gauss–Legendre quadrature within each pixel.
Quadrature approximates an integral using selected points and weights.
The reference’s two precisions must converge first before comparison can succeed.
This independence concerns calculation; review remains internal to the project.

### Repeat the open qualification

Prepare tools with the [beginner pathway](DEMARRER-DE-ZERO.md).
Open PowerShell in the project folder and choose a destination that does not exist.
Retain resource reserves explained in the guide.

1. Run the recipe on synthetic arrays.

```powershell
.\.venv\Scripts\python.exe examples/qualify_pixel_integrated_prf.py --output local/prf-qualification
$LASTEXITCODE
```

**Check.** Output contains `qualification.json`, `cases.csv`, `derivatives.csv`, `benchmark.csv` and `qualification.png`.
Tables retain 32 cases, 320 derivative comparisons and three timed repetitions.
This benchmark contains 32 public cases known during development.
It is neither a reserved or blind benchmark nor a moving-object recovery test.
Eight shapes are crossed with four phases, meaning four fractional positions within the grid.
Comparison uses a 15×15 grid; sum and positivity are checked separately over 81×81.
A sum limited to a finite window does not automatically equal the entire model’s total flux.

2. Display report states.

```powershell
$bilan = Get-Content .\local\prf-qualification\qualification.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, execution_complete, numerical_passed, timing_passed, qualification_passed, all_sources_unchanged, all_generated_products_invalidated, fits_files_opened, stellar_fit_run, measured_centroid_available, physical_model_validated, reserved_benchmark, exit_code
$bilan.benchmark | Select-Object evaluation_count, durations_seconds, total_duration_seconds, masked_grid_max_abs_error, fitted_centres
```

`execution_complete` indicates finished processing; `qualification_passed` also requires satisfied criteria, timing and integrity.
Code `2` can retain a failed criterion or partial result; read each check separately.
Without a new report, this code can also mean a syntax error; read `usage:`.

### Examine the actual result

The 32 cases and 320 derivative comparisons satisfy criteria; the run finishes with code `0`.
Execution, numerical, timing, qualification and source-integrity checks are `true`.
No product is invalidated; the number of opened FITS and fitted centres is `0`.
Validated-physical-model and reserved-benchmark flags remain `false`.

![Plot calculated on 32 entirely synthetic open cases: passing circles remain below the 5e-10 limit line](../images/prf-qualification-ouverte.png)

**Read without the image.** Maximum integrated-value error is about `5.551e-16`, below criterion `5e-10`.
A circle indicates all case criteria passed; a cross would indicate failure.
The vertical axis compares powers of ten, from `1e-16` through `1e-6`.
Lower errors are grouped at the bottom; read JSON and CSV files for exact numbers.
Shape and text carry status, with colour as a supplement.
The figure comes from the executed synthetic pathway without modification; it is not a screenshot.

### Read a numerical error and a duration

Absolute error is the distance between two calculated values.
Limits remain `5e-11` for reference convergence, `5e-10` for integrated values and `5e-7` for derivatives.
A derivative describes variation in a result after a small parameter change.
The two steps `1e-4` and `5e-5` concern positions, logarithmic widths and `rho`.
Logarithmic variation changes widths by multiplication; position derivatives are per native pixel.
Success also requires retaining sum, positivity and masked-coordinate checks.

Timing visits 40 positions, nine masks, two evaluation modes and three repetitions.
This gives `40×9×2×3 = 2160` evaluations, with a fixed 120-second budget.
These evaluations are neither 40 converged fits nor an archive analysis.
Exceeding time remains a result separate from numerical errors.
A source changed during calculation invalidates products; retain evidence and refusals.

In this trial, the 2160 evaluations take about `1.176` seconds, with 720 evaluations per repetition.
The full runner takes `11.917` seconds, with module initialisation of `0.986` seconds measured separately.
Durations are rounded and depend on the machine; they do not predict a future fitting time.
The pathway comes from clean export `908b0be`, after 72 passing tests, on 13 December 2026.
A first local technical run preceded that export; no criterion changed and evidence is retained.
Prepared dependencies were reused; no fresh Windows installation, child trial or global WCAG conformance is established.

**Short check.** Is a numerically precise primitive enough to measure a centre in a real photo? Answer: no.
A future estimator, noise model, fixed roles and separate contract are required before such trials.
Historical engines, thresholds and results remain intact.

## 71. Measure five guided stars and retain two controls

**Goal.** Fit five stellar profiles, then check registration without using controls to correct it.
The [stellar PRF guide](MESURER-ETOILES-PRF.md) explains terms, models, variants, refusals and limits.
This public pathway uses only synthetic images; no real FITS or USB access is needed.

**Final state: reserved qualification refused.** The total reaches `118/120` recoveries and `14/21` required registrations.
No real image will be measured with this profile; the following open results do not lift that block.

### Understand the five points before calculation

Imagine two transparent sheets with five corresponding points.
Three points place the second sheet; two others then check that position.
Controls do not move the sheet to improve their own result.
The first sheet provides the reference; comparing it with itself gives identity by definition.
Its zero residuals are therefore not successful independent controls.

A guide is an approximate position fixed before calculation.
PRF integrates light over the pixel’s area; the model now searches for a centre around the guide.
It distinguishes four Bayer parities without making a colour image.
Each parity has a response and background; the primary model adds two common slopes.
Those responses do not constitute photometric calibration.

The background proxy is `max(1 ADU, 1.4826×MAD)` per parity, calculated once.
MAD is the median of absolute distances of values from their median.
Weights remain fixed for all nine variants of the same profile.
Ratio `weighted RSS / degrees of freedom ≤ 5` is a guard specific to the new profile.
RSS means the sum of squared weighted residuals; this guard is not a calibrated χ².

### Repeat the synthetic exercise

Prepare tools with the [beginner pathway](DEMARRER-DE-ZERO.md).
Open PowerShell in the project folder and choose destinations that do not exist.
Retain resource guards and previous trials.

1. Create synthetic images and guides.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --make-demo local/etoiles-prf-demo
$LASTEXITCODE
```

**Check.** The workshop contains `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` and `plan.json`.
The answer file is not used to choose their positions.
Synthetic roles are `F={F1,F2,F3}` and `C={C1,C2}`; all those guides are supplied at all eight epochs.
This new workshop retains earlier plans without changing them.

2. Measure profiles from the supplied plan.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --plan local/etoiles-prf-demo/plan.json --output local/etoiles-prf-mesures
$LASTEXITCODE
```

**Check.** Output contains `measurement.json`, `stars.csv`, `registrations.csv`, eight views and `registration.png`.
Files `progress-00.json` through `progress-07.json` retain progress; the final report then checks integrity.
Their `interpretation_authorized=false` states do not yet constitute admitted results.
A complete run can retain refused profiles; their states must remain visible.

3. Display the report’s separate counts.

```powershell
$bilan = Get-Content .\local\etoiles-prf-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
```

Code `0` means a complete run, even with refused profiles; it does not guarantee 40 admitted centres.
Reference self-comparison remains separate from checks at other epochs.
If `all_generated_products_invalidated` is `true`, also retain CSV, images and progress files as invalidated evidence.
Code `2` without a new report can signal a syntax error; read `usage:`.

### Read this open exercise’s result

Clean export `a78c181` finishes both commands with two `0` codes, on 13 December 2026.
The report admits 40 profiles out of 40 and their 360 variants, then seven nonreference registrations.
Identity `E0` is admitted separately; its zero residuals are not independent controls.
Data and sources remain intact; no product is invalidated.
`qualification_admitted` is `false` for this open plan; it presents no reserved receipt.
Comet, motion, identity, clock and astrometry flags remain `false`.

![Five entirely synthetic stars at E0: guide crosses and conditional admitted-centre circles for F1, F2, F3, C1 and C2](../images/etoiles-prf-exemple-epoque-0.png)

**Read without the image.** All five stamps carry a conditional-centre admission circle and a guide cross.
A refused centre would carry another cross; text supplements shapes and colours.
Pixels are enlarged by nearest neighbour; each stamp sets contrast separately.
White does not automatically demonstrate saturation.
This image renders the executed synthetic pathway without modification; it is not a screenshot.

### Read nine variants and their uncertainties

The stamp covers 49×49 pixels; the mask excludes nonfinite values and those reaching 65000 ADU.
The background annulus spans 16 through 24 pixels and requires at least 100 usable values per parity.
The single starting point is the guide, with width 2 and `rho = 0`.
Offsets remain within ±6 pixels, widths 0.5 through 4 and `rho` from -0.8 through +0.8.

The primary uses radius 12.
Sensitivities retain radii 10 and 14, dilated mask, constant backgrounds and then four separate parities.
Full models have respectively 15 parameters, 13 for constant backgrounds and 6 per separate parity.
Parity variants fix the primary shape; they are not four independent validations.
If the primary is refused, the other eight states are `not_run_primary_refused`.
Every launched variant must succeed and remain within 0.5 pixel of the primary centre.

Covariance uses the full Jacobian, which describes residual changes with each parameter.
It retains centre and background parameters in the same uncertainty calculation.
The largest centre spread must remain at most 0.5 pixel.
This uncertainty remains conditional on model and weights; it does not automatically cover physical defects.
An admitted centre can therefore remain biased in a real image.

### Separate stellar comparison from moving-object search

The five current profiles and five reference profiles must be admitted.
Registration uses only three stars; two controls remain separate.
Triangle height must reach 20 pixels; RMS and each control residual remain at most 1.5 pixel.
RMS is the quadratic mean of distances; the guide explains extrapolation limits.
An individual centre covariance does not provide a complete registration covariance here.

![Plot of two controls in eight synthetic frames: E0 identity squares and E1 through E7 admitted circles](../images/etoiles-prf-exemple-controles.png)

**Read without the image.** Seven nonreference comparisons remain below the `1.5`-pixel limit.
The maximum residual is about `0.004238` pixel; maximum three-star RMS is `0.001543` pixel.
The plot caps residuals above 4 pixels; JSON retains exact values.
`E0` squares designate identity by definition, circles admission and crosses refusal.
Both controls lie outside the triangle in this exercise; that extrapolation remains declared.
A refused reference makes dependent comparisons unavailable.
Exchanging roles after results does not correct a bad control.

The reserved benchmark is separate from this open exercise.
Its predictions must be recorded and hashed before opening answers.
Criteria require 120 nominal recoveries out of 120, zero accepted centres among 64 starless controls and 21 successful nonreference registrations.
An admitted receipt is required before authorised real measurements; this benchmark’s verdict appears below.
These criteria do not give a general archive recovery rate.

### Find the benchmark’s generic commands

This reference describes the steps actually used, with example paths under `local/`.
The complete block was checked for syntax under PowerShell 7.6.9; it was not replayed after answers were read.
Historical commands ran under private monitors, using local paths retained outside Git.
This direct block does not reproduce those duration, resident-memory and Windows commit monitors.

Before rendering, provide at least `3.5` GiB free, meaning 3 GiB plus 512 MiB, and the required memory reserve.
Use a new destination, frozen sources and a prepared installation; keep the same PowerShell session.
Windows prerequisites and configuration paths must work before launch; no fresh Windows installation is demonstrated.
Integrated trials report an Astropy warning: `XDG_CONFIG_HOME` is not supported on Windows.
The prepared environment remains reused; these blocks do not replace a configuration check.
Retain interrupted folders; partial output must not be overwritten.
The steps below provide a reproducibility record; no validation rerun is authorised here on already revealed answers.

1. Seal the specification before producing arrays.

```powershell
$ErrorActionPreference = 'Stop'
$python = '.\.venv\Scripts\python.exe'
$base = 'local/etoiles-prf-reserve'
if (Test-Path -LiteralPath $base) { throw 'Output exists. / Sortie existante.' }
New-Item -ItemType Directory -Path $base -ErrorAction Stop | Out-Null
& $python examples/validate_stellar_prf.py --prepare-reserved --seal-only --output "$base/spec"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Seal failed. / Arret apres echec du sceau.' }
```

**Check.** `specification.json` and `specification-seal.json` are written in subfolder `spec/`.

2. Render arrays from the sealed specification.

```powershell
& $python examples/validate_stellar_prf.py --render-reserved "$base/spec/specification.json" --output "$base/rendered"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Render failed. / Arret apres echec du rendu.' }
```

**Check.** `rendered/manifest.json`, arrays and the answer file are created; do not open answers.

3. Predict nine batches sequentially without consulting their answers.

```powershell
$scenes = @('A1','A2','A3','S1','S2','S3','S4','S5','negatives')
foreach ($scene in $scenes) {
    & $python examples/validate_stellar_prf.py --predict "$base/rendered/manifest.json" --scene $scene --output "$base/predictions-$scene"
    $LASTEXITCODE
    if ($LASTEXITCODE -ne 0) { throw "Prediction failed: $scene / Prediction interrompue." }
}
```

**Check.** Every folder has `predictions.json` and `predictions-seal.json`.
The loop waits for each process before the next; it launches no parallel calculations.
During predictions, do not open `answers.json` or `specification.json` to select or correct a centre.

4. Compare after retaining all nine prediction files.

```powershell
$predictions = @($scenes | ForEach-Object { "$base/predictions-$_/predictions.json" })
& $python examples/validate_stellar_prf.py --compare "$base/rendered/manifest.json" --predictions $predictions --output "$base/comparison"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Stop: read comparison receipt. / Arret : lire le recu de comparaison.' }
```

**Check.** Folder `comparison/` retains `qualification-receipt.json` and `verdicts.json`.
Comparison also seals the complete prediction set before reading answers.
Code `0` means the stage completed with its required criteria; a complete prediction can retain refused profiles.
Code `2` retains refused qualification or an incomplete state; code `1` means refusal or a global error.
Any nonzero code stops these blocks; retain evidence and read the report before further action.
In the present verdict, comparison returns `2`; the block’s intentional stop retains the failed receipt.
A syntax error can also return `2` before any report; read `usage:`.

A first reserved generation is interrupted after seven `A1` arrays, on a refused 2 MiB allocation.
Its cause remains to be established; no predictions were produced and no answers were opened in that trial.
That interrupted run produces no qualification receipt.
A sequential retry with the same specification and generator then completes rendering with code `0`.
The 128 synthetic arrays are produced in about `288.788` seconds, with sources and data intact.
All nine prediction batches are sealed before opening answers for comparison.

**Reserved verdict: qualification failed.** `A1` recovers `40/40` centres, `A2` `38/40` and `A3` `40/40`.
The total is `118/120`, below the required 120 recoveries; a refusal counts as nonrecovery.
The refused `A2` reference blocks seven comparisons; the report admits `14/21` nonreference registrations.
The 118 admitted nominal centres have maximum error about `0.045114` pixel and vector median bias about `0.000151` pixel.
The 64 starless controls give zero admitted centres; those figures do not compensate for failed criteria.
In `S5`, two admitted profiles target the wrong star, about 20 pixels from the expected answer.
Their comparisons are refused; a precise model centre does not confirm identity.
The receipt retains `qualification_passed=false`, with data, sources and complete predictions intact.
**No real image will be measured with this profile; there will be no tuning or rerun on these same answers.**
Earlier figures remain those of the open exercise; they do not represent reserved qualification.
Open creation takes about `2.964` seconds, then measurement `17.511` seconds in the prepared environment.
Durations depend on the machine and do not predict an archive search.
Dependencies are reused; no fresh Windows installation, child trial or complete WCAG audit is established.

**Short check.** Do an admitted stellar centre and successful registration prove comet motion? Answer: no.
This step measures no moving object; identities, UTC times and sky positions remain unconfirmed.
Historical engines, thresholds, results and plans remain retained.

## 72. Try a larger starting width

**Goal.** Test one hypothesis in a new profile while retaining earlier calculations and results.
The [wider stellar-start guide](ESSAYER-DEPART-STELLAIRE-LARGE.md) gives terms, commands and criteria.
The open pathway has run and the new reserved receipt satisfies protocol criteria.
This internal qualification establishes neither a physical Seestar model nor stellar identity.
**Real pass deferred:** an OpenBLAS import fails before any real FITS; machine capacity must be restored separately.

### Understand the change

Imagine a flexible template placed on a light spot.
This time it starts more spread out before the same rules fit it.
The profile starts once; it does not retrospectively choose between a narrow and a wide start.
The initial position remains the guide, meaning the approximate place chosen before calculation.

New initialisation sets `sigma_x=sigma_y=3.5` native pixels instead of `2`.
Sigma is a Gaussian-shape spread parameter; it does not denote search radius.
The final value remains free within the same `0.5` through `4`-pixel bounds.
Guide offsets remain limited to `±6` pixels per coordinate and `rho` still starts at `0`.
Parity variants retain the primary shape and start at its centre.
They do not restart with another `3.5`-width profile.

The earlier S2D-3 profile retains its failure of `118/120` required recoveries.
Its files and chapter 71 remain intact.
The new profile uses its own files and another reserved set; it cannot requalify earlier known answers.

### Repeat the open exercise

Prepare tools with the [beginner pathway](DEMARRER-DE-ZERO.md).
Open PowerShell in the project folder and choose destinations that do not exist.
Provide `3.5` GiB free and the guide’s memory reserve; retain earlier trials.

1. Create the new profile’s synthetic workshop.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --make-demo local/etoiles-prf-large-demo
$LASTEXITCODE
```

**Check.** The workshop contains `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` and `plan.json`.
Five synthetic guides are supplied; no answer file is used to choose their positions.

2. Measure into new output.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --plan local/etoiles-prf-large-demo/plan.json --output local/etoiles-prf-large-mesures
$LASTEXITCODE
```

**Check.** Product names remain those of the earlier profile, including `measurement.json`, two CSV files and figures.
Progress files remain unadmitted before final integrity checks.

3. Read profile and states before counts.

```powershell
$bilan = Get-Content .\local\etoiles-prf-large-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object profile_id, record_kind, execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
$bilan.parameters | Select-Object initial_sigma_pixels, initial_rho, sigma_bounds_pixels, centre_offset_bounds_pixels, rho_bounds
```

**Check.** Profile identity is `guided_stellar_prf_wide_start_v1` and its initial width is `3.5`.
Code `0` describes a complete run without guaranteeing 40 admitted centres.
Nonreference comparisons remain separate from `E0`, identity by definition.
A refused profile or control remains visible; broken integrity invalidates every product.

### Read the actually executed open pathway

Clean export `9845646` finishes both commands with two `0` codes.
Integrated checks give 402 passes, including 123 new tests, and two Windows skips, without warnings.
The report admits 40 profiles, their 360 variants and seven nonreference registrations.
Identity `E0` remains separate; data and sources are intact, without invalidated products.
`qualification_admitted` is `false` in this open plan without a receipt; the new reserved verdict appears separately below.

![Five entirely synthetic stars from the wider-start profile: guide crosses and admitted conditional-centre circles](../images/etoiles-prf-large-exemple-epoque-0.png)

**Read without the image.** All five stamps have an admission circle and a guide cross.
Another cross would indicate refusal; text supplements shapes and colours.
Pixels are enlarged by nearest neighbour; individual contrast does not make white a definite saturation indication.
This image copies a synthetic-pathway output without modification; it is not a screenshot.

![Two controls for eight synthetic frames: E0 identity squares and admitted E1 through E7 circles below the 1.5-pixel limit](../images/etoiles-prf-large-exemple-controles.png)

**Read without the image.** The maximum nonreference residual is about `0.004238` pixel; maximum RMS is `0.001543` pixel.
`E0` squares represent identity by definition, circles admission and crosses refusal.
The plot caps values above 4 pixels; exact numbers remain in JSON.
These figures establish neither physical precision nor improvement on the new reserved set.

Creation takes about `2.598` seconds, then measurement `15.266` seconds in the prepared environment.
Dependencies are reused; Astropy configuration and cache are redirected through a context API.
That interface temporarily sets their locations; it does not assume `XDG_CONFIG_HOME` works on Windows.
The first incomplete export is retained; the retained calculation uses 745 files checked against their published Git bytes.
No fresh Windows installation, child trial or global WCAG conformance is demonstrated.
The pathway uses only generated synthetic FITS.

### Retain the same rules and another reserved set

Nine variants, 49×49 windows, masks, backgrounds and solvers remain those of S2D-3.
Conditional covariances retain full models of 15, 13 and 6 parameters.
Conditional means weights, pixels and other assumptions remain fixed in the uncertainty calculation.
Guard `weighted RSS/degrees of freedom ≤5` remains a proxy, without calibrated χ².
Sensitivity differences remain limited to `0.5` pixel and stellar controls to `1.5` pixel.

New open tests using `erf` integrals use seed `2026121311`.
The new reserved set uses `2026121310`, another constellation and new data.
A difference between reserved sets therefore does not alone measure the new start’s causal effect.
A seed fixes generator choices; it is not an observed answer.
The reserved set still requires `120/120` recoveries, zero admitted centres among 64 starless controls and `21/21` nominal nonreference registrations.
Predictions must be recorded and hashed before opening answers.
A refused receipt prohibits real measurements; no post-answer tuning qualifies that same reserved set.

### Read the new reserved verdict

All nine predictions and their aggregate are sealed before answer comparison, with data and sources intact.
The receipt retains `qualification_passed=true`: `A1`, `A2` and `A3` each recover `40/40` centres and `7/7` nonreference registrations.
The total reaches `120/120` centres, `21/21` registrations and zero admitted centres among 64 starless controls.
Maximum nominal error is about `0.041392` pixel; the vector median bias norm is `0.000285320` pixel.
Planned blocking of refused references and wrong associations is verified.
Rendering takes about `281.302` seconds; this is not archive-search time.

In stress case `S3`, an admitted centre remains biased by about `0.551683` pixel; admission does not cancel that bias.
In `S5`, two admitted centres target another star, about 20 pixels away; their comparisons are refused.
A well-fitted centre therefore does not confirm stellar identity.
The earlier `118/120` remains true; different new arrays do not prove a causal initialisation effect alone.
A real pass requires the reviewed current receipt pinned to its plan; its state remains recorded separately.
No real FITS has been opened or measured.

A lightweight check recounts receipt and hashes; the engine admits its exact guard before pixels.
Another numerical import fails in OpenBLAS with `Memory allocation still failed after 10 retries`.
OpenBLAS is a calculation library; the exact cause of its refused allocation is not established.
The mathematical receipt remains admitted, but the operational resource gate still blocks real measurement.
After resources stabilise, check environment, imports, hashes and plan under the same guards.
Resume only the authorised eight-copy pass; do not rerun answers or change sources or thresholds.
Until then, retain deferred real status and incident evidence.

### Trace the new reserved benchmark

These generic commands describe the procedure; their complete block has not yet been executed in this documentation form.
Syntax is checked under PowerShell 7.6.9 without generation, prediction or comparison.
The coordinator’s trials use private monitors; these direct commands do not reproduce all their protections.

Provide `3.5` GiB free disk and memory reserve, with Windows prerequisites and configuration paths already checked.
Keep the same PowerShell session and choose a folder that does not exist.
Calculations stay sequential: no heavy test, rendering or other prediction runs in parallel.
The coordinator must publish and verify the source freeze before predictions.
Do not open answers before authorised comparison; during prediction, read neither answers nor specification to choose a centre.

1. Seal every parameter before rendering arrays.

```powershell
$ErrorActionPreference = 'Stop'
$python = '.\.venv\Scripts\python.exe'
$base = 'local/etoiles-prf-large-reserve'
if (Test-Path -LiteralPath $base) { throw 'Output exists. / Sortie existante.' }
New-Item -ItemType Directory -Path $base -ErrorAction Stop | Out-Null
& $python examples/validate_stellar_prf_wide_start.py --prepare-reserved --seal-only --output "$base/spec"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Seal failed. / Arret apres echec du sceau.' }
```

**Check.** Folder `spec/` contains `specification.json` and `specification-seal.json`.

2. Render arrays from that sealed specification.

```powershell
& $python examples/validate_stellar_prf_wide_start.py --render-reserved "$base/spec/specification.json" --output "$base/rendered"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Render failed. / Arret apres echec du rendu.' }
```

**Check.** `rendered/manifest.json` describes produced arrays; file `answers.json` remains closed for prediction.

3. Predict nine batches, one process after another.

```powershell
$scenes = @('A1','A2','A3','S1','S2','S3','S4','S5','negatives')
foreach ($scene in $scenes) {
    & $python examples/validate_stellar_prf_wide_start.py --predict "$base/rendered/manifest.json" --scene $scene --output "$base/predictions-$scene"
    $LASTEXITCODE
    if ($LASTEXITCODE -ne 0) { throw "Prediction failed: $scene / Prediction interrompue." }
}
```

**Check.** Each folder retains `predictions.json` and `predictions-seal.json` before any answer opening.

4. Compare the nine retained predictions.

```powershell
$predictions = @($scenes | ForEach-Object { "$base/predictions-$_/predictions.json" })
& $python examples/validate_stellar_prf_wide_start.py --compare "$base/rendered/manifest.json" --predictions $predictions --output "$base/comparison"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Stop: read comparison receipt. / Arret : lire le recu de comparaison.' }
```

**Check.** `comparison/qualification-receipt.json` and `comparison/verdicts.json` retain criteria, verdict and integrity.
Comparison also hashes the prediction aggregate before reading answers.
Code `0` describes a completed stage with its criteria; a complete prediction can retain refused profiles.
Code `2` signals refused qualification or a partial result; code `1` signals refusal or a global error.
Every nonzero code stops these blocks; retain evidence and read the report.
A syntax error can also return `2` before any report; read `usage:`.
Successful rendering does not constitute a qualification receipt.
Retain every interrupted folder without overwriting it or assigning an unproved memory cause.

Direct public commands do not include private duration, resident-memory and Windows commit monitors.
Conditions and checks actually executed will be recorded with results.
A reused prepared environment is not a fresh Windows installation.

**Short check.** Does the new start already prove improvement and correct earlier failure? Answer: no.
The hypothesis must be evaluated on its new data while retaining the earlier failure intact.
A conditional centre confirms neither identity, UTC clock, absolute astrometry nor comet motion.


## 73. Resume stellar measurement without changing the rules

**Goal.** Understand the 14 December 2026 resume and distinguish completed execution from an admitted profile.
An admitted profile passes every required check.
A complete report can still retain refusals.
Chapter 72 preserves its 13 December state; this chapter describes what follows.
The [wider-start guide](ESSAYER-DEPART-STELLAIRE-LARGE.md) explains the model and its limits.

Imagine an activity with two checks: the rules are prepared, then the equipment must work.
The receipt checks the synthetic protocol criteria; resources let the program run it.
A successful import loads calculation libraries; it measures no star yet.
A library is a collection of functions used by the program.

The published plan retains eight local copies and 40 guides chosen before calculation.
A guide is an approximate position; a hash is a code used to compare file bytes.
Resumption retains the qualified profile’s sources, masks, nine variants and criteria.
The version remains `0.17.0-alpha.10`, written `0.17.0a10` for Python.
New commits identify documentation steps; no earlier result is replaced.
No USB, catalogue or new tuning is used in this resume.

### Prepare an entirely synthetic reading exercise

This exercise uses the report created in [chapter 72](#72-try-a-larger-starting-width).
If that report is missing, first follow its open exercise in a new output folder.
The following commands read files; they run no new fit.
Open PowerShell at the project root.

1. Read the public version from its file.

```powershell
Get-Content .\VERSION
```

**Check.** The file reports `0.17.0-alpha.10` for this resume.
The coordinator also checks module version and installed-package metadata.
Metadata is information that describes the package or an image.

2. Display available space on the two drives.

```powershell
Get-PSDrive C,D | Select-Object Name,@{Name='Free_GiB';Expression={[math]::Round($_.Free/1GB,2)}}
```

**Check.** Column `Free_GiB` gives free space in GiB, rounded to two decimal places.
In this PowerShell expression, `1GB` represents `1` GiB.
Disk space stores files; available memory supports calculations in progress.
A free-disk value alone does not verify memory allocation.

3. Read synthetic-report states before its images.

```powershell
$bilan = Get-Content .\local\etoiles-prf-large-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, qualification_admitted, comet_fit_run, motion_validated
```

Registration aligns stellar positions in two images with a shift and rotation, without resizing.
An integrity check compares hashes before and after processing.

| Field | Value in the retained synthetic exercise | Meaning |
|---|---|---|
| `execution_complete` | `true` | Required processing and checks completed |
| `accepted_star_count` | `40` | Admitted profiles in this open exercise |
| `accepted_nonreference_registration_count` | `7` | Admitted nonreference registrations |
| `reference_identity_accepted` | `true` | Reference compared with itself, without an independent check |
| `all_inputs_unchanged` | `true` | Checked inputs and sources intact |
| `qualification_admitted` | `false` | This open exercise provides no reserved receipt |
| `comet_fit_run`, `motion_validated` | `false` | Neither comet fitting nor validated motion |

These values belong to chapter 72’s invented images.
They are not the counts from the 14 December Seestar pass.
Code `0` describes complete execution; admission states must still be read separately.
A refused profile retains its cause; the program does not replace it with a favourable variant.

![Retained entirely synthetic example: E0 identity squares and circles for the two controls at other epochs](../images/etoiles-prf-large-exemple-controles.png)

**Read without the image.** Two controls are shown for each synthetic epoch.
`E0` uses squares: this reference is compared with itself.
Circles at other epochs identify admitted controls in this example.
The line marks the `1.5`-pixel limit; text and shapes supplement colour.
This previously checked figure illustrates the open exercise; the real report remains separate and private.

### Read the public resume finding

Disk resources are restored and five active repository checkouts are synchronized.
The image-free check imports libraries and admits the exact receipt before pixels.
The 13 December OpenBLAS incident remains preserved; its exact cause is not established.

The local eight-copy pass completes with code `0` and verified final integrity.
Its stellar criteria are not satisfied; dependent comparisons remain unavailable.
A refusal describes model criteria; it does not establish that a star is absent.
An optimiser searches for parameters that describe pixels.
It can report convergence and still fail the profile’s required checks.
Parity groups pixels by odd or even row and column indices.
A residual is the difference between data and model values.
Parity consistency and residual criteria remain required after numerical convergence.
A refused reference profile makes dependent comparisons unavailable.
An unavailable comparison has no measured registration residual.
A separate diagnostic must explain refusals before another experiment, with criteria kept fixed.
Detailed counts, positions, measurements and new real views remain in private reports.

Milestone `T1` remains open.
This resume qualifies neither a comet, motion, identity, UTC clock nor absolute astrometry.
UTC is a time reference; astrometry relates image positions to sky positions.
Sources and thresholds stay unchanged; the known reserved benchmark is not replayed.
An interrupted attempt remains preserved before resumption in a new output folder.

**Short check.** Does code `0` establish that all profiles are admitted? Answer: no.
Read integrity, each state and its causes before interpreting a result.
The accompanied age-10 goal is not a child trial, accessibility audit or scientific certification.


## 74. Examine even and odd groups without decoding pixels

**Goal.** Read geometry declarations without changing an image or repeating a stellar fit.
Diagnostic `T1-S2D-5` retains sources, criteria and version `0.17.0-alpha.10`.
The [detailed parity guide](EXAMINER-GEOMETRIE-PARITES.md) supplies vocabulary, troubleshooting and the Siril reference.
This workshop uses only the eight synthetic files prepared in [chapter 72](#72-try-a-larger-starting-width).
Real headers, measurements and paths remain private.
The accompanied age-10 goal is not a child trial or verified school level.

### Understand cells before colours

Imagine a squared notebook.
An index is a row or column number; here, it starts at zero.
Even indices are `0`, `2`, `4`; odd indices are `1`, `3`, `5`.
Parity groups cells by the even or odd state of these two indices.
Modulo `2` is the remainder after division by two.
Pair `(row modulo 2, column modulo 2)` therefore gives four groups.
The origin is the cell chosen to start indices; an offset locates the pattern’s start relative to that origin.

![Fictional sixteen-cell diagram: four repeated parity pairs with row and column indices](../images/parites-geometrie.svg)

**Read without the image.** The drawing chooses a top-left origin, columns rightward and rows downward.
Row `0` alternates `(0,0)` and `(0,1)`; row `1` alternates `(1,0)` and `(1,1)`.
Rows `2` and `3` repeat the same groups.
Each cell states its indices and pair; colours supplement these texts.
This drawing establishes no sensor, sky or real-file orientation.

A Bayer pattern declares the arrangement of filters in a colour mosaic.
Its letters do not measure the device’s physical response to light.
Origin, reading direction and offsets remain necessary to interpret this declaration.
An unknown must not be replaced with zero.

### Prepare to read the synthetic manifest

**Prerequisites.** Use the [installation](../../INSTALL.en.md) environment and chapter 72’s synthetic files.
Open PowerShell at the project root.
A manifest is a file describing processing inputs and states.
An HDU is a FITS unit with its own header and data.
A card is a header entry with a keyword and possible value.
A hash is a code calculated from bytes to check file preservation.

If the output already exists, retain it and proceed to reading it.
Otherwise, choose an unused output outside the synthetic inputs’ directory.
Do not substitute a personal archive for this exercise.

1. Inventory the prepared synthetic folder.

```powershell
.\.venv\Scripts\gar.exe inventory local/etoiles-prf-large-demo/inputs/copies --output local/parites-geometrie-inventaire
$LASTEXITCODE
```

**Check.** The executed attempt returns `0` and creates `local/parites-geometrie-inventaire/manifest.json`.
It reuses prepared dependencies and a modified working checkout, marked `working_tree_dirty=true`.
Reader and contract sources remain frozen.
This result demonstrates neither a fresh installation nor reproduction from a clean export.

2. Read this manifest’s states.

```powershell
$inventaire = Get-Content .\local\parites-geometrie-inventaire\manifest.json -Raw | ConvertFrom-Json
$inventaire | Select-Object program_version, read_mode, pixels_loaded | ConvertTo-Json
$inventaire.summary | Select-Object files, hdus, duplicates | ConvertTo-Json
```

**Check.** The example reports `0.17.0a10`, `readonly`, `pixels_loaded=false`, `files=8`, `hdus=8` and `duplicates=0`.
These counts describe only the synthetic files.
`pixels_loaded=false` is a declaration from the command.
A separate dynamic check of `inspect_file` verifies no decoder call; it does not cover the entire CLI.
Hash calculation reads all bytes, including the pixel area, without decoding them into an image array.

3. Read the first synthetic HDU’s summary.

```powershell
$hdu = $inventaire.files[0].hdus[0]
$hdu.dimensions_fits_order
$hdu.metadata | Select-Object BAYERPAT, XBAYROFF, YBAYROFF | ConvertTo-Json
```

| Field in this synthetic example | Observed result | Limited interpretation |
|---|---|---|
| `dimensions_fits_order` | `512`, `512` | Dimensions in FITS order |
| `BAYERPAT` | `RGGB` | Declared pattern |
| `XBAYROFF`, `YBAYROFF` | `null`, `null` | No value supplied in this summary |

`null` means that no value is supplied here; it does not mean a measured zero offset.
Both `metadata` and `raw_cards` are filtered; neither is the complete header.
Use each HDU’s own cards.

4. Check whether the summary exposes row order.

```powershell
$hdu.metadata.PSObject.Properties.Name -contains 'ROWORDER'
```

**Check.** The example returns `False`: the reader omits `ROWORDER` from its current list.
This result does not establish that the complete header lacks this card.

### Keep conclusions within the evidence

| Symptom | Response to retain |
|---|---|
| Offset absent or `null` | Unknown; do not write zero |
| Key not exposed | Summary scope; full absence not established |
| Origin or direction unknown | Conditional colour correspondence |
| Different hash | Retain the incident before interpretation |

This reading performs no flip, demosaicing or new fit.
Demosaicing reconstructs a colour image from the mosaic.
A geometry declaration establishes no atmospheric cause, sensor anomaly or software error.
It qualifies neither motion, UTC time nor astrometry.
Milestone `T1` stays open; another hypothesis needs a separate plan before its test.

**Short check.** Does letter `G` prove measured sensitivity to green? Answer: no.
It belongs to a declaration; physical response requires other evidence.
The diagram supplements the text; no accessibility conformity or beginner verification is claimed.


## 75. Test a shared centre with invented images

**Goal.** Understand what the model assumes when several pixel groups share one centre.
The [centre-diagnostic guide](DIAGNOSTIQUER-CENTRE-PARITES.md) provides the complete recipe, commands and troubleshooting.
The delivered version is `0.17.0-alpha.11` / `0.17.0a11`.
The 32 images in this chapter are entirely synthetic.
No real photograph, USB archive or astronomical request is involved.
The historical model, its thresholds and results stay unchanged.
This is an open diagnostic with known factors, not a new reserved benchmark.
A reserved benchmark is a separate evaluation set, with answers hidden until predictions are frozen.
The accompanied age-10 goal is not a child trial or verified school level.

### Ask a question that can be checked

Parity groups cells by even or odd row and column indices.
Indices start at zero.
Groups `p00`, `p01`, `p10`, `p11` use `(row modulo 2, column modulo 2)`.
Modulo `2` means the remainder after division by two: `0` for even, `1` for odd.
These groups have no demonstrated physical colour name.

A profile describes how light is distributed around a centre.
Width `sigma` describes its spread, in pixels.
A factor is a property whose known states are compared.
A factorial design crosses all those states according to a fixed recipe.

| Factor | State `0` | State `1` |
|---|---|---|
| Centre `C` | All centres equal `c0` | `p00/p11` at horizontal `−1` pixel, `p01/p10` at `+1` |
| Shape `F` | All sigmas equal `2` | Sigmas `1,2,3,2` for `p00,p01,p10,p11` |
| Position `P` | `c0=(40,40)` | `c0=(41,41)` |

Coordinates are written `(x,y)`: column, then row.
The guide stays `c0` before every fit.
In `C1`, the four declared centres occupy two distinct positions.
Here, `c0` is only a conventional mean, with no true shared centre to measure.
A distance to `c0` therefore does not become a physical error relative to a shared centre.

![Entirely synthetic diagram of shared centre C0, separate centres C1 and F0/F1 widths](../images/diagnostic-centre-parites.svg)

**Read without the image.** The four `C0` groups stay on the guide’s vertical line.
In `C1`, `p00/p11` are one pixel left; `p01/p10` are one pixel right.
The central line identifies only the conventional mean in `C1`.
Rows are separated for reading; their height does not represent coordinate `y`.
Widths all equal `2` in `F0` and `1,2,3,2` in `F1`.
Labels supplement shapes; no physical colour is assigned.
This diagram describes the recipe; it is not an application screenshot or observed image.

### Understand what stays identical

Each array measures `81 × 81` pixels and contains one isolated source.
The background is `8000` ADU; ADU is the image’s numerical unit.
The integrated flux coefficient is `200000` ADU per group, not the sum of its sampled pixels.
All shapes are circular, with zero correlation.
No slope, saturation, missing value or clipping is added.

`N0` has no added noise.
`N1`, `N2`, `N3` use Gaussian noise with standard deviation `250` ADU.
Noise is added variation; its standard deviation describes that variation’s spread.
A realization is one particular noise draw.
The same noise array serves four `C/F` combinations for each `P/N` pair.
This paired noise helps comparison, without constituting four independent draws.
Seed `2026121406 + 10 × P + N` makes each noisy draw reproducible.
Factors `2 × 2 × 2 × 4` give `32` cases: eight noiseless and 24 noisy.

### Repeat the three operations separately

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and the version delivered with this diagnostic.
Open PowerShell at the project root.
Check available resources before calculation; required time depends on the computer.
The monitored pass retains ten minutes, peak below `4` GiB and available memory above `1` GiB.
Commands alone do not replace that external monitoring.
Choose a new tree under `local/`; retain every earlier attempt.
Do not change sources or dependencies between the three operations.
If a step returns `2`, stop the workshop and retain its message before proceeding.

1. Declare this workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies only to this PowerShell session and its child processes.
Following outputs stay in the `local/` subfolder of that root.

2. Prepare synthetic arrays in a new output.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py prepare local/parites-centre-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation creates `manifest.json`, `truth.json` and arrays in `arrays/`.
Answers remain separate from the manifest read for prediction.

3. Produce predictions without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py predict local/parites-centre-demo/inputs/manifest.json --output local/parites-centre-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass creates `predictions.json` and `prediction-seal.json`.
The seal must exist before comparison.

4. Compare sealed predictions with answers.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py compare local/parites-centre-demo/inputs/manifest.json --predictions local/parites-centre-demo/predictions/predictions.json --output local/parites-centre-demo/comparison
$LASTEXITCODE
```

**Check.** Successful comparison creates `comparison.json` and returns `0`.
A scientific refusal can belong to a complete execution with code `0`.
An incomplete set or failed integrity returns `2`; retain its message and files.

5. Read the synthetic report’s states.

```powershell
$comparaison = Get-Content .\local\parites-centre-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, case_count, accepted, reserved_validation, real_physical_cause_demonstrated | ConvertTo-Json
$comparaison.aligned_noiseless_controls | Select-Object case_id, accepted, common_centre_error_pixels | ConvertTo-Json -Depth 4
```

**Check.** Read admission separately from the complete-execution state.
The two controls correspond to `C0/F0/N0`, at both positions.
Their admission qualifies no real image.


### Synthetic result reproduced on 15 December 2026

The clean export uses sources frozen at commit `7e9ad2f`.
Its `754` Git contents are verified; the `16` public FITS files are excluded from this export.
All `166` targeted checks pass: `43` for the new tool and `123` for the retained profile.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases finish with code `0`; sources and inputs remain unchanged.
Benchmark monitoring follows the actual calculation process, not only its launcher.
Commands above show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Synthetic cases | Admitted noiseless, out of 2 | Admitted noisy, out of 6 | Refused, out of 8 |
|---|---:|---:|---:|
| `C0/F0` | 2 | 6 | 0 |
| `C1/F0` | 0 | 0 | 8 |
| `C0/F1` | 0 | 0 | 8 |
| `C1/F1` | 0 | 0 | 8 |

Both `C0/F0/N0` controls are admitted.
Noise alone does not prevent admission of this set’s six noisy `C0/F0` cases.
Cases with separate centres or different widths are refused in this recipe.
The maximum error relative to the shared centre is `0.065499` pixel among eight admitted `C0/F0` cases.
This value is conditional on their admission; it describes neither refused cases nor `C1`.
In `C1`, `common_centre_error_pixels` stays `null`: no true shared centre is defined.

The `288` states include `120` admitted, `48` refused and `120` `not_run_primary_refused` states.
An admitted variant state does not mean that the complete profile is admitted.
The set retains `56` descriptive paired contrasts, without assumed statistical independence.
A contrast is the difference between two cases connected by a planned factor here.
It supplies no new physical evidence.
`reserved_validation=false` and `real_physical_cause_demonstrated=false` remain explicit.
No refusal rate was required; these results relax no criterion.



### Read limits before drawing conclusions

An optimiser searches for parameters to describe an image.
Convergence means its search stops according to its rules; it does not guarantee profile admission.
A residual is the difference between an image value and its prediction.
A variant is a verification fit planned in advance.
The nine variants, refusals and not-run states remain in results.
A not-run state is not a zero measurement.

Compare the two `C0/F0/N0` controls first, then noise, centres, shapes and their combination.
If both controls fail, examine generation and conventions without relaxing thresholds.
Statistics for admitted cases remain conditional on their admission.
In `C1`, describe an offset from the conventional mean, without inventing a shared physical error.
Every unexpected result remains preserved.

This experiment is neither calibration, a false-positive rate nor a moving-object search.
Sensitivity on synthetic inputs demonstrates no real cause.
Milestone `T1` stays open; another profile needs a separate plan and qualification.
The [writing rules](REDACTION-ACCESSIBLE.md) still apply in French and English.

**Short check.** In `C1`, does the guide establish a true shared centre? Answer: no.
It represents only a conventional mean of separate declared centres.
No accessibility audit, beginner trial or overall conformity is claimed.


## 76. Measure four centres without inventing a global point

Delivered version: `0.17.0-alpha.12`, written `0.17.0a12` for Python.

**Goal.** Describe each pixel group independently in an entirely synthetic exercise.
The [independent-parity guide](MESURER-PARITES-INDEPENDANTES.md) provides the complete contract, values and troubleshooting.
The model is new and separate; historical calculations, criteria and results stay preserved.
It does not turn the old nine-variant profile into a profile declared corrected.
The accompanied age-10 goal is not a child trial or verified school level.

### Imagine four light spots

Parity groups pixels by even or odd row and column indices.
Indices start at zero.
Names `p00`, `p01`, `p10`, `p11` use `(row modulo 2, column modulo 2)`.
Modulo `2` gives the remainder after division by two: `0` for even, `1` for odd.
These groups establish no physical colour or stellar identity.

A profile describes how light is distributed around a centre.
Its shape describes its spread; `sigma` is a width expressed in pixels.
A variant is a verification fit planned in advance.
Admission means that all required criteria are satisfied.

![Fictional diagram: each group has its own centre, shape and five variants, without a global position](../images/parites-independantes.svg)

**Read without the image.** Four frames represent the groups, separated for reading.
Each shows its own shape and centre.
Drawing positions are not observed positions.
The five slots are primary, radius `10`, radius `14`, dilated mask and constant background.
They show no presumed admission.
Four groups multiplied by five variants give twenty states; no point combines them.
This is a diagram, not an application screenshot or photograph.

Each variant leaves its centre and shape free.
All five variants must pass to admit a group.
All four groups must pass to admit the complete profile.
A refused primary blocks only its own group’s other four variants.
Other groups remain examined.
A not-run state does not become a zero measurement.
The result contains no mean of centres, cross-group covariance or registration transformation.
Registration relates positions across images; this chapter calculates none.

### Know the recipe before calculation

The open exercise generates `32` fresh arrays of `81 × 81` pixels, with one isolated source each.
Open means the factors and answer construction are known here.
Chapter 75’s arrays are not reused.
The set crosses two centre states, two shapes, two guides and four noise realizations.

| Factor | First state | Second state |
|---|---|---|
| Centre `C` | `C0`: all centres at guide `c0` | `C1`: x−1 for `p00/p11`, x+1 for `p01/p10` |
| Shape `F` | `F0`: circular sigmas `2` throughout | `F1`: sigmas `1,2,3,2` for `p00,p01,p10,p11` |
| Position `P` | `P0`: guide `(40.25,40.75)` | `P1`: guide `(41.60,41.10)` |

Coordinates are written `(x,y)`: column, then row; the point is the decimal separator.
The guide supplies the fit’s start without becoming a global result position.
The constant background is `8000` ADU; ADU is the image’s numerical unit.
The integrated flux coefficient is `200000` ADU per group, distinct from the sum of its sampled pixels.
Generated shapes are circular, with zero correlation.
`N0` has no added noise; `N1`, `N2`, `N3` have Gaussian noise with standard deviation `250` ADU.
Gaussian describes a bell-shaped distribution; standard deviation describes the spread of variations.
A realization is one noise draw.
Seed `2026121507 + 10 × P + N` makes each noisy draw reproducible.
The same noise array serves four `C/F` combinations for each `P/N` pair.
This paired noise does not constitute four independent draws.
The product `2 × 2 × 2 × 4` gives `32` cases: eight noiseless and 24 noisy.

The generator adds light over each pixel’s area with an independent method.
It compares Gauss–Legendre orders `32/64`, with maximum difference `<=0.0001` ADU per pixel after flux scaling.
Order `64` is retained.
Answers stay separate from the manifest read for prediction.
A manifest describes inputs; a seal retains hashes connecting predictions to their files.
A hash is a code calculated from bytes to check their preservation.

### Repeat the three phases separately

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and this delivery’s sources.
Open PowerShell at the project root.
Choose a new tree under `local/`; retain every earlier attempt.
Do not change sources or dependencies between phases.
If `prepare` or `predict` returns `2`, stop the workshop.
Retain the message and files from that incident.
If `compare` returns `2`, read its fields and message to distinguish a failed target from a technical incident.

The monitored pass retains ten minutes, peak below `4` GiB and available memory above `1` GiB.
It also retains more than `3` GiB of disk space.
Commands alone do not replace that external monitoring of the actual calculation process.

1. Declare this workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies to the PowerShell session and its child processes.
Following outputs stay in the `local/` subfolder of that root.

2. Prepare synthetic arrays in a new output.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py prepare local/parites-independantes-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation returns `0` and creates `specification.json`, `manifest.json`, `truth.json` and arrays in `arrays/`.

3. Produce predictions without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py predict local/parites-independantes-demo/inputs/manifest.json --output local/parites-independantes-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass returns `0` and retains `predictions.json`, `prediction-seal.json` and its progress files.
Scientific refusals remain in these files; they do not become missing executions.

4. Compare sealed predictions with each group’s answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py compare local/parites-independantes-demo/inputs/manifest.json --predictions local/parites-independantes-demo/predictions/predictions.json --output local/parites-independantes-demo/comparison
$LASTEXITCODE
```

**Check.** Read `comparison.json` before drawing a conclusion from the exit code.
A complete report can return `2` when `open_targets_passed=false`.
If `comparison.json` is missing, retain the message and partial files before attempting to read the report.

5. Read execution states, targets and limits.

```powershell
$comparaison = Get-Content .\local\parites-independantes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, open_targets_passed, case_count, group_count, variant_state_count | ConvertTo-Json
$comparaison | Select-Object accepted, accepted_centres, maximum_accepted_centre_error_pixels, median_accepted_centre_bias_pixels, median_accepted_centre_bias_norm_pixels | ConvertTo-Json
$comparaison | Select-Object common_centre_defined, intergroup_covariance_available, reserved_validation, real_images_authorized | ConvertTo-Json
```

**Check.** Compare admissions with targets without confusing counts of profiles, groups and states.
Limit values do not change when a target fails.

6. Read the first profile’s four synthetic centres.

```powershell
$predictions = Get-Content .\local\parites-independantes-demo\predictions\predictions.json -Raw | ConvertFrom-Json
$profil = $predictions.results[0].profile
$profil.groups | Select-Object group_id, accepted, centre_native_pixels | ConvertTo-Json -Depth 4
($profil.PSObject.Properties.Name -contains 'centre_native_pixels') | ConvertTo-Json
```

**Check.** JSON identifiers `parity_00`, `parity_01`, `parity_10`, `parity_11` correspond to teaching groups `p00`, `p01`, `p10`, `p11`.
Each group’s coordinates use order `(x,y)`, in native pixels.
The final test returns `false`: no `centre_native_pixels` field exists at the profile’s global level.
A refused or missing group value must not be replaced with zero.


### Exercise result reproduced on 15 December 2026

The clean export uses sources frozen at commit `e0c33658`.
Its `761` Git contents are verified; the `16` public FITS files are excluded from this export.
All `191` targeted checks pass: `68` new checks and `123` from the retained historical profile.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases retain unchanged sources and inputs.
Monitoring follows the actual calculation process, not only the Windows launcher.
Commands show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Synthetic cases | Admitted profiles | Admitted groups |
|---|---:|---:|
| `C0/F0` | 8 / 8 | 32 / 32 |
| `C1/F0` | 8 / 8 | 32 / 32 |
| `C0/F1` | 8 / 8 | 32 / 32 |
| `C1/F1` | 8 / 8 | 32 / 32 |

The report retains `complete=true`, `open_targets_passed=true` and `exit_code=0`.
It counts `32` admitted profiles out of `32` and `128` admitted centres out of `128`.
The maximum error for admitted groups is `0.313180` pixel.
Their median-bias norm is `4.001489e-11` pixel.
If a statistic is `null`, no numerical value is available; it is not zero.
Notation `e-11` means multiply by ten to the power minus eleven.
It writes a very small number without a long row of zeros.
The pooled bias mixes `32` noiseless and `96` noisy centres in this exercise.
Its small value does not mean zero physical bias and can hide differences between factors.
These summaries cover admitted groups, including those within a refused complete profile.
They do not replace refused-group states or create a global position.

The `640` states include `640` admissions, `0` refusals and `0` `not_run_primary_refused` states.
An admitted variant does not mean that its group or complete profile is admitted.
Group positions remain separate; no mean is invented for the old registration.
`common_centre_defined=false`, `intergroup_covariance_available=false` and `real_images_authorized=false` remain explicit.
Open targets are read separately from completeness; no criterion changes after the result.
This exercise is no reserved qualification or demonstration of a real cause.



### Distinguish a complete report from open targets

Targets fixed before calculation are `32` admitted profiles and `128` admitted centres.
Each centre is compared with its own group’s answer, with error `<=0.5` pixel.
The median-bias norm must stay within `<=0.15` pixel.
This bias combines admitted groups’ median `x` and `y` errors; its norm gives its length.
It describes errors without creating a global centre or independent experiments.

`prepare` and `predict` return `0` if their phase is complete and intact, otherwise `2`.
`compare` can retain `complete=true` and return `2` when open targets are not met.
Read `open_targets_passed`, report fields and the message before interpreting that code.
Code `2` therefore does not always mean interruption.
An incomplete set or different hash remains an incident to retain.

The noise proxy is an approximation; weights can change between images.
A lower weighted residual does not, alone, establish a better model.
A residual is the difference between an image value and the model value.
Every limit or unexpected observation stays preserved, without tuning to make known inputs pass.

An open exercise is not a reserved benchmark and grants no real-data receipt.
A reserved benchmark is a separate evaluation set, with answers hidden until predictions are frozen.
No real image, identity, astrometry or instrumental cause is qualified.
Milestone `T1` stays open.
Future per-group registration needs its own references, controls and separate qualification.
No real FITS, USB, catalogue or astronomical network is involved.

**Short check.** Does the model supply the mean of four centres for old registration? Answer: no.
It returns four documented groups without a global point.
The [writing rules](REDACTION-ACCESSIBLE.md) still apply in both languages.
No accessibility audit, beginner trial or overall conformity is claimed.


## 77. Register four groups with three training points and two controls

Version: `0.17.0-alpha.13`, written `0.17.0a13` for Python.

**Goal.** Check four transforms from declared coordinates without calculating a centre from an image.
The [per-group registration guide](RECALER-PAR-GROUPE.md) supplies the complete contract and troubleshooting.
This chapter loads no pixel or FITS and fits no star.
Historical calculations, thresholds and results stay preserved.
The accompanied age-10 goal is not a child trial or verified school level.

### Imagine two transparent sheets

On each sheet, five points have names `F1`, `F2`, `F3`, `C1`, `C2`.
Rigid registration relates sheets by rotation and displacement without changing size or shape.
Three training points `F1/F2/F3` calculate that movement.
Controls `C1/C2` then check it without participating in its calculation.
Names and roles are fixed before analysis.
A label establishes no real object’s identity.

Four groups `parity_00`, `parity_01`, `parity_10`, `parity_11` stay separate.
They use even or odd row and column indices, starting at zero.
Each group obtains its rotation `R` and translation `T`.
`R` is a four-number matrix; `T` is a two-number vector.
The formula is `reference = R × current + T`.
It maps current coordinates into the reference frame, in pixels.
Calculation uses the three training points’ centroid within each group, on current and reference sides.
A centroid is the mean of those three points’ coordinates here.
This internal mean does not mix groups.
No mean of centres or transforms across groups is invented.

![Fictional diagram: F1/F2/F3 form a triangle, C1 stays inside, C2 outside; four R/T remain separate](../images/recalage-par-groupe.svg)

**Read without the image.** Squares represent the three training points of the calculation triangle.
Circle `C1` is inside; diamond `C2` is outside.
Controls check the result without changing the calculated rotation or displacement.
Four frames then carry their own `R/T`; no global point replaces them.
Positions are illustrative, distinct from reserved coordinates and observations.
This drawing represents no successful measurement or application screenshot.

### Read conditions and special cases

An epoch is a set of measurements compared with the reference.
Each group requires five current and five reference measurements declared accepted.
Field `accepted=true` represents that declaration without demonstrating valid pixel fitting.
Both current and reference training triples must form triangles with minimum height `20` pixels.
A residual is the distance between a transformed point and its reference.
Training RMS is the square root of the mean squared training residuals.
RMS must stay within `<=1.5` pixel, as must each control residual.
A complete epoch requires four accepted groups.

A refused group does not remove other groups’ diagnostics.
A refused reference blocks its group at every epoch without usable `R/T`.
Degenerate geometry means training points too nearly aligned to supply the required triangle.
It also makes the group unavailable.
A group refused for excessive residuals retains diagnostic `R/T` without being admitted.
A missing value is not replaced with zero.

`E0` is the reference compared with itself.
The program first requires identical measurements before imposing identity, which changes no coordinate.
This identity is constructed; zero residuals are not an independent check.
A refused reference or invalid geometry does not become accepted at `E0`.

A control outside the triangle receives an extrapolation marker.
This marker describes its position; it does not become a new refusal threshold.
The control retains its residual criterion.

### Understand what is reserved

Internal benchmark coordinates are generated only after stabilized sources are published.
Generation parameters are known; no external certification or generator blindness is claimed.
Predictions and their complete ledger are sealed before comparison with separate answers.
A seal retains hashes; a hash is a code calculated from bytes to check their preservation.
The benchmark contains four scenarios with eight epochs and four groups: `32` epochs and `128` states.
These `128` registration states are not chapter 76’s `128` centres.
Gaussian noise with standard deviation `0.03` pixel is added to coordinates following the fixed recipe.
Gaussian describes a bell-shaped distribution; standard deviation describes the spread of variations.
These different group motions are invented software tests.
They are not a physical Seestar model.

| Planned scenario | What the software must examine |
|---|---|
| `A` | Nominal case: `28` registrations and `7` epochs outside `E0`; mapping error `<=0.5` pixel |
| `B` | Bad `C2` control at `parity_01/E3`, declared accepted; retain other groups |
| `C` | Refused reference `F2` in `parity_10`; group blocked at eight epochs |
| `D` | Defective reference triangle in `parity_11`; group blocked at eight epochs |

Mapping error compares transformed true positions with true reference positions.
It does not measure fitted-pixel error or sky-astrometry accuracy.
These targets are fixed before calculation; no success is presumed.

### Repeat the three phases, then read their states

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and this delivery’s sources.
Open PowerShell at the project root.
Choose a new output under `local/`; retain every previous attempt.
Do not change sources or dependencies between phases.
Generate the benchmark after publishing the source freeze, not during development.

Monitoring retains ten minutes, peak below `4` GiB and available memory above `1` GiB.
It retains more than `3` GiB of disk space and follows the actual calculation process.
Commands alone do not replace this external monitoring.
If `prepare` or `predict` returns `2`, stop the workshop.
Retain its message and partial files.
For `compare`, distinguish a failed target from a technical incident using fields and the message.

1. Declare this workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies to the session and its child processes; outputs stay in its `local/` subfolder.

2. Prepare coordinates only in a new output.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py prepare local/recalage-groupes-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation returns `0` and creates `manifest.json`, separate answers and inputs in `cases/`.
No NPY or FITS is generated.

3. Predict states without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py predict local/recalage-groupes-demo/inputs/manifest.json --output local/recalage-groupes-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass returns `0` and retains `predictions.json`, `prediction-seal.json` and progress files.
The seal must exist before comparison with answers.

4. Compare sealed predictions with answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py compare local/recalage-groupes-demo/inputs/manifest.json --predictions local/recalage-groupes-demo/predictions/predictions.json --output local/recalage-groupes-demo/comparison
$LASTEXITCODE
```

**Check.** Read `comparison.json` before interpreting the exit code.
A complete report can return `2` when coordinate targets fail.
If that file is missing, retain the message and partial files before attempting a read.

5. Read completeness, targets and limits.

```powershell
$comparaison = Get-Content .\local\recalage-groupes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, coordinate_targets_passed, case_count, group_state_count | ConvertTo-Json
$comparaison | Select-Object A_nonreference_accepted_groups, A_nonreference_accepted_epochs, A_true_probe_count, A_maximum_true_probe_error_pixels | ConvertTo-Json
$comparaison | Select-Object coordinate_contract_only, pixel_pipeline_qualified, real_images_authorized, global_transform_defined | ConvertTo-Json
```

**Check.** Counts concern epochs and group states, not measured centres or qualified images.
`coordinate_contract_only=true` stays distinct from pixel or real-image authorizations.

6. Read A-E1’s four separate transforms.

```powershell
$epoque = $comparaison.results | Where-Object case_id -eq 'A-E1'
$epoque.groups | Select-Object group_id, accepted, R, T | ConvertTo-Json -Depth 5
[pscustomobject]@{R_global_present=($epoque.PSObject.Properties.Name -contains 'R'); T_global_present=($epoque.PSObject.Properties.Name -contains 'T')} | ConvertTo-Json
```

**Check.** Each group retains its own `R/T`.
Both `R_global_present` and `T_global_present` return `false`; no global pair is produced.

7. Check E0 markers and A-E1 controls.

```powershell
$reference = $comparaison.results | Where-Object case_id -eq 'A-E0'
$reference.groups | Select-Object group_id, reference_identity_by_definition, independent_control_test_performed | ConvertTo-Json
$epoque.groups[0].controls | Select-Object label, extrapolated, independent_test, residual_pixels | ConvertTo-Json
```

**Check.** Accepted `A-E0` identities are constructed and non-independent.
In `A-E1`, control `C1` is inside and `C2` extrapolated.
An extrapolation marker does not replace reading the residual.



### Coordinate-benchmark result reproduced on 16 December 2026

The clean export uses sources frozen at commit `6e629e15`.
Its `768` Git contents are verified; the `16` public FITS files are excluded from this export.
All `60` targeted checks pass before generating the coordinate-only reserved benchmark.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases retain unchanged sources and inputs.
Monitoring follows the actual calculation process, not only the Windows launcher.
Commands show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Scenario | Admitted epochs | Admitted groups | Refused groups with diagnostics | Unavailable groups |
|---|---:|---:|---:|---:|
| `A` | 8 / 8 | 32 / 32 | 0 | 0 |
| `B` | 7 / 8 | 31 / 32 | 1 | 0 |
| `C` | 0 / 8 | 24 / 32 | 0 | 8 |
| `D` | 0 / 8 | 24 / 32 | 0 | 8 |

The report retains `complete=true`, `coordinate_targets_passed=true` and `exit_code=0`.
An expected-refusal target can pass; passing this benchmark does not mean admitting every state.
For `A` outside `E0`, `28` groups out of `28` and `7` epochs out of `7` are admitted.
Maximum mapping error is `0.087358` pixel across `140` invented true positions.
These positions belong to five points per nominal nonreference group.
This error measures neither sky accuracy nor pixel-based centring.

The report retains `111` admitted, `1` refused and `16` unavailable states.
These counts describe imposed defects; they are not an image-performance rate.
The `14` admitted `E0` identities remain constructed and non-independent.
At `B-E3`, `parity_01` is refused; `C2`’s residual is `7.178130` pixels, above `1.5`.
Its diagnostic `R/T` remain retained; the other three groups are admitted.
In `C`, `parity_10` is unavailable at eight epochs because its reference was refused.
In `D`, `parity_11` is unavailable at eight epochs because its reference triangle is defective.
Unavailable states have no `R/T`, including at `E0`.
A refused group’s diagnostic transforms are not admitted transforms.
Outside controls retain their descriptive marker without a new refusal threshold.
`pixel_pipeline_qualified=false`, `real_images_authorized=false` and `global_transform_defined=false` remain explicit.
No real-image receipt is produced.
Reproducing this now-known benchmark is not a new independent reserved exercise.



### Keep conclusions within the evidence

`prepare` and `predict` return `0` if their phase is complete and intact, otherwise `2`.
`compare` can retain `complete=true` and return `2` when `coordinate_targets_passed=false`.
Read fields and the message before confusing a scientific target failure with interruption.
No failure triggers tuning of the generator or thresholds.

`pixel_pipeline_qualified=false` and `real_images_authorized=false` remain explicit even if all coordinate targets pass.
No real-data receipt is issued.
The pixel pipeline, stellar recovery, identity, astrometry and moving-object detection are not qualified.
Astrometry relates image positions to sky coordinates.
Milestone `T1` stays open.
A fresh image-based reserved exercise must check the complete measurement/registration chain before any real use.
Its training points and controls must be fixed before analysis.
No USB, FITS, catalogue or astronomical network is involved here.

**Short check.** Do zero residuals at `E0` establish precision at other epochs? Answer: no.
The `E0` identity is constructed without an independent check.
The [writing rules](REDACTION-ACCESSIBLE.md) still apply in both languages.
No accessibility audit, beginner trial or overall conformity is claimed.


## 78. Check measurements and registration together on invented images

Version: `0.17.0-alpha.14`, written `0.17.0a14` for Python.

**Goal.** Follow a guided pipeline from synthetic pixels to four controlled registrations.
The [per-group pipeline guide](VALIDER-CHAINE-PAR-GROUPE.md) supplies the complete recipe and troubleshooting.
Images are fresh NPY arrays, a NumPy format storing numbers.
This chapter qualifies no FITS reader or automatic detector.
Guides are supplied before fitting; the program does not search for stars.
Earlier chapters’ models and criteria remain frozen.
The accompanied age-10 pathway is not a child trial or verified school level.

### Follow five invented light spots

Each image contains five synthetic stars named `F1`, `F2`, `F3`, `C1`, `C2`.
A guide is a starting position fixed before measurement.
It uses the planned base motion and rounding `floor(v+0.5)`.
This expression rounds to the nearest integer, taking half units upward here.
No fitted centre or mean across groups supplies the guide.

A profile describes one star within one image.
Each profile contains four measurement groups: `parity_00`, `parity_01`, `parity_10`, `parity_11`.
These parities use even or odd row and column indices, starting at zero.
Each group has its own centre and shape, without demonstrated physical colour.
A variant is a planned verification fit; each group retains five.

The adapter extracts centres and admissions without repeating the fit.
Within each group, `F1/F2/F3` fit rotation `R` and displacement `T`.
`C1/C2` then check registration without participating in its calculation.
Registration relates positions across images without changing size or shape.
Four `R/T` remain separate; no global result is averaged.
The three training points’ internal centroid is a mean within one group.
This mean does not mix groups.

![Explanatory diagram: NPY and guides, group measurements, adaptation and controlled registrations; annulus mask in an inset](../images/chaine-par-groupe.svg)

**Read without the image.** Synthetic images and guides enter fitting.
Centres and admissions then pass through the adapter.
Three F training points fit each `R/T`; two C controls check residuals.
The small inset shows a background annulus; only squares symbolizing one group are masked.
The central disc stays unchanged.
This drawing describes the pipeline, not a produced image, admitted result or application screenshot.

### Count the right objects

| Object | Calculation | Planned count |
|---|---|---:|
| Images | `3` scenes × `8` epochs | `24` |
| Profiles | `24` images × `5` stars | `120` |
| Measurement groups | `120` profiles × `4` groups | `480` |
| Variant states | `480` groups × `5` variants | `2400` |
| Registration states | `24` epochs × `4` groups | `96` |

An epoch is an image compared with the reference within a scene.
A measurement group concerns one star; registration uses several stars within an epoch.
Earlier chapters’ counts are not this new benchmark’s results.

### Understand three scenes and the deliberate defect

Each image measures `384 × 384` pixels, with constant background `8000` ADU.
ADU is the image’s numerical unit, without direct conversion to photons.
The integrated flux coefficient is `200000` ADU per group and star.
This coefficient is not the sum of sampled pixels alone.
Scene `A` uses Gaussian width `2` pixels without added noise.
Scenes `B/C` use widths `1.6,2.1,2.8,2.3` pixels in the four groups’ order.
They add normal noise with standard deviation `250` ADU, drawing a complete array per image.
Gaussian, or normal, describes a bell-shaped form; standard deviation describes its spread.
Historical images, noise and answers are not reused.
The independent generator compares integrations `32/64`, with maximum difference `<=0.0001` ADU before noise and masking.
Integration adds light over pixel area; order `64` is retained.

In `C/E0`, `F2`’s `parity_10` group receives a mask in its background annulus only.
The annulus includes radii `16` to `24` pixels around the guide.
A mask excludes pixels; `NaN` is undefined, not zero.
The central disc is not masked.
Masking the complete disc would also block healthy groups through historical dilation.
Dilation extends the excluded area around relevant pixels.
The NPY reader rejects masks or content outside the fixed contract.

This defect must make background insufficient for one reference group only.
A refused primary retains four not-run variants; no centre is invented.
That group’s registration stays unavailable at eight `C` epochs without replacing the reference.
Other groups remain examined.
These behaviours are targets before calculation, not presumed results.

Answers stay separate; all predictions are sealed before comparison.
During prediction, the program neither reads answers nor calls the generator again.

### Reproduce three phases, then read their results

**Prerequisites.** Use the [installation](../../INSTALL.en.md) dependencies and this delivery’s sources.
Open PowerShell at the project root.
Choose a new tree under `local/`; retain every previous attempt.
Do not change sources or dependencies between phases.
Generate after the published source freeze, not during development.

Each monitored phase retains `600` seconds, peak below `4` GiB and available memory above `1` GiB.
It retains more than `3` GiB of disk space and follows the actual calculation process.
Commands alone do not replace external monitoring.
If `prepare` or `predict` returns `2`, stop the workshop.
Retain its message and partial files.
For `compare`, distinguish a failed target from a technical incident using fields and the message.

1. Declare the workshop’s permitted root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This variable applies to the session and child processes; outputs stay in its `local/` subfolder.

2. Prepare synthetic images in a new output.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py prepare local/chaine-groupes-demo/inputs
$LASTEXITCODE
```

**Check.** Successful preparation returns `0` and creates `manifest.json`, `specification.json`, `truth.json` and arrays in `arrays/`.
No FITS is produced.

3. Measure and register without opening answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py predict local/chaine-groupes-demo/inputs/manifest.json --output local/chaine-groupes-demo/predictions
$LASTEXITCODE
```

**Check.** A complete pass returns `0` and retains `predictions.json`, `prediction-seal.json` and progress files.
Expected refusals remain results; all predictions must be sealed before comparison.

4. Compare sealed predictions with separate answers.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py compare local/chaine-groupes-demo/inputs/manifest.json --predictions local/chaine-groupes-demo/predictions/predictions.json --output local/chaine-groupes-demo/comparison
$LASTEXITCODE
```

**Check.** Read `comparison.json` before interpreting the exit code.
A complete report can return `2` when targets fail.
If this file is missing, retain the message and partial files before attempting a read.

5. Read execution, measurements, registrations and scope separately.

```powershell
$comparaison = Get-Content .\local\chaine-groupes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, synthetic_image_pipeline_targets_passed, synthetic_image_pipeline_qualified, fits_reader_qualified, real_images_authorized | ConvertTo-Json
$comparaison.measurement_counts | Select-Object profiles_total, profiles_accepted, groups_total, groups_accepted, variants_total, variant_states | ConvertTo-Json -Depth 4
$comparaison.registration_state_counts | ConvertTo-Json
$comparaison | Select-Object AB_nonreference_accepted_groups, AB_nonreference_accepted_epochs, AB_true_probe_count, AB_maximum_true_probe_error_pixels, reference_identities | ConvertTo-Json
```

**Check.** FITS and real-data qualifications stay `false`.
Synthetic qualification repeats only this guided domain’s targets.
Measurement groups are not registration states.

6. Read errors and biases by scene and group.

```powershell
$comparaison.centre_metrics | ConvertTo-Json -Depth 6
```

**Check.** Each `A/B` group is evaluated separately with its admitted-centre count.
Do not combine these rows to present a small global bias as physical accuracy.

7. Examine the planned C-E0/F2/parity_10 defect.

```powershell
$predictions = Get-Content .\local\chaine-groupes-demo\predictions\predictions.json -Raw | ConvertFrom-Json
$cas = $predictions.results | Where-Object case_id -eq 'C-E0'
$groupe = $cas.profiles.F2.groups | Where-Object group_id -eq 'parity_10'
$groupe | Select-Object group_id, accepted, status, refusal_reasons | ConvertTo-Json
$groupe.cases | Select-Object case_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$cas.registration.groups | Select-Object group_id, accepted, status, reference_identity_by_definition, pixel_pipeline_qualified, real_images_authorized | ConvertTo-Json
$bloque = $cas.registration.groups | Where-Object group_id -eq 'parity_10'
[pscustomobject]@{R_is_null=($null -eq $bloque.R); T_is_null=($null -eq $bloque.T)} | ConvertTo-Json
```

**Check.** Read the primary and four expected not-run variants.
Internal index `2` identifies `parity_10` in the four groups’ fixed order.
Then read the registration group and its missing `R/T`.
The parent’s limited markers stay distinct from the assembled synthetic qualification.



### Synthetic-image benchmark reproduced on 16 December 2026

The clean export uses sources frozen at commit `e4ee982a`.
Its `773` Git contents are verified; the `16` public FITS files are excluded from this export.
The clean copy gives `91` passed checks before generating the new reserved inputs.
One symbolic-link check is skipped because that link is unavailable in this environment.
The prepared interpreter and dependencies are reused, without a fresh installation in the export.
The three monitored phases retain unchanged sources and inputs; predictions are sealed before answers.
Monitoring follows the actual calculation process, not only the Windows launcher.
Commands show the usual interpreter in `.venv`; the export uses the prepared interpreter’s path.
The same phases and arguments were exercised with that adapted path.

| Scene | Admitted profiles | Admitted measurement groups | Admitted variants | Admitted registrations | Unavailable registrations |
|---|---:|---:|---:|---:|---:|
| `A` | 40 / 40 | 160 / 160 | 800 / 800 | 32 / 32 | 0 |
| `B` | 40 / 40 | 160 / 160 | 800 / 800 | 32 / 32 | 0 |
| `C` | 39 / 40 | 159 / 160 | 795 / 800 | 24 / 32 | 8 |

| Scene / group | Admitted centres | Maximum error, pixel | Median-bias norm, pixel |
|---|---:|---:|---:|
| `A/parity_00` | 40 | 3.080662e-11 | 0.000000 |
| `A/parity_01` | 40 | 4.823324e-12 | 2.842171e-14 |
| `A/parity_10` | 40 | 4.500327e-11 | 1.421085e-14 |
| `A/parity_11` | 40 | 2.592683e-11 | 0.000000 |
| `B/parity_00` | 40 | 0.085299 | 0.006407 |
| `B/parity_01` | 40 | 0.145114 | 0.014643 |
| `B/parity_10` | 40 | 0.317870 | 0.026101 |
| `B/parity_11` | 40 | 0.191413 | 0.018398 |

In total, `119/120` profiles and `479/480` measurement groups are admitted.
Variants include `2395` admissions, `1` refusals and `4` not-run states.
Registrations count `88` admissions and `8` unavailable states.
Read `A/B` errors by scene and group, without a global statistic mixing noise and no noise.
Zeros in `A` belong to this noiseless calculation; they are not zero physical uncertainty.
Notation `e-11`, if present, means multiply by ten to the power minus eleven.
A `null` statistic is not zero; a small value is not zero physical bias.
File `C` rows remain descriptive for centre errors; their targets concern the local defect and its propagation.

Outside `E0`, `A/B` count `56` admitted registrations out of `56` and `14` admitted epochs out of `14`.
Maximum mapping error is `0.310254` pixel across `280` invented true probes.
This error replaces neither centre errors nor training/control residuals.
The `11` admitted `E0` identities are constructed and non-independent.
Deliberately introduced refusals are not a performance rate on real observations.

The report states `complete=true` and `exit_code=0`.
`synthetic_image_pipeline_targets_passed=true` and `synthetic_image_pipeline_qualified=true` describe only this guided NPY domain.
The registration parent retains `pixel_pipeline_qualified=false` for its own coordinate contract.
The new driver evaluates assembly on synthetic images without rewriting that parent marker.
`fits_reader_qualified=false` and `real_images_authorized=false` stay retained without a real-data receipt.
Replaying these now-known answers creates no new independent reserved exercise.



### Read errors, targets and limits

A centre error compares measurement with its own group’s invented answer.
A mapping error compares transformed true positions with true reference positions.
A residual is the distance between a transformed measured point and its measured reference.
These three quantities must stay distinct.
Median bias combines median `x` and `y` errors; its norm gives that vector’s length.
Errors and biases remain separated by scene and group.
A small pooled statistic does not mean zero physical bias.

`E0` reuses its exact measurements as reference.
Accepted identities are constructed without an independent check.
A refused reference does not become admitted through identity.
C controls remain outside calculation; `C2`’s extrapolation marker creates no new threshold.

`complete` describes execution; scientific targets are a separate state.
Code `2` can retain a complete report when targets fail.
`synthetic_image_pipeline_targets_passed` describes only the guided synthetic domain’s targets.
`synthetic_image_pipeline_qualified` repeats the same limited verdict.
Parent markers retain their own scope and are not replaced.
`fits_reader_qualified=false` and `real_images_authorized=false` remain explicit; no real-data receipt is produced.
A complete failed attempt stays preserved without tuning to make known answers pass.

Neither automatic detection, sky accuracy, UTC clock, moving-object search nor real-refusal cause is qualified.
UTC is a time reference; this benchmark checks no clock.
A later real-copy trial needs separate scope and criteria.
Milestone `T1` and the archive survey remain open.

**Short check.** Is the measurement-group count the registration count? Answer: no.
The former concerns stars; the latter concerns epochs and several stars.
The [writing rules](REDACTION-ACCESSIBLE.md) still apply in both languages.
No accessibility audit, beginner trial or overall conformity is claimed.


## 79. Check FITS reading before measuring a synthetic workshop

**Goal.** Check the reader’s cells and values, then follow per-group measurements on eight invented files.
The [per-group FITS-trial guide](ESSAI-FITS-PAR-GROUPE.md) gives contract details and troubleshooting.
The public procedure uses only files created by `qualify-reader` and `demo`.
No personal FITS, USB access or astronomical service is needed.
New real results stay private; the limited real execution is a separate operation.
The accompanied age-10 pathway is not a child trial or verified school level.
Early secondary school remains a separate writing reference, without a verified reading level.

### Imagine a squared sheet in an envelope

A FITS file contains a header and data.
The header describes the file; data contain numbers representing pixels here.
Before measuring a light spot, check that reading preserves its cells and values.
Preflight examines structure before pixels.
The reader then performs one readonly pixel read per frame.
Astropy applies `BSCALE/BZERO` once; the connection then copies values to `float64`.
Astropy is a Python astronomy library; `float64` represents 64-bit floating-point numbers.

| Convention | Meaning |
|---|---|
| `x` | Column, with indices starting at zero |
| `y` | Row, with indices starting at zero |
| NumPy shape | `[NAXIS2,NAXIS1]`, rows then columns |
| Decoded value | `BSCALE × stored value + BZERO`, without applying it twice |

There is no flip, transpose, interpolation, rotation or colour conversion.
Transposing exchanges rows and columns; demosaicing reconstructs a colour image from a mosaic.
The connection performs no demosaicing.
Parities use native indices, not physical orientation inferred from the header.

![Fictional diagram: four reader checks, native reading, open workshop and separate groups; real results stay private](../images/essai-fits-par-groupe.svg)

**Read without the image.** Four checks examine signed integer, scaled integer, floating-point and unsigned integer.
Reading keeps `x=column`, `y=row` and applies scaling once.
The workshop then supplies eight synthetic FITS and guides.
Each star retains four centres; each frame retains four separate registrations.
The real branch shows no result; its public status stays separate from its private report.
This is an explanatory drawing without an invented photograph or application screenshot.

### Distinguish evidence before starting

Chapter 78’s report retains its guided synthetic NPY domain.
NPY is a NumPy numerical-array format; its report does not become a real-data receipt.
The new reader report checks four FITS cases with current sources and dependencies.
The workshop plan describes files, hashes, guides and roles.
A hash is a code calculated from bytes to check preservation.
These three proofs stay separate and must remain intact.
Limited authorization for a real-copy trial does not change that distinction.

Four reader checks have `64` rows and `80` columns.
Asymmetric pattern `3*x+181*y-5000` distinguishes rows and columns.
With scaling `(1,0)`, it stays unchanged; with `(2,100)`, it becomes twice the pattern plus `100`.
The floating-point check uses `3*x+181*y+0.125`.
The unsigned 16-bit check uses `3*x+181*y+32768` without applying the offset twice.
Chosen values are exactly representable; dimensions, axes, parities and descriptors must stay consistent.
A descriptor collects structure information used to check reading.
These software checks qualify neither every FITS variant nor an instrument’s physics.

### Understand the open workshop and its counts

`demo` creates eight synthetic `288 × 288` FITS with five stars and supplied guides.
A guide is a starting position fixed before fitting.
Background is `7000` ADU; ADU is the image’s numerical unit without direct photon conversion.
The integrated flux coefficient is `230000` ADU, distinct from the sum of sampled pixels alone.
Gaussian width is `2.2` pixels; normal noise has standard deviation `150` ADU.
Gaussian, or normal, describes a bell-shaped form; standard deviation describes its spread.
The recipe uses an `erf` integral, a mathematical function, independent of the production model.
This example is open, not a new independent reserved exercise.
Its results must be measured; no admission is presumed.

| Scope object | Calculation | Planned count |
|---|---|---:|
| Frames | `8` files | `8` |
| Profiles | `8 × 5` stars | `40` |
| Measurement groups | `40 × 4` | `160` |
| Variant states | `160 × 5` | `800` |
| Registration states | `8 × 4` | `32` |

These numbers describe processing size, not admitted-result counts.
A profile describes one star in one frame.
Each profile contains four groups named `parity_00`, `parity_01`, `parity_10`, `parity_11`.
They group even or odd row and column indices; they establish no physical colour.
Each group retains its centre, shape and five verification variants.
A not-run state is not a zero measurement.

Parent functions stay frozen: measurement, group adaptation, then registration.
Three training points `F1/F2/F3` fit each rotation and displacement `R/T`.
Controls `C1/C2` check it without participating in calculation.
Registration relates coordinates without changing their scale.
It requires triangle height `>=20` pixels, RMS `<=1.5` pixel and each control `<=1.5` pixel.
RMS is the square root of mean squared training residuals.
A residual is the distance between a transformed point and its reference.
Each group keeps its own `R/T`, without averaging across groups.
The three training points’ centroid remains an internal group mean, without a global point across groups.

An alias is another name for the same measurement.
The plan’s alias table retains guides and historical roles without selecting substitutes.
The connection does not modify parent globals to change their labels.
A refused reference blocks its group at eight epochs without replacement after results.
`E0` reuses its own measurements; its identity is constructed without an independent check.
A control’s extrapolation is descriptive, not a new threshold.

### Run three phases on synthetic files

**Conditions.** Open PowerShell at the project root with the prepared interpreter and dependencies.
[Chapter 78](TUTORIEL.md#78-check-measurements-and-registration-together-on-invented-images) describes the required NPY report.
Use a complete positive report tied to the same parents and dependencies.
This report does not become a receipt authorizing real images.
Choose new outputs; retain earlier runs.
Freeze sources before creating reader cases or workshop files.
Do not change sources, dependencies, guides or thresholds between phases.

External monitoring follows the actual calculation process, not only its Windows launcher.
Each phase is limited to `600` seconds, with a peak below `4` GiB and more than `1` GiB available RAM.
S1 checks also require at least `3` GiB + `512` MiB free disk space.
Available memory must cover the S1 estimate plus `1` GiB.
Commands below do not replace that monitoring.
If a limit or technical check fails, stop and retain the incident.

1. Declare the workshop’s authorized root.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**Check.** This session’s outputs stay under `local/`, in new folders.

2. Check the reader’s four synthetic cases.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py qualify-reader local/fits-par-groupe-demo/reader
$LASTEXITCODE
```

**Check.** A complete check returns `0` and creates `reader-report.json` in the specified output.
If code is `2`, stop before `demo` and retain the message and partial files.

3. Create the open workshop in a new output.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py demo local/fits-par-groupe-demo/demo
$LASTEXITCODE
```

**Check.** Complete generation returns `0` and creates `plan.json` with eight synthetic FITS files and their guides.
These images contain no real observation.

4. Measure the workshop with the two separate proofs.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py measure local/fits-par-groupe-demo/demo/plan.json --reader-report local/fits-par-groupe-demo/reader/reader-report.json --qualification local/chaine-groupes-demo/comparison/comparison.json --output local/fits-par-groupe-demo/measurement
$LASTEXITCODE
```

**Check.** A complete execution returns `0` and produces `measurement.json` in the specified output.
Read scientific refusals; code `0` does not mean every group was accepted.
Code `2` indicates a technical incident or incomplete output; retain evidence and stop.

5. Read the report for the reader’s four checks.

```powershell
$lecture = Get-Content .\local\fits-par-groupe-demo\reader\reader-report.json -Raw | ConvertFrom-Json
$lecture | Select-Object complete, reader_contract_passed, exit_code, sources_unchanged | ConvertTo-Json
$lecture.fixtures | Select-Object name, passed, inputs_unchanged, parity_checks | ConvertTo-Json -Depth 4
```

**Check.** All four cases and their parities must pass; scope stays limited to the synthetic patterns described.

6. Read execution status and quantities actually produced.

```powershell
$mesure = Get-Content .\local\fits-par-groupe-demo\measurement\measurement.json -Raw | ConvertFrom-Json
$mesure | Select-Object complete, execution_complete, products_valid, exit_code, input_kind, inputs_unchanged, sources_unchanged, evidence_unchanged | ConvertTo-Json
$mesure.actual_counts | ConvertTo-Json
$mesure | Select-Object common_centre_defined, global_transform_defined, reference_identity_independent, real_scientific_qualification, identities_confirmed, motion_validated | ConvertTo-Json
```

**Check.** Distinguish produced quantities from admissions; real scientific qualification markers stay `false`.

7. Examine one profile and reference registrations.

```powershell
$pose = $mesure.frames | Where-Object epoch -eq 0
$pose.profiles.F1.groups | Select-Object group_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$pose.profiles.F1.groups[0].cases | Select-Object case_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$pose.registration.groups | Select-Object group_id, accepted, status, refusal_reasons, reference_identity_by_definition, independent_control_test_performed | ConvertTo-Json -Depth 4
```

**Check.** Groups stay separate; a constructed `E0` identity is not an independent check.
For a refusal, read its group and variant reasons.
Do not replace a not-run state with zero.

#### Synthetic results checked on 16 December 2026

Stabilized sources `0baa5b93` were published before the three phases.
The clean export verifies `778` Git contents; it excludes the `16` historical public FITS files.
Targeted tests give `36` passes; the clean copy gives `127` passes and one skipped check.
That check requires a symbolic link unavailable in this Windows environment.
These checks use synthetic data; no inventory test becomes scientific validation.
All three monitored phases return `0`, with sources, inputs and evidence preserved.
Monitoring follows the actual calculation process; commands alone do not provide that guard.
Examples use the `.venv` interpreter; the clean export uses its prepared path with the same phases and arguments.

| Synthetic check or result | Observed report |
|---|---:|
| Reader cases accepted | `4 / 4` |
| Reader parity checks accepted | `16 / 16` |
| Frames processed | `8 / 8` |
| Profiles accepted | `40 / 40` |
| Measurement groups accepted | `160 / 160` |
| Variants accepted | `800 / 800` |
| Group registrations accepted, including reference | `32 / 32` |
| Constructed `E0` reference identities | `4`, without an independent check |

The report gives `input_kind="synthetic"`, `complete=true`, `execution_complete=true`, `products_valid=true` and `exit_code=0`.
`inputs_unchanged`, `sources_unchanged` and `evidence_unchanged` are `true`.
The `32` registrations include `28` states outside `E0` and `4` constructed identities.
No common centre, global transform, confirmed identity or validated motion is produced.
`real_scientific_qualification=false` stays explicit.
These open-workshop admissions establish neither instrumental precision nor performance on real observations.
Known answers do not create a new independent reserve.

A resource pause preceded checks; execution resumed after available disk space was restored.
Two private-launcher incidents are retained locally.
Their corrections concern output folders and the exact list of monitored files.
No engine or threshold changed.

**Public status of the limited real trial.** The authorized trial was executed and is complete.
Sources, copies and evidence are intact.
The report, refusals and new cutouts stay private.
No real scientific qualification, identity or motion is established.
Milestone `T1` stays open.






### Stop on an incident and read limits

If `qualify-reader`, `demo` or `measure` returns `2`, stop the workshop and retain the message and partial files.
A technical incident invalidates products.
Remaining frames retain their non-processing reason without fabricated profiles.
A complete report can return `0` with scientific refusals.
Code `0` therefore guarantees neither admission of every profile nor physical qualification.
Read each group’s reasons and states before interpreting the report.
Do not change guides, reference or thresholds to improve the result.

The procedure and synthetic workshop results are public.
New real admission counts, cutouts, headers, coordinates and personal paths stay private.
The limited real execution receives only the authorized public status with a private report.
Historical public-file exceptions do not publish these new products.

Residuals are internal checks, not absolute sky errors.
Times remain declared; UTC, exposure midpoint and speed are not qualified.
UTC is a time reference; a declared time does not establish a qualified clock.
No identity, new candidate, comet, track, WCS or photometry is qualified.
WCS relates pixels to the sky; photometry measures light.
Milestone `T1` and the archive survey stay open.

**Short check.** Does a complete code-`0` report mean every group is admitted? Answer: no.
A scientific refusal remains useful evidence, separate from a technical incident.
The [writing rules](REDACTION-ACCESSIBLE.md) still apply in both languages.
No accessibility audit, beginner trial or overall conformity is claimed.

## 80. Explain a refusal without repeating the measurement

**Goal.** Understand decisions in a retained report without opening an image or running a fit again.
The [group refusal guide](EXPLIQUER-REFUS-PAR-GROUPE.md) details the contract and troubleshooting.
The public exercise writes fictional JSON states; it creates no pixels and measures no stars.
JSON is a text format that organizes values and lists.
No FITS, NPY, USB access or astronomy service is needed.
The supported path from age 10 remains a goal, without a verified child trial or school level.
The lower-secondary writing reference is separate.

### Imagine a notebook with eight sheets

Imagine eight sheets named `E0` to `E7`.
Each carries five landmarks, split into four separate measurement groups.
Each group contains a primary variant and four planned sensitivities.
A sensitivity checks another configuration; here, we only read its state.

Three landmarks, `F1/F2/F3`, calculate the registration.
Two controls, `C1/C2`, check it without taking part in the calculation.
Registration brings coordinates together with a rotation `R` and a translation `T` specific to each group.
It creates no common centre or global translation across groups.

If a required card is refused in reference `E0`, all eight registrations of its group become unavailable.
A required reference control can also block these eight states.
A control refusal at a later epoch stays separate from this propagation.

![Fictional diagram: two groups blocked by the reference and another registration refused by a later control](../images/expliquer-refus-par-groupe.svg)

**Read without the image.** `E0/F2/parity_01` carries a declared uncertainty of `0.8` pixel; the retained limit is `0.5` pixel.
Its four sensitivities not run are not four new primary causes.
`E0/C2/parity_00/radius_14` carries a declared distance of `0.9` pixel; the limit is `0.5` pixel.
Those two references each block eight registrations, without `R/T`.
Finally, `E5/parity_11/C1` carries a declared residual of `2.4` pixels; the limit is `1.5` pixel.
It refuses another registration, without blocking all eight epochs of that group.
This drawing explains the fictional recipe; it represents no real observation.

### Read a value without inventing a new decision

A value, a limit and a decision are three separate pieces of information.
The recorded decision is authoritative; a number below a limit does not establish admission.
A missing value stays missing, never zero.
Thresholds stay frozen: `0.5` pixel for formal uncertainty and sensitivity distance.
The weighted-residual proxy retains limit `5`, without the pixel unit.
The registration control residual retains limit `1.5` pixel.
A proxy is an indicator; it does not measure an absolute error on the sky.

An unknown reason remains “unmapped”, with its exact text.
The diagnostic guesses neither a physical cause nor a remedy.
An accepted `E0` identity remains constructed by definition, without an independent check.
The extrapolation marker stays descriptive, without a new threshold.
No covariance across groups or absolute uncertainty is inferred.

### Repeat the two phases without images

**Conditions.** Open PowerShell at the project root, with the `.venv` interpreter prepared.
The new tool uses only the Python standard library.
Choose new outputs under `local/`, without a symbolic link or a reparse point.
Keep sources intact; the earlier FITS workshop is not a prerequisite.

External monitoring follows the actual Python process during each phase.
The limit is `600` seconds, with peak memory below `4` GiB and more than `1` GiB of RAM available.
Keep more than `3` GiB of free disk space; stop on an incident and retain evidence.
Commands alone do not provide this monitoring.

1. Create the declared example in a new output folder.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py demo local/refus-par-groupe-demo/fixture
$LASTEXITCODE
```

**Check.** Complete creation returns `0` and writes `fixture.json`.
Its schema is `gar-stellar-parity-refusal-fixture-1`, explicitly without pixels or fitting.

2. Calculate the fingerprint of the only chosen report.

```powershell
$empreinte = (Get-FileHash .\local\refus-par-groupe-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** The SHA-256 fingerprint contains `64` hexadecimal characters representing the file bytes.

3. Diagnose this report into another new output folder.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py diagnose local/refus-par-groupe-demo/fixture/fixture.json --expected-sha $empreinte --output local/refus-par-groupe-demo/diagnostic
$LASTEXITCODE
```

**Check.** A complete diagnostic returns `0` and creates `diagnosis.json`, bilingual `report.md` and `reasons.svg`.
Refusals are retained; `0` does not mean that all measurements are accepted.
Code `2` signals a technical incident; retain its message and partial files.
The diagnostic follows no image, plan, figure or evidence path embedded in the report.

4. Read the counted objects and their states.

```powershell
$diagnostic = Get-Content .\local\refus-par-groupe-demo\diagnostic\diagnosis.json -Raw | ConvertFrom-Json
$diagnostic.counts | ConvertTo-Json
Get-Content .\local\refus-par-groupe-demo\diagnostic\report.md
```

**Check.** Separate processed objects, admissions, refusals and states not run.

### Count the consequences of the declared example

| Expected fictional item or state | Count |
|---|---:|
| Epochs / profiles / measurement groups | `8 / 40 / 160` |
| Variant states | `800` |
| Variants accepted / refused / not run | `794 / 2 / 4` |
| Measurement groups accepted / refused | `158 / 2` |
| Profiles accepted / refused | `38 / 2` |
| Registrations accepted / unavailable / refused | `15 / 16 / 1` |
| Constructed `E0` identities among admissions | `2`, without an independent check |

The `16` inherited unavailable states come from two reference groups, each blocked at eight epochs.
They are not `16` new primary or physical causes.
The four sensitivities not run remain separate states from a measured refusal.
This public example differs from the private real report; its counts describe no real observation.

### JSON result verified on 16 December 2026

Stabilized sources `89ad27cc` were published before execution.
The clean export verifies `783` Git contents, without the `16` historical public FITS files.
Targeted tests give `17` passes and one skipped check, in both the working tree and clean export.
The skipped check requires a symbolic link unavailable in this Windows environment.
It does not become an assumed pass.

Both JSON phases return `0`; their counts match the table above exactly.
PowerShell reads of public outputs were checked.
The clean export uses its prepared interpreter, with the same subcommands and arguments.
`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` and `recorded_decisions_authoritative` are `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed` and `embedded_paths_followed` are `false`.
Sources and the report are intact; no admission criterion is reevaluated.
The two blocked groups retain absent `R/T` at all eight epochs.
The two accepted `E0` identities stay constructed, without an independent check.
The earlier synthetic S2D-10 workshop report was also diagnosed without a recorded refusal, without repeating its calculations.
These JSON checks measure no performance on images or real observations.

**Public status of the real diagnostic.** The authorized diagnostic of the retained JSON was executed and is complete.
State fidelity and intact fingerprints were checked.
New real details, values and charts stay private.
No physical cause, instrumental remedy or new scientific qualification is established.

### Retain limits and unknowns

The diagnostic explains a software rule; it repairs neither a model nor an instrument.
It changes no threshold, guide, reference, engine or historical result.
An incomplete, invalidated or inconsistent report is refused, with an explicit incident.
New real values, coordinates, detailed reasons and figures stay private in ignored `local/`.
Only the fictional example and the authorized generic status are public.

No new measurement, moving-object search, identity, track or UTC qualification is produced.
UTC is a time reference; a declared time does not establish a qualified clock.
`T1` and the archive survey stay open.
No accessibility audit, WCAG conformity, verified school level or beginner trial is claimed.

**Short check.** Does a missing value equal zero? No.
Can a refused required reference control block its whole group at all eight epochs? Yes.
Do those consequences establish their physical cause? No.

## 81. Prepare a hypothesis before running an experiment

**Purpose.** Prepare comparisons to understand T1 blocks, without performing a new measurement.
This step provides only a protocol; experiments H1 to H5 remain `not_executed`.
The application version remains `0.17.0-alpha.16` and its package equivalent remains `0.17.0a16`.
No `gar` command changes.

The [illustrated guide](PREPARER-HYPOTHESES-T1.md) explains the path from age 10 with support.
The [detailed protocol](PROTOCOLE-HYPOTHESES-T1.md) fixes grids, controls, criteria and stop conditions.
These documents follow the [writing rules](REDACTION-ACCESSIBLE.md), without claiming conformity or a completed beginner trial.

### Separate observation, rule and hypothesis

A recorded observation describes what a report contains.
A rule explains how the software refuses a value or group.
A hypothesis proposes a mechanism to compare; it must predict compatible, contrary and inconclusive results.
An explanation of refusal does not establish a physical cause.

**Entirely fictional paper example.** A card declares `9 mm`, with a rule limit of `7 mm`.
This refusal does not prove that the ruler was tilted.
An unchanged reading would contradict this prediction; an unreadable scale would make the comparison inconclusive.
These numbers describe neither T1 nor an experiment performed here.

![Bilingual conceptual diagram: declaration, rule, hypothesis, plan and three possible outcomes; H1 to H5 not executed](../images/hypotheses-t1.svg)

**Read without the image.** The fictional card declares `9 mm`, above a fictional limit of `7 mm`.
The diagram separates this declaration, the refusal rule and a possible hypothesis.
A plan comes before the experiment, with one intervention per comparison and controls.
It retains three outcomes: compatible, contrary and inconclusive within the studied domain.
The last box says “prepared, not executed” for H1 to H5.
This diagram shows no observation or application screenshot.

### Prepare five separate questions

| ID | Prepared question | Limit to retain |
|---|---|---|
| H1 | Does the numerical starting point influence the result? | Keep the guide, window, mask, weights and bounds fixed; do not choose the best start. |
| H2 | Is the centre weakly constrained, with coupled shape and background? | Reoptimize nuisance parameters from the same baseline; check zero displacement. |
| H3 | Does the scalar noise proxy change formal covariance? | Examine the algebraic branch and its residual floor; a decrease alone establishes nothing. |
| H4 | Does a mask or asymmetry change the result? | Compare one factor at a time within the paired matrix; retain the main component centre. |
| H5 | Does geometry amplify an error at the control? | The prepared envelope is diagnostic, without an instrumental-error meaning or an established real cause. |

A control is a comparison case fixed before the experiment.
The five hypotheses can coexist; a small grid gives no cause probability.
Historical limits remain `0.5 pixel` for formal uncertainty and sensitivity, `5` for the weighted residual proxy.
The registration control retains `1.5 pixel`; other criteria stay intact.
Diagnostic tolerances of `1e-3 pixel` and `1e-6` relative objective replace no admission limit.
Relative objective is `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`; every disagreement must be reported before interpretation.

The future bank plans `72` base images of `81×81` pixels, with `8` conditions and `8` noisy realizations per condition.
It also includes one noiseless control per condition.
PCG64 seeds follow `2026121612 + 100*c + r`, for `c=0..7` and `r=0..7`.
H4 plans `32` cells on four bases, including `28` additional derivatives; no image is created here.
Four mask states are crossed with two asymmetry states, with paired comparisons changing only one factor.
The `3×3` dilation applies to the whole native mask, before parity selection; it can remove neighbours from another group.
Its effect alone establishes neither saturation nor blended sources.

### Read only the public protocol

**Conditions.** Open PowerShell at the project root.
These commands read only the public JSON; they follow no path it contains.
They generate no image and run no fit.
No Python, FITS, NPY, USB or astronomical catalogue is required.

1. Load the protocol.

```powershell
$protocole = Get-Content .\docs\protocols\t1-hypotheses.json -Raw | ConvertFrom-Json
```

**Check.** Reading ends without error; a readable document is not scientific evidence.

2. Read its status and versions.

```powershell
$protocole | Select-Object schema, schema_version, status, application_version, experiments_executed, synthetic_images_generated | ConvertTo-Json
```

**Check.** The schema is `gar-t1-hypotheses-protocol`, with document version `1.0` and application version `0.17.0-alpha.16`.
`status` is `not_executed`, `experiments_executed` is `false` and `synthetic_images_generated` is `0`.
These are preparatory declarations, without experiment results.

3. Read the hypotheses and their statuses.

```powershell
$protocole.hypotheses | Select-Object id, status | Format-Table -AutoSize
```

**Check.** Exactly `H1`, `H2`, `H3`, `H4`, `H5` appear, all not executed.

4. Read the bank, interventions and gates.

```powershell
$protocole.common_bank | ConvertTo-Json -Depth 12
$protocole.hypotheses | ConvertTo-Json -Depth 20
$protocole.numerical_comparison | ConvertTo-Json -Depth 8
$protocole.execution_gates | ConvertTo-Json -Depth 12
```

**Check.** Separate the `72` planned bases, the `28` additional H4 derivatives and the `0` generated images.
Compare the content with the detailed protocol before any separately authorized execution lot.

### Retain unknowns and refusals

If the file is missing, check the root and exact path; do not look for a replacement observation.
If a field is missing or different, retain the message and request a protocol review.
An absent field never equals zero.
An inconclusive control leads to “inconclusive within this domain”, with its limits.

No star, reference, guide, role, alias or historical decision is replaced.
No threshold is tuned to make a refusal accepted.
A future execution will have its own plan before results, retaining all controls and incidents.
Real details stay private; public status for this step is limited to “prepared”.
This preparation qualifies neither UTC, physical orientation, identity, motion nor an instrumental cause.
T1, the archive survey, photometry and submissions remain separate work.

**Short check.** A rule explains a decision; it does not establish a cause.
A contrary result must remain visible.
`not_executed` means neither a successful nor a failed experiment: it means the experiment was not executed.

### Document checks of 16 December 2026

The four PowerShell reads above were executed on the public protocol.
They find H1 to H5 not executed, `false` for experiments, `0` generated images and `72` planned bases.
FR/EN commands are identical; prefixes of the previous 80 chapters are retained byte for byte.
The SVG XML was read and its local `760×1280`-pixel render inspected, without clipped text.
A local `380`-pixel column keeps the description readable when the image shrinks.
The first narrow framing clipped the content; the explicit column corrects the review render.
SVG text contrasts are `13.14:1` on the light background and `14.13:1` on white.
Traces remain in `local/s2d12-control/docs/`; these document checks are not scientific experiments.
The review is neither a GitHub reader keyboard trial, a global audit nor a beginner trial.

## 82. Read a noise branch without repeating a fit

**Purpose.** Explain a covariance formula from recorded numbers, without recomputing measurements or their admissions.
The scope corresponds to `0.17.0-alpha.17`; its package equivalent is `0.17.0a17`.
The [illustrated guide](BRANCHES-BRUIT-T1.md) provides the full path.
This step examines G1 and H3 algebra from the [prepared protocol](PROTOCOLE-HYPOTHESES-T1.md#7-h3--separate-proxy-and-residual-floor).
It does not experimentally validate H3 on images.
Other hypotheses and pixel experiments await separate lots.

The path is intended for a beginner, from age 10 with support.
This goal stays separate from the lower secondary school reference; no beginner trial or verified school level is claimed.
Both languages follow the [writing rules](REDACTION-ACCESSIBLE.md).

### Understand the floor before the commands

A proxy is a substitute indicator; here, `s` represents positive noise in ADU.
ADU names the unit of numerical image values.
`RSS` is the dimensionless sum of squared weighted residuals.
A residual is a difference between the model and a data value.
`nu` represents positive degrees of freedom; recorded ratio `r` must match `RSS/nu`.
Covariance describes formal uncertainties and their relationships within a model.
A standard error is the square root of a variance on its diagonal.
It does not guarantee an absolute error on the sky.

For noise factors `f=0.5,1,2`, the conditional prediction is:

```text
K(f,r) = max(f²,r) / max(1,r)
standard error factor = sqrt(K(f,r))
```

`max` chooses the larger number; `sqrt` means square root.
This formula assumes the same pixels, optimum, Jacobian and bounds, with the same active-bound set.
The Jacobian describes how predictions change when parameters change.
An optimum is a point retained by fitting; the audit neither recomputes it nor verifies that it stays fixed.

![Bilingual fictional diagram: proxy, boundary and floor branches; conditional covariance and standard error factors](../images/branches-bruit-t1.svg)

**Read without the image.** Columns follow `f=0.5,1,2`.
For the declared fictional ratio `r=0.0625`, covariance is multiplied by `0.25,1,4`, and standard error by `0.5,1,2`.
At exact boundary `r=1`, the lists become `1,1,4` and `1,1,2`.
At floor `r=4`, both lists are `1,1,1`.
These numbers come from the declared formula, without fitting or image measurement.
Branches have text labels; no conclusion depends on colour.

| Recorded ratio | Branch | Meaning |
|---|---|---|
| `r<1` | `proxy` | The proxy dominates at baseline; the floor can limit its decrease. |
| `r=1` | `boundary` | The value is exactly at the boundary, without reclassification tolerance. |
| `r>1` | `residual_floor` | The floor dominates at baseline; increasing the factor can change branch. |

The audit checks `abs(r-RSS/nu)/max(1,abs(r),abs(RSS/nu)) <= 1e-9`.
This tolerance concerns numerical consistency, never branch reclassification.
It separately examines convergence, rank, conditioning, covariance presence and bounds.
Their statuses remain `met`, `not_met` or `unknown`.
A computable formula is insufficient to establish valid covariance or a physical cause.
The branch stays classified independently of prerequisites; `prediction_applicability` signals their recorded status.
Labels are `recorded_prerequisites_met`, `not_met` and `unknown`.
If these conditions are missing or fail, factors remain conditional formal expressions.

### Prepare the fictional JSON exercise

**Conditions.** Open PowerShell at the root, with the prepared `.venv` interpreter.
The separate tool `examples/audit_stellar_noise_branches.py` uses only the standard library.
No `gar` command is added.
Choose two new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
No FITS, NPY, pixel, USB or catalogue is required.
The tool reads only the named report and follows no path embedded in it.

External monitoring follows the real process: limit `600` seconds, peak memory below `4` GiB.
Before each phase, keep more than `1` GiB available memory and more than `3` GiB free on C:.
These commands do not replace that monitoring; these budgets measure no image performance.

1. Create the declared fictional states.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py demo local/branches-bruit-demo/fixture
$LASTEXITCODE
```

**Check.** Complete creation returns `0` and writes `fixture.json`.
The recipe fixes cycle `r=0.0625/1/4`, `s=8 ADU`, `nu=100` and dimension `9`, or `7` for a constant background.
These values enrich fictional states; they do not result from a new fit.

2. Calculate the fingerprint of the only chosen file.

```powershell
$empreinte = (Get-FileHash .\local\branches-bruit-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** The SHA-256 fingerprint contains `64` hexadecimal characters linked to bytes, without scientific qualification.

3. Audit this JSON into another new output.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py audit local/branches-bruit-demo/fixture/fixture.json --expected-sha $empreinte --output local/branches-bruit-demo/audit
$LASTEXITCODE
```

**Check.** A complete audit returns `0` and writes `audit.json`, bilingual `report.md` and `branches.svg`.
Code `2` signals a technical incident; retain its message and partial products.
Code `0` means complete audit, without general admission or scientific qualification.

4. Read guarantees and retained counts.

```powershell
$audit = Get-Content .\local\branches-bruit-demo\audit\audit.json -Raw | ConvertFrom-Json
$audit | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, recorded_decisions_authoritative, criteria_reevaluated, pixels_read, fit_performed, embedded_paths_followed, covariance_recomputed, fixed_optimum_verified | ConvertTo-Json
$audit.counts | ConvertTo-Json -Depth 8
$audit.algebra_controls | ConvertTo-Json -Depth 8
Get-Content .\local\branches-bruit-demo\audit\report.md
```

**Check.** The expected schema is `gar-stellar-noise-branch-audit-1`.
`covariance_recomputed` and `fixed_optimum_verified` remain `false`: no recomputed covariance or demonstrated fixed optimum.
Within rows, `covariance_relation_verified` also remains `false`.
Separate audit states, branches, decisions and numerical conditions.

5. Read factors and states without factors.

```powershell
$audit.rows | Select-Object -First 3 | ConvertTo-Json -Depth 12
$audit.rows | Where-Object audit_state -ne 'classified' | ConvertTo-Json -Depth 12
```

**Check.** `classified` has a branch; `missing_fields` retains missing fields; `not_run` retains states not executed.
Covariance and standard error factors stay separate, in the order `0.5,1,2`.

### Retain refusals, absences and limits

In a complete audit, the `800` planned states stay counted, including states not executed after a refused primary.
A state not executed does not become a new failed fit.
Absence never equals zero; an unknown condition does not become satisfied.
A different fingerprint, inconsistent ratio, duplicate or incomplete report requires an explicit incident.
If the output exists, choose another new folder without deleting the previous one.

Declared scalar controls use `J0=1`, `nu=1`, raw RSS `4`.
This raw RSS differs from the weighted RSS described above.
For `f=0.5,1,2`, the formula gives `[4,4,4]` from base proxy `1`, and `[16,64,256]` from proxy `8`.
These calculations explain an algebraic identity, without validating an instrument or H3 on images.

No historical threshold, engine, guide, role, reference, alias, score or decision is changed.
Historical limits of `0.5 pixel`, `5` for the weighted residual proxy and `1.5 pixel` stay retained.
No factor is used to readmit a measurement or predict its admission.
Real details stay private; the public illustration and exercise are fictional.
T1 and the archive survey stay open.

**Short check.** Dividing covariance by four divides standard error by two, under the fixed conditions.
A floor can prevent that decrease.
The conditional formula does not establish that these conditions hold.

### Public results verified on 16 December 2026

Corrected code `19be922` was published before the reruns from a clean copy; both fictional phases return `0`.
After confirming that tests had ended, the coordinator reran the demo, then the audits, strictly in sequence.
An initial orchestration had overlapped tests and auditing; that sequence was invalidated.
The counts below come only from the final reruns.
PowerShell reads of public outputs were checked, without rerunning the audit.

| Item in the fictional example | Observed count |
|---|---:|
| Variant states | `800` |
| Classified / missing fields / not executed | `796 / 0 / 4` |
| Proxy / boundary / floor branches | `266 / 265 / 265` |
| Decisions accepted / refused / not executed after primary | `794 / 2 / 4` |
| Numerical conditions met / unmet / unknown | `3980 / 0 / 20` |

Conditions are separate items: five per state, with `20` unknowns for the four states not executed.
These unknowns are not new failed fits.
Scalar controls recover `[4,4,4]` and `[16,64,256]`, with `answers_match=true` and `fit_performed=false`.
`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` and `recorded_decisions_authoritative` are `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed`, `embedded_paths_followed`, `covariance_recomputed` and `fixed_optimum_verified` are `false`.
Refusals stay retained; these factors alone demonstrate no hypothetical condition.

Final targeted tests give `28` passes and one skipped Windows check, lacking symbolic-link privilege (error `1314`).
An initial run encountered a setup error: the JSON guard refused a fictional `.fit` name.
The setup was corrected; no image was read or created for these tests.
The skipped check does not become an assumed pass.
The first real JSON audit had stopped on bound flags serialized as `0.0`.
The correction handles this format without modifying values, decisions or historical engines.

**Generic real status.** The audit of the only authorized real JSON is now complete, without reading pixels.
Its details stay private; this read does not experimentally validate H3 or establish a physical cause.

The previous `81` chapters stay retained byte for byte.
The five PowerShell blocks are identical between languages and between guide and tutorial; all ten local guide targets exist.
The SVG XML is readable; its local `760×1280`-pixel and `380`-pixel-column renders were inspected.
No text is clipped; the description retains its size when the image shrinks.
SVG text contrasts are `13.14:1` on the light background and `14.13:1` on white.
Traces stay in `local/s2d13-control/docs/`.
This result covers no GitHub reader keyboard review, global accessibility audit, beginner trial or result on real images.

## 83. Compare internal starts without choosing a winner

**Purpose.** Compare five starts of the same calculation on a synthetic bank, retaining every answer.
This path accompanies `0.17.0-alpha.18`, package equivalent `0.17.0a18`.
The [illustrated guide](DEPARTS-NUMERIQUES-T1.md) presents the full path.
This step examines H1 from the [prepared protocol](PROTOCOLE-HYPOTHESES-T1.md#5-h1--change-only-the-internal-start).
Planned workloads and observed results are separated below.

The path is intended for a beginner, from age 10 with support.
This goal stays separate from the lower secondary school reference; no beginner trial or verified school level is claimed.
Both languages follow the [writing rules](REDACTION-ACCESSIBLE.md).

### Retain the guide, change only the start

A fit seeks parameters that reduce the difference between model and data.
The guide selects the pixel window; its location stays fixed.
The internal start gives the calculation an initial value, without moving the guide or window.
The five offsets are `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` and `(0,1)` pixels, in this order.
Retained pixels, mask, weights, noise, median, bounds, initial shape and solver stay identical.
A solver is a numerical search method; a bound limits a parameter.

![Bilingual conceptual diagram: same guide and data, five starts, five retained answers and ten pairs](../images/departs-numeriques-t1.svg)

**Read without the image.** A box contains the fixed guide and data.
Five cards show offsets `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` and `(0,1)` pixels.
All five results are retained, then all ten unordered pairs are compared.
Agreement, disagreement, failure and bounds stay separate; no winning answer is selected.
The diagram shows no observation, application screenshot, measured centre or solver result.

The tool clones `_fit_case` from its syntax tree, a representation of code structure.
It changes only the two initial centre constants; the other three initialization components stay identical.
After restoring those constants, the whole tree must match the parent, excluding text positions.
Global dictionary copies stay separate, without modifying a shared object.
Sources, parameters, arrays and the parent function are checked before and after.

### Fix the bank before results

The generator uses separable Gaussian integrals with `math.erf`, independently of the production PRF.
The PRF describes the response of a light point within pixels.
The plan is public and known: answer separation is not a blind study.
No real photograph, FITS, USB or astronomical request is involved.
Synthetic NPY arrays use float64; NPY is a numerical-array format.

| Fixed item | Value |
|---|---|
| Bases / dimensions | `72` bases of `81×81` pixels |
| Background / normal noise | `8000 ADU` / sigma `250 ADU` |
| Phases | `(40.25,40.75)` and `(40.65,40.10)` pixels |
| Widths / coefficients per group | `1.6/2.8` pixels / `80000/200000 ADU`, without an added factor of four |
| `00/01/10/11` offsets | `(-0.2,0.1)`, `(0.3,-0.2)`, `(0.1,0.4)`, `(-0.3,-0.1)` pixels |
| Condition | `c=4*p+2*w+f`, indices `p,w,f` from `0` to `1` |
| PCG64 seed | `2026121612+100*c+r`, `c=0..7`, `r=0..7` |
| Guide | `floor(phase+0.5)`, before group offsets |

ADU is the unit of numerical values; `floor` takes the lower integer.
Each condition has eight noisy realizations, then one noiseless control.
The true centre belongs to each group, without a common centre; no H4 derivative is added.

| Planned workload | Count |
|---|---:|
| Batches / problems | `8 / 288` |
| Primary fits per batch | `180` |
| Primary fits through clones | `1440` |
| Direct parent controls | `16` |
| Total reserved fits | `1456` |
| Pairs per problem / total pairs | `10 / 2880` |

These primary cases are not complete D7 profiles with five variants.
Direct controls use `c=0`, then `7`, realization `r=0`, then noiseless, and all four groups.
They compare the parent with already recorded zero results, without another clone call.
Structures, statuses, reasons and integers require exact correspondence; finite numbers: `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
An inconsistency blocks the batch and later batches, with every reason retained.

### Prepare, predict, seal, compare

**Conditions.** Publish code and seal the environment before the first reserved batch.
Use PowerShell at the root, with Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Photutils `3.1.1` and Astropy `7.2.0`.
Retain fingerprints of the interpreter and distribution executables, plus the BLAS configuration.
BLAS supplies numerical calculations; requesting one thread through an environment variable does not guarantee its application.
Choose new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
No `gar` command is added.

External monitoring follows each real process, with sequential phases and a `600`-second limit per phase.
Keep peak memory below `4` GiB, more than `1` GiB available and more than `3` GiB free on C:.
Commands do not replace this monitoring; sources stay fixed throughout the eight batches.

1. Prepare the synthetic bank.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

**Check.** Complete preparation returns `0`, with `manifest.json`, `generation.json`, `truth.json` and `72` files `images/*.npy`.
Truth contains separated answers; do not open or hash it during predictions.
Its declared fingerprint is sufficient before results are sealed.

2. Predict all eight batches in the fixed order.

```powershell
foreach ($condition in 0..7) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**Check.** Each complete batch returns `0` and creates `predictions.json`, `prediction-seal.json` and `progress.jsonl`.
It reads only the manifest and its nine explicitly chosen NPY files, without reading or hashing truth.
The seal links each prediction’s content to its fingerprint before answer access.
Any code `2` or interruption stops the sequence; retain messages and partial products.

3. Compare all eight sealed predictions.

```powershell
$predictions = @(0..7 | ForEach-Object { "local/departs-numeriques/predict-$_" })
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py compare local/departs-numeriques/bank --predictions $predictions --output local/departs-numeriques/comparison
$LASTEXITCODE
```

**Check.** All eight seals are checked before opening truth.
A complete comparison returns `0`, with `comparison.json`, bilingual `report.md` and `starts.svg`.
Code `0` means a technically complete ledger; H1 can remain inconclusive.

4. Read counts and limits.

```powershell
$comparaison = Get-Content .\local\departs-numeriques\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, truth_opened, truth_opened_after_eight_verified_seals, native_modules_imported_by_compare, blind_study, best_start_selected, mean_centre_computed, historical_decisions_changed, instrumental_precision_qualified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 8
$comparaison.comparator_controls | Select-Object control_id, expected_categories, observed_categories, answers_match, solver_called | ConvertTo-Json -Depth 8
$comparaison.problems | Select-Object -First 1 | ConvertTo-Json -Depth 12
Get-Content .\local\departs-numeriques\comparison\report.md
```

**Check.** The schema is `gar-stellar-start-comparison-1`.
`blind_study`, `best_start_selected`, `mean_centre_computed` and `historical_decisions_changed` remain `false`.
Bank and prediction schemas are `gar-stellar-start-bank-1` and `gar-stellar-start-prediction-1`.
An absent field stays absent, never zero.

### Compare every pair without selecting

Euclidean centre distance uses `1e-3 pixel`; the `weighted_rss` objective uses `1e-6` relative.
Relative difference is `abs(a-b)/max(1,abs(a),abs(b))`; equality at the tolerance stays within agreement.
The `RSS/nu` ratio does not replace the objective and historical admission thresholds stay retained.

| Exact category | Reading |
|---|---|
| `agreement` | Centre and objective within tolerances |
| `centre_and_objective_disagreement` | Different centre and objective |
| `equivalent_objective_different_centres` | Equivalent objective, different centres |
| `centre_equivalent_objective_disagreement` | Equivalent centres, different objectives |
| `start_dependent_failure` | Convergence failure for one of the two starts |
| `both_failed` | Two failures, without interpreting their centre difference |
| `missing_fields` | Required fields absent, without invented values |

The `active_bounds_present` field stays separate.
Bounds, failures and mixed patterns can leave H1 inconclusive.
A converged but refused case stays compared when its fields exist; its refusal is not cancelled.
Distances to truth stay descriptive for each start, without a new threshold.

The negative control declares five centres `(0,0)` and objectives `1`.
The positive control declares four centres `(0,0)`, one `(0.01,0)`, four objectives `1` and one `2`.
They check classification across all ten pairs, not the existence of several solver minima.
No best start, mean centre, global optimum, uniqueness, probability or instrumental precision is inferred.
Agreement on this grid qualifies no real image, identity, orientation, clock or motion.

Retain any technical incident, inconsistent direct control, modified source, different seal, interruption and incomplete product.
A correction after reserved execution begins requires a documented incident and a new freeze.
Do not delete an experiment or use answers to tune parameters, selection or thresholds.
H2, experimental H3, H4 and H5 stay separate; T1 and the archive survey stay open.

**Short check.** Five starts give ten pairs; no winner is selected.
Another start does not readmit an earlier refusal.
Local agreement does not prove a global optimum.

### Results observed on the synthetic bank

Freeze `7c241e5` was published before preparation and reserved predictions.
An initial test run gave `31` passes and one failure.
The test expected zero-count categories to be omitted; only this expectation was corrected, without modifying the program.
After publication, all `32` targeted tests pass, with no skipped check.

Preparation created `72` synthetic NPY files and returned `0`.
All eight sequential predictions and the final comparison return `0`.
All `16` direct controls match the parent under the fixed criterion.
All eight predictions were sealed before truth was opened.

| Item observed in `comparison.json` | Count |
|---|---:|
| Primary fits through clones | `1440` |
| Direct parent controls | `16` |
| Problems / pairs | `288 / 2880` |
| Pairs in agreement | `2880` |
| Each of the six other pair categories | `0` |
| Primary-case decisions: accepted / refused | `1425 / 15` |
| Pairs with active bounds / limited interpretation | `0 / 0` |
| Maximum centre difference within a pair | approximately `1.25959639e-4 pixel` |
| Maximum relative objective difference within a pair | approximately `1.52839404e-9` |

Internal review confirmed these counts and all `16` controls, without repeating fits.
The `15` refusals remain retained; agreement between starts does not readmit them.
All carry `weak_valid_pixel_peak_in_parity`, meaning a valid peak too low under the group criterion.
All `1440` cases converge, with rank `9` and covariance present; these observations do not qualify absolute precision.
Declared controls recover their categories, with `answers_match=true` and `solver_called=false`.
The negative gives ten agreements; the positive gives six agreements and four centre-and-objective disagreements.
They verify the comparator, not several solver minima.

`complete`, `products_valid`, `sources_unchanged` and `inputs_unchanged` are `true` at the final integrity check.
`truth_opened_after_eight_verified_seals` is `true`; `native_modules_imported_by_compare` is `false`.
The comparator uses the standard library; native numerical calculations remain limited to tests, preparation and predictions.
`blind_study`, `best_start_selected`, `mean_centre_computed`, `historical_decisions_changed` and `instrumental_precision_qualified` are `false`.

These agreements weaken H1 within this synthetic grid, for the five starts and fixed tolerances.
They do not refute H1 elsewhere or explain real T1 blocks.
They establish neither a global optimum, uniqueness, instrumental precision nor a physical cause.
For `c0-r0/parity_00`, start `(0,0)` is approximately `0.186355 pixel` from the synthetic true centre.
The recorded maximum across all `1440` primary cases, accepted or refused, is approximately `0.778286 pixel`.
This distance to truth is not the formal uncertainty used for admission.
This recorded descriptive distance adds no admission threshold or precision qualification.
It answers a different question from agreement between starts.

PowerShell reads of synthetic outputs were checked, without rerunning calculations.
The previous `82` chapters stay retained byte for byte; all four PowerShell blocks are identical across all four supports.
All ten local guide targets exist; H1 and S2D-14 anchors match their headings.
The SVG is well-formed XML; its local `760×1160`-pixel and `380`-pixel-column renders were inspected.
No text is clipped; the description retains its size when the image shrinks.
Text contrasts are `13.14:1` on the light background and `14.13:1` on white.
Evidence stays in `local/s2d14-control/docs/`.
This review is not a GitHub reader keyboard trial, global accessibility audit or beginner trial.

## 84. Reproduce a case before a limited start comparison

**Purpose.** Check full reproduction, then compare five starts without choosing a winner.
This path accompanies `0.17.0-alpha.19`, package equivalent `0.17.0a19`.
The [illustrated guide](DEPARTS-REELS-LIMITES-T1.md) details the limited S2D-15 contract and its stops.
The planned real experiment targets two primary problems already designated from known blocks, without replacement.
This known exploratory selection is neither a blind study nor a general performance estimate.
This public exercise uses only a new fictional workshop; contractual workloads and observed results are separated.

The path is intended for a beginner, from age 10 with support.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
Both languages follow the [writing rules](REDACTION-ACCESSIBLE.md).
No real observation path, coordinate, detailed result or media is supplied.
No USB access, catalogue, additional observation copy or D: write is required.

### Check three complete results

The guide selects the pixel window; the internal start gives the calculation an initial value.
The guide, pixels, native mask, weights, noise, bounds and solver stay fixed.
The five starts are `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` and `(0,1)` pixels, in this order.
Before any interpretation, the zero clone, direct parent D7 call and receipt case must be equivalent.
A clone is a controlled copy of the calculation function.
The H14 method changes only the two initial centre constants in the syntax tree of `_fit_case`.
After restoration, the whole tree must match the parent, excluding text positions.
Parameters stay `primary`, radius `12`, planar background, with identical other initialization components, weights and bounds.
No shared object or historical engine is modified.

Structures, reasons, statuses and integers must be identical.
Finite numbers use `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
No inconvenient field is removed to make complete results match.
A disagreement blocks interpretation, retaining differences and unexecuted cases.

![Entirely fictional diagram: zero-parent-receipt check, two problems, five starts and twenty planned pairs](../images/departs-reels-limites-t1.svg)

**Read without the image.** The workshop uses a fictional FITS of `96×98` pixels and two problems from groups `00/11`.
The gate checks the zero clone, direct parent and complete fictional receipt.
Each problem retains five starts; the probe plans ten clones, two direct controls and twenty pairs.
A failed gate stops interpretation; no winner or mean centre is selected.
This diagram contains no real data, measured result or application screenshot.

### Retain coordinates and provenance

FITS is a scientific image format; descriptor prereading checks dimensions, format and limits before pixels.
Unchanged reader S1 retains the complete native array and applies `BSCALE/BZERO` only once.
These fields define numerical value conversion.
After decoding, descriptor and dimensions must be identical.
The global reference stays `x=column`, `y=row`, without resetting the origin for parity.
D7 takes its cutout around the same guide without changing this reference frame.
No flip, demosaicing, resampling, colour conversion or PNG view intervenes in reading.

Plan, receipt and copy are pinned and checked before and after; no other embedded path is followed.
An inaccessible copy, different fingerprint, absence or ambiguous reference requires a stop, without substitution.
Sources and actually loaded modules are checked with their `__file__` location.
A module from another copy is refused.
For `gar.__init__`, only a `__version__` literal difference can be explained by comparing fingerprints in memory.
No normalized file is written or executed; historical sources stay intact.
Additional current imports are pinned and the absence of an old fingerprint stays explicit.
This current profile requalifies no S1/D9/D10 receipt; global D10 gates are neither called nor bypassed.

### Declare the workshop and workload

| Entirely fictional item | Fixed value |
|---|---|
| Dimensions / phase | `96×98` pixels / `(48.2,48.4)` pixels |
| Width / coefficient / background | sigma `2.1 pixels` / `200000 ADU` / `8000 ADU` |
| Added noise | None |
| `00/01/10/11` offsets | `(-0.1,0.2)`, `(0.2,-0.1)`, `(0.15,0.05)`, `(-0.2,-0.15)` pixels |
| Selected groups / guide | `00/11` / `(48,48)` pixels |

ADU is the unit of numerical values; phase precedes group offsets.
The independent H14 `erf` generator reuses none of the earlier `72` reserved bases.
The demo creates its fictional two-case receipt, after two direct D7 calls and one decode.
This receipt is not a fake D10 ledger of `800` measurements.

| Planned workload | Fictional demo | Probe of a limited plan |
|---|---:|---:|
| Problems / clones | `2 / 0` | `2 / 10` |
| Direct D7 calls | `2` | `2` |
| Total fits | `2` | `12` |
| Native decodes | `1` | `1` |
| Compared pairs | None | `20` |

The two demo calls are not included in the probe’s twelve fits.
The probe retains ten pairs per problem, without another sensitivity, dilated mask, profile or registration.
No `R/T`, association, candidate or large processing is produced.
These numbers describe the contract, without publishing an observed real count.

### Run only the fictional plan

**Conditions.** Publish and seal code, then open PowerShell at the root with the specified `.venv` interpreter.
Reproduce this workshop from a clean copy of commit `6c117c0b2daa89686e81372cc9b2dcd6710d0f18`, canonical version `0.17.0-alpha.19`.
The version check refuses this frozen recipe when combined with newer application metadata.
Fixed versions are Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` and Pillow `13.0.0`.
Retain fingerprints of libraries, interpreter and sources, with numerical configuration.
Choose two new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
No `gar` command is added.

Monitor each real process, with sequential phases and a `600`-second limit per phase.
Keep peak memory below `4` GiB, more than `1` GiB available and more than `3` GiB free on C:.
Commands do not replace external monitoring; requesting one thread does not guarantee its application.

1. Create the fictional workshop.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py demo local/departs-limites-demo/fixture
$LASTEXITCODE
```

**Check.** A complete demo returns `0`, with `demo.fit`, `synthetic-receipt.json` and `plan.json`.
The plan designates only these fictional inputs.

2. Calculate the fingerprint of the only chosen fictional plan.

```powershell
$empreinte = (Get-FileHash .\local\departs-limites-demo\fixture\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** The SHA-256 fingerprint contains `64` hexadecimal characters linked to plan bytes.
Do not replace this plan with a real observation plan when following this public exercise.

3. Compare starts from the fictional plan.

```powershell
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py probe local/departs-limites-demo/fixture/plan.json --expected-plan-sha $empreinte --output local/departs-limites-demo/probe
$LASTEXITCODE
```

**Check.** A complete probe returns `0`, with `probe.json`, bilingual `report.md`, `starts.svg` and `progress.jsonl`.
Code `0` means a complete ledger, without global scientific qualification.
Code `2` signals an incident or incomplete product; retain messages, possible `failure.json` and partial products.

4. Read fictional counts and gates.

```powershell
$probe = Get-Content .\local\departs-limites-demo\probe\probe.json -Raw | ConvertFrom-Json
$probe | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, historical_decisions_changed, best_start_selected, mean_centre_computed, old_receipts_requalified, D10_gates_invoked, D10_gates_bypassed | ConvertTo-Json
$probe.counts | ConvertTo-Json -Depth 8
$probe.reproduction | ConvertTo-Json -Depth 12
Get-Content .\local\departs-limites-demo\probe\report.md
```

**Check.** The schema is `gar-real-stellar-start-probe-1`, even for the fictional workshop.
`reproduction.all_zero_direct_historical_match` must be `true` before any interpretation.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` and `D10_gates_bypassed` remain `false`.
An absent field stays absent, never zero.

### Retain limits and refusals

Tolerances are `1e-3 pixel` for centre distance and `1e-6` relative for `weighted_rss`.
Relative difference is `abs(a-b)/max(1,abs(a),abs(b))`; equality at the tolerance stays within agreement.
These markers replace no historical admission threshold.
Convergence, bounds, covariance, refusals and missing fields stay separate from start differences.
All comparable cases, even refused but converged, stay retained without readmission.

Agreement would weaken H1 only within the tested domain, without establishing H2 or a physical cause.
Disagreement can remain inconclusive or coexist with other mechanisms.
No best start, mean centre, global optimum, instrumental precision, identity or motion is inferred.
No absolute true centre is available for the real experiment; no distance to real truth or cause probability is produced.
Real data, positions, descriptors, results and media stay private; only generic status can be public.

Retain any source, module, fingerprint, descriptor or dimension difference, as well as unexecuted cases and reasons.
An inconsistent zero-parent-receipt check blocks interpretation; do not add a spare reference, guide or copy.
Retain partial products and incidents; do not delete an earlier output.
No tuning after the real experiment starts; historical engines, scores and decisions stay preserved.
The rest of T1 and the archive survey await their gates.

**Short check.** The new diagnostic does not requalify an old receipt.
A version explained in memory modifies no file.
Agreement between starts does not establish a physical cause.

### Public results of the fictional workshop

Executions use freeze `6c117c0`, with historical sources and engines retained.
All `33` targeted tests pass on the first run, with no skipped check.
The fictional demo and probe are complete and return `0`, after sequential phases.
The demo performs two direct calls and one fictional decode; those calls are not included within the probe.

| Item observed in the fictional probe | Count |
|---|---:|
| Fits through clones / direct controls | `10 / 2` |
| Total fits | `12` |
| Problems / pairs | `2 / 20` |
| Native decodes / decode attempts | `1 / 1` |
| Pairs in agreement | `20` |
| Each of the six other pair categories | `0` |
| Clone-case decisions: accepted / refused | `10 / 0` |
| Pairs with active bounds / limited interpretation | `0 / 0` |

Both full zero-clone/direct-parent/fictional-receipt gates are satisfied.
Internal review confirmed these counts and both complete gates, without repeating fits.
`reproduction.all_zero_direct_historical_match`, `complete`, `products_valid`, `sources_unchanged` and `inputs_unchanged` are `true`.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` and `D10_gates_bypassed` are `false`.
These counts concern only the new fictional workshop; they are not a success rate on real observations.
They establish neither H2, physical cause, precision, identity nor motion.

**Public status of the limited real experiment: complete.** Its evidence, data and detailed results stay private.
This status indicates technical completeness, without requalifying old receipts.
It qualifies neither a UTC clock, identity, motion nor instrumental precision.

PowerShell reads of fictional outputs were checked, without rerunning calculations.
The previous `83` chapters are retained byte for byte; all four PowerShell blocks are identical across all four supports.
All ten local guide targets exist; S2D-15 anchors match their headings.
The SVG is well-formed XML; its local `760×1230`-pixel and `380`-pixel-column renders were inspected.
No text is clipped; the description retains its size when the image shrinks.
Text contrasts are `13.14:1` on the light background and `14.13:1` on white.
Document evidence stays in `local/s2d15-control/docs/`.
This review is not a GitHub reader keyboard trial, global accessibility audit or beginner trial.

## 85. Fix the centre and profile nuisance parameters

**Purpose.** Examine compensation between centre, shape and background on four known fictional bases.
This path accompanies `0.17.0-alpha.20`, package equivalent `0.17.0a20`.
The [illustrated guide](PROFILER-INFORMATION-CENTRE-T1.md) details H2, local calculations and stop gates.
**Execution status: complete on the known fictional bank.** Observed results are separated from the planned workload.

The path is intended for a beginner, from age 10 with support.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
Both languages follow the [writing rules](REDACTION-ACCESSIBLE.md).
The bank is known; this is neither a blind study nor independent data validation.
No real image, FITS, USB, astronomical request or D: write is involved.
All four H2 commands neither read nor hash truth, even during assembly.

### Retain the imposed centre, let shape and background respond

A profile fixes the centre and adjusts other permitted parameters.
Here, shape and background are nuisances: model parameters that are not the centre being studied.
They are not errors to remove.
The grid centre is the already retained H14 fitted centre, never generator truth.
Each axis takes `[-0.5,-0.25,0,0.25,0.5] pixel` around this baseline.
A baseline is the reference result retained before the new calculation.
No free-centre fit is performed.
A cell outside historical bounds `guide±6 pixels` stays not executable, without relocation or replacement.

![Fictional conceptual diagram: twenty-five-cell grid around the retained centre, sixteen zeros before other cells](../images/profil-information-centre-t1.svg)

**Read without the image.** The grid has five rows and five columns of relative pixel offsets.
Its `(0,0)` cell carries the retained fitted centre, not known truth.
Within each cell, the centre stays fixed while shape and background are adjusted locally.
All sixteen zeros run before other cells; one failure blocks the other `384` cells.
Zeros belong to the total of `400`, without double counting.
This diagram contains no measured surface, photograph or application screenshot.

### Fix problems and gates

Bases, in order, are `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless`.
Each base retains native `00/01/10/11` groups, anchored to sealed H14 zero-start results.
The guide, native window, radius `12`, global indices, native mask before parity, pixels and background columns stay fixed.
Median background and the D7 scalar proxy are reconstructed once per group.
This noise proxy is not replaced with generator sigma `250 ADU`.
No weight, mask or median background is recomputed per cell.
Linear columns remain `1,x-guide_x,y-guide_y`, with positive response, constant and two background slopes.

Every cell adjusts only `log_sigma_x`, `log_sigma_y` and `rho`, with identical D7 bounds.
At every residual, BVLS projection solves the four linear coefficients.
TRF uses a three-point Jacobian, `diff_step=1e-4`, `x_scale=jac`, linear loss and `1e-8` tolerances.
Limits are `300` evaluations and `4000` residual calls.
Every cell starts from the same historical shape, never from a neighbour or better result.
Historical linear coefficients stay retained; their new projection does not use them as nonlinear solver starting parameters.
The residual is reevaluated at the final solution, without a cache from a perturbed derivative.

`Q` is the weighted sum of squared residuals.
Full historical reconstruction and every profiled zero must reproduce retained `Q0` within `1e-6` relative.
An improvement beyond this tolerance is also a gate failure.
One unreproduced zero blocks the other `384` cells, without replacing or recentering the baseline.
A final increase beyond `1e-6` relative compared with the first residual stays an explicit failure.
Retain signed differences; a negative improvement is not reset to zero.

| Planned H2 workload | Count |
|---|---:|
| Images / groups per image / problems | `4 / 4 / 16` |
| Grid per problem | `5×5 = 25` cells |
| Included zeros, executed first | `16` |
| Other cells per image batch | `96` |
| Other cells, four batches | `384` |
| Total including zeros | `400` |

Retain `Q` with fixed nuisances, after linear projection at initial shape, then final.
Convergence, bounds, counts, parameters, failures and unexecutable cells retain their statuses and reasons.
No D7 admission is reevaluated; thresholds, engines and earlier results stay retained.
### Prepare, check zeros, profile and assemble

**Additional conditions.** Use PowerShell at the root, with the specified `.venv` interpreter and sealed environment.
To reproduce H2, use a clean copy of freeze `53c980ed6355e2b2472bc7ad41a01906a669239f`, version `0.17.0-alpha.20`.
Publish and seal sources and tests before processing the four selected bases.
Fixed versions remain Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Retain fingerprints of libraries, interpreter and sources, with numerical configuration.
Choose new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
The three variables request one calculation thread, without guaranteeing its application.

Each phase is sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB.
Keep more than `1` GiB available memory and more than `3` GiB free on C:.
Do not start a dependent phase before the previous phase is confirmed finished.
Commands do not replace this external monitoring.

**Only if H14 outputs are missing.** Use H14 source frozen at `7c241e5`, with the dependencies above.
This separate rebuild creates the full bank and two complete prediction batches, never a fake partial receipt.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

```powershell
foreach ($condition in @(0,7)) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**Check.** Complete H14 phases return `0`; each prediction has its seal.
Generation creates `72` bases; both predictions process `18` images, with `360` clones and `16` direct controls.
These `376` H14 fits are separate from the `400` H2 cells; H2 does not add them to its counts.
H14 preparation writes and hashes its own answers within this separate generation step.
H14 predictions `0/7` and all four H2 commands neither read nor hash this truth file.
Do not run `H14 compare` or open or hash truth; only both sealed batches are required here.
Then proceed with these intact outputs; do not overwrite an earlier bank.

1. Prepare the plan from retained H14 JSON only.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py prepare local/departs-numeriques/bank --predictions local/departs-numeriques/predict-0 local/departs-numeriques/predict-7 --output local/profil-centre/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and creates `plan.json`, without reading pixels or truth.
It pins the manifest, two predictions and seals; no new bank is generated.

2. Calculate the fingerprint of the only prepared plan.

```powershell
$empreinte = (Get-FileHash .\local\profil-centre\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**Check.** The SHA-256 fingerprint contains `64` hexadecimal characters linked to plan bytes.
Do not open or hash a truth file for this step.

3. Check all sixteen origins before any other profiling.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py zero local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --output local/profil-centre/zero
$LASTEXITCODE
```

**Check.** A successful complete gate returns `0` and creates `zero.json` and `zero-seal.json`.
Code `2`, an unreproduced zero or an incomplete product stops the sequence.
Retain the incident; do not tune the baseline to pass the gate.

4. Profile the four image batches in fixed order.

```powershell
foreach ($imageIndex in 0..3) {
    $sortie = "local/profil-centre/profile-$imageIndex"
    .\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py profile local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --image-index $imageIndex --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Profilage interrompu / Profiling stopped: $imageIndex" }
}
```

**Check.** Each complete batch returns `0` and creates `profile.json` and `profile-seal.json`.
It retains this image’s `96` planned nonzero cells, without counting zeros again.
An out-of-bounds cell stays not executable; no point is moved.

5. Assemble profiles without truth access.

```powershell
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py compare local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --profiles $profils --output local/profil-centre/comparison
$LASTEXITCODE
```

**Check.** Complete assembly returns `0`, with `comparison.json`, bilingual `report.md` and `surface.svg`.
This phase imports no numerical calculator and neither reads nor hashes truth.
Code `0` indicates a complete product, without implicit scientific qualification.

6. Read retained counts and report.

```powershell
$comparaison = Get-Content .\local\profil-centre\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, zero_gate_passed, truth_opened, truth_hashed, native_modules_imported_by_compare | ConvertTo-Json
$comparaison | Select-Object new_covariance_computed, historical_decisions_changed, best_cell_selected, warm_starts_used, physical_cause_inferred, real_images_authorized, exact_nonlinear_hessian, global_nuisance_minimum_verified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 12
$comparaison.algebra_controls | Select-Object control_id, answers_match, numerical_fit_performed, physical_uncertainty_inferred | ConvertTo-Json
Get-Content .\local\profil-centre\comparison\report.md
```

**Check.** Separate `computed`, `not_executable` and `failed`.
The expected schema is `gar-stellar-centre-information-comparison-1`; `counts.free_centre_fits` is `0`.
Absences and unknown predictions never become zero.

### Read a local approximation without inferring a cause

Historical centre covariance includes links with other parameters; its block is marginalized.
No new covariance, confidence interval or cause probability is calculated.
The descriptive Gauss–Newton prediction is `I × deltaᵀ Ccentre⁻¹ delta`.
`delta` is the imposed displacement; `Ccentre` is the historical centre block.
The factor stays `I=max(1,Q0/(N−9))`, with historical degrees of freedom `N−9`, never `N−7`.
`N` names the retained value count.
An absent, singular or non-positive-definite block makes the prediction unknown, without zero substitution.

Gauss–Newton is a local approximation, not the exact nonlinear Hessian.
The Hessian describes problem curvature; these objects are not interchangeable.
A disagreement establishes neither a bug, physical cause nor absolute precision.
The nuisance profile stays a local solution, without proof of a global minimum.

**Fictional algebraic control.** With dimensionless scalars, set `Q=1+(x-u)^2+y²+0.01u²`.
Nuisance `u` can compensate for `x`; its profile is `1+x²/101+y²`, with block `diag(101,1)`.
The uncoupled control is `1+x²+y²+u²`.
These expressions explain compensation; they are neither photographs nor results from the four bases.

Retain deviations from the local model, signs and unknown cases, without selecting the best centre.
No admission, identity, orientation, UTC clock, motion or instrumental precision is inferred.
A future real H2 requires another published plan; T1 and the archive survey stay behind their gates.

**Short check.** Sixteen zeros belong to the four hundred cells.
The grid centre is the retained fitted centre, never truth.
A local approximation is not the exact Hessian.

### Results observed on the four fictional bases

Freeze `53c980ed6355e2b2472bc7ad41a01906a669239f` preceded reserved execution.
The scientific program remained unchanged since initial publication `0f29751`.
An initial run gave `28` passing tests and one failing fixture.
After correcting that fixture, all `29` tests pass in the clean copy, with no skipped check.
Preparation, zeros, four profiles and assembly all return `0`, in this order.

| Item observed in `comparison.json` | Count |
|---|---:|
| Images / problems | `4 / 16` |
| Included zeros / other cells | `16 / 384` |
| Total cells / nuisance fits | `400 / 400` |
| Computed / not executable / failed cells | `400 / 0 / 0` |
| Free-centre fits | `0` |
| Unknown quadratic predictions | `0` |

All sixteen origins pass the gate; no cell has an active bound in this record.
Read-only internal review confirms these counts and controls, without a new optimization.
Small signed differences are retained at zero, with the check passed; no cause is assigned to them here.
Both algebraic controls pass, with `answers_match=true` and `numerical_fit_performed=false`.
They verify their declared expressions, without becoming validation of images or an instrument.

`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` and `zero_gate_passed` are `true` at the final integrity check.
`truth_opened`, `truth_hashed` and `native_modules_imported_by_compare` are `false`.
H2 phases neither read nor hashed truth; the comparator imported no native numerical module.
`new_covariance_computed`, `historical_decisions_changed`, `best_cell_selected`, `warm_starts_used` and `physical_cause_inferred` are `false`.
`real_images_authorized`, `exact_nonlinear_hessian` and `global_nuisance_minimum_verified` are also `false`.

This ledger retains local nuisance profiles, not demonstrated global minima.
In `19` noiseless nonzero cells, `Q_final=Q_initial_projection` and shape stays unchanged, despite reported convergence.
These cells are not `19` additional technical failures.
Details explaining why the calculation stopped were not retained.
This includes `optimality`, a numerical measure related to the gradient: how the objective changes locally with parameters.
The solver uses it in a stopping criterion; it gives neither a confidence interval nor a global guarantee.
The cause of these stops remains unknown.
The next step must trace these stops on fictional data only, before any real H2 interpretation.
The S16 recipe stays unchanged after reserved execution.
Deviations from Gauss–Newton remain descriptive; they do not verify an exact nonlinear Hessian.
Conditions `c0/c7` change phase, width and coefficient together; they do not separate these three effects.
Comparisons stay within each base, without a confidence interval, absolute precision, new admission or physical cause.
These fictional results validate no real observation; future real H2 requires a separate plan.

PowerShell reads of only synthetic `comparison.json` and `report.md` were checked, without rerunning calculations.
The previous `84` chapters are retained byte for byte; all eight PowerShell blocks stay identical across all four supports.
All twelve local guide targets and their anchors were checked.
The conceptual SVG stays separate from a calculated surface; its local wide and narrow renders were inspected.
Document evidence stays in `local/s2d16-control/docs/`, with summary `local/s2d16-control/docs-source-review.json`.
This review is not a global accessibility audit, GitHub reader keyboard trial or beginner trial.

## 86. Trace why a calculation stops without changing its result

**Purpose.** Recover missing stopping details after twenty complete reproductions of S16 results.
This path accompanies `0.17.0-alpha.21`, package equivalent `0.17.0a21`.
The [illustrated guide](TRACER-ARRETS-NUISANCES-T1.md) details the contract and fixed checking order.
**Execution status: complete on the twenty retained fictional cases.** Observed results are separated from the planned contract.

The path is intended for a beginner, from age 10 with support.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
Both languages follow the [writing rules](REDACTION-ACCESSIBLE.md).
The S16 plan, five sealed phases and assembly must already be retained; reconstructing them stays separate.
No image, generation, real data, truth, FITS, USB archive or astronomical request is added.
Sources, thresholds, masks, guides, weights, initial nuisances and all `400` S16 results stay retained.

### Understand reported success

A solver seeks parameters under numerical rules.
Its success message indicates a satisfied stopping condition, not proof that no improvement is possible.
S16 contains nineteen cells whose objective and physical shape did not change despite reported convergence.
The exact internal TRF vector and historical stop details are missing; no cause is assumed.
An identical physical shape does not establish identical bits in the old internal vector.
Bits are the `0` and `1` used to represent numbers in the computer.
The gain control is the first case in S16 order, without selecting the largest gain.
This known selection stays exploratory, without blindness or general performance measurement.

| Planned workload | Count |
|---|---:|
| Known unchanged cells / gain control | `19 / 1` |
| Nuisance replays / complete results to reproduce | `20 / 20` |
| Existing fictional images | `3` |
| New free centre / additional model call | `0 / 0` |

The three images are `c0-r0`, `c0-noiseless`, `c7-noiseless`; twenty identifiers stay in their published plan order.
No other start, reoptimized zero, better result, covariance or alternative optimization is added.

![Fictional conceptual diagram: twenty unchanged replays, twenty reproductions before stopping diagnostics are read](../images/arrets-nuisances-t1.svg)

**Read without the image.** A known selection contains nineteen cells and one gain control on three retained fictional images.
A relay passes the same solver call and retains its returned object.
All twenty complete dictionaries must reproduce S16 before stopping fields are read.
One failed gate blocks their release; results and reasons stay retained.
After twenty equivalences, diagnostics are transcribed without an additional model call.
This diagram shows no image, measured result or application screenshot.

### Retain calculation and check the global gate

The relay replaces only `least_squares` in a copied engine namespace, without modifying a parent global.
That namespace groups the functions and parameters available to calculation.
It passes the exact original call and retains a reference to the result.
It adds no residual, Jacobian, gradient, solver, callback or model-evaluation call.
A callback is a function called during calculation; no new callback is installed.
S16 retains its usual final reevaluation and counters, without removing one to compensate for a trace.
Result references are not read for diagnostics before the global gate.

Equivalence references come from original phase JSON, not the comparator’s enriched rows.
Types, structures, integer counters, statuses, reasons and absences must match exactly.
Finite floats use `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, including equality.
No inconvenient field is removed; no average simplifies the check.
A disagreement stops the batch, retaining its reason, produced and unprocessed cases.
Do not extract partial diagnostics or tune calculation to pass the gate.

Only after twenty equivalences does the receipt transcribe `status`, `message`, `optimality`, `njev`, `jac`, `grad`, `x`, `fun`, `cost`, `nfev`, `active_mask`, `success`.
`optimality` is a numerical measure related to the gradient, used in a stopping criterion.
The gradient describes local objective variation; the Jacobian describes residual variation.
They concern three nonlinear nuisances after projecting four coefficients, not a centre covariance.
`optimality` gives neither a confidence interval nor a global-minimum guarantee.
Cost relations, dimensions and counters are checked without reevaluating the model.
Any required missing or nonfinite field keeps incomplete status, without zero substitution.
### Prepare, trace and summarize

**Additional conditions.** Publish and seal code, tests and environment before the twenty selected replays.
To reproduce this tool, use a clean copy of freeze `204269c375b51078e69e48e234381bbb52c1efba`, version `0.17.0-alpha.21`.
Use PowerShell at the root, with the `.venv` interpreter and numerical dependencies fixed for S16.
These versions are Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Retain source, library and interpreter fingerprints, with numerical configuration.
Choose new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
Thread variables request one calculation thread, without guaranteeing its application.

Each phase is sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB.
Keep more than `1` GiB available memory and more than `3` GiB free on C:.
Confirm each phase has ended before the next; commands do not replace this external monitoring.

1. Prepare the selection from retained S16 JSON.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py prepare $planS16 --expected-plan-sha $empreinteS16 --zero local/profil-centre/zero --profiles $profils --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --output local/arrets-nuisances/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and writes `plan.json`, from JSON and its seals only.
It fixes twenty cases, without reading pixels or truth or following an arbitrary path.
A SHA-256 fingerprint identifies file bytes; it gives them no scientific quality.

2. Calculate the fingerprint of the only prepared trace plan.

```powershell
$empreintePlan = (Get-FileHash .\local\arrets-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** The fingerprint contains `64` hexadecimal characters linked to plan bytes.

3. Replay all twenty cases without changing their calculation.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py trace local/arrets-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/arrets-nuisances/trace
$LASTEXITCODE
```

**Check.** A complete trace returns `0` and writes `trace.json` with its `progress.jsonl` journal.
Diagnostics are released only after all twenty complete reproductions.
Code `2` signals an incident, failed gate or incomplete product; retain messages and partial products.

4. Calculate the fingerprint of the only final receipt to summarize.

```powershell
$empreinteTrace = (Get-FileHash .\local\arrets-nuisances\trace\trace.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace
```

**Check.** An incomplete receipt does not become an interpretable trace because its fingerprint can be calculated.

5. Summarize the trace without a numerical engine or pixels.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py summarize local/arrets-nuisances/trace/trace.json --expected-trace-sha $empreinteTrace --output local/arrets-nuisances/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and creates `summary.json`, bilingual `report.md` and described `stops.svg`.
This phase uses the standard library; it reads neither pixels nor truth and produces no covariance.

6. Read final receipt counts and gates.

```powershell
$synthese = Get-Content .\local\arrets-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, products_valid, exit_code, equivalence_gate_passed, diagnostics_released, diagnostics_complete, sources_unchanged, inputs_unchanged, native_modules_imported_by_summarize, truth_opened, truth_hashed | ConvertTo-Json
$synthese | Select-Object best_cell_selected, historical_decisions_changed, new_covariance_computed, physical_cause_inferred, real_images_authorized, global_minimum_verified, old_receipts_requalified | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\arrets-nuisances\summary\report.md
```

**Check.** The expected schema is `gar-stellar-nuisance-stop-summary-1`.
Plan and trace schemas are `gar-stellar-nuisance-stop-plan-1` and `gar-stellar-nuisance-stop-trace-1`.
A complete product retains twenty cases, matches and diagnostics, without a free centre or additional model evaluation.
An absent field stays absent, never zero.

### Retain diagnostic limits

Solver success does not establish the absence of a possible improvement.
A relationship between a stop and known cases stays descriptive, without cause probability or real-data validation.
The trace selects no best point and readmits no result.
It creates no new centre, interval, covariance diagnostic or alternative setting.
Reproducing retained outputs does not reconstruct bits of an old unrecorded TRF vector.

| Incident | Useful action |
|---|---|
| Different fingerprint, lineage, phase or retained result | Stop preparation; retain the difference, without substitution. |
| One full reproduction fails | Stop; retain reasons, produced and unprocessed cases, without extracting diagnostics. |
| Required stopping field missing or nonfinite | Retain incomplete status; do not invent a value. |
| Refusal before output-folder creation | Retain `stderr` and failure code. |
| Incident after folder creation | Retain the journal, possible `failure.json` and partial products. |

No tuning is allowed after replays begin.
Real H2, readmission, clock, identity, motion and the archive survey remain outside this lot.

**Short check.** Twenty gates precede reading twenty diagnostics.
An observation call must not add a model evaluation.
A success message is not proof of a global minimum.

### Results of 17 December 2026

Freeze `204269c375b51078e69e48e234381bbb52c1efba` preceded replays; no scientific code changed after that freeze.
The tool retains SHA-256 `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae`.
An initial run gave `53` passing tests and one failure in a test example’s grid.
That grid was corrected and the targeted check rerun; all `54` tests pass in the clean copy.
Preparation, tracing and summarizing are complete and all return `0`, in this order.

| Item observed in receipts | Count |
|---|---:|
| Retained fictional images | `3` |
| Nuisance replays / complete reproductions | `20 / 20` |
| Diagnostics released after the global gate | `20` |
| Free-centre fits | `0` |
| Additional model / residual / Jacobian / gradient evaluations | `0 / 0 / 0 / 0` |

Internal review confirmed all twenty complete dictionaries and diagnostics, without reevaluating the model.
No active bound is recorded in these cases.
The usual evaluations required for twenty replays stay counted; the relay adds none.
Result references were read for diagnostics only after all twenty complete matches.

| Retained case group | Count | Solver `status` | Indicated stop | `nfev / njev` |
|---|---:|---:|---|---|
| Known unchanged cases | `19` | `3` | `xtol`, small-step criterion | `11–14 / 1` |
| First gain control | `1` | `2` | `ftol`, cost-change criterion | `5 / 5` |

These internal solver statuses differ from command exit codes, which are `0` here.
Solver counters do not replace S16’s residual-call counter.
`success=true` describes a satisfied stopping criterion, without guaranteeing a small gradient or minimum.
Reported `optimality` values exceed `gtol=1e-8` for all twenty cases.
This number is neither a centre error nor a precision in pixels.
Messages explain a numerical stop; they establish no physical cause or real-data qualification.

`complete`, `products_valid`, `equivalence_gate_passed`, `diagnostics_released` and `diagnostics_complete` are `true` at the final integrity check.
`sources_unchanged` and `inputs_unchanged` are also `true`.
`truth_opened`, `truth_hashed` and `native_modules_imported_by_summarize` are `false`.
`best_cell_selected`, `historical_decisions_changed`, `new_covariance_computed`, `physical_cause_inferred`, `real_images_authorized`, `global_minimum_verified` and `old_receipts_requalified` are `false`.
The trace describes three nuisances after projecting four coefficients; no centre covariance or new admission is produced.
The known selection stays exploratory; it supplies neither probability, general performance nor validation of real H2.
The new vector `x` is retained in this replay.
The exact S16 TRF vector was not recorded; its bits remain unknown.
No new position is adopted; the cause of these stops stays unknown.
A future check of derivatives and numerical scaling remains to be prepared under a separate plan.

Reads of only authorized JSON receipts and the synthetic report were checked, without an additional scientific command.
The previous `85` chapters are retained byte for byte; all six PowerShell blocks stay identical across all four texts.
All ten local guide targets and their anchors were checked.
The public conceptual diagram stays separate from the calculated summary; its wide and narrow renders were inspected.
Evidence stays in `local/s2d17-control/docs/`.
This review is not a global accessibility audit, GitHub reader keyboard trial or beginner trial.

## 87. Compare derivative steps without changing the fitted point

**Purpose.** Examine derivatives at twenty exact points received by S17, without adopting a new point or correcting settings.
This path accompanies `0.17.0-alpha.22`, package equivalent `0.17.0a22`.
The [illustrated guide](AUDITER-DERIVEES-NUISANCES-T1.md) details calls, gates and descriptive scope.
**Execution status: complete on the twenty retained fictional cases.** Observed results remain separate from the planned workload.

The path is intended for a beginner, from age 10 with support.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
Both languages follow the [writing rules](REDACTION-ACCESSIBLE.md).
The S17 plan and complete trace must already be retained, with intact S16/H14 lineage.
No generation, real image, truth, FITS, USB archive, astronomical request or D: write is involved.
This known selection stays exploratory, without blindness or general performance measurement.

### Understand a local slope

To estimate a slope, compare nearby values.
Here, changes concern log-widths and `rho`, not a centre displacement in pixels.
A residual is a weighted difference between model and retained data.
A Jacobian column describes its variation when only one parameter changes.
The central-difference principle is `(r(x+h)-r(x-h))/(2h)`.
A stencil is the set of points used; `h` names the step and `r` the residual vector.
A relative step depends on the parameter; an absolute step directly fixes its size in these coordinates.
Actually evaluated points and floating-point separations stay retained, without assuming an exactly represented step.

All twenty references remain the vectors `x` received by S17, including the control’s final point.
Neighbouring evaluations are diagnostic; no point is refitted and no best step is selected.

![Fictional conceptual diagram: fixed points and twenty gates before absolute steps; BVLS retained, zero TRF](../images/derivees-nuisances-t1.svg)

**Read without the image.** Twenty retained points use three existing fictional images.
The S16 residual is captured without launching TRF; BVLS still solves its linear coefficients.
Two bases and three relative columns are checked for each case.
All twenty gates precede absolute steps `1e-8`, `1e-6`, `1e-4`, `1e-3`.
The planned workload totals `660` residuals/BVLS solves and `20` fixed PRFs, totalling `680` PRFs.
`640` vectors can be retained after capture; twenty preparations retain their missing vector, without a call to fill it.
This diagram contains no measured derivative, stability classification or application screenshot.

### Capture the same function and pass gates

S16/S17/H14/D7/PRF sources, imposed centre, guide, radius, mask, pixels, median, proxy, bounds and parameters stay unchanged.
The PRF describes the response of a light point within pixels.
Only `least_squares` is intercepted in a copied engine namespace.
Interception retains the residual function and its context, then interrupts the call before the original optimizer.
It uses a private exception distinct from classes caught by S16, without a fake result or success.
An absent or different closure stops the batch, without a parallel residual version.

S16 has already evaluated a fixed PRF and a linearly projected residual before capture.
S16 did not retain this initial preparation’s vector.
Available point, objective, coefficients, bounds and counter are retained, with the vector-absence reason.
Do not replay or instrument this call to fill the absence.
The retained linear solver BVLS remains used at every residual; nonlinear TRF is never launched.

At the received point, two base evaluations must reproduce float64 vectors, coefficients and bounds bit for bit.
Bits are the `0` and `1` used to represent numbers in the computer.
This determinism gate is not a binary derivative-stability threshold.
Residual, cost and coefficients also match S17 fields under `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, including equality.
Types, structures, counters and absences stay exact; no absence or nonfinite value becomes zero.

The relative Jacobian reproduces three columns with step `1e-4`, identical bounds and pinned SciPy `1.18.1`.
`scipy.optimize._numdiff.approx_derivative` receives the base residual as `f0`; no new implicit base call is allowed.
Nonrepresentable-step replacements and historical bound adjustments stay retained.
Six new calls are required; every element must match the S17 Jacobian under the same `1e-10` relative marker.
One failed gate blocks the `80` planned absolute Jacobians and retains evidence.
After twenty reproductions, `relative-gate.json` is written and sealed; closures remain in the same process.

Absolute steps follow `[1e-8,1e-6,1e-4,1e-3]`, then columns log-width x, log-width y, `rho`.
Every Jacobian uses six calls and the same `f0`.
Both central stencil points must fit within original bounds.
Otherwise, retain the nonexecutable refusal, without clipping, relocation or an absolute one-sided replacement.
Retain points, vectors, coefficients and constraints; a different constraint makes smooth-derivative interpretation inconclusive.

### Count without promising missing data

| Per case, if all four steps are executable | Residuals / BVLS solves |
|---|---:|
| S16 preparation before capture | `1` |
| Two bases at the received point | `2` |
| Relative columns | `6` |
| Four absolute Jacobians | `24` |
| Total | `33` |

| Planned total workload | Count |
|---|---:|
| Residuals / BVLS projections | `660 / 660` |
| Fixed PRFs / total PRFs | `20 / 680` |
| TRF calls / new free centres | `0 / 0` |
| Residuals before gate / afterward, maximum | `180 / 480` |
| Vectors after capture / preparations without vector | `640 / 20` |

Twenty preparations retain an explicit absence; do not promise `660` stored vectors.
An incident or refused stencil reduces workload; these limits are not consumption targets.
Historical results stay separate from new diagnostic evaluations.
### Prepare, audit and summarize

**Additional conditions.** Publish and seal code, tests and environment before the twenty reserved calculations.
Use PowerShell at the root, with the `.venv` interpreter and fixed numerical dependencies.
Versions are Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Retain source, library and interpreter fingerprints, with numerical configuration.
Choose new outputs under `local/`, without symbolic links or reparse points; retain previous outputs.
Variables request one calculation thread, without guaranteeing its application.

Each phase is sequential, with the real process monitored and a `600`-second limit.
Keep peak memory below `4` GiB.
Keep more than `1` GiB available memory and more than `3` GiB free on C:.
Confirm each phase has ended before the next; commands do not replace this external monitoring.

1. Prepare the plan from retained S17 JSON.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS17 = 'local/arrets-nuisances/plan/plan.json'
$traceS17 = 'local/arrets-nuisances/trace/trace.json'
$empreinteS17 = (Get-FileHash $planS17 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace = (Get-FileHash $traceS17 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py prepare $planS17 --expected-plan-sha $empreinteS17 --trace $traceS17 --expected-trace-sha $empreinteTrace --output local/derivees-nuisances/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and creates `plan.json`, from JSON only.
It pins twenty points and lineage, without pixels or truth.

2. Calculate the fingerprint of the only prepared audit plan.

```powershell
$empreintePlan = (Get-FileHash .\local\derivees-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 supplies `64` hexadecimal characters linked to bytes, without scientific qualification.

3. Audit fixed points, then absolute steps after the global gate.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py audit local/derivees-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/derivees-nuisances/audit
$LASTEXITCODE
```

**Check.** A complete audit returns `0` and retains `audit.json`, `relative-gate.json`, its seal and `progress.jsonl`.
Absolute steps begin within that same process, only after all twenty gates pass.
Code `2` retains the incident, partial results and unexecuted evaluations, without another tuned attempt.

4. Calculate the fingerprint of the only final audit receipt.

```powershell
$empreinteAudit = (Get-FileHash .\local\derivees-nuisances\audit\audit.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit
```

**Check.** An incomplete file does not become interpretable because its fingerprint can be calculated.

5. Summarize without a numerical engine or pixels.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py summarize local/derivees-nuisances/audit/audit.json --expected-audit-sha $empreinteAudit --output local/derivees-nuisances/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and writes `summary.json`, bilingual `report.md` and described `derivatives.svg`.
It uses only the standard library and final receipt, without truth or new model evaluation.

6. Read retained counts and report.

```powershell
$synthese = Get-Content .\local\derivees-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\derivees-nuisances\summary\report.md
```

**Check.** The expected schema is `gar-stellar-nuisance-derivative-summary-1`.
Plan and audit schemas are `gar-stellar-nuisance-derivative-plan-1` and `gar-stellar-nuisance-derivative-audit-1`.
Absences and refusals stay explicit, without an invented vector or zero substitution.

### Read differences without adopting a step

Each case presents one relative Jacobian and four absolute Jacobians.
Column differences are normalized by `max(1,norme(a),norme(b))`.
Here, `norme` means Euclidean vector length.
All six pairs between absolute steps and their four comparisons with relative remain retained for every column.
No binary stability threshold or best-step selection is added.
Binary base repetition is a separate reproduction gate, without stable/unstable derivative classification.

Agreement between steps does not supply an exact derivative.
Disagreement does not separate PRF, conversion, arithmetic and BVLS effects.
Analytic controls `r(u)=u` and `r(u)=1000+u`, at point `(0.37,-0.21,1e-11)`, have the identity as exact Jacobian.
They examine representation and stencil; they calibrate neither a PRF nor an instrument.

Recalculate no global gradient, covariance, new minimum or instrumental precision.
No old receipt is requalified; no new point, step or result is adopted.
Real H2 and readmission stay deferred; no physical cause or real-data validation is inferred.
Retain incidents, constraints, missing fields and gate evidence, without tuning the recipe after audit begins.

**Short check.** Zero TRF does not mean zero solvers: BVLS remains used.
The fixed point stays the one received by S17, even when the step changes.
Preparations without vectors retain that absence, without another call to fill it.

### Observed outcome on 17 December 2026

The clean copy passes `34` tests; `prepare`, `audit` and `summarize` finish with exit code `0`.
Sources and inputs stay unchanged; summarizing imports no numerical engine.
The published freeze is `e2f8a01d85bae8a2b6dba457c6c95a23a8b859d5`.
The tool retains SHA-256 `e848c177aa184752cb21bda8d562c1d548eb5e5a1e56b41f14c0595717df8452`.
This freeze precedes reserved calculations; the recipe and thresholds stay as declared.

All `20` repeated bases are bitwise identical and all `20` relative Jacobians reproduce S17.
The global gate is sealed before the `80` absolute Jacobians, all computed.
No linear constraint changes in the retained comparisons.

| Observed count | Number |
|---|---:|
| Residuals / BVLS projections | `660 / 660` |
| Fixed PRFs / total PRFs | `20 / 680` |
| TRF calls / new free centres | `0 / 0` |
| Postcapture vectors / preparations without vectors | `640 / 20` |
| Column comparisons | `600` |
| Nonexecutable absolute Jacobians | `0` |

The twenty initial absences stay declared; no call fills them.
Numerical differences remain retained without a selected best step or binary stability threshold.
Absolute columns stay close in this set; the relative `rho` column differs for the nineteen known cases.

| Descriptive comparison | Normalized distance, without a unit |
|---|---:|
| Between absolute steps, all columns | at most `1.684e-6` |
| Relative/absolute, `rho`, nineteen known cases | approximately `0.823` to `1.033` |
| Relative/absolute, log-widths, nineteen known cases | at most `1.55e-6` |
| Relative/absolute, `rho`, single control | approximately `4.90e-9` to `6.63e-7` |

These distances are neither probabilities, admission thresholds nor centre errors in pixels.
No exact or best step is established; the historical recipe stays unchanged.
This contrast demonstrates no physical cause or causal link with `xtol`, the small-step stopping condition.
The next stage requires a new plan for a separate intervention on the `rho` step alone.
This outcome validates neither an exact derivative, global minimum, covariance, instrumental precision nor real H2.
No historical result or fitted point is replaced.

## 88. Try another rho step from the same initial nuisance parameters

**Purpose.** Compare twenty adapter controls with twenty interventions on the `rho` step alone.
This path accompanies `0.17.0-alpha.23`, package equivalent `0.17.0a23`.
The [S2D-19 plan](../../ROADMAP.en.md#t1-s2d-19--change-only-the-rho-step-in-a-separate-trial) fixes the domain before calculations.
**Execution status: complete on the twenty known fictional cases.** Observed results remain separate from the planned workload.

The path is intended for a beginner, from age 10 with support.
An adult can explain the two identical starts before preparing the tools.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Have the complete S18 plan and audit, their S17/S16/H14 lineage and the three fictional images already retained.
The [S18 guide](AUDITER-DERIVEES-NUISANCES-T1.md) describes this prerequisite path.
No generation, real image, FITS, truth, USB archive, astronomical query or D: write is involved.
Separate tool `examples/probe_stellar_rho_step.py` adds no `gar` command.

### 88.1. Start from the same line

To compare two calculation methods, both must start from the same line.
Here, both variants use the original S16 initial nuisance parameters for each of the twenty cases.
They use neither the control result nor the final `x` point received by S17.
No favourable result supplies a better start for the second calculation.

Nuisance parameters are three shape coordinates: the two log-widths and `rho`.
Their fit retains the historical imposed centre, pixels, weights, mask, guide, background and model.
A derivative step describes how the calculation examines nearby values.
Changing this step does not directly move the centre in pixels.
During TRF, all three shape parameters can change.
Only the `rho` differentiation step rule changes; final fitted log-width values can therefore differ.

![Fictional conceptual diagram: both variants restart from S16 initial nuisance parameters, after a global gate of twenty controls](../images/pas-rho-t1.svg)

**Read without the image.** Twenty known cases use three existing fictional images.
Twenty adapter controls must first reproduce the full S16 results.
Their global gate is sealed before twenty interventions.
Both branches restart from the same S16 initial nuisance parameters.
The intervention fixes only the nominal `rho` step at `1e-4`; log-width rules stay historical.
At most forty fits are planned, without a measured result in the drawing.

### 88.2. Check the relay before the intervention

S16, S17, S18, H14, D7 and PRF sources stay unchanged and pinned.
A copied engine namespace receives a local `least_squares` relay.
This relay calls the real nonlinear TRF solver, with a separate callable Jacobian.
The Jacobian describes residual variation, weighted differences between the model and retained data.
Here, callable means a function that the solver calls to obtain this Jacobian.
BVLS, the historical linear solver, remains used for coefficients at every residual.

The relay retains only residuals actually evaluated, without changing them or removing a call.
This fresh cache for every fit supplies only `f0`, the residual already computed at the same exact float64 point.
Missing, nonfinite or wrong-point `f0` stops the calculation.
No extra call replaces it; all six stencil points remain real evaluations.
A stencil is the set of nearby points used to approximate a derivative.
Usual S16 preparation and final reevaluation stay retained.

The control uses the same historical three-point calculation, with relative step `1e-4`, real base and identical bounds.
Every Jacobian requires six new residuals, without a hidden call to recalculate `f0`.
All twenty full S16 dictionaries must be reproduced before any intervention.
For finite floats, the gate requires `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, including equality.
Structures, types, counters, reasons, statuses and absences stay exact.
One mismatch preserves its evidence and blocks all twenty interventions.

### 88.3. Change only one step rule

The intervention fixes a nominal absolute magnitude of `1e-4` for `rho`.
The `rho` step has no unit; it is not a distance in pixels.
This size reuses historical centred derivatives; it is not a best step selected in S18.
Both log-widths retain exactly their historical relative rule, at the same point of every new Jacobian.
Pinned SciPy `1.18.1` computes historical steps; only the magnitude of the `rho` component is replaced.
Its historical sign stays retained, with the SciPy convention at zero.

The mixed vector enters the same three-point calculation, with real `f0` and historical bounds.
SciPy retains its bound adjustment, central or one-sided.
Actual points and separations remain recorded.
No manual clipping, fallback size, different model or new start is added.
An unavailable historical Jacobian on the new trajectory is not invented to compare columns.

| Retained parameter | Value |
|---|---|
| Solver / scale / loss | `trf / jac / linear` |
| Tolerances / maximum `nfev` | `1e-8 / 300` |
| Residual budget per fit | `4000` |
| New nominal `rho` step | `1e-4` |
| Starts shared by both variants | original S16 initial nuisance parameters |

The historical `diff_step` passed to TRF stays recorded; the callable defines the new profile's mixed rule.
Both variants retain available results, failures, bounds and reasons for untreated cases.
Count checking requires `residual_calls=2+nfev+6*njev` when these fields exist.
Exit code `0` means a complete register, without guaranteeing convergence of every case or scientific validation.

### 88.4. Prepare, control, intervene and summarize

**Additional conditions.** Publish and seal code, tests and environment before the forty planned fits.
Use PowerShell at the project root, with the `.venv` interpreter and pinned dependencies.
Versions: Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Keep source, library and interpreter hashes, with the numerical configuration.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Variables request one computation thread, without guaranteeing its application.

Monitor each real process, with a `600`-second limit per phase.
Keep peak memory below `4` GiB, over `1` GiB available and over `3` GiB free on C:.
Check each phase ends before the next; commands do not replace this external monitoring.

1. Prepare the plan from S18 JSON only.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS18 = 'local/derivees-nuisances/plan/plan.json'
$auditS18 = 'local/derivees-nuisances/audit/audit.json'
$empreinteS18 = (Get-FileHash $planS18 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit = (Get-FileHash $auditS18 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py prepare $planS18 --expected-plan-sha $empreinteS18 --audit $auditS18 --expected-audit-sha $empreinteAudit --output local/pas-rho/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and writes `plan.json`, without pixels or truth.

2. Hash only the prepared plan.

```powershell
$empreintePlan = (Get-FileHash .\local\pas-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 supplies `64` hexadecimal characters tied to bytes, without scientific qualification.

3. Run the twenty controls before any intervention.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py controls local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/pas-rho/controls
$LASTEXITCODE
```

**Check.** A complete gate returns `0` and retains `controls.json` with `controls-seal.json`.

4. Run interventions after checking the controls seal.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py intervene local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --controls local/pas-rho/controls --output local/pas-rho/intervention
$LASTEXITCODE
```

**Check.** The complete register returns `0` and retains `intervention.json`, even with declared numerical failures.

5. Hash only the final register.

```powershell
$empreinteIntervention = (Get-FileHash .\local\pas-rho\intervention\intervention.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention
```

**Check.** A calculable hash does not make an incomplete register interpretable.

6. Summarize without numerical engines or pixels.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py summarize local/pas-rho/intervention/intervention.json --expected-intervention-sha $empreinteIntervention --output local/pas-rho/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and writes `summary.json`, `report.md` and described `rho-step.svg`.

7. Read retained counts and report.

```powershell
$synthese = Get-Content .\local\pas-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\pas-rho\summary\report.md
```

**Check.** The expected schema is `gar-stellar-rho-step-summary-1`.
Other schemas are `gar-stellar-rho-step-plan-1`, `gar-stellar-rho-step-controls-1` and `gar-stellar-rho-step-intervention-1`.
Exit code `2` signals a failed gate, incident or incomplete product.
Keep stderr before folder creation, then available incident, progress and blocked-case evidence.
No retuned trial replaces a refusal.

### 88.5. Compare costs without adopting a recipe

Cost `Q` is the sum of squared weighted residuals, with the same centre and data.
The summary retains twenty pairs, their signed differences, statuses, bounds and available diagnostics.
Relative cost distance uses `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
The previously declared H1 marker `1e-6`, including equality, distinguishes agreement, decrease beyond the marker and increase.
It stays separate from the `1e-10` reproduction gate and historical admission thresholds.
Failures and missing fields remain distinct and unknown, without zero substitution.

Lower cost at the same centre would be a counterexample to the old global minimum in this model.
It would qualify neither an instrument, absolute precision nor a physical cause.
No best step, new centre, covariance or readmission is selected.
These twenty cases are known and exploratory, without blinding or a fresh independent validation bank.
Generalization requires a new bank declared before analysis.
Real H2 and the broad search remain deferred; no corrective recipe is adopted automatically.

**Short check.** Both variants restart from initial S16, never from the control result.
The cache replaces none of the six Jacobian evaluations.
Marker `1e-10` checks reproduction; marker `1e-6` compares costs, without admission.

### 88.6. Observed outcome on 17 December 2026

The first pass and clean copy each pass `37` tests.
Phases `prepare`, `controls`, `intervene` and `summarize` finish with exit code `0`.
Sources and inputs stay unchanged; summarizing imports no numerical engine.
The published freeze is `e1cbed41740ca2fdfe5cb385b700bf00b901d7a3`.
The tool retains SHA-256 `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
This freeze precedes the forty fits, without a recipe change after they begin.

All twenty controls reproduce the full S16 dictionaries before the global seal and twenty interventions.
Both branches restart from S16 initial nuisance parameters; imposed centres stay identical.
All forty diagnostics are complete; no numerical failure or active bound is recorded.

| Observed count | Controls | Interventions |
|---|---:|---:|
| TRF fits | `20` | `20` |
| Total residuals, including S16 preparation and final reevaluation | `439` | `663` |
| Callable Jacobians | `24` | `89` |
| Complete diagnostics | `20` | `20` |

The total is `40` TRF calls; every Jacobian retains its six residual evaluations.

| Cost comparison at marker `1e-6` | Count |
|---|---:|
| Decrease beyond the marker | `19` |
| Agreement within the marker, including equality | `1` |
| Increase beyond the marker | `0` |
| Failure / missing cost | `0 / 0` |

All twenty interventions stop on `ftol`, the cost-variation criterion, with status `2`.
The number `optimality` is a numerical measure related to the gradient, used by the solver for stopping.
It exceeds `1e-8` for all twenty interventions; it is neither centre error nor precision in pixels.
These stopping conditions prove no new global minimum.
Cost-variation and gradient criteria are distinct; an `ftol` stop does not guarantee a small gradient.

Decreases are observed in the nineteen known cases; they do not validate a fresh independent bank.
These numerical counterexamples show that the nineteen old solutions are not global within this model.
Old receipts already recorded `global_nuisance_minimum_verified=false`; they certified no global minimum.
The review confirms these decreases and the agreement, without certifying a new minimum.
Lower cost means reduced overall model-image differences at the same imposed centre.
It does not mean a newly detected object and demonstrates no physical cause or real-data qualification.
The next recommended check concerns the fictional H2 map with this separate profile, without another setting change.
It is not executed in this stage.
No best step, new centre, covariance, readmission or corrective setting is adopted.
Real H2 and the broad search remain deferred.

## 89. Map a fictional centre with the separate rho profile

**Purpose.** Examine sixteen fictional H2 surfaces with the S19 `rho` step rule, without another setting change.
This path accompanies `0.17.0-alpha.24`, package equivalent `0.17.0a24`.
The [S2D-20 plan](../../ROADMAP.en.md#t1-s2d-20--map-the-fictional-centre-with-the-separate-rho-profile) fixes selection, gate and limits before calculations.
**Execution status: complete fictional ledger.** All `400` cells and the summary are computed; the scope remains exploratory.

The path is intended for a beginner, from age 10 with support.
An adult can explain the grid and gate before preparing the tools.
This goal stays separate from the lower secondary school reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages, without a global conformity claim.

**Conditions.** Have the S16 plan and comparison, their H14 lineage and the complete S19 receipts.
Guides [S16](PROFILER-INFORMATION-CENTRE-T1.md) and [S19](ESSAYER-PAS-RHO-T1.md) describe these prerequisites.
The four fictional images already exist; no generator runs in this path.
No real image, FITS, truth read or hash, USB archive, astronomical query or D: write is involved.
Separate tool `examples/profile_stellar_rho_information.py` adds no `gar` command.

### 89.1. Read a map without choosing a new position

Imagine a grid around the fitted centre already retained.
Every cell imposes a small centre offset; the calculation then fits shape and background.
The map describes how cost changes when these parameters compensate for the offset.
Cost `Q` is the sum of squared weighted differences between model and image.
A lower map is neither a new detection nor instrumental precision.

The grid centre stays at the historical baseline centre, never at a generator truth.
A baseline is the reference result retained before this experiment.
Offsets `dx` and `dy` cover `[-0.5,-0.25,0,0.25,0.5]` in pixels.
Order stays group, then increasing outer `dx` and increasing inner `dy`.
Each cell restarts from its baseline's original nuisance parameters, never from the fitted zero or a neighbouring cell.
Nuisances are three shape parameters whose values can evolve.
TRF, the nonlinear solver, fits them with an imposed centre.
BVLS, the linear solver, solves background and response coefficients.

![Fictional conceptual diagram: sixteen zeros checked in both directions before four batches of ninety-six cells](../images/carte-centre-rho-t1.svg)

**Read without the image.** A five-row, five-column grid represents offsets in pixels.
Its central cell `(0,0)` holds the retained historical centre.
Sixteen origins must reproduce historical cost, without an increase or decrease beyond the marker.
Their global seal precedes the four batches of `96` nonzero cells.
The `16` zeros are included in the maximum `400` fits; they are not additional fits.
The diagram shows no measured surface, best position or application screenshot.

### 89.2. Retain the S19 mechanism

The [separate S19 profile](ESSAYER-PAS-RHO-T1.md) retains a nominal absolute `rho` step of `1e-4`.
A log-width is a logarithmic encoding that keeps a width positive.
Both log-widths retain their historical relative rules; all three shape parameters can evolve.
The `rho` step has no unit, without directly moving the centre in pixels.
SciPy sign and bound adjustments stay retained, with six real residual evaluations per Jacobian.
A Jacobian describes how differences change when a parameter varies.
The per-fit cache supplies only `f0`, a residual actually computed at the same `float64` point.
`float64` means numbers stored with `64` bits; this format lets us recover exactly the retained numerical point.
No call is implicitly removed or added to supply this base.

TRF, BVLS, model, tolerances and budgets stay as in S16/S19.
The exact S19 `rho_absolute` adapter is supplied in a copied engine namespace to the unchanged S16 function.
Historical sources, thresholds, old results and recipes stay preserved.
The pinned S19 SHA-256 is `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
A different mechanism would require new controls before the cells, without silent adaptation.

### 89.3. Pass the two-sided gate for sixteen zeros

Each origin checks two costs against historical `Q0`: reconstruction at historical coefficients and final zero cost.
The gate requires `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb)) <= 1e-6`, including equality.
It applies in both directions: a decrease beyond the marker also fails.
The floor of `1` concerns low costs; this marker is not instrumental precision.
An improvement therefore supplies no new adopted baseline to pass the gate.

Retain `Q0`, reconstructed cost, fixed cost, initial projection, final cost and signed differences.
States, diagnostics, bounds and absences stay explicit.
A failure or incident blocks all `384` nonzero cells with their reasons.
Completed and untreated origins remain retained.
All sixteen reproductions are sealed before any nonzero cell.
No historical `Q0`, marginal block `Cc` or factor `I` is replaced.

| Planned workload | Count |
|---|---:|
| Images: `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless` | `4` |
| Groups per image / surfaces | `4 / 16` |
| Grid per surface | `5×5 = 25` cells |
| Included zeros, first | `16` |
| Other cells per image / total | `96 / 384` |
| Maximum fits | `400` |

An incident reduces the workload; these ceilings are not consumption targets.
Exit code `0` describes a complete register, without guaranteeing convergence of all cells or scientific validation.

### 89.4. Prepare, check zeros and compute the four batches

**Recipe executed on local control paths.** Check each result before the next phase.
Preparation, sixteen zeros, four batches and the summary complete on these paths.
The first `profile` was blocked before pixels and fits; resumption on 21 December preserves that incident.
The four resumed batches and summary finish with exit code `0`, without tuning after results.
**Additional conditions.** Publish and seal code, tests and environment before the `400` planned cells.
Use PowerShell at the project root, with the `.venv` interpreter and pinned dependencies.
Versions: Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` and Photutils `3.1.1`.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Variables request one computation thread, without guaranteeing its application.

Monitor each real process, with a `600`-second limit per phase.
Keep peak memory below `4` GiB, over `1` GiB available and over `3` GiB free on C:.
Check each phase ends before the next; commands do not replace this external monitoring.

1. Prepare the plan from verified JSON only.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$planS19 = 'local/pas-rho/plan/plan.json'
$interventionS19 = 'local/pas-rho/intervention/intervention.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteS19 = (Get-FileHash $planS19 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention = (Get-FileHash $interventionS19 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py prepare $planS16 --expected-plan-sha $empreinteS16 --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --s19-plan $planS19 --expected-s19-plan-sha $empreinteS19 --intervention $interventionS19 --expected-intervention-sha $empreinteIntervention --output local/carte-centre-rho/plan
$LASTEXITCODE
```

**Check.** Complete preparation returns `0` and writes `plan.json`, without pixels or truth.
It also checks the old `400` results, twenty sealed S19 controls and twenty interventions before pixels.

2. Hash only the prepared plan.

```powershell
$empreintePlan = (Get-FileHash .\local\carte-centre-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 supplies `64` hexadecimal characters tied to bytes, without scientific qualification.

3. Run the sixteen zeros before other cells.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py zero local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/carte-centre-rho/zero
$LASTEXITCODE
```

**Check.** A successful gate returns `0` and retains `zero.json` with `zero-seal.json`.
A decrease beyond the marker also blocks further work; do not replace the baseline.

4. Compute the `96` nonzero cells for image `0`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 0 --output local/carte-centre-rho/image-0
$LASTEXITCODE
```

**Check.** A complete register returns `0` and writes `profile.json` with `profile-seal.json` under `image-0`.

5. Compute the `96` nonzero cells for image `1`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 1 --output local/carte-centre-rho/image-1
$LASTEXITCODE
```

**Check.** A complete register returns `0` and retains both files under `image-1`.

6. Compute the `96` nonzero cells for image `2`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 2 --output local/carte-centre-rho/image-2
$LASTEXITCODE
```

**Check.** A complete register returns `0` and retains both files under `image-2`.

7. Compute the `96` nonzero cells for image `3`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 3 --output local/carte-centre-rho/image-3
$LASTEXITCODE
```

**Check.** A complete register returns `0` and retains both files under `image-3`.

8. Assemble sealed receipts without a numerical engine or pixels.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py summarize local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --profiles local/carte-centre-rho/image-0 local/carte-centre-rho/image-1 local/carte-centre-rho/image-2 local/carte-centre-rho/image-3 --output local/carte-centre-rho/summary
$LASTEXITCODE
```

**Check.** Complete summarizing returns `0` and retains `summary.json`, `report.md` and described `surface.svg`.

9. Read retained states and counts.

```powershell
$synthese = Get-Content .\local\carte-centre-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code, zero_gate_passed | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\carte-centre-rho\summary\report.md
```

**Check.** The expected schema is `gar-stellar-rho-information-summary-1`.
Other schemas are `gar-stellar-rho-information-plan-1`, `gar-stellar-rho-information-zero-1` and `gar-stellar-rho-information-profile-1`.

### 89.5. Read the map and handle a stop

Compare all `400` states with the same S16 identifiers; retain every signed difference.
Fixed cost, initial linear projection and final cost describe different stages.
Their decreases must not be confused.
The local Gauss–Newton prediction reuses `I × deltaᵀ Cc⁻¹ delta`, only where its historical prerequisites are established.
`delta` is the imposed offset; `Cc` is the historical marginal centre block.
The factor remains `I=max(1,Q0/(N-9))`, with `N` retained values and historical degrees of freedom `N-9`.
A missing or invalid block makes prediction unknown, without zero substitution.

This local approximation is not an exact nonlinear Hessian.
No new covariance, probability, best position, admission or physical cause is calculated or certified.
Surfaces remain conditional on recorded stopping conditions, without proof of a global minimum.
Images and cases are known; this map establishes neither independent validation nor generalization.
Real H2 and the broad search remain deferred; a new domain requires a bank declared before analysis.

| Symptom | Action and result to check |
|---|---|
| Hash or lineage refused | Return to the exact receipt and sources; do not substitute another result |
| Zero gate fails, even through improvement | Retain values and reasons; the other `384` cells stay blocked |
| Ordinary numerical failure | Retain the cell, its state and available diagnostics |
| Source, data, cache or resource incident | Stop the phase; retain remaining cells with their reason |
| Exit code `2` or incomplete product | Keep stderr before folder creation, then available progress and incident evidence |

No retry, another start or fallback step replaces an unfavourable case.
A complete summary can include declared numerical failures; it does not become scientific success.

**Short check.** The sixteen zeros are included in the four hundred cells.
A decrease beyond the marker fails the gate, as an increase does.
The fitted zero does not become the start for neighbouring cells.

### 89.6. Historical checkpoint: partial stop on 17 December 2026

The first attempt records `8` successful tests and `6` fixture errors involving the `group_order` field.
After correcting this fixture, the `6` targeted tests pass, then all `14` pass in the clean copy.
Scientific code stays unchanged; the first pass was not fully successful.
The published freeze is `9ceeee5b4d20c5079b7ced18bcb496640d906678`.
The tool retains SHA-256 `ba3d5bf45d052b9ff31e49a1525db82c8d1625b5606c0b5805174ad5e525ee0a`.

Preparation and all sixteen zeros finish with exit code `0`.
Review confirms the two-sided `1e-6` gate, with a maximum relative difference of approximately `1.4390475e-10`.
No new baseline is adopted.

| Recorded item | State or count |
|---|---:|
| Computed zeros / nuisance fits | `16 / 16` |
| Residuals, including preparation and final reevaluation | `256` |
| Complete diagnostics | `16` |
| Computed nonzero cells | `0 / 384` |
| Summary and assembled surfaces | unexecuted |

The eight noisy origins stop on `ftol`, status `2`, the cost-variation criterion.
The eight noiseless origins stop on `xtol`, status `3`, the small-step criterion.
These stopping conditions certify no global minimum.

The first image-`0` `profile` returns exit code `2` before reading pixels or fitting.
The guard refuses a parent folder that the coordinator had not prepared; this coordination incident remains recorded.
Guards are therefore not described as universally empty.
The coordinator then creates this parent and prepares a separate private `v2` launcher, without changing old helpers or expanding their permissions.
Clarification is published in `20f7ec5`; this `v2` launcher remains unexecuted.

The quota threshold of `50%` remaining is observed; no further scientific calculation runs.
All `384` cells and summarizing remain unexecuted; the `400` cells are not reported as computed.
The PR stays draft and `main` retains `0.17.0-alpha.23` at this stop.
The planned commands above do not constitute a verified complete reproduction.

No new map, covariance, best position, admission or generalization follows from the zeros alone.
Real H2 and the broad search remain deferred; historical results stay retained.
Resuming requires following the plan and this stop's evidence, without tuning after results.

### 7. Completed fictional ledger resumed on 21 December 2026

The resumption plan is published in `7a8b7ea`, before the new calculations.
Launcher `v2` completes four batches of `96` cells, then the summary, with exit code `0`.
These five phases record no new guard incident.
The first exit-code-`2` stop remains preserved; guards are not described as always empty.
The sixteen validated zeros and fourteen clean-copy tests are not rerun during this resumption.
Scientific source, settings, historical measurements and references remain unchanged.

| Item observed in the final ledger | Count |
|---|---:|
| Fictional images / surfaces | `4 / 16` |
| Zeros / nonzero cells | `16 / 384` |
| Computed cells / nuisance fits | `400 / 400` |
| Complete diagnostics | `400` |
| Total residuals, including preparation and final reevaluation | `14548` |
| Numerical failures / non-executable cases | `0 / 0` |
| Free-centre fits | `0` |

The summary retains `summary.json`, `report.md` and `surface.svg`.
Complete stencils remain in sealed phases; the summary retains their references.
A stencil is the set of neighbouring points used to compute a derivative.
The public figure above remains a conceptual diagram; it does not show these surfaces measured on fictional images.

| Comparison with the same S16 cells at marker `1e-6` | Count |
|---|---:|
| Lower cost beyond the marker | `19` |
| Agreement within the marker, including equality | `381` |
| Higher cost beyond the marker | `0` |

Lower cost means reduced overall model-image differences at the same imposed centre.
It does not mean a newly detected object and certifies no new global minimum.
All `384` nonzero cost differences remain positive relative to historical `Q0`.
No winning cell or new position is selected.

The historical Gauss–Newton prediction is available for all `400` cells.
It remains a local approximation, without a new covariance or exact nonlinear Hessian.
References `Q0`, `Cc` and `I` remain historical; their presence does not qualify a real measurement.
These four images and their cases were known before testing; no independent generalization is demonstrated.
All `400` values of `optimality` exceed `1e-8`; the gradient criterion `gtol` is therefore unmet.
`optimality` is a gradient-related numerical measure, without pixel-precision units.
Stopping statuses prove neither stationarity nor a new global minimum.
The integration decision for PR `66` follows review; this outcome does not presume it.
Real H2 and the broad search remain deferred; no corrective recipe is adopted.

## 90. Prepare a real rho-profile trial with a fictional example

**Purpose.** Learn the process on an invented image before a limited trial on private real copies.
This guide accompanies `0.17.0-alpha.25`, package equivalent `0.17.0a25`.
The [S21 plan](../../ROADMAP.en.md#t1-s2d-21--h2-trial-limited-to-the-two-historical-real-primaries) precedes code and fixes limits.
**Status: fictional demonstration and limited trial complete.** Execution remains distinct from scientific qualification of measurements.

This path targets beginners from age 10 with support.
An adult can help read commands and messages.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Understand the two gates

An initial reference is a result retained before small centre offsets; files also use the word `baseline`.
Cost `Q` adds squared weighted differences between model and image.
Weighting means applying a retained weight to each difference during comparison.
`Q0` is the historical reference cost.

The zero fixes the initial centre without an offset.
The two groups stay ordered `00`, then `01`, with their respective backgrounds unchanged.
A first gate checks cost reconstructed with historical coefficients.
A second checks zero cost after fitting shape and background.
Both comparisons require `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, including equality.
A decrease beyond the marker also blocks further work; it creates no adopted new reference.
The floor `1` concerns low costs; this marker does not measure instrumental precision.

![Fictional conceptual diagram: two checked zeros precede other cells, with a retained blocking branch](../images/profil-rho-reel-t1.svg)

**Read without the image.** The demonstration invents an image and actually computes its references.
It checks two zeros included in the maximum fifty cells.
If gates pass, forty-eight additional cells can be computed.
If a gate fails, these cells remain blocked with their reasons.
The summary keeps computed, pending and blocked states without fabricating convergence.
The diagram shows the planned path without a Seestar image or observed result.

### 2. Retain the same computation

The [preceding fictional profile](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) explains the separate `rho` rule.
`rho` describes a shape parameter; its nominal step `1e-4` is dimensionless, without directly moving the centre.
Both log-widths retain their historical rules.
A log-width encodes width using its logarithm; this representation keeps width positive.
TRF, the nonlinear solver, fits shape at the imposed centre.
BVLS, the linear solver, solves background and response coefficients for each residual.
A residual is a weighted difference between model and data.

SciPy is the numerical library used here.
The Jacobian describes how residuals change when a parameter changes.
Each Jacobian keeps six actual residual calls, with SciPy bound adjustments.
The cache, temporary calculation memory, supplies only `f0`, a residual already computed at the exact same point.
Numbers use `float64`, a 64-bit encoding that allows recovery of this numerical point.
No hidden call replaces an absent base.
Each cell starts from its original reference, never a fitted zero or neighbour.

S16/S19 source, engines, thresholds, masks, weights and historical references remain preserved.
FITS is a file format that stores an image with its information.
The native reader applies `BSCALE` and `BZERO` only once: these FITS keywords describe value scale and offset.
It does not demosaic, flip or resample the image.
Coordinates keep their native origin; no alternative file is selected to pass a gate.

### 3. Run only the public fictional path

**Conditions.** Use this version's source and the `.venv` interpreter from the project root.
The [fictional S20 path](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) provides its plan, summary and lineage.
These JSON documents are workshop prerequisites; no real report replaces them.
An interpreter runs Python instructions, the language of this project.
Folder `.venv` contains that tool and libraries specific to the project.
A SHA-256 hash is an identifier computed from file bytes.
GiB is a unit of size for memory or files.
Publish and seal code, tests and environment before selected trials.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Prepare their parents before the monitored process without widening computation permissions.

Monitor the actual process: `600` seconds per phase, peak below `4` GiB, free RAM above `1` GiB.
Keep more than `3` GiB free on C:, then check each completion before the next phase.
Commands do not replace external monitoring.
The workshop FITS is invented; no public step reads a private Seestar photo.

1. Create the fictional image and its references.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py demo --output local/atelier-rho-reel
$LASTEXITCODE
```

**Check.** `demo` creates only `demo.fit`, `synthetic-receipt.json` and manifest `plan.json` with references actually computed.
It executes no grid cell; the following phases stay separate.

2. Read both created fictional documents.

```powershell
Get-Content .\local\atelier-rho-reel\synthetic-receipt.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
Get-Content .\local\atelier-rho-reel\plan.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
```

**Check.** The receipt declares `gar-real-rho-synthetic-receipt-1`.
The first `plan.json` is a fictional manifest, not the prepared trial plan.
No fabricated D10 receipt or Seestar result is created.

3. Prepare the plan from fictional evidence.

```powershell
$manifeste = 'local/atelier-rho-reel/plan.json'
$recu = 'local/atelier-rho-reel/synthetic-receipt.json'
$planS20 = 'local/carte-centre-rho/plan/plan.json'
$syntheseS20 = 'local/carte-centre-rho/summary/summary.json'
$hManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
$hRecu = (Get-FileHash $recu -Algorithm SHA256).Hash.ToLowerInvariant()
$hPlanS20 = (Get-FileHash $planS20 -Algorithm SHA256).Hash.ToLowerInvariant()
$hSyntheseS20 = (Get-FileHash $syntheseS20 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py prepare $manifeste --expected-manifest-sha $hManifeste --s15 $recu --expected-s15-sha $hRecu --s20-plan $planS20 --expected-s20-plan-sha $hPlanS20 --s20-summary $syntheseS20 --expected-s20-summary-sha $hSyntheseS20 --output local/atelier-rho-reel/prepare
$LASTEXITCODE
```

**Check.** Complete preparation writes `prepare/plan.json` without accessing pixels.
The eight named options identify four inputs and their hashes.
The name `--s15` stays exact; this workshop supplies the fictional receipt without a real report.

4. Compute the prepared plan hash.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-rho-reel\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** SHA-256 identifies its bytes with `64` hexadecimal characters; it is not scientific qualification.

5. Run both zero checks.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py zero local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --output local/atelier-rho-reel/zero
$codeZero = $LASTEXITCODE
$codeZero
```

**Check.** A passed gate writes `zero.json` and `zero-seal.json`, with code `0`.
If the gate fails, retain states and go directly to step 7.
Do not run other cells to search for a better result.

6. If both gates pass, compute the other cells.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py profile local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero --output local/atelier-rho-reel/profile
$LASTEXITCODE
```

**Check.** A complete ledger retains `profile.json` and `profile-seal.json`.
Numerical failures stay recorded states; they are not erased.
After a source or resource incident, stop and retain logs.

7. Assemble available states.

```powershell
$profilArgs = @()
if (Test-Path .\local\atelier-rho-reel\profile\profile.json) {
    $profilArgs = @('--profile', 'local/atelier-rho-reel/profile')
}
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py summarize local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero @profilArgs --output local/atelier-rho-reel/summary
$LASTEXITCODE
```

**Check.** `$profilArgs` is an argument list; it remains empty if no profile file exists.
The summary can therefore retain a boundary after a blocked gate without inventing a profile.
False `execution_complete` and code `2` mean that not all calculations are executed.
A complete state ledger is neither complete execution nor scientific success.

8. Read the retained fictional outcome.

```powershell
Get-Content .\local\atelier-rho-reel\summary\summary.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content .\local\atelier-rho-reel\summary\report.md
```

**Check.** The outcome retains `summary.json`, `report.md` and described figure `surface.svg`.
The fictional phases were checked in the monitored workshop; also check each output during a new reproduction.

### 4. Understand phases without using private data

| Phase | Role and result to check |
|---|---|
| `prepare` | Check JSON evidence and fix both problems before pixels |
| `zero` | Check and seal both reproductions in the retained order |
| `profile` | Require that seal before forty-eight other cells |
| `summarize` | Read receipts without a numerical engine, retaining explicit missing or blocked states |

Cells follow a grid of five rows and five columns per problem.
The grid uses `[-0.5,-0.25,0,0.25,0.5]` pixels; zeros belong to the fifty cells.
The centre remains imposed during fitting; no best position is selected.
Historical factor `I=max(1,Q0/(N-9))` and marginal covariance block `Cc` remain unchanged.
`N` counts retained values; covariance is a table describing linked parameter variations.
The local Gauss–Newton prediction stays unknown if prerequisites are missing, without invented zero or table.
It does not become an exact nonlinear Hessian, the complete cost-curvature table.

A provenance proof checks the code and libraries actually used.
Explaining the version literal alone stays an in-memory comparison; normalized bytes are never executed.
Old receipts keep their date and scope without new qualification.
A real trial reads only the authorized local copy, without USB, catalogue or astronomical network.
New real reports, values and media stay private; only general status and limits can be published.

### 5. Handle a problem

| Symptom | Action and result to check |
|---|---|
| Output folder already exists | Choose a fresh folder; retain previous logs |
| A hash or version proof fails | Retain the reason; no pixel access may precede these gates |
| Zero cost differs too much, even downwards | Preserve the boundary; following cells remain blocked |
| A diagnostic value is missing | Preserve its absence and reason; do not substitute zero |
| Source, data, cache or resource incident occurs | Stop the phase and retain remaining cells with reasons |
| Code is `2` | Read retained states; do not announce fifty successful calculations |

A gate failure ends this trial without a different step, alternative file, fallback start or repeated fits.
These exploratory surfaces prove neither an exact position, displacement, global minimum nor physical cause.
No historical refusal is automatically readmitted; this experiment identifies no candidate or satellite.
Experimental commands stay separate from `gar`; the DITA manual gains no new application command.

**Short check.** A decrease beyond the marker also blocks further work.
A computed fictional result remains fictional; a complete ledger can describe blocked cells.

### 6. Outcome on 21 December 2026

**Tests and fictional demonstration.** The clean copy passes `28` tests.
One fixture, a test example, and three publication paths were corrected before freezing S21 code.
Historical engines and thresholds remain intact; initial errors are not described as successful tests.
The published freeze is `de6b7ed5fafc5ed9e71492d15e83fb5b12b95f6b`.
The tool SHA-256 is `6f4397ee9c16903f9f8bd842b46692b9a5d35ea1acd5f93e3260c8d3878897b8`.
The separate fictional phases finish with code `0`, without a guard incident.

| Item observed in the fictional demonstration | Count |
|---|---:|
| Initial references actually computed | `2` |
| Computed cells / complete diagnostics | `50 / 50` |
| Residuals | `1487` |
| Jacobians | `198` |
| Numerical failures | `0` |
| Stops through `gtol` / `ftol` / `xtol` | `1 / 47 / 2` |

`gtol` concerns a gradient-related numerical measure; `ftol` concerns cost variation and `xtol` step size.
The gradient describes how cost varies locally.
In `49` fictional cases, `optimality` exceeds `1e-8`; the `gtol` criterion is unmet.
`optimality` is a calculation measure, not centre error in pixels.
None of these stops certifies a global minimum or instrumental precision.
These numbers describe only the fictional workshop, without a new Seestar observation.

**Private real-trial status: complete.** Prerequisite gates pass, then the limited ledger executes through its summary.
Integrity checks stay preserved, without a resource or guard incident in these phases.
No new real numerical value, path, coordinate, timestamp or medium is published in this guide.
The coordinator provides this status; real reports remain private.

**Scope.** Source, thresholds, historical references and refused measurements remain preserved.
This trial adopts no new covariance, position, precision, readmission or corrective recipe.
It proves neither a new global minimum, displacement, physical cause nor identification.
The general search remains subject to project criteria; this limited trial does not automatically authorize it.

## 91. Compare profiles with a control, using two fictional regions

**Purpose.** Compare two invented regions with the same rules, without confusing their references.
This guide accompanies `0.17.0-alpha.26`, package equivalent `0.17.0a26`.
The [S22 plan](../../ROADMAP.en.md#t1-s2d-22--compare-refusals-with-a-historically-accepted-control) precedes code and fixes limits.
**Status: limited fictional demonstration and real comparison complete.** Execution remains distinct from scientific qualification of measurements.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Understand both roles

A control is a comparison point; it does not automatically provide the true answer.
In the private real trial, historical rules accept the control in groups `00` and `01`.
It is selected in historical order before examining new results, without ranking by brightness.
Accepted by these rules means neither a true position nor verified instrumental precision.
[S21](ESSAYER-PROFIL-RHO-REEL-T1.md) retains its refusals and their results; they are not renamed accepted.

In the public fictional workshop, two regions have roles `reference` and `witness`.
These names are process labels, not astronomical truths.
The program actually computes four initial references, also called `baselines`, without forcing an accepted/refused decision.
Each region keeps its own pixels, guide, mask, background and weights.
The guide is the centre around which pixels are retained; the mask identifies excluded pixels.

![Fictional conceptual diagram: two regions retain their references before comparison by group and offset](../images/temoin-accepte-t1.svg)

**Read without the image.** An invented image contains two regions and four computed initial references.
Each role checks its two zeros before other cells.
Both roles can produce a maximum of one hundred fictional cells, beyond the four initial fits.
Comparison pairs identical groups and offsets without mixing references or replacing unknowns with zero.
The diagram explains the process without showing measured pixels or an application screenshot.

Cost `Q` adds squared weighted differences between model and image.
Weighting means applying a retained weight to each difference during comparison.
Each reference retains its own historical cost `Q0`.
A zero imposes its initial centre without an offset.
Reconstructed and zero costs are compared with their `Q0`: `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, equality included.
A decrease beyond the marker also blocks further work; it creates no adopted new reference.
The marker is not instrumental precision.
Each group follows a `5 × 5` grid, with `[-0.5,-0.25,0,0.25,0.5]` pixels per axis.
Order remains `00`, then `01`, with increasing outer horizontal and inner vertical offsets.

### 2. Retain the same computation

The [preceding fictional profile](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) explains the separate `rho` rule.
`rho` describes a shape parameter; its nominal step `1e-4` is dimensionless, without directly moving the centre.
Both log-widths retain their historical rules.
A log-width encodes width using its logarithm; this representation keeps width positive.
TRF, the nonlinear solver, fits shape at the imposed centre.
BVLS, the linear solver, solves background and response coefficients for each residual.
A residual is a weighted difference between model and data.

SciPy is the numerical library used here.
The Jacobian describes how residuals change when a parameter changes.
Each Jacobian keeps six actual residual calls, with SciPy bound adjustments.
The cache, temporary calculation memory, supplies only `f0`, a residual already computed at the exact same point.
Numbers use `float64`, a 64-bit encoding that allows recovery of this numerical point.
No hidden call replaces an absent base.
Each cell starts from its original reference, never a fitted zero or neighbour.

S16/S19 source, engines, thresholds, masks, weights and historical references remain preserved.
FITS is a file format that stores an image with its information.
The native reader applies `BSCALE` and `BZERO` only once: these FITS keywords describe value scale and offset.
It does not demosaic, flip or resample the image.
Coordinates keep their native origin; no alternative file is selected to pass a gate.

### 3. Run only the fictional workshop

The [installation guide](../../INSTALL.en.md) explains creating `.venv` and installing the project.
The project's declared Python minimum, `3.12`, does not replace the precise verified recipe below.
Keep these versions to reproduce this trial; no compatibility with another version is assumed.
If provenance differs, retain its refusal instead of bypassing the gate.

| Component | Observed version | Role |
|---|---|---|
| Python | `3.13.6` | Execute instructions |
| NumPy | `2.4.1` | Handle numerical arrays |
| SciPy | `1.18.1` | Solve fits |
| Astropy | `7.2.0` | Read the FITS format |
| Photutils | `3.1.1` | Provide tools for light sources |
| Pillow | `13.0.0` | Provide image tools |
| pytest, for tests | `7.4.4` | Check software contracts |

Use this version's source and the `.venv` interpreter from the project root.
An interpreter runs Python instructions; `.venv` contains that tool and libraries specific to the project.
A SHA-256 hash is an identifier computed from file bytes.
Choose fresh folders under `local/`, without symbolic links or reparse points.
Prepare their parents before the monitored process without widening computation permissions.
Monitor the actual process: `600` seconds per phase and peak below `4` GiB.
Keep free RAM above `1` GiB.
Keep more than `3` GiB free on C:; check each completion before the next phase.
GiB is a unit of size for memory or files.
These commands do not replace external monitoring.
Publish and seal code, tests and environment before selected trials.

1. Create the fictional image and its references.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py demo --output local/atelier-temoin
$LASTEXITCODE
```

**Check.** `demo` creates only `demo.fit`, `synthetic-receipt.json` and manifest `plan.json`, with four references actually computed.
No grid cell is executed in this first command.

2. Prepare the two-role plan from the fictional manifest.

```powershell
$manifeste = 'local/atelier-temoin/plan.json'
$empreinteManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py prepare $manifeste --expected-manifest-sha $empreinteManifeste --output local/atelier-temoin/prepare
$LASTEXITCODE
```

**Check.** Complete preparation writes `prepare/plan.json` without opening pixels.
S21 options are absent in the demonstration; no real report must replace them.

3. Compute the prepared plan hash.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-temoin\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**Check.** The hash identifies plan bytes; it is not scientific qualification.

4. Check both fictional zeros for role `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --output local/atelier-temoin/reference-zero
$LASTEXITCODE
```

**Check.** A passed gate retains `zero.json` and `zero-seal.json`.
If the gate fails, retain the boundary and go directly to step 6.

5. If the gate passes, compute other cells for role `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero --output local/atelier-temoin/reference-profile
$LASTEXITCODE
```

**Check.** The ledger retains `profile.json` and `profile-seal.json`, with failures explicit.
On a source or resource incident, stop and retain logs.

6. Assemble role `reference` states.

```powershell
$profilReferenceArgs = @()
if (Test-Path 'local/atelier-temoin/reference-profile/profile.json') {
    $profilReferenceArgs = @('--profile', 'local/atelier-temoin/reference-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero @profilReferenceArgs --output local/atelier-temoin/reference-summary
$LASTEXITCODE
```

**Check.** The argument list remains empty if no profile exists; no convergence is fabricated.
The summary retains `summary.json`, `report.md` and `surface.svg`.

7. Check both fictional zeros for role `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --output local/atelier-temoin/witness-zero
$LASTEXITCODE
```

**Check.** The same gates apply, including after a decrease beyond the marker.
If the gate fails, retain the boundary and go directly to step 9.

8. If the gate passes, compute other cells for role `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero --output local/atelier-temoin/witness-profile
$LASTEXITCODE
```

**Check.** Every cell starts from its original reference, never a fitted zero or neighbour.

9. Assemble role `witness` states.

```powershell
$profilTemoinArgs = @()
if (Test-Path 'local/atelier-temoin/witness-profile/profile.json') {
    $profilTemoinArgs = @('--profile', 'local/atelier-temoin/witness-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero @profilTemoinArgs --output local/atelier-temoin/witness-summary
$LASTEXITCODE
```

**Check.** The ledger retains computed, pending and blocked states without confusing them.

10. Compare both fictional summaries.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py compare local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --reference local/atelier-temoin/reference-summary --witness local/atelier-temoin/witness-summary --output local/atelier-temoin/comparison
$LASTEXITCODE
```

**Check.** Comparison reads JSON only and verifies hashes, roles, plans and seals.
It writes `comparison.json`, `report.md` and `comparison.svg`.

11. Read the retained fictional outcome.

```powershell
Get-Content 'local/atelier-temoin/comparison/comparison.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content 'local/atelier-temoin/comparison/report.md'
```

**Check.** Identical groups and offsets are paired; an absent pair stays unknown without zero substitution.

12. If available, inspect fictional view data.

```powershell
if (Test-Path 'local/atelier-temoin/witness-zero/fixed-views.json') {
    Get-Content 'local/atelier-temoin/witness-zero/fixed-views.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
}
```

**Check.** `fixed-views.json` and `fixed-views.svg` describe four references in the control-zero folder.
Rendering them neither rereads FITS nor runs another fit.

### 4. Read views without confusing display and calculation

Data are values retained from the image.
The fixed model is a prediction computed with initial parameters without refitting them.
The residual shows differences between data and model; computation retains historical weights.
A PRF evaluation computes model-predicted light; it is not another fit.
Views use at most four additional fixed PRF evaluations without changing analysis pixels.
The same deterministic display scales serve compared cases, with mask and parity indicated.
A display scale turns values into visible levels without replacing calculation data.
A shared scale can hide weak contrast; a figure does not establish precision.
Parity identifies the pixel group in the native frame.
No interpolation, the creation of intermediate values, changes these analysis pixels.

Absolute costs are not comparable as though brightness, backgrounds and noise were identical.
Each reference retains its own `Q0`, weights and marginal covariance block `Cc`.
Covariance is a table describing linked parameter variations.
The local Gauss–Newton prediction is used only where prerequisites exist; otherwise it stays unknown.
No new covariance, pixel precision, probability or identity is computed.

### 5. Keep real-trial differences explicit

Role `reference` reads retained S21 results only, without repeating their fits.
On real data, `zero` and `profile` commands with that role are refused before pixels.
Its summary requires the old S21 `zero` directory and also checks the old `profile` if that option is supplied.
Only role `witness` runs limited new calculations after selection and provenance proof.
A provenance proof checks sources and libraries actually loaded.
Only the version-literal difference is explained in memory; normalized bytes are never written or executed.
Old receipts retain their date and scope without requalification.

Real data come from the same preselected local copy, without USB, catalogue or astronomical network.
Real views, paths, timestamps, coordinates and new numerical details remain private.
This guide publishes fictional examples only; just general real-comparison status and limits may be announced.
Shared or different behaviour helps guide checks; it identifies no single cause.
No historical refusal is readmitted and this comparison identifies no object.

### 6. Handle a problem

| Symptom | Action and result to check |
|---|---|
| A folder already exists | Choose a fresh folder; retain previous logs |
| A hash, role or provenance differs | Retain the reason; no pixel may precede these gates |
| Zero cost differs too much, even downwards | Preserve the boundary; do not replace its reference |
| A diagnostic or pair is missing | Keep unknown state; do not fabricate zero |
| Source, data, cache or resource incident occurs | Stop the phase; retain remaining states and reasons |
| An image appears different on screen | Check retained units and scales without changing analysis pixels |

A failed gate closes this trial without another step, new start, alternative source or repeated fits.
A complete ledger can describe blocked states; that does not complete their execution.
Code `2` signals a boundary or incomplete output; code `0` does not certify scientific success.
Results prove neither a true position, global minimum, single cause nor general performance.
Experimental commands stay separate from `gar`; the DITA manual retains its existing scope.

**Short check.** Historical acceptance does not mean a true position.
Both roles keep their own references; an absent result does not become zero.

### 7. Outcome on 22 December 2026

**Tests and fictional demonstration.** The clean copy passes `28` tests.
Initial passes found incomplete example data in test doubles.
These examples were corrected before freezing; scientific code stayed unchanged during those corrections.
Initial errors are not described as successes.
Plan `461981e4b4e00a7d4397d26141089fbd67fd50e6` and source `ac17aee44a5a0ab256499b540348b3e56efa6d52` are published before selected trials.

| Item observed in the fictional demonstration | Count |
|---|---:|
| Initial references actually computed | `4` |
| Computed cells, both roles combined | `100` |
| Pairs by group and offset | `50` |
| Passed zero gates | `4` |
| Positive nonzero differences relative to the respective Q0 | `96` |
| Active bounds | `0` |

All four fictional references are accepted by calculation without a forced decision.
The demonstration therefore does not reproduce real refusals; it checks this process on two invented regions.
The four fixed views are retained in JSON and SVG; they add no fit.
Initial reference fits remain separate from the hundred profile cells.
These computed states certify no global minimum, instrumental precision or true position.

**Retained fictional collection incident.** A summary was launched before final collection of the preceding profile result.
Both processes then return `0` and sealed products are revalidated.
The incident remains logged; no fit or decode is added or repeated, and no source is changed.
A phase's completion must always be collected before launching a dependent phase.

**Private real-comparison status: complete.** Internal reviews report no blocker within this limited scope.
Results and views stay private; no new real numerical value, path, timestamp, coordinate or medium is published here.
Historical S21 refusals remain unchanged without repeating their fits.
Historical source and thresholds stay preserved; no new measurement is readmitted.
The coordinator provides this status; it qualifies neither covariance, position, precision, global minimum, identity nor general performance.
Comparison helps prepare later checks; it demonstrates no single physical cause.
The general search retains its criteria; this limited experiment does not automatically authorize it.

## 92. Describe displacement scales from retained reports

**Purpose.** Describe the same displacements in several ways without rereading an image or fitting again.
This guide accompanies `0.17.0-alpha.27`, package equivalent `0.17.0a27`.
The [S23 plan](../../ROADMAP.en.md#t1-s2d-23--describe-displacement-scales-from-reports) fixes inputs, descriptors and limits before calculation.
**Status: limited fictional and real analyses complete.** Execution remains distinct from scientific qualification of measurements.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. One step, several descriptions

A displacement indicates how far an imposed centre moves from its initial reference.
A pixel is an image cell; no new image is opened here.
`dx` indicates horizontal offset; `dy`, vertical offset.
An initial reference is the result retained before grid offsets.
The grid remains S22's, with the same states; no new position is sought.

The same pixel step can occupy a different share of a wider source.
A width describes the spread of the light model without guaranteeing centre precision.
The file retains axis widths under names `sigma_x` and `sigma_y`.
These values do not become new measured instrumental errors.

![Conceptual diagram: the same offsets are described in pixels, relative to widths and through a retained formal distance](../images/echelles-locales-t1.svg)

**Read without the image.** The same retained state supplies three descriptions without changing its displacement.
Native distance uses pixels; axis ratios use widths specific to the reference.
Formal distance reuses a local prediction and an already recorded factor.
Missing information stays unknown with its reason; the diagram shows neither a real measurement nor a new image.

### 2. Read the three descriptors

A descriptor is a number describing a property without deciding whether the result is accepted.
Units indicate how to read that number.
A square root turns squared distance into distance; formulas write it as `sqrt`.

| Description | Retained formula | Unit and limit |
|---|---|---|
| Native distance | `sqrt(dx²+dy²)` | Native pixels; no image transformation |
| Axis displacements by width | `dx/sigma_x`, `dy/sigma_y` | Dimensionless; signs retained, reference-specific widths |
| Width-relative distance | `sqrt((dx/sigma_x)²+(dy/sigma_y)²)` | Dimensionless; this summary does not become position uncertainty |
| Formal distance | `sqrt(prediction_GN/I)` | Dimensionless; uses already retained values only |

The axis norm does not correct `rho`, a model shape parameter.
Squared native distance is `dx²+dy²`.
Six descriptive grouping values are fixed: `0`, `0.0625`, `0.125`, `0.25`, `0.3125`, `0.5` squared pixels.
They come from the grid; no value is chosen after inspection to manufacture a locality threshold.
A squared pixel here is the unit of a squared distance, not a newly measured image area.

`prediction_GN` is the cost change predicted by the already recorded local Gauss–Newton approximation.
`I` is the historical inflation factor retained with that prediction.
The new analysis recalculates neither that factor nor covariance.
Covariance is a table describing linked parameter variations; no matrix is inverted in this stage.
Formal distance becomes neither a probability nor validated instrumental uncertainty.

Cost `Q` adds squared weighted differences between model and data.
Weighting means applying a retained weight to each difference.
`Q0` is the initial reference cost; `deltaQ` is the difference from that cost.
The source-specific relative change uses `deltaQ/max(1,abs(Q0))`, where `abs` removes the sign.
Normalizing by `Q0` does not erase background, noise or brightness differences between sources.
The observed/predicted ratio stays unknown at the centre, with a nonpositive prediction or when a prerequisite is missing.
An absence never becomes zero to fill a table.

### 3. Prepare fictional reports without rerunning S22

The [installation guide](../../INSTALL.en.md) describes the project environment.
S23 analysis uses Python `3.13.6` and its standard library, the tools supplied with Python.
The declared project minimum, `3.12`, does not replace this observed recipe; no other version is certified.
The `.venv` interpreter runs Python code from the S23 copy.

The [fictional S22 path](COMPARER-TEMOIN-ACCEPTE-T1.md) must already have created its plan, comparison and cited JSON.
These artifacts come from version `0.17.0-alpha.26`; metadata is read without rerunning a historical version gate.
Under the current version, do not rerun S22 commands to recreate those results.
If the workshop is missing, create it in a separate source copy of S22 version `0.17.0-alpha.26`, following its guide.
Keep the directory structure and referenced files; moving only the plan and comparison is insufficient.
Summaries and JSON evidence must remain accessible with the same relative paths and hashes.

The base is the folder containing this retained workshop.
By default it is the current repository root.
`GAR_BENCHMARK_BASE` identifies this local-data base without selecting an old engine.
If the workshop comes from another copy on C:, replace the first line of step 1 with its absolute path.
The S23 driver stays in its own source; inputs, references and outputs remain under the chosen base's `local/`.
The following command paths refer only to the fictional workshop.

Choose a fresh output folder without symbolic links or reparse points.
Keep the base on C:, without USB, D:, catalogue or analysis network access.
Monitor the actual process: `600` seconds, peak below `4` GiB, free RAM above `1` GiB.
Keep more than `3` GiB free on C:.
GiB is a size unit for memory or files.
Collect analysis completion before using its output; commands do not replace this monitoring.

1. Set the fictional base, paths and hashes.

```powershell
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$planS22 = Join-Path $baseAtelier 'local/atelier-temoin/prepare/plan.json'
$comparaisonS22 = Join-Path $baseAtelier 'local/atelier-temoin/comparison/comparison.json'
$sortie = Join-Path $baseAtelier 'local/echelles-t1'
$empreintePlan = (Get-FileHash $planS22 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS22 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** `$baseAtelier` must identify the retained base on C:.
A SHA-256 hash is an identifier computed from file bytes.
For another retained copy, replace the first line with its absolute path without modifying JSON.

2. Analyze both verified JSON files.

```powershell
.\.venv\Scripts\python.exe examples/describe_stellar_locality.py analyze $planS22 --expected-plan-sha $empreintePlan --comparison $comparaisonS22 --expected-comparison-sha $empreinteComparaison --output $sortie
$LASTEXITCODE
```

**Check.** Code `0` means a complete verified ledger, not scientific success.
Code `2` retains an error or incomplete output; do not interpret it as qualification.
The driver writes `analysis.json`, `report.md` and `scales.svg` in the fresh folder.

3. Read retained output status.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code | ConvertTo-Json
```

**Check.** Status fields must confirm finished publication and no late input change.
A failed check retains its reason; do not replace missing data with zero.

4. Read the bilingual report.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** The report retains descriptive groups and unknowns without an automatic locality threshold.

5. Open the figure in a local viewer.

```powershell
Invoke-Item (Join-Path $sortie 'scales.svg')
```

**Check.** The figure supports the text; it shows neither a new image nor a validated confidence ellipse.

### 4. Retain unknowns and limits

| Situation | State to retain |
|---|---|
| Missing, nonfinite or nonpositive width | Unknown relative descriptor with its reason |
| Invalid historical prediction or factor | Unknown formal distance; no new covariance |
| Grid centre or nonpositive prediction | Unknown observed/predicted ratio without forced division |
| Missing historical prerequisite | Unknown information; no fabricated validation |
| Source or input changed after publication | Invalidated output; retain incident evidence |

The ledger keeps fifty pairs and one hundred original states without favourable ranking or new selection.
Bounds, diagnostics and prerequisites are described without computing a new gradient or fit.
Widths remain specific to each reference; grouping by native distance does not make them identical.
Here locality means examining a neighbourhood of the centre without setting a new acceptance boundary.
A descriptive pattern demonstrates neither a refusal cause nor general performance.
No covariance, probability, exact position, identification or readmission is adopted.

The driver uses only JSON metadata and standard libraries.
It loads no historical engine or driver, reads no FITS and produces no new light-model evaluation.
Real results stay private; only general status and limits may be published.
This preparation authorizes neither a new image analysis nor the general search.
The experimental command stays separate from `gar`; the DITA manual retains its scope.

**Short check.** Three descriptions of the same step are not three new observations.
Formal distance is not validated instrumental uncertainty; an absence does not become zero.

### 5. Outcome on 23 December 2026

**Tests and fictional analysis.** All `43` clean-copy tests pass on their first run.
Plan and source are published before selected analyses.
The source/test freeze is `d4e573d8586342f9793a7ef5b9bdf6624dfffbc4`.
Fictional analysis finishes with code `0`, without a guard incident.
It retains `analysis.json`, bilingual `report.md` and described figure `scales.svg`.

| Item retained in fictional analysis | Count |
|---|---:|
| Original states | `100` |
| Pairs | `50` |
| Classes by role, group and squared radius | `24` |
| Available noncentral observed/predicted ratios | `96` |
| Unknown central observed/predicted ratios | `4` |
| New fits / image reads | `0 / 0` |

The four central ratios stay unknown with their reasons; they do not become zeros.
Comparison retains the same states, bounds, diagnostics and references without new selection.
Analysis executes no historical version gate and imports no external numerical library.
No gradient, light model or new covariance is computed; no covariance matrix is inverted.
The described arithmetic operations come solely from already retained JSON values.

**Private real-analysis status: complete.** Internal JSON reviews report no blocker within this scope.
Real values and reports stay private; no new real numerical value, path, timestamp, coordinate or medium is published here.
The coordinator supplies this status without real products being read by the documentation agent.

**Scope.** The ledger describes scales; it establishes no new locality or acceptance threshold.
Formal distance is not validated instrumental uncertainty, and a descriptive pattern explains no single cause.
Historical engines, settings, refusals, measurements and covariance remain preserved.
No position, identity, precision, readmission or general performance is certified.
This report analysis authorizes neither a new image analysis nor the general search.

## 93. Prepare smaller displacements without executing the trial

**Purpose.** Prepare records for a future trial from retained reports without opening an image or computing new fits.
This guide accompanies `0.17.0-alpha.28`, package equivalent `0.17.0a28`.
The [S24 plan](../../ROADMAP.en.md#t1-s2d-24--prepare-a-smaller-displacement-trial) fixes grids and limits before new costs.
**Status: fictional and private protocols complete, without an image trial executed in this stage.** Future execution remains unauthorized.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Preparation is not measurement

An offset indicates how far an imposed centre moves from its initial reference.
`dx` is horizontal offset; `dy`, vertical offset.
A pixel is an image cell; no image is opened during this preparation.
[S23](DECRIRE-ECHELLES-T1.md) already describes these offsets from reports.
Here the same four problems keep references, groups and centres; only proposed offsets shrink.

The protocol is a set of records describing what might be tried later.
It does not authorize running those calculations: `execution_authorized` remains false.
New observations and observed/predicted ratios stay unknown, with reason `not_executed`, meaning not run.
Even a proposed zero does not become a new centre measurement.

![Conceptual diagram: four proposed grids shrink without authorizing any image computation](../images/petits-deplacements-t1.svg)

**Read without the image.** Four grids retain five axis positions, with factors fixed before new costs.
Their steps shrink; every level preserves offset signs and zeros.
The same offset coordinates can recur between levels; repetitions remain identified.
The diagram represents proposals for one problem, not sky positions or observed images.

### 2. Read factors and repetitions

A factor multiplies a retained offset to obtain a proposed offset.
`alpha` names this factor in the formulas below.
Multiplying by one half divides the offset by two without searching for a better direction.

| Level | Factor `alpha` | Proposed step, in pixels |
|---|---|---:|
| First | `1/2` | `0.125` |
| Second | `1/4` | `0.0625` |
| Third | `1/8` | `0.03125` |
| Fourth | `1/16` | `0.015625` |

Every level keeps five axis positions, therefore twenty-five cells per problem.
Two roles and two groups form four problems; their references are not mixed.
Every level has one hundred proposals; four levels total four hundred future proposals.
Sixteen zeros are included in this total; the other three hundred eighty-four proposals are nonzero.
None of these fits is executed now.

A key is the full label `(role,group,dx,dy)` identifying a proposal within a specific problem.
Levels produce `73` distinct offset pairs per problem, therefore `292` distinct keys across four problems.
The other `108` occurrences are explicitly retained repetitions.
Each repetition points to the first proposal through `first_proposal_id`.
These are not `292` sky positions or independent observations.
Keeping repetitions helps check a future process; it creates no new measured information.

### 3. Separate forecast and observation

Distances and inherited axis offsets are multiplied by `alpha`, preserving unknowns and reasons.
Squared distances follow the square of this factor.
The local Gauss–Newton prediction is an approximation of cost change already recorded in S23.
Its forecast for a smaller offset uses `prediction_GN × alpha²`.
The square `alpha²` means multiplying the factor by itself.
This forecast is algebraic: it comes from a formula, not a new model calculation or image.

An initial reference is the result retained before grid offsets.
Cost describes weighted model/data differences; weighting means retaining a weight for each difference.
Block `inherited_state` keeps the historical state, which may contain its already computed costs.
Those historical values are not new observations.
Block `preview` describes forecasts without producing future observations.
Preparation measures no new observed cost, even when a forecast is available.
A ratio compares observed change with prediction; without a new observation, that ratio stays unknown.
A missing historical prerequisite retains its unknown reason, without zero substitution.

Forecasts do not prove that a future profile will follow the local curve.
They establish neither correct covariance, pixel precision nor a refusal cause.
Covariance is a table describing linked parameter variations; no new covariance is calculated or inverted here.
No new locality or admission threshold is set.

### 4. Prepare the fictional protocol from S23

The [installation guide](../../INSTALL.en.md) describes the project environment.
The observed recipe uses Python `3.13.6` and its standard library, the tools supplied with Python.
The declared project minimum, `3.12`, does not replace this recipe; no other version is certified.
The `.venv` interpreter executes the current driver; it loads no historical engine or image reader.

The [fictional S23 path](DECRIRE-ECHELLES-T1.md) must already have retained `analysis.json` and all cited JSON.
These artifacts come from version `0.17.0-alpha.27`; metadata is read without loading an old driver or executing an old gate.
If the workshop is missing, produce it in a separate source copy of version `0.17.0-alpha.27`, following its guide.
Do not rerun an old fixed-version driver under the current version.
Retain all lineage relative paths and hashes; moving the analysis alone is insufficient.

The base is the folder containing the retained workshop; the default is the current repository root.
`GAR_BENCHMARK_BASE` identifies this local-data base without selecting an old engine.
For another retained copy on C:, replace the first line of step 1 with its absolute path.
Inputs, references and outputs remain under that base's `local/`; new-driver source stays at the current version.
The following commands concern only the fictional workshop.

Choose a fresh folder without symbolic links or reparse points, then prepare its parent before the monitored process.
Keep the base on C:, without USB, D:, catalogue or analysis network access.
Monitor the actual process: `600` seconds, peak below `4` GiB and free RAM above `1` GiB.
Keep more than `3` GiB free on C:.
GiB is a size unit for memory or files.
Collect each completion before using output; commands do not replace this monitoring.

1. Set the fictional base, input and hash.

```powershell
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$analyseS23 = Join-Path $baseAtelier 'local/echelles-t1/analysis.json'
$sortie = Join-Path $baseAtelier 'local/petits-deplacements-t1'
$empreinteAnalyse = (Get-FileHash $analyseS23 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** Analysis and all cited JSON must remain accessible in the retained base.
A SHA-256 hash is an identifier computed from file bytes.

2. Prepare the protocol from verified JSON.

```powershell
.\.venv\Scripts\python.exe examples/prepare_small_displacement_trial.py prepare $analyseS23 --expected-analysis-sha $empreinteAnalyse --output $sortie
$LASTEXITCODE
```

**Check.** The command retains `protocol.json`, bilingual `report.md` and `grids.svg` in the fresh folder.
Code `0` means a complete verified protocol without authorization to run the future trial.
Code `2` signals error or incomplete output; retain the message, even before folder creation.

3. Read protocol status.

```powershell
Get-Content (Join-Path $sortie 'protocol.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, execution_authorized | ConvertTo-Json
```

**Check.** `execution_authorized` must remain false; all new fits, decodes, PRF evaluations and gradients stay at zero.
A PRF describes the light model; no new evaluation of that model occurs here.

4. Read the bilingual report.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** New observations and observed/predicted ratios stay unknown with reason `not_executed`.
Forecasts and repetitions are described separately; no new cost is announced.

5. Open the proposed grids in a local viewer.

```powershell
Invoke-Item (Join-Path $sortie 'grids.svg')
```

**Check.** The figure describes planned offsets; it shows neither observed images, measured results nor a validated quadratic domain.

### 5. What a future trial would still require

Four references remain historical, with unchanged centres, backgrounds, weights, masks, bounds and decisions.
Each future cell would start from its original nuisance parameters, shape/background parameters fitted at an imposed centre.
No neighbour start, reoptimized zero or best cell would be selected.
Zero gates would remain bilateral at historical marker `1e-6`, equality included; a decrease beyond it would also block further work.

The contract plans at most `400` new fits and `16` native decodes for a separate future trial.
Decoding reads image-file values; no decoding occurs in this preparation.
This budget retains repetitions; it does not describe four hundred independent positions.
Another mandate and an executor plan published before code remain required before any image trial.
S24 provides no command authorizing those future calculations and changes no historical-driver restriction.

| Situation | Action and result to check |
|---|---|
| A cited report is missing or its hash differs | Retain refusal and reason without substituting another report |
| A historical descriptor is unknown | Retain the unknown and prerequisite without fabricating zero |
| The same key recurs | Retain its repetition; do not call it a new independent observation |
| A future observation is `null` | Read reason `not_executed`, not a measured zero value |
| An input changes after publication | Invalidate output and retain incident evidence |
| A forecast looks favourable | Retain all planned levels without selecting by agreement |

`null` is JSON notation for an absent value.
Real results and protocols stay private; only general status and limits may be published.
No instrumental precision, position, identity, readmission or general performance is certified.
Preparation starts neither a new image analysis nor the general search.
The command remains experimental and separate from `gar`; the DITA manual retains its scope.

**Short check.** A complete protocol is not an executed trial.
A repeated key is not an independent observation; a forecast is not a new measured cost.

### 6. Outcome on 23 December 2026

**Tests and fictional preparation.** The clean copy passes `36` tests.
Coverage was expanded before publication from `33`, then `34`, to these `36` cases.
Path and memory checks, together with labels, were strengthened before selected preparations.
Historical engines and measurements stay unchanged; results are not tuned after preparation.
Source `bf079a784fea597ee2d338619297fc2aa3baa771` is published and verified before these operations.
Fictional preparation finishes with code `0` and retains `protocol.json`, `report.md` and `grids.svg`.

| Item retained in the fictional protocol | Count |
|---|---:|
| Future proposals | `400` |
| Included future zeros / other proposals | `16 / 384` |
| Distinct `(role,group,dx,dy)` keys across four problems | `292` |
| Distinct offset pairs per problem | `73` |
| Identified repeated occurrences | `108` |
| Proposals executed in this stage | `0` |
| New fits / decodes / PRF evaluations / gradients | `0 / 0 / 0 / 0` |

For the `400` proposals, new observed costs, differences, relative costs and ratios stay unknown with `not_executed`.
Field `execution_authorized` remains false; no new covariance is computed or inverted.
Historical states in `inherited_state` remain retained; their values do not become new measurements.
Forecasts in `preview` remain algebraic without a newly fitted model, locality threshold or announced future success.
Repetitions remain identified; keys are not sky positions or independent observations.

**Private real-preparation status: complete.** Protocols and all new real descriptors stay private.
No new real numerical value, path, timestamp, coordinate or medium is published here.
The coordinator supplies this status without real products being read by the documentation agent.
Reviews are internal; no external scientific validation is claimed.

**Scope.** Complete preparations are not executed image trials.
The future budget of `400` fits and `16` decodes is unused in this stage.
Another mandate and an executor plan published before code remain required to run this separate trial.
Hypotheses concerning precision, covariance, locality, refusal cause and future success still need checking.
No historical measurement is readmitted and no new instrumental qualification or general-search authorization is given.

## 94. Verify the executor on a retained fictional image

**Purpose.** Verify the calculation path on the retained fictional image without using private photos.
This guide accompanies `0.17.0-alpha.29`, package equivalent `0.17.0a29`.
The [S25 plan](../../ROADMAP.en.md#t1-s2d-25--prepare-the-executor-using-a-fictional-image) fixes scope before code and selected trials.
**Status: executor blocked on the fictional image, not ready for photos.** The four-hundred-fit path is not validated.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no beginner trial or school level has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Understand what will be checked

An executor is the program that applies a protocol’s records.
The [S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) describes proposed offsets without executing them.
An offset moves the fixed center of a model, a calculated representation of light.
A fit seeks the other model parameters with this fixed center.
A pixel is an image cell; a decode reads values retained in an image file.

The protocol keeps `execution_authorized=false`, which means execution is unauthorized under its preparation scope.
S25 adds a separate receipt: `fictional_execution_authorized=true` and `real_execution_authorized=false`.
This receipt describes authorization for the fictional path only; it does not transform the S24 protocol.
Every real protocol is refused before image hashing, headers, pixel reads or numerical imports.
A header is the part of a file that describes its image.
A numerical import loads a calculation tool; this barrier precedes even that loading.

![Conceptual diagram: retained protocol, separate fictional authorization, two zero gates before each profile, stop at the first failure](../images/executeur-petits-pas-t1.svg)

**Read without the image.** The retained fictional image and unchanged protocol first pass provenance checks.
A separate receipt limits authorization to fictional data.
For each level and role, two zero checks must pass before the other forty-eight fits.
The order stays fixed; the first failure stops the path and retains unknowns.
The drawing describes a path and its budgets, not an application screenshot or measured results.

### 2. Keep the same problems and rules

A role distinguishes `reference` from `witness`, the control already accepted in the previous study.
A group distinguishes references `00` and `01` within each role.
A zero gate checks a calculation without displacement against its historical reference.
Checks stay bilateral: an excessive cost increase or decrease blocks the path.
Cost summarizes weighted differences between data and model; retained weights give those differences their importance.
The comparison keeps the historical `1e-6` reference, including equality.

Each cell starts from its reference’s original parameters, never from a neighboring cell or reoptimized zero.
Parameters fitted with a fixed center are called nuisance parameters; they describe the shape and background, among other properties.
Backgrounds, weights, masks, centers, bounds, tolerances and historical decisions stay unchanged.
A covariance describes linked parameter variations; no new covariance is calculated or inverted.

| Item fixed before new costs | Fictional contract |
|---|---|
| Levels, in this order | `1 / 2 / 3 / 4` |
| Roles within each level | `reference`, then `witness` |
| Groups within each role | `00`, then `01` |
| Step within each level, in pixels | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Each level and role | `2` zeros, then `48` cells if gates pass |
| Maximum fits | `400`, including `16` zeros and `384` other cells |
| Maximum native decodes | `16`, one per phase |
| Retained distinct keys and repetitions | `292 / 108` |

A key is the label `(role,group,dx,dy)`; `dx` and `dy` give horizontal and vertical offsets.
Repeated keys stay repetitions; they do not become independent observations.
The order uses outer `dx` and inner `dy`, both increasing.
The native reader preserves pixels without interpolation, demosaicing or flipping.
Interpolation calculates values between cells; demosaicing reconstructs colors from the sensor pattern.
No best cell or new admission limit is selected after the results.

### 3. Find the fictional inputs and environment

The [installation guide](../../INSTALL.en.md) describes the project environment.
The observed recipe uses the versions below; minimum Python `3.12` does not replace this precise recipe.

| Tool | Observed version |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, for tests | `7.4.4` |

These tools read images, calculate models or check the program.
Another version is not assumed compatible; retain a refusal of different provenance.
Provenance links a file to its verified sources, versions and hashes.

The [fictional S22 workshop](COMPARER-TEMOIN-ACCEPTE-T1.md) and S24 protocol must already exist with their complete lineage.
Lineage is the chain of cited reports, with their relative paths and hashes.
Do not recreate the image, move only the protocol or rerun an old command with a fixed version.
Old metadata are read again; old application version gates are not run or bypassed.
The check explains a version literal `26 → 29` only in memory to verify the functional source.
Compared bytes are neither written nor executed; paths of the modules actually loaded are checked.
Normalization in memory is a temporary comparison, not authorization to modify an old driver.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base, with inputs, references and outputs under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new driver and its environment stay those of the current version.
Do not use USB, D:, a catalog or an analysis network.

The following commands wait for each process and stop the loop at the first failure code.
With this version, they reproduce a blocked diagnosis at the first profile, not a successful complete path.
They do not alone measure memory, disk space or elapsed time.
Arrange monitoring of each actual process before starting this path with a helper.
Each phase keeps a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:.
GiB is a unit for file sizes or memory.
At the first incident, retain outputs and do not launch another phase.

### 4. Run the phases in their fixed order

If an output already exists, choose another fresh directory; do not overwrite or delete the earlier trial.
Directories stay free of symbolic links or reparse points, which redirect to other locations.

1. Set fictional paths and the retained protocol hash.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol, cited reports and single fictional image stay accessible under the retained base.
A SHA-256 hash is an identifier calculated from a file’s bytes.

2. Read the historical authorization without changing the protocol.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**Check.** `execution_authorized` stays false; fictional S25 authorization will be described in new receipts.
Reading a complete protocol does not prove that its proposals were calculated.

3. Run zeros then profiles under resource monitoring.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**Check.** Each `zero` command finishes before its `profile` command; both gates must pass.
Both roles finish before the next level; no additional initial reference fit is requested.
Each `zero` directory retains `zero.json`, `zero-seal.json` and `progress.jsonl`.
Each `profile` directory retains `profile.json`, `profile-seal.json` and `progress.jsonl`.
A seal links a product’s bytes to its inputs; `progress.jsonl` retains events line by line.
If a phase fails, retain `failure.json` and partial counters; no valid seal replaces that incident.
Do not repeat a fit to obtain success or change sources after the selected path starts.

4. Summarize retained states, including after a stop.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**Check.** `summary.json` and `report.md` describe available states without an image, new model or numerical package.
Code `0` indicates a complete, verified output; code `2` indicates a boundary or incomplete output.
This code does not qualify scientific precision.
The summary retains all four hundred planned states, even if the path stops.
After a failure, run only this documentary summary without continuing calculations.

5. Read the bilingual report.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**Check.** States `computed`, `blocked`, `interrupted` and `unprocessed` distinguish calculation, blocking, interruption and absence of processing.
Each uncomputed state retains its reason; an unknown value is never replaced with zero.
An output becomes invalid if an input or source changes after the path.

### 5. Solve a problem without changing the experiment

| Symptom | Action and result to check |
|---|---|
| The protocol describes real data | Retain the refusal; do not read any real image |
| A report is missing or its hash differs | Retain the provenance refusal without substituting another report |
| A zero gate fails | Stop; following cells stay blocked with their reason |
| A resource limit is crossed | Stop; retain events, counters and partial output |
| A value is unknown | Read its reason; do not turn it into a zero result |
| The result seems promising | Keep all cells; do not choose a better reference |
| A library differs | Retain the provenance refusal; do not remove the check |
| The historical grid refuses a small step | Retain the stop; do not change the grid or rerun the profile |

**Small check.** The protocol stays non-authorizing; the S25 receipt authorizes only the retained fictional image.
A passed gate checks a local prerequisite; it proves neither a global minimum, correct covariance nor instrumental precision.

### 6. Place this work within the moving-object search

S21 and S22 already used local copies of real photos; their new details stay private.
S23 and S24 described reports and prepared a protocol without producing new candidates.
S25 checks a fictional executor; this stage does not start an archive search.
The [public journal](../../JOURNAL-CANDIDATS.en.md) retains three plausible associations with known satellites without a confirmed identity or new discovery.
The [README](../../README.en.md) presents paths already available and their limits.
Finding a new asteroid, comet or satellite is not guaranteed.
A private-photo trial will still need its own authorization, contract and separate checks.
The command stays experimental outside `gar`; this path does not change its DITA manual.

### 7. Verified negative outcome of 23 December 2026

**Executor blocked.** The first fictional profile encounters an integration limit; this executor is not ready for photos.
The selected path stays stopped; no following level or role is launched.
No fit is repeated.
This software blockage does not demonstrate a physical failure of the Seestar S50.

**Test scope.** The suite of `44` tests passes; the clean copy passes the same `44` tests.
These tests use input-output doubles without native fitting of the selected image.
A double replaces a real function with controlled behavior to check part of a program.
These doubles did not reproduce the historical grid guard; their success therefore does not validate this native integration.

**Observed cause.** Both zero gates at the first level, role `reference`, pass with code `0`.
The corresponding profile stops with code `2`: `Cellule non prévue. / Unregistered profile cell.`
The retained S16 function accepts only grid `[-0.5,-0.25,0,0.25,0.5]`.
It refuses offset `[-0.25,-0.125]` before the optimizer, the calculation that seeks model parameters.
The prepared small displacements therefore do not meet that old function’s contract.
No guard is bypassed and no source is changed after this finding.

Sources `b0a404fba7d63e1f233f1715d09f526889e27b87` were published before selection and remain frozen throughout it.
The S24 protocol keeps `execution_authorized=false`; the S25 receipt keeps `real_execution_authorized=false`.
The summary finishes with code `2`, retaining a valid ledger of all planned states.
`complete=true` describes this ledger; `execution_complete=false` indicates that planned calculations are unfinished.

| Observed fictional ledger | Count or state |
|---|---:|
| Planned and recorded states | `400` |
| Calculated: `computed` | `3` |
| Interrupted: `interrupted` | `1` |
| Unprocessed: `unprocessed` | `46` |
| Blocked: `blocked` | `350` |
| Recorded attempts, including one refused before the optimizer | `4` |
| Fits returned with a calculated result | `3` |
| Native decodes | `2` |
| Known residual calls / total | `62 / unknown` |
| New candidates | `0` |

A residual is a difference between data and model; the call total stays unknown for the interrupted attempt.
Not all recorded attempts are executed optimizations.
Unknowns are not zero costs; budgets are not completed calculations.
The outcome preserves historical thresholds, engines, references and refusals without new admission or precision qualification.
The journal’s three plausible associations stay unchanged, with known satellites and no confirmed identity.
No real photo is read; no additional detection or archive search is performed.

**Next work to plan.** A new function contract must accept the prepared displacements without changing the historical grid.
This work will need a plan published before code, then tests that actually exercise the encountered guard.
Neither that new function nor a private-photo trial is implemented or authorized by this outcome.

## 95. Try a distinct function for smaller displacements

**Purpose.** Check a new offset contract on the retained fictional image without modifying historical functions.
This guide accompanies `0.17.0-alpha.30`, package equivalent `0.17.0a30`.
The [S26 plan](../../ROADMAP.en.md#t1-s2d-26--add-a-distinct-function-for-smaller-displacements) fixes the domain and limits before code.
**Status: fictional path complete and reviewed; private-photo trials unauthorized.** No instrumental qualification is inferred.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Understand the blockage and new contract

An offset gives a displacement of the fixed center of a model, a calculated representation of light.
`dx` gives the horizontal offset; `dy` gives the vertical offset.
A pixel is an image cell; a fit seeks the other model parameters with this fixed center.
A function’s domain is the set of values it accepts.

The [S25 outcome](VERIFIER-EXECUTEUR-PETITS-PAS-T1.md) stays blocked and retained, with its sources, errors and results.
Its historical function refuses small offsets outside its old grid before seeking parameters.
S26 creates a separate function: `small_displacement_profile.fit_profile_cell`.
Its domain accepts exactly the twenty-five pairs at each S24 level, without arbitrary values.
The new executor `run_small_displacement_trial_v2.py` calls this function; it does not rerun the blocked S25 path.
S16 grid `GRID`, guard and results stay unchanged.
A guard is a check that refuses an input outside its intended contract.

![Conceptual diagram: retained old blockage, exact new domain, separately checked numerical operations, gates before fictional profiles](../images/fonction-petits-pas-t1.svg)

**Read without the image.** The old blocked path stays historical and unchanged.
A new function receives only the offset pairs planned for each level.
Its numerical body is compared separately with the historical body after domain validation.
Zero gates precede profiles; the first incident stops the path.
The diagram describes the contract and budgets, not an application screenshot or measured results.

### 2. Distinguish the new domain from retained calculations

The contract retains historical numerical operations after domain validation.
The check compares their AST, a structure that represents program instructions.
Body AST identity does not check the domain; the old and new guards must also be tested directly.
This check proves neither instrumental precision, a global minimum nor correct covariance.
A covariance describes linked parameter variations; no new covariance is calculated or inverted.

Historical function names are reused locally in the new module without replacing their global variables.
The residual, rho adapter, TRF/BVLS methods, tolerances, bounds and starts stay those of the retained contract.
A residual is a difference between data and model.
The adapter sets the numerical step of parameter rho, which describes part of the profile’s shape.
This absolute step is `0.0001` to calculate a derivative, the local change of a function.
This calculation is not a new center measurement.
TRF and BVLS are the retained methods for seeking bounded parameters.
Each cell starts from original parameters, never from a neighbor or reoptimized zero.
Backgrounds, weights, masks, centers, guides and historical decisions stay unchanged.

| Item fixed before costs | Fictional contract |
|---|---|
| Levels, in this order | `1 / 2 / 3 / 4` |
| Corresponding factors | `1/2 / 1/4 / 1/8 / 1/16` |
| Corresponding steps, in pixels | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Accepted pairs per level | `25` |
| Roles within each level | `reference`, then `witness` |
| Groups within each role | `00`, then `01` |
| Each level and role | `2` zeros, then `48` cells if gates pass |
| Maximum fits | `400`, including `16` zeros and `384` other cells |
| Maximum native decodes | `16`, one per phase |
| Distinct keys and repeated occurrences | `292 / 108` |

A role distinguishes the reference from its witness; groups distinguish the two references within each role.
A key identifies `(role,group,dx,dy)`; a repetition is not an independent observation.
Offsets use outer `dx` and inner `dy`, both increasing.
A zero gate compares a calculation without displacement against its historical cost, which summarizes weighted differences.
Retained weights give those differences their importance.
The gate stays bilateral at the `1e-6` reference, including equality; an excessive decrease also blocks profiles.
No best cell, new admission or locality limit is selected after results.

### 3. Find the fictional workshop without repeating old paths

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses the versions below; their provenance must be checked for this new path.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.

| Tool | Recorded version |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, for tests | `7.4.4` |

Provenance links files to their verified sources, versions and hashes.
The [fictional S22 workshop](COMPARER-TEMOIN-ACCEPTE-T1.md) and [S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) must already exist.
Retain their complete lineage: cited reports, relative paths and hashes.
Do not create a new image, new initial references or artificial historical success.
Moving only the protocol does not retain its lineage.
Old metadata are read without running an old fixed-version command or bypassing its gate.
Only version `26 → 30` can be explained in memory to compare the functional source.
No normalized byte is written or executed; loaded module paths are checked.

The S24 protocol keeps `execution_authorized=false`; new receipts authorize fictional data only.
They keep `real_execution_authorized=false` and do not transform the old protocol.
Every real protocol is refused before FITS hashing or headers, pixel reads or numerical imports.
A header describes the image; a numerical import loads a calculation tool.
No real photo, candidate search or catalog query belongs to this scope.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base, with inputs, references and outputs under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new executor sources and environment stay those of the current version.
Keep outputs fresh, without USB, D:, symbolic links or reparse points.
A symbolic link or reparse point redirects to another location.

### 4. Run the new path in fresh directories

Commands wait for each completion and stop the loop at the first failure code.
They do not alone measure resources; arrange monitoring of actual processes before starting with a helper.
Each phase keeps a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
Choose an output separate from S25 without overwriting its errors or results.

1. Set fictional paths and the retained protocol hash.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The single fictional image and all cited JSON files stay accessible under the retained base.
A SHA-256 hash is an identifier calculated from file bytes.

2. Read the historical authorization without changing the protocol.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**Check.** `execution_authorized` stays false; fictional authorization for the new scope is separate.
A complete protocol does not prove that its calculations are executed.

3. Run zeros then profiles under the new contract.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**Check.** Each `zero` finishes before `profile`; its two gates must pass before the other cells.
Each role finishes before the next; each level finishes before the next.
Directories retain `zero.json`, `zero-seal.json`, then `profile.json` and `profile-seal.json`.
A seal links product bytes to exact sources, inputs and predecessors.
At the first incident, retain partial counters and outputs; do not repeat or modify the recipe.

4. Summarize retained states, including after a stop.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**Check.** `summary.json` and `report.md` describe all four hundred states without an additional image, model or numerical import.
Schemas `gar-small-displacement-v2-*` distinguish these products from old receipts.
Code `0` describes a complete verified output; code `2` indicates an incomplete path or incident.
No code qualifies a discovery or instrumental precision.
After a failure, only this documentary summary can follow; no additional calculation is launched.

5. Read the bilingual report.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**Check.** Each computed, interrupted, unprocessed or blocked state keeps its status and reason.
An unknown is never replaced with zero; partial counters stay distinct from known totals.
A late input or source change invalidates the output.

### 5. Troubleshoot without changing the rules

| Symptom | Action and result to check |
|---|---|
| An offset is outside its level’s exact domain | Retain the refusal; do not expand the grids |
| A zero gate fails | Stop; do not launch any following profile |
| A real protocol is proposed | Retain the refusal before any image read |
| A hash or library differs | Retain the provenance refusal; do not remove its check |
| A resource is insufficient | Stop; retain events and partial counters |
| A cell stays unknown | Retain its reason without inventing a zero cost |
| A result seems favorable | Retain all cells and limits without choosing a new reference |

**Small check.** Changing a contract in a separate function does not change the historical function’s domain.
The domain and numerical body need separate checks; neither replaces a complete native trial.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This stage adds no candidate and does not yet authorize a private-photo trial or an archive search.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

### 6. Fictional path outcome of 29 December 2026

**Path complete.** The sixteen fictional phases and their summary finish with code `0`.
The ledger retains `complete=true` and `execution_complete=true`, with all planned cells computed.
Internal receipt reviews by two agents are complete without a reported blocker.
They are not external scientific validation.

**Tests and contract.** The clean copy passes `65` tests.
Coverage first included `64` cases; a wiring test brought the total to `65` before freezing.
Wiring is the link between the executor and the function actually called.
The check confirms AST identity of the S16 numerical body after domain validation.
The old and new function domains are tested separately; body identity does not replace this check.
Historical grid `GRID`, its guards, S25 sources and its stop stay retained.
Success of this new function does not retroactively correct the S25 outcome.

Sources `2d44b1ef4d5f8dc124b2480b9b8e9deadeadb772` are published before the selected path.
They stay frozen during calculations without edits or retries to obtain success.
New receipts distinguish the S26 function from the old blocked executor.

| Fictional path result | Count |
|---|---:|
| Phases completed with code zero | `16` |
| Planned and calculated cells: `computed` | `400` |
| Passed zero gates | `16` |
| Other calculated cells | `384` |
| Native decodes of the fictional image | `16` |
| Blocked / interrupted / unprocessed states | `0 / 0 / 0` |
| New candidates | `0` |

These numbers describe this fictional image and fixed contract without claiming general performance.
The four fictional initial references were already accepted, including those with role `reference`.
This dataset does not reproduce refused real references.
Repetitions stay identified; they do not become independent observations.
The `384` nonzero cost changes are positive; no bound is active in this fictional case.
A positive change indicates a cost above its own reference without proving a global minimum.

**Observed local agreement.** A ratio compares the observed cost change with its local Gauss–Newton prediction.
This prediction is a mathematical approximation, not a new independent measurement.
A ratio near `1` indicates agreement between those two values here.

| Fictional level | Smallest / largest nonzero ratio |
|---|---|
| `1` | `0.95368049 / 1.01569080` |
| `2` | `0.98294930 / 1.01131369` |
| `3` | `0.99253207 / 1.00641030` |
| `4` | `0.99637515 / 1.00336245` |

On these four fictional references, intervals narrow toward `1` as steps decrease.
This finding stays descriptive; no threshold, locality limit or physical precision is inferred.
Optimality values stay above criterion `gtol=1e-8`.
Optimality describes the local cost slope here; a numerical stop does not prove a zero slope.
Code zero checks the path and its products without proving instrumental precision or a global minimum.
No new covariance, best cell, admission or locality limit is selected.
Historical references, thresholds, methods and refusals stay unchanged.

**Scope.** No real FITS, USB device or catalog is used by this trial.
The S24 protocol keeps `execution_authorized=false`; S26 receipts keep `real_execution_authorized=false`.
The three plausible known-satellite associations stay unconfirmed without a new candidate or discovery.
A private-photo trial still needs its own authorization, contract and separate checks.
This fictional path does not start an archive search or guarantee finding new objects.

## 96. Prepare a bounded trial on a retained Seestar copy

**Purpose.** Explain an authorized trial on one local copy, with an entirely fictional public reproduction.
This guide accompanies `0.17.0-alpha.31`, package equivalent `0.17.0a31`.
The [S27 plan](../../ROADMAP.en.md#t1-s2d-27--bounded-trial-on-one-seestar-copy) fixes scope before code and selected trials.
**Status: fictional control and bounded real trial complete.** New real details stay private.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Understand what the new scope authorizes

A protocol describes planned calculations; a receipt describes authorization and the exact files concerned.
The S24 protocol keeps `execution_authorized=false`, even when the new receipt authorizes a separate path.
S25 and S26 real-data refusals stay unchanged; no old gate is bypassed.
The new executor is `run_real_small_displacement_trial.py`.
It reuses the [S26 function](ESSAYER-FONCTION-PETITS-PAS-T1.md) without changing its domain or numerical body.
A domain is the set of inputs a function accepts.

The real scope concerns only the retained local Seestar copy, its S24 protocol and four retained references.
It creates no new image, initial reference, injection, covariance or association.
A reference is a result retained before offsets; a covariance describes linked parameter variations.
Before real data, the control uses the single retained fictional image with its own receipt and budgets.
The fictional control must finish before the bounded real trial.

![Conceptual diagram: unchanged protocol, separate file-bound receipt, prior fictional control, gates before profiles and private real results](../images/essai-seestar-petits-pas-t1.svg)

**Read without the image.** The historical protocol keeps false authorization.
A separate receipt binds its hash, the exact copy path and that copy’s hash.
The fictional control precedes the bounded real trial; each keeps its separate budget.
Zero gates precede profiles and the first incident stops following phases.
New real reports and media stay private; the drawing represents no real result or screen.

### 2. Keep the same calculations and limits

A pixel is an image cell; an offset moves the fixed center of the light model.
A fit seeks other model parameters with this fixed center.
A decode reads values from an image file; pixels are neither interpolated nor flipped.
Each cell starts from original parameters, never from a neighbor or reoptimized zero.
Centers, backgrounds, weights, masks, guides, tolerances and methods stay retained.

| Fixed item | Contract of each path |
|---|---|
| Levels | `1 / 2 / 3 / 4` |
| Corresponding steps, in pixels | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Roles within each level | `reference`, then `witness` |
| Groups within each role | `00`, then `01` |
| Each level and role | `2` zeros, then `48` cells if gates pass |
| Maximum fits | `400`, including `16` zeros and `384` other cells |
| Maximum native decodes | `16` |
| Historical bilateral reference | `1e-6`, including equality and decrease |

A zero gate checks a calculation without displacement against its own historical reference.
Cost summarizes weighted differences between data and model; retained weights give those differences their importance.
An excessive cost increase or decrease blocks the path; no threshold is changed after results.
Roles distinguish reference and witness; groups distinguish their two references.
Offsets use outer `dx` and inner `dy`, both increasing.
`dx` is horizontal; `dy` is vertical.
Repetitions stay identified; they do not become independent observations.
No best cell, new admission or instrumental precision is inferred from an exit code.

### 3. Find the fictional workshop and prepare its receipt

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` and Pillow `13.0.0`.
Tests use pytest `7.4.4`; check provenance of these tools for this path.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
Provenance links files to their verified sources, versions and hashes.

The [fictional S22 workshop](COMPARER-TEMOIN-ACCEPTE-T1.md) and [S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) must already exist.
Retain their complete lineage: cited reports, relative paths and hashes.
Moving only the protocol does not retain this evidence chain.
Do not rerun old fixed-version commands or create a new image to obtain success.
Receipt, source and JSON checks precede FITS hashing, its header and pixels.
A header is the part of a file that describes its image.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new executor and environment stay those of the current version.
Public commands below concern fictional data only; they select no private photo.

1. Set fictional paths and the protocol hash.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$atelierS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1'
$autorisation = Join-Path $atelierS27 'authorization.json'
$runs = Join-Path $atelierS27 'runs'
$synthese = Join-Path $atelierS27 'summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol and all its reports stay accessible; the output directory must be fresh.
A SHA-256 hash is an identifier calculated from file bytes.

2. Write the fictional receipt from retained metadata.

```powershell
$metadata = Get-Content $protocoleS24 -Raw | ConvertFrom-Json
if ($metadata.input_kind -ne 'synthetic') { throw 'Fictional protocol required' }
if ($metadata.execution_authorized -ne $false) { throw 'S24 authorization must stay false' }
New-Item -ItemType Directory -Path $atelierS27 -ErrorAction Stop | Out-Null
$recu = [ordered]@{
    schema = 'gar-real-small-displacement-authorization-1'
    input_kind = 'synthetic'
    protocol_sha256 = $empreinteProtocole
    frame = [ordered]@{
        local_copy = $metadata.source_manifest.frame.local_copy
        sha256 = $metadata.source_manifest.frame.sha256
    }
    scope = 'S27_fixed_400_cell_trial'
    execution_authorized = $true
    maximum_new_fits = 400
    maximum_native_decodes = 16
    protocol_execution_authorized = $false
}
[IO.File]::WriteAllText($autorisation, ($recu | ConvertTo-Json -Depth 5) + "`n", [Text.UTF8Encoding]::new($false))
$empreinteAutorisation = (Get-FileHash $autorisation -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The receipt contains only contract keys; `frame` repeats the exact retained relative path and hash.
The code only reads JSON and writes a new receipt; it does not calculate a FITS hash.
`input_kind=synthetic` describes fictional data; the separate real type stays reserved for the exact local scope.
A receipt grants no general authorization over archives or other images.
The S24 protocol stays unchanged with false authorization.

### 4. Run the fictional control under monitoring

Commands wait for each completion and stop the loop at the first failure code.
They do not alone measure resources; arrange monitoring of actual processes before starting with a helper.
Each phase keeps a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
Use fresh outputs without USB, D:, symbolic links or reparse points.
These links redirect to other locations; no additional copy or astronomical query is needed.

3. Run authorized zeros then profiles of the fictional control.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**Check.** Both gates of each `zero` must pass before `profile`.
Each role finishes before the next; each level finishes before the next.
Directories retain `zero.json`, `zero-seal.json`, then `profile.json` and `profile-seal.json`.
A seal links product bytes to exact sources, inputs and authorization.
At the first incident, retain partial counters and outputs; do not repeat or modify the recipe.
Fictional success does not automatically qualify real references.

4. Summarize states, including after a stop.

```powershell
& .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --runs $runs --output $synthese
$LASTEXITCODE
```

**Check.** The summary retains all four hundred states and reasons without an image, new model or numerical import.
`summary.json` and `report.md` retain this outcome; their `gar-real-small-displacement-*` schemas distinguish the new executor.
Code `0` indicates a complete verified output; code `2` indicates an incident or incomplete path.
After a failure, only this documentary summary can follow; no following profile is launched.
An unknown value is never replaced with zero; partial counters do not become known totals.

5. Read the bilingual report.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**Check.** The report describes the fictional path and limits; it reproduces no private report.
A late source, input or authorization change invalidates the output.

### 5. Troubleshoot and preserve scope

| Symptom | Action and result to check |
|---|---|
| The receipt is missing or its hash differs | Retain the refusal before any image read |
| The copy path, kind or SHA does not match | Retain the refusal; do not substitute another image |
| A zero gate fails | Stop dependent phases and retain the reason |
| A resource is insufficient | Stop; retain events and partial counters |
| A value stays unknown | Retain its reason without inventing a zero cost |
| A result seems favorable | Retain all cells; do not readmit a historical measurement |

**Small check.** A separate scope changes neither the S24 protocol nor S25/S26 refusals.
The real trial uses only the explicitly selected copy; its receipts, reports and media stay private.
Only its general status can be published without a new real value, position, observation date or figure.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This stage does not seek new candidates or start an archive search.
The experimental command stays outside `gar`; the DITA manual keeps its scope.

### 6. Fictional control outcome

**Fictional path complete.** The clean copy passes `87` tests.
The sixteen control phases and their summary finish with code `0`.
Two internal receipt reviews are complete without a reported blocker; this is not external scientific validation.

| Observed result on the fictional control | Count |
|---|---:|
| Computed cells: `computed` | `400` |
| Passed zero gates | `16` |
| Native decodes of the fictional image | `16` |
| Complete diagnostics | `400` |
| Residual calls | `10888` |
| Retained Jacobians | `1439` |

A residual is a difference between data and model; a Jacobian describes local changes of those differences.
The diagnostic retains calculation checks; it does not confirm an object’s identity.
S26 and S27 products are compared on the same retained fictional data.
The `400` results, `400` diagnostics and `400` sets of adapter records are exactly identical, with `0` differences.
This comparison checks this fixed control; it does not prove general identity for all images.
The new receipt changes explicit authorization without changing retained calculation results here.

The four fictional initial references were already accepted, even with role `reference`.
They do not reproduce refused real references.
The [S26 outcome limits](ESSAYER-FONCTION-PETITS-PAS-T1.md) still apply: no instrumental precision or stationarity is qualified.
Stationarity means a zero local cost slope here; a numerical stop does not prove it.
No new covariance, best cell or new admission is inferred from this control.

**Public real status: bounded trial complete.** Historical refusals, decisions and thresholds stay preserved.
No instrumental qualification or new candidate is inferred from this status.
New real receipts, reports, numbers and media stay private; they are not opened to write this guide.
Historical refusals, thresholds and results stay unchanged; no new candidate or discovery is announced.

## 97. Examine both sides of retained costs

**Purpose.** Compare costs already recorded for opposite offsets without opening an image or rerunning a fit.
This guide accompanies `0.17.0-alpha.32`, package equivalent `0.17.0a32`.
The [S28 plan](../../ROADMAP.en.md#t1-s2d-28--examine-retained-cost-asymmetry) fixes calculations before selected analysis.
**Status: fictional analysis blocked before formulas; real trial not launched.** No new opposite cost is analyzed.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Understand what is compared

A model represents light through calculation; its cost summarizes weighted differences from data.
Retained weights give those differences their importance.
An offset moves the fixed model center; its other parameters were already fitted in S27.
S28 only reads these recorded results without a new model or fit.

`h=(dx,dy)` denotes an offset; `-h=(-dx,-dy)` is its exact opposite.
`dx` is horizontal; `dy` is vertical; a pixel is an image cell.
Both sides must belong to the same level, role and group with their own initial reference `Qref`.
A role distinguishes reference and witness; a group distinguishes their retained references.
Raw changes are `ΔQ(+h)=Q(+h)-Qref` and `ΔQ(-h)=Q(-h)-Qref`.
Symbol `Δ` indicates a change; these values come from reports without a new correction.
Absolute costs from different references are never subtracted.

![Conceptual diagram: odd half-difference, even half-sum, separate zeros and conditional quotients without invented measured costs](../images/asymetrie-couts-t1.svg)

**Read without the image.** The opposite changes share their own reference.
Their half-difference gives `O`, which flips sign when sides switch.
Their half-sum gives `E`, unchanged by that switch.
Zeros stay separate without subtraction or recentering; an impossible division stays unknown.
The diagram explains formulas, not an observed image or measured cost values.

### 2. Read the odd and even components

Here, “odd” and “even” describe a sign change, not counts of objects.

| Name | Formula | Simple reading |
|---|---|---|
| Odd component | `O=(ΔQ(+h)-ΔQ(-h))/2` | Half the difference between sides |
| Even component | `E=(ΔQ(+h)+ΔQ(-h))/2` | Half the sum of sides |
| Offset length | `r=sqrt(dx²+dy²)` | Distance from the fixed center, in pixels |
| Directional quotient | `D=O/r` | Odd component divided by length |
| Asymmetry ratio | `abs(O)/abs(E)`, if `E` is nonzero | Odd size compared with even size |

`sqrt` means square root; `abs` indicates absolute value, a size without its sign.
Quotient `D` is not a measured gradient; no slope is fitted across several points.
A gradient describes local changes along directions; this finite quotient does not provide that qualification.
An odd component can motivate a hypothesis; it does not demonstrate a physical or numerical cause.

The even component is compared with the retained Gauss–Newton prediction only if that prediction is available and symmetric.
This prediction is a mathematical approximation of cost change, not a new independent measurement.
Ratio `E/GN` stays conditional; a missing prerequisite or zero denominator retains its unknown reason.
An unknown ratio is never replaced with zero.
No asymmetry threshold, locality domain or best offset is selected after results.

### 3. Keep zeros and repetitions separate

The side called positive is fixed by `dx>0`, or by `dx=0` and `dy>0`.
This choice orders pairs; it does not choose a better physical direction.
A problem’s twelve pairs cover its twenty-four nonzero cells.

| Item retained in the contract | Count |
|---|---:|
| Source cells | `400` |
| Opposite pairs | `192` |
| Covered nonzero cells | `384` |
| Zeros kept separate | `16` |
| Pairs per problem | `12` |
| Level/role/group problems | `16` |

Zero costs stay present; they are neither subtracted nor used to recenter changes.
Repeated positions across levels keep their lineage; they do not become independent observations.
Lineage links each result to retained sources, paths and hashes.
Relative tolerance `1e-10` checks only numerical consistency of evidence.
It does not become a scientific admission threshold or instrumental precision.
Sources, references, costs, parameters, states and historical refusals stay unchanged.

### 4. Analyze retained fictional reports

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new driver loads no historical module or numerical package.
It opens no FITS, pixel or model and calculates no gradient or covariance.
A covariance describes linked parameter variations; no new covariance is produced.

The [fictional S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md) must already be retained with all its cited JSON files.
These products come from `0.17.0-alpha.31`; they are read without running an old fixed-version command.
If the workshop is missing, follow that guide in a separate copy of that version with its own environment.
Moving only the summary does not retain its complete lineage.
The protocol and its receipt stay unchanged; no new image authorization is created.
The image path can stay as metadata without the image being opened.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new driver and environment stay those of the current version.
Choose a fresh output without USB, D:, catalog, symbolic links or reparse points.
These links redirect to other locations.

Arrange monitoring of the actual process before starting with a helper; commands do not alone measure its resources.
Keep a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
At the first incident, retain its reason and partial products without edits or another analysis to obtain success.

1. Set the three fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-couts-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The summary, protocol, receipt and all cited JSON files stay accessible under the retained base.
A SHA-256 hash is an identifier calculated from file bytes.

2. Analyze opposite costs from verified JSON files.

With this version, the command reproduces a metadata refusal before formulas and report creation.
After this refusal, retain the message; do not rerun analysis or modify the source.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `analysis.json` and bilingual `report.md` if analysis finishes.
Code `0` describes a complete verified analysis; code `2` indicates an incomplete analysis or refusal.
A refusal can occur before directory creation; retain its message.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-cost-asymmetry-analysis-1`; counters distinguish cells, pairs and zeros.
A success code qualifies neither the instrument, a global minimum nor an object’s identity.

4. Read the bilingual report.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Components, quotients, unknowns and separate zeros stay described without a new measurement or cost correction.
No new scientific SVG is produced; this guide’s diagram stays conceptual.

### 5. Troubleshoot without reinterpreting a refusal

| Symptom | Action and result to check |
|---|---|
| A pair is missing or appears twice | Retain the refusal; do not seek another neighbor |
| A hash differs | Retain the refusal; do not substitute other evidence |
| A metadata numerical type is refused | Retain the stop; do not convert the ledger or remove the guard |
| A value is nonfinite | Retain the refusal and reason without inventing zero |
| `E` is zero | Keep the asymmetry ratio unknown |
| A prediction is missing or asymmetric | Retain the reason; do not calculate a forced ratio |
| An odd component seems important | Keep both sides; do not infer a cause or better direction |

**Small check.** The even component stays unchanged when sides switch; the odd component flips sign.
A retained zero is not a correction; a directional quotient is not a measured gradient.
New real reports and details stay private; only their general status can be published.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This analysis creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

### 6. Blocked outcome of 29 December 2026

**Fictional analysis blocked.** The selected path stops with code `2` before any pair, `O` or `E` calculation.
File `analysis.json` is not created; no successful analysis report is available.
The contract’s `192` pairs and `16` zeros stay expected without analysis performed in this stage.
The real trial is not launched.

**Tests and coverage limit.** The clean copy passes `26` tests.
The prototype had `24` cases; two additional checks strengthened tiny Gauss–Newton prediction and strict relative validation.
These additions precede freezing; they do not cover the numerical type that blocks the native ledger.
Sources `40c199616792996d5b5dcd52b688cf6f0e99307b` are published before the selected trial.
They stay retained with the error without a post-selection correction or another attempt.

**Observed cause on fictional metadata.** Native S27 ledgers contain floats, such as `0.0`, in `linear_active_bounds`.
A float is a numerical type different from integer `0` here, even when their values are equal.
The new validator requires integers; test datasets used only four integer zeros.
They therefore did not exercise the native representation that causes this refusal.
This format blockage provides no result about cost asymmetry or physical Seestar behavior.

No FITS, model, numerical package, new fit or quotient is used in this interrupted trial.
Archives, thresholds, references, costs and historical sources stay unchanged.
The failure code preserves the boundary; it is not a successful partial analysis.
Do not convert old ledgers or bypass the guard to rerun selection.

**Next work to plan.** A new separate file could address this metadata contract in a future stage.
That correction needs its own plan before code, native-type tests and a new explicitly authorized selection.
It is not performed here; no regression, new slope, covariance, direction or candidate is produced.
The journal’s three plausible associations stay unconfirmed; no new real detail is published.

## 98. Read native indicators without changing costs

**Purpose.** Accept intended native numerical representations, then examine retained costs without converting old ledgers.
This guide accompanies `0.17.0-alpha.33`, package equivalent `0.17.0a33`.
The [S29 plan](../../ROADMAP.en.md#t1-s2d-29--native-numerical-indicator-compatibility) fixes this separate contract before code.
**Status: fictional and real JSON analyses complete.** New real details stay private; no instrumental qualification is inferred.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Understand the representation change

The [S28 outcome](ASYMETRIE-COUTS-T1.md) stays blocked and retained with its reader, tests, error and stop.
Its validator required integers where native fictional ledgers also contained floats.
An integer such as `0` and a float such as `0.0` have the same value with different numerical types.
The new reader `inspect_cost_asymmetry_v2.py` accepts both intended representations without rewriting those ledgers.
It does not rerun the old blocked reader or change any historical guard.

A bound indicator is a retained value describing the state of limits in the earlier calculation.
The new contract concerns only its numerical representation, not physical bounds or results.
It keeps historical indicator-list lengths.
It authorizes no nearby value, conversion, rounding or correction of an old record.

![Conceptual diagram: exact integers and floats accepted, other types refused, ledgers preserved and formulas unchanged](../images/asymetrie-native-t1.svg)

**Read without the image.** Finite integers and floats exactly equal to the intended values are accepted.
Integer and floating zero have the same value without requiring conversion.
Booleans, strings, nonfinite or merely nearby values are refused.
No indicator or ledger is converted, rounded or rewritten; formulas and separate zeros stay retained.
The drawing represents the contract, not calculated results or an application screenshot.

### 2. Read the exact numerical domain

A domain is the set of inputs a function accepts.
A finite value is neither infinity nor an undefined value.
A boolean represents true or false; it stays distinct from a numerical indicator.

| Indicator representation | New contract decision |
|---|---|
| Integers `-1`, `0`, `1` | Accepted exactly |
| Floats `-1.0`, `0.0`, `1.0` | Accepted exactly without conversion |
| Booleans `true` or `false` | Refused within indicator lists |
| Strings such as `"0"` | Refused |
| Nonfinite values such as `NaN` or infinity | Refused |
| A value merely near an accepted value | Refused without rounding |

This table does not change legitimate booleans in the authorization receipt; it concerns bound indicators only.
Equal value does not suffice to accept a string or boolean.
The three authorized values stay identical; no tolerance widens their domain.
The correction belongs to the new reader, not historical files.

### 3. Keep the same pairs and formulas

Cost summarizes weighted differences between model and data; retained weights give those differences their importance.
An offset moves the fixed model center; its other parameters are already fitted in S27.
`h=(dx,dy)` is an offset; `-h` is its exact opposite.
`dx` is horizontal; `dy` is vertical; a pixel is an image cell.
Both sides share the same level, role, group and their own reference `Qref`.
A role distinguishes reference and witness; a group distinguishes their retained references.
Raw changes stay `ΔQ(+h)=Q(+h)-Qref` and `ΔQ(-h)=Q(-h)-Qref`.
Absolute costs from different references are never subtracted.

| Component | Retained formula | Simple meaning |
|---|---|---|
| Odd | `O=(ΔQ(+h)-ΔQ(-h))/2` | Half-difference, flips sign when sides switch |
| Even | `E=(ΔQ(+h)+ΔQ(-h))/2` | Half-sum, unchanged when sides switch |
| Directional quotient | `D=O/r`, with `r=sqrt(dx²+dy²)` | Odd component divided by offset length |

`sqrt` means square root; “odd” and “even” describe a sign change, not a count of objects.
The directional quotient is not a measured gradient; no slope is fitted.
A gradient describes local changes along directions; this finite quotient does not provide that qualification.
Ratios `abs(O)/abs(E)` and `E/GN` stay conditional; `abs` gives a size without its sign.
`GN` denotes the retained Gauss–Newton prediction, a mathematical approximation rather than a new independent measurement.
An impossible division or missing prerequisite stays unknown with its reason, never replaced with zero.

The expected `192` pairs cover `384` nonzero cells; `16` zeros stay separate.
These items come from `400` S27 cells; no new fit is requested.
Zeros are neither subtracted nor used to recenter changes.
Repetitions keep their lineage and do not become independent observations.
Lineage links results to their retained sources, paths and hashes.
Relative numerical consistency `1e-10` does not become scientific admission or instrumental precision.
AST identity of formulas and pair association is checked separately.
An AST is a structure representing program instructions.
No threshold, best offset, covariance, locality domain or physical cause is selected or demonstrated.

### 4. Analyze the same fictional JSON files with the new reader

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new reader loads no historical module, numerical package or model.
It opens no FITS or pixel and calculates no new gradient, fit or covariance.
A covariance describes linked parameter variations; no new covariance is produced.

The [fictional S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md) must already exist with all its cited JSON files.
These products come from `0.17.0-alpha.31`; they are read without running an old fixed-version command.
If the workshop is missing, produce it in a separate copy of that version using its guide and own environment.
Retain summary, protocol, receipt, relative paths and hashes; moving only the summary is insufficient.
Do not convert ledgers to satisfy the old S28 reader.
The image path can stay as metadata; this reader neither inspects nor opens it.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new reader and environment stay those of the current version.
Choose a fresh output separate from S28 without USB, D:, catalog, symbolic links or reparse points.
These links redirect to other locations.

Arrange monitoring of the actual process before starting with a helper; commands do not alone measure its resources.
Keep a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
At the first incident, retain its reason and partial products without edits or another attempt to obtain success.

1. Set the three retained fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-native-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The same S27 JSON files and complete lineage stay accessible; no old result is modified.
A SHA-256 hash is an identifier calculated from file bytes.

2. Analyze opposite costs with the separate reader.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry_v2.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `analysis.json` and bilingual `report.md` if analysis finishes.
Code `0` indicates a complete verified analysis; code `2` indicates an incomplete analysis or refusal.
A refusal can precede directory creation; retain its message without launching the old reader.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-cost-asymmetry-v2-analysis-1`; counters distinguish cells, pairs and zeros.
Reader success does not qualify the instrument, a global minimum or an object’s identity.

4. Read the bilingual report and its unknowns.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Formulas, conditional quotients, separate zeros and unknown reasons stay retained without rewriting inputs.
This guide’s diagram stays conceptual; no new real medium is published.

### 5. Troubleshoot without widening the contract

| Symptom | Action and result to check |
|---|---|
| An indicator is merely near an accepted value | Retain the refusal; do not round |
| A string or boolean appears in a mask | Retain the refusal; do not convert |
| A list’s size differs | Retain the error; do not reconstruct the mask |
| A pair is missing or a hash differs | Retain the refusal; do not substitute other evidence |
| A quotient stays unknown | Retain its reason; do not invent zero |
| An odd component seems important | Keep both sides; do not infer a cause or better direction |

**Small check.** Accepting `0` and `0.0` does not require transforming one into the other.
The S28 reader and failure stay retained; only the new reader applies this separate contract.
New real reports and details stay private; only their general status can be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This analysis creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

### 6. Outcome of 29 December 2026

**Fictional analysis complete.** The clean copy passes `52` tests.
Coverage first included `51` cases; a mixed-category check brings the total to `52` before freezing.
Native representations are accepted without conversion, rounding or ledger rewriting.
Two internal fictional reviews are complete without a reported blocker; this is not external scientific validation.
Sources `ac7b97e6cec098557c0dd3684264ef439e39029e` are published before selected analyses and stay frozen throughout them.

| Observed result on fictional JSON files | Count or state |
|---|---:|
| Analysis exit code | `0` |
| Opposite pairs analyzed | `192` |
| Zeros kept separate | `16` |
| New fits | `0` |
| New pixel decodes | `0` |
| Linked hashes checked and unchanged | `143` |

AST identity confirms the same formulas and pair association as S28.
Changes stay raw with their own reference; zeros are neither subtracted nor recentered.
Quotients stay conditional and unknown reasons are retained.
This success concerns native-contract reading and intended arithmetic without a new model or measured gradient.
It demonstrates neither a physical cause, global minimum, correct covariance nor instrumental precision.
The old S28 reader, error and stop stay retained without another historical attempt.

**Public real status: JSON analysis complete.** No other real detail is published in this guide.
New real reports, values and media stay private; they are not opened to write this page.
Historical decisions, references and thresholds stay unchanged; this status readmits or qualifies no measurement.
The journal’s three plausible associations stay unconfirmed; no new candidate or discovery is announced.

## 99. Follow nominal directions and retained parameters

**Purpose.** Compare parameters already recorded across four levels without recalculating a model or choosing a better direction.
This guide accompanies `0.17.0-alpha.34`, package equivalent `0.17.0a34`.
The [S30 plan](../../ROADMAP.en.md#t1-s2d-30--follow-retained-directions-and-parameters) fixes the contract before code.
**Status: fictional and real JSON traces complete.** New real details stay private; no instrumental qualification is inferred.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Distinguish a nominal trace from a celestial trajectory

A model represents light through calculation; its parameters describe its shape and image background.
S30 only reads parameters already recorded in S27 and S29 comparisons.
These traces are not celestial-object trajectories and create no new candidates.

`h=(dx,dy)` is an offset of the fixed center; `dx` is horizontal and `dy` vertical.
A pixel is an image cell; no pixel is read here.
The S24 factor, called `alpha`, reduces offsets at each of four levels.
The nominal identifier is `n=h/alpha`, calculated using the retained positive side and exact factor.
“Nominal” means a starting-offset label here, not a unit-length direction.
Dividing by the factor does not normalize vector length.

![Conceptual diagram: distinct collinear identifiers, four levels, retained parameters, signed differences and repeated occurrences](../images/suivre-directions-t1.svg)

**Read without the image.** Nominal identifiers `(0.5,0.5)` and `(0.25,0.25)` share an orientation but stay distinct.
Each trace keeps its four levels, both sides and recorded parameters.
Differences are signed without a new score or threshold.
Repeated occurrences stay present and are compared without rejection.
The drawing represents the contract, not a celestial trajectory, application screenshot or invented measured parameters.

### 2. Keep identifiers and occurrences

Two vectors are collinear when they follow the same line; their lengths can differ.
The reader therefore does not merge collinear identifiers.
They can reach the same offset at different levels; their occurrences stay retained.
A repetition does not become an independent observation.

| Contract item | Count or order |
|---|---|
| Levels | `1 / 2 / 3 / 4` |
| Corresponding factors | `1/2 / 1/4 / 1/8 / 1/16` |
| Positive nominal directions per role/group | `12` |
| Role/group/nominal-identifier traces | `48` |
| Levels per trace | `4` |
| Retained pairs | `192` |
| Covered nonzero cells | `384` |
| Zeros kept separate | `16` |
| Position occurrences, including zeros | `400` |
| Distinct role/group/offset keys | `292` |
| Retained repeated occurrences | `108` |

A role distinguishes reference and witness; a group distinguishes their retained references.
The positive side stays fixed by `dx>0`, or by `dx=0` and `dy>0`.
This choice orders pairs; it does not choose a better physical direction.
Each side is associated with its exact opposite at the same level, role and group.
Zero costs stay raw without subtraction, correction or recentering.

### 3. Read parameters without turning them into new measurements

| Retained parameters | Simple reading and limit |
|---|---|
| `sigma_x`, `sigma_y` | Profile-width parameters along its axes |
| `rho` | Parameter describing a link between the shape’s axes |
| First coefficient | Multiplies the PRF profile without calibrated flux or magnitude |
| Other three coefficients | Constant correction and two background slopes |
| Constraint indicators | Retained state of limits without a new bound |
| Stop, optimality and counters | Earlier calculation diagnostics without new qualification |

A PRF describes the model’s light profile; it is not recalculated here.
The three background terms multiply `1`, `x-xguide` and `y-yguide`; the historical median is added separately.
The guide is the calculation’s reference position; it stays retained.
Profile amplitude and background terms stay model parameters without calibrated photometry.
Calibrated photometry links values to a verified brightness measurement; this analysis does not provide it.
A magnitude is an astronomical brightness measure; no new magnitude is calculated.

Final values and their own initial values are all retained.
A signed difference keeps subtraction order; its sign does not classify a cause.
Comparisons concern opposite sides, their own reference and levels within the same trace.

| Recorded comparison | Subtraction order |
|---|---|
| `differences_plus_minus` | Positive side minus negative side |
| `differences_from_baseline` | Each side minus its own reference |
| `differences_previous_level` | Current level minus previous, same side and trace |

At the first level, no previous comparison exists; its absence keeps a reason and does not become zero.
Differences become neither a jump score, threshold nor branch-change classification.
A comparison can guide a hypothesis; it does not demonstrate a physical or numerical cause.

The reader reuses components `O`, `E`, directional quotient `D` and conditional ratios [described in S29](ASYMETRIE-NATIVE-T1.md).
`O` is the half-difference of opposite changes; `E` is their half-sum.
`D` divides `O` by offset length; it is not a measured gradient.
No slope, covariance or best direction is fitted.
A covariance describes linked parameter variations; no new covariance is calculated.
Missing fields and impossible divisions keep their reason without an invented zero or substituted value.

For repeated positions, recorded values are compared exactly within their own problem.
A difference between occurrences stays a recorded finding, not a reason for rejection.
Historical thresholds, references, sources, errors and refusals stay unchanged.

### 4. Analyze fictional reports already retained

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new reader executes no historical module, numerical package or model.
It inspects no FITS or image path and calculates no new fit or gradient.

The [fictional S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md) and [S29 analysis](ASYMETRIE-NATIVE-T1.md) must already exist.
Retain their JSON files, protocols, receipts, relative paths and hashes; moving one report is insufficient.
Lineage links results to all their retained sources.
These products come from versions `0.17.0-alpha.31` and `0.17.0-alpha.33`.
They are read without executing an old fixed-version command.
If a workshop is missing, follow its guide in a separate copy of its version with its own environment.
Do not rerun the blocked S28 reader or convert an old ledger.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new reader and environment stay those of the current version.
Choose a fresh output without USB, D:, catalog, symbolic links or reparse points.
These links redirect to other locations.

Arrange monitoring of the actual process before starting with a helper; commands do not alone measure its resources.
Keep a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
At the first incident, retain its reason and partial products without edits or another attempt to obtain success.

1. Set the four retained fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$sortie = Join-Path $baseAtelier 'local/suivre-directions-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** Summary, protocol, receipt, S29 analysis and all cited JSON files stay accessible without modifying old results.
A SHA-256 hash is an identifier calculated from file bytes.

2. Trace recorded parameters with the new reader.

```powershell
& .\.venv\Scripts\python.exe examples/trace_recorded_directions.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `tracks.json` and bilingual `report.md` if analysis finishes.
Code `0` describes a complete verified output; code `2` indicates an incomplete analysis or refusal.
A refusal can precede directory creation; retain its message without seeking another selection.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'tracks.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-recorded-direction-traces-1`; counters distinguish traces, levels, pairs and zeros.
A complete output qualifies neither the instrument, photometry nor an object’s identity.

4. Read the bilingual report and its unknowns.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Parameters, signed differences, diagnostics and repetitions stay described without a new score, cause or decision.
The guide’s diagram stays conceptual; no new real medium is published.

### 5. Troubleshoot without choosing a result

| Symptom | Action and result to check |
|---|---|
| Two identifiers are collinear | Keep both traces; do not merge them |
| A field is missing | Retain its reason; do not replace it with zero |
| A hash differs | Retain the refusal; do not substitute other evidence |
| Two repeated occurrences differ | Retain values and finding without rejection or causal classification |
| A difference seems large | Keep all sides; do not set a threshold after reading |
| A coefficient seems bright | Keep the model parameter; do not announce a calibrated magnitude |

**Small check.** A nominal identifier is neither a unit direction nor a celestial trajectory.
A retained difference is not a score or demonstrated cause.
New real reports and details stay private; only their general status can be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This analysis creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

### 6. Outcome of 29 December 2026

**Fictional traces complete.** The clean copy passes `69` tests.
Test checks concerning path inspection are strengthened before freezing.
Sources `fe944f7ff401dd64a6133292c3120df7933ed700` are published before selected analyses and stay frozen throughout them.
Fictional analysis finishes with code `0`; two internal fictional reviews are complete without a reported blocker.
These reviews are not external scientific validation.

| Observed result on fictional JSON files | Count |
|---|---:|
| Retained nominal traces | `48` |
| Levels per trace | `4` |
| Compared pairs | `192` |
| Covered nonzero cells | `384` |
| Zeros kept separate | `16` |
| Distinct role/group/offset keys | `292` |
| Retained occurrences, including zeros | `400` |
| Repeated occurrences | `108` |
| Differences among compared repeated fictional fields | `0` |
| Linked hashes checked and unchanged | `145` |

These results describe fields actually compared on this fictional dataset, not general identity for all data.
Collinear identifiers stay distinct; no repeated occurrence becomes an independent observation.
Shapes, coefficients, constraints and diagnostics are read from reports without a new model or fit.
Signed differences stay descriptive without a jump score, classified branch change or demonstrated cause.
Coefficients do not become calibrated photometry; no new gradient or covariance is calculated.
Zeros stay raw and separate; no threshold, best offset or new admission is selected.
S27/S28/S29 historical sources, errors, results and refusals stay retained.

**Public real status: JSON traces complete.** No other real detail is published in this guide.
New real reports, values and media stay private; they are not opened to write this page.
This status qualifies no instrumental precision, celestial trajectory or object identity.
The journal’s three plausible associations stay unconfirmed; no new candidate or discovery is announced.

## 100. Audit evidence for uncertainty conditions

**Purpose.** Link declared conditions to retained JSON evidence without recalculating uncertainty or certifying covariance.
This guide accompanies `0.17.0-alpha.35`, package equivalent `0.17.0a35`.
The [S31 plan](../../ROADMAP.en.md#t1-s2d-31--audit-evidence-for-uncertainty-conditions) fixes the contract before code.
**Status: fictional and real JSON audits complete.** New real details stay private; no covariance is certified.

This path targets beginners from age 10 with support.
This aim differs from the early-secondary reference; no school level or beginner trial has been verified.
The [writing rules](../REDACTION-ACCESSIBLE.md) guide both languages without a claim of overall conformance.

### 1. Distinguish a declaration from evidence

Uncertainty describes a margin of doubt associated with a measurement; this audit produces no new uncertainty.
A covariance is a table of linked parameter variations; its presence is insufficient to establish validity.
A model represents light through calculation; its parameters and diagnostics are already retained in reports.
S31 reads those JSON files without opening an image or rerunning the model.

A historical declaration such as `met`, `not_met`, `unknown` or `success=true` describes what an old report recorded.
It stays separate from evidence actually available today.
Each cited value must retain its JSON file, SHA-256 hash and field pointer.
A hash identifies file bytes; the pointer shows where to find the value in that document.
The reason explains the finding; scope states what it actually supports.
A raw value cites a JSON field; a derived value also cites its formula and input sources.
A calculated distance or numerical comparison is therefore not presented as an old raw field.

![Conceptual diagram: source and pointer, evidence states, explicitly converted bounds, retained diagnostics and uncertified covariance](../images/auditer-incertitudes-t1.svg)

**Read without the image.** A value stays linked to its file, hash and field.
States retain reason and scope, with historical declarations kept separate.
Bound distances are described in their coordinates; stopping diagnostics are read without a new gradient.
Old matrices stay retained without inversion or re-estimation.
The drawing represents an evidence contract, not certification or an application screenshot.

### 2. Read states without certifying covariance

| Evidence state | Guided reading |
|---|---|
| `documented` | A value or finding can be linked to its source with its scope |
| `not_established` | Available evidence does not establish the condition |
| `unknown` | Necessary information, criterion or justification is missing |

Read each state with its value, reason and sources; its name alone is insufficient.
A value can be documented without scientific validity being established.
An unfavorable finding can also be documented; this does not turn its condition into success.
Historical flag `met` does not become new evidence of stationarity or precision.
Stationarity means a zero local cost slope here; no gradient is recalculated to check it.
A gradient describes local changes along directions.
Field `covariance_validated` stays false; no state in this audit certifies covariance.
These states declare a covariance neither mathematically valid nor mathematically invalid.

Missing fields retain their reason; they are not replaced with zero or a favorable assumption.
If a conditioning criterion or its justification is missing, do not invent a threshold to conclude.
Conditioning describes a calculation’s sensitivity to small changes.
A matrix is a table of numbers; copying an old table does not check it again.
Rank and parameter count stay those of the report; their equality is not a new rank estimate.
Rank describes how many independent directions a matrix calculation distinguishes.
Old matrices, scales and declarations are retained without decomposition, inversion or new covariance.

### 3. Read bound distances in the correct coordinates

A bound is a limit imposed on calculation; no new bound is chosen here.
Bounds and tolerances come from `adapter_records[0].original_options`.
Original and final parameters stay retained with their native masks.
Original `5`-parameter masks stay raw; they are not remapped to the `3` fixed-center nuisance parameters.
An active mask shows what the calculation declared about a limit; it does not replace a distance.
An indicator reporting no active bound does not demonstrate that the parameter is far from bounds.

For coordinate `t`, lower bound `L` and upper bound `U`, signed distances are `t-L` and `U-t`.
The sign locates the value relative to the limit; no proximity threshold is added.
A numerical distance and the validity of a regular-interior interpretation stay separate questions.
That interpretation needs its own justification; the audit does not certify it.

| Retained coordinate | Explicit conversion | Reading limit |
|---|---|---|
| Width in logarithmic coordinates | `sigma=exp(log_sigma)` | Logarithmic bounds are also converted with `exp` |
| Shape parameter `rho` | Own coordinate retained | No exponential conversion of `rho` |

A width describes the light-profile shape; `rho` describes a link between its axes.
Here, `log` means natural logarithm; `exp` is its inverse operation.
Converting width bounds makes the change from optimization coordinates to model width explicit.
Native coordinates stay present; converted distances do not replace old values.
Original and final widths come from recorded shapes; only their bounds use the exponential conversion here.
For logarithmic bounds `L` and `U`, converted distances are `sigma-exp(L)` and `exp(U)-sigma`.
Widths stay in model pixels; `rho` stays dimensionless.
These widths do not become an astronomical size or calibrated precision.
Distances are given for original and final parameters without a new admission test.

### 4. Read stopping without recalculating a gradient

Optimality is a retained local indicator of the earlier calculation; `gtol` is its recorded stopping tolerance.
The audit compares these stored values without producing a new gradient.
This fixed-center refit comparison concerns nuisance parameters, which describe shape and background here.
It proves neither the center gradient nor stationarity of the original fit.
Do not attribute a tolerance or optimality from a later refit to initial references.
A `ftol` stop concerns cost change, not independent evidence of a zero slope.
Cost summarizes weighted differences between data and model; retained weights give those differences their importance.
`success=true` keeps its historical scope; it does not qualify instrumental uncertainty.
If the tolerance or indicator is missing, retain that absence and its reason.

Expected coverage retains `400` cells, including `384` signed cells and `16` separate zeros.
It stays linked to `4` references and `48` traces of `4` levels without choosing a favorable case.
Zeros stay raw; no cost is corrected, subtracted or recentered.
Their order follows S30; compare with S27 using identifiers and values, not just list positions.
A complete software table demonstrates neither cause, global minimum, instrumental precision nor new admission.

### 5. Audit fictional reports already retained

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6` and its standard library, the tools included with Python.
Minimum Python `3.12` does not replace this precise recipe; no other version is assumed compatible.
The new reader executes no historical module, numerical package or model.
It inspects no FITS or image path; no pixel, fit, gradient or matrix is recalculated.

The fictional [S27 path](ESSAI-SEESTAR-PETITS-PAS-T1.md), [S29 analysis](ASYMETRIE-NATIVE-T1.md) and [S30 traces](SUIVRE-DIRECTIONS-T1.md) must already exist.
Retain their JSON files, protocols, receipts, relative paths and hashes; moving one report is insufficient.
Lineage links each result to all its retained sources.
These products come from versions `0.17.0-alpha.31`, `0.17.0-alpha.33` and `0.17.0-alpha.34`.
They are read without executing an old fixed-version command.
If a workshop is missing, follow its guide in a separate copy of its version with its own environment.
Do not rerun the blocked S28 reader or convert an old ledger.

The base contains the retained workshop; by default, it is the current repository root on C:.
`GAR_BENCHMARK_BASE` names this base; inputs, references and outputs stay under `local/`.
For another retained copy on C:, replace the first line defining `$baseAtelier` with its absolute path.
The new reader and environment stay those of the current version.
Choose a fresh output without USB, D:, catalog, symbolic links or reparse points.
These links redirect to other locations.

Arrange monitoring of the actual process before starting with a helper; commands do not alone measure its resources.
Keep a `600`-second maximum, peak below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a unit of size.
At the first incident, retain its reason and partial products without edits or another attempt to obtain success.

1. Set the five retained fictional inputs and their hashes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$suivisS30 = Join-Path $baseAtelier 'local/suivre-directions-t1/tracks.json'
$sortie = Join-Path $baseAtelier 'local/auditer-incertitudes-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteSuivis = (Get-FileHash $suivisS30 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** Summary, protocol, receipt, asymmetry, traces and all cited JSON files stay accessible without modifying old results.

2. Audit retained evidence with the new reader.

```powershell
& .\.venv\Scripts\python.exe examples/audit_uncertainty_evidence.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --tracks $suivisS30 --expected-tracks-sha $empreinteSuivis --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `audit.json` and bilingual `report.md` if analysis finishes.
Code `0` describes a complete verified output; code `2` indicates an incomplete analysis or refusal.
A refusal can precede directory creation; retain its message without seeking another selection.

3. Read counters from the JSON report.

```powershell
Get-Content (Join-Path $sortie 'audit.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-uncertainty-evidence-audit-1`; no covariance is validated by that schema.
All four references, cells and traces stay present without selecting a favorable extreme.

4. Read the bilingual report and reasons for states.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Each finding retains its sources and scope; historical declarations and evidence stay distinct.
The guide’s diagram stays conceptual; no new real medium is published.

### 6. Troubleshoot without inventing evidence

| Symptom | Action and result to check |
|---|---|
| A source or its hash differs | Retain the refusal; do not substitute other evidence |
| A criterion is missing | Retain the unknown or unestablished condition with its reason |
| A historical flag says `met` | Read evidence and its scope separately |
| No bound is declared active | Also read distances; do not conclude a sufficient margin |
| Stopping says `success` or `ftol` | Retain the finding; do not announce a zero slope |
| An old matrix exists | Keep its provenance; do not declare it certified |

**Small check.** A documented value is not automatically an established scientific condition.
An inactive bound and distance to a bound are not the same information.
New real reports and details stay private; only their general status can be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.en.md) keeps its three plausible known-satellite associations, unconfirmed and unchanged.
This audit creates no candidate and starts no archive search or new image experiment.
The command stays experimental outside `gar`; the DITA manual keeps its scope.

### 7. Fictional outcome of 29 December 2026

**Fictional audit complete.** The clean copy passes `90` tests.
The preliminary pass had `88` successes and one test-dataset error.
That dataset is corrected and a tiny-value check is added before freezing.
Sources `89e0eb358f632c9d188a165bed804f18c41b9ac4` are published before selected audits and stay frozen throughout them.
Fictional audit finishes with code `0`; two internal fictional reviews are complete without a reported blocker.
These reviews are not external scientific validation.

| Observed result on fictional JSON files | Count |
|---|---:|
| Audited references | `4` |
| Audited cells, including zeros | `400` |
| Index entries of retained traces | `48` |
| Zeros kept separate | `16` |
| Linked hashes checked and unchanged | `147` |

Raw values link to cited fields; derived values retain formulas, sources and scopes.
Zeros are retained with their identifiers and values; their order follows S30.
Historical declarations stay separate from evidence; field `covariance_validated` stays false.
A complete audit establishes neither stationarity, correct covariance nor instrumental precision.
Historical matrices, scales and ranks stay retained without new decomposition, inversion or estimation.
No new model, fit, gradient or proximity threshold is produced.
Historical results, sources, errors, references and decisions stay unchanged.

**Public real status: JSON audit complete.** No other real detail is published in this guide.
New real reports, values and media stay private; they are not opened to write this page.
The journal’s three plausible associations stay unconfirmed; no new candidate or discovery is announced.


## 101. Recover the original fit and its rules

[French source](../RETROUVER-CALCUL-ORIGINAL-T1.md).

**Goal.** Recover original results and historical rules without rerunning calculations or opening an image.
This guide accompanies `0.17.0-alpha.36`, equivalent to package version `0.17.0a36`.
The [S32 plan](../../ROADMAP.en.md#t1-s2d-32--recover-original-reports-and-historical-rules) fixes scope before code.
**Status: fictional reading blocked before the recovery report.** Real reading has not started.

This workflow targets beginners aged 10 and older with support.
This goal differs from the early-secondary reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages without a global conformity claim.

## 1. Distinguish three kinds of evidence

A report is a document retained by the program after its calculation.
Source is the text describing the program; reading it does not mean running it.
A notebook can record a result; a plan can describe a rule.
The plan alone does not prove which setting was used.

| Category | What the reader can state |
|---|---|
| `execution_recorded` | A value is recorded in the identified original case |
| `historical_code_rule` | A rule or default occurs in an identified historical source |
| `not_found_in_scope` | Information was not found in the documents actually examined |

A default is the setting planned when no other argument is supplied.
It does not prove which argument was actually used during calculation.
Information not found is not declared absent from every archive.
Each finding retains its reason and scope, which limits what it supports.

![Conceptual diagram: explicit lineage, recorded result, historical rule and information not found within scope](../images/retrouver-calcul-original-t1.svg)

**Read without the image.** The reader follows only declared links between documents.
Recorded evidence cites its JSON and field; a rule cites an identified source and its lines.
A missing finding retains its scope instead of becoming a favorable assumption.
The drawing shows the reading contract, not an application capture or astronomical result.

## 2. Follow lineage without choosing a nearby measurement

Lineage links a result to its parent documents.
A path identifies the file; a SHA-256 hash identifies its bytes.
A JSON pointer locates a field inside the document.
Source lines locate the rule in Python text.

The S24 protocol retains a `source_manifest.history` link with path and hash.
Recovery follows that parent report and other explicitly declared JSON links.
Epoch, label, group and `primary` case identifiers locate the references.
The reader never chooses a measurement because its numbers look close.
If multiple cases match, it refuses ambiguity instead of choosing a favorable result.

Extracted values are compared with their own original record.
Status, stopping message, parameters and counts remain those of the document.
Missing tolerances, bounds or indicators are not invented.
A later fixed-centre diagnostic does not replace the full original diagnostic.

## 3. Read the historical rule without running the engine

A snapshot is an exact copy of one file version.
The index lists authorized snapshots, their original paths and hashes.
The preparer uses only Python paths and hashes declared in lineage.
It can consult local Git objects to recover the exact bytes.
Git retains project versions here; this preparation downloads no source.
The Git search examines at most `512` local versions per declared path.
The log states what was examined; out-of-scope links are recorded without inspecting their locations.
A different current source does not silently replace the requested version.
A version not found remains reported with its reason.

The analysis reader reads snapshots as text and as a syntax structure called an AST.
It starts no historical module, Git, child process, `exec` or `eval`.
It seeks `centre_uncertainty_exceeded`, the historical refusal reason linked to centre uncertainty.
It retains rules, constants, defaults and explicit arguments present in the identified text.
An unresolved expression remains limited to what the text shows; no rule runs to complete it.
The threshold is never inferred from the four measurement values.

A recorded success or recovered rule proves neither stationarity, valid covariance nor instrumental precision.
Stationarity means zero local slope here; no gradient is calculated to establish it.
A covariance is a table of linked variations; no matrix is reconstructed or inverted.
Historical decisions, parameters and thresholds remain unchanged.

## 4. Repeat the reading on the retained fictional workshop

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6`, its standard library and local Git for preparation.
The Python `3.12` minimum does not replace this exact recipe; no other version is presumed compatible.
Analysis does not need Git to read the prepared index.

The [fictional S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) and all its parent documents must already exist.
Retain their paths and hashes without rerunning a historical calculation command.
If a workshop is missing, follow its guide in a separate copy of its version and environment.
The new preparer and reader remain those of the current version.

The base contains the workshop on C:; by default, it is the current repository root.
`GAR_BENCHMARK_BASE` identifies this base; new outputs stay under `local/`.
For another retained C: copy, replace the `$baseAtelier` definition with its absolute path.
Choose two fresh directories without symbolic links, reparse points, USB or D:.
These links can redirect to other locations.
Reading stays limited to declared references; no disk or image directory is scanned.

Have a supporting person monitor the actual process before starting.
Commands alone do not measure all resources.
Keep at most `600` seconds, peak memory below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a size unit.
At the first incident, retain the reason without editing or retrying the recipe to obtain success.

**Retained stop.** This recipe documents commands from the blocked S32 workflow.
The selected control returns code `2` before any recovery output.
Do not retry this version or change historical logs to bypass the stop.
A separate reader must follow its own published plan and checks.

1. Set the retained fictional protocol and new outputs.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/retrouver-calcul-original-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/retrouver-calcul-original-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol and parents remain accessible; preparation and result directories do not yet exist.

2. Prepare the index of declared historical sources only.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The directory contains `index.json`, available snapshots under `snapshots/` and the `preparation.json` log.
The index uses `gar-original-fit-source-index-1` and retains the protocol history link.
Each entry retains `original_path`, `sha256`, `snapshot_path`, `status` and `reason`.
An available source must match the declared hash exactly.
A source not found does not receive a different current copy.
This preparation may read local Git; it runs no historical source.

3. Read the original reports and indexed sources.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `recovery.json` and bilingual `report.md` if reading completes.
Code `0` describes verified complete coverage, which may contain information not found.
Code `2` signals invalid, inconsistent or ambiguous evidence; retain its message.
Refusal can precede directory creation.

4. Read the retained counts.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-original-fit-evidence-recovery-1`; four references are sought by their explicit identity.
Exact matches and reasons for absence remain distinct.

5. Read the evidence and its limits.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Each finding cites its origin; recorded results, static rules and information not found remain separate.
Recovered code does not become proof of options actually used.

## 5. Troubleshoot without reconstructing evidence

| Symptom | Action and checkable result |
|---|---|
| A hash differs | Retain refusal; do not replace the source |
| A historical Python file is missing | Retain the scoped non-recovery reason |
| Multiple cases match | Retain ambiguity; do not choose by numbers |
| An original field is missing | Retain absence; do not copy a later diagnostic |
| A function default exists | Read it as a static rule without automatic proof of the actual call |
| A threshold seems inferable | Recover its explicit source; do not estimate it from results |

**Small check.** A rule in a plan is not a log of what actually happened.
The [S31 outcome](AUDITER-INCERTITUDES-T1.md) retains its limits; this reading readmits no measurement.
New real reports and details stay private; only generic status may be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.md) retains its three plausible, unconfirmed and unchanged known-satellite associations.
This work creates no candidate and starts no search or new image experiment.
The command remains experimental outside `gar`; the DITA manual retains its scope.

## 6. Fictional outcome of 30 December 2026

**Fictional reading blocked.** The clean copy passes `39` tests; the selected workflow then returns code `2`.
The retained message is `Rapport original invalide. / Invalid original report.`
Sources `60d4e2f4525c543e1b09fce473a45d4bcab43fab` are published before reading and remain frozen during it.

The reader expected a format unsuitable for the native fictional receipt `gar-accepted-witness-synthetic-receipt-1`.
Test fixtures had repeated this incorrect format assumption.
Passing tests therefore did not cover this difference in the selected native document.
Refusal occurs before creation of `recovery.json` or `report.md`.
The `4` references remain sought references without a recovery result from this workflow.
No new rule classification or execution evidence is obtained.

This stop concerns the software reading contract; it is neither instrumental failure nor invalid data.
Source, error and evidence are retained without a post-selection fix or retry.
A separate compatibility step remains to be planned; this guide does not execute it.

**Public real status: reading not started.** No FITS, image path, USB or new fit calculation is used.
Historical decisions, thresholds and results remain unchanged; no reference is readmitted or qualified.
New real reports and details stay private.


## 102. Read native history formats without mixing them

[French source](../HISTORIQUES-NATIFS-T1.md).

**Goal.** Recover original results and historical rules without rerunning calculations or opening an image.
This guide accompanies `0.17.0-alpha.37`, equivalent to package version `0.17.0a37`.
The [S33 plan](../../ROADMAP.en.md#t1-s2d-33--compatibility-with-both-native-histories) fixes scope before code.
**Status: fictional reading completed; real reading blocked by the identity check.** No real recovery result is produced.

This workflow targets beginners aged 10 and older with support.
This goal differs from the early-secondary reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages without a global conformity claim.

## 1. Distinguish formats and three kinds of evidence

A format describes fields expected in a document.
A schema gives the exact name of that format here.
A fictional receipt describes an exercise; a real report retains calculation results from local copies.
The reader distinguishes these documents without rewriting their content.

| Declared kind | Expected native schema | Scope |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Fictional exercise only |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Local real report, within the limits of its records |

Each kind requires its own schema; a crossed or unknown pair is refused.
Fields from the fictional receipt never become evidence of real historical execution.
The [S32 stop](RETROUVER-CALCUL-ORIGINAL-T1.md) remains retained without a fix or retry of that old reader.
This guide describes a separate reader, prepared after publication of its own plan.

### Recognize the evidence kinds

A report is a document retained by the program after its calculation.
Source is the text describing the program; reading it does not mean running it.
A notebook can record a result; a plan can describe a rule.
The plan alone does not prove which setting was used.

| Category | What the reader can state |
|---|---|
| `execution_recorded` | A value is recorded in the identified original case |
| `historical_code_rule` | A rule or default occurs in an identified historical source |
| `not_found_in_scope` | Information was not found in the documents actually examined |

A default is the setting planned when no other argument is supplied.
It does not prove which argument was actually used during calculation.
Information not found is not declared absent from every archive.
Each finding retains its reason and scope, which limits what it supports.

![Conceptual diagram: two strict formats, frozen sources and three kinds of evidence](../images/historiques-natifs-t1.svg)

**Read without the image.** The first block separates fictional receipt and real report.
The second strictly pairs each kind with its schema.
The third retains source and hash without executing that source.
The final blocks separate evidence and recall the limits of defaults.
The reader follows only declared links between documents.
Recorded evidence cites its JSON and field; a rule cites an identified source and its lines.
A missing finding retains its scope instead of becoming a favorable assumption.
The drawing shows the reading contract, not an application capture or astronomical result.

## 2. Follow lineage without choosing a nearby measurement

Lineage links a result to its parent documents.
A path identifies the file; a SHA-256 hash identifies its bytes.
A JSON pointer locates a field inside the document.
Source lines locate the rule in Python text.

The S24 protocol retains a `source_manifest.history` link with path and hash.
Recovery follows that parent report and other explicitly declared JSON links.
Epoch, label, group and `primary` case identifiers locate the references.
The reader never chooses a measurement because its numbers look close.
If multiple cases match, it refuses ambiguity instead of choosing a favorable result.

Extracted values are compared with their own original record.
Status, stopping message, parameters and counts remain those of the document.
Missing tolerances, bounds or indicators are not invented.
A later fixed-centre diagnostic does not replace the full original diagnostic.

## 3. Read the historical rule without running the engine

A snapshot is an exact copy of one file version.
The index lists authorized snapshots, their original paths and hashes.
The preparer uses only Python paths and hashes declared in lineage.
It can consult local Git objects to recover the exact bytes.
Git retains project versions here; this preparation downloads no source.
The Git search examines at most `512` local versions per declared path.
The log states what was examined; out-of-scope links are recorded without inspecting their locations.
A different current source does not silently replace the requested version.
A version not found remains reported with its reason.

The analysis reader reads snapshots as text and as a syntax structure called an AST.
It starts no historical module, Git, child process, `exec` or `eval`.
It seeks `centre_uncertainty_exceeded`, the historical refusal reason linked to centre uncertainty.
It retains rules, constants, defaults and explicit arguments present in the identified text.
An unresolved expression remains limited to what the text shows; no rule runs to complete it.
The threshold is never inferred from the four measurement values.

A recorded success or recovered rule proves neither stationarity, valid covariance nor instrumental precision.
Stationarity means zero local slope here; no gradient is calculated to establish it.
A covariance is a table of linked variations; no matrix is reconstructed or inverted.
Historical decisions, parameters and thresholds remain unchanged.

## 4. Repeat the reading on the retained fictional workshop

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6`, its standard library and local Git for preparation.
The Python `3.12` minimum does not replace this exact recipe; no other version is presumed compatible.
Analysis does not need Git to read the prepared index.

The [fictional S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) and all its parent documents must already exist.
Retain their paths and hashes without rerunning a historical calculation command.
If a workshop is missing, follow its guide in a separate copy of its version and environment.
The new preparer and reader remain those of the current version.

The base contains the workshop on C:; by default, it is the current repository root.
`GAR_BENCHMARK_BASE` identifies this base; new outputs stay under `local/`.
For another retained C: copy, replace the `$baseAtelier` definition with its absolute path.
Choose two fresh directories without symbolic links, reparse points, USB or D:.
These links can redirect to other locations.
Reading stays limited to declared references; no disk or image directory is scanned.

Have a supporting person monitor the actual process before starting.
Commands alone do not measure all resources.
Keep at most `600` seconds, peak memory below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a size unit.
At the first incident, retain the reason without editing or retrying the recipe to obtain success.

**Separate workflow.** This recipe uses the S33 reader without changing historical logs.
Preparation retains the S32 contract; its outputs are fresh.
The checks below describe expected outputs; the final outcome gives the results actually obtained.

1. Set the retained fictional protocol and new outputs.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/historiques-natifs-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/historiques-natifs-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol and parents remain accessible; preparation and result directories do not yet exist.

2. Prepare the index of declared historical sources only.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The directory contains `index.json`, available snapshots under `snapshots/` and the `preparation.json` log.
The index uses `gar-original-fit-source-index-1` and retains the protocol history link.
Each entry retains `original_path`, `sha256`, `snapshot_path`, `status` and `reason`.
An available source must match the declared hash exactly.
A source not found does not receive a different current copy.
This preparation may read local Git; it runs no historical source.

3. Read the original reports and indexed sources.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v2.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `recovery.json` and bilingual `report.md` if reading completes.
Code `0` describes verified complete coverage, which may contain information not found.
Code `2` signals invalid, inconsistent or ambiguous evidence; retain its message.
Refusal can precede directory creation.

4. Read the retained counts.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-original-fit-evidence-recovery-v2-1`; four references are sought by their explicit identity.
Exact matches and reasons for absence remain distinct.

5. Read the evidence and its limits.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Each finding cites its origin; recorded results, static rules and information not found remain separate.
Recovered code does not become proof of options actually used.

## 5. Troubleshoot without reconstructing evidence

| Symptom | Action and checkable result |
|---|---|
| Kind and schema differ | Retain refusal; do not convert the report |
| A hash differs | Retain refusal; do not replace the source |
| A historical Python file is missing | Retain the scoped non-recovery reason |
| Multiple cases match | Retain ambiguity; do not choose by numbers |
| An original field is missing | Retain absence; do not copy a later diagnostic |
| A function default exists | Read it as a static rule without automatic proof of the actual call |
| A threshold seems inferable | Recover its explicit source; do not estimate it from results |

**Small check.** A rule in a plan is not a log of what actually happened.
The [S31 outcome](AUDITER-INCERTITUDES-T1.md) retains its limits; this reading readmits no measurement.
New real reports and details stay private; only generic status may be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.md) retains its three plausible, unconfirmed and unchanged known-satellite associations.
This work creates no candidate and starts no search or new image experiment.
The command remains experimental outside `gar`; the DITA manual retains its scope.

## 6. Outcome of 30 December 2026

**Fictional reading completed.** The clean copy passes `46` tests; the selected reading returns code `0`.
Sources published at commit `d341593` remain frozen during this reading.
The `4` cases exactly match the retained references; the `14` snapshots match the declared hashes.

| Category | Fictional finding count | Meaning |
|---|---|---|
| `execution_recorded` | `99` | Fields retained in the exercise documents |
| `historical_code_rule` | `165` | Static rules from identified sources |
| `not_found_in_scope` | `24` | Fields not recorded in the examined original cases |

These findings are not celestial objects, additional measurements or evidence of real historical execution.
Missing fields stay missing; complete coverage does not fill absent data.
A default found in code still does not prove which argument was used.
This outcome establishes no stationarity, valid covariance or instrumental precision.

**Public real status: reading blocked.** The identity check returns code `2` before production of the recovery report.
No real recovery result is therefore announced.
The error and sources remain retained without a fix or retry after selection.
New real details stay private; this guide does not reproduce them.

The S32 outcome remains unchanged; the S33 workflow also retains its own stop.
Historical decisions, thresholds and results remain unchanged; no reference is readmitted or qualified.
No FITS, image path, USB or new fit calculation is used in this reading.
A separate step must plan examination of the identity check before continuing.


## 103. Distinguish the measurement and its recipe

[French source](../IDENTIFIANTS-HISTORIQUES-T1.md).

**Goal.** Recover original results and historical rules without rerunning calculations or opening an image.
This guide accompanies `0.17.0-alpha.38`, equivalent to package version `0.17.0a38`.
The [S34 plan](../../ROADMAP.en.md#t1-s2d-34--distinguish-measurement-key-and-recipe-identifier) fixes scope before code.
**Status: fictional reading completed; real reading stopped because free memory was insufficient.** The outcome remains partial.

This workflow targets beginners aged 10 and older with support.
This goal differs from the early-secondary reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages without a global conformity claim.

## 1. Distinguish formats and three kinds of evidence

A format describes fields expected in a document.
A schema gives the exact name of that format here.
A fictional receipt describes an exercise; a real report retains calculation results from local copies.
The reader distinguishes these documents without rewriting their content.

| Declared kind | Expected native schema | Scope |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Fictional exercise only |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Local real report, within the limits of its records |

Each kind requires its own schema; a crossed or unknown pair is refused.
Fields from the fictional receipt never become evidence of real historical execution.
The [S32 stop](RETROUVER-CALCUL-ORIGINAL-T1.md) remains retained without a fix or retry of that old reader.
The [S33 real stop](HISTORIQUES-NATIFS-T1.md) also remains retained.
This guide describes a separate reader, prepared after publication of its own plan.

### Recognize the evidence kinds

A report is a document retained by the program after its calculation.
Source is the text describing the program; reading it does not mean running it.
A notebook can record a result; a plan can describe a rule.
The plan alone does not prove which setting was used.

| Category | What the reader can state |
|---|---|
| `execution_recorded` | A value is recorded in the identified original case |
| `historical_code_rule` | A rule or default occurs in an identified historical source |
| `not_found_in_scope` | Information was not found in the documents actually examined |

A default is the setting planned when no other argument is supplied.
It does not prove which argument was actually used during calculation.
Information not found is not declared absent from every archive.
Each finding retains its reason and scope, which limits what it supports.

![Conceptual diagram: distinct measurement keys, shared recipe and selection by explicit identity](../images/identifiants-historiques-t1.svg)

**Read without the image.** The first block distinguishes two measurement keys.
The second shows a shared recipe, retained as metadata.
The third recalls the four parts of the selected identity.
The fourth retains documents and hashes; the last distinguishes the three evidence kinds.
The reader follows only declared links between documents.
Recorded evidence cites its JSON and field; a rule cites an identified source and its lines.
A missing finding retains its scope instead of becoming a favorable assumption.
The drawing shows the reading contract, not an application capture or astronomical result.

## 2. Distinguish the measurement label and the recipe

Two cakes can follow the same recipe.
Their labels distinguish the cakes; the recipe name only explains how they are prepared.
In this fictional example, `mesure-A` and `mesure-B` can share `recette-commune`.
This analogy explains identifiers; it does not represent a calculation result.

A key is the name that locates an entry in a document.
In `profiles`, the key distinguishes the measurement.
The `profile_id` field identifies its recipe; several measurements can share this recipe.
This field is metadata: information describing the result without selecting its identity.

The reader selects exactly the epoch, declared key, group and `primary` case.
It does not select a measurement with `profile_id` or by the closeness of its numbers.
If `profile_id` exists, its value must be a nonempty text string.
A space alone remains a nonempty string; it never becomes a measurement key.
The original report retains its exact bytes without normalization or rewriting.
If this field is missing, no value is invented.
A shared recipe does not remove refusal of ambiguous measurement matches.

### Follow the retained links

Lineage links a result to its parent documents.
A path identifies the file; a SHA-256 hash identifies its bytes.
A JSON pointer locates a field inside the document.
Source lines locate the rule in Python text.

The S24 protocol retains a `source_manifest.history` link with path and hash.
Recovery follows that parent report and other explicitly declared JSON links.
Epoch, label, group and `primary` case identifiers locate the references.
The reader never chooses a measurement because its numbers look close.
If multiple cases match, it refuses ambiguity instead of choosing a favorable result.

Extracted values are compared with their own original record.
Status, stopping message, parameters and counts remain those of the document.
Missing tolerances, bounds or indicators are not invented.
A later fixed-centre diagnostic does not replace the full original diagnostic.

## 3. Read the historical rule without running the engine

A snapshot is an exact copy of one file version.
The index lists authorized snapshots, their original paths and hashes.
The preparer uses only Python paths and hashes declared in lineage.
It can consult local Git objects to recover the exact bytes.
Git retains project versions here; this preparation downloads no source.
The Git search examines at most `512` local versions per declared path.
The log states what was examined; out-of-scope links are recorded without inspecting their locations.
A different current source does not silently replace the requested version.
A version not found remains reported with its reason.

The analysis reader reads snapshots as text and as a syntax structure called an AST.
It starts no historical module, Git, child process, `exec` or `eval`.
It seeks `centre_uncertainty_exceeded`, the historical refusal reason linked to centre uncertainty.
It retains rules, constants, defaults and explicit arguments present in the identified text.
An unresolved expression remains limited to what the text shows; no rule runs to complete it.
The threshold is never inferred from the four measurement values.

A recorded success or recovered rule proves neither stationarity, valid covariance nor instrumental precision.
Stationarity means zero local slope here; no gradient is calculated to establish it.
A covariance is a table of linked variations; no matrix is reconstructed or inverted.
Historical decisions, parameters and thresholds remain unchanged.

## 4. Repeat the reading on the retained fictional workshop

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6`, its standard library and local Git for preparation.
The Python `3.12` minimum does not replace this exact recipe; no other version is presumed compatible.
Analysis does not need Git to read the prepared index.

The [fictional S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) and all its parent documents must already exist.
Retain their paths and hashes without rerunning a historical calculation command.
If a workshop is missing, follow its guide in a separate copy of its version and environment.
The new preparer and reader remain those of the current version.

The base contains the workshop on C:; by default, it is the current repository root.
`GAR_BENCHMARK_BASE` identifies this base; new outputs stay under `local/`.
For another retained C: copy, replace the `$baseAtelier` definition with its absolute path.
Choose two fresh directories without symbolic links, reparse points, USB or D:.
These links can redirect to other locations.
Reading stays limited to declared references; no disk or image directory is scanned.

Have a supporting person monitor the actual process before starting.
Commands alone do not measure all resources.
Keep at most `600` seconds, peak memory below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a size unit.
At the first incident, retain the reason without editing or retrying the recipe to obtain success.

**Separate workflow.** This recipe uses the S34 reader without changing historical logs.
Preparation retains the S32 contract; its outputs are fresh.
The checks below describe expected outputs; the final outcome gives the results actually obtained.

1. Set the retained fictional protocol and new outputs.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/identifiants-historiques-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/identifiants-historiques-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol and parents remain accessible; preparation and result directories do not yet exist.

2. Prepare the index of declared historical sources only.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The directory contains `index.json`, available snapshots under `snapshots/` and the `preparation.json` log.
The index uses `gar-original-fit-source-index-1` and retains the protocol history link.
Each entry retains `original_path`, `sha256`, `snapshot_path`, `status` and `reason`.
An available source must match the declared hash exactly.
A source not found does not receive a different current copy.
This preparation may read local Git; it runs no historical source.

3. Read the original reports and indexed sources.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v3.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `recovery.json` and bilingual `report.md` if reading completes.
Code `0` describes verified complete coverage, which may contain information not found.
Code `2` signals invalid, inconsistent or ambiguous evidence; retain its message.
Refusal can precede directory creation.

4. Read the retained counts.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-original-fit-evidence-recovery-v3-1`; four references are sought by their explicit identity.
Exact matches and reasons for absence remain distinct.

5. Read the evidence and its limits.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Each finding cites its origin; recorded results, static rules and information not found remain separate.
Recovered code does not become proof of options actually used.

## 5. Troubleshoot without reconstructing evidence

| Symptom | Action and checkable result |
|---|---|
| Several measurements share a recipe | Keep their keys distinct; check explicit identity |
| `profile_id` is missing | Retain absence; do not invent a recipe |
| `profile_id` is empty or has an invalid type | Retain refusal of invalid metadata |
| Kind and schema differ | Retain refusal; do not convert the report |
| A hash differs | Retain refusal; do not replace the source |
| A historical Python file is missing | Retain the scoped non-recovery reason |
| Multiple cases match | Retain ambiguity; do not choose by numbers |
| An original field is missing | Retain absence; do not copy a later diagnostic |
| A function default exists | Read it as a static rule without automatic proof of the actual call |
| A threshold seems inferable | Recover its explicit source; do not estimate it from results |

**Small check.** A rule in a plan is not a log of what actually happened.
The [S31 outcome](AUDITER-INCERTITUDES-T1.md) retains its limits; this reading readmits no measurement.
New real reports and details stay private; only generic status may be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.md) retains its three plausible, unconfirmed and unchanged known-satellite associations.
This work creates no candidate and starts no search or new image experiment.
The command remains experimental outside `gar`; the DITA manual retains its scope.

## 6. Partial outcome of 30 December 2026

**Fictional reading completed.** The clean copy passes `63` tests; the selected reading returns code `0`.
Sources published at commit `b90c5cd` remain frozen during this reading.
The `4` cases exactly match the retained references; the `14` snapshots match the declared hashes.
A separate internal review checks this fictional result; it does not constitute independent scientific validation.

| Category | Fictional finding count | Meaning |
|---|---|---|
| `execution_recorded` | `99` | Fields retained in the exercise documents |
| `historical_code_rule` | `165` | Static rules from identified sources |
| `not_found_in_scope` | `24` | Fields not recorded in the examined original cases |

These findings are not celestial objects, additional measurements or evidence of real historical execution.
Missing fields stay missing; complete coverage does not fill absent data.
A default found in code still does not prove which argument was used.
This outcome establishes no stationarity, valid covariance or instrumental precision.

**Public real status: stopped because free memory was insufficient.** The monitor stops the process before a complete recovery report.
The required reserve remains above `1` GiB of free RAM; it is not lowered to complete the workflow.
The retained code `1` comes from the resource monitor.
Guards are checks that monitor authorized operations.
The final guard receipt is missing because the process was stopped.
The internal stages reached remain unknown; this stop does not provide a complete attestation that guards were respected.
The record cannot attribute the memory decrease to the reader alone.
No complete real recovery result is therefore announced.
The source and stopping trace remain retained without a fix or retry after selection.
New real details stay private; this guide does not reproduce them.

S32 and S33 outcomes and stops remain unchanged; the S34 workflow also retains its own stop.
Historical decisions, thresholds and results remain unchanged; no reference is readmitted or qualified.
The reading contract excludes FITS, image paths, USB and new fits.
A separate resumption must check resources before any new selected reading.


## 104. Read documents with less memory

[French source](../LECTURE-MEMOIRE-T1.md).

**Goal.** Recover original results and historical rules without rerunning calculations or opening an image.
This guide accompanies `0.17.0-alpha.39`, equivalent to package version `0.17.0a39`.
The [S35 plan](../../ROADMAP.en.md#t1-s2d-35--read-one-historical-document-at-a-time) fixes scope before code.
**Status: fictional and real readings completed and reviewed.** Reading results create no candidate.

This workflow targets beginners aged 10 and older with support.
This goal differs from the early-secondary reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages without a global conformity claim.

## 1. Distinguish formats and three kinds of evidence

A format describes fields expected in a document.
A schema gives the exact name of that format here.
A fictional receipt describes an exercise; a real report retains calculation results from local copies.
The reader distinguishes these documents without rewriting their content.

| Declared kind | Expected native schema | Scope |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Fictional exercise only |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Local real report, within the limits of its records |

Each kind requires its own schema; a crossed or unknown pair is refused.
Fields from the fictional receipt never become evidence of real historical execution.
The [S32 stop](RETROUVER-CALCUL-ORIGINAL-T1.md) remains retained without a fix or retry of that old reader.
The [S33 real stop](HISTORIQUES-NATIFS-T1.md) and [S34 memory stop](IDENTIFIANTS-HISTORIQUES-T1.md) also remain retained.
This guide describes a separate reader, prepared after publication of its own plan.

### Recognize the evidence kinds

A report is a document retained by the program after its calculation.
Source is the text describing the program; reading it does not mean running it.
A notebook can record a result; a plan can describe a rule.
The plan alone does not prove which setting was used.

| Category | What the reader can state |
|---|---|
| `execution_recorded` | A value is recorded in the identified original case |
| `historical_code_rule` | A rule or default occurs in an identified historical source |
| `not_found_in_scope` | Information was not found in the documents actually examined |

A default is the setting planned when no other argument is supplied.
It does not prove which argument was actually used during calculation.
Information not found is not declared absent from every archive.
Each finding retains its reason and scope, which limits what it supports.

![Conceptual diagram: link-card stack, one-document reading and memory limits](../images/lecture-memoire-t1.svg)

**Read without the image.** The first block replaces a pile of open documents with link cards.
The second opens one document and extracts links before releasing its content.
The third recalls that the parser retains one entire document.
The fourth separates Python allocations from Windows monitoring; the last retains the three evidence kinds.
Documents remain identified by hash; historical engines are not executed.
The drawing shows the reading contract, not an application capture or astronomical result.

## 2. Open one book at a time

JSON is a text format that organizes data into fields.

Imagine a table where every book stays open at once.
The table fills up, even when you read only one page.
Another method keeps a stack of cards stating which books to open next.
Each card describes a link; it does not contain the whole book.
This analogy represents JSON documents without showing an image of the sky.

The reader retains declared document paths and hashes in compact descriptions.
It opens one linked document, extracts its links and source declarations, then releases its content.
It also releases initial reports after extracting the four cases and useful descriptions.
A stack of link descriptions thus replaces the stack of complete documents.
Original documents and selection criteria remain unchanged.
The last added block of links is examined first.
During extraction, an invalid link can be refused earlier than in v3.
This difference concerns check order; equivalence of valid results must be verified before selection.

The parser turns JSON text into data the program can read.
The standard parser still retains one entire document in memory.
The largest file therefore remains a limit; the final report and descriptions also occupy memory.
This method does not guarantee constant memory for every JSON file.
Hash calculation reads blocks without adding a complete raw copy of the JSON.
The hash is checked again after reading.

### Measure two different things

An allocation is memory space reserved by Python.
The peak is the largest amount of memory measured during the test.
The fictional benchmark compares Python allocations of readers v3 and v4 with `tracemalloc`.
Its target is a v4 peak at most `65` % of the v3 peak, to check before selection.
The v3 reader runs only as a comparison on small fictional data.
Expected results must remain identical except for the output schema and new reader hash.

A process is a program that is running.
RAM is the computer’s working memory.
Process memory and free Windows RAM are monitored separately.
A measured Python allocation does not guarantee that the free-RAM reserve holds during the actual workflow.
An insufficient initial reserve prevents launch.
A sufficient initial reserve does not guarantee the whole run.
Budgets are not lowered to obtain success.
If the process is stopped, a missing final receipt stays explicitly missing.

### Keep the correct identity

The key in `profiles` selects the measurement with its epoch, group and `primary` case.
The `profile_id` field describes the recipe; it never replaces the measurement key.
The [identifier guide](IDENTIFIANTS-HISTORIQUES-T1.md) explains present, missing and invalid metadata.
Ambiguities, different hashes, repeated keys and nonfinite numbers remain refused.
A nonfinite number, such as infinity, does not represent an ordinary usable measurement here.

### Follow the retained links

Lineage links a result to its parent documents.
A path identifies the file; a SHA-256 hash identifies its bytes.
A JSON pointer locates a field inside the document.
Source lines locate the rule in Python text.

The S24 protocol retains a `source_manifest.history` link with path and hash.
Recovery follows that parent report and other explicitly declared JSON links.
Epoch, label, group and `primary` case identifiers locate the references.
The reader never chooses a measurement because its numbers look close.
If multiple cases match, it refuses ambiguity instead of choosing a favorable result.

Extracted values are compared with their own original record.
Status, stopping message, parameters and counts remain those of the document.
Missing tolerances, bounds or indicators are not invented.
A later fixed-centre diagnostic does not replace the full original diagnostic.

## 3. Read the historical rule without running the engine

A snapshot is an exact copy of one file version.
The index lists authorized snapshots, their original paths and hashes.
The preparer uses only Python paths and hashes declared in lineage.
It can consult local Git objects to recover the exact bytes.
Git retains project versions here; this preparation downloads no source.
The Git search examines at most `512` local versions per declared path.
The log states what was examined; out-of-scope links are recorded without inspecting their locations.
A different current source does not silently replace the requested version.
A version not found remains reported with its reason.

The analysis reader reads snapshots as text and as a syntax structure called an AST.
It starts no historical module, Git, child process, `exec` or `eval`.
It seeks `centre_uncertainty_exceeded`, the historical refusal reason linked to centre uncertainty.
It retains rules, constants, defaults and explicit arguments present in the identified text.
An unresolved expression remains limited to what the text shows; no rule runs to complete it.
The threshold is never inferred from the four measurement values.

A recorded success or recovered rule proves neither stationarity, valid covariance nor instrumental precision.
Stationarity means zero local slope here; no gradient is calculated to establish it.
A covariance is a table of linked variations; no matrix is reconstructed or inverted.
Historical decisions, parameters and thresholds remain unchanged.

## 4. Repeat the reading on the retained fictional workshop

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6`, its standard library and local Git for preparation.
The Python `3.12` minimum does not replace this exact recipe; no other version is presumed compatible.
Analysis does not need Git to read the prepared index.

The [fictional S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) and all its parent documents must already exist.
Retain their paths and hashes without rerunning a historical calculation command.
If a workshop is missing, follow its guide in a separate copy of its version and environment.
The new preparer and reader remain those of the current version.

The base contains the workshop on C:; by default, it is the current repository root.
`GAR_BENCHMARK_BASE` identifies this base; new outputs stay under `local/`.
For another retained C: copy, replace the `$baseAtelier` definition with its absolute path.
Choose two fresh directories without symbolic links, reparse points, USB or D:.
These links can redirect to other locations.
Reading stays limited to declared references; no disk or image directory is scanned.

Have a supporting person monitor the actual process before starting.
Commands alone do not measure all resources.
Keep at most `600` seconds, peak memory below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a size unit.
At the first incident, retain the reason without editing or retrying the recipe to obtain success.

**Separate workflow.** This recipe uses the S35 reader without changing historical logs.
Preparation retains the S32 contract; its outputs are fresh.
The checks below describe expected outputs; the final outcome gives the results actually obtained.

1. Set the retained fictional protocol and new outputs.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/lecture-memoire-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/lecture-memoire-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol and parents remain accessible; preparation and result directories do not yet exist.

2. Prepare the index of declared historical sources only.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The directory contains `index.json`, available snapshots under `snapshots/` and the `preparation.json` log.
The index uses `gar-original-fit-source-index-1` and retains the protocol history link.
Each entry retains `original_path`, `sha256`, `snapshot_path`, `status` and `reason`.
An available source must match the declared hash exactly.
A source not found does not receive a different current copy.
This preparation may read local Git; it runs no historical source.

3. Read the original reports and indexed sources.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v4.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `recovery.json` and bilingual `report.md` if reading completes.
Code `0` describes verified complete coverage, which may contain information not found.
Code `2` signals invalid, inconsistent or ambiguous evidence; retain its message.
Refusal can precede directory creation.

4. Read the retained counts.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-original-fit-evidence-recovery-v4-1`; four references are sought by their explicit identity.
Exact matches and reasons for absence remain distinct.

5. Read the evidence and its limits.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Each finding cites its origin; recorded results, static rules and information not found remain separate.
Recovered code does not become proof of options actually used.

## 5. Troubleshoot without reconstructing evidence

| Symptom | Action and checkable result |
|---|---|
| Free RAM is insufficient before launch | Retain the block; keep the required reserve |
| The process is stopped | Retain its trace and report any missing final receipt |
| The Python peak decreases | Check the process and free Windows RAM separately |
| Several measurements share a recipe | Keep their keys distinct; check explicit identity |
| `profile_id` is missing | Retain absence; do not invent a recipe |
| `profile_id` is empty or has an invalid type | Retain refusal of invalid metadata |
| Kind and schema differ | Retain refusal; do not convert the report |
| A hash differs | Retain refusal; do not replace the source |
| A historical Python file is missing | Retain the scoped non-recovery reason |
| Multiple cases match | Retain ambiguity; do not choose by numbers |
| An original field is missing | Retain absence; do not copy a later diagnostic |
| A function default exists | Read it as a static rule without automatic proof of the actual call |
| A threshold seems inferable | Recover its explicit source; do not estimate it from results |

**Small check.** A rule in a plan is not a log of what actually happened.
The [S31 outcome](AUDITER-INCERTITUDES-T1.md) retains its limits; this reading readmits no measurement.
New real reports and details stay private; only generic status may be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.md) retains three plausible associations with known satellites: KUIPER-00116, STARLINK-1301 and CENTISPACE-1 S13.
These associations remain unconfirmed; weak trace `S04-01` remains unidentified.
This historical reading recovers evidence from documents; it does not search images for new objects.
It creates no additional candidate, identification or discovery.
The command remains experimental outside `gar`; the DITA manual retains its scope.

## 6. Outcome of 30 December 2026

**Fictional reading completed.** The clean copy passes `88` tests; the selected reading returns code `0`.
Sources published at commit `5f205c6` remain frozen during this reading.
The `4` cases exactly match the retained references; the `14` snapshots match the declared hashes.
A separate internal review checks this fictional result; it does not constitute independent scientific validation.

| Category | Fictional finding count | Meaning |
|---|---|---|
| `execution_recorded` | `99` | Fields retained in the exercise documents |
| `historical_code_rule` | `165` | Static rules from identified sources |
| `not_found_in_scope` | `24` | Fields not recorded in the examined original cases |

These findings are not celestial objects, additional measurements or evidence of real historical execution.
Missing fields stay missing; complete coverage does not fill absent data.
Equivalence tests pass on the examined fictional data, except for the output schema and reader hash.

### Fictional memory benchmark result

The benchmark measures the same structure of linked fictional documents with `tracemalloc`.
The unit `B` means byte; these values describe Python allocations.

| Reader | Peak Python allocations |
|---|---:|
| v3 | `7468174` B |
| v4 | `2213397` B |

The v4 peak is about `29.64` % of the v3 peak; the maximum `65` % target is met on this benchmark.
This proportion does not describe total Windows memory or a guaranteed gain on every real document.
The parser retains one entire document; the largest JSON remains a limit.
Selected-process monitoring stays separate from this fictional benchmark.

### General real status

**Real reading completed and reviewed.** A complete report and final guard receipt are available.
Guards are checks that monitor authorized operations.
The monitor records respected resources and no prohibited event; separate internal reviews pass.
Original reports and sources are recovered with their exact hashes.
For large linked documents without a cited value, the separate review checks hashes in blocks.
It does not recheck the meaning of their declaration pointers; the reader traversed those documents.
This outcome publishes general status only; new real details stay private.
Sources, outputs and evidence remain retained without a fix or retry after selection.

S32, S33 and S34 outcomes and stops remain unchanged.
Historical decisions, thresholds and results remain unchanged; no refused measurement is readmitted or qualified.
A static rule or recorded success does not prove valid covariance or options actually used.
Unrecorded execution options stay not found; static rules do not replace them.
This recovery establishes neither valid uncertainties nor a reached optimum.
This workflow recovers documents; it starts no archive search or new search for objects in images.
The three plausible journal associations remain unconfirmed; no new discovery is established.


## 105. Close the diagnosis, then test the local comet

[French source](../CLORE-DIAGNOSTIC-ESSAYER-COMETE.md).

**Goal.** Finish examining the two refused measurements, then try automatic search on eight preselected local copies.
This workflow delivers a closure sheet and a visible result, including possible refusals.
It accompanies `0.17.0-alpha.40`, equivalent to package version `0.17.0a40`.
The [S36 plan](../../ROADMAP.en.md#t1-s2d-36--close-the-two-refusals-then-test-the-local-comet) precedes code.
**Status: accounting diagnosis closed; real trial completed with point and diffuse searches unavailable.** Raw views are retained.

The tutorial targets beginners aged 10 and older with support.
This goal is not a verified school level or a child trial.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) guide both versions without a global conformity claim.

## 1. Understand the two parts

Imagine a calculation written in a notebook, then eight photos to examine.
Checking the notebook addition does not show that the photo represents the expected object.
We first finish that check, then keep it separate from the image trial.

| Part | Expected result | Limit |
|---|---|---|
| A — Closure | Sheet of four retained cases: two refusals and two accepted controls | Arithmetic consistency without uncertainty validation |
| B — Local trial | Automatic proposals, comparison after search, sheet and GIF or explained refusal | Exploratory trial without discovery or confirmed identification |

A **frame** is an image taken during an exposure.
An **epoch** means one of the eight selected frames here.
A **native pixel** is a cell of the original image before enlargement or display registration.
A **SHA-256 hash** identifies file bytes to check integrity.
**Registration** places stars from several images in the same coordinate system.

![Entirely fictional diagram: four-case closure, eight copies, search without a supplied region and visible result with its limits](../images/diagnostic-comete-t1.svg)

**Read without the image.** The first block completes the four-case arithmetic check.
The second retains eight hash-identified local copies.
The third seeks points, diffuse shapes and streaks without receiving the expected region.
The fourth compares saved proposals with that region.
The last retains views and their strict, weak or refused status.
The drawing describes the method; it represents no screenshot, real photo or obtained result.

## 2. Prepare the workshop

Follow the [installation guide](../../INSTALL.en.md) and open PowerShell at this project copy’s root.
The commands below create only fictional data in fresh directories under `local/`.
`GAR_BENCHMARK_BASE` sets the base to the current project copy.
This directory keeps trials and evidence outside GitHub.
Scripts remain experimental; they are not `gar` subcommands.

Keep past trials, engines, thresholds and parameters unchanged.
The real workflow uses only the eight already designated T1 copies, without USB, another FITS or astronomical query.
These frames differ from the eight frames of the [earlier positive control](CONTROLE-POSITIF-REEL.md).
Its Horizons reference is not substituted for these new epochs; its configuration and rate refusals remain retained.
The previously refused PRF profile is not readmitted by this workflow.

Have the actual process resources monitored before launch, then during execution.
The budget remains `600` seconds, peak memory below `4` GiB and more than `1` GiB of free RAM.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
Drive C: retains more than `3` GiB free, with a `512` MiB provision for outputs.
`float64` means a numeric format occupying eight bytes per value here.
The estimate for all eight `float64` planes remains at most `256` MiB before pixels.
Links that redirect elsewhere are refused; no source archive is scanned.
An insufficient or unknown resource remains a refusal without lowering the reserve.
If the process is stopped, retain partial products and report any missing final receipt.

## 3. Part A — finish checking the notebook

**Covariance** is a table describing linked variations between parameters.
The centre block is its small part for the two centre coordinates.
This stage rereads the retained table; it calculates no new covariance.
It checks dimensions, finite values, matching blocks and retained symmetry.
Dimensions give the number of rows and columns.
A finite value represents an ordinary number without infinite or undefined values.
A symmetric table has the same numbers on each side of its diagonal.

A scalar is one number here, the recorded centre error.
The lower triangle contains the diagonal and cells below it.
The error-scalar formula follows this lower triangle, as the historical routine does.
It does not silently fix an inconsistent table.
The accounting comparison retains relative tolerance `1e-10` and absolute tolerance `1e-12`.
These tolerances check numerical agreement; they change no scientific threshold.
The sourced historical rule remains `error > .5` and each original decision stays retained.

No new profile, fit, Jacobian, gradient, inversion or stopping diagnostic is calculated.
A Jacobian describes model changes with its parameters here; we do not reconstruct it.
Unrecorded execution options stay not found.
A static rule describes code; it does not prove options actually used.

1. Create the fictional closure notebook.

```powershell
$ErrorActionPreference = 'Stop'
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --make-demo local/demo-cloture-t1
$LASTEXITCODE
```

**Expected result.** Code is `0` and `local/demo-cloture-t1/plan.json` exists.
Cases are invented; they contain no new real measurement.

2. Check fictional case consistency.

```powershell
$planCloture = 'local/demo-cloture-t1/plan.json'
$shaCloture = (Get-FileHash $planCloture -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --plan $planCloture --expected-plan-sha $shaCloture --output local/demo-cloture-t1-resultat
$LASTEXITCODE
```

**Expected result.** The fresh output contains `closure.json` and bilingual `report.md`.
The schema is `gar-stellar-diagnosis-closure-1`.
Code `0` indicates complete delivery; it can retain scientific refusals.
Code `2` signals an error, incomplete output or integrity problem.

## 4. Part B — search before comparing

The engine receives only pixels, identifiers and declared seconds between frames.
It receives no target name, expected region, ephemeris or target header.
An **ephemeris** is a table of predicted positions for selected dates.
Proposals are saved before comparison with the already known region.
Since the data were already seen, this trial remains exploratory; it is not blind validation.

The existing engine searches for moving points, diffuse shapes and streaks.
A streak can also come from an aircraft, another satellite or an artifact.
Image addition after shifting, called *shift-and-stack*, remains disabled.
Parameters are fixed before the trial; no threshold or profile is adapted to the result.

Exploratory mode retains strict criteria and its existing weak branch.
Weak registration becomes neither a passed strict control nor demonstrated absolute precision.
Historical T1-S1 strict refusals remain unchanged.
An unavailable profile never becomes a completed search with zero proposals.

3. Create the eight fictional images.

```powershell
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --make-demo local/demo-comete-t1
$LASTEXITCODE
```

**Expected result.** Code is `0` and `local/demo-comete-t1/plan.json` exists.
The factory creates eight fictional `512×512` FITS frames with `48` stars and an invented diffuse shape.
`truth.json` retains answers separately; the engine does not read this file.
No personal image or external reference is used in this factory.

4. Run the fictional trial with its identified plan.

```powershell
$planComete = 'local/demo-comete-t1/plan.json'
$shaComete = (Get-FileHash $planComete -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --plan $planComete --expected-plan-sha $shaComete --output local/demo-comete-t1-resultat
$LASTEXITCODE
```

**Expected result.** Output contains `trial.json`, `blind-result.json`, `region-comparison.json` and `report.md`.
The main report schema is `gar-local-comet-trial-1`.
`blind-result.json` retains proposals before comparison; its name does not make already seen data blind.
Code `0` indicates complete delivery, even with scientific refusals; code `2` signals an error or incomplete output.

### Understand comparison after search

The historical region of the first frame retains a radius of `160` native pixels.
The fictional exercise uses its own `40`-pixel radius without replacing this historical region.
The real plan requires `post_search_region_source`, the link and hash of the historical document describing its region.
This evidence must match the first selected copy; it supplies no target to the engine.
The fictional exercise can omit this real evidence.
The region only compares proposals after saving; it is not supplied to the detector.
If a track includes this frame, comparison uses its native centre.
Otherwise, a calculated position at the initial time is an extrapolation: a prediction outside the available measurements.
This prediction does not become an actually measured position in the first frame.

A compatible region can contain several proposals, an artifact or a confused match.
Compatibility confirms no identity, qualified natural recovery or new discovery.
One region does not provide eight independent true positions.
Times remain declared; no angular speed, UTC qualification or absolute astrometry is inferred.

## 5. Read both sheets and the visible result

5. Read the closure sheet.

```powershell
Get-Content local/demo-cloture-t1-resultat/report.md
```

**Check.** Distinguish established, consistent, not found and not demonstrated.
A consistent calculation proves neither valid covariance, reached optimum nor a physical cause of refusal.
An optimum is a point where the model finds no further local improvement under its conditions here.

6. Read the trial outcome.

```powershell
Get-Content local/demo-comete-t1-resultat/report.md
```

**Check.** Retain unavailable profiles, proposals outside the region, ambiguities and reached limits.
No interesting candidate is guaranteed.

7. Open `raw-montage.png` in the fresh fictional output.

**Check.** All eight raw epochs remain represented, even if registration is refused.
The `raw.gif` animation presents the same views at an artificial cadence of `700` milliseconds.
The fixed sheet remains available without animation.

![Sheet of eight entirely fictional images: invented stars and a diffuse shape shifted between epochs](../images/comete-fictive-s36.png)

**Entirely fictional example.** The eight panels come from the S36 factory, without a Seestar photo or identified star in the sky.
The PNG is an exact copy of `raw-montage.png`, without editing.
**Read without the image.** Four rows of two views show epochs `0` to `7` in reading order.
The larger diffuse shape moves slightly right and down; fine points remain fixed in this factory.
This change is invented; its visibility does not measure performance on your photos.

Files `aligned-montage.png` and `aligned.gif` exist only if all models permit this display.
Their strict or weak status stays visible; a refused model is not replaced by forced alignment.
Each frame uses its `5` and `99.5` percentiles for display.
A percentile is a limit calculated from the rank of sorted values.
This contrast varies per frame for readability; it does not measure physical brightness variation.
Renders do not change pixels supplied to the engine.

| Symptom | Action and checkable result |
|---|---|
| Changed copy or different hash | Retain refusal; do not replace the expected hash |
| Inconsistent table | Retain the error; do not repair values |
| Weak registration | Read its limitation; do not label it strict |
| Refused registration | Retain raw views and reason |
| Unavailable profile | Retain this state; do not announce zero detections |
| Multiple proposals inside the region | Retain ambiguity; do not choose a favorable identity |
| Insufficient resource | Retain the trace and any missing final receipt |

New real reports and media stay private under `local/`; public illustrations are fictional.
The [journal](../../JOURNAL-CANDIDATS.md) retains three plausible unconfirmed known-satellite associations and its weak unidentified trace.
A comet trial does not turn these past hypotheses into discoveries.
The [S35 outcome](LECTURE-MEMOIRE-T1.md) retains its evidence; this chapter does not repeat its document recovery.

## 6. Outcome of 30 December 2026

**Software checks completed.** The clean copy passes `55` tests; both fictional workflows finish with code `0`.
Sources published at commit `ccb0b3a` stay frozen during trials.
Separate internal reviews pass; they do not constitute independent scientific validation.

### Verified fictional results

| Check | Retained result |
|---|---|
| Closure | `4` consistent cases: `2` original refusals and `2` original admissions retained |
| Search proposals | `50` proposals saved before comparison |
| Region comparison | `20` compatible proposals, with ambiguity retained |
| Comparison with separate answers | At least `1` track covers the `8` centres with maximum deviation of `3` pixels |
| Media | `4` files: raw and registered sheets, raw and registered GIFs |

Fictional answers are compared after proposals are frozen; they are not supplied to the engine.
Fictional GIFs retain `8` views at `700` milliseconds each.
Multiple compatibilities are not resolved to announce a favorable identity.
These results describe the invented exercise; they do not prove performance on real photos.
The public sheet above is the unchanged copy of the fictional result, without a personal image.

### Real closure: accounting diagnosis closed

Retained numbers agree with their historical rule; original decisions and refusals stay retained.
This accounting check finishes the planned diagnosis without a new fit.
Unrecorded execution options stay not found.
Uncertainty validity, optimum and physical cause remain not demonstrated.
The closure report and detailed evidence stay private.

### Real trial: completed, with searches unavailable

The technical trial is completed and reviewed; the search result remains partial.
Point and diffuse-shape searches are unavailable because no registration models were admitted by their controls.
These profiles therefore did not evaluate their ability to recover the comet on this set.
This unavailability proves neither object absence nor failed recovery after an executed search.

Raw views are retained for local inspection; registered views remain unavailable.
No comet motion is measured or qualified by these views.
Integrity checks and guards pass; new real evidence and media stay private.
Separate internal reviews confirm delivery and its limits without confirmed astronomical identification.

Thresholds, parameters, engines and historical trials remain unchanged.
No tuning or new trial takes place after the result.
CP28, PRF and strict-control refusals remain retained.
No qualified natural recovery, new discovery or measurement readmission is announced.


## 106. Read the roadmap and choose the next step

[French source](../REVISION-ROADMAP.md).

**Goal.** Find current status, understand the evidence and locate the project’s next step.
The R37 revision organizes documentation; it starts no scientific trial.
It accompanies `0.17.0-alpha.41`, equivalent to package version `0.17.0a41`.
**Status: reorganization verified — R37 documentation delivery.** No new scientific result is announced.

This workflow targets beginners aged 10 and older with support.
This goal remains separate from a verified school level or a child trial.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable without a global conformity claim.

## 1. Choose the correct document

Imagine a journey with a map, notebook and decision list.
The map gives the next passage; the notebook retains paths already tried.
The list explains why a task changes status.
These documents complement each other without confusing a trial with scientific success.

| Reader’s need | Document | What it retains |
|---|---|---|
| Know where to go next | [Active roadmap](../../ROADMAP.en.md) | Current status, priorities, milestones and dependencies |
| Find a past plan | [Plan history](../../ROADMAP-HISTORY.en.md) | Text, order, dated outcomes and historical limits |
| Understand a corrected checkbox | [Task review register](../roadmap/TASK-REVIEW.en.md) | Decision, evidence, scope and possible replacement |

A **milestone** is a stage with a result the reader can check.
A **dependency** is a condition needed before another stage.
**Evidence** is a document or check supporting a statement within a defined scope.
**Scope** states what that evidence actually supports.

The register examines the `69` initially open checkboxes; it does not measure all project work.
Tasks do not all have the same size or difficulty.
Their number therefore gives no overall completion percentage.
The review records `30` completed tasks, `8` superseded tasks and `31` still open.
These open tasks comprise `24` partial, `1` blocked and `6` pending tasks.
These counts describe documentation review without new scientific trials.

## 2. Separate task status and evidence level

A checkbox describes task delivery under its contract.
The contract states what was requested, with its conditions and limits.
Scientific qualification requires evidence for an intended use; it does not automatically follow from delivery.

| Task status | Plain meaning |
|---|---|
| Completed | The requested work is delivered with documented limits |
| Partial | Only part is delivered |
| Blocked | A condition prevents the planned work |
| Superseded | A new contract takes over; the old one is not declared executed |
| Pending | The work remains planned |
| To verify | Evidence is not yet sufficient to decide |

If the contract requested a result or explained refusal, complete delivery can retain scientific refusal.
If the contract required an unexecuted real trial, the task remains blocked.
A replaced task retains a link to its replacement.
Recovered historical evidence is not announced as a trial rerun today.

| Evidence level | What is established |
|---|---|
| Proposed | A stage is described; it has not yet run |
| Built | Code or a document exists |
| Tried on fictional data | The workflow is exercised with invented data |
| Tried on real copies | A trial uses local observations, with its states and refusals |
| Qualified for a defined use | That use’s criteria are met and their evidence is available |

These levels apply to a function and its domain without qualifying the whole application at once.
A present file does not prove its content was checked.
A completed real trial can retain an unavailable profile whose ability was not evaluated.
The [comet outcome](CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) shows this distinction.
Its accounting diagnosis is closed; point and diffuse searches remain unavailable because registration controls are insufficient.
This demonstrates neither comet absence nor qualified natural recovery.

## 3. Read a milestone’s six fields

The coordinator consulted the maintainer-provided private project guide on 30 December 2026.
This guide is neither redistributed nor changed; no private Drive link is published.
Its examples do not replace this project’s technical choices.
The software manual retains its DITA chain; the scientific article retains its use of LaTeX.

| Field | Question it answers |
|---|---|
| Objective | Which need should be met? |
| Deliverable | Which observable result must be provided? |
| Acceptance criterion | Which evidence will check that result? |
| Steps | Which actions are needed, and in what order? |
| Owner | Who prepares the work and answers for delivery? |
| Dependencies | Which conditions must be available before starting? |

Evidence level remains separate from these six fields.
The next milestones share proposed, not-executed status in the active roadmap.
A criterion is fixed before the trial; a difficult result does not permit moving it afterward.
Historical thresholds are not changed by this documentation revision.

### Entirely fictional example

This card shows how to fill the fields; it describes no completed task.

| Field | Invented example |
|---|---|
| Objective | Make three fictional sheets findable from one page |
| Deliverable | An entry page linking to those three sheets |
| Acceptance criterion | All three links open the named sheet |
| Steps | Create sheets, add links, then open each link |
| Owner | A volunteer responsible for this fictional exercise |
| Dependencies | An authorized local working copy is available |

Evidence level for this example: proposed; no trial is announced.
Link presence and link checking are two different facts.
Evidence must state which files and links were actually opened.

## 4. Understand the proposed next steps

The identifiers below locate each milestone in the active roadmap.
They are not application commands.
This mission starts or authorizes none of their future trials; each scientific contract must follow its own planning.

![Conceptual diagram of proposed milestones: registration, comet, session, archive and identification; separate photometry and conditional exports](../images/roadmap-prochaines-etapes.svg)

**Read without the image.** The moving-object path starts with `REG-01`, then `COM-01`, `SESSION-01`, `SURVEY-01` and `ID-01`.
`ID-01` can start when candidates exist without waiting for the whole archive.
`PHOTO-01` retains a separate path for photometry and variable stars.
`EXPORT-01` depends on checked data, measurements and formats for each export.
Exports follow their own measurement and format conditions without requiring a confirmed satellite identity.
Documentation, accessibility, governance and distribution work accompanies these paths.
Arrows indicate proposed order and conditions; they prove no success or delivery date.

| Proposed milestone | Goal to prepare | Result to check in its future contract |
|---|---|---|
| `REG-01` | Obtain controlled registration for the sparse-star field | Models and independent controls with refusals retained |
| `COM-01` | Evaluate comet recovery on the selected copies | Measured search result and limits without confusing visibility and recovery |
| `SESSION-01` | Examine a complete eligible session | Frame and profile coverage with every unavailability explained |
| `SURVEY-01` | Extend archive search progressively | Traceable per-file outcome and batch resumption without hidden omission |
| `ID-01` | Examine possible identifications | Matches, ambiguities and timing or geometric assumptions retained |
| `PHOTO-01` | Prepare photometry and variable-star search | Checked measurements and light curves within a defined domain |
| `EXPORT-01` | Prepare MPC ADES, AAVSO WebObs and ALCDEF exports | Local files checked against identified formats without automatic submission |

**Photometry** measures brightness; a light curve describes how it changes with time.
A **variable star** changes brightness; searching for it differs from searching for a moving object.
**Astrometry** measures the positions of objects in the sky.
A **small body** means an asteroid or comet here, among other objects.

| Name used | Intended project use |
|---|---|
| MPC ADES | Target format for small-body positions |
| AAVSO WebObs | Target destination for variable-star observations |
| ALCDEF | Target format for asteroid light curves |

These names specify intended uses; they prove no produced or qualified export.
`EXPORT-01` must check applicable specifications, versions and conditions before development.
A proposal without a match remains unidentified; it does not automatically become a new object.

Documentation and bilingual work remain tracked, together with accessibility, code review, governance and distribution.
Governance organizes responsibilities; distribution prepares how to provide the software.
A present manual or PDF does not prove all its publication checks.
The [CLI manual guide](MANUEL-CLI.md) retains formats, completed checks and checks still open.
Check `MAN4-07` remains open for an observed click on a PDF internal link.
This reorganization implies no general conformity, complete localization or qualified distribution.

## 5. Check a task before changing its checkbox

1. Find the task identifier in the register.

**Check.** Text and historical contract match the requested task.

2. Open the cited evidence.

**Check.** Evidence describes the deliverable and scope, including possible refusals or limits.
If detailed evidence is private, retain its public limitation; do not publish observations.

3. Compare delivery with the requested contract.

**Check.** A built document, fictional trial and real qualification remain distinct.
Partial or replaced work is not declared done under its historical contract.

4. Enter the decision and justification in the register.

**Check.** The correction retains evidence and its replacement link when one exists.

5. Update French and English together.

**Check.** Both languages retain the same identifiers, states, criteria and limits.

6. Have the change reviewed before publication.

**Check.** Links, checkboxes, evidence and limits agree.
A local commit does not prove GitHub was updated.

Procedure sentences target at most `20` words; explanations target `25` words.
Define terms, retain exact labels and describe useful figures.
The target remains WCAG 2.2 AA with reading criterion 3.1.5 AAA; these are not announced conformities.
Diátaxis separates learning, practical tasks, reference and explanation; troubleshooting starts from a symptom.
Beginner and accessibility checks must be tried and documented without inventing a trial.

## 6. Find an old link and troubleshoot

Historical anchors remain accessible from the active roadmap.
An **anchor** is a location within a page, often placed on a heading.
The retained location provides an explicit history link; it does not claim automatic browser redirection.
Root-level archives retain relative paths to historical documents.
Checkbox corrections are explained in the register without rewriting historical results.

| Symptom | Action and checkable result |
|---|---|
| A link opens a historical milestone | Follow its history link, then read current status |
| A checkbox looks old | Read its decision and evidence in the register |
| A trial is refused | Check whether the contract allowed documented refusal or required an unexecuted trial |
| A deliverable exists without evidence | Retain to-verify status according to available evidence |
| A translation differs | Correct both languages in the same change |
| A task changed method | Retain the replacement and new contract |
| Checkboxes make science appear ready | Return to each function’s evidence level and limits |

This revision reads no FITS, starts no scientific computation and changes no data, threshold or engine.
New observations and private evidence stay outside GitHub.
The [contribution guide](../../CONTRIBUTING.en.md) explains change preparation.

## 7. Reference and documentation outcome

*Guide-projets-open-source-FR-EN.docx*. (n.d.). [Private working guide provided by the maintainer, FR/EN editions]. Consulted on 30 December 2026.
Consulting the guide organizes the project; it is neither a scientific trial nor independent authority to execute actions.

**Documentation outcome verified.** The active roadmap, archives, register, guides and diagram are available in both languages.
Internal documentation review of decisions and evidence passes within this delivery’s scope.
It is neither external scientific validation nor a rerun of historical trials.

| Completed check | Retained result |
|---|---|
| Register | The `69` decisions are reviewed; delivered work and limits remain distinct |
| Links and historical anchors | Local checks pass in both languages |
| FR/EN agreement | Numbers, identifiers, states and workflows agree |
| Tutorial | Prefixes of the previous `105` chapters stay identical |
| Application sources | Sources retained; only version metadata changes |
| Diagram | Canonical SVG displayed at wide size in Chromium; wide and narrow replicas reviewed |

The actual SVG was not checked at narrow width.
The sentence-length heuristic passes; it does not measure school level or actual understanding.
The full accessibility audit and beginner trial remain open.
The interactive PDF link click required by `MAN4-07` also remains open.
Publication uses a pull request, with remote checks after integration by the coordinator.
This local review does not prove GitHub is already up to date.


## 107. Build registration, then check it

[French source](../RECALAGE-CONTROLE.md).

**Goal.** Build image placement with training stars, then check it with separate controls.
This REG-01 contract retains the six historical criteria and provides an explicit stop when conditions are insufficient.
It accompanies `0.17.0-alpha.42`, equivalent to package version `0.17.0a42`.
**Status: component delivered; real control blocked before fitting.** No new real registration or comet recovery success is announced.

This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level or a child trial.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable without a global conformity claim.
The [REG-01 plan of 1 January 2027](../../ROADMAP.en.md#reg-01--controlled-registration-contract-1-january-2027) precedes code.
The coordinator reread the private project guide on 1 January 2027.
No private Drive link or guide content is redistributed.

## 1. Understand the overlay and controls

Imagine two sheets carrying the same points.
One group helps rotate and move an overlay to align the sheets.
Another group then checks placement without moving the overlay to improve its own result.
If those controls fail, refusal is retained.

**Registration** places stars from two images in one coordinate system.
**Rigid registration** uses rotation and translation without stretching the overlay.
A **pair** associates two positions assumed to represent the same star in the source and reference images.
An **identifier** is a label distinguishing a declared star in each image.
**Training pairs** build the model; **control stars** check it afterward.
A **native pixel** is a cell of the original image before enlargement for viewing.

![Conceptual diagram: supplied pairs, disjoint training and controls, rigid model then checks and retained decision](../images/recalage-controle.svg)

**Read without the image.** Supplied pairs are checked before fitting, then separated into training and controls.
Only training builds rotation and translation.
The model and controls then enter the checks; no control returns to fitting.
The decision retains a controlled model or explained refusal.
Numbers state contract conditions, not a result measured on photos.
The drawing is conceptual, without a screenshot or observation data.

## 2. Read the contract before computation

| Field | REG-01 contract |
|---|---|
| Objective | Prevent placement without sufficient controls from being presented as usable |
| Deliverable | Separate module, fictional tests, reproducible example and outcome from retained reports |
| Acceptance criterion | Six criteria met, or explained stop before fitting when a necessary condition fails |
| Steps | Check pairs, separate roles, fit, check and retain the decision |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Supplied pairs with provenance and roles declared before computation |

The new module `src/gar/controlled_registration.py` does not detect stars or match them automatically.
It receives supplied pairs; their physical identity remains an assumption to check.
It does not manufacture positional truth from the model it evaluates.
Source and reference identifiers must be unique; training and controls share no declared star.

Distinct labels alone do not prove physical independence of stars or correct matching.
Pair provenance must explain how pairs were obtained.
A pair derived from the evaluated model does not become independent truth through a new label.
An image compared with itself provides no independent registration control.

Before fitting, positions must be finite and inside their two images.
A finite value is an ordinary number without infinite or undefined values.
Points needed for geometry must not all lie on one straight line.
Controls must be spread across the image; a small tight group does not control the whole field.
No control is removed after its result and no variant is chosen through its errors.

## 3. Retain the six historical criteria

A **residual** is the difference between associated positions after registration.
The **median** divides sorted differences into two equal groups.
The **P95** is a value that `95` % of differences do not exceed.
Distances remain in native pixels; they do not give absolute precision on the sky.
An association is counted if its difference stays within the historical `3`-pixel radius.
Residuals of all controls stay retained, including those outside this radius.
Counting does not remove bad controls from error calculations.

| Criterion | Retained limit |
|---|---|
| Training associations within the historical radius | At least `20` |
| Control associations within the historical radius | At least `10` |
| Median control residual | At most `0.75` native pixel |
| P95 control residual | At most `1.5` native pixels |
| Occupied cells in the `3×3` grid | At least `6` |
| Occupied quadrants | All `4` |

A `3×3` grid divides the image into nine cells.
Quadrants are its four large areas: upper left, upper right, lower left and lower right.
Coverage checks control distribution without replacing error checks.
Every criterion remains necessary; a small residual cannot compensate for missing controls.
Historical detectors, brightness thresholds, masks and engines remain unchanged.

### Why count before fitting?

The producer is the program recording the detection list.
A detection is a point reported by the detector without automatically confirmed star identity.
Disjoint groups require at least `20 + 10 = 30` distinct associations.
If the producer’s complete catalog contains fewer than `30` detections, that partition is impossible from its positions alone.
Reaching `30` guarantees neither correct matches, geometry nor acceptable errors.
This bound is a necessary condition, not model qualification.
The new contract retains group minima without imposing the historical split fraction.
Stopping before fitting does not mean a new model was calculated and then refused.

## 4. Repeat the entirely fictional example

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The example uses invented positions without a Seestar photo, FITS or external catalog.
The script remains an example; it is not a new `gar` subcommand.
Choose a fresh output directory under `local/`, then retain earlier trials.

1. Run the fictional demonstration.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/controlled_registration_demo.py --output local/reg01-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` when the example is produced.
Output contains `result.json`, with an accepted case and perturbed controls producing refusal.
Training positions stay identical across these cases; controls do not choose the model.
The overall report states `input_kind: synthetic`; each result follows schema `gar-controlled-registration-1`.
Its cases are `accepted` and `perturbed_controls`.
Controls in the second case are shifted by `2` pixels without moving training positions.

2. Read report states and metrics.

```powershell
Get-Content -LiteralPath local/reg01-demo/result.json
```


**Check.** Acceptance requires all six criteria; perturbed controls stay retained with their differences.
An explained refusal is an expected result in this exercise.
Fictional success does not qualify star identity or registration of real photos.
`model_usable` describes conditional acceptance; `fit_performed` states whether fitting actually took place.
`criteria` retains limits; `metrics` retains differences and `gates` the six decisions.
If stopping precedes fitting, metrics can be missing; their absence is not a measured zero.

3. Retain output before any new trial.

**Check.** An existing destination is refused; no past report is deleted or replaced.
Use a new directory name for another authorized demonstration.
This rule does not permit repeating real trials after their result to choose the best case.

## 5. Read the real portion’s scope

The real portion rereads only counts from S36 models already retained in their JSON reports.
JSON is a text format organizing data into fields.
Indices must form the complete contiguous partition recorded by the producer.
Contiguous means no gaps here, from index `0` to the last record.
Arbitrary lists do not prove this completeness; provenance must establish it.
This bound concerns recorded detections, not every star in the sky.
No new FITS, catalog, detector or real fit is needed for this bound.
Report hashes before and after reading check that it stays unchanged.
A hash is a code calculated from a file’s bytes.

The outcome separates necessary bound, actually measured model and qualification.
A reference identity and missing metric do not become passed controls.
Positions are not reconstructed from historical models to invent controls.
New real details stay private; only general status may be published after review.
This mission starts neither COM-01, a new comet-image reading nor an archive survey.
The [S36 outcome](CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) retains unavailable searches and private raw views.

## 6. Troubleshoot without changing criteria

| Symptom | Action and checkable result |
|---|---|
| Existing output | Choose a fresh directory; retain the previous output |
| Repeated identifier or mixed groups | Retain refusal; check provenance and roles before another contract |
| Position outside image or nonfinite | Retain the error; do not invent a valid position |
| Concentrated controls or aligned points | Retain geometry refusal; do not declare the field controlled |
| Too few detections | Retain the necessary stop before fitting |
| Excessive residual | Retain refusal; do not remove a control after its result |
| Unknown pair identity | Retain the assumption; do not announce confirmed matching |
| Accepted fictional case | Read its scope; do not infer natural recovery |

This guide makes no threshold change, new weak profile or historical readmission.
The [roadmap rules](REVISION-ROADMAP.md) distinguish delivery, fictional trial, real trial and scientific qualification.
Supplied positions do not prove their physical independence.

## 7. Outcome of 1 January 2027

**Component delivered; real control blocked before fitting.** The `50` tests of the new component and historical registration pass.
This outcome retains the distinction between known fictional positions and real pair identities still to establish.

### Reproduced fictional example

`result.json` states `input_kind: synthetic`.
Case `accepted` has status `accepted_conditional_on_pairs`; all six criteria pass under the supplied-pair assumption.
Case `perturbed_controls` has status `refused` after controls are shifted by `2` pixels.
Model matrices remain identical between the two cases: controls did not participate in fitting.
All their differences stay retained; no bad control is hidden to improve statistics.

This success checks the fictional case and expected refusal.
It proves neither physical independence of supplied pairs, absolute precision nor capability on real photos.

### Real outcome limited to retained counts

Assuming the producer recorded the complete catalog, stored counts remain below the necessary bound for a `20 + 10` partition.
Real control is therefore blocked before any new fit; no new real model is calculated.
This insufficient count does not prove an absence of stars in the sky.
The reference is distinguished from frames to check; self-comparison is not independent control.
Missing metrics stay unknown without replacement by zeros.
Detailed real counts, reports and paths stay private; the input report remains unchanged.

No FITS was reread for this outcome, and historical engines and thresholds stay unchanged.
COM-01 is not executed; natural comet recovery remains blocked and unqualified.
The REG-01 delivery criterion is met through the component and documented stop without qualifying real registration.

### Proposed next step, not executed

`REG-02` proposes obtaining enough actually measured stars with positions not manufactured from the evaluated model.
Its future contract retains historical engines and thresholds.
This proposal is neither an executed new selection, a new detector nor implicit permission to restart COM-01.
The [current roadmap](../../ROADMAP.en.md) retains its conditions and dependencies.


## 108. Measure centres with a local sky background

[French source](../SELECTION-ETOILES-LOCALES.md).

**Goal.** Measure centres separately in each image, then reserve controls before any model.
The REG-02 profile uses local background and noise with a retained historical comparison.
It accompanies `0.17.0-alpha.43`, equivalent to package version `0.17.0a43`.
**Status: measured catalogues delivered; reference insufficient and registration not qualified.** No matching or comet motion is announced.

The [REG-02 plan of 1 January 2027](../../ROADMAP.en.md#reg-02--separate-local-stellar-selection-1-january-2027) precedes code and real pixels.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This tutorial targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) guide both languages.

## 1. Understand the new stage

Imagine a sheet with one side more brightly lit than the other.
A small point stands out differently depending on the light around it.
We therefore estimate background near each region before seeking points.
This does not automatically turn a found point into a recognized star.

| Word | Meaning in this workflow |
|---|---|
| Frame | Image taken during an exposure |
| Native pixel | Cell of the original image before reduction or enlargement |
| Background | Estimated value around luminous sources |
| Noise | Variations used to measure a signal’s contrast |
| Mask | List of cells excluded from computation |
| Detected centre | Estimated position for a luminous shape; its identity remains to establish |
| Catalogue | List of centres measured in one image |
| Control | Centre reserved for a future check without building the future model |

A **pair** links two positions assumed to represent the same star in two images.
This stage produces catalogues, not such pairs.
The same index can identify different stars from one image to another.
Positions are not manufactured by transforming positions from a historical model.

![Conceptual diagram of the separate profile: masked pixels, local background and noise, detection with retained factor, native centres and reserved controls](../images/selection-etoiles-locales.svg)

**Read without the image.** Each image is processed separately.
Pixel blocks are reduced; invalid or saturated cells are excluded.
Local background is subtracted, then signal is divided by local noise before detection.
Centres return to native coordinates; a distributed quarter is reserved before any model.
Counts and coverage provide only a necessary gate for the next stage.
The drawing is fictional and conceptual; it represents neither a Seestar photo nor a real result.

## 2. Read the contract and its limits

| Field | REG-02 contract |
|---|---|
| Objective | Measure eligible centres when background varies |
| Deliverable | Catalogues, historical comparison, spatial partition and reproducible outcome |
| Acceptance criterion | Reproducible positions and explicit count/coverage gate, or documented refusal |
| Steps | Mask, reduce, estimate background and noise, detect, convert centres, reserve controls |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Selected verified copies; parameters fixed before real pixels |

The new module `src/gar/local_star_selection.py` stays separate from the historical detector.
The old profile runs as comparison without changes or tuning after results.
Threshold factor `5` remains retained.
The noise statistic changes: this same factor does not guarantee identical sensitivity.
An increased centre count proves neither better identities nor usable pairs.

This stage performs no automatic matching, registration, track or comet search.
It qualifies neither UTC timing, astrometry nor photometry.
Astrometry measures positions in the sky; photometry measures brightness.
Real catalogues and coordinates stay private.

## 3. Follow the fixed recipe

### Reduce and mask

The mean of each native `2×2` block gives one reduced cell.
A whole block is masked as soon as one pixel is nonfinite or reaches `65000`.
The plane must be `2D`, with even sides of at least `128` pixels and at most `20000000` pixels in total.
A nonfinite value is infinite or undefined; an invented correction does not make it a valid pixel.
A masked cell does not count as a zero measurement.

### Estimate local background and noise

`Background2D` estimates background over meshes of `64×64` reduced cells.
A mesh is a computation region; it is not a new photo.
The median estimator uses the middle of sorted values.
A `3×3` median filter smooths neighboring values of that estimate.
Sigma clipping excludes extreme values from estimation: factor `3`, with at most `5` passes.
Meshes with more than `10` % masked cells are excluded under the recipe.
A nonfinite estimate or nonpositive noise remains masked.
These operations do not rewrite the original FITS.

Normalization compares signal with noise around it.
This formula explains computation; it is not an application command.

```text
signal_normalise = (image_reduite - fond_local) / bruit_local
```

The DAO detector then uses threshold `5` on this normalized image.
DAO names the point-source detector used by the project here.
Locally measured contrast is not calibrated physical brightness.

### Retain the other parameters

| Parameter | Retained value |
|---|---|
| Reduction | Mean of `2×2` blocks |
| Native saturation | `65000` |
| Initial DAO FWHM | `2` reduced cells |
| Detection separation | `4` reduced cells |
| Margin | `10` native pixels |
| Isolation | `8` native pixels |
| DAO shape filters | Same default values |

**FWHM** describes a shape’s width at half its height.
Conversion from reduced centre to native centre follows `2×centre + 0.5` on each axis.
Units and reduction remain explicit; a reduced centre is not directly a native coordinate.

## 4. Reserve controls before the model

Centres are sorted by normalized flux, then visited under a deterministic spatial-distribution rule.
Deterministic means that identical inputs produce identical choices.
Normalized flux serves ranking; it is not a calibrated magnitude.
A magnitude is a way to express brightness on a defined scale.

For a nonempty catalogue, the rule reserves one quarter of centres, rounded down, with at least `1` centre.
Rounding down retains only the integer part; an empty catalogue retains `0` controls.
The reserve is fixed before any fit.
It visits cells in a `3×3` grid and the four quadrants in the fixed order.
Other centres form the potential training group.
Identifiers and roles are local to each image.
Selecting two catalogues proves no correspondence between their centres.

| Necessary gate | Retained limit |
|---|---|
| Training centres | At least `20` |
| Control centres | At least `10` |
| Occupied control cells | At least `6` in the `3×3` grid |
| Occupied control quadrants | All `4` |

The total bound `20 + 10 = 30` remains necessary.
The fixed quarter partition must also reach its own training and control counts.
Having `30` centres therefore does not guarantee `10` reserved controls.
Even if these gates pass, pairs still need establishment and a future model needs checking.
The six [controlled-registration criteria](RECALAGE-CONTROLE.md) remain unchanged.
No control is selected after model errors or removed to improve results.

## 5. Repeat the fictional demonstration

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
Demonstration data are invented; they do not come from personal photos.
The script remains an example, not a `gar` subcommand.
Choose a fresh destination under `local/` and retain earlier directories.

1. Create and measure the fictional example.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/local_star_selection_demo.py --output local/reg02-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` and output contains `report.json`.
The report retains catalogues, counts and partition.
It compares the historical profile and new local method without guaranteeing an increased centre count.
The overall report states `input_kind: synthetic`.
Result `local` follows schema `gar-local-star-selection-1`; `historical_selected` retains the historical comparison.
`historical_selected: null` means comparison unavailable, not zero centres.
Answers in `injected_truth_native` are invented; they are not supplied to the selector during detection.

2. Read the demonstration report.

```powershell
Get-Content -LiteralPath local/reg02-demo/report.json
```

**Check.** Distinguish measured centres, reserved roles and the necessary gate.
Eligibility does not mean physical pairs are proven or registration already succeeded.
Fictional results do not qualify real copies.

| Field in result `local` | Meaning |
|---|---|
| `detected` | Centres reported before finite-value, margin and isolation filters |
| `selected` | Centres retained after those filters |
| `catalogue` | Local identifiers, native positions and normalized fluxes |
| `partition` | Training indices, control indices, coverage and gates |
| `partition.eligible_for_pairing` | Necessary count and coverage gate |
| `partition.pair_identity_verified` | `false`: no shared inter-image identity is verified |
| `partition.registration_qualified` | `false`: no registration is qualified |


3. Retain the obtained output.

**Check.** An existing destination is refused; no previous output is overwritten.
Use another name only for a new authorized exercise without tuning the method to the best result.

## 6. Understand the local-copy portion

Only the eight already selected S36 copies can feed the real portion.
The manifest retains authorized paths and hashes before pixels.
A hash identifies a file’s bytes to check integrity.
Hashes are checked again after processing without changing copies.
No USB, other FITS, archive scan or external catalog is used.
The target name and comet region are not supplied to the detector.

Loading retains at most one native plane at a time.
Monitoring retains the budget: `600` seconds, process memory below `4` GiB and free RAM above `1` GiB.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
Disk space remains above `3` GiB, with a `512` MiB provision.
An insufficient or unknown resource remains a refusal; the reserve is not lowered to finish.
Outputs stay fresh under `local/`; links redirecting elsewhere are refused.
If processing is stopped, retain partial results and any missing final evidence.

Private catalogues are measured independently in each image.
This does not show that their identifiers represent the same stars from frame to frame.
No position is obtained by transforming a model position to manufacture its own truth.
This batch executes neither COM-01 nor whole-archive processing.

## 7. Troubleshoot without changing the method

| Symptom | Action and checkable result |
|---|---|
| Existing output | Choose a fresh destination; retain the previous one |
| Changed copy or different hash | Retain refusal; do not replace the expected hash |
| Invalid background or noise | Retain the mask; do not invent a favorable estimate |
| Overmasked mesh | Retain exclusion and reason |
| Too few controls or insufficient coverage | Retain failed gate, even with a larger catalogue |
| More detected centres | Check quality and scope; do not infer identical sensitivity |
| Similar identifiers in two images | Keep catalogues separate; do not invent association |
| Insufficient resource | Retain stop and evidence; do not lower the reserve |

The [project roadmap](../../ROADMAP.en.md) separates component delivery and scientific qualification.
The [REG-01 outcome](RECALAGE-CONTROLE.md) retains its historical bound without turning it into real success.
Public illustrations are fictional; new real details and media stay private.

## 8. Outcome of 1 January 2027

**Measured catalogues delivered; registration not qualified.** The `72` targeted tests pass.
Historical engines and method parameters remain unchanged during the trial.
Factor `5` is retained; the different local statistic does not guarantee identical sensitivity to the historical profile.

### Entirely fictional example

`report.json` states `input_kind: synthetic`.
The strong demonstration retains `64` measured centres on the invented background.
Its partition contains `48` training centres and `16` controls, with `9` occupied cells and `4` quadrants.
The necessary gate passes; `pair_identity_verified` and `registration_qualified` remain `false`.
No inter-image pair or transformation is inferred from this eligibility.

In this case, `historical_selected` is `null` because the global profile supplies no admitted selection.
This value retains refusal; it never means zero centres actually measured.
A separate negative test with weaker fictional sources retains its insufficient gate.
Real-method parameters are not tuned to turn that weak case into success.
These results describe invented data without sensitivity or identity qualification on the real sky.

### General real outcome

Catalogues from authorized copies are measured and delivered privately.
The local profile retains more centres in each examined frame; the reference remains insufficient.
The set therefore still fails the necessary gate for the next stage.
An increased count guarantees neither true associations nor model controls.

The authorized trial finishes under monitoring with copy integrity preserved.
An initial launcher path error stays retained; correcting it changes no method parameter.
Precise real counts, coordinates, paths, catalogues and new evidence stay private.
No matching, new registration model, track or comet recovery is performed.
COM-01 is not executed; no natural positive control or new discovery is announced.

The REG-02 contract delivers measurement and its explicit gate, with insufficiency retained.
A separate stage must establish enough actually verified pairs and check their model before a qualified comet search.
This future stage is not executed by this guide.


## 109. Pair catalogues, then check the model

[French source](../APPARIER-CATALOGUES.md).

**Goal.** Choose a reference before results, propose geometric pairs, then check a conditional model.
REG-03 uses centres already measured by REG-02 without reading a new image.
It accompanies `0.17.0-alpha.44`, equivalent to package version `0.17.0a44`.
**Status: conditional pairs delivered; a model meets the six numerical gates, but the set remains insufficient.** COM-01 is not executed.

The [REG-03 plan of 1 January 2027](../../ROADMAP.en.md#reg-03--reference-and-measured-pairs-1-january-2027) precedes code and the real trial.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable.

## 1. Understand triangles and pairs

Imagine two sheets of points, one rotated and shifted.
A triangle retains side lengths during this rigid motion.
These shapes can help propose which points correspond without proving physical identity.

A **catalogue** lists centres already measured in one image.
A **pair** associates two centres assumed to represent the same star in two catalogues.
The **reference** is the catalogue chosen as the comparison coordinate system.
An **epoch** gives a frame’s place in the supplied list; it does not qualify its UTC time.
**Rigid registration** uses rotation and translation without changing scale.
A **native pixel** is a cell of the original image before reduction or enlargement.

Coordinates come from each image’s measurements; they are not manufactured from a model.
REG-02 identifiers are local; an identical label in two images does not prove a common star.
The method reads no new FITS and compares no centre with an external sky catalogue.

![Conceptual diagram: reference fixed before results, geometric votes, unique pairs, ten controls then conditional model and checks](../images/apparier-catalogues.svg)

**Read without the image.** The reference is chosen before attempting matching.
Triangles of measured centres vote for pairs; only unique mutual maxima are retained.
Ties stay ambiguous and excluded from retained pairs.
A new partition reserves ten controls, then training alone builds the model.
Controls check that model, but their positions already participated in geometric assignment.
The result remains conditional on pairs without independent stellar truth or demonstrated absence of bias.
The drawing is fictional and conceptual; it represents neither a screenshot nor a real observation.

## 2. Read the contract before the trial

| Field | REG-03 contract |
|---|---|
| Objective | Propose explicit geometric correspondences, then check a model |
| Deliverable | Fixed reference, tentative pairs, ambiguities and conditional model or explained stop |
| Acceptance criterion | Reproducible result, six retained gates and documented limits |
| Steps | Choose reference, vote, retain unique pairs, reserve controls, fit and check |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues with measured native positions and unique identifiers |

The new module `src/gar/catalogue_pairing.py` stays separate from historical engines.
Existing thresholds, detectors and catalogues are not changed.
The new REG-03 partition does not erase the quarter partition recorded by REG-02.
Historical refusals retain their scope; the new reference does not rewrite them.

### Choose the reference once

A candidate catalogue must allow at least `20` training centres and exactly `10` distributed controls.
Distribution requires at least `6` occupied cells in the `3×3` grid and all `4` quadrants.
The largest catalogue is retained among eligible candidates.
Equal counts are resolved by epoch order.
This choice does not examine matching success or future model residuals.

If no reference is eligible, the batch stops.
If the chosen reference leads to later failure, it is not replaced to obtain a better result.
An eligibility condition proves neither true correspondences nor a controlled model.

## 3. Vote with triangles before the model

Historical `triangles` functions are reused with retained parameters.
At most the first `80` centres of each catalogue are examined in already recorded flux order.
A **vertex** is a triangle point; a **descriptor** summarizes its side lengths here.
These lengths remain unchanged by rigid rotation or translation.
The descriptor places the three lengths in a list of numbers.

Distance between the two side-length lists must remain at most `2` pixels with the same orientation.
This number does not measure separation between stars.
This tolerance compares triangles; it is not a future registration residual.
Candidates are sorted by distance then indices; at most `1000` compatible triangles contribute votes.
These caps limit the search; they do not mean the whole catalogue has been paired.
Each compatible triangle supports its vertex associations.

### Retain only unique mutual maxima

A **vote** supports a proposed association.
For a source centre, the best reference centre must have a unique maximum vote count.
That reference centre must also select only that same source centre.
Mutual means that the choice goes both ways here.
A tie in either direction stays ambiguous; it is not resolved after reading model residuals.
Ambiguous source indices remain retained in the report.

No fitted model chooses these pairs.
Geometric similarity can nevertheless produce an incorrect association or one dependent on selection choices.
The method therefore retains tentative-pair wording without announcing confirmed identity.

## 4. Reserve ten controls, then fit

The REG-03 partition is built on retained pairs before fitting.
It reserves exactly `10` controls when counts and distribution permit.
Other pairs serve training, with at least `20` associations required.
The rule visits quadrants and favors unvisited cells in the fixed deterministic order.
Deterministic means that identical inputs produce identical choices.

The **grid** divides the image into `3×3` cells.
**Quadrants** are its four large areas: upper left, upper right, lower left and lower right.
Control distribution must still meet spatial gates; ten clustered points do not control the whole field.
Training and control groups remain disjoint for model computation.
No control is removed after its error and no variant is chosen through its result.

Training alone supplies rotation and translation to `fit_controlled` without changing its recipe.
A **residual** then measures the difference between associated positions after transformation.
The **median** divides sorted differences into two equal groups.
The **P95** is a value that `95` % of differences do not exceed.
All controls remain in error statistics even when a difference exceeds the association radius.

| Retained gate | Limit |
|---|---|
| Training associations | At least `20` inside the historical `3`-pixel radius |
| Control associations | At least `10` within that radius |
| Median control residual | At most `0.75` native pixel |
| P95 control residual | At most `1.5` native pixels |
| Occupied control cells | At least `6` in the `3×3` grid |
| Occupied control quadrants | All `4` |

Triangle limits and association radius do not replace error gates.
If a necessary gate fails before fitting, no model is calculated for that epoch.
The reference retains a coordinate-system identity; it is not a measured self-comparison control.
Absent metrics stay unknown without replacement by zero.

| Epoch status | Meaning |
|---|---|
| `reference_identity_not_a_control` | Coordinate-system reference without measured self-control |
| `blocked_catalogue_count` | Insufficient count before matching without a computed model |
| `blocked_paired_count_or_coverage` | Insufficient pairs or coverage before fitting |
| `accepted_conditional_on_pairs` | Six numerical gates met under the pair assumption |
| `refused` | Model fitted but control refused; errors retained |

### Understand the control limitation

Control positions participated in geometric pair assignment.
They do not participate in fitting rotation and translation.
These two facts must stay distinct.
**Selection bias** is an effect of data selection on the resulting outcome.
This procedure demonstrates neither independent stellar truth nor an assessment free of selection bias.
Acceptance remains conditional on supplied pairs; it qualifies neither absolute precision nor astronomical identity.

## 5. Repeat the entirely fictional workshop

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The script creates invented catalogues without FITS, telescope or external catalogue.
It remains an example, not a `gar` subcommand.
Choose a fresh output under `local/` and retain past trials.

1. Create fictional catalogues and record proposals.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_demo.py --output local/reg03-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` and output contains `predictions.json` then `truth.json`.
`predictions.json` retains schema `gar-catalogue-pairing-1`.
True fictional identities are not supplied to the matcher; answers are retained separately after proposals.
The irregular reserved set allows later comparison without claiming a real observation.

2. Read proposals and their states.

```powershell
Get-Content -LiteralPath local/reg03-demo/predictions.json
```

**Check.** Read each epoch; a completed global state does not turn every model into success.
Existing output is refused without deleting or replacing a past result.

| Field | Meaning |
|---|---|
| `reference_epoch` | Reference chosen before matching |
| `capacity` | Counts and distribution evaluated before reference selection |
| `epochs` | Pairs, ambiguities, partition and state of each epoch |
| `independent_identity_validation` | `false`: no independent identity truth is established |
| `controls_participate_in_assignment` | `true`: controls participate in geometric assignment |
| `controls_participate_in_fit` | `false`: controls do not build the fitted model |
| `COM01_gate_passed` | `false`: this output neither starts nor qualifies a comet search |

3. Compare with answers only after retaining proposals.

**Check.** Fictional comparison distinguishes correct pairs, errors and ambiguities without correcting proposals afterward to pass.
The final outcome below retains fictional results and conditional real scope.

## 6. Keep real work exploratory and private

The real portion rereads only REG-02 catalogues already measured and sealed in JSON.
JSON is a text format organizing data into fields.
Before/after hashes check that the report remains unchanged.
A hash identifies file bytes to check integrity.
Links, existing outputs and out-of-scope paths are refused.
No FITS, USB, new detector or external catalogue is needed for this trial.

Monitoring retains `600` seconds, process memory below `4` GiB and free RAM above `1` GiB.
Disk retains more than `3` GiB free.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
An insufficient or unknown resource remains a refusal; a missing final receipt stays reported.

Real catalogues were already seen: matching remains exploratory without independent reserved qualification.
The report retains ambiguous proposals, refusals, reference identity and missing metrics.
Detailed real counts, coordinates, pairs and reports stay private; only general status will be published after review.
No pixel is registered to manufacture a new image in this mission.
No track, comet measurement, COM-01 search or general archive search is performed.
The [REG-01 limits](RECALAGE-CONTROLE.md) and [REG-02 partition](SELECTION-ETOILES-LOCALES.md) remain retained.

## 7. Troubleshoot without choosing the best result

| Symptom | Action and checkable result |
|---|---|
| No eligible reference | Retain the stop; do not invent a usable reference |
| Chosen reference then failure | Retain that choice; do not try a fallback reference after results |
| Tied maximum vote | Retain ambiguity; do not resolve it using the future model |
| Too few pairs or insufficient coverage | Retain refusal before fitting |
| Excessive control residuals | Retain refusal; do not remove unfavorable controls |
| Reference identity | Read it as a coordinate system without independent self-control |
| Conditionally accepted model | Retain pair limitations and possible selection bias |
| Existing output | Choose a fresh directory for another authorized exercise |
| Missing metric | Retain unknown; do not write zero |

Public illustrations are fictional with text descriptions; no new real view is published.
The [roadmap rules](REVISION-ROADMAP.md) distinguish delivery, trial and scientific qualification.

## 8. Outcome of 1 January 2027

**Conditional pairs delivered; the set remains insufficient.** The `72` targeted tests pass.
Sources published at commit `279c30c` stay frozen during computation.
Checked cases include distractors, unrelated fields, vote ties, no fallback reference and invalid inputs.
A distractor is an extra point that does not correspond to the expected source.

### Entirely fictional example

Proposals are retained in `predictions.json` before separate answers in `truth.json`.
Comparison recovers `59` exact pairs out of `60` expected fictional correspondences.
The missing pair stays missing; no edit adds it to improve the result.
A non-reference comparison meets all six gates and has status `accepted_conditional_on_pairs`.
Reference identity remains distinct from that controlled model.

These results check this invented example; they confirm no stellar identity on real observations.
Controls participated in geometric assignment but not in fitting the model.
The check remains conditional on pairs; absence of selection bias is not demonstrated.

### General real outcome

The reference is chosen by the fixed rule without seeking the reference giving the best result.
A conditional inter-frame model meets the six retained historical numerical gates.
The set remains insufficient; other comparisons remain refused for insufficient counts or pairs.
No missing metric or reference identity is presented as a passed control.

Physical identities are not independently verified, and controls participate in assignment without participating in the fit.
Numerical acceptance qualifies neither absolute precision, timing, unbiased assessment nor natural recovery.
The trial uses JSON only under monitoring, with inputs and historical engines retained.
Precise real counts, epochs, coordinates, matrices, pairs and reports stay private.
No FITS, USB or analysis network is used.

COM-01 is not executed and no track or comet motion is measured.
The REG-03 contract delivers conditional pairs and checks with refusals and limits retained.
A separate scientific stage remains necessary before any qualified natural recovery.


## 110. Understand votes and compare compatible triangles

[French source](../VOTES-TRIANGLES-COMPATIBLES.md).

**Goal.** Recover REG-03 vote decisions, then compare a separate variant without forcing correspondences.
REG-04 rereads retained catalogues and matrices; no new centre is measured.
It accompanies `0.17.0-alpha.45`, equivalent to package version `0.17.0a45`.
**Status: exact audit delivered; variant without gain, conditional model and refusals retained.** Candidate budget is reached; COM-01 is not executed.

The [REG-04 plan of 1 January 2027](../../ROADMAP.en.md#reg-04--missing-votes-and-compatible-triangles-1-january-2027) precedes code and the trial.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable.

## 1. Understand what changes

Imagine a proposal list with supporting points, called votes.
A proposal may be missing because it has no support, several choices tie or choices are not reciprocal.
We first explain those decisions without changing the historical result.
We then compare a new way of collecting votes in a separate report.

A **catalogue** lists measured centres in an image.
A **pair** links two centres assumed to represent the same star in two images.
A **vote** supports such a proposed association.
A **vote matrix** is a table with one row per source centre and one column per reference centre.
A **maximum** is the largest examined number; unique means not shared by several choices.
A **mutual** choice goes both ways: each centre selects only the other.

![Fictional diagram: read a vote matrix, distinguish five decisions and compare a variant retaining the global cap](../images/votes-triangles-compatibles.svg)

**Read without the image.** The invented matrix shows no support, row tie, column tie, nonreciprocity and retained pairs.
Numbers are fictional votes, not a count of observed stars.
The audit retains unique mutual maxima.
The variant examines every compatible neighbor as a candidate, then retains at most one thousand triangle correspondences per comparison.
The same catalogues, reference and gates are retained; gains and regressions stay visible.
The drawing represents neither a screenshot nor a real result.

## 2. Read the contract

| Field | REG-04 contract |
|---|---|
| Objective | Explain missing pairs and compare a new vote-collection rule |
| Deliverable | Exact audit, separate variant, complete results and conditional model or explained refusal |
| Acceptance criterion | REG-03 decisions reproduced, fictional control checked and all results retained |
| Steps | Audit matrices, test fictional data, compare variants, retain each outcome |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues and REG-03 results without new pixel reading |

Improvement is not required to complete the trial.
A gain, regression and unavailability are all results to retain.
The new module `src/gar/catalogue_pairing_all.py` replaces neither historical engines nor their reports.
No threshold, measured centre, reference choice or historical result is rewritten.

## 3. Audit the saved matrix

The audit recalculates only maxima from recorded votes.
It must recover exactly the REG-03 pairs and ambiguities without refitting the historical model.
A difference blocks comparison and stays explicit; it does not become a new favorable interpretation.

| Class | Plain meaning |
|---|---|
| No vote (`no_vote`) | No positive support in the retained row |
| Row tie (`row_tie`) | Several columns share that row’s maximum |
| Column tie (`column_tie`) | Several rows share the candidate column’s maximum |
| Nonreciprocity (`non_mutual`) | The selected centre uniquely prefers another source centre |
| Retained pair (`retained_pair`) | Maxima are positive, unique and reciprocal |

A missing matrix does not become a row of zeros.
A zero row describes only retained votes, not every possible triangle.
Reference, an undersized catalogue and a centre outside the `80` cap remain distinguished.
An unexamined centre is not an examined centre without a vote.
Missing geometric support does not prove an absence of stars in the sky.

### Read an entirely fictional example

Letters `A` to `D` identify invented reference centres.

| Source | A | B | C | D | Meaning |
|---|---:|---:|---:|---:|---|
| S0 | 0 | 0 | 0 | 0 | No vote |
| S1 | 5 | 5 | 0 | 0 | Row tie (`row_tie`) |
| S2 | 8 | 0 | 0 | 0 | Column tie with S3 |
| S3 | 8 | 0 | 0 | 0 | Column tie with S2 |
| S4 | 0 | 6 | 0 | 0 | B prefers S5: nonreciprocal choice |
| S5 | 0 | 9 | 0 | 0 | Pair with B |
| S6 | 0 | 0 | 7 | 0 | Pair with C |

A row’s largest number is therefore insufficient.
For S4, B looks best within the row, but B prefers S5.
For S2 and S3, the shared maximum prevents arbitrary selection of either one.
This table explains the rule; it is neither an observation nor physical-identity truth.

## 4. Compare two triangle collections

A **vertex** is a triangle point.
The **descriptor** places the three side lengths in a list of numbers.
Rigid rotation or translation preserves those lengths.
The tolerance compares the two side-length lists, not star separation or model residuals.

| Item | Retained REG-03 | REG-04 variant |
|---|---|---|
| Neighbors examined | One nearest reference triangle per source triangle | Every compatible neighbor as a candidate |
| Three-length distance | At most `2` pixels | Same limit |
| Orientation | Matching | Same condition |
| Centres considered | At most the first `80`, recorded flux order retained | Same cap and order |
| Triangle correspondences retained | At most `1000` total per comparison | Same total cap |
| Pair selection | Unique mutual maxima, ties refused | Unchanged rule |

All compatible describes examined candidates, not an unlimited retained vote count.
The variant sorts by distance, then source and reference indices.
It retains the best `1000` candidates in total for the comparison, never `1000` per source triangle.
A **heap** is a structure retaining that limited selection during computation here.
When a better candidate arrives, the worst retained candidate can be replaced under the fixed rule.
The program does not build the complete Cartesian list of every combination.

The heap bounds that selection, not every program allocation.
Calculation duration remains monitored separately.
More candidate neighbors guarantee neither more correct pairs nor a better model.
The REG-03 reference stays fixed; no fallback chooses the reference yielding the best result.
Each profile retains its complete report; no mixing manufactures a seemingly better batch afterward.

## 5. Retain controls and gates

Pairs may differ between profiles; their partitions and models are therefore saved separately.
Historical REG-03 partitions stay unchanged.
The same rule reserves exactly `10` spatial controls before one fit.
Other pairs serve training, with at least `20` necessary associations.
No control is removed after its residual and no variant chooses controls through their errors.

A **residual** is the difference between associated positions after transformation.
The **median** divides sorted differences into two equal groups.
The **P95** is a value that `95` % of differences do not exceed.

| Retained numerical gate | Limit |
|---|---|
| Training associations | At least `20` inside the historical `3`-pixel radius |
| Control associations | At least `10` within that radius |
| Median control residual | At most `0.75` native pixel |
| P95 control residual | At most `1.5` native pixels |
| Occupied control cells | At least `6` in the `3×3` grid |
| Occupied control quadrants | All `4` |

A native pixel is a cell of the original image; no new pixel is read in this batch.
Training alone fits rotation and translation; all controls remain in error statistics.
Control positions nevertheless participated in geometric pair assignment.
The check remains conditional on pairs without independent identity truth or demonstrated absence of bias.
**Selection bias** is an effect of data selection on the resulting outcome.
A reference identity or missing metric does not become a passed control.
The [REG-03 limits](APPARIER-CATALOGUES.md) still apply.

## 6. Repeat the fictional workshop

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The script creates a new irregular fictional geometry with extra points lacking expected correspondences.
These extra points are called distractors.
True fictional identities are not supplied to the matcher.
The script remains an example, not a `gar` subcommand.
Choose a fresh destination under `local/` and retain historical trials.

1. Create fictional catalogues and record proposals.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_all_demo.py --output local/reg04-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` and output contains `baseline.json`, `predictions.json`, then `truth.json`.
The proposal file follows schema `gar-catalogue-pairing-all-1`.
The fictional REG-03 case is created for comparison; it does not rerun real data.
An existing destination is refused; no past result is overwritten.

2. Read the audit and comparison report.

```powershell
Get-Content -LiteralPath local/reg04-demo/predictions.json
```

**Check.** Distinguish the historical-decision audit, new profile and answer comparison.
Answers are compared after proposals are retained without changing pairs afterward to pass.
The final outcome retains both profiles’ results, including absence of gain.

| Field or state | Meaning |
|---|---|
| `reference_epoch` | Retained REG-03 reference without fallback |
| `baseline_audit` | Decisions reproduced from historical matrices |
| `matrix_not_saved` | Unrecorded matrix; read `original_status` without inventing zeros |
| `vote_decisions_reproduced` | Saved pairs and ambiguities exactly recovered |
| `assignment.compatible_edges_seen` | Compatible triangle correspondences examined |
| `assignment.triangles_used` | Correspondences retained for votes, at most `1000` |
| `assignment.cap_hit` | More compatible candidates seen than the retained cap |
| `comparison` | Old/new states, pair counts and model usability |
| `COM01_gate_passed` | `false`: no comet search qualified by this report |

`triangles_used` counts triangle correspondences, not stars.
A completed global state does not turn every model into success.


## 7. Keep real work bounded and exploratory

The real portion reads only the two sealed REG-02 and REG-03 JSON reports.
JSON is a text format organizing data into fields.
Each input is limited to `4` MiB; before/after hashes check integrity.
A hash identifies a file’s bytes.
No FITS, USB, new external catalogue, new centre or analysis network is used.
Private paths, matrices, coordinates and detailed counts remain outside GitHub.

Outputs stay fresh under `local/`; links are refused.
Monitoring retains `600` seconds, process memory below `4` GiB, free RAM above `1` GiB and free disk above `3` GiB.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
An insufficient or unknown resource remains a refusal; a missing final receipt stays explicitly missing.

Real data were already seen; this trial stays exploratory without independent reserved validation.
Every gain, refusal and regression is retained without choosing a reference or result afterward.
No pixel registration, track, comet measurement or COM-01 processing is executed.
Possible numerical success does not qualify identity, timing or absolute astrometry.

## 8. Troubleshoot without forcing pairs

| Symptom | Action and checkable result |
|---|---|
| Missing matrix | Retain absence; do not write zero votes |
| Audit differs from REG-03 result | Retain inconsistency; do not replace the historical decision |
| Centre beyond cap | Retain it as unexamined rather than without votes |
| Tied maximum | Retain ambiguity; do not choose arbitrarily |
| Fewer pairs or refused model | Retain regression and limits |
| More pairs | Check errors and scope; do not announce better identity |
| Insufficient resource | Retain stop; do not lower the reserve |
| Existing output | Choose a fresh directory for another authorized exercise |

Public illustrations are fictional with text descriptions.
The [project roadmap](../../ROADMAP.en.md) retains scientific priority and conditions for next steps.

## 9. Outcome of 1 January 2027

**Exact audit delivered; variant without gain, candidate budget reached.** The `99` targeted tests pass.
Sources published at commit `1d9615b` stay frozen during calculations.
Tests include the second compatible neighbor, orientation, deterministic cap, refused inconsistent audit and retained regression without fallback.

### New entirely fictional demonstration

The set contains `58` expected fictional correspondences and `5` distractors per catalogue.
Both methods retain `58` exact pairs each and conditional acceptance.
Comparison uses the same new set for both profiles.
No fictional gain is announced.
Proposals are saved before separate answers; no pair is corrected after comparison to improve the result.

This success describes the invented exercise without independent stellar truth on real observations.
Controls participate in geometric assignment, not in fitting the model.
Scope remains conditional on pairs; absence of selection bias is not demonstrated.

### General real outcome

The audit exactly recovers saved REG-03 vote decisions.
The variant produces no gain or regression in pairs or status.
The same pairs, partitions, previous conditional model and refusals remain retained.
Different vote matrices can retain the same mutual maxima and therefore the same pairs.

The candidate budget is reached; additional compatible triangles do not contribute retained votes.
A catalogued centre without retained votes is not an absent star.
Geometry, filters and budget are possible explanations, not demonstrated causes here.
The result cannot automatically attribute the missing support to just one of these hypotheses.

The trial finishes under monitoring on JSON only, with unchanged inputs.
Precise real counts, epochs, coordinates, matrices, pairs and new reports stay private.
No FITS, USB, analysis network, new centre or COM-01 processing is used.
No new natural recovery, independent physical identity or absolute precision is announced.

### Proposed next step, not executed

`REG-05` is proposed to trace the budget before deciding any distribution change.
No new partition, additional method or cap increase is executed in this batch.
The [current roadmap](../../ROADMAP.en.md) retains future contracts and criteria.


## 111. Trace support before and after the cap

[French source](../TRACER-BUDGET-TRIANGLES.md).

**Goal.** Distinguish missing compatibility from support lost at the cap without a new pair or model.
REG-05 rereads retained catalogues and results; it must exactly reproduce REG-04 votes before any conclusion.
It accompanies `0.17.0-alpha.46`, equivalent to package version `0.17.0a46`.
**Status: exact trace delivered without a new pair or model.**
The cap affects some centres without explaining every missing support; COM-01 remains unexecuted.

The [REG-05 plan of 1 January 2027](../../ROADMAP.en.md#reg-05--trace-support-before-and-after-the-cap-1-january-2027) precedes code and the real trial.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This workflow targets beginners aged 10 and older with support.
This goal is not a verified school level, child trial or general accessibility conformity.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) remain applicable.

## 1. Understand retained support

Imagine proposals ranked before selecting those that fit a limited box.
A proposal can be compatible but not retained when the box is full.
We therefore follow numbers before and after selection without changing box size.

A **catalogue** lists centres already measured in an image.
A **triangle correspondence** associates two compatible triangles, one in each catalogue.
**Support** states that such a correspondence involves a centre.
One centre can receive several supports; these numbers do not count distinct stars.
The **cap** limits triangle correspondences retained for voting.
The **trace** describes the already defined computation without proposing new pairs.

![Entirely fictional diagram: follow triangles, compatibility and support before/after the cap, then exactly check retained votes](../images/tracer-budget-triangles.svg)

**Read without the image.** Source and reference centres are traced separately.
Counters distinguish raw triangles, valid triangles, side-length compatibility and orientation.
Compatible support is counted before the cap; retained votes give support after the cap.
Loss can be complete or partial.
The final matrix must exactly reproduce REG-04; a difference stops diagnosis.
The drawing and numbers are invented; they represent neither a real observation nor a screenshot.

## 2. Read the contract before tracing

| Field | REG-05 contract |
|---|---|
| Objective | Explain where support is absent or lost in the fixed computation |
| Deliverable | Per-source/reference counters, reproduced votes and summary limited to computation |
| Acceptance criterion | Checked fictional trace and exact REG-04 reproduction, or explicit stop on mismatch |
| Steps | Check provenance, trace stages, compare saved votes, retain limits |
| Owner | Coordinator for code, trials and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues, REG-04 results and provenance manifest |

Separate module `src/gar/triangle_budget_trace.py` makes no new pairing choice or model fit.
The reference, measured centres, historical pairs, partitions and models remain retained.
The six numerical control gates remain unchanged.
No transformation manufactures positions or missing support.
COM-01, tracks and pixels remain outside this mission.

## 3. Follow counters in order

Both sides are examined: each source centre and each reference centre.
A **vertex** is a triangle point; its three side lengths form the descriptor.
The descriptor is a list of three numbers here.
Distance between these lists measures neither star separation nor registration error.

| Counter | What it describes |
|---|---|
| Possible raw triangles | Triangles the considered centres can form before filters |
| Valid triangles | Triangles remaining after historical filters |
| Side-length-compatible neighbors | Correspondences meeting the three-length tolerance |
| Same-orientation neighbors | Compatible support before the cap |
| Retained support | Sums of retained votes after the cap |
| Partial loss | Support before the cap minus retained support when some support remains |
| Saved vote class | Descriptive decision already established from the REG-04 matrix |

Rules stay fixed: the first `80` centres, unchanged filters and matching orientation.
Euclidean distance of the three side lengths remains at most `2` pixels.
Euclidean means the three length differences are combined into one distance here.
Candidates retain sorting by distance, then indices.
At most `1000` triangle correspondences are retained in total per comparison.
This cap is not multiplied by the number of centres or source triangles.

Only support compatible in lengths and orientation enters before/after-cap comparison.
Selection retains only the best candidates under this rule during computation.
This bounded selection memory does not guarantee constant memory for the whole program.
Duration remains monitored separately.
No new distribution or cap increase is decided after reading results.

## 4. Read causes without making them physical

An **algorithmic cause** describes the first stage without support in this precise comparison.
It does not prove why a star would be absent from images or unidentifiable in the sky.

| Descriptive cause | Meaning |
|---|---|
| Outside centre cap | Centre beyond the `80` considered positions |
| No raw triangle | Too few considered centres to form a triangle involving this centre |
| All triangles filtered | Possible triangles, none passing historical filters |
| Incompatible lengths | No neighbor compatible in the three side lengths |
| Incompatible orientation | Length-compatible neighbors, none with matching orientation |
| Support entirely lost at cap | Compatible support before selection, no retained vote afterward |
| Retained support | Votes remain; partial loss can still occur |

Retained support does not mean a pair is unique, mutual or physically true.
A vote can exist without a retained pair, for example with a tie.
[REG-04 vote classes](VOTES-TRIANGLES-COMPATIBLES.md) remain separate from this support trace.

### Entirely fictional counter example

| Invented centre | Before cap | After cap | Loss | Meaning |
|---|---:|---:|---:|---|
| A | 4 | 0 | 4 | Complete support loss |
| B | 7 | 3 | 4 | Partial loss; some support remains |

This table shows only two invented centres, not a comparison’s total.
Numbers do not change the global `1000` cap.
Neither centre is declared an absent star or confirmed identity.

## 5. Require exact reproduction

The trace rebuilds the retained matrix under the REG-04 recipe without selecting new pairs.
It requires exact vote equality, not approximate numerical closeness.
It also checks `compatible_edges_seen`, `triangles_used` and `cap_hit`.
These fields describe compatible candidates seen, retained correspondences and cap overflow.
A difference stops diagnosis; historical files are not rewritten to hide it.

A missing matrix stays missing.
Reference and comparisons refused before a matrix receive no new triangle computation.
Their unknown or inapplicable state does not become a row of zeros.
An unexamined centre stays separate from an examined centre without support.

The tracer searches for no new pair, partition or model.
It refits no historical model and changes no historical threshold, filter or score.
An exact computation diagnosis does not prove centres’ physical identity.
Historical control positions participated in geometric assignment; tracing does not remove that possible selection bias.

### Read a pair bound without matching

Count centres with positive `support_before_cap` separately on source and reference sides.
Each centre is counted once regardless of its support quantity.
A unique pair cannot reuse an already associated centre.
The pair count therefore stays at most equal to the smaller of these two counts.
The formula is explanatory, not a command or new pair assignment.

```text
borne_paires = min(N_source_soutenus, N_reference_soutenus)
```

Another entirely fictional example: `24` source centres and `40` reference centres have support before the cap.
The bound is `24`, below the necessary total `20 + 10 = 30`.
Another budget cannot create missing upstream support with the same centres and compatibilities.
Even a bound reaching `30` does not prove that thirty associations without reuse exist.
Links, ambiguities, identities and distribution conditions remain to check.
This reading uses retained counters; it does not manufacture pairs to reach the bound.

## 6. Repeat the fictional workshop

Follow the [installation guide](../../INSTALL.en.md), then open PowerShell at this project copy’s root.
The factory uses new invented geometry without requiring FITS, telescope or external catalogue.
It prepares pairs and models from invented positions to build the exercise input.
The tracer does not fit them; it rereads those fictional results.
The script remains an example, not a `gar` subcommand.
Choose a fresh destination under `local/` and retain past trials.

1. Create the example and produce its trace.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/triangle_budget_trace_demo.py --output local/reg05-demo
$LASTEXITCODE
```

**Expected result.** Code is `0` when the report is created.
Output contains `previous.json`, then `trace.json` with schema `gar-triangle-budget-trace-1`.
The first file retains fictional input; the second describes tracing only.
The demonstration checks fictional counters without a new astronomical result.
An existing destination is refused; no previous output is overwritten.

2. Read the trace report.

```powershell
Get-Content -LiteralPath local/reg05-demo/trace.json
```

**Check.** Distinguish support before the cap, retained support, complete loss and partial loss.
Comparison requires the same votes and counters as REG-04.
An observed loss does not authorize increasing the budget after results.
The final outcome retains exact reproduction and limits without a method change.

| Field or state | Meaning |
|---|---|
| `not_traced_no_saved_matrix` | Missing historical matrix; read `saved_status` without new computation |
| `exact_replay` | REG-04 votes and counters exactly reproduced |
| `trace.source`, `trace.reference` | Separate per-centre counters on each side |
| `raw_triangle_incidence` | Number of raw triangles involving this centre |
| `usable_triangle_incidence` | Number of valid triangles involving this centre |
| `length_compatible_support` | Length-compatible support before orientation filtering |
| `support_before_cap`, `support_after_cap` | Support compared before and after the cap |
| `support_lost`, `partial_loss` | Lost quantity and presence of partial loss |
| `saved_vote_class` | Class read from the saved matrix |
| `source_causes`, `reference_causes` | Algorithmic-cause summaries per side |
| `pairing_performed`, `fit_performed` | `false` for the tracer without a new pair or model |
| `COM01_gate_passed`, `physical_cause_established` | `false`: no qualified recovery or physical cause |

An `outside_centre_cap` centre receives no invented counters; it retains that cause and an unknown class.
Incidence counts triangles involving the centre here, not distinct stars.
The reference side reads the transposed matrix: its columns become rows.
Transposing exchanges rows and columns.
The same reference centre can appear in several comparisons; those traces are not distinct stars to add together.


## 7. Keep real work local, bounded and private

The real portion reads only three sealed JSON inputs: REG-02 catalogue, REG-04 result and REG-04 provenance manifest.
JSON is a text format organizing data into fields.
**Provenance** states which files and versions produced a result.
The manifest must link expected reports with their hashes.
A hash identifies file bytes; it is checked before and after reading.
Each JSON stays limited to `4` MiB.

No FITS, USB, other centre, analysis network or archive scan is used.
Links and existing outputs are refused; new results stay under `local/`.
Monitoring retains `600` seconds and process memory below `4` GiB.
It requires free RAM above `1` GiB and free disk above `3` GiB.
RAM is the computer’s working memory; one GiB equals `1024` MiB.
An insufficient or unknown resource remains a refusal; missing final evidence stays explicitly missing.

Already seen data retain exploratory scope.
Real coordinates, identifiers, detailed counters and traces stay private; only general status will be published after review.
No matching, fitting, pixel, track or COM-01 processing is added.
[REG-04 results](VOTES-TRIANGLES-COMPATIBLES.md) remain retained with their conditional model and refusals.

## 8. Troubleshoot without changing results

| Symptom | Action and checkable result |
|---|---|
| Missing matrix | Retain unknown or inapplicable status; do not compute a new case |
| Different votes or counters | Retain stop; do not correct historical evidence |
| Centre outside considered positions | Retain as unexamined, not without support |
| Positive pre-cap support, zero afterward | Retain complete loss without inferring an absent star |
| Support remains positive despite loss | Retain support and partial loss |
| Retained votes but no pair | Also read the saved vote class |
| Inconsistent provenance or hash | Retain refusal; do not substitute another report |
| Existing output | Choose a fresh directory for another authorized exercise |

Public illustrations are fictional with text descriptions.
The [project roadmap](../../ROADMAP.en.md) separates diagnostic delivery and scientific qualification.

## 9. Outcome of 1 January 2027

**Exact trace delivered without a new pair or model.** The `120` targeted tests pass.
Sources published at commit `0c20de2` stay frozen during computation.
Tests check classes, provenance, refused inconsistent votes and absence of a new fit during tracing.

### Entirely fictional example

New fictional geometry exactly reproduces REG-04 votes and candidate counters.
Traces distinguish retained support from support lost at the cap.
A controlled test examines `1105` candidates while retaining the unchanged `1000` cap.
It retains a case where a centre loses all its support at that stage.
Other classes and partial losses are also checked by tests.

The factory prepares fictional inputs with historical tools, which can calculate a fictional model.
The tracer then works on these inputs without new pairing or fitting.
`pairing_performed`, `fit_performed`, `COM01_gate_passed` and `physical_cause_established` remain `false` in the trace.
These results qualify no identity or physical cause on the real sky.

### General real outcome

Votes, candidate counts and cap indicator exactly reproduce REG-04.
Inputs stay unchanged and the trial finishes under monitoring on JSON only.
Observed causes include support entirely lost at the cap, incompatible lengths, incompatible orientation and retained support.
Partial losses are retained too.

The cap affects some centres but does not explain every missing support.
A measured centre without retained support is not an absent star.
The trace describes a cause within fixed computation; it proves neither identity, physical absence nor new astronomical precision.

Reading centres supported before the cap also gives a necessary upper bound on possible pairs.
For some comparisons, this bound stays below training and control minima.
Reallocating only the budget would therefore be insufficient with the same centres, filters and compatibilities.
A sufficiently large bound still proves neither unique pairs, sufficient distribution nor an admissible model.
Precise real counts, epochs, indices, coordinates and traces stay private.

No FITS, USB, analysis network, new centre, pairing or real fit is used.
Previous pairs, partitions, models and scores remain retained.
COM-01 is not executed and no natural recovery is qualified.

### Proposed next step, not executed

`REG-06` is proposed to examine remaining ambiguities and pair feasibility without forcing matches.
No new tuning, cap change or partition is executed in this batch.
The [current roadmap](../../ROADMAP.en.md) retains next contracts and limits.


## 112. Understand ambiguities and possible pairs

[Version française](../AMBIGUITES-ET-FAISABILITE.md).

**Purpose.** Count possible associations without reusing a centre, then constrain a separate trial when its conditions hold.
REG-06 uses saved votes; it creates no new triangle vote or measured centre.
It accompanies `0.17.0-alpha.47`, package equivalent `0.17.0a47`.
**Status: certificates delivered; real conditional trial not triggered.**
Retained graphs permit no additional pair through tie resolution alone; COM-01 remains unexecuted.

The [REG-06 plan of 1 January 2027](../../ROADMAP.en.md#reg-06--ambiguity-bounds-and-conditional-trial-1-january-2027) precedes code and trials.
The coordinator reread the private project guide; no private Drive link or guide content is redistributed.
This route targets beginners aged 10 with assistance, without claiming a verified school level or a child trial.
The [FR/EN writing rules](REDACTION-ACCESSIBLE.md) apply to explanations and images.

## 1. Imagine links between two lists

Imagine two lists of measured centres, one per image.
A line drawn between centres means that votes allow this association in the studied graph.
A **graph** is this collection of points and links.
A point is a **vertex**; a link is an **edge**.
The two lists make this a **bipartite** graph: a link always connects the two sides.

An **injective matching** chooses links without reusing a centre on either side.
Its **cardinality** is the number of chosen links.
A **maximum-cardinality matching** reaches the largest possible number of links.
Several choices of the same size can exist.
An **ambiguity** here means that several choices remain possible, not that a physical object is identified.

![Entirely fictional diagram: three links possible without reuse, including one essential edge, then gates separating graph proof and conditional trial](../images/ambiguite-faisabilite.svg)

**Read without the image.** Fictional centres A and B can each connect to X or Y.
C connects only to Z.
Two three-link choices exist: A–X, B–Y, C–Z or A–Y, B–X, C–Z.
Edge C–Z belongs to both choices; it is essential.
This graph proof establishes no stellar identity.
The second part of the diagram requires the separate profile’s conditions before any fit.

## 2. Read the contract

| Field | REG-06 contract |
|---|---|
| Purpose | Establish association capacity, uniqueness and limits from retained votes |
| Deliverable | Checkable certificates, retained ambiguities, then conditional trial or explained stop |
| Completion criterion | Checked proofs and traced trial, or explicit refusal; success is not required |
| Steps | Reproduce the strict rule, study graphs, check conditions, retain outcome |
| Owner | Coordinator for code, computations and publication; documentation agent for this guide |
| Dependencies | Sealed REG-02 catalogues, REG-04 votes, REG-05 trace and provenance manifest |

The [REG-05 trace](TRACER-BUDGET-TRIANGLES.md) showed that the cap alone cannot explain every missing support.
A sufficiently large bound did not guarantee associations without reuse.
This step checks that constraint using links actually retained.
A mathematical proof about these links does not turn their geometric origin into independent physical identification.

## 3. Phase A: prove what graphs allow

The strict REG-04 rule stays unchanged.
A strict pair requires a unique reciprocal maximum of row and column.
The new diagnosis must exactly reproduce those pairs before continuing.

Two graphs are then studied separately.
The first retains all positive votes.
The second retains links simultaneously reaching a row and column maximum, including ties.
Ties become visible for diagnosis; they replace no previously admitted pair.

For each graph, computation provides a maximum-cardinality matching and an equally sized vertex cover.
A **vertex cover** touches every edge at one or both ends.
Together these form a **certificate**: proof that the stated maximum size is exact.
The matching proves that this size is possible; the cover prevents a larger size.
The program checks that every edge is covered.

Within the maxima graph, an edge is **essential** when every maximum-cardinality matching must contain it.
To check this, the program removes that edge and recalculates the possible cardinality.
If cardinality falls, the edge is essential.
Otherwise, another equally sized witness shows that the edge can be avoided.
A **witness** is an example choice proving a possibility within the graph.
This witness is not a newly admitted physical pair.

### Read the bound without confusing possibility and proof

The REG-05 bound counts centres supported before the cap, separately on each side.
The smaller count remains an upper bound, not a guarantee.
Exact cardinality also considers links and the prohibition on reusing a centre.
A sufficient cardinality still guarantees neither spatial distribution, an admissible model nor true identity.
Ties can leave several maximum matchings.

## 4. Phase B: a separate conditional profile

Phase B is authorized only when all its prerequisites hold.
The maxima graph must allow at least `30` pairs and more pairs than the historical strict rule.
It must also contain at least `10` essential edges.
Failure at this gate remains a refusal, without manufacturing additional links.

1. Before any fit, reserve `10` essential controls using the REG-03 spatial rule.
2. Check their presence in `6` cells and `4` quadrants.
3. Enumerate maximum matchings, limited to `1000` assignments.
4. If enumeration is incomplete, retain stop without choosing an assignment.
5. For each assignment, fit only training pairs.
6. Require at least `20` training associations within the native `3`-pixel radius.
7. Compare only training errors, then freeze the unique best choice.
8. After freezing, evaluate controls with unchanged `fit_controlled`.
9. If control refuses, retain that refusal without trying another choice.

An **assignment** here is a maximum matching proposed by the graph, not a moving-object trajectory.
Essential controls remain identical across all assignments.
Their positions produce no selection or tuning score.
However, they participated in earlier votes and geometric assignment.
This separation therefore proves neither absence of bias nor independent physical identity.

The score is the **training sum of squared residuals**, or SSE.
A **residual** measures the difference between a measured position and the position given by the model.
Squaring these differences and adding them gives the SSE.
A smaller SSE indicates better agreement on training data without qualifying controls.
No point is removed to improve this score.
Scores are considered equal with `rtol=atol=1e-12`.
This accounting tolerance handles floating-point computation; it is not a new astronomical admission threshold.
A tie for best score remains a refusal to choose.

The six historical gates remain `20` training pairs, `10` controls, median ≤ `0.75` pixel, p95 ≤ `1.5` pixels, `6` cells and `4` quadrants.
The median divides errors into two halves. The p95 gives the level reached by approximately `95` % of errors.
The association radius stays at `3` pixels.
The result remains conditional on geometric associations, even when all gates pass.

## 5. Repeat the entirely fictional example

**Prerequisites.** Use the [installed local copy](../../INSTALL.en.md) with its Python environment.
Run the following commands from the repository root in PowerShell.
The output directory must be new and under `local/`.
The demonstration is a development example, not a new public `gar` command.
Its votes and positions are fictional; they are not a Seestar photo or observation.

1. Open PowerShell at the project root.
2. If `local/reg06-demo` does not exist, run this block.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/vote_feasibility_demo.py --output local/reg06-demo
$LASTEXITCODE
```

3. Check retained files in the new directory.

```powershell
Get-Content -LiteralPath local/reg06-demo/result.json
```

**Expected result.** `result.json` contains `input_kind=synthetic`, proofs in `analysis` and the conditional outcome in `trial`.
Expected exit code is `0` for this completed example; an error does not become scientific success.
`truth.json` separately retains fictional truth after `result.json` is saved.
The program must retain ambiguities and refusals, even when a drawing suggests an association.
Existing output must be refused; do not delete old results to hide a trial.
Fictional truth is used after results are saved, never to choose an assignment.

### Find evidence within the JSON

`analysis.strict_pairs` retains strict-rule pairs.
`analysis.positive_graph` gives the positive-vote graph certificate.
`analysis.mutual_graph.certificate` gives the maxima certificate, with `cardinality`, `witness`, `cover_source` and `cover_reference`.
`essential` retains essential edges and certificates after removal.
`alternatives` retains witnesses avoiding other edges of the initial witness.
`unique_maximum` indicates whether this graph’s maximum is unique.
These fields establish no physical identity.

`trial.status` retains the conclusion of profile `training_only_tie_v1`.
`controls_used_for_selection=false` indicates that controls do not separate hypotheses.
`enumeration_complete`, `scores` and `selected_assignment` appear when the corresponding stage was reached.
An absent field is not a zero value or a successful stage.
`COM01_gate_passed` and `physical_identity_established` remain `false`.
The real report uses schema `gar-vote-feasibility-1` and keeps historical results separate.
`not_analyzed_no_saved_matrix` means that no saved matrix permits this analysis.
This status proves no absence of a star or physical vote.
An accepted example does not qualify the identity of real centres.

## 6. Preserve limits of real computation

Real computation reads only the four sealed JSON files specified by the plan.
Hashes, meaning file signatures, are checked before and after reading.
Provenance links must agree; a difference stops the trial.
Each JSON stays limited to `4` MiB and private outputs use a fresh directory without links.
Monitoring retains `600` seconds and a process below `4` GiB.
It requires free RAM above `1` GiB and more than `3` GiB of free disk space.

Votes, measured positions, reference, caps and historical results remain retained.
The REG-04 limits of `80` centres and `1000` triangle correspondences stay unchanged.
The `1000`-assignment cap is a separate limit, specific to phase B enumeration.
These limits apply to different objects and are not added together.
No FITS, USB, new detector, trajectory, external catalogue or COM-01 processing enters this batch.
The data have already been examined: the result remains exploratory.
Real details, coordinates, identifiers and reports stay private.

## 7. Troubleshoot without forcing a result

| Symptom | Action and checkable result |
|---|---|
| Different strict pairs | Retain stop without correcting historical votes |
| Inconsistent cover or cardinality | Retain certificate failure |
| Cardinality too small | Retain impossibility within this graph without manufacturing a pair |
| Insufficient essential edges | Keep phase B closed |
| Insufficient control distribution | Retain refusal before fitting |
| Truncated enumeration | Choose no assignment |
| Equal best SSE values | Retain ambiguity without using controls to break the tie |
| Final model refused | Retain refusal without a second assignment trial |
| Existing output directory | Choose another fresh directory for an authorized exercise |
| Apparently corresponding drawn star | Separate visual intuition from independent identity evidence |

## 8. Outcome of 1 January 2027

**Certificates delivered; real conditional trial not triggered.** The `145` targeted tests pass.
Sources are published at commit `64656fc` before real computation.
An exhaustive oracle compares the `512` possible graphs of size `3 × 3`.
Tests check certificates, essential edges, controls excluded from selection and refusals without another trial.
They also retain stops on tied scores or incomplete enumeration.

### Entirely fictional example

The example retains `29` strict pairs; maxima-graph cardinality reaches `30`.
It contains `29` essential edges but its maximum matching is not unique.
The `2` maximum assignments are completely enumerated before selection.
Training-only selection recovers the correct fictional edge without receiving truth.
The model reaches `accepted_conditional_on_pairs` with controls fixed before fitting.
This result proves no real physical identity or absence of bias.
Tests also perturb controls without changing assignment selection.

### General real outcome

Certificates are delivered and strict pairs exactly reproduced.
Within every analyzed retained positive graph, maximum cardinality equals the number of already retained strict pairs.
Resolving ties differently therefore cannot increase the capacity of these current graphs.
Maxima graphs are unique at graph level; this establishes no new physical identity.
The earlier local ambiguity provides no additional pair without reusing a centre.

Refused comparisons remain below required minima, even within the positive graph.
The separate profile retains `not_needed_or_ineligible`: no real hypothesis selection or new fit is performed.
The earlier conditional model and refusals remain retained.
This outcome says nothing about a star absent from the sky or links that were not retained.

The four JSON files stay unchanged and the trial finishes under monitoring.
No FITS, USB, analysis network or new parameter after the result is used.
Precise real counts, epochs, indices, coordinates and graphs stay private.
COM-01 is not executed and no natural recovery is qualified.

### Proposed next step, not executed

`REG-07` is proposed to establish exact capacity of the compatible graph before the cap.
REG-05 provided only a marginal bound at this stage, not constraints from every link.
No new trial, cap change or allocation is started before this proof.
The [current roadmap](../../ROADMAP.en.md) retains this proposal and criteria for the next contract.


# 113. Measure capacity before the cap — REG-07

**Purpose.** Determine whether excluded correspondences could increase the number of distinct pairs without changing the cap.
This step uses only local JSON catalogues and reports.
It opens no FITS and starts no new fit.
The [REG-07 guide](CAPACITE-AVANT-PLAFOND.md) provides definitions, contract, commands and troubleshooting.

## 113.1 Understand a small drawing

A compatible link guarantees no identified star.
An **injective matching** chooses links without reusing a centre on either side.
Its **exact capacity** is the largest possible number of links.
A **marginal bound** counts supported centres separately; it can overestimate this number.

![Fictional diagram: three supported centres on each side, but only two links possible without reuse](../images/capacite-avant-plafond.svg)

**Without the image.** After fictional selection, A connects to X and C connects to Y.
Before selection, B also connects to X and C can also connect to Z.
A and B share their only partner X.
Two links remain the maximum despite three supported centres on each side.
Diagram numbers describe no real data or demonstration output.

## 113.2 Repeat the fictional exercise

**Prerequisites.** A local repository copy, PowerShell and the Python environment from the [installation guide](../../INSTALL.en.md).
Use the repository root as the working directory.
The output directory must be new.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/precap_capacity_demo.py --output local/reg07-demo
```

**Expected result.** `local/reg07-demo/result.json` contains only fictional geometries and their certificates.
Expected exit code is `0` when the exercise completes.
This code attests to no scientific discovery.

2. Open the saved result.

```powershell
Get-Content -LiteralPath local/reg07-demo/result.json
```

**Expected result.** Cases `translated` and `reflected` describe a shift and a reflection as in a mirror, respectively.
The orientation filter remains active; lengths alone are insufficient.

3. Compare before and after capacities within each case.

**Expected result.** After capacity never exceeds before capacity.
The **witness** shows a possibility within the graph.
The **vertex cover** touches every link and has the same size as the witness.
Together they prove maximum cardinality without admitting a physical pair.

## 113.3 Respect the decision

Before capacity below `30` closes this path for these same centres and compatibility.
Capacity of at least `30` qualifies neither coverage, identity nor residuals.
No REG-07 result authorizes a new fit.
Historical thresholds and caps stay unchanged; COM-01 is not executed.

**Diagnosis complete; the `193` targeted tests pass.**
Votes, incidences and after-cap capacities are reproduced; before-cap certificates are checked.
Every examined refused comparison remains below the necessary `30` pairs, even before the cap.
The cap removes some possibilities, but another allocation is insufficient for these same centres and rules.
An apparently sufficient marginal bound ignored shared partners.
This path is closed for the studied comparisons, without a general conclusion about all Seestar photographs.
No new model is calculated; all six JSON files stay intact and real details stay private.

**Proposed next step, not executed.** Prepare local windows or frames with more distributed and compatible centres.
A window here is a group of nearby frames chosen for a limited trial.
A new trial will need its own contract; REG-07 forces no pair and starts no COM-01 processing.
Real details stay private and comparisons without matrices do not become zero values.
The [REG-07 roadmap](../../ROADMAP.en.md#reg-07--exact-capacity-before-the-cap-1-january-2027) retains the contract and next gate.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No accessibility compliance, independent scientific validation or child trial is announced.


# 114. Prepare a local window — REG-08

**Purpose.** Identify a documented window to prepare a future trial without opening photographs.
A **window** here groups eight nearby frames already described in local reports.
A **frame** is an image taken during an exposure.
The [REG-08 guide](FENETRES-LOCALES-PREPAREES.md) gives definitions, criteria and troubleshooting.

## 114.1 Distinguish evidence

A count provides a number without positions.
Positions permit examination of centre distribution without proving correspondences.
Metrics describe a previous model bound to its window and reference.
A **metric** is a value describing an outcome, such as a position error.
None of these elements permits adding profiles or frames to reach the required count.

![Fictional diagram: counts, positions and metrics are three distinct evidence levels before a future contract](../images/fenetres-locales-preparees.svg)

**Without the image.** One box retains centre counts, another their positions and a third the model metrics.
Selection requires eight frames and seven nonidentity models satisfying the six recorded criteria.
It prepares a future contract without starting image computation.
The drawing represents no photograph or real output.

## 114.2 Repeat the fictional exercise

**Prerequisites.** A local repository copy, PowerShell and the Python environment in the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/window_readiness_demo.py --output local/reg08-demo
```

**Expected result.** `local/reg08-demo` contains fictional inputs and their JSON result.
Expected exit code is `0` when the exercise completes.
This code certifies no scientific discovery.

2. Open the saved result.

```powershell
Get-Content -LiteralPath local/reg08-demo/result.json
```

**Expected result.** `W-rich` retains `prepared_evidence`; `W-concentrated` and `W-incomplete` retain `not_prepared`.
These names identify fictional inputs, not sky fields.
Positions and model metrics are declared inputs, not detector or fit outputs.
No model is calculated and no photograph is opened.

3. Compare reasons for the fictional windows.

**Expected result.** An exploratory model stays exploratory.
An identity reference stays separate from controls.
A missing value stays unknown; it does not become zero.

## 114.3 Respect the scope of the result

The six criteria retain 20 training pairs, 10 controls, a maximum median of 0.75 pixel and a maximum percentile 95 of 1.5 pixels.
Controls must cover six cells and four quadrants.
The 1000-candidate cap, first 80 centres and 3-pixel radius remain unchanged.
Centre positions are not yet control-star pairs.
Historical metrics revalidate neither matrices, stars, clock nor astrometry.

Selection follows lexical context order, then window identifier.
A preparatory selection still requires copy and metadata checks within a future contract.
If no window has the necessary evidence, the result retains that absence and its reasons.
**Preparation complete; the `250` targeted and historical tests pass.**
One local eight-frame window is proposed from its saved model evidence.
Seven nonidentity models satisfy recorded criteria, strict flags, reference binding and partition checks.
No registration, matrix, stellar identity or clock has been revalidated.
One oversized report stays unread; its contents remain unknown and no limit is raised.
Read inputs stay unchanged and real details stay private.

**Proposed next step REG-09, not executed.** Locate selected copies through local manifests and hashes.
Their metadata and bounded replay contract still require verification before image computation.
REG-07 refusals stay retained; no FITS, USB, new model or COM-01 processing is started.

The [REG-08 roadmap](../../ROADMAP.en.md#reg-08--identify-documented-local-windows-1-january-2027) retains the contract and next gate.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No accessibility compliance, independent scientific validation or child trial is announced.


# 115. Verify copies and seal the replay — REG-09

**Purpose.** Verify the eight copies retained by REG-08 and prepare a reproducible registration recipe.
A **frame** is an image taken during an exposure.
A **window** here groups eight frames already selected.
The [REG-09 guide](CONTRAT-REJEU-LOCAL.md) gives definitions, rules and troubleshooting.

## 115.1 Understand the checks

A **manifest** lists authorized files and their expected hashes.
A **hash** is a summary calculated from a file’s bytes.
The **primary HDU** is the first FITS part; it here has number `0`.
The **header** retains information about acquisition.

![Fictional diagram: eight local copies, hashes and headers, compatibility, then a sealed contract or a stop](../images/contrat-rejeu-local.svg)

**Without the image.** Eight copies enter identity and header verification.
The program checks configuration and declared frame order.
Agreement prepares a recipe; disagreement retains its blocking reason.
The recipe starts no pixel computation.
The drawing represents no photograph or real output.

REG-09 reads bytes for hashes and opens each header once, read-only.
It decodes no pixel values and does not access `.data`.
Previous source paths remain labels; no USB access is used.

## 115.2 Repeat the fictional exercise

**Prerequisites.** A local repository copy, PowerShell and the Python environment from the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/replay_contract_demo.py --output local/reg09-demo
```

**Expected result.** `local/reg09-demo` contains eight entirely fictional FITS files and their verification evidence.
Expected exit code is `0` if the contract is ready, or `2` if preparation remains blocked.
This code attests no scientific discovery.
Toy pixels and metrics are declared inputs, without a detector or fit.
Outputs are under `prepared/`, separate from fictional FITS under `inputs/copies/`.

2. Open the saved result.

```powershell
Get-Content -LiteralPath local/reg09-demo/prepared/result.json
```

**Expected result.** Copies retain their hashes and metadata are compared with cached cards.
A blockage retains its reason; no frame is replaced to continue.

3. If the state is `ready_for_future_replay`, display the contract hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg09-demo/prepared/contract.json
```

**Expected result.** The `Hash` field matches `contract_sha256`, ignoring letter case.
Do not replace the expected hash if it differs.

4. Compare contract limits with the guide.

**Expected result.** Eight frames, their order, reference and historical parameters remain fixed.
No detector or fit has run.

## 115.3 Respect result scope

A readable declared time qualifies neither the clock nor UTC.
Times must increase on the same declared date, with gaps at most `1800` seconds.
A conforming copy proves neither stellar identity nor valid registration.

A ready contract retains a recipe for a separate next step.
The six gates and `1000`-hypothesis cap stay unchanged.
No candidate search or COM-01 processing occurs in REG-09.
**Preparation complete; all `307` targeted and historical tests pass.**
Eight copies are located by hash and primary HDU `0` in local manifests.
Their eight headers conform to retained cards and expected configuration.
Order, declared date and gaps between frames satisfy the contract.
Copies and the JSON chain stay unchanged.

The result is `ready_for_future_replay`, without a blocking reason.
The contract is `sealed_not_executed` and its hash is checked.
No pixel is decoded, no fit runs and no FITS write or USB read occurs.
Real details remain private; UTC, matrices and astrometry remain unqualified.

**Proposed next step REG-10, not executed.** Replay one bounded window from the sealed contract.
Retain historical functions `detect` and `fit_registration`, their parameters and refusals.
No moving-object search or COM-01 processing would be part of that trial.

The [REG-09 tracking section](../../ROADMAP.en.md#reg-09--verify-copies-and-seal-the-replay-1-january-2027) retains the contract and next gate.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.
No accessibility compliance, independent scientific validation or child trial is claimed.


# 116. Replay historical registration — REG-10

**Purpose.** Recompute stellar centres and seven registrations for one window of eight verified copies, without searching for moving objects.
The [REG-10 guide](REJEU-RECALAGE-HISTORIQUE.md) gives the contract, terms, limits and troubleshooting.
Historical functions and thresholds stay unchanged.

## 116.1 Understand the steps

**Registration** finds a rotation and shift to superimpose two images.
The first frame remains the **reference**, the image supplying the common coordinate system.
It is not a successful control.

![Fictional diagram: eight fixed copies, detection, seven registrations, frozen outcomes then historical comparison](../images/rejeu-recalage-historique.svg)

**Without the image.** The loader checks headers and decodes each copy once.
The detector measures centres in all eight frames.
If a detection fails, fitting stays blocked.
Otherwise, seven independent trials compare other frames with the first.
New outcomes are frozen before comparison with previous models.
Saved models do not supply the new calculation.

**Training** pairs calculate a model; **control** pairs then measure its errors.
Six criteria retain `20` training pairs, `10` controls, `0.75` and `1.5` pixels, `6` cells and `4` quadrants.
The guide defines each term and distinguishes these criteria from other retained parameters.

## 116.2 Repeat the fictional exercise

**Prerequisites.** A local repository copy, PowerShell and the Python environment in the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/registration_replay_demo.py --output local/reg10-demo
```

**Expected result.** Eight fully synthetic FITS files exercise the actual historical detector and registration.
No user's photograph is used in this exercise.
True shifts stay separate from calculated outcomes.

2. Display states of all eight frames.

```powershell
(Get-Content -LiteralPath local/reg10-demo/run/result.json -Raw | ConvertFrom-Json).replay.frames |
    Select-Object epoch, detection_status, model_status
```

**Expected result.** Each frame retains measured centres or a refusal reason.
A detection failure blocks fitting without changing profile.

3. Display the complete result.

```powershell
Get-Content -LiteralPath local/reg10-demo/run/result.json
```

**Expected result.** The first frame remains a separate identity reference.
Successful and refused trials stay recorded without automatic retry.

4. Display the frozen-result hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg10-demo/run/replay.json
```

**Expected result.** Field `Hash` matches `replay_sha256`, ignoring letter case.

5. Read `comparison.frames` in the displayed complete result.

**Expected result.** Agreements, numerical differences and verdict changes are distinguished.
No historical result is replaced.

## 116.3 Limit the conclusion

Success concerns only relative stellar registration of this window.
It qualifies neither UTC, absolute astrometry nor a natural object.
No moving-object search, external catalogue, USB access or COM-01 processing belongs to this step.
Copies are read, never modified; real details stay private.

**Fictional outcome.** Eight detections and seven fits succeed; all seven synthetic models are accepted.
**Bounded real outcome.** Eight copies are each decoded once; eight detections and seven registrations complete.
All seven models meet the six historical criteria and reproduce the saved models exactly.
Numerical differences are zero; the first frame stays an identity reference and does not count as a successful control.
The result is frozen before comparison; copies, inputs and historical reports stay intact.
Resource limits were respected; all `388` targeted and historical tests pass.
Success concerns relative registration without any new candidate, UTC qualification or absolute astrometric qualification.

**Proposed next gate: REG-11.** Check the common field, then run a bounded search for passages in this window.
The **common field** is the sky area present in every selected frame.
The trial requires a new mandate and a published plan; no additional search has run.
The [REG-10 tracking](../../ROADMAP.en.md#reg-10--bounded-historical-registration-replay-1-january-2027) retains criteria and the next gate.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
No accessibility compliance, independent scientific validation or child experience is announced.


# 117. Search for passages in eight frames — REG-11

**Purpose.** Search for passage proposals in the local window whose relative registration was checked by REG-10.
The [REG-11 guide](RECHERCHE-PASSAGES-BORNEE.md) gives terms, parameters, limits and troubleshooting.
A **proposal** remains a signal to review, not an identified object or discovery.

## 117.1 Understand the path

**Frozen models** are the rotations and shifts retained after REG-10.
They supply the common coordinate system without a new stellar fit.
The eight copies and their order stay unchanged.

![Fictional diagram: eight copies and frozen models, common field, three historical profiles, retained results and refusals](../images/recherche-passages-bornee.svg)

**Without the image.** The program checks copies and decodes each one once.
The `2 × 2` block average keeps invalid blocks masked.
The **common field** is the geometric intersection of images, with a margin of `16` native pixels.
The `point` and `diffuse` profiles link centres in this area.
The `streak` profile searches for segments within each frame.
Proposals, completed searches without proposals and refusals stay separate.

A **native pixel** belongs to the original coordinate system; a reduced pixel combines a `2 × 2` block.
A distance of `1.5` reduced pixels equals `3` native pixels.
Reduced centre `(x, y)` corresponds to native centre `(2*x + 0.5, 2*y + 0.5)`.
Centres are mapped analytically; pixels are not interpolated.
A mapped position does not constitute a new independent measurement.

## 117.2 Repeat the fictional exercise

**Prerequisites.** A local repository copy, PowerShell and the Python environment in the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/passage_search_demo.py --output local/reg11-passage-demo
```

**Expected result.** Eight fully synthetic frames exercise the historical search functions.
No user's photograph is used in the exercise.
The known answer stays separate; `truth.json` is written after prediction.

2. Display a result summary.

```powershell
$result = Get-Content -LiteralPath local/reg11-passage-demo/search/result.json -Raw | ConvertFrom-Json
$result.search | Select-Object status, proposal_count, search_complete, stellar_detector_calls, registration_fit_calls
```

**Expected result.** The summary displays `complete`, `1`, `True`, `0` and `0` for this verified fictional exercise.
The complete result also keeps common coverage and each profile state.
An incomplete search does not become a complete negative result.

3. Display the frozen-result hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg11-passage-demo/search/search.json
```

**Expected result.** Field `Hash` matches `search_sha256` in the complete result, ignoring letter case.
File `search/progress.json` keeps recorded steps.

## 117.3 Understand outcomes and limits

Thresholds stay at five times noise according to each profile's historical statistics.
Caps remain `500` positions per frame and `100000` hypotheses.
Association needs at least three frames and a seed pair spanning half the total duration.
A **seed pair** supplies the first path tried.
Other speeds, distances, filters and rules remain those in the guide.

A reached cap means an incomplete search, not absence of objects.
An empty common field blocks multi-frame profiles; individual `streak` outcomes remain separate.
A trail can come from a satellite, an aircraft or an artifact.
An **artifact** is a signal caused by the image or processing.

**Fictional exercise executed.** All three profiles complete; one `point` proposal matches the known point in all eight frames.
The `diffuse` and `streak` profiles propose nothing in this exercise.
The maximum departure from the known answer stays below `0.14` native pixel.
The artificial point is placed away from stars; this favourable scene does not measure real sensitivity.

**Bounded real trial completed.** All three historical searches completed; unconfirmed proposals remain in private reports.
They are not presented as identified objects or discoveries.
The proposals reproduce those already recorded for this window; no new distinct signal is established.
JSON verification checked common coverage, coordinates and residuals without another FITS read.
Copies and JSON inputs remain intact, without new stellar detection or registration fitting.
Thresholds, engines and caps stay unchanged; all `489` targeted and historical tests pass.
A synthetic recovery checks one software case; it does not alone qualify real photographs.
Real reports and observation details stay private under `local/`.
Copies are read, never modified; no USB or external catalogue is used.

UTC means Coordinated Universal Time; it remains unqualified.
**Absolute astrometry** links positions to celestial coordinates; it also remains unqualified.
No shift-and-stack, physical identification or COM-01 execution belongs to this step.
A proposal needs review before any scientific conclusion.

**Proposed REG-12, not executed.** Examine frozen proposals, their previous records and possible artifacts in a bounded visual review.
Do not rerun the detector, change thresholds or identify objects.
This next step needs its own mandate and published plan.

The [REG-11 tracking section](../../ROADMAP.en.md#reg-11--bounded-passage-search-1-january-2027) retains requirements, tests and the next gate.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
No general compliance, independent scientific validation or child experience is claimed.


# 118. Review proposals without rerunning the search — REG-12

**Goal.** Read frozen REG-11 proposals and inspect a limited visual sample.
The [REG-12 guide](REVUE-VISUELLE-PROPOSITIONS.md) gives terms, rules, limits and troubleshooting.
A **proposal** is a signal to review, not an identified object or discovery.

## 118.1 Understand registry and review

The **registry** retains all proposals and their positions.
A **card** presents useful images for one proposal.
A complete registry does not mean that every card has been inspected.
Visual selection is fixed before reading pixels, with at most `12` cards.
Other proposals remain in the registry with visual review deferred.

![Fictional diagram: complete registry, selection of at most twelve cards, eight frames per card and cautious review](../images/revue-visuelle-propositions.svg)

**Without the image.** Proposals and models stay frozen.
The program describes shared detections, then selects cards using a retained rule.
Streaks come first; frame support, residual and identifier follow.
A **residual** is the departure from the previously calculated path.
Each card shows all eight frames, including those without a retained proposal position.
It retains unmarked native, marked native and registered views.

Shared detections use exact profile/frame/index identity.
They do not automatically become the same physical object.
The first-frame neighbour describes the same profile, without a new distance gate.
It proves neither a fixed star, identity nor false positive.

## 118.2 Repeat the fictional exercise

**Prerequisites.** A local repository copy, PowerShell and the Python environment from the [installation guide](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/proposal_review_demo.py --output local/reg12-review-demo
```

**Expected result.** Images and positions are entirely fictional.
The program calls no detector and recalculates no model.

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

## 118.3 Read images without inventing a measurement

A **frame** is an image taken during one exposure.
A frame without a recorded position remains visible as context; it receives no invented detection.
A **crop** is the region displayed around a proposal.
It remains shared across frames; each image is not recentered on the proposed point.
**Contrast** makes intensities easier to read and stays shared across views.

**Interpolation** calculates values to draw a view.
It changes neither the FITS file nor the source position.
Circles locate positions; their radius is not an uncertainty.
The unmarked native view avoids hiding a signal beneath a circle.

1. Open the static sheet before the GIF.

**Expected result.** All eight frames and contexts without retained positions are visible.

2. Compare the unmarked view with the marked view.

**Expected result.** The circle is not the only evidence consulted.

3. Record observations and unknowns.

**Expected result.** The note names viewed media and leaves source positions intact.

GIF playback uses an artificial cadence of `700` milliseconds per frame.
This cadence represents neither the real frame interval nor a physical speed.
Apparent motion must be reread on the static sheet.
A trail may come from a satellite, aircraft or artifact.
An **artifact** is a signal produced by the image or processing.

## 118.4 Keep limits and outcomes

Historical thresholds, engines and caps remain unchanged.
Review calls no detector, new fit or temporal search.
The eight copies are read, never modified; no USB or external catalogue is used.
Real reports, images and detailed conclusions stay private under `local/`.
A reached cap retains a refusal; it does not establish that objects are absent.

**Fictional exercise executed.** Three cards were generated and their sheets inspected.
The supplied trail appears only in the fourth frame; all other frames remain visible as context.
A bright source stays fixed while its supplied markers drift.
The synthetic moving point remains visible in frames three and six, without a retained proposal position.
All three GIFs contain eight frames at `700` milliseconds each; files were checked.
These supplied positions do not demonstrate detector recovery.

**Bounded real review completed.** The selected sample's static sheets were inspected by the Codex coordinator.
An isolated linear trace remains unidentified.
Reviewed point associations remain ambiguous near compact or neighbouring sources.
No distinct natural mover is established; other proposals remain visually deferred.
Copies, inputs, models and source proposals remain intact, without new detection or fitting.
All `547` software tests pass; one expected warning concerns a truncated fictional FITS file.
Private visual notes remain separate from the frozen registry.
Internal Codex inspection is neither human inspection nor independent scientific validation.
The generator retains `human_review_performed=false`.
GIF structure and cadence are checked; no complete animated playback is claimed.

A produced card is not an inspected card.
A visual observation does not alone confirm identity.
UTC means Coordinated Universal Time; it remains unqualified.
**Absolute astrometry** links positions to celestial coordinates; it also remains unqualified.
No new search, external identification or COM-01 execution belongs to this step.

**Proposed REG-13, not executed.** Extend visual review to deferred proposals in successive batches of at most twelve cards.
Fix each batch's membership before reading, without rerunning detectors or changing thresholds and caps.
Retain unknowns. This extension needs its own mandate and published plan.

The [REG-12 tracking section](../../ROADMAP.en.md#reg-12--bounded-visual-proposal-review-1-january-2027) links requirements, tests and outcomes.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
No general compliance, independent scientific validation or child experience is claimed.


## 119. Continue review in batches without a new search — REG-13

The [REG-13 guide](REVUE-PROPOSITIONS-DIFFEREES.md) explains continuation and retained files.
A **proposal** is a signal to examine; it is not an identified object or discovery.
A **frame** is an image taken during an exposure.
A **batch** contains at most twelve cards here.

### 119.1. Understand continuation

REG-12 retains the complete registry and observations from its sample.
REG-13 prepares proposals whose review remains deferred.
A generated card alone cannot establish that its images were inspected.
The program checks previous observations, their registry and hashes of consulted sheets.
A **hash** summarizes file bytes to check that they stay unchanged.
Without sufficient provenance, continuation stays blocked.

A **partition** divides remaining work without repetition.
Batches are fixed before pixels are read, using retained historical ranking.
Each batch contains at most twelve cards; every card keeps all eight epochs.
One mandate and published plan cover this extension and its successive batches.
Historical thresholds, engines and results stay unchanged; no detector or fitter is rerun.

![Fictional continuation diagram: history, capped batches, eight epochs, atlases and linked observations](../images/revue-propositions-differees.svg)

**Read without the image.** Check history, fix every batch, then generate their views successively.
Atlases group at most four cards, with all eight epochs for each.
Notes distinguish generated media, consulted media and unknowns.
The diagram shows no real photograph or conclusion.

### 119.2. Repeat the fictional exercise

**Prerequisites.** Use the repository root, PowerShell and the environment from the [installation guide](../../INSTALL.en.md).
If output exists, choose another new directory.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/review_batches_demo.py --output local/reg13-review-demo
```

**Expected result.** The exercise declares `29` proposals and simulates `12` previously inspected cards.
The remaining `17` form two batches of `12` and `5` cards.
This history contains fictional hashes, not evidence of previous real inspection.
Copies of one proposal do not represent that many objects or recoveries.

2. Display the summary.

```powershell
$summary = Get-Content -LiteralPath local/reg13-review-demo/summary.json -Raw | ConvertFrom-Json
$summary.partition | Select-Object source_proposal_count, remaining_count | Format-List
$summary.batches | Select-Object batch_id, generated, status, copies_unchanged | Format-Table
```

**Expected result.** Both batches show `complete`, their card counts and unchanged copies.
Each batch decodes the same eight images once; the exercise totals sixteen working decodes.

3. Display the partition hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg13-review-demo/B001/batch-plan.json
```

**Expected result.** `Hash` matches `partition_sha256` in `B001/result.json`, ignoring letter case.
`summary.json` keeps the complete partition; `B001/batch-plan.json` retains its copy frozen before pixels.
Files `B001/result.json` and `B002/result.json` retain each batch.
Their schema is `gar-review-batch-run-1`.
`gallery.gallery.generated_count` counts generated cards; `gallery.atlases` links their atlases.
Sheets and GIFs are in `B001/gallery/`, then the next batch's directory.
Names `card-01.png` and `atlas-01.png` restart in each batch.
`coordinator_visual_review_performed=false` and `human_review_performed=false` remain generator states, not later observations.
Review notes stay separate.

### 119.3. Read without inventing motion

An **atlas** shows reduced views from several cards.
Detailed sheets remain available.
An epoch without a retained position remains visible as context.
This means neither no detection in the catalogue nor no object in the image.

Unmarked native and marked aligned views help compare signal and marker.
A moving marker does not prove that the luminous source moves.
Crop and contrast stay shared; interpolation serves display only.
GIF playback uses an artificial cadence of `700` milliseconds per epoch.
It shows no real physical speed.

1. Open every atlas in the batch.

**Expected result.** All eight epochs remain visible for every proposal.

2. If a detail stays ambiguous, open its detailed sheet.

**Expected result.** The reader distinguishes the reduced view from the consulted sheet.

3. Record the media, hash and unknowns.

**Expected result.** The note stays separate from proposals and changes no source measurement.

Atlas inspection is not full native-resolution reading.
It proves neither absence of faint movers nor astronomical identity.
The Codex coordinator provides internal review, not human inspection or independent validation.

### 119.4. Keep limits visible

Each batch retains caps: twelve cards, eight copies, four external JSON inputs and historical read budgets.
Monitoring remains limited to `600` seconds and less than `4` GiB of memory per batch.
It requires more than `1` GiB of free RAM and more than `3` GiB of free disk.
Batches run successively; interruption retains its trace without automatic retry.
Real images and detailed notes stay private under `local/`; no USB or external catalogue is used.

**Fictional exercise executed.** Both batches generate cards and atlases with unchanged copies.
Simulated history is not evidence of previous real inspection.
One atlas and one sheet were opened; GIF structures keep eight frames at `700` milliseconds.

**Real batch review completed.** Every deferred proposal in the selected window was examined through atlases.
The partition is covered once, without repeating the previously inspected REG-12 sample.
Review concerns reduced views; detailed sheets remain available, without all being declared opened.
At the consulted resolution, no distinct natural mover is established.
Contexts show persistent compact or neighbouring sources, noise and contrast variation.
Linear structures remain unidentified; no new object or distinct candidate is claimed.
Absence of faint movers is not demonstrated.

Private Codex coordinator notes are linked to atlases and remain separate from source proposals.
They constitute neither human inspection nor independent validation.
Copies, JSON inputs, models, source decisions, thresholds and caps remain intact.
No new detector, fit, USB access or analysis network.
One launch was refused before FITS access because of embedded-manifest line endings.
Exact bytes were preserved without changing partition or parameters; the trace remains available.
All `574` tests pass; one expected warning concerns a deliberately truncated fictional FITS.

UTC and absolute astrometry remain unqualified.
No identification, new search or COM-01 operation is claimed.

**Proposed REG-14, not executed.** Prepare a natural positive control on the local known-comet window.
A **positive control** checks whether the method recovers a known signal under its planned conditions.
Check eligibility from authorized local evidence, then fix parameters before the trial.
No new catalogue query, USB read or general survey is planned.
No comet recovery is claimed; this preparation needs its mandate and plan.

The [REG-13 tracking section](../../ROADMAP.en.md#reg-13--deferred-proposal-review-in-batches-1-january-2027) links requirements, tests and outcomes.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
No general compliance, independent validation or child experience is claimed.


## 120. Check the comet positive control — REG-14

**Goal.** Distinguish a feasible positive control from a blocked search before drawing a conclusion about the comet.
A **frame** is an image recorded during an exposure.
A **positive control** checks whether a method recovers a known signal under its intended conditions.
This step accompanies `0.17.0-alpha.55`, Python equivalent `0.17.0a55`.
The [REG-14 guide](CONTROLE-POSITIF-COMETE.md) details gates and refusals.

![Fictional diagram: linked evidence, checked copies, historical gates, eligibility separate from recovery](../images/controle-positif-comete.svg)

**Read without the image.** Evidence and copies are checked without decoding pixels.
Registration models are reread against their historical gates.
A missing value remains unknown; missing controls do not mean zero residual.
The identity reference is not an independent control.
A blocked search does not prove a missed comet.

### Repeat the fictional exercise

**Prerequisites.** Use the repository root and the [installation guide’s environment](../../INSTALL.en.md).
Exercise metrics are supplied; no real FITS, detector or fitting is used.

1. Run this demonstration.

```powershell
.venv/Scripts/python.exe -B examples/comet_readiness_demo.py | ConvertFrom-Json | Set-Variable -Name reg14Exemple
```

**Expected result.** Variable `reg14Exemple` contains two fictional cases; `synthetic_only` is `True`.

2. Display the eligible fictional case.

```powershell
$reg14Exemple.ready | Format-List status, eligible_for_separate_trial, recovery_trial_executed
```

**Expected result.** `status` is `ready_for_separate_trial`, eligibility is `True`, and trial execution is `False`.

3. Display the blocked fictional case and its unknown median.

```powershell
$reg14Exemple.blocked | Format-List status, eligible_for_separate_trial, comet_missed
$reg14Exemple.blocked.frames[1].evidence.gates.median_max_pixels | Format-List status, observed
```

**Expected result.** `status` is `blocked_prerequisites` and eligibility is `False`; `comet_missed` remains empty (`null`).
The median retains state `unknown` and its value remains empty (`null`), rather than zero.

### Understand the scope

**Fictional exercise executed.** The eligible and blocked cases give the expected states.
Both retain `recovery_trial_executed=false`, `comet_missed=null` and `natural_recovery_qualified=false`.
Metrics are supplied for the exercise, without images or fitting.

**Real verification completed, positive control blocked.** Local copies and evidence match sealed inputs.
Retained models do not satisfy strict registration prerequisites.
Missing controls and their undefined residuals remain explicitly retained.
Dependent profiles are therefore not evaluated as an executed recovery trial.
This result does not mean that the comet was missed.

Before/after hashes agree; copies and JSON inputs remain intact.
No FITS is opened for decoding; no new detection or fitting is run.
Exit code `2` here retains the expected refusal; the guard reports no limit overrun.
It means neither a scientific error relabelled as success nor absence of a comet.
Code `0` describes complete eligibility with intact copies, not recovery.
An invalid input causes failure with code `1`.
Thresholds and caps remain unchanged, without USB access or external catalogue.
All `85` targeted tests pass; they check software and provenance, not astronomical recovery.

Detailed conclusions and real paths stay private.
No new candidate, qualified natural motion or successful positive control is claimed.

**Proposed REG-15, not executed.** Examine a local comet window with closer times, using the existing manifest.
Fix selection before the trial, without new thresholds or catalogue.
This step needs its mandate and plan before execution.

The [REG-14 tracking section](../../ROADMAP.en.md#reg-14--natural-positive-control-eligibility-1-january-2027) links requirements, tests and outcomes.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
No general compliance, independent validation or child experience is claimed.


## 121. Try more closely spaced comet frames — REG-15

[Complete illustrated guide](POSES-COMETE-RAPPROCHEES.md).

**Goal.** Select eight closely spaced local frames before pixels, then check their historical registration.
A frame is an image; the window is the ordered group of eight frames.
The manifest retains header cards and local paths.
The program orders `DATE-OBS`, then hashes; it keeps the first eight distinct frames.
It does not choose a window by its future scores.
An incompatibility retains a refusal, without changing selection after the outcome.
The first frame defines the reference; it is not a successful independent control.

![Fictional diagram: manifest, first eight frames, sealed selection and historical registration](../images/poses-comete-rapprochees.svg)

**Read without the image.** Selection is fixed before pixels.
Copies are checked, then eight detections and seven historical trials run.
Every result or refusal is retained; admission does not mean a recovered comet.

**Prerequisites.** Local repository, PowerShell and the [installation guide environment](../../INSTALL.en.md).
Start at the repository root and choose a new output directory.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/close_comet_window_demo.py --output local/reg15-window-demo
```

**Expected result.** The command completes with exit code `0` and creates a new directory containing entirely synthetic data.
The stellar field is invented; no personal photograph supplies a background.
The program selects eight frames from the fictional manifest, then actually runs the historical functions.
It adds no comet and checks no natural recovery.

2. Display the fictional check results.

```powershell
$result = Get-Content -LiteralPath local/reg15-window-demo/run/result.json -Raw | ConvertFrom-Json
$result | Select-Object eligible_for_separate_recovery_trial, copies_unchanged, decoded_frames, comet_recovered, recovery_trial_executed
$result.replay | Select-Object status, detector_calls, fit_calls, registration_passed
```

**Expected result.** Fields display `True`, `True`, `8`, `False` and `False`.
Replay displays `registration_complete`, `8`, `7` and `True`.
These values describe eligibility for a future trial, eight intact copies and no executed recovery.
The first reference does not count as an independent control.

3. Display the frozen replay hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg15-window-demo/run/replay.json
```

**Expected result.** `Hash` matches `replay_sha256` in the result, ignoring letter case.
`run/selection.json` retains selection written before pixels.
`run/replay.json` retains the frozen replay; `run/progress.json` retains recorded stages.
The result schema is `gar-close-comet-run-1`.
Exit code `2` retains registration refusal; invalid input returns code `1`.

**Fictional exercise executed.** Eight stellar detections and seven registration trials complete.
All seven models satisfy historical gates and copies remain intact.
This success on a fictional stellar field demonstrates no comet recovery.

Gates remain `20` training matches, `10` controls, median `0.75` and 95th percentile `1.5` native pixels.
Controls occupy at least six cells and all four quadrants.
Other historical parameters and caps stay unchanged.
An unknown departure does not become zero.
Limits are one window, eight frames, an `8` MiB manifest and `32` MiB per copy, `256` MiB combined.
The guard remains `600` seconds, memory below `4` GiB, free RAM above `1` GiB and disk above `3` GiB.
Copies stay intact; no USB, catalogue, target region, injection or moving-object search.
Real media and details stay private; UTC and absolute astrometry remain unqualified.

**Real trial completed, registration refused.** The closely spaced window was selected and sealed before pixels.
The historical stellar detector and registration trials were executed.
Models remain refused: training and control counts, plus their spatial coverage, do not meet the gates.
Matched controls are present, but their count remains insufficient.
Acceptable residual departures do not compensate for insufficient counts or coverage.
Copies and manifest remain intact; no threshold or cap changed.
Exit code `2` retains this expected refusal; the guard reports no resource stop.
No moving-object profile, comet search or recovery trial was executed.
This result does not mean the comet was searched for and missed.
All `115` targeted and historical tests pass; they check software, not astronomical recovery.

**Proposed REG-16, not executed.** Examine reserved-star counts from retained JSON and historical rules.
Check whether available control stars can satisfy the unchanged gates.
Do not confuse source-star partition with reference-star identity.
This descriptive check adds no threshold and reruns no fit.
Its mandate and plan must precede execution.

The [REG-15 tracking section](../../ROADMAP.en.md#reg-15--closely-spaced-comet-window-1-january-2027) retains requirements and outcomes.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
No general compliance, independent validation or child experience is claimed.


## 122. Understand control capacity — REG-16

The [full REG-16 guide](CAPACITE-CONTROLES.md) explains reserve, matches and coverage.
The program rereads only JSON and frozen models, without FITS, detection or fitting.
A small reserve can block a gate; sufficient reserve does not guarantee admission.

![Fictional diagram: one-quarter reserve and capacity distinct from success](../images/capacite-controles.svg)

**Read without the image.** With `39` centres, the reserve is `9`; with `40`, it is `10`.
These fictional examples are not new detector limits.

### Repeat the fictional exercise

Start from the repository root with the environment in the [installation guide](../../INSTALL.en.md).
The output directory must be new.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/control_capacity_demo.py --output local/reg16-capacity-demo
```

**Expected result.** The new directory contains `39.json`, `40.json` and `reused-reference.json`.
Centres and models are declared for the exercise; they do not come from astronomical observations.
No FITS is read and no fit is performed.

2. Compare the two capacities.

```powershell
$cases = '39', '40' | ForEach-Object { Get-Content -LiteralPath ('local/reg16-capacity-demo/' + $_ + '.json') -Raw | ConvertFrom-Json }
$cases | Select-Object status, all_recorded_capacity_bounds_allow_counts, minimum_source_centres_for_ten_reserved_controls
```

**Expected result.** Both statuses are `audit_complete`; capacities are `False`, then `True`.
The calculated minimum is `40` in both cases.
These statuses describe counts, not admission or recovery.

3. Read the reused-reference case.

```powershell
$reuse = Get-Content -LiteralPath local/reg16-capacity-demo/reused-reference.json -Raw | ConvertFrom-Json
$reuse.frames[1] | Select-Object reference_indices_shared_between_groups, reference_union_count, reference_capacity_alone_is_not_global_bound | Format-List
```

**Expected result.** The shared-reference list is nonempty; the union contains `30` indices.
`reference_capacity_alone_is_not_global_bound` is `True`.
This case deliberately repeats coordinates between source groups; it does not imitate a real stellar field.
It illustrates only how separate matching behaves.

Files use schema `gar-control-capacity-1`.
`frames[0]` describes the identity reference, without an independent control.
Other rows separate `reserved_control`, `recomputed_matches`, `recorded_matches` and `counts_verified`.
`maximum_possible_control_matches` gives the bound allowed by the reserve.
`count_capacity_possible` remains necessary, not a guarantee of admission.
`new_fit_performed=false`, `new_partition_created=false` and `recovery_trial_executed=false` retain the limited scope.

### Outcome and limits

**Real audit completed.** The saved reserve follows the historical rule but remains too small for the control gate.
Counts recomputed under frozen models match retained values.
Source partitions remain disjoint and exhaustive; no position or decision is changed.
All `88` targeted and historical tests pass.
Status `audit_complete` does not mean model accepted; code `2` retains insufficient capacity here.
No FITS, detector, fit, USB or analysis network is used.
Saved statistics do not allow this shortage to be solved only by removing final filters.
The physical cause stays unknown; no comet recovery is executed.

The first reference is not an independent control.
Source partitions are disjoint, but separate matching can reuse reference indices.
An unknown stays unknown; no source result is replaced.
Models, thresholds and caps stay unchanged, without USB or external catalogue.
No natural recovery or independent validation is claimed.

**Proposed REG-17, not executed.** Prepare a separate stellar-extraction experiment with the brightness gate at five times noise.
Retain the six admission gates and historical engine.
Fix parameters before reserved synthetic validation; no new real experiment runs here.
Obtaining more reliable centres does not mean changing labels or reusing training sources as controls.
Another richer local window also needs selection fixed before trial, without blind retries.
No option promises to provide more stars.
The REG-17 mandate and plan must precede execution.

The [REG-16 tracking section](../../ROADMAP.en.md#reg-16--saved-control-capacity-1-january-2027) retains requirements and outcomes.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.


## 123. Prepare a protocol without running the detector

**Goal.** Understand what will be compared before making trial images.
This chapter accompanies `0.17.0-alpha.58`, Python equivalent `0.17.0a58`.
The [REG-17 guide](PROTOCOLE-EXTRACTION-STELLAIRE.md) gives parameters and troubleshooting.
The coordinator reread the private Google Drive guide; the [writing rules](REDACTION-ACCESSIBLE.md) still apply.
This path targets beginners aged 10 and above with support; no child trial is claimed.

### Understand the idea

Imagine a magnifying glass that searches for small bright points.
We prepare a comparison with a slightly wider magnifying glass.
**FWHM** describes model width at half its maximum.
It will be three reduced pixels instead of two; the threshold will stay five times noise.
Noise is variation in the background that can resemble a weak signal.
Changing the calculation kernel can change false alarms, even with this identical multiplier.

![Synthetic conceptual diagram: only width changes in the future trial; REG-17 only writes the protocol](../images/protocole-extraction-stellaire.svg)

**Read without the image.** Historical engines, filters, thresholds, caps and six gates remain preserved.
Four future scenes will contain 64, 64, 32 and zero sources respectively, in eight 512 × 512 pixel images.
Each scene will have distinct design and reserved seeds.
A seed allows the same random numbers to be recreated.
No image from these scenes is generated or viewed here.

### Repeat the preparation

**Prerequisites.** Use the local repository copy and its installed Python environment, in PowerShell.
The [installation guide](../../INSTALL.en.md) explains how to prepare this environment.

1. Open the repository folder in PowerShell.
   Expected result: the `examples` and `src` folders are visible.
2. Check that the output folder does not exist.

```powershell
Test-Path local/reg17-protocol-demo
```

   Expected result: `False` for this first build.
3. Run the protocol build.

```powershell
.venv/Scripts/python.exe -B examples/stellar_protocol_demo.py --output local/reg17-protocol-demo
```

   Expected result: a `protocol.json` file in this fresh folder.
4. Open the output file as text.

```powershell
Get-Content local/reg17-protocol-demo/protocol.json
```

   Expected result: the protocol parameters, scenes, measurements, budgets and pinned sources.

A pinned source has a digest that helps detect a file change.
If the folder already exists, choose another fresh folder.
Do not replace a retained protocol to bypass a refusal.

### Understand the result

The program validates and writes a protocol; it detects no stars and fits no model.
It also writes `validation.json`, with status `valid_prepared_protocol` and three source digests checked.
The experiment, reserve-viewed, real-image and qualified-recovery flags are all `false`.
The 76 targeted and historical tests pass; they do not measure future candidate performance.
The protocol plans one-to-one matching with synthetic truth, within a descriptive radius of three native pixels.
One-to-one means that a true source and a detection can be used only once.
This historical radius is not a new admission gate.
Future trials must retain errors, false alarms, counts and the six gates.
They will retain historical budgets and refusals, without tuning after reserved scenes.

**Outcome.** REG-17 prepares the experiment; it demonstrates no gain and recovers no comet.
No FITS, USB, catalogue or new object is used.
Earlier measurements and decisions stay intact.
**Proposed REG-18, not executed here.** Implement the separate candidate and start with synthetic design scenes.
Then retain reserved results without tuning; no real trial is authorized in this step.
The [REG-17 plan](../../ROADMAP.en.md#reg-17--separate-stellar-extraction-protocol-1-january-2027) retains requirements.


## 124. Compare two widths on fictional images

**Goal.** Compare two models on identical invented images.
This chapter accompanies `0.17.0-alpha.59`, Python equivalent `0.17.0a59`.
The [REG-18 guide](ESSAI-STELLAIRE-FICTIF.md) gives parameters, results and refusals.
The coordinator reread the private Google Drive guide; the [writing rules](REDACTION-ACCESSIBLE.md) still apply.
The path targets beginners aged 10 and above with support; no child trial is claimed.

### Understand the trial

Imagine two magnifiers looking at identical invented bright points.
One uses a model two reduced pixels wide; the other uses three reduced pixels.
**FWHM** measures this width at half the model’s maximum.
A reduced pixel here represents the mean of a two-by-two square of native pixels.
Historical thresholds, filters and caps stay identical.
The same noise multiplier does not guarantee the same false-alarm probability with a different kernel.

![Fictional conceptual diagram: identical pixels, two widths and separate truth; design before reserve](../images/essai-stellaire-fictif.svg)

**Read without the image.** Four scenes contain 64, 64, 32 and zero invented sources.
Each version uses eight images of 512 × 512 pixels.
The design version precedes a reserved version created with different seeds.
A **seed** makes the same random draws reproducible.
**Fictional truth** keeps known positions; it guides neither detection nor registration.
Comparison to this truth is one-to-one: each source and detection can be used only once.
Its descriptive radius stays three native pixels; it does not change admission gates.

### Read historical commands

**Prerequisites.** Use PowerShell at the repository root with its Python environment installed.
The [installation guide](../../INSTALL.en.md) explains preparation.
The REG-17 protocol must already exist at `local/reg17-protocol-demo/protocol.json`.
Choose new output directories; retain earlier results.

1. Locate the design command already executed.
   Do not rerun it: execution is suspended before memory-monitoring repair.

```powershell
.venv/Scripts/python.exe -B examples/stellar_experiment_demo.py --protocol local/reg17-protocol-demo/protocol.json --cohort design --output local/reg18-design
```

   Observed historical result: a `local/reg18-design/result.json` report, with completed trials or their refusals.
2. Open the report as text.

```powershell
Get-Content local/reg18-design/result.json
```

   Expected result: explicit states; a refusal remains a result to retain.

### Preserve the reserve and understand the limits

Before the reserve, the coordinator checks design results and publishes tested code.
Do not use the reserve to choose a width or change thresholds.

1. Locate the reserved command already executed.
   Do not rerun it: the reserved run and its lock are retained.

```powershell
.venv/Scripts/python.exe -B examples/stellar_experiment_demo.py --protocol local/reg17-protocol-demo/protocol.json --cohort reserved --design-report local/reg18-design/result.json --output local/reg18-reserved
```

   Observed historical result: a `local/reg18-reserved/result.json` report, without new tuning or automatic retries.

Each trial keeps at most 600 seconds and process memory below 4 GiB.
Free RAM must exceed 1 GiB; free disk space must exceed 3 GiB.
Processing keeps at most eight frames, one calculation at a time and every refusal.
The guide’s verified outcome distinguishes executed, stopped and unexecuted trials.
All sixteen scene/width pairs finished; 95 targeted and historical tests pass before the monitoring correction.
No count gain is demonstrated; width 3 retains one unmatched detection in the broad-source reserved set.
Memory evidence is incomplete: Windows measured the Python launcher instead of the calculation process.
The memory cap for these trials is therefore not validated; REG-18-G remains planned, without an implemented correction.
New public launches are blocked, without creating output or performing a calculation.
The stop follows the safe point at 50% remaining quota, without claiming complete delivery or merge.
Next, correct and check monitoring without images, then seek a scientific decision before any further trial.
An eventual fictional success establishes neither comet recovery nor an improvement on Seestar photos.
No real FITS, USB or catalogue is used in this path.
Translations move the entire star field; no independent moving object is added.
This benchmark checks extraction and registration, not natural moving-object recovery.
The [REG-18 plan](../../ROADMAP.en.md#reg-18--fictional-stellar-comparison-1-january-2027) keeps the requirements.


## 125. Monitor the actual process without images

**Goal.** Check the program that uses memory, without astronomical calculation.
This chapter accompanies `0.17.0-alpha.60`, Python equivalent `0.17.0a60`.
The [REG-18-G guide](SURVEILLANCE-PROCESSUS.md) gives checks, evidence and limits.
The coordinator reread the private Google Drive guide; the [writing rules](REDACTION-ACCESSIBLE.md) still apply.
The path targets beginners aged 10 and above with support; no child trial is claimed.

### Understand the problem

Imagine someone opening a workshop door, then letting another person work inside.
Measuring only the first person does not describe work in the workshop.
On Windows, a **launcher** can start the actual Python program.
A **process** is a running program; its **PID** is its Windows number.
The launcher and calculation program have different PIDs here.

![Conceptual diagram: actual PID checked in a Windows group before the task; group stopped on error](../images/surveillance-processus.svg)

**Read without the image.** A Windows group is created before the launcher is effectively started.
The actual program sends its PID; the guard checks its group membership.
It allows the task only after this check.
It measures memory during the task and before process exit.
A limit or error stops the group and its members.
This drawing is no photo, screenshot or measurement record.

### Try a fictional task without images

**Prerequisites.** Use Windows and PowerShell at the repository root with its Python environment installed.
The [installation guide](../../INSTALL.en.md) explains preparation.
The task reserves only 64 MiB of memory, waits and sends messages.
One **MiB** is 1,048,576 bytes.

1. Check that the output directory does not exist.

```powershell
Test-Path local/reg18g-demo
```

   Expected result: `False` for a first run.
2. Run the image-free demonstration.

```powershell
.venv/Scripts/python.exe -B examples/process_guard_demo.py --output local/reg18g-demo
```

   Expected result: a local report with checks or explained errors.
3. Open the report as text.

```powershell
Get-Content local/reg18g-demo/result.json
```

   Expected result: identities, readings, stops and the state of each case.

### Understand the limits

Caps remain 600 seconds and resident memory strictly below 4 GiB.
Free RAM must exceed 1 GiB; free disk space must exceed 3 GiB.
One **GiB** is 1,073,741,824 bytes.
Readings stay 0.1 second apart; they do not guarantee an instantaneous hard hardware limit.
The limit case simulates a control value; it does not actually reserve 4 GiB.
Group termination is real; the report must keep this distinction visible.

**Verified outcome.** The image-free demonstration gives `status: pass` and six true checks.
The actual PID is identified in all three cases; launcher and program PIDs differ in the observed allocation case.
Measured memory grows by about 65.58 MiB during the fictional 64 MiB allocation.
Normal completion, the fictional error and actual termination after a simulated limit are retained.
Every group is empty after closure; these checks concern only image-free tasks.
The final reading follows the completion message before exit is permitted.
Its field `final_reading_after_completion` is `true` for normal completion and the fictional error.
**16 targeted process tests pass without images**; the earlier 95 tests with images were not rerun.
The final code’s demonstration is retained at `local/reg18g-verified/result.json`.
The illustrative procedure path must be new; no repeated scientific trial is involved.
The correction does not repair earlier REG-18 memory evidence, which remains incomplete.
Historical results and the reserved lock are retained.
New scientific trials remain suspended; no reserved replay is authorized here.
No image, real FITS, detection, registration, USB or catalogue is used in this demonstration.
This check establishes no natural recovery, discovery or improvement on Seestar photos.
The [REG-18-G plan](../../ROADMAP.en.md#reg-18-g--actual-process-monitoring-1-january-2027) retains requirements.

## 126. Understand missing stars on two local copies

**Goal.** Understand lost centres without changing the detector or control criteria.
The [REG-19 guide](MANQUE-ETOILES-CONTROLE.md) gives the procedure and limits.
The [writing rules](REDACTION-ACCESSIBLE.md) remain common to both languages.

A proposed peak is not a confirmed star.
It has already passed threshold search; sources below that threshold do not appear in the list.
A retained centre passes detector rules; a control source is then held aside.
Reserving ten controls by quarters requires at least forty source centres, without guaranteeing registration.
REG-19 follows losses between these stages; it lowers no threshold.

![Fictional diagram: two fixed copies, historical filters and descriptive background grid](../images/manque-etoiles-controle.svg)

**Description.** Both copies are selected before pixels, in saved report order.
The trace follows peaks, shape filters, margin and isolation.
A fixed nine-tile grid describes background; it does not change detection.
Filters, fields and dates differ; those differences prevent a simple causal conclusion.
The figure is not a photo and contains no real position.

### 126.1. Prepare the fictional example

The [installation guide](../../INSTALL.en.md) explains the Python environment.
Open PowerShell from the repository root.

1. Check that the output folder is new.

```powershell
Test-Path local/reg19-demo
```

   Expected result: `False` for a first run.
2. Run the fictional demonstration.

```powershell
.venv/Scripts/python.exe -B examples/star_shortage_demo.py --output local/reg19-demo
```

   Expected result: diagnostic files in this new folder.
3. Read the generated outcome.

```powershell
Get-Content local/reg19-demo/diagnostic.json
```

   Expected result: a fictional outcome, without a personal observation.

### 126.2. Distinguish evidence

New real traces must reproduce previously saved centres and statistics.
Annotated real views stay private; public figures are fictional.
The diagnostic uses only the two selected copies, without USB, registration, catalogues or reserved replay.
It keeps historical thresholds and caps with the actual-process Windows guard.
**Verified outcome.** The fictional demonstration gives eight proposals and eight retained centres; its `parity_verified` is `null`, without supplied cache.
Both real traces reproduce historical centres and statistics; 27 targeted tests pass.
Copy A proposes 28 peaks, then retains 26 centres after two shape rejections.
Copy B proposes 365 peaks and retains 273 centres after filters.
On A, margin and isolation remove no centre; even 28 proposals stay below the forty centres needed.
The global/local noise ratio is about 1.001 on A and 1.035 on B, with the fixed 3 × 3 grid.
The grid shows no large global inflation on A at this scale; a precise physical cause remains unknown.
Filter, field and date differ between copies: this comparison does not remove those differences.
The guard checked the actual process, final reading and cleanup; both real views stay private.
No new registration, moving-object tracking or reserved replay runs.
**Proposed next step.** Review already measured local reports to prepare an eligible window, without promising success.
The [REG-19 plan](../../ROADMAP.en.md#reg-19--two-local-copy-diagnostics-2-january-2027) fixes requirements and checks.

## 127. Find a comet window in saved reports

The [REG-20 guide](FENETRES-COMETES-RAPPORTS.md) gives the full path and its limits.
The [writing rules](REDACTION-ACCESSIBLE.md) accompany both languages.

**Goal.** Review already saved evidence, without opening images or repeating their processing.
A window here contains eight frames; a frame is an image taken during one exposure.
A JSON report saves named values and their context.
A hash checks that its bytes remain identical.

![Fictional conceptual diagram: distinct reports and contexts, then count and six-gate checks before any preparation](../images/fenetres-cometes-rapports.svg)

**Read without the image.** The manifest defines the identities examined.
Reports stay bound to their windows and references.
Counts, reserved capacity and matched controls are not interchangeable evidence.
Preserved gates lead to possible preparation, a block or an unknown.
None of these states starts a new pixel trial.

**Prerequisites.** Follow [local installation](../../INSTALL.en.md), then open PowerShell at the repository root.
The following exercise is entirely fictional; no personal report is needed.

1. Check that the folder is new.

```powershell
Test-Path local/reg20-demo
```

   Expected result: `False` before the first run.
2. Run the fictional audit.

```powershell
.venv/Scripts/python.exe -B examples/comet_report_audit_demo.py --output local/reg20-demo
```

   Expected result: `audit.json` in the created folder.
3. Read the output report.

```powershell
Get-Content local/reg20-demo/audit.json
```

   Expected result: evidence and classification reasons for fictional windows.

The quarter rule needs forty source centres to reserve ten controls.
This necessary count does not guarantee matches, their errors or their spread.
Reference identity is not a successful independent control.
A missing metric remains unknown; it does not become zero.
Models from different windows are not merged.
FITS paths inside JSON remain labels; no image file or header is opened.
The guard retains historical limits and reads stay bounded.
Exclusions and coverage remain explicit in the checked outcome.
**Demonstration checked.** The fictional 39-centre case is blocked; the 40-centre case permits separate preparation.
A third context remains unknown because one model is missing.
All three contexts use the same eight identities; their models are not merged.
Counts are declared in the exercise, without pixel measurements.
31 targeted tests pass; no natural-recovery result is claimed.
**Real outcome checked.** The audit examines 38 contexts and 37 distinct ordered selections; one additional context remains retained.
It establishes zero eligible preparations, 36 blocks and two unknowns within the selected reports.
Of 166 manifest identities, 148 are represented; 18 remain outside these windows.
140 identities have a consistent source partition; seven have a measured source count in the same context.
Known inferred counts range from 5 to 36; saved matched controls range from 0 to 8.
These counts are not new pixel measurements or counts of unique astronomical objects.
The 41 JSON files total 3,884,323 bytes; exclusions remain three outside-manifest reports and one unexamined oversized report.
The guard checks the actual process, final reading and cleanup; no image, detection or fitting runs.
No selection is proposed; this outcome does not establish the absence of objects outside coverage.
**Proposed next step.** Prepare a documentary review of the 18 unrepresented identities, without running another batch.

The [REG-20 plan](../../ROADMAP.en.md#reg-20--readiness-from-local-reports-2-january-2027) fixes requirements and checks.
