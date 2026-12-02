# Installation and use on Windows 11

[Version française](INSTALL.md).

To repeat the study using the sixteen authorized FITS files, follow the [tutorial from scratch (French)](docs/REPRODUIRE-SATELLITES.md).
It uses `requirements/satellite-tutorial.txt`, with SGP4 and PyProj in addition to the image tools.
These tools belong to the experimental recipe. The dependencies of the `gar` command remain unchanged.
[Rebuilding the LaTeX manuscript (French)](docs/article-satellites/README.md) is optional for this analysis.

## What works today

Development version [0.17.0-alpha.2](VERSION) includes inventory, grouping, diagnostics and verified copies.
It also includes stellar checks, timing preparation and experimental moving-object profiles.
Installation from source is available. The portable package and scientific performance on real moving objects still need validation.
For a first workshop aimed at beginners aged 10 and up, follow the [illustrated learning path (French)](docs/DEMARRER-DE-ZERO.md).

## Set up an environment from source

The combination tested on Windows is Python 3.13.6, Astropy 7.2.0, NumPy 2.4.1 and pytest 7.4.4.
Photutils is not needed for inventory. In PowerShell, from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/dev-tested.txt
.\.venv\Scripts\python.exe -m pytest -q
.\scripts\gar-inventory.bat "D:\ArchivesFITS" --output ".\local\inventaire-01"
```

Install Python for the current user. Calling the interpreter explicitly avoids changing the PowerShell execution policy.
Installing dependencies requires Internet access or a package repository prepared in advance. The inventory itself runs locally.
`requirements/dev-tested.txt` lists tested direct versions. It is **not a complete lockfile or an audit of distributed wheels**.

If your Python already has the required versions, the launcher works without creating `.venv`.
To call the module directly:

```powershell
$env:PYTHONPATH = Join-Path $PWD 'src'
python -m gar inventory "D:\ArchivesFITS" --output ".\local\inventaire-02"
```

A local editable installation of the package has also been checked.
After installing dependencies, run `.\.venv\Scripts\python.exe -m pip install --no-deps -e .`, then `.\.venv\Scripts\gar.exe --version`.
This step may download the setuptools build tool. Other version combinations still need validation.
No PyPI package or portable binary has been published.
The [tutorial (French)](docs/TUTORIEL.md) describes a first fully synthetic exercise.
The [inventory contract (French)](docs/CONTRAT-INVENTAIRE.md) explains errors, limitations and outputs.

## Repeat a fictional timing example

To repeat the timing reasoning from the targeted review without FITS files or a network, follow the [fictional-interval guide (French)](docs/REVUE-TRACES-CIBLEE.md#6-refaire-cet-exemple-sur-ton-ordinateur).
The command `python examples/trace_time_intervals.py local/mon-exemple-intervalles-01.svg` uses only the standard library.
It creates a fictional illustration. It does not launch a search of the archive.

## Group an existing inventory

No additional dependency is needed. These commands read a local manifest.
They do not repeat the inventory or reopen the FITS files:

```powershell
.\scripts\gar-sessions.bat ".\local\inventaire-01\manifest.json" --output ".\local\seances-01"
.\.venv\Scripts\python.exe -m gar sessions ".\local\inventaire-01\manifest.json" --gap-seconds 900 --output ".\local\seances-seuil-900"
```

The threshold uses seconds. A session is split when a gap exceeds it, or when the declared date or configuration changes.
Output folders must be new and outside the archives.
Code `2` flags exclusions or anomalies to inspect in the reports, even when the reports were created successfully.
See the [illustrated tutorial (French)](docs/TUTORIEL.md) and [session contract (French)](docs/CONTRAT-SEANCES.md).

## Diagnose timestamps from a local manifest

No additional package is required. Do not rerun inventory on the external storage device for this step:

```powershell
.\scripts\gar-timing.bat ".\local\inventaire-01\manifest.json" --output ".\local\horodatages-01"
.\.venv\Scripts\python.exe -m gar timing ".\local\inventaire-01\manifest.json" --gap-seconds 900 --output ".\local\horodatages-seuil-900"
```

Choose a new output folder on the computer. Return code `2` accompanies a completed diagnostic without scientific qualification.
Inspect `report.md`, `timing.json`, `timing.csv` and `timing.svg`.
A regular cadence does not certify the clock. See the [timestamp contract (French)](docs/CONTRAT-HORODATAGES.md).

## Inspect the manifest's WCS information

No additional dependency is needed. The observations are not reopened:

```powershell
.\scripts\gar-wcs.bat ".\local\inventaire-01\manifest.json" --output ".\local\wcs-01"
.\.venv\Scripts\python.exe -m gar wcs ".\local\inventaire-01\manifest.json" --max-condition 100000000 --output ".\local\wcs-autre-01"
```

Outputs are `wcs.json`, `wcs.csv`, `wcs.svg` and `report.md`.
Code `2` means the diagnostic was produced without astrometric certification. Missing units and uncaptured distortions are not invented.
See the [WCS contract (French)](docs/CONTRAT-WCS.md) and the example in the [tutorial (French)](docs/TUTORIEL.md).

## Prepare verified local copies

Use a local JSON selection that follows the [workset contract (French)](docs/CONTRAT-WORKSET.md):

```powershell
.\.venv\Scripts\python.exe -m gar workset ".\local\selection.json" --output ".\local\echantillon-01"
```

The output folder must be new and inside the project's `local/` folder.
Code `0` means copying and collection succeeded. It does not certify any WCS.
Originals are opened read-only. No file is created on their storage device.
For a first exercise without real observations, use the generator described in the tutorial.

## Compare a copy with a local catalogue

Version 0.6 adds Photutils 3.1.1 and SciPy 1.18.1 to `requirements/dev-tested.txt`.
The selected versions require Python 3.12 or later. Project tests use Python 3.13.6.
Reinstall dependencies if the environment comes from an earlier batch:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/dev-tested.txt
.\.venv\Scripts\python.exe -m gar astrometry ".\local\lot\workset.json" --file-index 1 --catalog ".\local\references\catalog.csv" --output ".\local\controle-01"
```

The command downloads nothing and processes only files in `local/`.
Prepare the catalogue and its provenance before analysis, following the [astrometry contract (French)](docs/CONTRAT-ASTROMETRIE.md).
Code `0` means only that the exploratory criteria passed. It is not MPC certification or clock qualification.

## Register local frames

Version 0.7 reuses the stellar-comparison dependencies, with no new scientific package.
After updating the editable installation:

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\gar.exe register ".\local\lot\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\recalage-01"
```

The four copies are checked read-only. Source paths are not accessed. No USB drive is needed.
Read the [registration contract (French)](docs/CONTRAT-RECALAGE.md) for the criteria and return codes.
SVGs are produced without an additional graphics dependency.
The optional PNG generator `examples/plot_registration.py` requires Matplotlib in the interpreter used.
Matplotlib is not an analysis dependency.

## Compare registered frames with Gaia

Version 0.8 retains the same scientific dependencies.
Update the editable installation, then provide the existing workset and registration, plus the local catalogue and its provenance:

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\gar.exe gaia-frames ".\local\lot\workset.json" --registration ".\local\recalage-01\registration.json" --catalog ".\local\references\catalog.csv" --output ".\local\gaia-poses-01"
```

Do not remake copies or access the external archives for this step. The models remain frozen.
The [Gaia frame contract (French)](docs/CONTRAT-GAIA-POSES.md) explains the criteria, input checks and codes `0`/`2`/`1`.
The [tutorial (French)](docs/TUTORIEL.md) gives a fully synthetic test sequence.
SVG output does not require Matplotlib. The optional PNG script `examples/plot_gaia_frames.py` uses it separately.

## Prepare timing evidence from copies

Version 0.9 does not change the scientific dependencies. After updating the editable installation:

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\gar.exe time-evidence ".\local\lot\workset.json" --output ".\local\preuves-temps-01"
```

This command reads headers of existing copies, without pixels, network access or USB access.
Code **2 is expected** after producing the dossier. It is not an installation failure: timing remains unqualified.
Code 1 means analysis could not be performed.
The [timing-evidence contract (French)](docs/CONTRAT-PREUVES-TEMPS.md) and [illustrated protocol (French)](docs/PROTOCOLE-QUALIFICATION-TEMPS.md) explain the limits and preparation for a future test.
SVG output is produced without a graphics tool. Matplotlib is optional for `examples/plot_time_evidence.py`.

The [campaign sheet (French)](docs/CAMPAGNE-TEMPORELLE.md) then provides commands to copy the five documentation templates into a new `local/` folder.
This preparation requires no additional package or software change.
The initial log is empty. Equipment, versions and criteria still need confirmation before a possible test.

## Try the synthetic moving-object prototype

The engine uses the existing scientific dependencies. Update the editable installation, then choose new local folders:

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\gar.exe moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

For optional PNG/GIF output, install the tested graphics versions in **the same environment**, then run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/figures-tested.txt
.\.venv\Scripts\python.exe examples/plot_moving_demo.py local/demo-mobiles-input/manifest.json local/demo-mobiles-report/moving.json local/demo-mobiles-figures
```

Matplotlib 3.10.8 and Pillow 13.0.0 are optional for analysis but required for this chart/animation example.
This requirements file is not a complete lockfile for transitive dependencies.
The [synthetic moving-object contract (French)](docs/CONTRAT-MOBILES-SYNTHETIQUES.md) explains synthetic markers, limits, criteria and codes.
Real images must not be relabelled as synthetic.

## Synthetic limits benchmark

The [detector-limits benchmark (French)](docs/LIMITES-DETECTEUR.md) reuses the same dependencies and retains application version 0.10.0a1.
Its three commands generate, analyse and illustrate 120 local synthetic sequences.
Allow about 260 MB for the FITS files alone.
The [learning path for ages 10 and up (French)](docs/DEMARRER-DE-ZERO.md#13-bis-mission--trouver-les-limites-du-chercheur) gives the commands and expected results.
No USB access or extra tool is needed.

## Synthetic registration followed by search

The [registration-then-search recipe (French)](docs/RECALAGE-MOBILES-SYNTHETIQUES.md) also reuses the same tools and version 0.10.0a1.
Allow about 86 MB for its 320 synthetic FITS files, plus outputs.
Its analysis command returns **2 on the supplied dataset**: some branches are blocked and not all criteria pass.
Complete reports can then be used to draw the figures.
Commands and explanations are in the [learning mission (French)](docs/DEMARRER-DE-ZERO.md#13-ter-mission--stabiliser-les-positions-avant-de-chercher).
No new package or USB access is needed.

## Experimental distribution of check stars

The [spatial check-star comparison (French)](docs/CONTROLES-SPATIAUX.md) still uses the same dependencies.
Its 400 synthetic FITS files require about 108 MB, plus reports and figures.
The three commands in the [illustrated mission (French)](docs/DEMARRER-DE-ZERO.md#13-quater-mission--répartir-les-étoiles-de-contrôle) return 0 on the supplied dataset.
The earlier mission retains code 2 on its earlier dataset.
The method remains an experimental recipe, separate from the usual commands.
[Moving to Seestar images (French)](docs/PASSAGE-AUX-IMAGES-SEESTAR.md) requires separate series preparation and real-data adaptation, not relabelling as synthetic data.

## Prepare a real series and repeat the synthetic exercise

[Preparing eight real frames (French)](docs/PREPARER-SERIE-SEESTAR.md) adds three example recipes, without a new dependency or version change.
The six commands in the [new learning mission (French)](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--préparer-huit-poses-seestar) repeat selection→copy→audit→preview using twelve synthetic FITS files and no USB drive.
Public real-image renderings are authorized [CC0 PNGs (French licence note)](docs/images/reels/LICENCE.md), not the FITS files of the exercise.

## Exploratory test on the local series

The [Seestar pilot (French)](docs/PILOTE-MOBILES-SEESTAR.md) adds a synthetic generator, a copy-analysis recipe and a before/after figure.
It uses the dependencies already installed, including Matplotlib/Pillow for figures.
The nine commands in the [illustrated path (French)](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--aligner-les-étoiles-et-chercher-un-mobile) create three small eight-frame datasets, their copies, reports and figures.
Expected codes are 0/0/0 for the moving-object and control datasets, and 0/2/0 for the check-star refusal case.
Always choose new outputs under `local/`.
The first real test is complete with zero candidates. Its recipe changes neither the `moving-synthetic` command nor the software version.
For real images whose owner permits publication, `plot_seestar_pilot.py --public-cc0` prepares a CC0 rendering without private metadata.
The authorized GIF and illustrations are already in the documentation. No private FITS file is needed to view them.

## Conditional injections into derived images

The [injection batch (French)](docs/INJECTIONS-SEESTAR.md) adds three experimental recipes using existing dependencies.
The five commands in the [new exercise (French)](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--retrouver-des-points-ajoutés-exprès) create a synthetic background and generate 37 sequences.
They analyse without answers, then score and draw the results. Their expected codes are 0.
Allow about 100 MB for the exercise and 650 MB per generation on the real background, plus space for other retained trials.
The `.npy` derivatives use float32 and are loaded without pickle, only under `local/`.
FITS files are not written. No USB access is needed.
Code 2 preserves unavailable results or failed synthetic criteria. Code 1 covers errors or incomplete work.
The version remains 0.10.0a1.

## Diagnose frozen results

The [missed-detection diagnostic (French)](docs/DIAGNOSTIC-MANQUES.md) adds two recipes with the same dependencies.
They read a complete score and its frozen positions, then draw the findings.
The two commands in the [new mission (French)](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--comprendre-les-points-manqués) use the previous exercise's score.
They return 0 when the diagnostic is complete, even if some causes remain unknown.
No new injection or search is run. Pixels are loaded only to draw figures.
JSON/CSV/Markdown and PNG outputs go into new folders under `local/`.
Errors or inconsistencies give code 1 and retain incomplete states. No overwriting or USB access occurs.
The version and thresholds remain unchanged.

## How maxima are created or missed

[Batch 21 on missing maxima (French)](docs/ABSENCES-MAXIMA.md) adds separate recipes with the same dependencies.
The cache-based review requires complete scores, diagnostic 19 and trace 20.
The independent synthetic benchmark is generated, traced and drawn with three commands in new folders under `local/`.
The trace replays convolution and peak-finder gates with unchanged parameters. It requires the same seeds and positions.
There is no USB access, new real-image injection or track association.
A divergence, changed input or incompatible version causes a refusal. Partial outputs are retained.
The library sources used are pinned, not updated.

## Test representative angular motions

[Batch 22 (French)](docs/MOBILES-REALISTES.md) adds a separate recipe to generate derivatives, analyse without answers, then score and draw.
Dependencies remain those of the project.
Allow about 320 MB per real context for 19 series of eight derivatives, and more for reproduction in new folders.
The four angular speeds are scenarios, not ephemerides of identified objects.
Header-derived scale remains nominal and declared times remain unqualified.
A negative result for the engine's slow-motion capability is retained. Complete outputs and unavailable results remain distinct.
Analysis uses only the prepared local copies.

## Try the separate slow-motion profile

The [illustrated slow-moving-object guide (French)](docs/MOBILES-LENTS.md) provides nine commands using the installed analysis and figure tools.
It starts by creating two synthetic backgrounds. No external storage device is needed for the exercise.
The new contract requires eight frames over 30 to 45 declared minutes. The historical contract remains unchanged.
Outputs remain in new folders under `local/`.

A score result can give code 2: the planned synthetic criterion was not met, even though computation finished.
The guide explains the two observed failures, static images and optional animation.
Allow space for 104 new working image planes per context and for each retained reproduction.
The current package displays `0.17.0a2`, the Python equivalent of `0.17.0-alpha.2`.
The historical recipes above describe their original versions.
To resume an earlier trial, keep its exact commit, sources and results. Do not replace its hashes.

The [illustrated missed-detection diagnostic (French)](docs/DIAGNOSTIC-MOBILES-LENTS.md) adds thirteen commands with the same dependencies.
It first reads the existing synthetic scores, then creates a new benchmark without a regular grid.
Allow new folders for diagnostics, sixteen synthetic images, their copies and derivatives.
Reading an earlier score checks its files. An isolated `score.json` is not enough.
An incomplete or modified earlier score is refused. No USB access is needed.

The [slow-detector trace guide (French)](docs/TRACE-MOBILES-LENTS.md) adds four commands using retained synthetic results.
It uses the same dependencies, with Photutils 3.1.1 and its pinned sources.
Keep score folders and their linked files. The trace verifies replay before comparing with the answers.
Drawing uses the resulting caches. It does not rerun detection. Choose new output folders.

## Try the reduced neighbourhood

Follow the [illustrated comparison guide (French)](docs/VOISINAGE-REDUIT.md).
It reuses the slow profile's dependencies and track parameters.
Only the new detector's neighbourhood changes, from five to three reduced-grid cells. The brightness threshold remains the same.
The nine commands create two new synthetic backgrounds and compare the profiles.
Choose new local folders. No USB device is needed.

## Examine several series

The [expanded-test guide (French)](docs/ESSAI-SEESTAR-ELARGI.md) explains plan preparation, copies and comparison.
It uses the dependencies already required by the slow profiles and figures. No new package is required.
The public synthetic path provides three commands. The real-data path adds a planning command and a verified-copy command.
Analysis and drawing then use only local copies. Keep new real-data reports and media in `local/`.

## Prepare a positive control

Follow the [illustrated control guide (French)](docs/CONTROLE-POSITIF-REEL.md). No new dependency is added.
Preparation uses the earlier local exploratory inventory and retains configuration-contract refusals.
Copying can reuse a local workset with `--local-workset`, without reading the storage device again.
The reference command requires `--allow-date-query`. It sends only the fixed name and eight dates to JPL Horizons.
Evaluation and drawing remain offline.
Code 2 retains an unvalidated control. It does not mean a read error.

## Planned portable distribution

The [internal-trace batch (French)](docs/TRACE-DETECTEUR.md) uses the same dependencies, including **Photutils 3.1.1**, without an update.
Access to internal functions is isolated and checked against installed-source hashes. A different library is refused.
The synthetic benchmark is generated, traced and drawn in three new folders under `local/`.
Replay on existing caches requires a complete score and its batch 19 diagnostic.
It reanalyses pixels to explain detector decisions, without changing thresholds, recomputing tracks or replacing candidates.
Errors give code 1. Existing folders are not overwritten.
The new tutorial explains commands and limitations.

A self-contained archive will need a redistributable interpreter, libraries, their licence notices and a way to obtain the corresponding source code.
The `.bat` launchers will use relative paths and correctly quoted arguments.
Nothing should write to originals or require a system service.

Validation on a standard Windows 11 account is required:
extract into a path with spaces and accented characters; launch without Python installed; run offline; process the pilot;
and exit in a controlled way when the disk is full or write permission is missing.
The portable goal will be announced as achieved only after these tests.

Initial installation may require Internet access. Scientific analysis must work without a network.
Required catalogues, astrometric indexes and time tables will be prepared explicitly in advance, with licences and provenance.
