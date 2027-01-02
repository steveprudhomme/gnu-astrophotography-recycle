# Compare stars in fictional images

[Version française](../ESSAI-STELLAIRE-FICTIF.md).

**Goal.** Compare two model widths without changing the historical engine, its thresholds or its caps.
This guide accompanies `0.17.0-alpha.60`, Python equivalent `0.17.0a60`.
**REG-18-G: monitoring corrected and checked without images; scientific trials remain suspended.**
See the [monitoring checks](SURVEILLANCE-PROCESSUS.md), with 16 image-free tests.
New public launches are blocked, without creating output or performing a calculation.
Displayed message: `Nouvel essai scientifique non autorisé. / New scientific trial not authorized.`
The verified outcome appears in section 6; a described procedure does not mean it was executed.
The [REG-18 plan](../../ROADMAP.en.md#reg-18--fictional-stellar-comparison-1-january-2027) links EX-18 requirements to T-18 checks.
The coordinator reread the private Google Drive guide; its contents are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The path targets beginners aged 10 and above with support; no child trial is claimed.

## 1. Understand the comparison

**Stellar extraction** finds the centres of bright points in an image.
**FWHM** describes a profile’s width at half its maximum.
The reference profile uses a FWHM of two reduced pixels; the separate candidate uses three reduced pixels.
A **reduced pixel** here represents the mean of a two-by-two square of native pixels.
Native pixels belong to the image before this reduction.

The threshold remains five times noise, with the same filters, masks, margins and isolation rules.
**Noise** is background variation that can resemble a weak signal.
The calculation kernel changes with width; the same multiplier does not guarantee the same false-alarm probability.
A **false alarm** here means a detection without a matched true source in the fictional scene.

![Fictional conceptual diagram: identical images for two widths, separate truth, design before reserve and refusals retained](../images/essai-stellaire-fictif.svg)

**Read without the image.** The REG-17 recipe creates fictional images before the comparison.
Both profiles receive identical pixels.
The invented source list stays separate; it guides neither detection nor fitting.
Design scenes are examined before the reserved set.
Reserved results and refusals are retained, without tuning after inspection.
This diagram shows no Seestar photo or measured detection.

## 2. Distinguish scenes and measures

The [REG-17 protocol](PROTOCOLE-EXTRACTION-STELLAIRE.md) fixes four scenes, their recipes and seeds.
A **seed** makes the same random draws reproducible.
Each scene has design and reserved versions, with different seeds.

| Scene | Invented sources | Frames per version | Native dimensions |
|---|---:|---:|---|
| Rich field | 64 | 8 | 512 × 512 pixels |
| Broad sources | 64 | 8 | 512 × 512 pixels |
| Sparse field | 32 | 8 | 512 × 512 pixels |
| Noise only | 0 | 8 | 512 × 512 pixels |

**Fictional truth** is the list of known positions of invented sources.
**One-to-one matching** allows at most one detection per true source, and one true source per detection.
The comparison finds the most pairs, then the smallest sum of squared distances.
Its descriptive radius is three native pixels; it is not a new admission gate.
Centroid errors are distances between true positions and measured centres.
A source-free scene has no defined recovery rate; it serves to count false alarms.
Translations move the entire star field from one frame to the next.
They represent no independent moving object; this benchmark checks extraction and registration only.

Reports keep counts before and after filters, reserved capacity and all six historical gates.
**Control stars** are reserved before fitting and then used to check the model.
Sufficient capacity does not guarantee matches, coverage, admission or comet recovery.

## 3. Prepare the local copy

**Prerequisites.** Use PowerShell at the repository root with its Python environment installed.
The [installation guide](../../INSTALL.en.md) explains this environment.
The protocol must already exist at `local/reg17-protocol-demo/protocol.json`.
The REG-17 guide explains how to rebuild it from the same source revision.
A stale protocol needs an explanation; do not replace it to bypass a refusal.

Each trial keeps a maximum duration of 600 seconds and process memory below 4 GiB.
Free RAM must exceed 1 GiB; free disk space must exceed 3 GiB.
**RAM** is working memory; a **GiB** represents 1,073,741,824 bytes.
Processing stays sequential, with at most eight frames per scene/width pair.
These work limits are not a universal hardware minimum.
Monitoring samples resources about ten times per second; it does not guarantee an instantaneous allocation cap.
Output directories must be new and under `local/`; earlier results are not overwritten.

## 4. Read historical design commands

1. Open the repository directory in PowerShell.
   Expected result: the `examples` and `src` directories are visible.
2. Locate the design command already executed.
   This command is a historical reference; do not rerun it during the suspension.

```powershell
.venv/Scripts/python.exe -B examples/stellar_experiment_demo.py --protocol local/reg17-protocol-demo/protocol.json --cohort design --output local/reg18-design
```

   Observed historical result: a `local/reg18-design/result.json` report, with completed trials or their refusals.
3. Open the report as text.

```powershell
Get-Content local/reg18-design/result.json
```

   Expected result: explicit states; a refusal remains a result to retain.

The report uses the `gar-stellar-experiment-1` format.
Its `trials` list contains eight scene/width pairs, with `complete`, `stopped` or `not_attempted` states.
The `identical_inputs_between_arms_verified` field confirms equal pixel hashes when all trials finish.
The `progress.json` files keep progress; subdirectories keep reports and logs for each pair.
A **JSON** file is structured text that software can read.

The [demonstration program](../../examples/stellar_experiment_demo.py) uses the already fixed protocol.
It is not a new public `gar` command.
Images are entirely fictional; no real FITS read, USB or astronomical query is needed.

## 5. Read the reserved command without rerunning it

The reserve is another version of the four scenes; it does not select settings.
Before this stage, the coordinator publishes and pins the tested code.
If design is incomplete or code differs, retain the refusal and explain its cause.
Before the first reserved run, the program created `local/reg18-reserved-started.json`.
This lock prevents a second reserved launch in this copy; do not delete it to bypass a refusal.

1. Locate the reserved command already executed.
   Do not rerun it: the first run and its lock are retained.

```powershell
.venv/Scripts/python.exe -B examples/stellar_experiment_demo.py --protocol local/reg17-protocol-demo/protocol.json --cohort reserved --design-report local/reg18-design/result.json --output local/reg18-reserved
```

   Observed historical result: a `local/reg18-reserved/result.json` report, without new tuning or automatic retries.

| Symptom | Action | Result to retain |
|---|---|---|
| Output directory already exists | Choose another new directory | Earlier result preserved |
| Protocol or source changed | Stop and examine hashes | Explained refusal |
| Insufficient resources | Retain the stop and its measurements | No raised cap |
| No source in noise only | Retain this state | No definable recovery rate |
| Registration refused | Read gates and counts | Refusal retained, without lowering a threshold |
| Reserve not run | Read the outcome and reason | No invented reserved performance |

## 6. Read the outcome and its limits

**Design set executed.** All eight scene/width pairs finished; 95 targeted and historical tests pass before the monitoring correction.
Both profiles’ pixels have identical hashes.
Each FWHM 2 frame reproduces the historical detector’s centres, counts or refusal.
The [tested code](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/48991e3892a26c3c3afb94d9a5367cae1a0f59de) was published before opening the reserved set.

| Design scene | True positions recovered per width | Unmatched detections per width | Accepted registrations per width |
|---|---:|---:|---:|
| Rich field | 512 / 512 | 0 | 7 / 7 |
| Broad sources | 512 / 512 | 0 | 7 / 7 |
| Sparse field | 256 / 256 | 0 | 0 / 7 |
| Noise only | Not applicable | 0 | Unavailable |

These results are identical for widths 2 and 3 in these design scenes.
512 represents 64 sources present in eight frames, not 512 distinct objects.
256 represents 32 sources present in eight frames.
The first frame serves as a reference; it is not an independent control.
The sparse field reserves eight controls, below the required ten; its recovered positions are insufficient to admit registration.
All eight noise-only extractions are refused in each profile because no star is detected.
A refused extraction remains in a completed trial; `complete` does not mean that registration is admitted.
Width 3 adds no recovered source in this design set.
Centroid errors and detailed gates remain in reports; the table summarizes counts and admissions.

**Reserved set executed once.** All eight pairs finished, without tuning after inspection.

| Reserved scene | Positions recovered per width | Unmatched: width 2 / width 3 | Accepted registrations per width |
|---|---:|---:|---:|
| Rich field | 512 / 512 | 0 / 0 | 7 / 7 |
| Broad sources | 512 / 512 | 0 / 1 | 7 / 7 |
| Sparse field | 256 / 256 | 0 / 0 | 0 / 7 |
| Noise only | Not applicable | 0 / 0 | Unavailable |

The positions and registration columns show obtained / expected counts for each profile.
Width 3 adds one unmatched detection in the broad-source reserved scene.
This detection is retained; it is not a new real object.
No gain in recovered counts is demonstrated in this benchmark, in either design or reserve.

**Incomplete memory evidence.** Windows monitoring measured the Python launcher instead of the child process performing the calculation.
The recorded low values, about 4 MiB, therefore do not measure calculation memory.
A **MiB** represents 1,048,576 bytes.
Numerical results still come from pinned code; the memory cap for these sixteen trials is not validated.
REG-18-G repairs monitoring in alpha.60, without requalifying or replaying these sixteen trials.
The alpha.59 checkpoint marked the quota stop; REG-18-G resumes only the monitoring repair.
No new launch or reserved rerun is authorized at this checkpoint.
Initial reports and the reserved lock are retained; a report bound to different sources must be refused.

Scenes are simplified: they do not represent every shape, defect and condition of a Seestar observation.
An eventual fictional gain does not establish an improvement on real photos.
No natural moving object or moving candidate is added to these scenes.
No result is a new discovery, an astrometric qualification or a confirmed natural recovery.
Beginner trials, independent scientific review and overall accessibility compliance remain separate.
**Next step.** Choose a testable hypothesis from saved outcomes before any new scientific trial.
A scientific decision must then precede any further trial; no new benchmark or tuning is authorized here.
The [tutorial’s chapter 124](TUTORIEL.md#124-compare-two-widths-on-fictional-images) repeats the short path.
