# Following the 26 missed additions without changing thresholds

[Version française](../DIAGNOSTIC-MANQUES.md).

**The diagnosis reconciles the 26 misses on the real background: nine additions are outside the specified speed range; the other 17 have too few images with a nearby recorded position, starting at the detection stage.** No threshold, result or candidate is changed. The review remains at 10 artificial additions recovered, 26 missed and zero unavailable; the natural pilot remains at zero candidates.

The plan [**`b69ca08`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/b69ca0894acb40c404856ecf482eaf014e799332) was committed, published and verified on `codex/diagnostic-manques` before the code. The engines, pilot and injection recipe are frozen. The diagnosis reads existing reports: it calls neither the detector, stationary filter, trajectory search, generation nor registration again. Pixels serve only for the thumbnails drawn afterwards.

## Understanding from age 10

Imagine three gates. At the first, the program recorded small points in the photos. At the second, it keeps those within the field shared by all photos. At the third, it removes those resembling fixed points. Searching for a trajectory then requires enough points over enough time.

We follow the arrays already recorded at these gates. We look for a point remaining near the position we added. Yet the nearest point may be a star or another signal: **nearby does not mean identical**. The green circle in the images marks our injection answer, not a detection.

![Diagnosis of misses in the entirely fictional dataset](../images/exemple-diagnostic-manques.png)

*Figure calculated on the learning path's entirely fictional background. This dataset has 24 misses, with nine speeds outside the range and fifteen cases with limited support starting at detection. The real background has 26 misses and a different review, summarized below.*

## Reports used and preserved

The only input argument is the complete `score.json` from the [injection batch](INJECTIONS-SEESTAR.md). It contains the local paths of the manifest, truth and analysis, with their hashes. We check these links, the 37 frozen individual results, derivatives and copies. Answers are opened only after validating the candidates and completed score. The recorded mathematical matching is checked without rerunning a search.

For each frame, raw detections are brought into the reference using the frozen model. Common-field points must be an ordered subset of these positions, and remaining points a subset of the preceding array. Counts of removed points must agree. The tolerance of 10⁻⁹ pixels checks numerical consistency; it does not move positions or change any detection threshold.

Here, “raw detections” means positions returned by the pilot function, before transformation and the common field. This is not the list of all maxima before the detector's internal criteria. The diagnosis does not replay these criteria and therefore cannot alone distinguish between the detection threshold, signal shape, centre position, noise or bright neighbourhood.

## Two neighbourhoods to keep ambiguities visible

The main radius is **1.5 native pixels**, already used by association. Context uses **3 pixels**, a radius already present in stellar registration. These are comparisons made afterwards on frozen positions: engine parameters remain unchanged. We retain distances to the nearest point, even when none falls within the radius.

At each stage and for each radius, the report gives the images with a nearby point, their count and their declared duration. Support is sufficient for this diagnosis only with **at least five images and 40 declared seconds**, criteria already required by the engine. This proximity support does not establish that a valid trajectory exists: nearby points may come from different sources.

The main classification follows the rules published before the diagnosis:

| Finding | Meaning, without proof of a physical cause |
|---|---|
| Recovered | The frozen score had already matched the addition; it is not reclassified as missed |
| Unavailable | The test had not completed; unknown information remains unknown |
| Speed or duration outside the domain | One protocol condition is enough to prevent the expected recovery; other losses may also exist |
| Limited support starting at detection | Too few images or too short a duration with a nearby recorded point |
| Support lost at the common field | Proximity support becomes insufficient after this restriction |
| Support lost at the stationary filter | It becomes insufficient after the filter's recorded removals |
| Unresolved association | Support remains sufficient, but no accepted candidate is matched; the internal reason is not established |
| Ambiguous neighbourhood | Radii of 1.5 and 3 identify different limiting stages; both findings are kept |

We also record nearby points in the control without additions. They indicate possible confusion, rather than an identified star or proven cause. An unavailable control keeps this information at `null`, rather than zero neighbours. The absence of a control point within three pixels does not rule out the light from a more distant source having an influence.

## Two commands after the injection exercise

From PowerShell at the root, with the [previous exercise](INJECTIONS-SEESTAR.md#five-commands-to-repeat-the-public-exercise) already completed and new output directories:

```powershell
.\.venv\Scripts\python.exe examples/diagnose_injection_misses.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques
.\.venv\Scripts\python.exe examples/plot_miss_diagnostics.py local/exercice-diagnostic-manques/diagnostic.json local/exercice-diagnostic-figures
```

Both expected exit codes are **0**: this means diagnosis and drawing completed, rather than scientific validation. Fictional result: 24 misses, nine speeds outside the range and fifteen cases with limited support starting at detection. The twelve recoveries remain unchanged. Public tests use only invented images or arrays.

The diagnosis output contains `diagnostic.json` (per-image evidence, distances and support at both radii), `diagnostic.csv` (classification per injection), and `report.md` (readable table). Drawings contain `overview.png`, a thumbnail with eight views per category and their log `figures.json`. An example is chosen using the first lexical identifier in its category, a rule fixed before the result; no selection based on how attractive images look.

![Fictional addition that is too slow: present in eight images but removed as stationary](../images/exemple-diagnostic-vitesse.png)

*At the top, each column is a photo and each row a stage. “Yes” means a nearby recorded point within 1.5 pixels, rather than a certain identity. Green: known added position; cyan: nearby retained point; orange: nearby removed point; grey: nearby control source. Speed outside the range remains the main finding, with loss at the filter also visible. A category does not erase the other evidence.*

![Fictional example where no point is recorded close enough to the addition](../images/exemple-diagnostic-detections.png)

*The known addition remains marked in green, even without a nearby detection. Pixels are interpolated for drawing only; they are not analysed again. The green circle indicates neither physical size, recovery nor discovery.*

## Review of the 26 misses on the real background

| Main finding | Misses |
|---|---|
| Speed of 0.03, below the specified lower bound of 0.1 | 9 |
| Limited support starting at recorded detection positions | 17 |
| Total | 26 |

For the other 17 misses, both radii give the same counts of images with a nearby point:

| Images with a nearby point, out of eight | Number of missed additions |
|---|---|
| 0 | 9 |
| 2 | 4 |
| 3 | 3 |
| 4 | 1 |

None reaches the required five images. In these 17 cases, counts remain the same at the common field and after filtering: these stages remove no additional observed support. No control point is recorded within three pixels of their injected positions. This does not prove an absence of confusion, or brightness alone being responsible. These arrays alone do not establish the detector's internal reasons.

The natural control and ten recoveries remain unchanged. There is no new search or candidate. Reports and mixed thumbnails on real backgrounds remain under `local/`, explicitly labelled; the three new public figures are entirely fictional. The five already authorized CC0 real media remain unchanged. Execution guards record zero search calls, zero pixel analyses for the diagnosis, zero external/network accesses and zero FITS or NPY writes.

## Checks and limits

The 24 new tests cover categories on known arrays, durations, both radii, ambiguities, protocol exclusions, indications of merely possible confusion, corrupted subsets, inconsistent scores, refusal of external or modified inputs, and preservation of incomplete states. Search and pixel-analysis functions are replaced with guards that would fail if the diagnosis called them. The suite contains **381 passing tests**, run locally.

Two initial test cases mistakenly shared the same position lists between stages. Their copies were isolated to test the differences correctly; engines, measurements and results were not changed. The new batch's 24 tests and the complete suite then pass. An input error or inconsistency gives exit code 1; an interrupted diagnosis retains `incomplete`, its progress and unknowns, and cannot be drawn as complete. Existing directories are not overwritten.

## Controlled reproduction

From the clean commit **`234c439`**, the **381 tests** passed in **120.42 seconds**. Both new commands completed with exit codes 0 in new directories, on the fictional score already available. Diagnoses of the **36 injections on each background** are identical to the initial findings, with 24 fictional misses and 26 on the real background. The three fictional public figures and three local mixed views have identical hashes.

Scores, candidates, derivatives, copies and five CC0 media remain intact. Guards record zero search or pixel-analysis calls for the diagnosis, zero external/network accesses and zero FITS/NPY writes. The review covers 193 public files and 43 Markdown anchors, with no private arrays tracked by Git. The 53 old commands retain their evidence without all being replayed; no real injection is regenerated for this batch. Detailed traces remain local. No trial with a child or on a fresh computer is claimed.

This review indicates where support is already insufficient in the records. It does not demonstrate all physical causes, produce new trajectories, or change any threshold, injection profile or error budget. Any exploration inside the detector or improvement must be planned separately, preserving these findings and a separate dataset for verification. No independent scientific qualification is claimed.

Integration through [PR No. 2](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/2) into `main`, after internal review of the 20 files. The merge preserves the planning commit published before the code and receives a remote check. The 381 tests are local; no automatic GitHub check is configured.

A separate follow-up: [batch 20](TRACE-DETECTEUR.md) traces internal criteria by replaying pixels, with mandatory equality to recorded positions. For the 17 cases, 115 of the 136 images have no nearby raw maximum at either radius and 21 have a retained point, with no nearby shape or margin rejection observed. This identifies the relevant gate more precisely without distinguishing the physical cause. The present diagnosis without pixels, its reviews and the old candidates are not changed.
