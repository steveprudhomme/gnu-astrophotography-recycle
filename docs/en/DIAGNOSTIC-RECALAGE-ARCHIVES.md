# Understand why registration is refused

[Version française](../DIAGNOSTIC-RECALAGE-ARCHIVES.md).

**Goal.** Review recorded checks without finding a different registration.
This guide uses invented numbers only. It opens no FITS files and searches for no objects.
New observation diagnostics remain private.
The [writing rules (French)](../REDACTION-ACCESSIBLE.md) and [glossary](BILINGUISME.md) apply.
The educational aim from age 10 is neither a certified school level nor a trial conducted with children.

## 1. Learn the words with a grid

A **frame** is an individual image. The **reference** is the frame chosen for position comparisons.
**Registration** describes a rotation and shift that place stars in a shared coordinate system.
A **model** retains this transformation and its checks.

**Fitting stars** are used to calculate the model.
**Held-out check stars** are set aside before fitting.
They check the result without tuning the model to make them match better.
This separation is not an independent scientific study.

A **cell** is one box in the 3 × 3 grid dividing the image into nine regions.
A cell is counted here when it contains an associated check star.
A **quadrant** is one of the image's four quarters.
The nine cells and four quadrants divide the image differently.
They help check that the check stars do not all remain in one small corner.

A **residual** is the distance between a star's transformed position and its matched position in the reference.
Here it uses **native pixels**, the original image cells before reduction for some calculations.
A measured centre can lie between cells, so a distance can be smaller than one pixel.
A small relative distance does not prove an accurate sky position.

The **median** is the central value of the sorted distances.
**P95** is their 95th percentile: about 95% of distances fall below it.
It is neither the maximum distance nor a probability that registration succeeded.

A **gate** compares a value against a fixed limit.

![Entirely fictional bilingual example: five gates pass; five occupied cells out of nine fail coverage because six are required](../images/schema-portes-recalage.svg)

**Description without the image.** The invented model has 25 fitting stars and 12 check stars.
Its median is 0.40 native pixel and its P95 is 0.90.
Four quadrants are covered, but only five of nine cells. At least six are required.
The cell gate fails. The other five gates pass.
The drawing's X marks represent occupied cells, not measured stars or a photograph.

## 2. Read the six preserved gates

A **refusal** retains why the model does not pass these checks.
The diagnostic uses `CRITERIA` values from `src/gar/registration.py`.
It does not lower them to make a result pass.

| Gate | Frozen rule | Fictional value | Reading |
|---|---|---|---|
| Matched fitting stars | At least 20 | 25 | Pass |
| Matched check stars | At least 10 | 12 | Pass |
| Median check residual | At most 0.75 native pixel | 0.40 | Pass |
| P95 check residual | At most 1.5 native pixels | 0.90 | Pass |
| Cells occupied by checks | At least 6 of 9 | 5 | Fail |
| Quadrants occupied by checks | Exactly 4 of 4 | 4 | Pass |

Bounds are inclusive: 20, 10, 0.75, 1.5, 6 and 4 pass their respective gates.
All gates must pass to reconstruct a strict pass.
Missing data remain unknown. Invalid values are not replaced with zero.

The `units: native_pixels` field declares the residual unit.
Without a usable unit, distance gates remain unknown or malformed.
The diagnostic does not convert reduced pixels to native pixels.

The report also compares declared historical hashes for `registration.py` and `archive_processing.py` with the sources read. A declared mismatch makes the diagnostic partial. Missing historical hashes stay explicitly unknown: the fictional exercise can finish without proving historical source equivalence.

The reference frame is handled separately.
Its identity transformation establishes a reference; it is not an independent calibration or six passed checks.

## 3. Prepare an exercise without images

First follow the project's [installation](../../INSTALL.en.md), including its Python environment.
Open PowerShell in the repository's main folder.
Choose a new folder:

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$exercise = Join-Path $projectRoot 'local\atelier-recalage-diagnostic-01'
New-Item -ItemType Directory -Path $exercise -ErrorAction Stop
$windowPath = Join-Path $exercise 'window.json'
$surveyPath = Join-Path $exercise 'survey.json'
$output = Join-Path $exercise 'diagnostic'
```

**If the folder already exists.** Choose `atelier-recalage-diagnostic-02` and preserve the earlier one.
The exercise creates small JSON files only. Observation positions, dates and files are not needed.

The following window file describes three fictional models.
`f0` is the reference. `f1` fails only cell coverage. `f2` has six cells and passes all six gates.
These JSON files are learning inputs for this diagnostic, not an image workset to rerun or import into a gallery.

```powershell
@'
{
  "window_id": "W-demo",
  "session_id": "S-demo",
  "frame_ids": ["f0", "f1", "f2"],
  "status": "partial",
  "candidates": [],
  "diagnostics": {
    "point": {"status": "unavailable", "reason": "Synthetic registration refusal"}
  },
  "load_preflight": {"status": "accepted"},
  "elapsed_seconds": 0,
  "frames_models": {
    "f0": {"reference_identity": true, "model_usable": true, "units": "native_pixels"},
    "f1": {
      "units": "native_pixels",
      "strict_criteria_passed": false,
      "model_usable": false,
      "metrics": {
        "training": {"matches": 25},
        "control": {
          "matches": 12,
          "median_pixels": 0.4,
          "p95_pixels": 0.9,
          "grid_cells_occupied": 5,
          "quadrants_occupied": 4
        }
      }
    },
    "f2": {
      "units": "native_pixels",
      "strict_criteria_passed": true,
      "model_usable": true,
      "metrics": {
        "training": {"matches": 25},
        "control": {
          "matches": 12,
          "median_pixels": 0.4,
          "p95_pixels": 0.9,
          "grid_cells_occupied": 6,
          "quadrants_occupied": 4
        }
      }
    }
  }
}
'@ | Set-Content -LiteralPath $windowPath -Encoding utf8
$survey = [ordered]@{
    windows = @([ordered]@{
        window_id = 'W-demo'
        session_id = 'S-demo'
        frame_ids = @('f0', 'f1', 'f2')
        result_path = $windowPath
        status = 'partial'
    })
}
$survey | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $surveyPath -Encoding utf8
```

**Expected result.** `survey.json` names exactly the `window.json` file in this same private folder.
The English text in `reason` is a fictional label preserved in both versions of the guide.
Do not replace these paths with paths to an observation storage device.

## 4. Repeat the comparisons, not the registration

```powershell
& $python .\examples\diagnose_archive_registration.py $surveyPath --output $output
$LASTEXITCODE
```

The first argument is the JSON path, not the literal word `survey`.
The default authorised root is `local/` under the current folder.
The `--local-root` option can name an explicitly authorised local root; it does not permit opening originals.

**Expected result for this exercise.** The program creates `diagnostic/diagnostic.json` and returns code `0`.
Zero means the review is complete. It does not turn the refused model into an accepted model.
It announces neither new registration, detection nor scientific qualification.

```powershell
$report = Get-Content -LiteralPath (Join-Path $output 'diagnostic.json') -Raw | ConvertFrom-Json
$report | Select-Object diagnostic_complete, inputs_unchanged
$models = $report.windows[0].models
$models | Select-Object frame_id, model_state, computed_strict_criteria_passed, verdict_consistency
$refused = $models | Where-Object frame_id -eq 'f1'
$refused.gates.min_grid_cells
```

**Small check.** The first two values are `True`.
For `f1`, the recomputed strict decision is `False`. Gate `min_grid_cells` reports `fail`, with 5 observed and 6 required.
For `f2`, the recomputed strict decision is `True`.
Reference `f0` remains separate, without invented residuals.
Stored Boolean decisions are compared with the diagnostic, not corrected.

| Code | What to read |
|---|---|
| `0` | Complete diagnostic; models may still be refused. |
| `2` | Partial or inconsistent diagnostic: inspect missing data and retained contradictions. |
| `1` | Global error: read the message and correct the path or format before a new run. |

An existing output is refused. Choose a new output without deleting the earlier one.
Corrupted JSON, a path outside the root or an unreadable file does not prove a bad image.
Do not alter metrics or hashes to make a refusal disappear.

## 5. Understand what the report can establish

The diagnostic repeats the six gate comparisons using retained numbers.
It does not recalculate stars, associations, rotation, translation or candidates.
A failed gate explains a numerical decision. It does not automatically explain its physical cause.
An unknown gate identifies missing evidence, not an invented pass or failure.
A contradictory stored verdict remains visible for separate software review.

In the pilot, one refused model can prevent point and diffuse searches for the entire window.
This does not mean every frame in that window is bad.
Images may still serve other uses, such as streak searches, under their own rules.
Accepted model `f2` therefore does not make our entire fictional window acceptable.

Headers, the clock, absolute sky geometry and sensitivity to real objects remain separate questions.
For a real run, use only already authorised local reports and preserve their hashes.
Names, dates, coordinates and new real diagnostics stay in `local/`, outside publication.

Also read [the pilot report guide](LIRE-BILAN-PILOTE.md), [survey contract](CONTRAT-FOUILLE-ARCHIVES.md) and [general tutorial (French)](../TUTORIEL.md).
This work package changes no threshold or engine. A new search or method change requires its own plan.
