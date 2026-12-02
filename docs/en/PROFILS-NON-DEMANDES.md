# Understand profiles that were not requested

[Version française](../PROFILS-NON-DEMANDES.md).

**Goal.** Tell a search that was not requested apart from a requested search that cannot run.
You will compare two calls using small computed images, without FITS files or external drives.

**Prepare.** The installed project and its `.venv` Python environment.
Follow [installation](../../INSTALL.en.md) first.
This exercise targets **0.17.0-alpha.3**, written `0.17.0a3` in Python.
The learning path targets beginners from age 10, with help to install the tools.
This aim is neither a verified school level nor an accessibility certification.

## 1. Understand the four states

A **frame** is an image acquired during an exposure.
A **window** is a group of frames examined together.
A **profile** is a particular search with its own rules.
The `point` profile searches for moving points. The `diffuse` profile searches for moving extended sources.
The `streak` profile searches for streaks: elongated shapes within one frame.

The `shift_stack` profile shifts and adds images using a small list of motions.
This separate search requires explicit activation.
The archive-search command uses the `--shift-stack` option.
In this exercise’s Python call, it becomes `enable_shift_stack=True`.

| Exact state | Simple explanation | Conclusion to avoid |
|---|---|---|
| `not_requested` | This profile was not requested. | “The software tried and failed.” |
| `unavailable` | The requested profile cannot run; read its reason. | “No object is present.” |
| `partial` | Some planned work or search domain remains incomplete; read the details. | “The whole planned search is finished.” |
| `complete` | This profile’s planned work finished within its stated domain. | “Every possible object can be detected.” |

The **domain** describes what was actually searched, with its limits.
A window and a profile may have different states.
A `partial` window can contain a `complete` streak search.
A finished profile can produce zero candidates.
A **candidate** is a proposal for review, not a confirmed discovery.

![Bilingual fictional diagram: without times, the separate profile remains not requested when disabled; when enabled, it is unavailable](../images/schema-profils-demandes.svg)

**Description without the image.** Two calls receive the same three fictional images, without declared times.
In both cases, the point and diffuse searches are unavailable.
The streak search can finish because it does not require tracking between frames.
Without activation, `shift_stack` stays `not_requested`.
With activation, `shift_stack` becomes `unavailable`, with a reason about times.
The drawing explains states; it shows no observation.

## 2. Understand the correction

Some checks stop processing before searches between frames.
For example, times may be missing or **registration** may be refused.
Registration places images in a common coordinate system using stars.

Before this correction, these early returns could report `shift_stack: unavailable`, even without a request.
The correction retains `not_requested` when no request was made in these branches.
If the search is requested, it stays `unavailable` and retains the refusal reason.
The point and diffuse profiles retain their refusals.

The correction concerns the reported state.
It changes no threshold, detection calculation, historical model or earlier candidate.
It adds no object to images and turns no refusal into a pass.

## 3. Create an exercise without photos

Open PowerShell in the project folder, which contains `pyproject.toml` and `src`.
Run the four blocks in the same PowerShell window.
A **variable** stores a value, such as a folder path.
A **JSON** file is structured text that a program and a person can read.

Create a new local folder without earlier results.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$exercise = Join-Path $projectRoot 'local\atelier-profils-01'
New-Item -ItemType Directory -Path $exercise -ErrorAction Stop
$script = Join-Path $exercise 'exercise.py'
```

**Expected result.** The `local\atelier-profils-01` folder appears.
If it already exists, choose `atelier-profils-02` in this first block, then start again from that block.
Do not delete earlier results.
If `.venv` is missing, finish installation before continuing.

Create the exercise program.
The first `@'` line opens PowerShell text; the `'@` line closes it.
Copy the whole block, including those two lines.

```powershell
@'
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Comparer deux demandes sur des tableaux fictifs, sans observation.
EN: Compare two requests on fictional arrays, without observations.
"""
from pathlib import Path
import json
import numpy as np
import gar
from gar.archive_processing import process_window

if gar.__version__ != "0.17.0a3":
    raise RuntimeError("Expected project version 0.17.0a3")

# FR : La graine fixe reproduit les nombres ; aucune horloge réelle n’est fournie.
# EN: The fixed seed reproduces numbers; no real observation clock is supplied.
rng = np.random.default_rng(20261202)
images = [1000.0 + rng.normal(0.0, 2.0, (64, 64)) for _ in range(3)]
frame_ids = ["demo-0", "demo-1", "demo-2"]
results = {}
for requested, name in [(False, "disabled"), (True, "enabled")]:
    result = process_window(images, None, frame_ids,
                            enable_shift_stack=requested)
    states = {key: value["status"]
              for key, value in result["diagnostics"].items()}
    expected = {"streak": "complete", "point": "unavailable",
                "diffuse": "unavailable",
                "shift_stack": "unavailable" if requested else "not_requested"}
    if (states != expected or result["status"] != "partial"
            or result["candidates"] or result["frames_models"]):
        raise RuntimeError(f"Unexpected fictional result: {name}: {states}")
    results[name] = result

for name, result in results.items():
    destination = Path(__file__).resolve().parent / f"{name}.json"
    # FR : Le mode x conserve tout résultat existant. EN: Mode x preserves existing results.
    with destination.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, ensure_ascii=False, allow_nan=False)
    print(name, result["status"], len(result["candidates"]))
'@ | Set-Content -LiteralPath $script -Encoding utf8
```

**What the program prepares.** It creates three arrays with 64 rows and 64 columns.
An **array** stores numbers; each number acts as one pixel here.
The background is about 1000 numerical units. Small computed noise varies around this background.
These are neither sensor measurements nor calibrated brightness values.
The `20261202` seed fixes the draw to repeat this example in the intended environment.
No star, streak or trajectory is added.

The `None` argument means “no times supplied”.
The program calls the same function twice on the same arrays.
It only enables the separate profile in the second call.
It does not reach registration fitting because usable times are missing.
The streak search still runs on these fictional arrays.
This exercise therefore performs a small calculation; it does more than read old states.

The program checks the expected results before writing two JSON reports.
It refuses to replace an existing JSON file.
If its expected version is missing, return to the project version intended for this exercise.
Do not remove this check to make an earlier version pass.

## 4. Run, then read

Run the program and display its exit code.
An **exit code** is a number showing whether the program finished normally.

```powershell
& $python $script
$LASTEXITCODE
```

**Expected result.** The lines show `disabled partial 0`, then `enabled partial 0`.
The last displayed number is exit code `0`.
The names mean “disabled” and “enabled”.
Each line then gives the window state and its candidate count.
This code `0` validates this exercise’s checks; it does not accept unavailable profiles.

Read the states and their reasons in both reports.

```powershell
foreach ($name in @('disabled', 'enabled')) {
    $path = Join-Path $exercise ($name + '.json')
    $report = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
    Write-Output $name
    $report.diagnostics.PSObject.Properties | ForEach-Object {
        [pscustomobject]@{
            profile = $_.Name
            status = $_.Value.status
            reason = $_.Value.reason
        }
    } | Format-Table -Wrap -AutoSize
}
```

| Profile | `disabled.json` | `enabled.json` |
|---|---|---|
| `streak` | `complete` | `complete` |
| `point` | `unavailable` | `unavailable` |
| `diffuse` | `unavailable` | `unavailable` |
| `shift_stack` | `not_requested` | `unavailable` |

In the first report, the `shift_stack` reason asks for explicit activation.
In the second, its reason states that at least three usable declared times are required.
The point and diffuse profiles also give this time-related reason.
Application reasons may remain in French within the English guide.
An empty reason for a finished profile is not a missing result to invent.

**Small check.** Explain in your own words why both windows remain `partial`.
Answer: streaks were processed, but searches between frames lack usable times.
The separate profile was requested only in the second call.

## 5. Solve a problem without erasing evidence

| Problem | Useful action |
|---|---|
| Python or a module is missing. | Check `.venv` and return to the installation guide. |
| `Expected project version 0.17.0a3` appears. | Check the installed version and the project version being used. |
| `Unexpected fictional result` appears. | Keep the message; check the version and report the difference to the maintainer. |
| A JSON file already exists. | Repeat all four blocks with a new local folder. |
| The exit code is not `0`. | Read the error before reading reports; some files may be absent. |

Do not change states, reasons or parameters to obtain the expected table.
A write error may leave only one report; do not describe that as a complete exercise.

## 6. Keep the limits and earlier reports

This small example checks a branch without times, not every refused-registration situation.
Refused-registration branches need separate tests; this exercise does not replace them.
It establishes no result for a real object or Seestar image.
Zero candidates in synthetic noise do not measure the ability to recover a moving object.
Clock, astrometry and scientific confirmation rules remain separate.

Do not rewrite earlier reports to change `unavailable` into `not_requested`.
A **resume** reuses results whose inputs, parameters and sources match.
The correction changes sources: an earlier resume signature may therefore be refused.
Keep earlier reports with their code and evidence; use a new output for the corrected version.

Read [the pilot report guide](LIRE-BILAN-PILOTE.md), [registration refusals](DIAGNOSTIC-RECALAGE-ARCHIVES.md)
and [the main tutorial, in French](../TUTORIEL.md).
