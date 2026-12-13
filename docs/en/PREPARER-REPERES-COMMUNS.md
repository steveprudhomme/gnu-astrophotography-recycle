# Prepare new references while retaining the earlier plan

[Version française](../PREPARER-REPERES-COMMUNS.md).

**Goal.** Copy a synthetic plan, add a visual lead and describe its pixels without changing earlier choices.
The application remains at version `0.17.0-alpha.7`; no Python command, method or threshold value changes.
The [T1-S2D-1 plan](../../ROADMAP.en.md#t1-s2d-1--prepare-five-common-references-without-a-new-estimator) separates this preparation from a future estimator.

Imagine a list of seven places to examine on eight maps.
We retain the original list and add an eighth place in a copy.
Adding a name does not prove that the same star exists there on every map.
**A complete plan describes choices; it does not confirm their identities.**

This pathway aims at beginners aged 10 and up, with help preparing tools.
This goal remains separate from a verified school level, child trial or accessibility certification.
The [writing rules](REDACTION-ACCESSIBLE.md) apply in both languages.

**Checked exercise.** The pathway finished with code `0` from clean sources `c7595f9`, on 13 December 2026.
Prepared dependencies were reused; only the Python interpreter path changed in the executed blocks.
No fresh Windows installation was verified.

## 1. Understand terms and limits

| Term | Meaning here |
|---|---|
| Plan | JSON file fixing images, labels and positions before diagnostics |
| JSON | Text associating each value with a name, sometimes within a list |
| Label | Tracking name such as `U3`, without a confirmed stellar identity |
| Common reference | Lead to recognise in several frames; this recognition remains to be checked |
| Approximate position | Chosen place to examine, not a measured centre |
| Native pixel | Original image square before enlargement |
| SHA256 hash | Code calculated from bytes to check their preservation |
| UTF-8 without BOM | Text encoding without an added marker at the beginning of the file |
| Stream | Temporary file access to write bytes and then close it |

Coordinates start at `0`; `x` increases rightwards and `y` downwards.
The fixed `U3` choice is `(255, 50)` in each of the eight synthetic frames.
It targets a star drawn by the generator near `(256, 50)`.
The file `truth.json` is neither read nor used to choose these coordinates.
Do not copy these synthetic coordinates into an observational plan.

Names `F1`, `F2`, `F3`, `C1` and `C2` remain inherited from the previous demonstration.
They do not become fitting or control roles in this diagnostic.
`R1` remains an edge region; `R2` remains an invented saturated condensation.
At epoch `3`, choice `C1` remains deliberately unprovided, with its reason.
Adding `U3` neither repairs that choice nor replaces any earlier reference.

## 2. Prepare tools

Follow the [installation guide](../../INSTALL.en.md) and [beginner pathway](DEMARRER-DE-ZERO.md) if Python or PowerShell are new to you.
Open PowerShell in the project folder, which contains `.venv/` and `examples/`.
Keep the same session for the four steps; variables retain their values there.
Blocks use functions available in Windows PowerShell 5 and PowerShell 7.
The canonical pathway is checked under PowerShell 7.6.9.
Windows PowerShell 5.1.22621.6133 also succeeded after preparing the module path in its process only.
The first PowerShell 5 attempt could not find `Get-FileHash`; it is retained as an interrupted trial.
No system configuration was changed.

Choose destinations that do not exist and retain previous trials.
S2C guards require 3 GiB available plus a 512 MiB disk allowance.
Available memory must cover the estimate plus 1 GiB; the estimate for eight `float64` planes remains below 256 MiB.
Do not lower these guards to make the example pass.

## 3. Create the synthetic workshop

1. Run the creation block.

```powershell
$ErrorActionPreference = 'Stop'
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-communs-demo
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Preparation failed. / Preparation refusee.' }
```

**Check.** Folder `local/reperes-communs-demo` contains `inputs/`, `preparation/` and `plan.json`.
`$LASTEXITCODE` displays the preceding code; a refusal interrupts the pathway with `throw`.
Synthetic preparation reuses the historical detector; the following diagnostic only reuses the retained catalogue.
No Seestar observation or USB connection is needed.

## 4. Copy the plan and add U3

2. Run the copy block.

```powershell
$sourcePlan = '.\local\reperes-communs-demo\plan.json'
$nouveauPlan = Join-Path (Get-Location).Path 'local/reperes-communs-plan.json'
if (Test-Path -LiteralPath $nouveauPlan) { throw 'Plan exists. / Plan existant.' }
$empreinteInitiale = (Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash
$plan = Get-Content -LiteralPath $sourcePlan -Raw -Encoding UTF8 | ConvertFrom-Json
if ($plan.input_kind -ne 'synthetic') { throw 'Synthetic input required. / Donnees fictives requises.' }
if (@($plan.labels).Count -ne 7 -or @($plan.epochs).Count -ne 8 -or @($plan.labels) -contains 'U3') {
    throw 'Unexpected plan. / Plan inattendu.'
}
$plan.labels = @($plan.labels) + @('U3')
foreach ($epoque in $plan.epochs) {
    $ajout = [PSCustomObject]@{
        label = 'U3'
        position = [PSCustomObject]@{ x = 255; y = 50 }
        reason = 'Approximate synthetic guide chosen before diagnostics; not a fitted centre.'
    }
    $epoque.choices = @($epoque.choices) + @($ajout)
}
$texte = $plan | ConvertTo-Json -Depth 100
$utf8 = New-Object System.Text.UTF8Encoding($false)
$octets = $utf8.GetBytes($texte + [Environment]::NewLine)
$flux = [IO.File]::Open($nouveauPlan, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try { $flux.Write($octets, 0, $octets.Length) } finally { $flux.Dispose() }
if ((Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash -ne $empreinteInitiale) {
    throw 'Original plan changed. / Ancien plan modifie.'
}
Get-FileHash -LiteralPath $sourcePlan, $nouveauPlan -Algorithm SHA256
```

**Check.** Two hashes appear: one for the earlier plan and one for the new copy.
The new file is `local/reperes-communs-plan.json`; the earlier `plan.json` is retained.
The program only adds `U3` to the eight choice lists and the label list.
It retains the seven earlier choices, including absent positions and their reasons.

### Understand the copy lines

`Test-Path` refuses an existing destination before writing.
`ConvertFrom-Json` turns text into lists and fields that PowerShell can read.
`foreach` repeats the same addition for each of the eight epochs.
`ConvertTo-Json -Depth 100` retains nested levels when converting back to text.
UTF-8 encoding without BOM lets the strict JSON reader read the new file.
`CreateNew` also refuses a destination appearing between the first check and opening.
`finally` closes the stream even if writing fails.
The final check compares the earlier plan’s hash with its initial value.

| Notation | How to read it |
|---|---|
| `$name` | Variable: small named box that retains a value during the session |
| `@(...)` | List of values |
| `@{ name = value }` | Named fields and their values |
| `[PSCustomObject]` | Object grouping those fields under readable names |
| `|` | Sending the result on the left to the following tool |
| `-LiteralPath` | Using the supplied path as an exact name |

The new JSON can present the same values with different formatting.
This permits no earlier-choice change; bytes of the earlier file remain identical.
If `Plan exists. / Plan existant.` appears, retain that plan and choose a new destination.
Do not delete the file to bypass this refusal.

## 5. Describe the eight labels

3. Run the unchanged diagnostic.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-communs-plan.json --output local/reperes-communs-diagnostic
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Diagnostic failed. / Diagnostic refuse.' }
```

**Check.** Output contains `diagnostic.json`, `spots.csv`, eight views and `contact-sheet.png`.
Eight labels across eight frames give 64 expected slots, without guaranteeing 64 supplied positions.
The diagnostic retains 49×49 stamps, radius-8 disc, inclusive 16–24 annulus and saturation at 65000 ADU.
It searches for no new point and fits no centre or motion.

4. Display report states.

```powershell
$bilan = Get-Content .\local\reperes-communs-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

The [S2C guide](EXAMINER-REPERES-GUIDES.md) explains counts, background, the four Bayer parities and catalogue distances.
An invalidation flag of `false` qualifies no centre, identity, clock or sky position.
If `all_generated_products_invalidated` is `true`, retain all CSV and media as invalidated evidence.
Code `2` with a partial report signals an error; without a report, also check for a `usage:` syntax error.

### Read the actual report

The report has 64 slots: 63 described positions, 1 unprovided choice and 0 unavailable choices.
`status` is `complete`; `diagnostic_complete`, `data_inputs_unchanged`, `all_sources_unchanged` and `all_inputs_unchanged` are `true`.
`all_generated_products_invalidated` is `false`; centre, profile, registration and motion flags remain `false`.

![Synthetic rendering of epoch 3: U3 is added after R2; the seven earlier slots and unprovided C1 remain retained](../images/reperes-communs-exemple-epoque-3.png)

**Read without the image.** The sheet shows eight named slots, including `U3` on the second row after `R2`.
For `U3`, each stamp has 2401 present squares out of 2401 expected squares.
Its central disc retains 197 finite values and 0 pixels reaching 65000 ADU in all eight epochs.
This figure copies an executed synthetic rendering without modification; it is not a screenshot.
Display contrast is set separately; white does not demonstrate saturation.

| Epoch | U3 background median, ADU | Central-minus-background median contrast, ADU |
|---|---|---|
| 0 | 1012 | 69 |
| 1 | 1011 | 68 |
| 2 | 1012 | 63 |
| 3 | 1012 | 63 |
| 4 | 1011 | 61 |
| 5 | 1011 | 64 |
| 6 | 1011 | 62 |
| 7 | 1012 | 69 |

These numbers describe chosen areas; they are neither calibrated fluxes, signal-to-noise ratios nor centre measurements.
The new file is UTF-8 without BOM; it retains earlier keys and only adds `U3` in the intended lists.
The seven earlier choices remain identical; the earlier plan’s hash remains exact.
In a separate trial, replaying only the copy block refuses writing with code `1`.
Both plans’ hashes then remain identical to their values before that refusal.

## 6. Solve a problem by its symptom

| Symptom | Action and result to check |
|---|---|
| `Plan exists. / Plan existant.` | Retain the file; choose a new name and adapt subsequent paths |
| `Unexpected plan. / Plan inattendu.` | Start a new demonstration; do not add `U3` multiple times |
| `Get-FileHash` not found | Use the checked PowerShell 7.6.9 pathway; the initial PowerShell 5 environment did not succeed |
| Insufficient or unknown resource | Prepare space or memory; retain the refusal |
| Unprovided choice `C1` | Read its reason; do not invent a position to complete the table |
| White area in a stamp | Read the saturation count; display sets contrast separately for each stamp |
| Small catalogue distance | Retain this descriptive finding; no identity is confirmed |
| Interrupted writing | Retain partial products and choose new destinations before another trial |
| Changed earlier-plan hash | Stop; retain evidence without presenting it as a checked copy |

**Short check.** Does adding `U3` prove five common stars? Answer: no.
A future estimator requires a separate plan, fixed roles and suitable tests before any fitting.
Real preparation and the synthetic exercise have different choices; their labels do not establish common identities.

## 7. Find sources

GNU Astrophotography Recycle. (2026). *T1-S2D-1 — prepare five common references without a new estimator* [Work plan]. [Roadmap](../../ROADMAP.en.md#t1-s2d-1--prepare-five-common-references-without-a-new-estimator).

GNU Astrophotography Recycle. (2026). *diagnose_guided_stars.py* [Python source code]. [Unchanged S2C diagnostic](../../examples/diagnose_guided_stars.py).

Plain-language rules remain active, with the WCAG 2.2 AA target and reading criterion 3.1.5 AAA.
The accompanied goal from age 10 remains separate; no beginner trial, global audit or formal ISO examination is claimed.
