# Prepare a small test using local copies

[Version française](../PREPARER-PILOTE-LOCAL.md).

**Goal.** Check copies and resources before a new search.
A **pilot** is a limited test before a larger analysis.
This experimental recipe prepares inputs. It searches for no objects.
The first exercise uses only fictional images from the C5 workshop.

You need Windows, PowerShell and the [installed project](../../INSTALL.md).
Run commands from the main project folder. Beginners can ask for help with installation.
The [writing rules](../REDACTION-ACCESSIBLE.md) aim to explain from age ten, without claiming certified reading levels or child-user testing.

## 1. Understand the checks

A **hash** is a code calculated from a file's contents.
A **manifest** lists copies and their hashes.
A **FITS header** stores information before the pixels.
Checking a hash reads all bytes in small chunks. It does not decode the image into a pixel array.

The recipe first names an existing local report and records its hash.
It selects a complete session with its exact ordered frame list.
Each frame points to a specific copy-manifest entry.
The program checks that entry, the exact local copy path and its hash.
The source path remains a label; it is never opened or searched.

![Bilingual fictional example: eighteen frames produce four windows of eight; the last shares six frames with the preceding window](../images/schema-preparation-pilote.svg)

**Description without the image.** Windows use frames 1–8, 5–12, 9–16 and 11–18.
They start at indices 0, 4, 8 and 10 because the first index is zero.
The usual overlap is four frames. The last window shares six to cover the tail.
This is the existing rule, without a new adjustment. The diagram represents no observation.
The exercise below has twenty frames and also produces four windows; its start indices are 0, 4, 8 and 12.

## 2. Create a fictional exercise

The [survey workshop](FOUILLE-ARCHIVES.md) explains how images are generated.
Choose a new folder. The scripts refuse to erase a previous experiment.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$exercise = Join-Path $projectRoot 'local\atelier-preparation-01'
& $python .\examples\make_archive_demo.py $exercise --run --gallery-limit 1
```

**Expected result.** Two fictional sets appear. Each has twenty FITS files, a manifest and a survey report.
This search only prepares fictional data for this exercise.
For observations, use an existing report and existing copies; do not run a new survey to prepare this stage.
If the folder already exists, choose `atelier-preparation-02` and preserve the old folder.

## 3. Freeze the selection before preparation

The selection file records the report path, its hash, the session number and frame identifiers.
**Freeze** means saving choices before the test rather than replacing them according to its result.
Here we choose the first session of the fictional development set:

```powershell
$reportPath = Join-Path $exercise 'development\analysis\survey.json'
$oldReport = Get-Content -LiteralPath $reportPath -Raw | ConvertFrom-Json
$reportHash = (Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$selectionPath = Join-Path $exercise 'selection.json'
$selection = [ordered]@{
    survey_path = $reportPath
    survey_sha256 = $reportHash
    session_ordinal = 1
    frame_ids = @($oldReport.sessions[0].frame_ids)
}
$selection | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $selectionPath -Encoding utf8
```

**Expected result.** `selection.json` contains twenty identifiers in report order.
The session number starts at 1. PowerShell array indexing starts at 0.
Never replace identifiers with similar-looking filenames.

**Small check.** Count your choices:

```powershell
$selection.frame_ids.Count
```

The expected answer is `20`. The program rejects shortened, reversed or repeated lists.

## 4. Prepare without detecting

```powershell
$prepared = Join-Path $exercise 'prepared'
& $python .\examples\prepare_archive_pilot.py $selectionPath --output $prepared
$LASTEXITCODE
```

The recipe checks selected copies, interprets their headers and prepares windows.
FITS files stay in place; no additional image copies are created.
Originals are not opened. No astronomical query is sent.

| Created file | Contents |
|---|---|
| `inventory.json` | Explicit selection, using source identifiers declared by manifests. |
| `workset.json` | References to existing copies and their hashes. |
| `preparation.json` | Decision per frame, window checks, resources, integrity and limits. |

The selection does not claim to inventory all archives.
A reused copy hash does not become independent historical evidence about an original.

## 5. Read resources and refusals

One **MiB** is 1,048,576 bytes. One **GiB** is 1,073,741,824 bytes.
Policy uses the normal profile, without weak registration or collective search.
Historical engines, parameters and thresholds remain unchanged.

| Frozen check | Value and limit |
|---|---|
| Window | At most eight frames; usual overlap four, with final tail closure. |
| Estimated loading | 256 MiB budget; same model as C2. |
| Destination disk | At least 3 GiB free after a 512 MiB output provision. |
| Available memory | At least the largest estimated loading plus 1 GiB. |
| Unknown memory measurement | Passage is refused; no value is invented. |

Available-memory measurement is implemented here for Windows.
On another system it remains unknown and the recipe refuses passage.
These reserves do not measure future peak memory. They reserve no system memory.
Resources can change after preparation; check them again before the pilot.

```powershell
$check = Get-Content -LiteralPath (Join-Path $prepared 'preparation.json') -Raw | ConvertFrom-Json
$check | Select-Object selected_count, verified_count, session_count, ready_for_separate_pilot_plan
$check.windows.Count
$check.resources
```

**Expected result for this exercise.** Twenty choices and twenty verified copies, one session and four windows.
`ready_for_separate_pilot_plan` is `true` only if resources and every check pass.
`pixel_arrays_decoded` and `detector_run` remain `false`.

| Code | Useful action |
|---|---|
| `0` | Preparation ready; read the limits, then separately plan the pilot. |
| `2` | Read `decisions`, `windows`, `input_integrity` and resource checks. Preserve refusals. |
| `1` | Correct the reported configuration or path. Preserve existing output and choose a new folder. |

A late header change or unreadable copy retains a refusal in the report.
A system interruption can still prevent writing: check that `preparation.json` exists and can be read.
If a report or manifest changed, never edit its hash to bypass rejection.
Investigate the cause, then freeze a justified new selection before retrying.

## 6. Move toward a real search

Readiness only allows preparation of the next pilot plan.
It announces neither candidates, sensitivity nor a qualified clock.
Times remain declared. Pixel coordinates cannot identify a celestial object by themselves.
Read the [survey contract](CONTRAT-FOUILLE-ARCHIVES.md) before any new search.

The real R29-06 report remains private, along with its selection and observation details.
The project publishes the recipe, fictional tests and explanatory diagram.
Never publish `local/` or write files to a source device.
