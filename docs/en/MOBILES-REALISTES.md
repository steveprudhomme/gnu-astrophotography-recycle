# Test the detector with representative motions

[Version française](../MOBILES-REALISTES.md).

The program can recover some artificially added points. We must now check whether the displacements it accepts match those we want to study. Plan [**`082e162`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/082e1623b6881eebb4c6903dd24f9964643c80ff) was committed, published and checked before coding. Three agents work on the experiment, its checks and teaching material; their review remains internal.

## Understand from age 10

Imagine a point advancing a tiny part of a cell between two photos. A program searching only for much faster points can miss it, even if it is bright. To check this, we add points whose motion we know, without showing their answers to the searcher.

![Slow speeds and current domain, conceptual diagram without observations](../images/exemple-realistes-domaine.svg)

An **arcsecond** is a very small measure of angle in the sky. A **pixel** is a cell in an image. Converting between them requires knowing the scale. Here we calculate a **nominal** scale from declared values: a pixel size of 2.9 micrometres and focal length of 250 millimetres give about **2.393 arcseconds per native pixel**. This calculation does not replace calibration using stars.

The frozen engine searches from **0.1 to 1.5 native pixels per declared second**. With this scale, its lower bound is about **861 arcseconds per hour**. Scenarios 10, 30 and 60 are therefore outside its range; 900 is a fast comparison case, not a typical speed for all asteroids. The [SkyBoT notes](https://ssp.imcce.fr/webservices/skybot/) describe motions from a few to several tens of arcseconds per hour for the main belt, and the importance of epoch accuracy. Our four speeds are test choices, not ephemerides for an observed object.

## What we build and what we preserve

Each context contains eight frames, already accepted and frozen registration models, then **19 series**:

- one **control** without any added point;
- sixteen additions: four angular speeds, two peaks and two paths fixed before results;
- two **bright technical controls** at 0.5 native pixel per second, without streaking.

Peaks are six or twelve times the reduced plane's initial noise. This number is neither a magnitude nor a calibrated photometric signal-to-noise ratio. Starting points and directions remain fixed; we do not move an addition after seeing a star obstruct it. Original masks stay in place.

For the sixteen angular cases, we divide the point model among seven small positions during the declared exposure. This approximately represents the **streak** of a moving object while preserving the model's flux. Bayer colour, additional photon noise, the true instrumental shape and time accuracy are not simulated. Controls without streaks are explicitly technical: they do not replace these approximate astronomical cases.

The path remains **generate → analyse without answers → score → draw**. All candidate lists are frozen before scoring opens the answers. Original FITS, old scores and thresholds remain unchanged. An out-of-domain, missed, unavailable result or one with unmatched candidates keeps its status; no zero is invented to hide rejection.

## Two synthetic contexts and several real contexts

The new exercise uses two entirely synthetic contexts with seeds **2026111901 and 2026111902**, eight Bayer frames, drift and rotation. Noise, stars and positions are generated independently of observations. Two recovered technical controls and a control without candidates check each synthetic context's software path; slow cases are expected to be missed because they are outside the range. Other results remain descriptive, including failures.

The coordinator also examines the pilot's real copies and two other blocks preselected from the existing manifest. The medium may be read for explicitly selected copies, with hashes before/copy/after; no writing or folder creation there is authorized. Subsequent analyses use only local copies. A rejected audit or registration blocks that context without relaxing its criteria. Different blocks of the same field do not become independent nights.

The [plan supplement `e823f6c`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/e823f6c) preserves the third planned context as rejected: its natural registration is accepted and its natural search retains zero candidates, but the eight relative times span **139.4 declared seconds**, beyond the existing injection input contract of 120 seconds. The other two span 88.3 and 87.6 seconds and are admissible. The third is neither shortened, replaced nor presented as 18 missed injections: its 18 injections are **unavailable**. The batch therefore includes two analysable real contexts and one rejected planned context. The sixteen new copies remain preserved and intact; no analysis after copying rereads the medium.

No applicable known-object catalogue is available locally for this experiment: the **natural positive control remains unperformed**. No added point is presented as an identified asteroid. No private date, position or image is sent to SkyBoT or Horizons for this batch.

## Repeat the new synthetic exercise

From the project root, with dependencies installed and new outputs:

```powershell
.\.venv\Scripts\python.exe examples/make_realistic_motion_demo.py local/exercice-realistes-fonds
.\.venv\Scripts\python.exe examples/realistic_motions.py generate local/exercice-realistes-fonds/context-s2026111901/pilot/pilot.json local/exercice-realistes-injections-1
.\.venv\Scripts\python.exe examples/realistic_motions.py analyze local/exercice-realistes-injections-1/manifest.json local/exercice-realistes-analyse-1
.\.venv\Scripts\python.exe examples/realistic_motions.py score local/exercice-realistes-injections-1/manifest.json local/exercice-realistes-injections-1/truth.json local/exercice-realistes-analyse-1/analysis.json local/exercice-realistes-score-1
.\.venv\Scripts\python.exe examples/plot_realistic_motions.py local/exercice-realistes-score-1/score.json local/exercice-realistes-figures-1
```

The first command creates both synthetic backgrounds and their pilots. The second creates new derivatives and keeps answers separate. The third searches without reading these answers. The fourth opens answers after candidates are frozen and writes counts. The last draws only completed results, without calling detection or association again.

The second context uses the same steps after shared generation:

```powershell
.\.venv\Scripts\python.exe examples/realistic_motions.py generate local/exercice-realistes-fonds/context-s2026111902/pilot/pilot.json local/exercice-realistes-injections-2
.\.venv\Scripts\python.exe examples/realistic_motions.py analyze local/exercice-realistes-injections-2/manifest.json local/exercice-realistes-analyse-2
.\.venv\Scripts\python.exe examples/realistic_motions.py score local/exercice-realistes-injections-2/manifest.json local/exercice-realistes-injections-2/truth.json local/exercice-realistes-analyse-2/analysis.json local/exercice-realistes-score-2
.\.venv\Scripts\python.exe examples/plot_realistic_motions.py local/exercice-realistes-score-2/score.json local/exercice-realistes-figures-2
```

Choose a new output if a test already exists. An input or integrity error gives code 1 and can preserve an incomplete state. Code 2 retains unavailability or an unmet synthetic control. Code 0 means the step and its software checks completed; it does not make the engine suitable for slow motions excluded from its range. Real results and rejections must stay visible.

![Domain and recoveries calculated on the first entirely synthetic context](../images/exemple-realistes-bilan.png)

*At the top, conversion uses the context's declared scale. At the bottom, each cell counts additions recovered among two fixed paths; unavailable cases are shown separately. The control and technical controls are separate. These are descriptive counts on a synthetic background, not a universal detection probability.*

![First calculated view of the preselected synthetic examples](../images/exemple-realistes-premiere-vue.png)

![Eight synthetic views comparing control, 30 and 900 arcseconds per hour, and technical control](../images/exemple-realistes-animation.gif)

*Entirely synthetic data. The four examples are fixed: control, peak 12 at 30″/h, peak 12 at 900″/h, bright technical control without streak, first path. Green circle: known added position, not a detection; cyan: candidate matched by scoring. Answers serve drawing after freezing and scoring, never searching. Interpolation is for display only, with shared contrast from the first control; artificial playback of 0.6 second per frame, distinct from data cadence. The technical control can visibly advance while the slow point barely moves.*

Drawing validates inputs, candidates, answers and counts linked to the score, then reads pixels for display. It calls neither detector nor association again. Its outputs are `coverage-recovery.png`, `comparison-first.png`, `comparison.gif` and `figures.json`. On a real background, the title is explicitly private and new figures remain local.

## Interpret a negative assessment

### First observations on real contexts

| Preselected context | Additions recovered | Missed | Unavailable | Slow 10/30/60″/h | Technical controls |
|---|---:|---:|---:|---:|---:|
| A, initial local pilot | 5/18 | 13 | 0 | 0/12 recovered | 2/2 recovered |
| B, another admissible block | 4/18 | 14 | 0 | 0/12 recovered | 2/2 recovered |
| C, rejected planned block | Not measured | Not measured | 18 | Not measured | Not measured |

At the fast comparison speed of 900″/h, A recovers three of four additions (peak 6: 1/2; peak 12: 2/2), and B recovers two (peak 6: 0/2; peak 12: 2/2). Controls A/B remain exactly identical to the natural pilots without candidates, and no unmatched candidate is recorded in these two experiments. This is neither a universal probability nor validation on natural asteroids.

Tests show a **negative suitability result for the targeted slow motions under current rules**: none of the twelve slow additions per context is recovered, and these speeds are below the planned bound. Recovering fast controls does not erase this finding. New blocks do not represent the full diversity of archives, and the natural positive control remains to be performed.

Passing software tests can demonstrate that the program follows its rules while showing it is unsuitable for the targeted slow motions. Read separately:

- the technical control: does the detection and association path work within its domain?
- coverage: do targeted motions fall within the domain?
- recoveries and misses among testable cases;
- unmatched candidates, which are not automatically false signals on a real background;
- rejections or unavailable cases, which are never renamed “nothing found”.

Zero natural candidates does not prove no object exists. Artificial recovery is not a discovery. This study is conditional on frozen registration and a simplified model; it provides neither universal probability, limiting magnitude nor complete scientific qualification. New public figures are synthetic; new real details and media remain local, with the five existing CC0 media unchanged.

## Checks and reproduction

The **46 new synthetic tests** pass in **37.02 s**: units and domain, model streak/flux, masks, separate answers, integrity, duration and existing-output rejections, `None` unknowns, candidate mutation and drawings without searching. Internal review strengthened final hashes of the 19 candidates and group consistency. Both synthetic contexts give 3/18 and 2/18 recoveries, 2/2 controls and 0/12 slow objects each, with identical zero-candidate controls; software criteria are true, slow-motion coverage and scientific suitability remain false.

From clean commit **`61cac96`**, **517 tests pass in 210.82 seconds**. The guide's nine commands return 0 in new folders. The sixteen synthetic FITS and, for each of the four analysed backgrounds, the 152 derivatives, 19 candidate reports, scores and three figures are reproduced identically. Real results remain A5/18, B4/18, controls 2/2 and slow objects 0/12 each, C rejected with 18 unavailable. The 379 monitored inputs and old derivatives, 24 real copies and five CC0 media are preserved.

The initial copy of the sixteen authorized sources checked historical/before/copy/after hashes and size/modification time, without writing to the medium. Analysis and reproduction then block all external/network access, FITS writing and old NPY derivative writing; only new local derivatives are written as NPY. Guards stay at zero. Reproduction does not repeat copies or reread the medium. The 220 public files and 46 anchors are checked, without private FITS/NPY in Git.

The 61 old commands retain their evidence without a general rerun. Publication uses a dedicated branch and PR, internal review and remote/local verification; tests are local, with no GitHub automated check configured. Version and engines remain unchanged. No known natural object, clock accuracy, child/fresh-Windows test or independent scientific validation is claimed; passing tests do not erase the negative slow-motion suitability result.

[PR No. 5](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/5) brings together the experiment and the [SemVer policy](../../VERSIONING.en.md) requested during finalization: public version `0.10.0-alpha.1`, unchanged Python equivalent `0.10.0a1`. The 27 files are reviewed, then remote and local `main` checked after merging. No tag or release is created, and no old evidence is rewritten.
