# Build the application, step by step

[French source](../DEMARRER-DE-ZERO.md). Source commit: `2c51c9aa62549e4830586d4d48ac4656e3cfc8bb`.
**Translation scope: complete guide.** All 912 lines of the initial source are translated. Coordinator review synchronizes current navigation, historical version notices, prerequisites and quadrant wording. Historical exercises retain their dated evidence; they were not rerun for translation.

**Want to try real photos?** Follow [Recover the three possible passes, from zero](REPRODUIRE-SATELLITES.md).
That separate pathway gives all the commands and images for the sixteen authorized FITS.
It explains the supplied calibration and limits of the three known-satellite associations. No identity is confirmed.

This pathway is written for a beginner, including a 10-year-old child. You can do one step, look at its result, then pause. Ask someone to help install Python or Git if you do not know them yet.

**Our goal:** get the project's recipes, rebuild the application on your computer and try **the modules presented in this pathway** with invented sky images. You talk to this application through commands in PowerShell. Not all the project's future functions are built yet.

![Diagram of our journey, from downloaded code to images and reports](../images/debutant-parcours.png)

*A learning diagram, not a screenshot. [SVG version](../images/debutant-parcours.svg).*

## 1. Five words to start

| Word | What it means here |
|---|---|
| Source code | Written recipes telling the computer what to do |
| Folder | A box containing files or other folders |
| Command | A short instruction you write to the computer |
| FITS image | A sky image with a label containing information |
| Synthetic | Invented by our program for practice; no real observation |

A **pixel** is a small square in an image. A **report** is a notebook of results. An **error** is useful information too: stop to understand it.

## 2. Prepare Python and Git

Python runs the recipes. Git retrieves their public version. Start with [Python for Windows](https://www.python.org/downloads/windows/) and [Git for Windows](https://git-scm.com/install/windows). Use official sites. Detailed explanations are in [INSTALL.md](../../INSTALL.en.md).

Open **PowerShell** from the Windows Start menu. Write one line, then press **Enter**. Copy only the contents of command blocks; do not add the three small backticks surrounding blocks in this document.

```powershell
py -3.13 --version
git --version
```

**You should see:** a Python number starting with `3.13`, then a Git number. The project was run with Python 3.13.6; your patch number may differ. The project's technical minimum is Python 3.12, but this pathway uses the `py -3.13` launcher to keep things simple.

**If Windows says the command cannot be found:** the tool is missing, or the window was opened before installation. Finish installing it, close and reopen PowerShell, then retry. Do not continue unless both tools respond.

## 3. Get the recipes

We will work in a new `AtelierGAR` folder in your Documents. These commands do not touch a USB drive.

```powershell
Set-Location ([Environment]::GetFolderPath('MyDocuments'))
git clone https://github.com/steveprudhomme/gnu-astrophotography-recycle.git AtelierGAR
Set-Location AtelierGAR
```

**You should see:** download messages, then you should find `README.md`, `pyproject.toml` and the folders below. Downloading requires Internet. If `AtelierGAR` already exists, keep it and choose another name for a new workshop; do not delete a random folder.

![Folders shown as six drawers: recipes, checks, examples, notebook, private work and tools](../images/debutant-dossiers.png)

*Simplified diagram, not a screenshot. [SVG version](../images/debutant-dossiers.svg).*

| Drawer | Its role |
|---|---|
| `src/gar/` | The application's recipes |
| `tests/` | Automatic checks of the recipes |
| `examples/` | Recipes that make our synthetic images |
| `docs/` | This notebook's explanations and images |
| `local/` | Results of your trials, kept on your computer |
| `.venv/` | The Python toolbox created in the next step |

Stay at the root of `AtelierGAR` for the following commands. Type `Get-Location` to find out where you are.

## 4. Build your toolbox and the application

Each line waits for the previous one to finish. Installation may take a few minutes and require Internet.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/dev-tested.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\gar.exe --version
```

**You should see:** the installed version. The current delivery is `0.17.0a3`, equivalent to `0.17.0-alpha.3` in [VERSION](../../VERSION).
This lesson’s historical evidence used `0.10.0a1`. Test counts and dated results remain tied to their version.

The first line makes the `.venv` box. The second puts tools inside. The third command rebuilds and installs the application from **all its source code**. The final dot `.` means “this folder”: keep it. The `-e` option links the application to its recipes, making code changes visible during learning.

To make this pathway's plots and short GIF animation too:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/figures-tested.txt
```

These drawing tools are separate from analysis tools. We call `.venv`'s Python directly: no PowerShell activation command is needed.

## 5. Check the build before playing

```powershell
New-Item -ItemType Directory -Path local/parcours -Force
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp="local/parcours/tests-01"
.\.venv\Scripts\python.exe -m pip check
```

**You should see:** tests completed without failures, followed by `No broken requirements found.`
The historical `0.10.0a1` edition showed `316 passed`: those 316 checks included series preparation.
The current count depends on the installed commit. This translation claims no new full-suite total.
Passing tests do not certify the telescope or its clock. Preserve any failure message before continuing.

The first line prepares the `local` and `parcours` boxes for trials. `-Force` keeps these folders if they already exist; this command does not empty them. Create them before testing: the test program does not create all parent folders of its temporary space itself.

Choose a new test-folder name for each rerun, such as `tests-02`: the testing tool may clean its temporary folder. If you see `FAILED`, stop, keep the message and ask for help, giving the failing check's name.

## 6. Understand the application's three answers

After an application command, you can write:

```powershell
$LASTEXITCODE
```

| Answer | Simple meaning |
|---|---|
| `0` | Work was produced and this command's criteria are satisfied |
| `2` | The report exists, but contains a limit, exclusion or unmet criterion to read |
| `1` | Work could not be completed; read the error message |

**The number 2 is not always a failure.** For times, it is even expected: a header does not prove a clock's accuracy. We will state this in every mission.

All `local/parcours/...` names below are new. If an output folder already exists, choose another name and also adjust commands that reread it. The program protects previous results.

## 7. Mission: inventory images

An inventory lists what we have, like counting pieces in a game.

```powershell
.\.venv\Scripts\python.exe examples/make_demo.py local/parcours/inventaire-images
.\.venv\Scripts\gar.exe inventory local/parcours/inventaire-images --output local/parcours/inventaire-rapport
```

**Look at:** `local/parcours/inventaire-rapport/report.md`. Details and file hashes are in `manifest.json`. A SHA-256 hash is like a calculated label: if file bytes change, this label helps reveal it.

![Results of the small synthetic inventory](../images/exemple-inventaire.png)

*Plot from an actually calculated synthetic example, not personal observations. [Reference tutorial section 3](TUTORIEL.md#3-understand-the-results) explains the columns.*

## 8. Mission: organize sessions and examine times

A session is a group of images that might belong together. The application uses labels; it does not move images.

```powershell
.\.venv\Scripts\python.exe examples/make_sessions_demo.py local/parcours/seances-images
.\.venv\Scripts\gar.exe inventory local/parcours/seances-images --output local/parcours/seances-inventaire
.\.venv\Scripts\gar.exe sessions local/parcours/seances-inventaire/manifest.json --output local/parcours/seances-rapport
```

**Expect:** five groups in this example. Code 2 signals exclusions to read, not lost files.

![Groups in the synthetic example](../images/exemple-seances.png)

To try the time diagnostic on an example designed for it:

```powershell
.\.venv\Scripts\python.exe examples/make_timing_demo.py local/parcours/heures-images
.\.venv\Scripts\gar.exe inventory local/parcours/heures-images --output local/parcours/heures-inventaire
.\.venv\Scripts\gar.exe timing local/parcours/heures-inventaire/manifest.json --output local/parcours/heures-rapport
```

**Expect:** the report exists and the code is 2. A regular sequence of labels does not prove that the time is correct.

![Synthetic example with time details to examine](../images/exemple-horodatages.png)

*Both plots are synthetic examples. Read `report.md` in each report folder.*

## 9. Mission: examine the sky map and prepare copies

A **WCS** is a recipe transforming a position in the image into a position on the sky. Checking that a recipe is written down does not yet prove it is correct.

```powershell
.\.venv\Scripts\python.exe examples/make_wcs_demo.py local/parcours/wcs-images
.\.venv\Scripts\gar.exe inventory local/parcours/wcs-images --output local/parcours/wcs-inventaire
.\.venv\Scripts\gar.exe wcs local/parcours/wcs-inventaire/manifest.json --output local/parcours/wcs-rapport
.\.venv\Scripts\python.exe examples/make_workset_demo.py local/parcours/copies-entree
.\.venv\Scripts\gar.exe workset local/parcours/copies-entree/selection.json --output local/parcours/copies-rapport
```

**Expect:** code 2 for `wcs`, because the first label list is incomplete; code 0 and three verified copies for `workset`. Invented files stay on the computer.

![Synthetic example of copies and complete headers](../images/exemple-workset.png)

## 10. Mission: compare stars to a reference list

A reference list resembles an answer sheet prepared in advance. In this mission, it is entirely invented. The program measures deviations without changing the map to improve its score.

```powershell
.\.venv\Scripts\python.exe examples/make_astrometry_demo.py local/parcours/etoiles-entree
.\.venv\Scripts\gar.exe astrometry local/parcours/etoiles-entree/workset/workset.json --file-index 1 --catalog local/parcours/etoiles-entree/catalog.csv --output local/parcours/etoiles-rapport
```

**Expect:** 36 matches, a median deviation near 0,5 arcsecond and code 0. An arcsecond is a small unit of sky angle; it is not a second of time. The offset was deliberately added and must remain visible.

![The deliberate offset remains visible in the synthetic example](../images/exemple-astrometrie.png)

## 11. Mission: put three images in the same coordinate system

**Registration** means finding how to rotate and shift image coordinates to compare them with another image. Some stars are set aside: they are used afterward to check the result.

```powershell
.\.venv\Scripts\python.exe examples/make_gaia_frames_demo.py local/parcours/poses-entree
.\.venv\Scripts\gar.exe register local/parcours/poses-entree/workset.json --reference-index 4 --frame-indices 1 2 3 --output local/parcours/poses-recalage
.\.venv\Scripts\gar.exe gaia-frames local/parcours/poses-entree/workset.json --registration local/parcours/poses-recalage/registration.json --catalog local/parcours/poses-entree/catalog.csv --output local/parcours/poses-gaia
```

**Expect:** three results satisfying the example's criteria, code 0 for both commands. The catalogue imitates Gaia columns, but its stars are synthetic: no Gaia observations are downloaded here.

![Check on three synthetic frames; the known offset is preserved](../images/exemple-gaia-poses.png)

## 12. Mission: prepare questions about the clock

A photo's label may say “image created” without explaining the actual exposure instant. This mission makes a record of what is known and what evidence is still needed.

```powershell
.\.venv\Scripts\python.exe examples/make_time_evidence_demo.py local/parcours/preuves-entree
.\.venv\Scripts\gar.exe time-evidence local/parcours/preuves-entree/workset.json --output local/parcours/preuves-rapport
```

**Expect:** code 2, four files, three candidate images and zero qualified times. Even the example with many labels does not prove the clock is correct.

![Present labels are not accuracy measurements](../images/exemple-preuves-temps.png)

The six output files are explained in [tutorial section 15](TUTORIEL.md#15-prepare-timestamp-qualification-on-local-copies). The [campaign worksheet (French)](../CAMPAGNE-TEMPORELLE.md) explains copying five templates to prepare a future trial. These commands do not control the telescope.

## 13. Mission: find moving points

We now make invented stars, noise and moving points. **Noise** means small invented variations in brightness here. A **track** is the path followed by a point.

```powershell
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/parcours/mobiles-entree
.\.venv\Scripts\gar.exe moving-synthetic local/parcours/mobiles-entree/manifest.json --truth local/parcours/mobiles-entree/truth.json --output local/parcours/mobiles-rapport
```

**Expect:** 18 sequences, all six easy and three intermittent moving objects recovered, zero false candidates in three controls. The code is 0 if the recorded criteria are satisfied. Five missed objects in faint or very slow cases stay in the report: useful information, not results to erase.

The `truth.json` file contains answers because we invented the objects ourselves. The automatic search builds candidates **before** reading answers. They are used to count what it recovered or missed.

![Report of recovered and missed synthetic objects](../images/exemple-mobiles-bilan.png)

To make your plots and short animation:

```powershell
.\.venv\Scripts\python.exe examples/plot_moving_demo.py local/parcours/mobiles-entree/manifest.json local/parcours/mobiles-rapport/moving.json local/parcours/mobiles-figures
```

Open `moving-demo.gif` in this new folder. Coloured lines connect measured candidate positions; fixed stars stay in place in this example.

![Animation calculated from synthetic images and measured candidates](../images/exemple-mobiles-animation.gif)

*Entirely synthetic data, without a screenshot. This exercise's seconds and speeds are synthetic. Seeing a point move in this set is not discovering a real astronomical object.*

## 13 bis. Mission: find the search tool's limits

An automatic search can make mistakes. We will give it new invented images, without changing the rules to improve its score. Imagine hiding five marbles: **5/5** means “five recovered out of five hidden”. **0/5** is useful too: we found a difficulty.

Allow approximately 260 Mo for synthetic images, plus reports. Stay in the project folder and keep the drawing tools from step 4 installed. No exercise requires a USB drive.

### Make, measure, then draw

Write one line at a time and wait for it to finish before the next:

```powershell
.\.venv\Scripts\python.exe examples/moving_limits.py make local/parcours/limites-entree
.\.venv\Scripts\python.exe examples/moving_limits.py run local/parcours/limites-entree/suite.json local/parcours/limites-rapport
.\.venv\Scripts\python.exe examples/plot_moving_limits.py local/parcours/limites-entree/suite.json local/parcours/limites-rapport/limits.json local/parcours/limites-figures
```

The first line **makes** 120 small sequences, or 960 images. The second **examines** them with unchanged rules and stores findings. The third **draws** four images and a short animation. Return number 0 here means the trial was produced, not that every object was recovered.

**You should see:** a message announcing 120 analyzed sequences, then figures. Open `local/parcours/limites-rapport/report.md` to read results and `local/parcours/limites-figures/limits-grid.png` to see the first map.

### Read the map of recovered objects

In the following image, rows vary the point’s brightness and columns vary its speed. **ADU** is simply the number used here for brightness in synthetic images: peak 120 is brighter than peak 12. It is not a real star magnitude.

![Each cell shows how many synthetic points are recovered out of five trials](../images/limites-detecteur-grille.png)

*Plot from an actual calculation, using entirely synthetic data. Zeros are preserved.*

**Notice:** points at 0,03 pixel per synthetic second are never recovered. They move too slowly for this search tool's rules. The faintest points are also difficult to recover. The 1/5 cannot tell us what would happen in every other trial.

### Add “grain” to the image

Noise resembles small grains that make a photo hard to read. We tried the same point with four amounts of noise. **Sigma** here indicates the usual size of these small variations.

![The same synthetic moving object becomes hard to recover as noise increases](../images/limites-detecteur-bruit.png)

**Expect:** 5/5 recovered for noise 2 and 4, then 0/5 for 8 and 16. These are results from these invented images, not a universal telescope rule.

### What if the whole image slides?

Imagine stars drawn on a sheet: moving the sheet makes all stars seem to move. The search tool may mistake them for the moving objects sought. We call these **false candidates**.

Open `local/parcours/limites-figures/limits-comparison.gif`:

![Aligned images on the left; sliding synthetic field on the right makes stars become false candidates](../images/limites-detecteur-animation.gif)

The green circle shows the object we hid: the known answer, added to the drawing **after** searching. Orange crosses show other candidates found by the program. On the right, drift of 0,15 pixel/s gives 40 false candidates in this sequence; over five sequences in this condition, there are 200.

**Take care with this experiment:** the search tool expects already aligned images. We deliberately broke that rule to understand its limit. It has not yet put images back in place in this mission. A future task may compare before and after putting them in place, called **registration**.

![Report of aligned images, synthetic drifts and rotations](../images/limites-detecteur-geometrie.png)

Trials without moving objects give zero false candidates, but this does not prove the program will never be wrong. Five repetitions per situation remain a small exercise. For details and files, read [detector limits (French)](../LIMITES-DETECTEUR.md) or [tutorial section 18](TUTORIEL.md#18-test-the-limits-without-changing-the-rules).

**If a step fails:** keep its message and created folder. `progress.json` shows completed batches; `incomplete` means the exercise is unfinished. Choose new names to resume, without erasing previous results.

## 13 ter. Mission: stabilize positions before searching

The previous mission showed a sliding sky can fool the search tool. We will try putting **positions** in the same coordinate system. Imagine a transparent sheet with points: rotate and shift it to put stars over those in the first photo. This is **registration**. FITS photos stay intact.

### Make the new exercise

Allow approximately 86 Mo for images, plus reports and drawings. Still in the project folder, write:

```powershell
.\.venv\Scripts\python.exe examples/moving_registration.py make local/parcours/recalage-mobiles-entree
.\.venv\Scripts\python.exe examples/moving_registration.py run local/parcours/recalage-mobiles-entree/manifest.json local/parcours/recalage-mobiles-entree/truth.json local/parcours/recalage-mobiles-rapport
.\.venv\Scripts\python.exe examples/plot_moving_registration.py local/parcours/recalage-mobiles-entree/manifest.json local/parcours/recalage-mobiles-entree/truth.json local/parcours/recalage-mobiles-rapport/comparison.json local/parcours/recalage-mobiles-figures
```

The first command makes **40 sequences, or 320 synthetic images**. The second searches for moving objects before and after registration. The third draws the report and animation. Wait for each line to finish before entering the next; choose other names if folders already exist.

**Expected second-command result:** `critères exploratoires : False`, with code **2**. The report was produced, but the trial does not satisfy every planned rule. You can then run the drawing command and read `local/parcours/recalage-mobiles-rapport/report.md`. Code 1 would mean work was impossible: keep the message and ask for help.

### Keep trials the program refuses

The program uses some stars to find how to rotate and shift positions. It keeps others to **check** its work, like questions not used to prepare an answer. These check stars must cover four image quarters, called **quadrants**.

![Report preserves available and blocked sequences](../images/recalage-mobiles-disponibilite.png)

Of 20 main sequences, the program can continue after registration for 15. It recovers their 15 moving objects. For the other five, it stops: the check stars do not cover all four quarters. This is no reason to erase trials or change the rule after seeing answers.

![One quarter has no check star, so registration is refused](../images/recalage-mobiles-refus.png)

*Synthetic image that was actually calculated and annotated. Blue circles here were used for fitting; orange circles are matched checks. The shaded area has no matched check. It is not a screenshot.*

### Compare the same trials

Comparing two teams means counting the same players on both sides. Here too, we compare **the same available sequences** before and after.

![False candidates and moving objects on the same comparable sequences](../images/recalage-mobiles-comparaison.png)

In seven comparable drift or combined sequences, false candidates go from **557 to zero**, and seven moving objects are preserved. This gives no result for three blocked sequences in those conditions. Five trials with only 12 stars are also blocked as planned: too few stars to check properly.

### Watch positions return to place

Open `local/parcours/recalage-mobiles-figures/registered-overlay.gif`:

![Raw positions left and registered positions right, overlaid on the same fixed synthetic background](../images/recalage-mobiles-animation.gif)

**The background is a frozen photo**, the first image. Drawn points show measured positions in eight images. These are not warped photos: an old bright point may remain visible in the background. On the right, star positions return to place; the search keeps the moving object. The green circle is the known answer added after searching, and orange crosses are this example's false candidates.

This example was chosen in the plan before the trial. It goes from 79 false candidates to zero, but other sequences' refusals stay in the report. The search tool received neither exact motion nor answers to calculate registration.

**Remember for this exercise:** small deviations on a few stars do not guarantee good checks across the whole image. Future work may study better check-star distribution, with a new plan. We had not yet tested this chain on the real Seestar at this stage. [Trial details (French)](../RECALAGE-MOBILES-SYNTHETIQUES.md) and [tutorial section 19](TUTORIEL.md#19-connect-registration-to-searches-for-synthetic-moving-objects) explain results and limits.

## 13 quater. Mission: distribute check stars

In the previous mission, some registrations were refused because stars kept for checks did not cover the whole image. We will try distributing these stars better, **before finding how to move the image**.

Imagine checking work in all four corners of a classroom. Asking only children near the door tells you little about elsewhere. Here, we visit all four image quarters, then available small cells, to hold out checks throughout. The other stars are used for fitting.

### Make the new set and compare

Allow approximately 108 Mo for images, plus reports. From the project folder, with the plotting tools from step 4 installed:

```powershell
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py make local/parcours/controles-spatiaux-entree
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py run local/parcours/controles-spatiaux-entree/manifest.json local/parcours/controles-spatiaux-entree/truth.json local/parcours/controles-spatiaux-rapport
.\.venv\Scripts\python.exe examples/plot_spatial_controls.py local/parcours/controles-spatiaux-entree/manifest.json local/parcours/controles-spatiaux-rapport/spatial.json local/parcours/controles-spatiaux-figures
```

Wait for each line to finish. We make **50 sequences, or 400 synthetic images**, then try both selections on the same images. All three commands give code **0** in this exercise; analysis announces `critères exploratoires : True`. Open `local/parcours/controles-spatiaux-rapport/report.md` for the report. If you read `None` in a cell, it means “result unavailable”, not “zero error”.

The previous mission's code 2 remains expected on **its old set**. We keep that result: new images and new seeds do not change the past.

### See the held-out stars

![Same measured stars, with two ways of holding out checks](../images/controles-spatiaux-selection.png)

*Entirely synthetic image. Blue circles serve fitting; orange ones are kept for checking. The program holds them out before fitting, without looking at answers or resulting errors.*

The new method still takes about a quarter of points, but visits available areas. It adds no star and does not change quality requirements.

![Available sequences with old selection and spatial selection](../images/controles-spatiaux-disponibilite.png)

**Expect:** on the same twenty main sequences of this new set, 17 are available with the old selection and 20 with the new one. The new selection recovers all 20 moving objects, without false candidates. This does not promise the same result for all sky images.

### Keep genuine refusals

![Three genuine difficulties in synthetic images: few stars, empty quadrant and narrow strip](../images/controles-spatiaux-negatifs.png)

All fifteen sequences intended to be insufficient remain refused. If a sky corner is missing, visiting the image does not create absent stars. The narrow strip also shows that points on each side are insufficient to check the whole surface.

Open `local/parcours/controles-spatiaux-figures/spatial-controls.gif` to follow distribution:

![Check selections in eight synthetic images of the same sequence](../images/controles-spatiaux-animation.gif)

*Pixels come from invented images, not screenshots. The first image is the common reference; the other seven show points selected before fitting.*

### What about real Seestar images?

We already use them for some diagnostics on local copies. For a moving-object search, the current sample of three frames and a stack is too short for our chain. **The proposed next milestone is preparing a compatible real series**, then an exploratory trial: see points and check candidates, without prematurely claiming a scientific speed measurement or a discovery.

![Prepare a real series, run an exploratory trial, then qualify measurements](../images/passage-seestar-pilote.png)

*Conceptual diagram, not a measurement result. [Moving to Seestar images (French)](../PASSAGE-AUX-IMAGES-SEESTAR.md) explains preparation; [spatial-check details (French)](../CONTROLES-SPATIAUX.md) explain the new exercise.*

If a command fails, keep the message and created folder. `progress.json` shows completed work; unavailable is not zero error. Resume in new folders after understanding the problem. This exercise needs no USB drive and changes no personal observation.

## New mission: prepare eight Seestar frames

**We now have eight real Seestar frames copied and verified on the computer.** The drive was read to make copies; nothing was written, moved or deleted on it. The next mission explains the exploratory search now performed on this series.

![Montage of eight real Seestar frames shared with authorization under CC0](../images/reels/seestar-serie-cc0.png)

*Real observations, different from previous missions' synthetic sets. The maintainer authorized these two public examples under [CC0 1.0 (French notice)](../images/reels/LICENCE.md). Grayscale display is stretched to view pixels; it is not scientifically calibrated. FITS files and private labels remain local.*

### Understand the boxes before copying

The original box keeps telescope photos. We prepare a **copy list**, then a second box on the computer. For each file, compare its **hash** before and after copying: all three hashes must be identical. A hash is calculated over all bytes, not only what your eye sees.

In the exercise below, originals are **invented and already on the computer**. You can repeat everything without a USB drive. Do not use personal-observation paths for this small exercise.

### 1. Make and count twelve invented photos

```powershell
.\.venv\Scripts\python.exe examples/make_series_demo.py local/parcours/serie-archives
.\.venv\Scripts\gar.exe inventory local/parcours/serie-archives --output local/parcours/serie-inventaire
```

**You should see:** twelve files and no duplicates. These small synthetic images have an invented mosaic resembling the pixel layout of a colour sensor. They do not reproduce every aspect of the Seestar.

### 2. Prepare a list of eight copies

```powershell
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py plan local/parcours/serie-inventaire/manifest.json --source-root local/parcours/serie-archives --output local/parcours/serie-plan
```

The program reads only the local inventory. It seeks a compatible group and takes the first block of eight successive photos meeting planned rules, without choosing the prettiest images. `--source-root` explicitly identifies the originals' box. This step does not open that folder or prove that its files are available yet.

**You should see:** available selection (`True`) and `local/parcours/serie-plan/selection.json`. Without a selection, code 2 indicates the shortage; read the report rather than inventing photos.

### 3. Make copies and verify hashes

```powershell
.\.venv\Scripts\gar.exe workset local/parcours/serie-plan/selection.json --output local/parcours/serie-copies
```

**You should see:** eight verified copies. This command reads listed originals and writes new files in the local box. It refuses files changed since inventory. It does not move originals.

### 4. Examine copies, then draw a preview

```powershell
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py audit local/parcours/serie-plan/plan.json local/parcours/serie-copies/workset.json --output local/parcours/serie-audit
.\.venv\Scripts\python.exe examples/plot_series_preview.py local/parcours/serie-audit/series.json local/parcours/serie-apercu
```

**You should see:** eight checked files, preparation `True`, then synthetic preview `True`. All six mission commands return 0 in this exercise. Open `local/parcours/serie-apercu/series-preview.png` and report `local/parcours/serie-audit/report.md`.

![Exercise's eight synthetic copies with the same display settings](../images/exemple-preparation-serie.png)

*Actually calculated synthetic images. Caption words “synthetic” and “real” matter: they tell you where pixels come from.*

The preview averages four neighbouring pixels for grayscale display. It keeps the same contrast setting, calculated on the first photo, for all eight. This changes no FITS and does not turn an image into a scientific measurement.

### 5. Understand the result

“Copies prepared” means files match and pixels are readable with the observed configuration. It does not yet mean the stars are registered, the clock is accurate or a moving point was found. If an error occurs, keep the message and partial results, then choose a new folder after understanding the problem.

![First real Seestar frame, authorized CC0 example](../images/reels/seestar-pose-01-cc0.png)

*Real example shared under [CC0 (French notice)](../images/reels/LICENCE.md). Visible grain is not erased to promise accuracy; this rendering is for learning. Automatic tests always use synthetic data.*

The next task could now adapt the exploratory search to the prepared real series: process pixels correctly, register positions and examine candidates. [Preparation details (French)](../PREPARER-SERIE-SEESTAR.md) explain checks. [Seestar transition status (French)](../PASSAGE-AUX-IMAGES-SEESTAR.md) distinguishes completed preparation and analysis still to do.

## New mission: align stars and search for a moving object

**We have now tried the chain on eight real frames: alignments accepted, search completed with zero candidates.** A real GIF exists in local results. This does not mean every possible object would have been visible. Here, learn with invented images whose answers we know.

Imagine photographing a sheet of points eight times. If your hand moves, all points seem to slide. First put sheets back in the same place: **alignment**, also called registration. We use some stars to calculate it. Others are kept as **checks**: they check the result without contributing to the calculation. A point still moving could become a **candidate**, to examine more closely.

![Synthetic images before and after alignment; circle follows a measured candidate](../images/exemple-pilote-seestar.gif)

*Learning simulation, not the real Seestar GIF. Circles come from program-found positions, not generation answers. Animation changes frame every 0,6 second; this is not the telescope's actual cadence.*

### 1 — Make a practice sky

From the project root in PowerShell, after the installations already explained. Every output folder must be new: use another name when repeating.

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/parcours/pilote-mobile
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/parcours/pilote-mobile/plan/plan.json local/parcours/pilote-mobile/workset/workset.json local/parcours/pilote-mobile/audit/series.json --output local/parcours/pilote-mobile-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/parcours/pilote-mobile-analyse/pilot.json local/parcours/pilote-mobile-figures
```

The first command invents eight photos, their small overall motion and a moving point; it prepares and checks copies. Answers are in `truth.json`, which the second command never reads. The second finds stars, calculates alignments and searches for tracks. The third draws results. Photo files stay intact.

**You should see:** three codes 0, eight prepared copies, seven accepted alignments and one candidate. Open `local/parcours/pilote-mobile-figures/blink.gif`. Raw photos are on the left; the aligned display is on the right. A cyan circle marks the candidate. For a larger view, open `candidate-01-review.png` in the same folder.

![Thumbnails of the moving point deliberately added to eight synthetic images](../images/exemple-pilote-seestar-candidat.png)

*The same field patch is shown eight times. The point advances while the star background is aligned. This synthetic candidate checks the program; it does not prove that a point in real images would be an asteroid.*

### 2 — Check with a sky without moving objects

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/parcours/pilote-temoin --case control
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/parcours/pilote-temoin/plan/plan.json local/parcours/pilote-temoin/workset/workset.json local/parcours/pilote-temoin/audit/series.json --output local/parcours/pilote-temoin-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/parcours/pilote-temoin-analyse/pilot.json local/parcours/pilote-temoin-figures
```

**You should see:** three codes 0, accepted alignments and zero candidates. We added no moving object to this sky. This control helps check that the program does not create a track simply because the camera moves.

### 3 — Understand a useful refusal

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/parcours/pilote-refus --case insufficient
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/parcours/pilote-refus/plan/plan.json local/parcours/pilote-refus/workset/workset.json local/parcours/pilote-refus/audit/series.json --output local/parcours/pilote-refus-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/parcours/pilote-refus-analyse/pilot.json local/parcours/pilote-refus-figures
```

**You should see:** codes **0, 2, 0**. Twelve stars do not provide enough checks: the search is blocked. In `pilot.json`, `candidate_count` is `null`: we do not know how many candidates this search would have found. This differs from the previous control's zero, where the search took place. The GIF shows only raw photos, without pretending they were aligned.

![Held-out star checks in the successful synthetic exercise](../images/exemple-pilote-seestar-controles.png)

On the left, each point shows a measured error on check stars; it must stay below the red line. On the right, each bar counts matched checks; at least ten are needed. They must also occupy all four field quadrants, meaning its four quarters and enough cells: these two plots alone are insufficient.

### What to remember for real photos

To search for points, four pixels are combined into a 2×2 mean; detected centres then return to the original photo's coordinates. Alignments move **measured positions**. Only the GIF display interpolates an image to show results; that drawn image does not measure motion. Times come from file declarations, without guaranteed accuracy.

On the real series, all seven alignments passed checks and no candidate was found with rules fixed before the trial. The image owner authorizes CC0 publication: here is the real GIF, distinct from the invented exercise set. Reports, positions and FITS stay in `local/`. [Pilot details (French)](../PILOTE-MOBILES-SEESTAR.md) explain limits, filenames and return codes. If a trial fails, keep its message and partial folder; correct the cause, then use a new output.

![Real Seestar images published under CC0: raw left, aligned display right](../images/reels/seestar-pilote-cc0.gif)

*Left: watch stars between photos. Right: the display brings them near the same place. Images remain noisy; no moving point was found by this search. Animation changes photo every 0,6 second for viewing, without reproducing telescope cadence. [CC0 notice (French)](../images/reels/LICENCE.md) tells which images are public and their origin.*

## New mission: recover deliberately added points

We tried eight real images and found zero candidates. But would the program have recovered a faint point if one existed? To check, we deliberately add points with known positions. This is an **injection**. Added points are invented, even with a real photo background.

You can repeat this exercise without personal observations. First make the whole background, then keep its already calculated alignment. Add one moving point per series. Three brightnesses, four speeds and three starts give `3 × 4 × 3 = 36` series, plus a **control** without an added point.

![Entirely synthetic exercise: control, faint addition and brighter addition](../images/exemple-injections-animation.gif)

*Green: we reveal the added position after searching. Cyan: the program actually matched a candidate to the point. A green circle alone is not a detection. All three image patches have identical field limits and contrast; animation advances every 0,6 second for viewing.*

### 1 — Prepare a practice background

In PowerShell, work from the repository root after completing the installations already explained. Allow approximately 100 Mo for the exercise and choose new output names.

```powershell
.\.venv\Scripts\python.exe examples/make_injection_background.py local/parcours/injections-fond
```

This command invents one hundred stars, noise and eight photos with small camera motion. It prepares copies, then calculates alignments. Test-point paths are clear in this exercise to check simple cases; real images are harder.

**You should see:** eight prepared copies, a search without moving objects that gives zero candidates, then a ready synthetic background. FITS files are invented learning images.

### 2 — Add points without touching FITS

```powershell
.\.venv\Scripts\python.exe examples/injection_recovery.py generate local/parcours/injections-fond/pilot/pilot.json local/parcours/injections-suite
```

**You should see:** 37 prepared sequences. Derivatives are `.npy` arrays in `planes/`, small sheets of numbers for this test. The program keeps FITS photos intact. It also writes `truth.json`, the answer sheet.

### 3 — Let it search without showing answers

```powershell
.\.venv\Scripts\python.exe examples/injection_recovery.py analyze local/parcours/injections-suite/manifest.json local/parcours/injections-analyse
```

**You should see:** 37 frozen completed analyses. Look at the command: it does not receive `truth.json`. The program must find candidates and record hashes first. We do not use the answer sheet to help the search.

### 4 — Count successes and misses

```powershell
.\.venv\Scripts\python.exe examples/injection_recovery.py score local/parcours/injections-suite/manifest.json local/parcours/injections-suite/truth.json local/parcours/injections-analyse/analysis.json local/parcours/injections-bilan
```

The program can now read answers and compare. For this exercise, **expect 12 points recovered out of 36, 24 missed and zero unavailable**. The no-addition control remains without candidates. We keep the misses: do not change the rules merely to turn every result into a success.

A very slow point is deliberately below the search tool's planned minimum speed. Other points are too faint in this trial. “Unavailable” would mean testing could not happen, for example because the point leaves the field; this differs from a tested, missed point.

### 5 — Look at the report

```powershell
.\.venv\Scripts\python.exe examples/plot_injection_recovery.py local/parcours/injections-bilan/score.json local/parcours/injections-figures
```

All five mission commands return **0** in the delivered exercise. Open `local/parcours/injections-figures/recovery-grid.png`, then `injection-comparison.gif`. The readable report is `local/parcours/injections-bilan/report.md`.

![Recovery map on the entirely synthetic set](../images/exemple-injections-carte.png)

Each cell counts recovered points from three fixed starts. For example, `3/3` means all three additions in that cell were recovered; it does not promise finding every sky object. Blocked cases are reported with code 2 and unknown numbers `null`; file errors may give code 1 and an incomplete folder to keep. Use a new output after correction.

### What about the real Seestar background?

The same protocol, on derivatives of eight real copies, recovered **10 artificial additions out of 36**, with 26 misses and no blocked case. The no-addition control exactly reproduces the first natural result: zero candidates. We did not discover ten objects: we recovered ten points we added ourselves. Backgrounds differ in images, noise and times; their counts are not a statistical sensor comparison.

This test keeps already accepted registration and does not recalculate it. It checks neither the exact time, the limiting magnitude nor every aspect of a real star’s behaviour. [Injection details (French)](../INJECTIONS-SEESTAR.md) give rules, expected individual results and limits. New public figures are synthetic; mixed animations on the real background and their reports remain local. The five already authorized real CC0 media files remain in the documentation.

## New mission: understand missed points

The search did not recover all artificial additions. We will examine **which stage already lacks information**, without changing the rules. Think of three gates: recorded points, photos' common field, then retained points after removing those appearing fixed.

This mission uses the previous mission's result. Finish its five commands first if you lack `local/parcours/injections-bilan/score.json`. We make no new addition and do not rerun the search for this diagnostic.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_injection_misses.py local/parcours/injections-bilan/score.json local/parcours/diagnostic-manques
.\.venv\Scripts\python.exe examples/plot_miss_diagnostics.py local/parcours/diagnostic-manques/diagnostic.json local/parcours/diagnostic-figures
```

Choose new outputs when repeating. **You should see:** two codes 0, then a synthetic diagnostic of 24 misses: nine speeds outside the planned range and fifteen cases with too few nearby points from detection onward. Twelve recoveries remain unchanged. Code 0 says the operation finished, not that every sky mystery is solved.

![Miss report on the exercise's entirely synthetic images](../images/exemple-diagnostic-manques.png)

Open `local/parcours/diagnostic-manques/report.md` for the readable table. `diagnostic.csv` classifies each addition; `diagnostic.json` keeps evidence for each of eight photos. Images are in `local/parcours/diagnostic-figures/`.

![Too-slow synthetic addition: eight nearby presences, then removal as a fixed point](../images/exemple-diagnostic-vitesse.png)

At the top, each column is a photo. Rows say whether a recorded point is near where we added ours, before and after stages. At least five are needed over enough time to search for a track. Yet a nearby point may be another source: proximity does not prove identity.

The green circle marks our known added position: **this is not a detection**. A cyan cross shows a retained nearby point; orange shows a removed nearby point. Gray marks a nearby source in the no-addition control, only as a possible clue. Pixels are drawn aligned for viewing, without rewriting photos or repeating measurements.

We compare a small 1,5-pixel neighbourhood with a wider 3-pixel one. Comparisons do not change search rules. If they indicate different stages, the report keeps “ambiguous neighbourhood”; it does not choose a convenient explanation. Unknown information stays unknown, not zero.

![Synthetic example without enough recorded nearby positions](../images/exemple-diagnostic-detections.png)

On the real background, the report lists **26 misses: nine outside the speed range and 17 others with fewer than five images containing a nearby point from detection onward**. Of these 17, nine have zero, four have two, three have three and one has four, at both neighbourhoods. Common-field and filter stages remove no extra support in these cases. We have not proved that brightness alone explains the misses.

Details are in [Understand misses (French)](../DIAGNOSTIC-MANQUES.md). The natural control keeps zero candidates; no discovery or new search is added. New public views are synthetic; mixed views on the real background stay local. Errors give code 1; keep the message and incomplete folder, correct the cause, then choose a new output. No USB access is needed.

## New mission: open the detector's notebook

We already know some additions lack enough nearby points. Now examine **how a point enters the list**. The detector is like an inspector: it proposes a small bright peak, checks shape and keeps its centre if far enough from the edge. We add a notebook to read decisions while keeping the rules.

![Detector gates, conceptual diagram](../images/exemple-trace-portes.svg)

A **raw maximum** is a peak proposed before shape checks. Its calculated centre may be slightly elsewhere. **Sharpness** and **roundness** are numbers describing the peak. If a number cannot be calculated, the notebook says so. It does not replace an unknown value with zero.

For practice, make twelve small, entirely invented images: a bright point, a faint point, a point defect, an elongated source, an edge and masked pixels, each with two planned noise patterns. Images with the same seed share noise; these are not twelve independent experiments. No Seestar file or USB drive is needed.

```powershell
.\.venv\Scripts\python.exe examples/make_detector_trace_demo.py local/parcours/trace-images
.\.venv\Scripts\python.exe examples/trace_detector_decisions.py local/parcours/trace-images/manifest.json local/parcours/trace-images/truth.json local/parcours/trace-bilan
.\.venv\Scripts\python.exe examples/plot_detector_trace.py local/parcours/trace-bilan/trace.json local/parcours/trace-figures
```

All three expected codes are **0**. Choose new outputs when repeating. The first command makes images and stores answers separately. The second fills the notebook without looking at answers, checks exact reproduction of the usual list, then compares traces to known points. The third draws this notebook, without calling the detector again.

Open `local/parcours/trace-bilan/report.md`, then `local/parcours/trace-figures/gates.png` and `examples.png`. Each table column is an image. Numbers show how many points are nearby at each gate. Starting peak and centre are counted separately.

![Gate presence on twelve entirely synthetic images](../images/exemple-trace-portes-calcul.png)

![Six entirely synthetic situations, first planned seed](../images/exemple-trace-situations.png)

The green circle marks our invented location: **this is not a detection**. Orange shows a proposed peak; cyan shows a retained centre; pink shows a removed centre. One point may fail several rules. The names “faint”, “elongated” or “masked” describe image generation: they do not promise detector results.

If no raw peak is nearby, keep that information without inventing a cause. It does not prove that the point is too faint, that a neighbour hides it or that the threshold is wrong. A nearby source is not necessarily our addition. We also examine three pixels for context; this changes no setting.

[Detailed explanations (French)](../TRACE-DETECTEUR.md) show how to apply this trace to results already stored locally. This mission rereads pixels, unlike the previous one. It creates no new track. An error, an incompatible version or a disagreement with preserved positions must stop the report; keep the message and partial folder, then use a new output after correction. Drawings refuse incomplete traces.

For 17 missed real-background additions, the notebook examines eight photos each: 136 situations. It recovers identical final lists. In 115 situations, no raw peak is proposed close enough; in 21, a nearby centre is retained. No nearby shape or margin rejection is observed in this batch. This **does not prove why 115 peaks are missing**. The same photos are reused; these 136 situations are not 136 independent experiments. No new moving object is discovered.

## New mission: understand why no peak is proposed

We added a notebook for shape checks. Now open the previous page: **how does the program propose a peak?** Imagine a mountain map in small squares. A bright square may have a higher neighbour. A peak may also be forbidden by a mask, too near an edge or fail to exceed the requested bar.

![Gates before a proposed peak, conceptual diagram](../images/exemple-maxima-portes.svg)

The program calculates a **convolved response** with its small shape model. This complicated name simply means a new number map. It gives no calibrated brightness. The program compares neighbours, removes forbidden centres and the border, then requires a height **greater** than the threshold: equality is insufficient. It also groups plateaus and breaks ties by its rules.

Keep the same settings and make twelve entirely synthetic images: six situations for two planned seeds. They show a bright isolated point, a faint point, a bright neighbour, a mask, a border and a plateau. The names say what we make, not what the program must answer. Same-seed noise is shared across situations; these are not twelve independent experiments.

```powershell
.\.venv\Scripts\python.exe examples/make_peak_absence_demo.py local/parcours/maxima-images
.\.venv\Scripts\python.exe examples/trace_peak_creation.py local/parcours/maxima-images/manifest.json local/parcours/maxima-images/truth.json local/parcours/maxima-bilan
.\.venv\Scripts\python.exe examples/plot_peak_absences.py local/parcours/maxima-bilan/trace.json local/parcours/maxima-figures
```

All three expected codes are **0**. The first command makes images and separates the answers. The second fills the maps without receiving these positions, checks that the peak list matches the library’s list, then looks at the answers. The third draws the completed notebook, without calling the detector again. Use new outputs for each trial.

Open `local/parcours/maxima-bilan/report.md`, then `gates.png` and `examples.png` in `local/parcours/maxima-figures`. Each table column represents an image. Each row counts nearby centres passing a gate. Examine the same circles of 1,5 then 3 native pixels; this does not change the detector.

![Gates calculated on twelve entirely synthetic images](../images/exemple-maxima-portes-calcul.png)

![Six entirely synthetic situations and their response samples](../images/exemple-maxima-situations.png)

The green circle marks the invented answer, **not detection**. Examined small centres and values come from the notebook; a proposed seed is not an identified astronomical object. When a row becomes empty, record the first gate but also keep the other obstacles. A neighbour may be higher while the response is also below the threshold.

Small blue squares exceed the threshold; orange ones do not. The number compares the best examined value with the threshold. A value greater than 1 is insufficient: look at the brighter neighbour, which may be higher elsewhere. A negative number belongs to this calculated map; it does not represent negative physical brightness. Tables use 1,5 pixel and thumbnails show a 3-pixel context; the report keeps both.

[Detailed explanations (French)](../ABSENCES-MAXIMA.md) reuse prepared local caches. The previous batch fixes 115 real-background situations without maxima; these are not 115 objects. The other 21 situations remain as context. An error, a different library or divergent lists must stop the report. Keep the message and partial output; correct the cause and choose a new folder. No USB access or new tuning is needed.

On the real background, the small circle gives 69 first empty gates at the local-maximum stage and 46 at the threshold; the larger circle gives 47 and 68. Total remains 115 absences. In 22 situations, the name of the first gate changes with wider examination. At each radius, 105 situations have no square centre above threshold and ten have some, but no nearby local maximum. **Do not add these counting methods: they describe the same situations.** Keep other obstacles and unknown physical causes.

In those ten above-threshold situations, the notebook also finds a higher neighbour in the planned comparison. It measures the neighbour; it does not thereby know the object’s identity or the image's whole physical story.

## New mission: search at the right speed

Our small search tool recovers some fast-advancing points. But imagine one advancing much less than a cell between photos: do its rules permit recovery? We will check with unchanged rules, even if the answer disappoints.

![Speeds and current domain, conceptual diagram without real photo](../images/exemple-realistes-domaine.svg)

An **arcsecond** measures a very small sky angle. A **pixel** is an image cell. With this exercise's declared numbers, one native cell represents approximately 2,393 arcseconds. The program requires at least 0,1 native cell per declared second: approximately 861 arcseconds per hour here. Examples 10, 30 and 60 are therefore too slow for the current range. The fast contrast case, 900, is inside, without guaranteed recovery.

Make two entirely synthetic eight-photo backgrounds. For each, keep a no-addition control, sixteen additions at different speeds and two bright technical controls. These controls advance at 0,5 native cell per second, without streaking. Other points are spread over seven positions during the exposure to represent a small streak. This remains a simplified model, not a real asteroid.

```powershell
.\.venv\Scripts\python.exe examples/make_realistic_motion_demo.py local/parcours/realistes-fonds
.\.venv\Scripts\python.exe examples/realistic_motions.py generate local/parcours/realistes-fonds/context-s2026111901/pilot/pilot.json local/parcours/realistes-injections-1
.\.venv\Scripts\python.exe examples/realistic_motions.py analyze local/parcours/realistes-injections-1/manifest.json local/parcours/realistes-analyse-1
.\.venv\Scripts\python.exe examples/realistic_motions.py score local/parcours/realistes-injections-1/manifest.json local/parcours/realistes-injections-1/truth.json local/parcours/realistes-analyse-1/analysis.json local/parcours/realistes-score-1
.\.venv\Scripts\python.exe examples/plot_realistic_motions.py local/parcours/realistes-score-1/score.json local/parcours/realistes-figures-1
.\.venv\Scripts\python.exe examples/realistic_motions.py generate local/parcours/realistes-fonds/context-s2026111902/pilot/pilot.json local/parcours/realistes-injections-2
.\.venv\Scripts\python.exe examples/realistic_motions.py analyze local/parcours/realistes-injections-2/manifest.json local/parcours/realistes-analyse-2
.\.venv\Scripts\python.exe examples/realistic_motions.py score local/parcours/realistes-injections-2/manifest.json local/parcours/realistes-injections-2/truth.json local/parcours/realistes-analyse-2/analysis.json local/parcours/realistes-score-2
.\.venv\Scripts\python.exe examples/plot_realistic_motions.py local/parcours/realistes-score-2/score.json local/parcours/realistes-figures-2
```

Generation prepares both synthetic pilots. `generate` adds points and stores answers separately; `analyze` searches without reading them; `score` compares frozen candidates to answers; the final tool draws without repeating the search. Open both scores' `report.md` files before viewing the drawings. Zero candidates does not prove an empty sky.

![Speeds and counts actually calculated on first synthetic background](../images/exemple-realistes-bilan.png)

At the top, read whether each speed is within the program’s range. Below, `0/2` means neither planned addition was recovered; it does not mean the image contains no object. Technical controls and the no-addition control are counted separately.

![Calculated animation with artificial points on an entirely synthetic background](../images/exemple-realistes-animation.gif)

The green circle shows the invented answer: **this is not a detection**. A cyan cross shows a matched candidate. Compare the slow point with the fast technical control. The animation plays at an artificial cadence 0,6 second per photo; it does not measure sky time. Pixels may be interpolated for viewing, not measuring.

If a step stops, keep the message and partial folder. An error gives code 1; code 2 preserves a refusal or an unmet check. Do not erase a disappointing result to choose better noise or a better position. Use new outputs after correcting a genuine error.

Recovering technical controls shows that the software path works in some conditions. **It does not show recovery of slow points excluded by its rules.** Passing tests and astronomical suitability are different questions. [Detailed explanations (French)](../MOBILES-REALISTES.md) preserve the limits, refusals and distinction between synthetic data, real-background additions and actual known objects. No identified-natural-object control was performed in this batch.

On two eligible real backgrounds, trials recover five then four additions out of eighteen, including both technical controls each time. None of the twelve slow additions per background is recovered. The third planned block is refused because of its duration: eighteen additions are unavailable, not eighteen missed. Results stay visible. They show slow-motion suitability needs separate review; no threshold is changed during this mission.

## Read your application version

The historical example is written **0.10.0-alpha.1**, or `0.10.0a1` for Python. “Alpha” indicates a project still under construction.
The current delivery is written **0.17.0-alpha.3**, or `0.17.0a3` for Python; see [VERSION](../../VERSION).
For a delivery, its public and Python forms name the same software state. A version number does not guarantee detecting every asteroid.

![Read a version, conceptual diagram with synthetic example](../images/semver-concept.svg)

[Versioning rules](../../VERSIONING.en.md) explain the three numbers and the [changelog](../../CHANGELOG.en.md) describes changes. The diagram’s examples, such as 1.2.3, are not already published versions.

## New mission: understand missing photos

Following a walker does not always take only six photos: enough time between them matters too.
The [three-bright-misses pathway (French)](../DIAGNOSTIC-MOBILES-LENTS.md) explains this with preserved slow-profile measurements.
It contains thirteen commands, tables, possible errors and images described in text.

Start with the [extra slow-profile mission](#extra-mission-follow-a-slowly-advancing-point) at the end of this guide.
It prepares the two required synthetic scores in `local/exercice-lents-score-1/` and `local/exercice-lents-score-2/`. Do not change their files.
The diagnostic shows photos with a nearby point and the duration covered.
A new synthetic sky then places stars irregularly to check orientation.
Engines and thresholds stay identical. No USB storage is needed.

**Check in your own words:** why do six photos over 25 minutes fail if the program requires 30 minutes?
Answer: the count is enough, but the duration is too short. Both rules must be satisfied.

## New mission: understand the detector's chosen peak

A small bump may exceed a line while staying below its neighbours.
The [slow-object tracing pathway (French)](../TRACE-MOBILES-LENTS.md) explains this with already preserved synthetic photos.
Four commands trace, then draw both backgrounds' decisions. No USB connection is needed.

![Calculated decisions on eight synthetic photos, with and without additions](../images/exemple-trace-lents-etapes.png)

**Read without the image.** The first three photos with additions have no nearby maximum. The next five have a retained centre.
Controls show the background without an added point. The guide also compares photos 1 and 4.
It gives files to check and explains errors, without changing the old results.

**Explain in your own words:** why may an above-threshold point be missed?
Answer: the program also requires a local maximum. A higher neighbouring value can prevent that stage.

## New mission: try a smaller neighbourhood

The [reduced-neighbourhood pathway (French)](../VOISINAGE-REDUIT.md) compares two detectors on the same synthetic images.
Only one number changes: the neighbourhood goes from five to three working cells.
The brightness threshold stays the same. Points must still satisfy shape and track rules.

![Calculated first new synthetic-background results, with reference and reduced-neighbourhood variant](../images/exemple-voisinage-bilan.png)

**Read without the image.** The variant recovers all six bright additions in the first background; the reference recovers four.
No faint addition is recovered there. The control produces no candidate.
The guide contains nine commands, files to check, errors and a fixed comparison of photos 1 and 4.

**Explain in your own words:** why read the control too?
Answer: recovering more points is insufficient. Check whether the program also proposes tracks without an added object.

### New mission — examine several short sky animations

The [expanded-trial guide (French)](../ESSAI-SEESTAR-ELARGI.md) makes two entirely synthetic sessions.
A series here contains eight frames, meaning eight images. Four series form the working batch.
You can repeat generation, searches and drawings with three explained commands.
Both profiles examine the same images, with preserved thresholds.

![Synthetic result: every series has one proposal in each profile](../images/exemple-essai-elargi-bilan.png)

**Read the image.** Each row equals 1 in both columns. Both programs may propose the same object.
The guide also shows eight static thumbnails and an optional GIF of an invented moving point.
On the real copies chosen for the project, four series give zero candidates in both profiles.
This absence does not prove nothing moves in the rest of the archive.

### New mission — check whether a trial is possible

A positive control uses a known object whose presence has been checked.
The [new preparation workshop (French)](../CONTROLE-POSITIF-REEL.md) shows the conditions to meet before a trial.
Make eight entirely synthetic images, then compare an invented speed with the program’s limits.
The invented point advances at 250 arcseconds per hour. The profile accepts 5 to 120.

![Synthetic example: eight speeds above preserved limit](../images/exemple-controle-positif-rates.png)

**Read the image.** All eight points equal 250 and exceed the line at 120. The program keeps the refusal.
The guide also shows verified copies, invented views and information that is still unknown.
An intact copy does not make its group eligible. Completed preparation does not mean a successful control.

## 14. Understand what you rebuilt

You have now installed the entire application from public recipes and tried the modules presented in this pathway. Here is where to look in the code to understand each building block:

| Recipe | Its responsibility |
|---|---|
| `src/gar/cli.py` | Read the command and call the correct module |
| `inventory.py`, `sessions.py` | List, then group labels |
| `timing.py`, `wcs_audit.py` | Examine available information and limits |
| `workset.py` | Check copies and preserve complete headers |
| `astrometry.py`, `registration.py`, `gaia_frames.py` | Compare positions and build registration |
| `time_evidence.py` | Prepare time evidence |
| `moving.py` | Detect, then associate points in synthetic images |
| `*_reports.py` files | Write result notebooks |
| `examples/` and `tests/` | Make trials and check recipes |
| `examples/moving_limits.py` | Try limits, keeping the search tool unchanged |
| `examples/moving_registration.py` | Connect registered positions to the search tool, preserving refusals |
| `examples/spatial_controls.py`, `compare_spatial_controls.py` | Distribute checks before fitting and compare methods |
| `examples/prepare_seestar_series.py` | Prepare a list, then examine local copies without reopening originals |

To try the recent survey modules, follow [the experimental archive pathway](FOUILLE-ARCHIVES.md).
It makes a synthetic sky, explains every command and preserves refusals. [Chapter 47](TUTORIEL.md#47-combine-protections-and-try-the-synthetic-survey) explains this integration.
These modules are installed with the rest of the application; that additional pathway guides their use.

The [reference tutorial](TUTORIEL.md) describes decisions and criteria before each code batch. Contracts explain exact formats. To learn how to change the application, start with a working code copy and a small explanation change; run checks before proposing it. You do not need to publish personal observations to learn.

## 15. If something does not work

| Message or situation | What you can do |
|---|---|
| `py` or `git` not found | Repeat tool installation and reopen PowerShell |
| `.venv\Scripts\python.exe` not found | Check the current folder and repeat step 4 |
| `No module named gar` | Install the project with `.venv`'s Python and `pip install --no-deps -e .` |
| Missing Matplotlib or Pillow | Install `requirements/figures-tested.txt` with the same `.venv` Python |
| “La sortie existe déjà” (output already exists) | Choose a new name without erasing earlier trials |
| “Tous les produits doivent rester dans local/” (all products must stay in local/) | Use the example paths within the project folder |
| Code 2 after `time-evidence` | Expected: read the report; no clock is qualified |
| Code 2 after `moving_registration.py run` | Expected in this exercise: some sequences are blocked; read the report and keep the refusals |
| Another code 2 | Read `report.md` and the criteria; preserve even disappointing results |
| Installation or test error | Stop, copy the useful message and ask for help without attaching private data |

Initial installation and code retrieval may use Internet. Analysis exercises above remain local. Generators create invented images; no exercise requires a USB drive or telescope connection. A portable application and real scientific uses still require further work and validation.

*Previous edition verification: a rebuild from a clean repository copy, with a new Python environment, 241 tests and 24 commands succeeded. The “Limits” addition adds 19 checks; 260 tests passed. This edition’s 27 commands were rerun successfully in new synthetic folders. All 960 limit-benchmark images, measurements and five figures were reproduced identically from committed code. This does not replace testing by a beginner child on a fresh computer.*

*The “Registration then search” addition adds 17 checks; 277 tests passed. The pathway’s 30 commands were rerun in new synthetic folders from committed code. The new analysis’s code 2 was preserved, with unmet criteria. All 320 images, 40 model/candidate reports and five mission figures were reproduced identically. No user trial with a child or on a fresh computer is claimed.*

*The spatial-check addition adds 20 cases; 297 tests passed. This pathway’s 33 commands were rerun in new synthetic folders from committed code. Expected codes were preserved, including 2 for the old mission and 0 for the new one. All 400 images, fifty model/candidate reports from both methods, the report and five illustrations from the addition were reproduced identically. No user trial with a child or on fresh Windows is claimed.*

*Series preparation adds 19 cases; 316 tests passed. This new mission’s six commands were rerun from clean commit `2e57d18` in new folders: twelve synthetic images and the preview were identical, and eight copies were prepared. Eight real copies were rechecked and both CC0 renderings regenerated identically, without new USB reading. The 33 previous commands and versions remain documented above; they were not rerun for this addition. Authorized real images are visual CC0 examples, not test data. No trial with a child or on a fresh Windows computer is claimed.*

*The exploratory pilot adds 19 cases; 335 tests passed in 83,31 seconds from clean commit `80ada2e`. Its nine commands were rerun in new folders with expected codes, including 2 for a refusal. Nominal models/positions/candidate and three illustrations were identical. The reproduced real trial keeps seven accepted models, zero candidates, eight intact copies and the same GIF, without USB access. The 39 earlier commands keep their evidence without all being rerun. These checks concern reproduction, not comprehension by a child or use on a fresh computer.*

*Real CC0 distribution adds three synthetic tests; 338 tests passed. From clean commit `305eeed`, three new real media files were reproduced identically. The initial two PNGs and three default-private renderings were unchanged, as were the report and eight copies. Five authorized media files are listed in the CC0 notice. No new search trial or new run of all exercises is claimed for this distribution.*

*Injections add 19 synthetic tests; 357 tests passed from clean commit `7c663f7`. Five new commands succeeded in new folders: the same 296 derivatives and 37 frozen results per background, with the same reports and figures. The synthetic background gives 12/36 artificial points recovered, and real-background derivatives give 10/36, with the natural control unchanged and copies intact. The 48 earlier commands keep their evidence without all being rerun. This checks exercise reproduction, not child comprehension or universal scientific validation.*

*The diagnostic adds 24 synthetic tests; 381 tests passed from clean commit `234c439`. Its two commands give 0 on already prepared exercise results. Diagnostics of 36 additions per background and their figures were reproduced identically; scores, candidates and photos stayed intact. The 53 earlier commands keep their evidence without all being rerun. No real search or injection was restarted, and no child comprehension or independent scientific qualification is claimed.*

*The detector notebook adds 42 synthetic tests; **423 tests passed** in 139,60 seconds from clean commit `f6ec207`. Its three commands give 0 in new folders: twelve images, twelve traces and two PNGs are identical. On the already local real background, 136 lists and traces of 17 cases were reproduced, with old scores and candidates preserved, without USB access or new injection. The 55 earlier commands retain their evidence without all being rerun. Three agents and the coordinator conducted an internal review, without a child comprehension test or independent scientific qualification.*

*The absent-maxima mission adds 48 synthetic tests; **471 tests passed** in 172,63 seconds from clean commit `f1f159f`. Its three commands give 0 in new folders; twelve images and traces and two PNGs are identical. On the already local real background, 136 traces of 17 cases were reproduced, with 115 absences and context 21 unchanged. Scores, candidates and photos stayed intact, without USB access or a new real-background injection. The 58 earlier commands retain their evidence without all being rerun. Illustrations are synthetic and the three-agent review is internal, without a child trial or independent scientific qualification.*

*The representative-motion mission adds 46 synthetic tests; **517 tests passed** in 210,82 seconds from clean commit `61cac96`. Its nine commands give 0 in new folders. Sixteen synthetic photos, 152 derivatives and 19 results per background, reports and three figures were reproduced identically. On two real backgrounds, technical controls were recovered, but twelve slow additions per background remain missed. A third block is unavailable because of excessive duration; it is not renamed “nothing found”. Sixteen authorized copies were taken in read-only mode; reproduction does not reread storage. The 61 earlier commands keep their evidence without all being rerun. Illustrations are synthetic; no natural positive control, child test or independent scientific qualification is claimed.*

## Extra mission: follow a slowly advancing point

**Goal:** try a new profile with eight photos five minutes apart.
Keep the old engine and trials. This profile uses new commands in new folders.

![New pathway keeps answers closed during search](../images/exemple-lents-etapes.svg)

The diagram shows five stages: prepare, add, search, compare and explain.
Eight photos span 35 minutes. This gives a slow point more time to move.
The new exercise's photos and points are entirely invented.

Open [Try the slow-moving-object profile (French)](../MOBILES-LENTS.md).
Follow the six steps in order, after completing this pathway's installation.
The guide contains the nine commands needed for both synthetic backgrounds.
It explains new words, expected files and possible errors.

A control is a series without additions. A candidate is a proposed track, without demonstrated identity yet.
The report compares candidates with known added positions. Answers stay closed during the search.
A missed or unavailable result stays in the notebook. Nobody moves an addition after seeing the results to improve the report.

**Small question to explain in your own words:** why may eight nearly simultaneous photos hide slow motion?
Possible answer: the point changes position too little over a very short time.

The new explanations follow our [accessible-writing rule](REDACTION-ACCESSIBLE.md).
Images also have written descriptions. You can understand the results without watching the animation.
The pathway targets beginners aged 10 and up; no child comprehension trial is claimed yet.

**Mission result.** All nine new commands finish; both reporting steps give code `2`.
Each synthetic background recovers five additions out of twelve. The criterion requires six bright additions to be recovered, but the counts are five then four.
The result stays in the notebook. Static photos and guide descriptions explain it without animation.
On two local real backgrounds, additions give six then nine recoveries out of twelve.
These are artificial trials on a real background, without an identified natural object or certified scientific suitability.
