# Read preserved code with FR/EN explanations

[Version française](../../code-bilingue/README.md).

The first four Python files are **reading copies of frozen engines**. Thirty-two additional example reading copies are listed below.
Their comments and docstrings are bilingual. The application still imports the original `src/gar/` files.
Do not execute, import or copy these files over the originals for this exercise.

| Preserved runtime original | Annotated reading copy |
|---|---|
| [registration.py](../../../src/gar/registration.py) | [registration.py](../../code-bilingue/registration.py) |
| [moving.py](../../../src/gar/moving.py) | [moving.py](../../code-bilingue/moving.py) |
| [moving_reports.py](../../../src/gar/moving_reports.py) | [moving_reports.py](../../code-bilingue/moving_reports.py) |
| [slow_moving.py](../../../src/gar/slow_moving.py) | [slow_moving.py](../../code-bilingue/slow_moving.py) |

Historical recipes check the originals' exact hashes.
Even a changed comment causes rejection, as this review's first run confirmed.
The originals are therefore restored byte for byte. Their reference hashes remain unchanged.

The [correspondence index](../../code-bilingue/annotation-index.json) records paths, hashes and checks.
Instructions match between each original and its copy after removing docstrings for comparison.
This evidence protects the written calculations; it is not independent scientific validation.

Start with the module's purpose. Then read each function's inputs, units, stages, refusals and limits.
Python names and report strings stay identical to the originals; the full interface is not yet translated.
The [review guide](../REVUE-CODE-BILINGUE.md) explains the method and its limitations.
Earlier results and recipes are preserved with their exact code versions.

## Eight preserved recipes

A recipe is a program linking several steps. These originals have not been edited. Their reading copies explain inputs, units, checks and limits in French and English.

| Preserved original | Reading copy | Purpose |
|---|---|---|
| [run_seestar_pilot.py](../../../examples/run_seestar_pilot.py) | [FR/EN](../../code-bilingue/examples/run_seestar_pilot.py) | Pilot and series checks |
| [make_archive_demo.py](../../../examples/make_archive_demo.py) | [FR/EN](../../code-bilingue/examples/make_archive_demo.py) | Generate a fictional workshop |
| [prepare_archive_pilot.py](../../../examples/prepare_archive_pilot.py) | [FR/EN](../../code-bilingue/examples/prepare_archive_pilot.py) | Prepare the local set without detection |
| [prepare_seestar_series.py](../../../examples/prepare_seestar_series.py) | [FR/EN](../../code-bilingue/examples/prepare_seestar_series.py) | Freeze a series selection |
| [copy_survey_worksets.py](../../../examples/copy_survey_worksets.py) | [FR/EN](../../code-bilingue/examples/copy_survey_worksets.py) | Manifest-selected copies |
| [reproduce_series34.py](../../../examples/reproduce_series34.py) | [FR/EN](../../code-bilingue/examples/reproduce_series34.py) | Choose a reproduction phase |
| [satellite_recipe/orbit.py](../../../examples/satellite_recipe/orbit.py) | [FR/EN](../../code-bilingue/examples/satellite_recipe/orbit.py) | Conditional orbit calculations and checks |
| [satellite_recipe/pipeline.py](../../../examples/satellite_recipe/pipeline.py) | [FR/EN](../../code-bilingue/examples/satellite_recipe/pipeline.py) | Link stages and their evidence |

Do not execute or import these copies. Use the original recipe only within its own documented instructions and authorisations. Reading a copy does not authorise downloads or observation access.
Each new index entry gives its own source baseline commit. The index’s initial baseline describes the first four engines.
The application remains `0.17.0-alpha.3`; no scientific method or runtime source changes in this reading batch.

## Eight further examples

These copies explain units, controls, refusals and limits. All thirty-six source/copy pairs are checked by the same index.

| Preserved original | Reading copy | Purpose |
|---|---|---|
| [satellite_recipe/__init__.py](../../../examples/satellite_recipe/__init__.py) | [FR/EN](../../code-bilingue/examples/satellite_recipe/__init__.py) | Reproduction package role |
| [satellite_recipe/imaging.py](../../../examples/satellite_recipe/imaging.py) | [FR/EN](../../code-bilingue/examples/satellite_recipe/imaging.py) | Line measurements and native or reduced pixels |
| [satellite_recipe/report.py](../../../examples/satellite_recipe/report.py) | [FR/EN](../../code-bilingue/examples/satellite_recipe/report.py) | Tables, figures and unconfirmed hypotheses |
| [check_gallery_integrity.py](../../../examples/check_gallery_integrity.py) | [FR/EN](../../code-bilingue/examples/check_gallery_integrity.py) | Hashes before gallery output |
| [check_archive_provenance.py](../../../examples/check_archive_provenance.py) | [FR/EN](../../code-bilingue/examples/check_archive_provenance.py) | Explicit copy provenance |
| [check_archive_load_budget.py](../../../examples/check_archive_load_budget.py) | [FR/EN](../../code-bilingue/examples/check_archive_load_budget.py) | Loading estimate and refusals |
| [check_short_passage_coverage.py](../../../examples/check_short_passage_coverage.py) | [FR/EN](../../code-bilingue/examples/check_short_passage_coverage.py) | Time domain and short passages |
| [seestar_survey.py](../../../examples/seestar_survey.py) | [FR/EN](../../code-bilingue/examples/seestar_survey.py) | Selected windows and preserved states |

The eight lot C copies contain 24 bilingual docstrings. A docstring is explanatory text attached to a Python module or function.
Every original remains intact. Do not run reading copies. Their equality check parses text without executing the recipes.
Two historical questions about local noise checks and optimizer success are recorded in ROADMAP as RC-F3. Their real-data impact is unknown; no correction is applied here.

## Eight synthetic workshops to read

These eight lot D copies explain generators for the first exercises. A generator builds invented data.
Originals retain commit `ac1ee001dd4eb62f7711829313cf3c41873b2032` bytes.

| Preserved original | Reading copy | Purpose |
|---|---|---|
| [make_demo.py](../../../examples/make_demo.py) | [FR/EN](../../code-bilingue/examples/make_demo.py) | FITS shapes, duplicate and HDU |
| [make_sessions_demo.py](../../../examples/make_sessions_demo.py) | [FR/EN](../../code-bilingue/examples/make_sessions_demo.py) | Dates and configurations for sessions |
| [make_workset_demo.py](../../../examples/make_workset_demo.py) | [FR/EN](../../code-bilingue/examples/make_workset_demo.py) | Explicit selection and hashes for three files |
| [make_wcs_demo.py](../../../examples/make_wcs_demo.py) | [FR/EN](../../code-bilingue/examples/make_wcs_demo.py) | Complete or incomplete WCS declarations |
| [make_astrometry_demo.py](../../../examples/make_astrometry_demo.py) | [FR/EN](../../code-bilingue/examples/make_astrometry_demo.py) | Synthetic catalogue and nominal 0.5-arcsecond bias |
| [make_registration_demo.py](../../../examples/make_registration_demo.py) | [FR/EN](../../code-bilingue/examples/make_registration_demo.py) | Synthetic positions, rotations and copies |
| [make_gaia_frames_demo.py](../../../examples/make_gaia_frames_demo.py) | [FR/EN](../../code-bilingue/examples/make_gaia_frames_demo.py) | Gaia-shaped catalogue without downloads |
| [make_timing_demo.py](../../../examples/make_timing_demo.py) | [FR/EN](../../code-bilingue/examples/make_timing_demo.py) | Declared dates, conflicts and unknowns |

Start with the module purpose, then read units, decisions and limits.
A module is a Python file; a function gathers instructions under a name.
Workshop dates and catalogues are synthetic. No Gaia catalogue or personal FITS is needed for this reading.
The copies contain 16 bilingual docstrings. All 36 indexed pairs retain the same instructions after removing docstrings.
Do not import or execute reading copies: this check reads their text. It tests neither a child’s understanding nor a scientific method.
If a hash differs, keep the message and check the version; do not replace the reference to make the check pass.
Other examples and tests remain for later review batches. These eight copies do not make the entire project fully commented in both languages.

## Eight time and detection workshops

These lot E copies retain instructions from commit `f3f39cfd380b3713572dca3bcb1fa3e8cdff5fda`.
A generator can also call checks: read the whole function before concluding what it does.

| Preserved original | Reading copy | Purpose |
|---|---|---|
| [make_time_evidence_demo.py](../../../examples/make_time_evidence_demo.py) | [FR/EN](../../code-bilingue/examples/make_time_evidence_demo.py) | Synthetic time declarations and conflicts |
| [make_series_demo.py](../../../examples/make_series_demo.py) | [FR/EN](../../code-bilingue/examples/make_series_demo.py) | Twelve frames with field drift |
| [make_seestar_pilot_demo.py](../../../examples/make_seestar_pilot_demo.py) | [FR/EN](../../code-bilingue/examples/make_seestar_pilot_demo.py) | Synthetic pilot inventory, copies and audit |
| [make_moving_demo.py](../../../examples/make_moving_demo.py) | [FR/EN](../../code-bilingue/examples/make_moving_demo.py) | Common grid, jitter case and separate answers |
| [make_slow_motion_demo.py](../../../examples/make_slow_motion_demo.py) | [FR/EN](../../code-bilingue/examples/make_slow_motion_demo.py) | Long backgrounds, registration and baseline search |
| [make_asymmetric_slow_demo.py](../../../examples/make_asymmetric_slow_demo.py) | [FR/EN](../../code-bilingue/examples/make_asymmetric_slow_demo.py) | Irregular backgrounds and geometry checks |
| [make_detector_trace_demo.py](../../../examples/make_detector_trace_demo.py) | [FR/EN](../../code-bilingue/examples/make_detector_trace_demo.py) | Reduced planes for reading detector gates |
| [make_peak_absence_demo.py](../../../examples/make_peak_absence_demo.py) | [FR/EN](../../code-bilingue/examples/make_peak_absence_demo.py) | Reduced planes for explaining peaks |

These eight copies add 27 FR/EN docstrings. All 36 pairs are indexed; other sources remain to be reviewed.
The two slow workshops also prepare registration baselines and searches on synthetic backgrounds, preserving refusals.
Trace workshops retain reduced planes and separate native-coordinate answers. A known answer is not a detection.
Do not import or execute reading copies. The AST check reads text; it does not repeat these calculations.
Instruction fidelity establishes neither sensitivity, statistical independence nor a child’s understanding.
