# Preparing a real Seestar series as local copies

[Version française](../PREPARER-SERIE-SEESTAR.md).

Plan **[`594c19e`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/594c19ede1e38a227e966f09ae7fc9588e6768ce)** was committed, published and verified before the code and copying for batch 15. Eight real frames were prepared as verified local copies; source files were opened only for reading and nothing was written to the drive. The audit and previews then work only on copies.

The addition **[`ae07304`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/ae07304f2daf057aedfab6dba61a16a18632cde7)** precedes the distribution code. It records the maintainer's explicit authorization to publish real images under **CC0 1.0** as examples. The two PNGs listed in the [CC0 notice](images/reels/LICENCE.md) are the authorized exception; FITS, headers, paths, coordinates and reports remain local.

![Eight real Seestar frames authorized for distribution under CC0 1.0](../images/reels/seestar-serie-cc0.png)

*Actual observations, rather than a synthetic dataset or screenshot. 2×2 greyscale rendering and shared display stretch; no validated calibration or moving-object detection. [CC0 conditions and provenance](images/reels/LICENCE.md).*

## What this preparation provides

The current series has now served in the [first real exploratory trial](PILOTE-MOBILES-SEESTAR.md) of batch 16: seven accepted alignments, a completed search with zero candidates and a local real GIF. The earlier small sample of three frames and one stack is preserved. The preparation described here checks only bytes, expected headers, observed configuration and pixel reading; the subsequent analysis does not modify its historical report.

The batch's scripts are additional recipes using existing tools; the application remains 0.10.0a1. No frozen engine or dependency is modified. Real images receive neither a synthetic marker nor fictional times.

## Deterministic selection from the local inventory

`prepare_seestar_series.py plan` reads an **already local** manifest and calls the existing grouping, with a threshold of 1 800 declared seconds. It does not inventory the drive again or probe any source path.

It sorts groups by decreasing member count, then identifier. In the first eligible group, it retains the first chronological block of eight primary 2D frames, with distinct files/hashes, no incompatible stacking counter, strictly increasing dates and consecutive gaps of at most 30 **declared** seconds. The grouping configuration preserves instrument, target, filter, gain, Bayer, mode, dimensions and other distinctions of the [session contract](CONTRAT-SEANCES.md). It does not examine pixels to choose attractive images or favour a detection.

The requested count may range from 8 to 64; this batch uses eight frames. This number is a pilot starting point, rather than a scientific standard or detection guarantee. Rejected windows and candidate groups are preserved. If no block is available, the plan says so, returns 2 and does not fabricate a selection.

The source root must be supplied explicitly. The program binds it lexically to the inventory's validated relative paths: no `..` traversal, embedded absolute paths or unsafe separators. It does not silently reuse the manifest's historical path or prove that the drive is present through a simple listing. Planning products contain private information and remain under `local/`.

## Controlled copying followed by a local audit

Copying reuses [gar workset](CONTRAT-WORKSET.md), with an explicit list of eight paths and their historical hashes. Source opened in `rb`, new local destination in `xb`, comparison of hashes before/copy/after and of source size/modification date. Complete headers are captured on the copies, whose bytes are checked again. No recursive traversal, report, cache, directory or file is created on the USB drive; no source is moved, repaired, deleted or saved again.

`prepare_seestar_series.py audit` no longer consults historical sources. It requires a matching plan and workset, with eight distinct copies, consistent hashes and paths inside the intended local directory. It reads local FITS in `readonly` mode and checks:

- primary 2D HDU, physical dimensions and decoded shape consistent with the selection;
- observed instrument, target, filter, gain, mode, Bayer, BITPIX, BSCALE, BZERO matching the manifest and constant throughout the series;
- declared dates/durations identical to the plan, strict order and declared gaps ≤30 s; duplicate critical cards reported;
- pixel reading, finite count, minimum/maximum/median and descriptive count of values ≥65 000.

The last count is **not calibrated instrumental saturation**. An absent card remains unknown; an absent `TIMESYS` does not become a clock measurement. Celestial-axis declarations are noted without solving or validating a WCS.

The report preserves `clock_qualified: false`, `common_field_validated_on_stars: false`, `motion_searched: false`, `science_validated: false` and `pixels_rewritten: false`. `copies_prepared: true` means technical preparation is complete, rather than scientific suitability. Compatibility problems are reported (exit code 2); a reading/integrity error may leave an `incomplete` directory with `copies_prepared: false` (exit code 1). Keep partial products, choose a new output after resolving the issue, and clean nothing automatically on the drive.

## Repeating the learning path without a USB drive

The public exercise makes twelve fictional frames with a GRBG-type mosaic, rather than a calibrated sensor. With dependencies and graphics tools installed, from the project root and with new names:

```powershell
.\.venv\Scripts\python.exe examples/make_series_demo.py local/serie-demo-archives
.\.venv\Scripts\gar.exe inventory local/serie-demo-archives --output local/serie-demo-inventaire
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py plan local/serie-demo-inventaire/manifest.json --source-root local/serie-demo-archives --output local/serie-demo-plan
.\.venv\Scripts\gar.exe workset local/serie-demo-plan/selection.json --output local/serie-demo-copies
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py audit local/serie-demo-plan/plan.json local/serie-demo-copies/workset.json --output local/serie-demo-audit
.\.venv\Scripts\python.exe examples/plot_series_preview.py local/serie-demo-audit/series.json local/serie-demo-apercu
```

Expected results: twelve files inventoried, eight selected/copied/checked, preparation true and a fictional preview. All six commands return 0 on this exercise. They touch no USB drive and perform no moving-object search.

![Preview actually calculated from the exercise's eight fictional frames](../images/exemple-preparation-serie.png)

*Synthetic images, to be distinguished from the real CC0 Seestar example at the top of the page. The 2×2 average and asinh stretch, fixed at percentiles 5 and 99.7 of the first frame, serve only for display; FITS remain exact.*

## Products and authorized distribution

The plan creates `plan.json`, `selection.json` if a block exists, and `report.md`. The workset creates copies, `workset.json` and `headers/`. The audit creates `series.json`, `series.csv` and `report.md`. The preview creates `series-preview.png` and a private log `preview.json`, with useful parameters and hashes. All these products are local and ignored by Git.

Preview mode is private by default for real data. The explicit option `--public-cc0` must be used only when the rights holder has authorized this distribution and CC0 dedication. In this batch, the maintainer expressly did so. It produces the montage and `first-pose.png`, with neutral titles and RGB re-encoding without inherited EXIF, text or PNG metadata. Only these two PNGs are copied into the public [images/reels](images/reels/LICENCE.md) directory with their notice; no log containing a FITS hash or private path is copied.

![First real frame, greyscale rendering authorized under CC0 1.0](../images/reels/seestar-pose-01-cc0.png)

The sky pixels are authorized for sharing; this is not a promise of field anonymization. The CC0 notice covers only the two listed images. Code and other documents retain their GPL-3.0-or-later terms.

## Checks and next stage

Public tests use fictional files exclusively: planning without source probing, deterministic order, incompatible groups, duplicates, dates/gaps, insufficient count, unsafe paths, changed source, read-only copies/audit, divergent headers, interruption and CC0 export without metadata. Tests of a real-input mode also use invented pixels; no personal FITS belongs to the tests.

The **316 tests** passed in 56.97 seconds, including 19 new cases. From the clean commit **`2e57d18`**, the six new commands in the learning path succeeded in new directories: twelve fictional images with identical hashes, eight prepared copies and an identical preview. The real plan and audit of the eight copies were reproduced identically without further source-drive access; the two CC0 PNGs are identical and have no embedded metadata. Old commands in the learning path retain their previous checks, without a new run claimed here.

**Have we found real candidates or motion GIFs?** [Batch 16](PILOTE-MOBILES-SEESTAR.md) has now completed the search on the eight copies: zero candidates at the specified thresholds and a real before/after alignment GIF available locally. This GIF shows star alignment, without detected moving-object motion. The preparation report keeps its old `motion_searched: false`, while the new `pilot.json` carries the search result. Exercise GIFs remain fictional; authorization reaffirmed in batch 17 also permits publication of the real GIF and its illustrations, according to the CC0 notice.

The pilot uses a separate real analysis path, with a 2×2 intensity average, native coordinates, reserved checks and unqualified declared times. The historical fictional command does not receive Seestar FITS and no invented marker is added to them. Physical times, calibrations, real sensitivity and error budgets remain to be qualified before scientific use.

[Batch 18](INJECTIONS-SEESTAR.md) then uses the pilot and its frozen models to test points added to derivatives, without changing these eight copies or the preparation audit. It recovers 10/36 artificial additions, with a control identical to the natural pilot. It adds no discovery or end-to-end validation to this page's technical checks.

Sources: [Astropy FITS, read-only opening](https://docs.astropy.org/en/stable/io/fits/api/files.html), project contracts and [official CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), accessed November 17, 2026. Selection rules belong to the project, rather than a manufacturer's prescription.
