# Prepare a stellar-extraction comparison

[Version française](../PROTOCOLE-EXTRACTION-STELLAIRE.md).

**Goal.** Fix a synthetic experiment before comparing two model widths.
**Stellar extraction** finds the centres of bright sources in an image.
This guide accompanies `0.17.0-alpha.58`, Python equivalent `0.17.0a58`.
**Status: protocol prepared; new detector and scenes not executed.**

The [REG-17 plan](../../ROADMAP.en.md#reg-17--separate-stellar-extraction-protocol-1-january-2027) was published before coding.
The coordinator reread the private Google Drive guide; its content is not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
This path targets beginners aged 10 and above with support; no child trial is claimed.

## 1. Understand what we prepare

REG-16 showed an insufficient control reserve in the real window examined.
A **control star** is a source reserved to check a model after fitting.
REG-17 prepares another extraction in separate files.
It does not run that extraction or promise more reliable centres.

A **protocol** fixes parameters, future data and measurements before the experiment.
Its JSON file is structured text that the program can read.
A **digest** helps check that a source file has not changed.
Pinned sources are files identified by their relative path and digest.

![Synthetic conceptual diagram: width is the only variable, future scenes remain separate, and the protocol is fixed before detection](../images/protocole-extraction-stellaire.svg)

**Read without the image.** Model width will change from two to three reduced pixels in the future experimental profile.
The threshold of five times noise and the other parameters will stay identical.
Four synthetic scenes will have separate design and reserved versions.
REG-17 only writes the protocol; it creates or views no image from these scenes.
Recoveries, errors and refusals will be measured later, without tuning after reserved scenes.
The diagram shows no photo, detection result or real data.

## 2. Distinguish width from threshold

**FWHM** describes a profile’s width at half its maximum.
DAOStarFinder is the historical detector used as reference.
Its **kernel** is the calculation pattern that searches for bright shapes.
Here, a reduced pixel results from averaging a square of two by two pixels.
Native distances refer to the image before this reduction.

| Item | Preserved reference | Separate future candidate |
|---|---|---|
| Model FWHM | 2 reduced pixels | 3 reduced pixels |
| Brightness threshold | 5 × noise | 5 × noise |
| Reduction | 2 × 2 averaging | Identical |
| Saturation | 65,000 | Identical |
| Margin | 10 native pixels | Identical |
| Isolation | 8 native pixels | Identical |
| Separation | 4 reduced pixels | Identical |
| Other rules | Historical shape filters, masks, noise, flux order and registration | Identical |

The threshold retains the same noise multiplier, but the kernel changes.
This does not prove the same false-alarm probability.
Here, a **false alarm** is a detection without a corresponding source in the synthetic truth.
Future comparisons must retain these detections and noise-only scenes.

## 3. Fix scenes before viewing their images

A **synthetic scene** is a set of fully invented images for a trial.
The **truth** contains the added source positions; it stays separate from detection.
A **seed** is a number that allows the same random draws to be recreated.

| Future scene | Sources | Images | Native dimensions |
|---|---:|---:|---|
| Rich field | 64 | 8 | 512 × 512 pixels |
| Broad sources | 64 | 8 | 512 × 512 pixels |
| Sparse field | 32 | 8 | 512 × 512 pixels |
| Noise only | 0 | 8 | 512 × 512 pixels |

Each scene has a distinct design seed and reserved seed.
Design checks operation; the reserve measures later without adapting the rules.
No scene has been generated or examined in REG-17.
Seeds are sealed in the protocol, not chosen after reading results.

Future measurements will include recovered sources, false matches, centre errors and counts.
**One-to-one matching** allows at most one detection per true source, and one true source per detection.
The planned descriptive radius is three native pixels, like the historical radius.
This radius compares detections with truth; it does not create an admission gate.

The control reserve and the six historical gates will also remain.
They require at least twenty training matches and ten control matches.
They require a median error at most 0.75 native pixel and a 95th percentile at most 1.5 native pixels.
The **95th percentile** is the value below which 95% of errors fall.
Coverage must reach at least six grid cells and all four quadrants.
A **quadrant** is one of the field’s four quarters.

## 4. Write the local protocol

**Prerequisites.** Use the local repository copy with its Python environment installed.
The [installation guide](../../INSTALL.en.md) explains this environment.
Run the following command in PowerShell, from the repository root.
It is not a new public `gar` command.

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

The command also writes `validation.json`, which describes protocol checks.

| Observed field | Value | Meaning |
|---|---|---|
| `protocol.json`: `schema` | `gar-stellar-protocol-1` | Protocol format |
| `protocol.json`: `status` | `prepared_not_executed` | Experiment prepared, not executed |
| `validation.json`: `status` | `valid_prepared_protocol` | Declarations validated |
| `validation.json`: `source_pins_checked` | `3` | Three source digests checked |
| `experiment_executed` | `false` | No candidate trial |
| `reserved_scenes_opened` | `false` | Reserve not viewed |
| `real_images_used` | `false` | No real image used |
| `recovery_qualified` | `false` | No qualified recovery |

The JSON also retains the future recipe, transformations and library versions.
The recipe declares a background of 1,000 ADU and Gaussian noise of 8 ADU.
An **ADU** is a numerical image unit; these values describe only the future simulation.
The demonstration validates the contract and writes these two documents.
It calls no detector, model fit or FITS reader.
It proves no performance of the future candidate.
The [demonstration program](../../examples/stellar_protocol_demo.py) retains executable checks.

## 5. Retain budgets and refusals

Each future trial will retain the historical guard: at most 600 seconds and process memory below 4 GiB.
Free RAM must exceed 1 GiB and free disk space must exceed 3 GiB.
Processing will remain sequential, with at most eight frames per trial.
These values are work limits, not universal software requirements.
REG-17 runs none of these trials.

| Symptom | Action | Result to retain |
|---|---|---|
| Output folder already exists | Choose another fresh folder | Previous protocol preserved |
| Inconsistent source or digest | Stop the build and examine the local version | Explained failure, without bypassing the check |
| Change outside declared width | Retain the validation refusal | Forbidden parameter identified |
| No detection result | Read the protocol status | Normal condition: no detection launched |
| Need more real controls | Wait for the authorized synthetic evaluation | No promise of natural recovery |

## 6. Understand scope and next steps

The result is a rebuildable protocol, not a demonstrated richer extraction.
Historical engines, thresholds, caps and real results remain preserved.
No FITS, USB, catalogue or new object is involved in this step.
No independent control or global accessibility compliance is claimed.

**Proposed REG-18, not executed here.** Implement the separate candidate according to this exact protocol.
Try synthetic design scenes first, then retain reserved results without adjustment.
Negative results and refusals must remain visible.
This next step does not authorize a trial on real photos.
[Tutorial chapter 123](TUTORIEL.md#123-prepare-a-protocol-without-running-the-detector) repeats the short path.
