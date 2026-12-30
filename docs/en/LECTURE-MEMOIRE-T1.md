# Read documents with less memory

[French source](../LECTURE-MEMOIRE-T1.md).

**Goal.** Recover original results and historical rules without rerunning calculations or opening an image.
This guide accompanies `0.17.0-alpha.39`, equivalent to package version `0.17.0a39`.
The [S35 plan](../../ROADMAP.en.md#t1-s2d-35--read-one-historical-document-at-a-time) fixes scope before code.
**Status: fictional and real readings completed and reviewed.** Reading results create no candidate.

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
The [S33 real stop](HISTORIQUES-NATIFS-T1.md) and [S34 memory stop](IDENTIFIANTS-HISTORIQUES-T1.md) also remain retained.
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

![Conceptual diagram: link-card stack, one-document reading and memory limits](../images/lecture-memoire-t1.svg)

**Read without the image.** The first block replaces a pile of open documents with link cards.
The second opens one document and extracts links before releasing its content.
The third recalls that the parser retains one entire document.
The fourth separates Python allocations from Windows monitoring; the last retains the three evidence kinds.
Documents remain identified by hash; historical engines are not executed.
The drawing shows the reading contract, not an application capture or astronomical result.

## 2. Open one book at a time

JSON is a text format that organizes data into fields.

Imagine a table where every book stays open at once.
The table fills up, even when you read only one page.
Another method keeps a stack of cards stating which books to open next.
Each card describes a link; it does not contain the whole book.
This analogy represents JSON documents without showing an image of the sky.

The reader retains declared document paths and hashes in compact descriptions.
It opens one linked document, extracts its links and source declarations, then releases its content.
It also releases initial reports after extracting the four cases and useful descriptions.
A stack of link descriptions thus replaces the stack of complete documents.
Original documents and selection criteria remain unchanged.
The last added block of links is examined first.
During extraction, an invalid link can be refused earlier than in v3.
This difference concerns check order; equivalence of valid results must be verified before selection.

The parser turns JSON text into data the program can read.
The standard parser still retains one entire document in memory.
The largest file therefore remains a limit; the final report and descriptions also occupy memory.
This method does not guarantee constant memory for every JSON file.
Hash calculation reads blocks without adding a complete raw copy of the JSON.
The hash is checked again after reading.

### Measure two different things

An allocation is memory space reserved by Python.
The peak is the largest amount of memory measured during the test.
The fictional benchmark compares Python allocations of readers v3 and v4 with `tracemalloc`.
Its target is a v4 peak at most `65` % of the v3 peak, to check before selection.
The v3 reader runs only as a comparison on small fictional data.
Expected results must remain identical except for the output schema and new reader hash.

A process is a program that is running.
RAM is the computer’s working memory.
Process memory and free Windows RAM are monitored separately.
A measured Python allocation does not guarantee that the free-RAM reserve holds during the actual workflow.
An insufficient initial reserve prevents launch.
A sufficient initial reserve does not guarantee the whole run.
Budgets are not lowered to obtain success.
If the process is stopped, a missing final receipt stays explicitly missing.

### Keep the correct identity

The key in `profiles` selects the measurement with its epoch, group and `primary` case.
The `profile_id` field describes the recipe; it never replaces the measurement key.
The [identifier guide](IDENTIFIANTS-HISTORIQUES-T1.md) explains present, missing and invalid metadata.
Ambiguities, different hashes, repeated keys and nonfinite numbers remain refused.
A nonfinite number, such as infinity, does not represent an ordinary usable measurement here.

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

**Separate workflow.** This recipe uses the S35 reader without changing historical logs.
Preparation retains the S32 contract; its outputs are fresh.
The checks below describe expected outputs; the final outcome gives the results actually obtained.

1. Set the retained fictional protocol and new outputs.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/lecture-memoire-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/lecture-memoire-t1/recovery'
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
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v4.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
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

**Check.** The schema is `gar-original-fit-evidence-recovery-v4-1`; four references are sought by their explicit identity.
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
| Free RAM is insufficient before launch | Retain the block; keep the required reserve |
| The process is stopped | Retain its trace and report any missing final receipt |
| The Python peak decreases | Check the process and free Windows RAM separately |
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
The [public journal](../../JOURNAL-CANDIDATS.md) retains three plausible associations with known satellites: KUIPER-00116, STARLINK-1301 and CENTISPACE-1 S13.
These associations remain unconfirmed; weak trace `S04-01` remains unidentified.
This historical reading recovers evidence from documents; it does not search images for new objects.
It creates no additional candidate, identification or discovery.
The command remains experimental outside `gar`; the DITA manual retains its scope.

## 6. Outcome of 30 December 2026

**Fictional reading completed.** The clean copy passes `88` tests; the selected reading returns code `0`.
Sources published at commit `5f205c6` remain frozen during this reading.
The `4` cases exactly match the retained references; the `14` snapshots match the declared hashes.
A separate internal review checks this fictional result; it does not constitute independent scientific validation.

| Category | Fictional finding count | Meaning |
|---|---|---|
| `execution_recorded` | `99` | Fields retained in the exercise documents |
| `historical_code_rule` | `165` | Static rules from identified sources |
| `not_found_in_scope` | `24` | Fields not recorded in the examined original cases |

These findings are not celestial objects, additional measurements or evidence of real historical execution.
Missing fields stay missing; complete coverage does not fill absent data.
Equivalence tests pass on the examined fictional data, except for the output schema and reader hash.

### Fictional memory benchmark result

The benchmark measures the same structure of linked fictional documents with `tracemalloc`.
The unit `B` means byte; these values describe Python allocations.

| Reader | Peak Python allocations |
|---|---:|
| v3 | `7468174` B |
| v4 | `2213397` B |

The v4 peak is about `29.64` % of the v3 peak; the maximum `65` % target is met on this benchmark.
This proportion does not describe total Windows memory or a guaranteed gain on every real document.
The parser retains one entire document; the largest JSON remains a limit.
Selected-process monitoring stays separate from this fictional benchmark.

### General real status

**Real reading completed and reviewed.** A complete report and final guard receipt are available.
Guards are checks that monitor authorized operations.
The monitor records respected resources and no prohibited event; separate internal reviews pass.
Original reports and sources are recovered with their exact hashes.
For large linked documents without a cited value, the separate review checks hashes in blocks.
It does not recheck the meaning of their declaration pointers; the reader traversed those documents.
This outcome publishes general status only; new real details stay private.
Sources, outputs and evidence remain retained without a fix or retry after selection.

S32, S33 and S34 outcomes and stops remain unchanged.
Historical decisions, thresholds and results remain unchanged; no refused measurement is readmitted or qualified.
A static rule or recorded success does not prove valid covariance or options actually used.
Unrecorded execution options stay not found; static rules do not replace them.
This recovery establishes neither valid uncertainties nor a reached optimum.
This workflow recovers documents; it starts no archive search or new search for objects in images.
The three plausible journal associations remain unconfirmed; no new discovery is established.
