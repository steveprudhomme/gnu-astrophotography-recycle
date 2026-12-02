# Recover the three possible passages, from scratch

[French version](../REPRODUIRE-SATELLITES.md).

**Reading note.** This translation preserves the frozen source's historical results and status. Its commands have not been rerun for the translation.

You will examine **real photographs**. You will reproduce three possible matches with known satellites.
An **association** links a photographed streak with a calculated passage. It still needs checking.
This guide promises neither a new discovery nor a certain identification.

This guide is for beginners aged 10 and up, with help installing tools.
Children's understanding of it has not yet been tested.
You can pause between tasks. You do not need to touch a USB drive.
When this guide was first written, the whole-archive search was paused.
The project has been active since 28 November 2026. This recipe remains a targeted trial; see [the current plan](../../ROADMAP.en.md).

![Recipe diagram: sixteen FITS files, stars and calibration, four reviewed lines, orbital catalogue, three possible matches](../images/satellites/workflow.png)

**Read without the image.** We check sixteen copies. Stars align their coordinate systems.
We measure four streaks chosen by eye. We then search for nearby orbits.
Three matches are plausible. The fourth streak remains doubtful and unidentified.
This figure is an explanatory diagram, not a screenshot.

## Task 1 — understand what you are looking for

A **frame** is a photograph taken during an exposure. Here, each exposure lasts ten seconds.
A **pixel** is a cell in the image. A streak crosses several cells during a frame.
The satellite can leave the field before exposure ends.
Visible length divided by ten therefore does not necessarily give its speed.

A **FITS** file contains pixels and a **header**. The header gives information about the photograph.
`DATE-OBS` contains a date. `EXPTIME` contains exposure duration.
The file name and its internal date are not two independent clocks.

The set contains two series of eight frames. Frames are spaced about five minutes apart.
The three proposed satellites are different. They do not form a single trajectory between photographs.

![Eight real frames from series 3, with identifiers and declared times](../images/satellites/S03-overview.png)

**Read without the image.** Each cell shows a different S03 frame, ordered from 01 to 08.
Stars and background are real. The grey display increases contrast to help reading.
Stretching changes the display, not FITS files.

![Eight real frames from series 4, ordered from 01 to 08](../images/satellites/S04-overview.png)

**Small check.** Count eight cells per series. You should get sixteen frames in total.

## Task 2 — prepare the computer

You need Windows 10 or 11, Internet for installation and enough free space.
Allow about 2 GB free for tools and several trials. Calculation uses a few hundred MB of memory.
Duration depends on your computer and the remote service. Downloading can be temporarily unavailable.

**Measured timing example.** The clean rerun of six phases took about 31 seconds on the verification computer.
This excludes installation and downloading. It reuses references already obtained.
Details are preserved in [reproduction evidence](../../journal/reproduction-verification.json).
Your computer can take longer. A paused terminal does not necessarily mean failure.

Install [Python 3.13](https://www.python.org/downloads/windows/) from the official site.
Also install [Git for Windows](https://git-scm.com/downloads/win).
These tools are free. Ask for help installing them if needed.

Open the Start menu. Search for **PowerShell**. Open it with your usual account.
A **terminal** is a window where you give written instructions to the computer.
Copy one command at a time. Press Enter after each command.
Do not copy the three backticks surrounding examples.

Check Python, then Git:

```powershell
py -3.13 --version
git --version
```

**Expected result.** Two version numbers appear, including Python 3.13.
If a command is unknown, finish installation, then reopen PowerShell.

Create a new project copy in your home folder:

```powershell
Set-Location $env:USERPROFILE
git clone https://github.com/steveprudhomme/gnu-astrophotography-recycle.git GAR-satellites
Set-Location GAR-satellites
```

`Set-Location` changes the current folder. `git clone` copies the GitHub repository.
If `GAR-satellites` already exists, choose a new name for this first reproduction.
Do not delete a folder containing your work.

Check you are in the right place:

```powershell
Get-Item .\ROADMAP.md
Get-Item .\examples\data\seestar-series34\manifest.json
```

**Expected result.** PowerShell displays both files.
An “introuvable” (not found) error often means the current folder is wrong.

## Task 3 — install a separate toolbox

A **Python environment** keeps this project's tools together.
It avoids mixing their versions with another project's versions.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/satellite-tutorial.txt
```

The first command creates `.venv`. The second installs tools listed in the file.
Scientific versions used for reproduction are fixed in that file.
The recipe also uses historical repository code; you do not need to activate the environment.

Check imports:

```powershell
.\.venv\Scripts\python.exe -c "import numpy, astropy, sgp4, pyproj; print('Outils prêts')"
```

**Expected result.** `Outils prêts` appears, meaning “Tools ready”.
`ModuleNotFoundError` means a tool is missing from this environment.
Repeat installation with the same Python path, then keep the complete message if it fails.

## Task 4 — choose sixteen files and check copies

You can start with FITS files supplied in the repository. They are identical to sixteen copies selected on disk.
The [manifest](../../examples/data/seestar-series34/manifest.json) links each short name to its original name.
It also contains a **SHA-256 hash**: a code calculated from file contents.
Different hashes indicate different contents.

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py prepare --run local/mon-essai
```

**Expected result.** The summary reports `copies: 16` and `hashes_equal: true`.
Working copies appear in `local/mon-essai/fits`.
The `local` folder is ignored by Git in this project. Ordinary add commands do not select its trial files.
Publication requires a separate action; do not force-add private data.
Input files are read only. The recipe neither moves nor corrects them.

To use original files already on your hard drive, gather **copies** in a local folder.
That folder must contain the manifest's sixteen original names or sixteen published short names.
The command scans no subfolder and does not automatically search your disk.
For example, if you prepared `mes-fits` in the project:

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py prepare --run local/mon-essai-disque --fits .\mes-fits
```

This variant creates another trial. To continue without changing commands, use `local/mon-essai`.
A retouched or different file is rejected by its hash.
`prepare` refuses an existing trial. Choose a new name to restart from scratch.

You can check a hash yourself:

```powershell
Get-FileHash .\examples\data\seestar-series34\S03-03.fit -Algorithm SHA256
```

Compare the code with manifest entry `S03-03`. Uppercase letters do not change its value.

## Task 5 — obtain references

An **orbit** describes a satellite's motion around Earth.
A **TLE** is a short set of numbers used to predict that motion with SGP4.
A current orbit does not replace a historical orbit close to the photograph's time.

The following command asks SatChecker for the catalogue associated with **20 September 2025 at midnight**.
It transmits only that date and requested page numbers.
It transmits neither FITS files, terrestrial site, sky directions nor precise frame times.
It also downloads an official geodetic grid from PROJ, without transmitting coordinates.
These two downloads are the recipe's only Internet accesses after installation.

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py references --run local/mon-essai --download-references
```

**Historical result.** The catalogue contained 27 779 rows, including 27 764 distinct orbital sets.
Every page must be received. The command keeps pages already obtained for resuming.
Receipt `reference-receipt.json` keeps hashes and row counts.
The service can change. A new download can therefore differ from the historical cache.

If connection stops, keep messages. You can rerun this same command later.
The recipe does not replace network failure with satellite absence.
It invents no missing orbit.

To reproduce the exact historical cache already preserved on your disk, use this instead:

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py references --run local/mon-essai --catalog .\mes-references\catalogue-complete.json --geoid .\mes-references\ca_nrc_HT2_2010v70.tif
```

This example assumes you placed both references in `mes-references` before this task.
Do not repeat the copy variant if its destinations already exist.
The third-party catalogue is not included on GitHub: its rights are separate from your photographs' rights.
The [SOURCES-SATELLITES.md notice (French)](../SOURCES-SATELLITES.md) gives links, provenance and expected hashes.

## Task 6 — place stars in the same coordinate system

Photographs rotate slightly between frames. We align their stars to compare images.
**Registration** calculates this rotation and displacement.
Held-out check stars evaluate fits; they are not used to choose them.
Each series' first image keeps exactly its own coordinate system.

A **WCS calibration** is a map linking pixels with sky directions.
Here, that map and 696 reference-star centres are **supplied with the exercise**.
They come from an earlier stack whose hash is stated.
The stacked FITS file is unnecessary for this recipe and is not published with the sixteen frames.
You recalculate transformations towards this reference. You do not independently rebuild its initial sky map.
The map's complete absolute accuracy remains to be established.

The published CSV uses LF line endings. Its notice gives the hash of those exact bytes.
A first hash calculated on the Windows CRLF variant was corrected after the final check.
Numerical positions did not change. The new Git copy was compared directly with commit bytes.

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py images --run local/mon-essai
```

**Expected result with verified versions.** Sixteen accepted registrations and **935 line proposals**.
The command averages 4 × 4 pixel blocks for locating features.
It subtracts a median reference from each series to reduce fixed stars.
Line calculation keeps fixed parameters: angular step 0.5°, minimum support 100 cells and empirical score 8.
This score is not a probability. These rules are separate from older moving-object engines.

Open `proposals.json` in a text editor. It keeps every proposal, including false alerts.
Edges and stellar remnants can resemble lines.
The number 935 proves neither 935 objects nor detector sensitivity.

**Error explained.** “Recalage refusé” (registration rejected) means a check is missing or exceeds its limits.
Keep this rejection. Do not lower thresholds to obtain the announced result.

## Task 7 — measure four selected streaks

The initial review selected `S03-03`, `S03-08`, `S04-01` and `S04-04`.
File `review-selection.json` gives starting positions for those lines.
It contains no satellite name. Choices precede the new orbital ranking.
This exercise repeats a human selection already known; it does not test blind discovery.

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py measure --run local/mon-essai
```

**Expected result.** Four measurements are saved in `measurements.json`.
Measurement returns to native pixels, before display resampling.
It fits a line near the initial outline and compares six shifted parallel lines.
This check helps locate a local signal. It does not give an identification probability.

![Real S03-08 excerpt: photograph alone above, measurement and orbital prediction below](../images/satellites/S03-08-comparison.png)

**Read without the image.** The dashed line follows the guided measurement. The solid line shows an orbital prediction.
The match is calculated after measurement. No line is added to FITS pixels.
You will see the complete comparison after the next task.

## Task 8 — compare every eligible orbit

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py orbits --run local/mon-essai
```

Calculation happens locally, without transmitting the site to the orbital service.
It excludes elements whose epochs are more than seven days from the start of S03, before or after it. It keeps their counts.
The historical cache gives **27 228 eligible sets**. Several sets can concern the same satellite.
Calculation preserves propagation errors.

A first search checks around the field at four instants.
The fine search then covers −10 to +20 seconds around the declared date, in 0.1-second steps.
This limited preselection is not an exhaustive search of every possible speed.

The program ranks hypotheses by median cross-track difference, then orientation.
A **cross-track difference** measures angular distance between the predicted orbit and photographed line.
An **arcsecond** is a small angular unit: one degree contains 3 600 arcseconds.
Orientation describes the line's direction. No expected name enters ranking.

The supplied terrain height is 68 m in the CGVD28 reference frame, from the documented NRCan survey.
The HT2_2010v70 grid gives about 36.7 m above the NAD83(CSRS) ellipsoid.
An **ellipsoid** is a mathematical shape approximating Earth.
Actual telescope height and the exact horizontal reference frame remain unknown.
The recipe does not change this height to bring lines artificially closer.

## Task 9 — open and understand results

```powershell
.\.venv\Scripts\python.exe examples/reproduce_series34.py report --run local/mon-essai
Start-Process .\local\mon-essai\index.html
```

The first command creates figures and the local page. The second opens that page in your browser.
The browser displays files from your computer. No automatic publication occurs.
The report consults historical answers only after ranking is saved.

| Frame | Historical hypothesis | NORAD number | Median difference | Orientation |
|---|---|---:|---:|---:|
| S03-03 | KUIPER-00116 | 65153 | 60.1″ | 0.056° |
| S03-08 | STARLINK-1301 | 45361 | 33.7″ | 0.057° |
| S04-04 | CENTISPACE-1 S13 | 62582 | 29.7″ | 0.114° |

These three matches are **plausible and unconfirmed**. They concern satellites already catalogued.
Report `summary.json` should state `all_historical_results_reproduced: true` with verified references.
A different result must be preserved, then explained through versions, data or catalogue.
Do not change expected answers to hide a difference.

![Real S03-03 excerpt with measurement and KUIPER-00116 prediction](../images/satellites/S03-03-comparison.png)

![Real S04-04 excerpt with measurement and CENTISPACE-1 S13 prediction](../images/satellites/S04-04-comparison.png)

**Read without these images.** Both streaks follow nearly the same orientation as the stated predictions.
Their distances remain nonzero. A full instrumental and orbital error budget is not established.
Proximity supports a hypothesis; it is insufficient to certify identity.

![Charts of cross-track differences and orientations for the three hypotheses](../images/satellites/residuals.png)

**Read without the chart.** Differences are 60.1″, 33.7″ and 29.7″; orientations differ by less than 0.12°.
Bars represent differences, not probabilities or confidence intervals.

![Faint real S04-01 streak, without a retained orbital match](../images/satellites/S04-01-comparison.png)

**Do not force an answer.** S04-01 remains unidentified and doubtful.
Its first numerical hypothesis has about 73.6° orientation difference and 2 904″ separation.
It is not a plausible match.
An isolated line can come from a satellite, aircraft, meteor or defect.
The other twelve frames showed no clear additional streak during this review.
This does not demonstrate their absence of every moving object.

## Task 10 — understand the timing limit

Calculation assumes `DATE-OBS` is expressed in UTC and placed at exposure start.
**UTC** is an international time reference. This assumption does not prove clock accuracy.
Under retained identities and geometry, the three passages admit an intersection from −4.2 to +2.0 seconds.
Offset means “assumed actual start minus recorded date”.

![Compatible timing-offset intervals for the three hypotheses, with their intersection](../images/satellites/timing.png)

**Read without the chart.** Each interval lets the passage fit within the ten-second exposure.
The intersection is conditional. It is neither a certified clock error nor a correction to apply.
S04 supplies an additional consistency check already examined, using the same catalogue and geometry.
It is neither independent nor blind timing validation.
Middle and end conventions remain inseparable from an unknown offset without an independent reference.

## Task 11 — keep a record of your work

Keep the entire `local/mon-essai` folder, including references and receipts.
The [public log](../../JOURNAL-CANDIDATS.en.md) keeps three historical entries and their status.
Do not write “satellite discovered” when you mean “passage recovered in my images”.
If you propose a new interpretation, add a dated entry with reasons and evidence.
Keep rejected hypotheses and unknowns.

| Output file | What you can check |
|---|---|
| `inputs.json` | Sixteen identifiers and hashes |
| `environment.json` | Versions actually installed |
| `reference-receipt.json` | Reference provenance and hashes |
| `registration.json` | Rotations, displacements and star checks |
| `proposals.json` | Every automatic proposal, including false alerts |
| `measurements.json` | Four guided lines and their sky positions |
| `orbital-results.json` | Every ranking, without an identity declared certain |
| `summary.json` | Final comparison and limits |
| `index.html` and `figures` | Local visual results |

## If something does not work

| Message or problem | Explanation and action |
|---|---|
| `prepare` refuses an existing folder | Choose a new folder and keep the older trial |
| Different hash | Check the file name; restart from an intact copy |
| File not found | Check the current folder and exact name; do not start scanning the medium |
| Download stopped | The service or connection did not respond; keep pages and try again later |
| Different grid | Keep rejection; do not replace its expected hash |
| Registration rejected | Do not measure with a rejected transformation; keep the diagnostic |
| Fewer than three hypotheses reproduced | Compare versions, catalogue and hashes before any conclusion |
| Dark photograph | Contrast rendering differs from the raw value; use calculated figures |
| Incorrect terminal accents | UTF-8 files remain readable in a compatible editor |

## To go further

The [scientific manuscript (French)](../article-satellites/README.md) explains assumptions and limits with French and English summaries.
The [UQAM-APA references (French)](../SOURCES-SATELLITES.md) link the method to primary sources.
The [writing guide](REDACTION-ACCESSIBLE.md) explains teaching choices and limits.
This guide does not qualify the instrument for every satellite, asteroid or comet search.
