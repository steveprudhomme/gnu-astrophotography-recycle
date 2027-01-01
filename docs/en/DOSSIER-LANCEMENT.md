# Launch dossier — GNU Astrophotography Recycle

[Version française](../DOSSIER-LANCEMENT.md).

Scoping version of November 15, 2026, updated for Alpha 0.10 on November 17. The two supplied prompts serve as requirements; their technical wording is examined as proposals to verify. A private header inspection guided the inventory; the stellar checks, timing preparation and fictional moving-object prototype delivered afterwards are described below, with their limits. References are collected in [SOURCES.md](SOURCES.md).

<a id="asteroid-requirements"></a>

## Asteroid search requirements for Seestar S50 sequences

Planned extension, 1 January 2027. The historical shift-stack engine provides the baseline. Preserve existing thresholds, results and data permissions.

**AST-01 — Registration prerequisite.** Record the REG-07 outcome on capacity before and after the cap. Require each real window to pass historical registration criteria, including 20 fit stars and 10 control stars. Record rejections and reasons.

**AST-02 — Velocity grid.** Compare the nine historical vectors with a separate profile. Derive grid spacing from the first-to-last exposure interval, measured star width and allowed blur. Freeze the tolerance and budget before testing. Test velocities between grid points, including diagonal motion. Report units, coverage and limits reached.

**AST-03 — Slow-object signal loss.** Inject moving sources into synthetic fields before building the reference. Compare the current median with a reference built from frames farther apart in time where cadence permits. Measure retained signal fraction and recovery rate against displacement in units of star width.

**AST-04 — Grouping and measurement.** Group peaks close in position and velocity using a frozen rule. Retain each occurrence and its group link. Test a moving-source fit to native pixel intensities. Check the trajectory in disjoint frame groups when signal permits. Distinguish predictions from measurements. For timed sky positions, document the FITS time convention, mid-exposure time, timing uncertainty and astrometric uncertainty.

**AST-05 — Sensitivity and false alerts.** Freeze parameters, recovery criteria and a held-out synthetic set with and without moving sources. Compare four configurations on identical sequences: historical baseline, grid only, reference only and both changes. Report counts and recovery rates by brightness and velocity, false alerts per window, rejections and runtime. Compare gains at comparable false-alert rates.

**AST-06 — Natural control and session T1.** After synthetic validation and accepted registration, run a blind search for a known point-like asteroid. Withhold the ephemeris until candidates are frozen. Record success or failure, rank, position residuals and number of competing candidates. COM-01 retains its separate role as a diffuse control. After verifiable natural recovery, process one eligible T1 session with the frozen profile. Report fraction searched, velocity coverage, distinct candidates and reasons for each exclusion.

Scientific basis — [Shao et al. (2014)](https://doi.org/10.1088/0004-637X/782/1/1), [Heinze et al. (2015)](https://doi.org/10.1088/0004-6256/150/4/125), [Zhai et al. (2024)](https://doi.org/10.1088/1538-3873/ad23fc).

[Roadmap](../../ROADMAP.en.md#ast-s50).

<a id="comet-requirements"></a>

## Comet search requirements for Seestar S50 sequences

Planned trials, 1 January 2027. The previous real trial lacked accepted registration. Preserve historical engines, thresholds and data permissions.

**COM-S50-01 - Controls and held-out set.** Prepare synthetic S50 Bayer sequences with an empty moving-object control, a moving point source, a compact coma and an extended coma. Inject sources before building the stellar reference. Vary flux, velocity and coma width separately. Store ground truth separately. Freeze criteria, parameters and the held-out set before evaluation.

**COM-S50-02 - Detection after stacking.** Apply the historical point-source profile and an experimental diffuse profile to identical motion-compensated stacks. Use the same frames, references and velocities. Include the off-grid velocities from AST-02. Group peaks according to AST-04. Report counts, rank, position errors, false alerts per window, rejections and runtime. Retain the complementary profile if it recovers more extended comets on the held-out set at a comparable false-alert rate. Freeze the comparison tolerance before the trial.

**COM-S50-03 - Coma flux.** Measure flux in apertures of increasing radius with a local background outside the simulated coma. Compare measured and injected flux in each aperture and report uncertainty. Compare both AST-03 references, including cases where total displacement is smaller than the coma width. On identical frames and tracks, also compare current processing with the green channel extracted after documented demosaicing. Evaluate each channel against its corresponding injected flux.

**COM-S50-04 - Candidate shape.** Build a point-source reference from nearby unsaturated stars of similar brightness. Model the candidate’s motion during each exposure and apply the same resampling. Check classification on point-source and diffuse controls. Report “consistent with a point source”, “measurable diffuse excess” or “insufficient signal”. Retain moving candidates in all three cases.

**COM-S50-05 - Natural control C/2023 A3.** Link this trial to COM-01. After synthetic trials, record the REG-07 outcome and require accepted AST-01 registration for the eight local frames. If registration fails, record “search unavailable”. Otherwise apply the frozen profile and save all candidates before consulting the expected region. Report rank, competitors, measurable offsets, ambiguities and limits of UTC timing and the geocentric ephemeris. Reserve any subsequent guided stack for characterization. Regional agreement alone leaves identity unresolved.

Observational report and scientific articles — [Pearce (2026), *Using the Seestar S50 for Comet Photometry*, p. 28](https://britastro.org/wp-content/uploads/2015/11/tail44.pdf#page=28), [Heinze et al. (2015)](https://doi.org/10.1088/0004-6256/150/4/125), [Hsieh et al. (2012)](https://doi.org/10.1088/2041-8205/748/1/L15).

[Roadmap](../../ROADMAP.en.md#com-s50).

<a id="satellite-requirements"></a>

## Artificial satellite search requirements for Seestar S50 sequences

Trials planned on 1 January 2027. Use the 16 public FITS frames from series 3 and 4 to reproduce the historical results. The 935 line proposals, four reviewed trails and three plausible associations describe different stages. Blind evaluation requires a separate dataset. Keep the historical engines and thresholds as baselines.

**SAT-S50-01 — Single-frame detection.** On the same synthetic FITS frames, compare connected components, the historical line sum and a matched filter based on Hickson. Include frames without moving objects, artifacts and faint, interrupted or edge-clipped trails. Vary length, brightness and angle, including near-vertical trails. Freeze the held-out set, grouping rules, tolerances and thresholds before opening it. Compare recovery by category at comparable false-alert rates per frame. Report counts, duplicates and runtime.

**SAT-S50-02 — Trail geometry.** Fit a line on native pixels using its normal and distance from the centre. Measure both visible endpoints and record whether the frame clips each one. Distinguish the measured segment from the extrapolated line. On the held-out set, measure endpoint error in pixels and orientation error in degrees. A trail seen in only one frame remains eligible.

**SAT-S50-03 — Orbital association.** Freeze measurements before comparison with the local historical catalogue. Compute passes from the observing site. Group predictions by NORAD number and retain each orbital element set and its age. Compare the two highest-ranked distinct satellites when available. Report cross-track offset, orientation difference, compatible time interval, clock uncertainty and astrometric uncertainty separately. For a clipped trail, distinguish time in view from exposure duration. Test rank stability within justified bounds and measure chance associations at preset time offsets. Replay the four historical trails, including S04-01, whose identity remains open.

**SAT-S50-04 — Motion-compensated stacking.** For each registered window, use the processed image scale to convert the velocity grid to arcseconds per second. Report cadence and the number of frames in which the path stays within the usable field. Reuse AST-02 and AST-03. Inject synthetic moving objects before building the median reference. Measure retained flux and recovery on the grid, between velocities and just outside the grid. Compare with single frames at comparable false-alert rates. Record windows where overlap or registration prevents stacking.

**SAT-S50-05 — Held-out observing session.** After synthetic validation, apply the frozen profiles to an authorized local session separate from series 3 and 4. Freeze the automatic proposals and independent visual annotations separately before comparing them. Report eligible frames, reasons for exclusions, recovered and missed trails relative to the review, and false alerts per frame. Record unresolved cases and competing identities. Handle details of real observations under the existing permissions.

Scientific basis — [Hickson (2018)](https://doi.org/10.1016/j.asr.2018.08.039), [Smith (2022)](https://doi.org/10.3847/2515-5172/aca152), [Yanagisawa et al. (2002)](https://doi.org/10.2322/tjsass.44.190).

[Roadmap](../../ROADMAP.en.md#sat-s50).

## 1. Project identity and README model

**Name confirmed by the founder: GNU Astrophotography Recycle.** The [public repository](https://github.com/steveprudhomme/gnu-astrophotography-recycle) uses `gnu-astrophotography-recycle`. The module and local command are `gar`; no PyPI package is published and availability of this name on a registry is not claimed. The GNU prefix belongs to the chosen name; it does not indicate official recognition. Admission as a GNU package is a separate procedure from choosing a licence.

Mission: reuse the Seestar S50's individual-frame archives to produce inventories and then, when their quality permits, traceable astronomical measurements. Priorities: preserve originals, make errors visible and quantify uncertainties.

The [delivered README](../../README.en.md) presents the mission, `GPL-3.0-or-later` licence, Alpha 0.10 status, available features and limits. It provides access to the [complete beginner's path from age 10](DEMARRER-DE-ZERO.md), the reference tutorial, synthetic examples and their animation. Real moving-object performance, photometry and portable distribution remain to be developed or validated.

The [batch 12 limits benchmark](LIMITES-DETECTEUR.md) preserves the frozen 0.10 engine: 120 fictional sequences, five new seeds, 19 additional checks and **260 tests** in total. Its plots and animation explain faint/slow misses and false candidates caused by the field's common motion. These descriptive trials qualify no real observation; the tutorial adds an illustrated mission to reproduce them.

The [batch 13 registration/moving-object recipe](RECALAGE-MOBILES-SYNTHETIQUES.md) adds 17 checks, giving **277 tests**, and 40 fictional sequences. The overall criteria are not all met: five main sequences are refused for insufficient check coverage. The same engines and pixels are preserved; the tutorial distinguishes reduced false candidates on comparable sequences from unavailability on the others, with plots and an animated coordinate overlay.

[Batch 14](CONTROLES-SPATIAUX.md) adds twenty cases, giving **297 tests**, and an experimental spatial partition separate from the usual module. On fifty new fictional sequences, it achieves 20/20 available main sequences versus 17/20 for the old partition on the same images, without false candidates and while blocking the fifteen negatives. The proposed [next Seestar milestone](PASSAGE-AUX-IMAGES-SEESTAR.md) is preparation of a real series and a separate exploratory pilot; the current sample is too short and scientific times remain to be qualified.

[Batch 15](PREPARER-SERIE-SEESTAR.md) prepares eight real frames as verified local copies, without modifying the source drive. It adds 19 synthetic tests, giving **316 tests**, and six public-exercise commands. Two real PNGs are distributed with the maintainer's authorization under [CC0 1.0](images/reels/LICENCE.md), with provenance information and with metadata removed; code remains GPL. FITS and reports remain private.

[Batch 16](PILOTE-MOBILES-SEESTAR.md) then ran the first real pilot: seven checked alignments accepted, search completed with zero candidates and a local before/after GIF. It adds 19 fictional tests, giving **335 tests**, and nine commands for moving object, control and refusal. No new USB reading; unqualified declared times, real detection performance not validated. In this batch, new real GIFs and positions remained private; the three public illustrations were fictional. Authorization reaffirmed in batch 17 now allows publication of the real GIF and two illustrations under CC0; positions and reports remain private.

Batch 17 brings the suite to **338 passing tests** and the [CC0 notice](images/reels/LICENCE.md) to five exactly listed real media. Renderings are published in the tutorial from age 10, without FITS, logs or private paths. The pilot result remains unchanged: no new search or discovery.

[Batch 18](INJECTIONS-SEESTAR.md) descriptively measures recovery of points added to intensity derivatives, conditional on frozen registration. On a real background: 10/36 artificial additions recovered, 26 missed and zero unavailable; control identical to the natural pilot at zero candidates. On the exercise's fictional background: 12/36, without extrapolation between these different backgrounds. Nineteen new tests, giving **357 passing tests**, five teaching commands and new fictional figures. No modified FITS or USB access, local derivatives and mixed reports; work on a dedicated branch, then a PR into `main` after verification.

[Batch 19](DIAGNOSTIC-MANQUES.md) then reads frozen positions without changing thresholds: the 26 misses are reconciled as nine outside the speed range and 17 with fewer than five images containing a nearby recorded point starting at detection, at both diagnostic radii. Common-field and filter stages remove no additional observed support in these 17 cases. Two commands and thumbnails from age 10 supplement the path; physical causes remain unestablished. Candidates, scores, copies and engines are preserved, without USB access or a new search.

Its 24 new entirely fictional tests bring the suite to **381 passing tests**. Reproduction from `234c439` preserves diagnoses of the 36 injections on each background and the figures, without regenerating injections or changing old results.

[Batch 20](TRACE-DETECTEUR.md), with plan `08219f0` and the three agents' mandate published before code, traces the detector's internal decisions. The 136 lists for the 17 misses are reproduced: 115 images without a nearby raw maximum and 21 with a retained point at both radii, without any nearby shape or margin rejection observed. Upstream causes remain undistinguished. A benchmark of twelve independently invented images illustrates the gates; 42 new tests bring the suite to **423 passing tests in 139.60 s**. Reproduction from the clean commit `f6ec207`: three commands with exit codes 0, twelve identical images/traces and two identical figures, 136 identical real traces, intact copies/scores/candidates. Reports remain local, new public figures are fictional, without changed thresholds or new USB access. The autonomous mission is bounded in AGENTS and the agents' review remains internal.

**Basis for this proposal:** objectives from both prompts; gradual publication of legal information recommended by GNU; official sources describing scientific formats.

[Batch 22](MOBILES-REALISTES.md), with plan `082e162` and refusal addition `e823f6c` published before their operations, tests the motion domain. Two fictional backgrounds independent of observations, with a shared grid, and two eligible real blocks each receive a control, sixteen angular motions and two fast technical controls, with unchanged thresholds. Targeted slow speeds are below the nominal bound of ~861″/h and remain missed; controls are recovered. Third real block refused for duration >120 s, rather than turned into a zero result. Suitability for slow motion is negative and a positive control on a known natural object remains unperformed; this conclusion precedes any generalization to the archives. Sixteen source copies checked before/copy/after, no writing to the drive, subsequent analyses exclusively local; new real media private.

Forty-six new tests bring the suite to **517 passing tests in 210.82 s**. From the clean commit `61cac96`, nine commands reproduce sixteen fictional images, 152 derivatives and 19 reports per background, identical scores and three identical figures on four analysed backgrounds. A5/18 and B4/18, slow cases 0/12 and controls 2/2 each, C refused; 24 real copies and five CC0 media intact. Review of 220 public files and 46 anchors, without reading the drive again for reproduction or independent scientific validation.

[Batch 21](ABSENCES-MAXIMA.md), with plan `4a5bd4b` published before code, continues the fixed cohort of 115 absences with three agents. Maps are calculated without forced answers and then compared at the two pre-existing radii: 105 circles without a response above the threshold and ten with a response above it but no nearby local maximum, with a recorded higher neighbour. First empty gates differ in 22 situations between the two radii; simultaneous obstacles remain visible. No exclusive physical cause, threshold change, new association or real injection. New independent benchmark and fictional illustrations, private real details; copies, candidates and five CC0 media preserved.

Its 48 new tests bring the suite to **471 passing tests in 172.63 s**. Reproduction from clean `f1f159f` gives three commands with exit codes 0, twelve identical fictional images and traces and two identical figures, the same 17 real cases and 136 real traces, cohort 115/context 21 preserved. The 380 monitored inputs and traces remain intact; 211 public files and 45 anchors checked. Internal review and local tests, without independent scientific qualification.

## 2. Unified tree and components

The root files, GitHub templates and documents below are delivered. The following tree remains the eventual modular target; paragraphs for each version describe components actually available. The first module introduced `src/gar/contracts.py`, `inventory.py`, `reports.py` and `cli.py`, with `__main__.py`, the launcher `scripts/gar-inventory.bat`, `tests/test_inventory.py` and `examples/make_demo.py`. Its interface is described in [CONTRAT-INVENTAIRE.md](CONTRAT-INVENTAIRE.md). Registration and exploratory stellar comparisons are now delivered; moving-object measurements and photometry remain to be developed.

The next batch adds `sessions.py`, `session_reports.py`, `scripts/gar-sessions.bat`, tests and the multiple-session example generator. This command works on the existing local manifest; it does not reopen archives. Its [specific contract](CONTRAT-SEANCES.md) describes indicative grouping, with declared dates and configurations, without scientific qualification of times. The suite now contains 67 synthetic cases.

The timing diagnosis adds `timing.py`, `timing_reports.py`, `scripts/gar-timing.bat`, its tests and an illustrated example. The date parser is shared in `contracts.py`; the orchestrator supplies groups to the diagnosis, without mutual imports between domain modules. The suite now contains 100 cases. The [timing contract](CONTRAT-HORODATAGES.md) leaves the clock and instrumental convention unqualified without independent evidence; no measurement or mid-exposure time is invented.

Version 0.4 adds `wcs_audit.py`, `wcs_reports.py` and `scripts/gar-wcs.bat`, their synthetic example and 36 additional cases, giving 136 in total. The [WCS diagnosis](CONTRAT-WCS.md) consumes only the partial manifest; it calculates no sky coordinate and does not validate solutions on stars. Complete context collection and working images will be needed for subsequent scientific work.

Version 0.5 adds `workset.py` and `gar workset`: explicit selection, verified local copies and complete headers, separate from manifest 1.0. WCS models are built only from copies and remain unvalidated. The suite contains 147 tests; the [workset contract](CONTRAT-WORKSET.md) describes limits, safeguards and private reports.

Version 0.6 adds `astrometry.py`, `astrometry_reports.py`, Photutils/SciPy and an offline comparison against local references. Thresholds are fixed before measurement, without a newly fitted model or residual clipping after association. The suite contains 156 tests. The [astrometric contract](CONTRAT-ASTROMETRIE.md) limits the conclusion to empirical compatibility on the sample, without submission certification or time qualification.

Version 0.7 adds `registration.py`, `registration_reports.py` and `gar register`: rigid registration on local copies, stars reserved before fitting and composition towards the frozen WCS. The suite contains 177 tests. The [registration contract](CONTRAT-RECALAGE.md) distinguishes relative precision from inherited absolute error; no FITS WCS is copied or rewritten and times remain unqualified. The tutorial offers three fictional Bayer injections and their actually calculated plots.

Version 0.8 adds `gaia_frames.py`, `gaia_frames_reports.py` and `gar gaia-frames`, with Gaia selection/propagation shared with the stack check. Models remain frozen; only the held-out sample determines the per-frame verdict. The 197 tests cover preserved biases and consistency of partitions/provenance, among other things. The [Gaia frame contract](CONTRAT-GAIA-POSES.md) distinguishes shared references, empirical checks and an incomplete absolute budget. All three real copies meet the criteria, without USB access; only fictional examples are public.

Version 0.9 adds `time_evidence.py`, `time_evidence_reports.py` and `gar time-evidence`: complete copy headers, unknowns, evidence templates and an [illustrated protocol](PROTOCOLE-QUALIFICATION-TEMPS.md). The 223 tests check, among other things, no pixel/network access, preservation and refusal of qualification even with rich declarations. The [time-evidence contract](CONTRAT-PREUVES-TEMPS.md) keeps the clock and exports unqualified; no physical measurement is made and applicability to old archives remains to be demonstrated.

A documentary addition provides the [operational campaign form](CAMPAGNE-TEMPORELLE.md) and five templates: configuration, proposed blocks, empty log, budget to complete and review. It changes neither version 0.9 nor analysis code. Unknown references, versions and criteria remain to be confirmed; no acquisition is performed or declared ready, and old archives remain unqualified.

Version 0.10 adds `moving.py`, `moving_reports.py` and `gar moving-synthetic`, with 18 new cases bringing the suite to 241 tests. Eighteen entirely fictional sequences evaluate trajectories before comparison with truth; 16/21 injections are recovered and the five misses remain visible. Nominal and intermittent criteria are met, without real-data certification. The learning path allows rebuilding the application from code and reproducing each module with commands, expected results, images and troubleshooting. Optional PNG/GIF files use Matplotlib/Pillow; no private data or USB reading is involved.

```text
gnu-astrophotography-recycle/
├── README.md                 # Mission, statut et limites
├── COPYING                   # GPL v3 officielle intégrale, inchangée
├── LICENSE-NOTICE.md         # Choix GPL-3.0-or-later et en-tête type
├── INSTALL.md                # Situation actuelle et cible Windows
├── CONTRIBUTING.md           # Goal / Produce / Submit / Wait / Repeat
├── GOVERNANCE.md             # Responsabilités et création GitHub
├── ROADMAP.md                # Phases et critères de sortie
├── .gitignore                # Archives et données locales exclues
├── .gitattributes            # Fins de ligne et licence préservée
├── .github/
│   ├── ISSUE_TEMPLATE/       # Bug et proposition
│   ├── pull_request_template.md
│   └── workflows/ci.yml      # Futur : tests et audit des dépendances
├── docs/
│   ├── DOSSIER-LANCEMENT.md
│   ├── VALIDATION-PILOTE.md
│   ├── LICENCES-TIERCES.md
│   ├── DONNEES.md
│   ├── SOURCES.md
│   └── decisions/            # Futur : décisions d’architecture
├── pyproject.toml            # Futur : paquet et configuration pytest
├── requirements/             # Futur : versions, empreintes, audit Windows
├── src/gar/                  # Futur : application
│   ├── contracts/            # Schémas, unités, statuts et provenance
│   ├── inventory/            # Lecture récursive, HDU et métadonnées
│   ├── calibration/          # Copies de travail et modèles d’erreurs
│   ├── registration/         # Géométrie, WCS et contrôle qualité
│   ├── motion/               # Candidats mobiles et trajectoires
│   ├── photometry/           # Flux différentiels et incertitudes
│   ├── gateway/              # Validation et exports scientifiques
│   ├── reports/              # CSV/JSON, PNG et GIF
│   └── cli/                  # Orchestration, sans algorithme scientifique
├── scripts/                  # Futur : lanceurs sans élévation
│   ├── gar-inventory.bat
│   ├── gar-qualify.bat
│   └── gar-report.bat
├── tests/                    # Futur : pytest
│   ├── unit/
│   ├── integration/
│   ├── science/
│   └── fixtures/             # Générateurs synthétiques, pas les FITS privés
└── examples/                 # Futur : configuration fictive et exemples publics
```

Real archives, catalogues, indexes, caches and results reside outside the repository. Their locations are chosen in an ignored local configuration.

### Contracts and absence of cycles

Each component does one job and exchanges versioned products on disk. CLI interfaces will be specified during implementation; no dummy launcher is delivered.

| Component | Inputs | Outputs | Permitted internal imports |
|---|---|---|---|
| contracts | No domain module | Versioned types and schemas | None |
| inventory | Read-only archive root | Manifest, anomalies, groupings | contracts |
| calibration | Manifest and identified calibrations | Derivatives, masks, variance | contracts |
| registration | Derivatives and local catalogue | Transformations and WCS quality | contracts |
| motion | Manifest, derivatives, transformations | Detections, associations, speeds | contracts |
| photometry | Manifest, derivatives, positions | Fluxes, instrumental magnitudes, errors | contracts |
| gateway | Measurement tables and provenance | Validation, export or reasoned refusal | contracts |
| reports | Products of each stage | CSV/JSON, PNG and GIF | contracts |
| cli | Arguments and configuration | Execution plan and exit codes | Components above |

Dependencies between stages pass through files, rather than mutual imports. `motion` does not import `photometry`; `gateway` does not rerun a measurement. Shared utilities remain in a lower layer without domain imports. A static import check must verify this rule.

Initial persistence: JSON manifest and CSV tables, with units and missing values described in a schema. No mandatory database. A SQLite index may be considered if volume warrants it; it will remain rebuildable.

## 3. GPL framework and governance

The second prompt specifies “or any later version”; the project therefore chooses **GPL-3.0-or-later**, rather than GPL-3.0-only. The GPL text remains intact in `COPYING`; [LICENSE-NOTICE.md](../../LICENSE-NOTICE.en.md) contains the applicable notice and complete Python header.

The GPL protects freedoms to use, modify and redistribute; it does not prohibit commercial uses. When distributing binaries, plan a compliant mechanism for corresponding source code, scripts needed to build it and required notices. A link to an evolving branch is not enough to identify a binary's exact source. Keep a source archive for each distributed version and document the chosen supply method.

Third-party rights are preserved; catalogues and data have their own conditions. Local use of the tool creates no obligation to publish personal archives. Data-specific conditions must not be confused with software conditions.

The [CONTRIBUTING](../../CONTRIBUTING.en.md) and [GOVERNANCE](../../GOVERNANCE.en.md) guides define contributions, review and decisions. Before publication: choose the rights holder and public contact, check rights to contributions, examine history, then make the repository public from its first upload. No password or private setting enters Git.

**Basis:** GPL text and GNU guide; practical arrangements are governance choices proposed to the founder, rather than invented obligations of the Free Software Foundation.

## 4. Third-party licence compatibility

| Item | Observed main licence | Scoping position | Check before distribution |
|---|---|---|---|
| Modern CPython | PSF and historical notices | GPL compatibility indicated by Python | Complete runtime licence and embedded modules |
| Astropy | BSD 3-clause | Compatible in principle with GPL v3 | Notices and third-party components of the chosen version |
| Photutils | BSD 3-clause | Compatible in principle with GPL v3 | Transitive dependencies and notices |
| NumPy | BSD 3-clause | Compatible in principle with GPL v3 | Native libraries actually included in Windows wheels |
| Matplotlib | Own PSF-based licence | Compatible in principle, audit to finish | Embedded fonts, engines, resources and notices |
| ExifTool | Artistic/GPL choice, depending on distribution | Optional, excluded from the base | Exact terms of the version and its Perl runtime |

This is a preliminary analysis, **rather than an audit of distributable versions**. No version is locked. The [licence register](LICENCES-TIERCES.md) describes the required audit. Astropy is sufficient for FITS reading; ExifTool must not become a mandatory dependency without a demonstrated need.

Future continuous integration will run tests on Windows, produce an inventory of direct and transitive dependencies, and flag missing or changed licences. The compatibility decision will remain a human review of exact artifacts, particularly native libraries. Preserve evidence for each version.

## 5. Scientific architecture of FITS processing

### Ingestion and provenance

Traverse archives recursively without following directory links by default. Open FITS read-only; never repair in place or rename automatically. Enumerate all HDUs: an empty primary HDU is not necessarily an invalid file. Identify each image by the file's SHA-256 hash and HDU index. Physical duplicates share the hash but their paths remain inventoried locally.

Separate each keyword's raw value, normalized interpretation and justification. Look in particular for `DATE-OBS`, `EXPTIME`, `FILTER`, `RA`, `DEC`, `SITELAT`, `SITELONG`, `TIMESYS`, Bayer and WCS information; **their presence and meaning in S50 files are not guaranteed**. Absence becomes an explicit status, never an invented value. Also preserve dimensions, type, `BSCALE`/`BZERO`, units, saturation and processing history when known.

Each run receives an identifier, program commit, library versions, effective configuration, hashes of inputs and local references, random seeds and rejection decisions. JSON uses `null` for an unknown value, rather than zero or nonstandard NaN.

### Time and location

Read time scales according to the FITS standard; record any defaults as assumptions. The Windows time zone and file modification time are not the observation time. Check through instrumental documentation and control observations whether `DATE-OBS` actually represents exposure start in these archives.

If the start is established, calculate `t_mid = t_start + EXPTIME / 2` with `astropy.time` and preserve UTC, JD UTC and duration; if the convention is unknown, midpoint time remains unvalidated. Millisecond writing precision does not prove an accurate clock. Measure or bound its error. No silent mixing of JD UTC, HJD and BJD TDB; every correction requires an identified location, target, scale and ephemeris.

Check latitude/longitude units and signs, elevation and reference frame when required. Private values may come from a local configuration with provenance; never infer them from a directory name. Offline mode must prohibit implicit downloads and record the age of local time tables.

### Geometry and WCS

Pointing RA/DEC values do not constitute a complete WCS. Check `CTYPE`, `CRPIX`, `CRVAL`, the transformation matrix, units, distortion and field coverage. Compare star positions with a dated local catalogue, with epoch and proper motions if needed. Report residuals and their distribution, rather than parser success alone.

Without a validated WCS, allow exploration in pixels, but block sky positions and speeds in arcseconds. A local astrometric solution may be added through an adapter; the solver, its indexes, their volume and licences remain to be selected.

In altazimuth mode, model field rotation and translation, then examine spatial residuals. Do not settle for registering one central point. The official S50 manual also indicates an equatorial mode: do not assume all sessions have the same geometry. Transformations serve previews and associations; favour native pixels for measurements to limit correlated errors from resampling.

### Calibration, Bayer and photometry

Check whether archives are raw, already corrected or demosaiced before any calibration. No double dark subtraction. Record darks, flats, masks and validity domains when they exist; declare missing calibrations and study their effect.

Do not impose an RGGB matrix without evidence. If the mosaic is known, extract and characterize both green subarrays while preserving their geometry, or use a documented method preserving flux. An already interpolated RGB image requires another strategy. Display luminance and photometric flux are two separate products.

Measure a robust local background; choose apertures and background annuli according to the PSF, contamination and edges. Exclude saturation and nonlinearity. Build a comparison-star ensemble with explicit criteria, then test its stability with an independent check star; do not call stars stable merely because they were used for fitting.

For positive flux `F`, `m_inst = -2,5 log10(F)` up to a constant. Here the comma is a French decimal separator: read both coefficients as “two point five”. These mathematical expressions are not Python code. In the small-error regime, `sigma_m ≈ (2,5/ln(10)) sigma_F/F`. The budget must include signal noise, background, read noise, calibrations, references and relevant correlations; sensor gain and read noise are not invented. Catalogue errors and shared effects of the photometric zero point do not disappear through simple averaging. For unknown parameters, use a justified empirical estimate and mark its scope.

An instrumental differential curve may be useful without being a standard magnitude. No automatic conversion from Bayer green to Johnson V; state the system actually measured, installed filters and validated transformations, if applicable.

### Moving objects, reports and gateway

After quality checks and stellar alignment, detect residuals and associate sources between frames with irregular times, interruptions and uncertainties. For angles, handle RA crossing 0/360° and the `cos(dec)` projection; fit in a tangent plane or with suitable spherical geometry. Propagate centroid, WCS and time errors into velocities and trajectory residuals.

A hot pixel fixed on the detector may become a false moving object in a registered view; a cosmic ray, satellite or residual at a galaxy's edge may also fool detection. These are test cases, rather than a diagnosis already established on your sensor. The manual confirms the IMX462, without establishing its noise characteristics in your archives.

Produce CSV/JSON and PNG plots; GIFs show an overview and zooms annotated in UTC, with visual saturation separated from measurements. Preserve exclusion reasons.

The gateway is a final local check, without network: units, required values, identifiers, quality and provenance. **WebObs 2.0 is a submission application; AAVSO Extended is a separate format.** Syntactically valid ADES is not necessarily acceptable to the MPC. ALCDEF concerns asteroid photometric series. No observer identifier, observatory code, filter or target is invented. An export may be refused without preventing exploratory reports.

## 6. Pilot protocol and validation

The [detailed protocol](VALIDATION-PILOTE.md) launches phases 1 and 2 with a complete local session lasting 30 to more than 60 minutes, if available. It combines exhaustive inventory, time, WCS and Bayer checks, and qualification by use. Detection and photometry trials become conditions of the subsequent phases.

| Decision | Minimum expected evidence |
|---|---|
| Phase 1 accepted | Reconciled count, explained errors, deterministic manifests and unchanged hashes |
| Phase 2 accepted | Report on time, geometry, WCS, pixel processing and unknowns; suitability separated by use |
| Astrometry possible | Checked sky reference, qualified times and errors; no blocking defect |
| Photometry possible | Qualified linear fluxes, independent comparisons and checks, uncertainty budget |
| Export possible | Scientific criteria and recipient's exact specification checked |

The first inventory is checked by 25 synthetic cases and a private pilot with hash comparison. This does not yet qualify times, WCS solutions or scientific measurements; the corresponding criteria remain open.

**Scoping biases and limits:** priority given to Windows 11, Python and the S50 according to the request; this is not an exhaustive software comparison. Available archives may favour attractive images over the best scientific series. The pilot may fail for lack of calibrations, references or reliable time. These results must be recorded as carefully as a success.
