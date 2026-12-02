# Add FR/EN explanations to code

[Version française](../REVUE-CODE-BILINGUE.md).

**Goal.** Understand the added explanations and checks protecting calculations.
This stage uses public sources and fictional tests. It analyses no new observations.
The [bilingual glossary](BILINGUISME.md) and [writing guide](../REDACTION-ACCESSIBLE.md) remain project references.
The educational aim from age 10 guides explanations; no school level or child-user test is certified.

## 1. Distinguish text and instructions

An **instruction** asks Python to perform an action, such as calculating a number.
A **comment** starts with `#` and explains code.
A **docstring** is text at the beginning of a module, class or function.
Python and other tools can display it.

```python
def double(nombre):
    """FR : Doubler un nombre. EN: Double a number."""
    # FR : Conserver la multiplication originale.
    # EN: Keep the original multiplication.
    return 2 * nombre
```

**Read the example.** The calculation is `2 * nombre`. Both languages describe the same action.
This fictional example is neither a new detector nor a scientific test.
Useful explanations also describe units, assumptions and possible errors where relevant.

![Bilingual fictional diagram: matching instructions after comparison, but a different hash and earlier checkpoints to preserve](../images/schema-revue-code-bilingue.svg)

**Description without the image.** Sources are saved before work.
After comments are added, instructions are compared and explanations reviewed.
The file hash changes despite preserved instructions.
The registry fix and version are checked separately as intentional changes.
This drawing is neither a screenshot nor an observation.

## 2. Preserve structural evidence

An **AST** is the instruction tree recognised by Python's parser.
It allows instruction comparison despite different comments or formatting.
This work package removes only docstrings for comparison.
It retains imports, conditions, calls, constants, displayed messages and operation order.

| Change | Check |
|---|---|
| Comments and docstrings only | Equal ASTs after removing docstrings, followed by FR/EN review. |
| Package version | Declared change in VERSION, pyproject.toml and gar.__version__. |
| Registry validation | Failing tests before correction, passing afterward; checked separately. |

Equal ASTs do not prove every observable behavior identical.
`__doc__`, help built from docstrings and hashes can change.
Tests and review supplement comparison. They cannot certify astronomical performance.
The [structural work-package record](../i18n/review-code-lot1.json) lists files and hashes without observation data.

## 3. Find explanations in the project

| Family | What explanations clarify |
|---|---|
| Inventory and copies | Byte reads, headers, explicit selection, hashes and preserved originals. |
| Times and WCS | Declarations, units, unknowns, numerical checks and no implied qualification. |
| Registration and stars | Native coordinates, transformations, reserved stars, residuals and limits. |
| Moving-object search | Detection, track hypotheses, speed domain, caps and frozen criteria. |
| Reports and gallery | Retained measurements, display contrast, coordinates, escaping and deferred media. |
| CLI and helpers | Command selection, rejected inputs, byte budgets and exact provenance. |

Displayed strings remain unchanged in the comments-only work.
Translating the whole interface and older tutorials remains separate.
Examples and tests also need progressive explanations; this delivery does not declare all reviewed.

### Four engines preserved byte for byte

Some recipes check the bytes of `registration.py`, `moving.py`, `moving_reports.py` and `slow_moving.py`.
The first suite rejected their new hashes despite identical instructions.
Originals are therefore preserved exactly; recipe hashes are not replaced.
Their [bilingual reading copies](code-bilingue/README.md) explain the code without being imported by the application.
Do not execute these copies or overwrite originals with them. The index preserves correspondence evidence.
Other assigned files receive explanations directly, with structural comparison.

## 4. Understand the registry fix

The **private registry** is JSON naming additional roots chosen by the maintainer.
The previous version assumed this JSON was an object.
A list such as `[]` or a `null` value could cause an uncontrolled Python exception.

Prerelease `0.17.0-alpha.2` requires an object and a list of nonempty paths.
It accepts UTF-8 with or without a **BOM**, an encoding marker at the beginning of some files.
A list containing an invalid entry is rejected entirely.
Existing destinations and relative-path resolution are preserved; no user registry is rewritten.
Prefer explicit absolute paths to avoid interpretation relative to the current directory.

## 5. Reproduce the error in an isolated exercise

First follow [installation](../../INSTALL.md) for this prerelease.
Open PowerShell in the project's main folder:

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
& $python -m gar --version
```

**Expected result.** `0.17.0a2` or `0.17.0a3` for this exercise. Both prereleases retain the registry fix. Update first if an older version appears.
Displaying the version opens no observation.

Create a new exercise folder. Its small fictional registry does not replace the project's registry:

```powershell
$exercise = Join-Path $projectRoot 'local\atelier-registre-01'
New-Item -ItemType Directory -Path (Join-Path $exercise 'local') -ErrorAction Stop
$fakeRegistry = Join-Path $exercise 'local\private-workspaces.json'
'[]' | Set-Content -LiteralPath $fakeRegistry -Encoding utf8
$extra = Join-Path $exercise 'extra'
```

If the folder exists, choose `atelier-registre-02`. Preserve previous results.
The empty list deliberately has the wrong type: the registry requires a JSON object.

```powershell
Push-Location -LiteralPath $exercise
try {
    & $python -m gar archive-gallery (Join-Path $extra 'survey.json') --output (Join-Path $extra 'gallery') --local-root $extra
    $LASTEXITCODE
} finally {
    Pop-Location
}
```

**Expected result.** A message says the registry must be a JSON object. Exit code is `1`.
There is no uncontrolled Python traceback. Rejection happens before reading the nonexistent report.
No FITS or observation file is required for this exercise.

A correctly shaped object looks like:

```json
{"private_workspace_roots": ["D:/dossier-prive-dedie"]}
```

This format example creates no folder and grants no new permission.
The exercise stops at the expected rejection; never replace the real registry merely to obtain success.

## 6. Preserve earlier checkpoints

`0.17.0-alpha.2` and `0.17.0a2` denote the same prerelease.
Earlier `alpha.1` and its commits remain available in Git.
Sources in `src/gar/` contribute to survey resume signatures.
A changed comment can therefore reject resume despite preserved calculations.

For earlier runs, preserve exact code, copies and results.
For the new version, choose fresh output rather than editing a checkpoint.
Never replace old report hashes.
Historical calculations and criteria are preserved; this delivery announces no new moving-object recovery.

## 7. Verified outcome for this batch

From clean commit `67ad1d1`, 1 079 tests pass in 349.85 s. Four warnings come from deliberately truncated fictional FITS rejection tests.
The offline installed package and the three PowerShell blocks above were checked in a new exercise folder.
The 35 packaged Python sources match the verified sources; the four reading copies stay outside the runtime package.
Three internal reviews cover code preservation, the registry and the two-language guide. They are not independent scientific validation or a child comprehension test.
Examples, tests and complete interface translation remain future work.

## 8. Read eight recipes without changing them

A **recipe** is a program linking several steps. The [reading-copy table](code-bilingue/README.md) connects each preserved original with its annotated copy.
This second batch covers preparation, a pilot, a synthetic workshop and the targeted satellite reproduction.
It preserves all executed Python sources. The earlier inventory and first review retain their own commits and counts.

![Bilingual explanatory diagram: preserve an original, read its annotations, then compare instructions without importing the copy](../images/schema-recettes-commentees.svg)

**Description without the image.** The original keeps its instructions and hash. A second file explains its purpose, inputs, units, checks and limits.
A test reads both as Python text. It never imports or executes the annotated copy.
The drawing contains no observation or screenshot.

1. Open the table and select a recipe to understand.
2. Open its original and reading copy side by side in your editor or GitHub.
3. Find the module explanation, then one function.
4. Read its French and English explanations before following its branches.
5. Use the existing recipe guide for any authorised execution; the reading copy is not a launcher.

**Small check.** In `reproduce_series34.py`, find the `phase` choices.
Which branch calls `prepare`? Answer: the branch where `args.phase` equals `prepare`.
This is a reading exercise; do not run the copy or download references for it.
The original recipe keeps its separate data and download conditions.

To check fidelity from the project root after installation:

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Expected result.** 36 pairs pass: four engines and 32 examples. This checks hashes and instructions after removing docstrings for comparison.
If a pair fails, preserve the message and check the repository commit. Do not change hashes to hide the difference.
A hash is a code computed from file bytes. AST is Python's parsed instruction structure; it is explained earlier in this guide.
The index records each new recipe's source commit, separate from the first four engines' initial baseline.
This evidence checks written code fidelity. It does not establish scientific correctness, complete English-interface coverage or reader comprehension.

## Observe historical measurement robustness

The [RC-F3/R29-L1 diagnostic](ROBUSTESSE-MESURE-LIGNE.md) isolates only `line_fit`, after byte and AST checks.
Four synthetic arrays stay fixed. Noise, optimizer status, coordinates, signals and serialization are observed separately.
Here the zero and `NaN` cases have finite coordinates but non-finite signals refused by historical strict writing.
The finite controlled return with `success=False` does not run Powell; it does not demonstrate an actual optimizer failure.
The twenty earlier copies remain intact. New explanations and tests are also FR/EN; no historical recipe or real measurement changed.

## Check public frames with the same function

The [L2 pathway](CONTROLE-MESURES-PUBLIEES.md) explains checking the four previously chosen lines in authorised public copies.
Their points are preserved, including outside the frame. Tests stay synthetic and new real values stay local.
Astropy reading, the L1 factory and the historical function are checked; no engine or threshold is modified.
Successful optimisation confirms neither object, identity, clock nor scientific quality.

## Read the small starting workshops

Eight new FR/EN copies explain how to build examples for inventory, sessions, work copies, WCS, astrometry, registration, Gaia comparison and dates.
The [copy table](code-bilingue/README.md) links their originals. Comments distinguish invented numbers, construction choices and limits.
[Chapter 61](TUTORIEL.md#61-understand-the-rules-and-read-a-synthetic-workshop) guides reading two workshops and checking all 28 pairs.
Copies are neither application modules nor launchers. Their fidelity is checked as Python text, without execution.
Other examples and tests will continue through staged reviews; no claim of exhaustive commenting or scientific validity is made.

## Distinguish construction from analysis in workshops

Eight additional copies explain synthetic time evidence, series, pilot, moving targets, slow backgrounds and detector traces.
Units, declared times and construction answers are described with their limits. Some slow-background generators also call registration/search preparation: their copies must not be run for a simple reading exercise.
The [36-pair table](code-bilingue/README.md) and [chapter 62](TUTORIEL.md#62-read-a-detection-trial-and-check-its-limits) link comments, guides and fidelity checking.
Earlier engines, examples, tests and 28 previous copies remain intact. Any question found keeps a separate task before correction.
