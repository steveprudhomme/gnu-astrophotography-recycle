# Read preserved code with FR/EN explanations

[Version française](../../code-bilingue/README.md).

The first four Python files are **reading copies of frozen engines**. Sixteen additional example reading copies are listed below.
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

These copies explain units, controls, refusals and limits. All twenty source/copy pairs are checked by the same index.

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

The eight new copies contain 24 bilingual docstrings. A docstring is explanatory text attached to a Python module or function.
Every original remains intact. Do not run reading copies. Their equality check parses text without executing the recipes.
Two historical questions about local noise checks and optimizer success are recorded in ROADMAP as RC-F3. Their real-data impact is unknown; no correction is applied here.
