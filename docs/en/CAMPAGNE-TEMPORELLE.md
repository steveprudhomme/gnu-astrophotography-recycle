# Operational worksheet for a future timing campaign

[Version française](../CAMPAGNE-TEMPORELLE.md).

**Status: preparation not executed.** Software dossier 0.9 has already collected declarations from local copies.
This worksheet lets you record the next stage: configuration, available resources, criteria, schedule and logs.
It adds neither an acquisition command nor automatic validation. Preparing documents needs no USB or telescope access.

![Conceptual diagram of preparation, review before testing and a separate archive decision](../images/fiche-campagne-temps.png)

*Diagram of a future procedure, without a screenshot, acquisition or real measurement. [SVG version](../images/fiche-campagne-temps.svg).*

## 1. Choose a configuration and describe its use

Enter the device model and private identity, verified firmware/application versions, acquisition mode and durations actually supported.
Keep supporting evidence and its date. PROGRAM/CREATOR values from an old header do not replace this confirmation.
Any information not supplied remains **to be confirmed**, without assuming equipment is available or absent.

Define the measurand and tolerance before measuring.
State whether tolerance concerns an offset bound, standard uncertainty or expanded uncertainty with coverage; these quantities are not interchangeable.
The intended session duration, configurations and scientific use must be explicit. This batch adds no universal threshold.

## 2. Describe the independent resources available

Identify the reference and evidence of its independence, traceability and uncertainty.
Describe how the physical transition's time will be recorded and connected to exposure.
A software command or displayed time does not replace this characterization.
No commercial-model choice, purchase or already validated setup is assumed.

If these elements are unknown, the worksheet remains a draft to complete.
Documents can be prepared; the real trial cannot be presented as defined or ready to qualify a clock.
The [detailed protocol](PROTOCOLE-QUALIFICATION-TEMPS.md) explains experimental questions still to resolve.

## 3. Copy five templates into a new local folder

From PowerShell at the project root:

```powershell
$campaignFolder = Join-Path $PWD 'local\ma-campagne-temps-01'
if (Test-Path -LiteralPath $campaignFolder) { throw 'Choisir un nouveau dossier local.' }
New-Item -ItemType Directory -Path $campaignFolder -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath 'examples\timing-campaign\configuration.example.json' -Destination (Join-Path $campaignFolder 'configuration.json') -ErrorAction Stop
Copy-Item -LiteralPath 'examples\timing-campaign\planned-runs.example.csv' -Destination (Join-Path $campaignFolder 'planned-runs.csv') -ErrorAction Stop
Copy-Item -LiteralPath 'examples\timing-campaign\measurement-log.blank.csv' -Destination (Join-Path $campaignFolder 'measurement-log.csv') -ErrorAction Stop
Copy-Item -LiteralPath 'examples\timing-campaign\uncertainty-budget.blank.csv' -Destination (Join-Path $campaignFolder 'uncertainty-budget.csv') -ErrorAction Stop
Copy-Item -LiteralPath 'examples\timing-campaign\review.blank.md' -Destination (Join-Path $campaignFolder 'review.md') -ErrorAction Stop
```

This example's fixed path stays within `local/`. Keep that boundary, without a link/junction to another medium.
Do not move observations to fill in templates. Public templates are blank or proposed; completed copies become private.
No command above contacts a device or reads a FITS file.

| File | Work to do | What it does not demonstrate |
|---|---|---|
| `configuration.json` | Configuration, use, reference, method, criteria and historical scope | Reference availability or firmware validity while fields remain unfilled |
| `planned-runs.csv` | Three proposed blocks, 10 repetitions per block, durations and positions to fix | Completed acquisitions; 3×10 is a project proposal, not a standard |
| `measurement-log.csv` | Log initially without measurement rows, to fill after real observations | Existing measurements or an already validated timing association |
| `uncertainty-budget.csv` | Contributions to characterize, values/units/types/coverage and dependencies | A calculated budget; values are blank and contributions need adapting |
| `review.md` | Review before testing, then review of results and applicability | Automatic authorization, a certificate or a status change in `gar` |

Evidence paths are relative to the local folder.
Keep raw dates/time scales in the log; later conversion will need an explicit model.
A rejected row retains its identifier, reason and reference evidence.
Blanks mean **unknown/unfilled**, never zero or zero uncertainty.
Budget contributions are not added automatically; covariances must be examined.

## 4. Freeze criteria and review before testing

Adapt blocks, repetitions, session duration and configurations to the intended use, then fix exclusions and acceptance criteria.
The proposal of 30 repetitions distributed across start/middle/end guarantees neither statistical power nor particular accuracy.
Document departures from this proposal and their reasons before acquisition.

Archive a frozen version of the plan and criteria, its hash, responsible person and review date before testing.
Any later change remains a new revision with justification. Do not silently replace criteria after reading results.
A completed worksheet or ticked boxes are declarations to review, not performance evidence.

## 5. Plan two different decisions

A future campaign may justify use bounded to the tested configuration and period, after reviewing data and uncertainties.
Its connection to older archives must be demonstrated separately.
Without applicable contemporary evidence, those archives remain temporally unqualified, even after a favourable new trial.

This preparation performs no measurement and does not read templates as evidence.
Template fields `measurement_performed`, `time_validated`, `historical_time_validated` and `scientific_time_export_allowed` remain false.
Manually editing them changes neither a software decision nor the instrument's reality.

Method references and limits: [timing protocol](PROTOCOLE-QUALIFICATION-TEMPS.md), [evidence contract](CONTRAT-PREUVES-TEMPS.md), [data policy (French)](../DONNEES.md).
The templates and proposed blocks are project preparation decisions, without instrumental certification.
