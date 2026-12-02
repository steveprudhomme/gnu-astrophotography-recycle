# Read a report without overstating it

[Version française](../LIRE-BILAN-PILOTE.md).

**Goal.** Distinguish a finished run, a processed frame and an unavailable search.
This guide uses only a fictional example. Real pilot reports and images remain private.
It follows the project's [writing rules](../REDACTION-ACCESSIBLE.md), without claiming child-user testing or certification.

A **report** describes what the program did and what it could not do.
A **profile** is a search method with frozen rules.
A **window** groups a few frames examined together.
**Registration** places stars from several frames in a common reference system.
A **refusal** preserves the reason a search was impossible or outside its limits.

## 1. Read three levels

![Bilingual fictional diagram: eight accounted records, three analysed, three partial, one missing copy and one unsupported stack; zero proposals cannot establish an empty sky](../images/schema-lecture-bilan.svg)

**Description without the image.** The register accounts for eight records.
A, B and C form one session of three analysed frames.
D, E and F form another session of three partial frames: streaks were examined, but registration was refused.
G has no available copy. H is a stack outside this individual-frame domain.
Zero candidates can accompany this incomplete report. The diagram is neither a photograph nor a screenshot.

| Level | Question |
|---|---|
| Run | Did execution finish, stop or encounter an error? |
| Inputs | Is every record analysed, partial, unavailable or unsupported? |
| Profiles | Which searches actually finished for each frame? |

`status: complete` means execution finished its traversal.
`all_inventory_records_accounted_for: true` means every record has a state.
Neither implies `archive_fully_analysed: true`.
Even a complete analysis remains limited to configured hypotheses.

## 2. Create a small report to read

Open PowerShell in the project folder. This exercise opens no FITS files.
The JSON below is an **abbreviated fictional excerpt**, not a complete report to import into a gallery.
**JSON** is a text format that organises values under names.
Choose a new folder:

```powershell
$exercise = Join-Path (Get-Location).Path 'local\lecture-bilan-01'
New-Item -ItemType Directory -Path $exercise -ErrorAction Stop
@'
{
  "status": "complete",
  "summary": {
    "inventory_records": 8,
    "inventory_states": {"analysed": 3, "partial": 3, "unavailable": 1, "unsupported": 1},
    "all_inventory_records_accounted_for": true,
    "archive_fully_analysed": false,
    "candidate_count": 0,
    "profile_frame_states": {
      "point": {"complete": 3, "unavailable": 3},
      "diffuse": {"complete": 3, "unavailable": 3},
      "streak": {"complete": 6}
    }
  }
}
'@ | Set-Content -LiteralPath (Join-Path $exercise 'bilan-fictif.json') -Encoding utf8
```

**Expected result.** The folder contains a JSON text file. This exercise generates neither candidates nor media.
If the folder exists, choose `lecture-bilan-02`. Preserve previous results.

```powershell
$check = Get-Content -LiteralPath (Join-Path $exercise 'bilan-fictif.json') -Raw | ConvertFrom-Json
$check.status
$check.summary.inventory_states
$check.summary.archive_fully_analysed
$check.summary.profile_frame_states
```

**Small check.** The four state counts sum to `8`.
`False` means the selected archive was not fully analysed.
The streak search covers six frames; point and diffuse searches fully cover three.
G and H do not become frames without moving objects: they were not analysed in this domain.

## 3. Read an actual local report

After an authorised run, replace only this example path:

```powershell
$surveyPath = '.\local\mon-essai\survey.json'
$survey = Get-Content -LiteralPath $surveyPath -Raw | ConvertFrom-Json
$survey.summary
$survey.windows | Select-Object window_id, status, error
$survey.summary.profile_frame_states
```

If the file is missing, check the run output and log.
An interruption can leave a checkpoint without a final report. Do not announce a complete analysis then.
`windows/*.json` retains detailed diagnostics and refusals for each window.
`diagnostics.point.reason` can explain failed registration; read other profiles' reasons similarly.
`error` may be empty for a partial window: also read its diagnostics.

A disabled profile must not be counted as tried.
Read recorded options and the selected processor before interpreting `unavailable`.
Some refusal branches also mention the disabled collective profile; this does not mean it ran.
Existing results are preserved; this presentation ambiguity requires separate review.

## 4. Understand zero or many proposals

A **candidate** is a proposal requiring review, not an identified object.
`candidate_count` counts cards after grouping.
`candidate_occurrences` counts proposals before grouping across windows.
One signal can appear in several overlapping windows.
Neither these counts nor an internal score is a discovery probability.

Zero candidates can mean no signal passed the rules that were tried.
It can also accompany an unavailable point search, missing copy or short passage.
The [short-passage guide](PASSAGES-COURTS.md) explains configured search coverage versus sensitivity.
A comet named in `OBJECT` is not automatically recovered by the program.

Failed registration prevents some position associations across frames here.
Searching for a streak within one frame can still finish without that registration.
Do not lower thresholds to turn failure into success.
Preserve the result, diagnose its cause and publish a new plan before changing anything.

## 5. Read the gallery and resource measurements

A gallery can be created even when no candidate is proposed.
It must explain the result's limited scope. No candidate GIF is invented.
When cards exist, inspect the static sheet first, then the animation if useful.
Check declared times, native positions, reasons, profiles and hashes.
Pixel coordinates alone cannot identify a celestial object.

**Resident memory** is the part of a process held in physical memory.
A **process** is a running program.
It differs from a preventive loading estimate and the computer's total memory.
On Windows, a Python launcher can create a separate interpreter process.
Measuring only the small launcher does not measure the computation.
Monitoring must identify the real process before computation and preserve its method and limitations.

Sampled monitoring limits are not operating-system-enforced caps.
Python network or source-access guards supplement application confinement; they are not an exhaustive system firewall.
A stopped run must preserve its reason and saved results rather than becoming a claimed success.

## 6. Decide what comes next

For a partial set, first examine refusals preventing the intended profile.
Do not generalise an unavailable search to the whole archive or all moving objects.
A local subset is not a complete session merely because every copy is verified.
Unavailable frames remain missing coverage to document.

The [survey contract](CONTRAT-FOUILLE-ARCHIVES.md) defines inputs, outputs and exit codes.
The [preparation guide](PREPARER-PILOTE-LOCAL.md) explains checks before a run.
Milestone T1 still requires its coverage and natural positive control, or explicitly documented recovery failure.
This reading guide announces neither discovery nor scientific qualification.
