# Distinguish the measurement and its recipe

[French source](../IDENTIFIANTS-HISTORIQUES-T1.md).

**Goal.** Recover original results and historical rules without rerunning calculations or opening an image.
This guide accompanies `0.17.0-alpha.38`, equivalent to package version `0.17.0a38`.
The [S34 plan](../../ROADMAP.en.md#t1-s2d-34--distinguish-measurement-key-and-recipe-identifier) fixes scope before code.
**Status: fictional reading completed; real reading stopped because free memory was insufficient.** The outcome remains partial.

This workflow targets beginners aged 10 and older with support.
This goal differs from the early-secondary reference; no school level or beginner trial is verified.
The [writing rules](REDACTION-ACCESSIBLE.md) guide both languages without a global conformity claim.

## 1. Distinguish formats and three kinds of evidence

A format describes fields expected in a document.
A schema gives the exact name of that format here.
A fictional receipt describes an exercise; a real report retains calculation results from local copies.
The reader distinguishes these documents without rewriting their content.

| Declared kind | Expected native schema | Scope |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Fictional exercise only |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Local real report, within the limits of its records |

Each kind requires its own schema; a crossed or unknown pair is refused.
Fields from the fictional receipt never become evidence of real historical execution.
The [S32 stop](RETROUVER-CALCUL-ORIGINAL-T1.md) remains retained without a fix or retry of that old reader.
The [S33 real stop](HISTORIQUES-NATIFS-T1.md) also remains retained.
This guide describes a separate reader, prepared after publication of its own plan.

### Recognize the evidence kinds

A report is a document retained by the program after its calculation.
Source is the text describing the program; reading it does not mean running it.
A notebook can record a result; a plan can describe a rule.
The plan alone does not prove which setting was used.

| Category | What the reader can state |
|---|---|
| `execution_recorded` | A value is recorded in the identified original case |
| `historical_code_rule` | A rule or default occurs in an identified historical source |
| `not_found_in_scope` | Information was not found in the documents actually examined |

A default is the setting planned when no other argument is supplied.
It does not prove which argument was actually used during calculation.
Information not found is not declared absent from every archive.
Each finding retains its reason and scope, which limits what it supports.

![Conceptual diagram: distinct measurement keys, shared recipe and selection by explicit identity](../images/identifiants-historiques-t1.svg)

**Read without the image.** The first block distinguishes two measurement keys.
The second shows a shared recipe, retained as metadata.
The third recalls the four parts of the selected identity.
The fourth retains documents and hashes; the last distinguishes the three evidence kinds.
The reader follows only declared links between documents.
Recorded evidence cites its JSON and field; a rule cites an identified source and its lines.
A missing finding retains its scope instead of becoming a favorable assumption.
The drawing shows the reading contract, not an application capture or astronomical result.

## 2. Distinguish the measurement label and the recipe

Two cakes can follow the same recipe.
Their labels distinguish the cakes; the recipe name only explains how they are prepared.
In this fictional example, `mesure-A` and `mesure-B` can share `recette-commune`.
This analogy explains identifiers; it does not represent a calculation result.

A key is the name that locates an entry in a document.
In `profiles`, the key distinguishes the measurement.
The `profile_id` field identifies its recipe; several measurements can share this recipe.
This field is metadata: information describing the result without selecting its identity.

The reader selects exactly the epoch, declared key, group and `primary` case.
It does not select a measurement with `profile_id` or by the closeness of its numbers.
If `profile_id` exists, its value must be a nonempty text string.
A space alone remains a nonempty string; it never becomes a measurement key.
The original report retains its exact bytes without normalization or rewriting.
If this field is missing, no value is invented.
A shared recipe does not remove refusal of ambiguous measurement matches.

### Follow the retained links

Lineage links a result to its parent documents.
A path identifies the file; a SHA-256 hash identifies its bytes.
A JSON pointer locates a field inside the document.
Source lines locate the rule in Python text.

The S24 protocol retains a `source_manifest.history` link with path and hash.
Recovery follows that parent report and other explicitly declared JSON links.
Epoch, label, group and `primary` case identifiers locate the references.
The reader never chooses a measurement because its numbers look close.
If multiple cases match, it refuses ambiguity instead of choosing a favorable result.

Extracted values are compared with their own original record.
Status, stopping message, parameters and counts remain those of the document.
Missing tolerances, bounds or indicators are not invented.
A later fixed-centre diagnostic does not replace the full original diagnostic.

## 3. Read the historical rule without running the engine

A snapshot is an exact copy of one file version.
The index lists authorized snapshots, their original paths and hashes.
The preparer uses only Python paths and hashes declared in lineage.
It can consult local Git objects to recover the exact bytes.
Git retains project versions here; this preparation downloads no source.
The Git search examines at most `512` local versions per declared path.
The log states what was examined; out-of-scope links are recorded without inspecting their locations.
A different current source does not silently replace the requested version.
A version not found remains reported with its reason.

The analysis reader reads snapshots as text and as a syntax structure called an AST.
It starts no historical module, Git, child process, `exec` or `eval`.
It seeks `centre_uncertainty_exceeded`, the historical refusal reason linked to centre uncertainty.
It retains rules, constants, defaults and explicit arguments present in the identified text.
An unresolved expression remains limited to what the text shows; no rule runs to complete it.
The threshold is never inferred from the four measurement values.

A recorded success or recovered rule proves neither stationarity, valid covariance nor instrumental precision.
Stationarity means zero local slope here; no gradient is calculated to establish it.
A covariance is a table of linked variations; no matrix is reconstructed or inverted.
Historical decisions, parameters and thresholds remain unchanged.

## 4. Repeat the reading on the retained fictional workshop

The [installation guide](../../INSTALL.en.md) describes the project environment.
The recorded recipe uses Python `3.13.6`, its standard library and local Git for preparation.
The Python `3.12` minimum does not replace this exact recipe; no other version is presumed compatible.
Analysis does not need Git to read the prepared index.

The [fictional S24 protocol](PREPARER-PETITS-DEPLACEMENTS-T1.md) and all its parent documents must already exist.
Retain their paths and hashes without rerunning a historical calculation command.
If a workshop is missing, follow its guide in a separate copy of its version and environment.
The new preparer and reader remain those of the current version.

The base contains the workshop on C:; by default, it is the current repository root.
`GAR_BENCHMARK_BASE` identifies this base; new outputs stay under `local/`.
For another retained C: copy, replace the `$baseAtelier` definition with its absolute path.
Choose two fresh directories without symbolic links, reparse points, USB or D:.
These links can redirect to other locations.
Reading stays limited to declared references; no disk or image directory is scanned.

Have a supporting person monitor the actual process before starting.
Commands alone do not measure all resources.
Keep at most `600` seconds, peak memory below `4` GiB and more than `1` GiB of free RAM.
Keep more than `3` GiB free on C:; GiB is a size unit.
At the first incident, retain the reason without editing or retrying the recipe to obtain success.

**Separate workflow.** This recipe uses the S34 reader without changing historical logs.
Preparation retains the S32 contract; its outputs are fresh.
The checks below describe expected outputs; the final outcome gives the results actually obtained.

1. Set the retained fictional protocol and new outputs.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/identifiants-historiques-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/identifiants-historiques-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The protocol and parents remain accessible; preparation and result directories do not yet exist.

2. Prepare the index of declared historical sources only.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**Check.** The directory contains `index.json`, available snapshots under `snapshots/` and the `preparation.json` log.
The index uses `gar-original-fit-source-index-1` and retains the protocol history link.
Each entry retains `original_path`, `sha256`, `snapshot_path`, `status` and `reason`.
An available source must match the declared hash exactly.
A source not found does not receive a different current copy.
This preparation may read local Git; it runs no historical source.

3. Read the original reports and indexed sources.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v3.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**Check.** The fresh directory contains `recovery.json` and bilingual `report.md` if reading completes.
Code `0` describes verified complete coverage, which may contain information not found.
Code `2` signals invalid, inconsistent or ambiguous evidence; retain its message.
Refusal can precede directory creation.

4. Read the retained counts.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**Check.** The schema is `gar-original-fit-evidence-recovery-v3-1`; four references are sought by their explicit identity.
Exact matches and reasons for absence remain distinct.

5. Read the evidence and its limits.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**Check.** Each finding cites its origin; recorded results, static rules and information not found remain separate.
Recovered code does not become proof of options actually used.

## 5. Troubleshoot without reconstructing evidence

| Symptom | Action and checkable result |
|---|---|
| Several measurements share a recipe | Keep their keys distinct; check explicit identity |
| `profile_id` is missing | Retain absence; do not invent a recipe |
| `profile_id` is empty or has an invalid type | Retain refusal of invalid metadata |
| Kind and schema differ | Retain refusal; do not convert the report |
| A hash differs | Retain refusal; do not replace the source |
| A historical Python file is missing | Retain the scoped non-recovery reason |
| Multiple cases match | Retain ambiguity; do not choose by numbers |
| An original field is missing | Retain absence; do not copy a later diagnostic |
| A function default exists | Read it as a static rule without automatic proof of the actual call |
| A threshold seems inferable | Recover its explicit source; do not estimate it from results |

**Small check.** A rule in a plan is not a log of what actually happened.
The [S31 outcome](AUDITER-INCERTITUDES-T1.md) retains its limits; this reading readmits no measurement.
New real reports and details stay private; only generic status may be published after authorization.
The [public journal](../../JOURNAL-CANDIDATS.md) retains its three plausible, unconfirmed and unchanged known-satellite associations.
This work creates no candidate and starts no search or new image experiment.
The command remains experimental outside `gar`; the DITA manual retains its scope.

## 6. Partial outcome of 30 December 2026

**Fictional reading completed.** The clean copy passes `63` tests; the selected reading returns code `0`.
Sources published at commit `b90c5cd` remain frozen during this reading.
The `4` cases exactly match the retained references; the `14` snapshots match the declared hashes.
A separate internal review checks this fictional result; it does not constitute independent scientific validation.

| Category | Fictional finding count | Meaning |
|---|---|---|
| `execution_recorded` | `99` | Fields retained in the exercise documents |
| `historical_code_rule` | `165` | Static rules from identified sources |
| `not_found_in_scope` | `24` | Fields not recorded in the examined original cases |

These findings are not celestial objects, additional measurements or evidence of real historical execution.
Missing fields stay missing; complete coverage does not fill absent data.
A default found in code still does not prove which argument was used.
This outcome establishes no stationarity, valid covariance or instrumental precision.

**Public real status: stopped because free memory was insufficient.** The monitor stops the process before a complete recovery report.
The required reserve remains above `1` GiB of free RAM; it is not lowered to complete the workflow.
The retained code `1` comes from the resource monitor.
Guards are checks that monitor authorized operations.
The final guard receipt is missing because the process was stopped.
The internal stages reached remain unknown; this stop does not provide a complete attestation that guards were respected.
The record cannot attribute the memory decrease to the reader alone.
No complete real recovery result is therefore announced.
The source and stopping trace remain retained without a fix or retry after selection.
New real details stay private; this guide does not reproduce them.

S32 and S33 outcomes and stops remain unchanged; the S34 workflow also retains its own stop.
Historical decisions, thresholds and results remain unchanged; no reference is readmitted or qualified.
The reading contract excludes FITS, image paths, USB and new fits.
A separate resumption must check resources before any new selected reading.
