# Understand missing control stars

[Version française](../MANQUE-ETOILES-CONTROLE.md).

**Goal.** Follow detector choices on two local copies without changing its rules.
This guide accompanies `0.17.0-alpha.61`, Python equivalent `0.17.0a61`.
**Status: two diagnostics faithful to historical reports; physical conclusions remain limited.**

The [REG-19 plan](../../ROADMAP.en.md#reg-19--two-local-copy-diagnostics-2-january-2027) was published before coding.
The coordinator reread the private Google Drive guide; its contents are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
This path targets beginners aged 10 and older with guidance; no child trial is claimed.

## 1. Distinguish three counts

A **proposed peak** is a bright point that the detector examines.
It may come from a star, noise or an image defect.
It is therefore not a confirmed star.
A **retained centre** is a position that passes detector rules.
A **control star** is a source held aside to check registration.
**Registration** puts images in the same coordinate frame using stars.

The historical rule reserves about one quarter of source centres.
Reserving ten controls therefore requires at least forty source centres.
This necessity guarantees neither ten reliable matches nor adequate field coverage.
See the [capacity audit](CAPACITE-CONTROLES.md) for this distinction.

REG-19 asks where counts decrease inside the detector.
It does not lower criteria to make an image pass.

![Fictional conceptual diagram: two fixed copies, detector choices, background grid and limited descriptive comparison](../images/manque-etoiles-controle.svg)

**Read without the image.** Two copies are selected from reports before any new pixel reading.
The diagnostic follows proposed peaks, shape filters, margin and isolation.
A nine-tile grid describes each image background.
These measurements do not change the detector.
Filters, fields and dates differ between the two copies; comparison does not prove a physical cause.
This diagram shows no photo, real position or observation measurement.

## 2. Fix both copies before pixels

Selection follows the order of saved reports.
It keeps the first refused non-reference frame from REG-15 and the first accepted non-reference frame from REG-10.
A **reference frame** supplies the coordinate reference; it is not an independent control.
Local paths and hashes are sealed before reading pixels.
A **hash** summarizes file bytes to check that a file has not changed.
Reports also retain expected earlier centres and statistics.

| Known item before diagnosis | Copy A | Copy B |
|---|---|---|
| Historical state | Registration refused | Registration accepted |
| Exposure duration | 10 s | 10 s |
| Gain | 80 | 80 |
| Native dimensions | 1,920 rows × 1,080 columns | Identical |
| Filter, field and date | Different from B | Different from A |

**Native pixels** are image pixels before reduction.
Duration, gain and geometry do not make these acquisitions equivalent.
A **confounder** is a difference that prevents assigning an observed difference to one cause.
Here, filters, fields and dates are known confounders.
Comparison remains descriptive; it does not measure general performance on Seestar archives.

FITS files and new annotated views stay private in ignored folders.
The program follows the two selected paths; it does not browse USB media or a complete archive.

## 3. Read choices without changing rules

The detector keeps five times noise as its threshold multiplier.
It keeps an FWHM of two reduced pixels.
**FWHM** describes profile width at half its maximum.
A **reduced pixel** is the mean of a two-by-two native-pixel square here.
Saturation, masks, margins and isolation remain historical.

| Traced stage | Question |
|---|---|
| Proposed peaks | How many points are proposed before shape filters? |
| Finite values | Are numerical measurements usable? |
| Centre bounds | Does the centre stay within allowed bounds? |
| Sharpness | Does the shape pass sharpness bounds? |
| Two roundness measures | Do both symmetry measures pass their bounds? |
| Margin | Does the centre stay far enough from the border? |
| Isolation | Does the source stay far enough from neighbours? |

Proposed peaks have already passed threshold search, separation and detector border exclusion.
Sources below that threshold do not appear in this list.
The trace therefore does not count every star present in the sky.
**Sharpness** and **roundness** are numerical shape measurements here.
A rejection retains its reason; it does not prove that the point was a real star.
The trace runs isolated historical code once for each frame.
Resulting centres and statistics must match previously saved values.
**Parity** means this checked agreement here, not new astronomical validation.
An incompatible trace must fail; it cannot silently replace earlier decisions.

The calculation pins the local Photutils version and internal sources used.
Historical engine, thresholds and caps remain preserved.
No new model fitting, moving-object tracking or reserved replay belongs to this step.
The cited controls belong to earlier reports; REG-19 creates no new star split.

## 4. Examine background on a fixed grid

**Background** is the light level behind sources.
A **gradient** is a change in that level with position.
The fixed grid has three rows and three columns, making nine tiles.
Each tile gives a median and a dispersion estimate after statistical clipping.
The **median** is the middle value; **dispersion** describes the spread of values.
A **standard deviation** is one measure of this dispersion.
The calculation keeps three standard deviations and five iterations for this clipping.
An **iteration** is one calculation pass.

The report also compares global noise with local tile noise.
A difference can be compatible with varying background; it does not automatically identify the comet as its cause.
Sources, filter, noise and acquisition conditions can contribute to differences.
Grid measurements are never fed back into detection.
They create no new admission threshold or adjustment applied to photos.

## 5. Repeat the fictional example

**Prerequisites.** Use the local repository copy with its installed Python environment.
The [installation guide](../../INSTALL.en.md) explains that environment.
Run these commands in PowerShell from the repository root.
The fictional example reads no personal observation.

1. Check that the output folder does not exist.

```powershell
Test-Path local/reg19-demo
```

   Expected result: `False` for this first run.
2. Run the fictional example.

```powershell
.venv/Scripts/python.exe -B examples/star_shortage_demo.py --output local/reg19-demo
```

   Expected result: example diagnostic files in a new folder.
3. Open the outcome as text.

```powershell
Get-Content local/reg19-demo/diagnostic.json
```

   Expected result: a fictional outcome whose fields and scope are explained below.

The folder contains `diagnostic.json` and `synthetic.png`.
The JSON schema is `gar-star-shortage-frame-1`.

| Field | How to read it |
|---|---|
| `status` | Trace completed or refused, without implied registration admission |
| `stages` | Remaining count and number rejected at each stage |
| `proposals` | Measurements and decision for each proposed peak |
| `statistics` | Historical detection statistics |
| `grid` | Descriptive measurements for nine tiles |
| `parity_verified` | Comparison with cache, if expected values were supplied |
| `new_fit` | `false`: no model refitted |

In this demonstration without historical cache, `parity_verified` can be `null`.
`null` means that cache comparison does not apply; it is not verified parity.
The fictional view uses circles for retained centres and crosses for rejected proposals.
Colours supplement these shapes; they identify no astronomical object.
Its brightness scale is for display and does not calibrate pixels.

The real diagnostic produces `analysis.json`, with schema `gar-star-shortage-run-1`.
It retains both traces in `frames` and confounders in `known_confounders`.
The guard also writes `guard.json`; views `case_a_refused.png` and `case_b_accepted.png` stay private.

The [fictional program](../../examples/star_shortage_demo.py) illustrates data and tracing.
The [selected-copy reader](../../examples/run_star_shortage.py) retains real-diagnostic input checks.
Real paths and annotated views are not public resources of this guide.

| Symptom | Action | Retained result |
|---|---|---|
| Folder already exists | Choose another new folder | Earlier result intact |
| Changed hash or source | Stop and examine the expected version | Explained refusal |
| Missing parity | Keep the difference and stop interpretation | No earlier decision replaced |
| Missing copy | Keep the refusal | No USB access or improvised replacement |
| Resource limit reached | Retain group termination | No raised cap |

The [REG-18-G guard](SURVEILLANCE-PROCESSUS.md) monitors the actual Windows process.
The diagnostic keeps 600 seconds, resident memory below 4 GiB, free RAM above 1 GiB and free disk above 3 GiB.
Both frames are processed without parallel computation.
Memory readings remain sampled; they do not guarantee a hard hardware cap.

## 6. Read the outcome and its limits

**Fictional demonstration executed.** It gives eight proposals and eight retained centres, with no rejection in this example.
The schema is `gar-star-shortage-frame-1`; `status` is `complete` and `parity_verified` is `null`, with no historical cache supplied.
`new_fit` and `new_candidate_search` are `false`.
The global/local noise ratio is about 2.20 for this invented gradient background.
This number illustrates the grid; it does not measure performance on real photos.

**Both real diagnostics completed.** Both traces exactly reproduce earlier centres and statistics.
One trace runs per frame; no model is refitted.
**27 targeted tests pass.** They check software, without constituting independent scientific validation.

| Stage | Copy A: historical refusal | Copy B: historical acceptance |
|---|---:|---:|
| Proposed peaks after threshold | 28 | 365 |
| After finite values | 28 | 365 |
| After centre bounds | 28 | 365 |
| After sharpness | 27 | 285 |
| After first roundness | 26 | 282 |
| After second roundness | 26 | 281 |
| After margin | 26 | 275 |
| After isolation | 26 | 273 |
| Masked native pixels | 0 | 1 |

Copy A loses only two proposals to shape filters.
Margin and isolation remove no centre from it in this trial.
Even its twenty-eight initial proposals remain below the forty centres needed to reserve ten controls.
Removing only these filters therefore would not solve the count shortage on this frame.
This does not turn rejected proposals into confirmed stars.

An **ADU** is a numerical image unit; these values do not constitute photometric calibration.

| Descriptive measure, in reduced pixels | Copy A | Copy B |
|---|---:|---:|
| Global noise, ADU | 22.85 | 42.18 |
| Median local tile noise, ADU | 22.83 | 40.77 |
| Global/local ratio | 1.001 | 1.035 |
| Tile-median range, ADU | 5.50 | 31.25 |

On A’s 3 × 3 grid, global noise stays close to median local noise.
This measure shows no large global inflation at that scale.
It does not prove that diffuse background or a more local problem is absent.
Copy B retains more centres despite higher global noise; fields and filters remain different.
These two acquisitions therefore cannot isolate the physical cause of missing stars.

The guard verifies the actual PID, final reading and group cleanup.
The real diagnostic takes about 1.64 seconds, with an observed peak of 164.41 MiB.
A **MiB** equals 1,048,576 bytes.
Copies, sources, earlier reports and the reserved lock remain preserved.
The coordinator examined real views; they stay private and confirm no astronomical identity.
No USB, catalogue, new registration, moving-object tracking or reserved replay was used.

**Supported result.** Copy A already has too few proposals before shape filters.
**Remaining unknown.** The number of actually detectable stars and the physical cause of few proposed peaks remain to be established.
The trace does not show sources that stay below threshold.
**Proposed next step.** Review window eligibility from already measured local reports.
Each frame needing controls must have at least forty source centres; also check the six recorded criteria.
This review prepares selection; it promises no success and starts no new pixel trial.

The diagnostic must distinguish a supported cause, a compatible hypothesis and an unknown.
It does not turn a peak into a confirmed star or moving candidate.
It establishes no discovery, natural recovery or absolute astrometric qualification.
Comparing two different fields cannot isolate a physical cause.
Beginner trials, independent scientific review and overall accessibility compliance remain separate.
The [tutorial’s chapter 126](TUTORIEL.md#126-understand-missing-stars-on-two-local-copies) repeats the short path.

## References

Astropy Project. (n.d.). *sigma_clipped_stats*. Astropy documentation. [Statistics after clipping extreme values](https://docs.astropy.org/en/stable/api/astropy.stats.sigma_clipped_stats.html).

Photutils Developers. (n.d.). *DAOStarFinder*. Photutils documentation. [Detection and shape filters](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html).

Stable pages can describe a newer version than the pinned local installation.
Calculation versions, sources and hashes govern reproduction of this diagnostic.
