# Verify copies and prepare a local replay

[Version française](../CONTRAT-REJEU-LOCAL.md).

**Purpose.** Verify the eight copies retained by REG-08 and prepare a reproducible registration recipe.
A **frame** is an image taken during an exposure.
A **window** here groups eight frames already selected.
REG-09 retains that selection, its order and its first frame as reference.
It accompanies `0.17.0-alpha.50`, package equivalent `0.17.0a50`.
**Status: eight verified copies and a ready contract, without registration execution.**

The [REG-09 plan](../../ROADMAP.en.md#reg-09--verify-copies-and-seal-the-replay-1-january-2027) precedes code.
The coordinator reread the private Google Drive guide; its contents and private link are not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to the French and English route.
The learning objective targets beginners aged 10 with assistance; no child trial or school level is declared verified.

## 1. Understand what is checked

A **FITS** file retains pixels and information about their acquisition.
Its **header** holds that information as named fields.
A **card** is an entry in that header.
An **HDU** is a FITS file part; the primary HDU here has number `0`.

A **SHA-256 hash** is a summary calculated from a file’s bytes.
Equal hashes help check that a copy matches the expected file.
This check proves neither certain origin, stellar identity nor scientific accuracy.
A **manifest** lists authorized files and their expected hashes.
A **workset** here is a manifest of local copies already prepared.

REG-09 reads all bytes needed to calculate hashes.
It also opens each FITS at most once, read-only, for its header.
It decodes no pixel values and does not access `.data`.
Calculating a hash is therefore not measuring an image.

![Entirely fictional diagram: local copies, hashes and headers, compatibility, then a sealed contract or a stop](../images/contrat-rejeu-local.svg)

**Read without the image.** Eight local copies enter hash and header verification.
The program then checks identities, configuration and declared frame order.
Agreement produces a sealed recipe; disagreement retains a stop and its reason.
The recipe prepares a separate replay; it calculates no registration.
The drawing represents no photograph or real output.

## 2. Locate copies without following archives

A **JSON** file retains named values that the program can read again.
REG-09 uses only JSON files and copy paths explicitly sealed before verification.
It retains the window, eight identities, order and reference chosen by REG-08.
It replaces no frame after refusal.

Identity combines the file hash and HDU number.
Only primary-HDU `0` identities are admitted for this contract.
The three hashes recorded in the workset must agree.
Similarity of name, time or position does not replace that link.

A **local alias** is another copy path with the same hash.
Aliases remain recorded without merging contents.
Choice follows sealed workset order, then lexical local path.
This order compares text under a fixed rule.
The eight selected paths are explicit in the manifest before verification.

Previous source paths remain labels.
The program neither resolves nor opens them.
It accesses no USB device and creates no new directory on source devices.
Verified copies remain regular local files without symbolic links or junctions.
A **symbolic link** or **junction** points to another path.
The contract refuses them to keep reads within the intended directory.

## 3. Check headers and compatibility

REG-09 compares header fields with cards retained in the manifests.
A mismatch blocks the contract; it triggers no file replacement.

| Check | Expected result |
|---|---|
| Identity | Expected hash, primary HDU `0` and retained REG-08 order |
| Structure | Two-dimensional primary image, positive dimensions and standard BITPIX |
| Physical integrity | Sufficient size for declared data, without pixel decoding |
| Configuration | Compatible instrument, target, filter, Bayer, exposure, mode and scale |
| Declared time | Eight readable, increasing values on the same declared date |

**BITPIX** describes the storage type and size of FITS values.
**Bayer** describes the arrangement of colour filters before some sensors.
**BSCALE** and **BZERO** describe a transformation of stored values.
Comparing them checks compatibility; it does not apply that transformation to pixels.

Historical configuration retains dimensions, `OBJECT`, `INSTRUME`, `FILTER`, `BAYERPAT`, `EXPTIME`, `EQMODE` and `TIMESYS`.
The contract also compares `GAIN`, `BSCALE`, `BZERO` and declared date.
These checks change no historical engine or threshold.

`DATE-OBS` retains the declared frame time.
All eight values must strictly increase.
Gaps between adjacent frames remain at most `1800` seconds.
A missing, unreadable or incompatible required field retains its blocking reason.

A readable time does not prove that the clock was accurate.
Declared `TIMESYS` alone does not qualify **UTC**, Coordinated Universal Time.
REG-09 retains that unknown in the contract and outcomes.

## 4. Read the contract without running replay

A **sealed contract** is a recipe that fixes its inputs, rules and source hashes.
**Registration** finds a rotation and shift to superimpose two images.
The recipe plans a future trial on this window only, with the first frame as reference.
REG-09 does not run that trial.

| Historical item | Retained value |
|---|---:|
| Frames in the window | `8` |
| Centres used for triangles | At most `80` |
| Triangle-length tolerance | `2` pixels |
| Hypotheses | At most `1000` |
| Association radius | `3` pixels |
| Training pairs | At least `20` |
| Control pairs | At least `10` |
| Median control error | At most `0.75` native pixel |
| Error percentile 95 | At most `1.5` native pixels |
| Control distribution | At least `6` cells and `4` quadrants |

**Training** pairs calculate a model; **control** pairs then measure its errors.
The **median** separates errors into two halves.
**Percentile 95** is a value below which 95% of the considered errors fall.
A **cell** is a grid box; a **quadrant** is one quarter of the image.

The recipe also retains other parameters and exact historical-source hashes.
A ready state indicates successful preparation checks.
It validates neither matrix, stellar identity, registration, clock nor absolute astrometry.
It does not support announcing a discovery.
Executing this recipe remains a separate next step.

## 5. Repeat the entirely fictional exercise

**Audience.** Assisted beginners who want to check a recipe before image computation.
**Prerequisites.** A local repository copy, PowerShell and the Python environment described in [INSTALL.md](../../INSTALL.en.md).
Use the repository root as the starting directory.
The output directory must be new; retain previous results.

1. Run the following demonstration.

```powershell
.venv/Scripts/python.exe -B examples/replay_contract_demo.py --output local/reg09-demo
```

**Expected result.** Directory `local/reg09-demo` contains eight entirely fictional FITS files and their verification evidence.
The user’s real files do not serve this exercise.
Toy pixels and previous-model metrics are declared inputs, not outputs from a detector or fit.
Fictional FITS copies are under `inputs/copies/`; verification outputs are under `prepared/`.
Expected exit code is `0` if the contract is ready, or `2` if preparation remains blocked.
This code attests no registration or astronomical result.

2. Open the saved result.

```powershell
Get-Content -LiteralPath local/reg09-demo/prepared/result.json
```

**Expected result.** The result separates copy checks, metadata and contract preparation.
A blockage retains its reason; no frame is replaced to continue.

3. Compare before and after hashes.

**Expected result.** Every copy retains its expected hash.
Opening a header does not modify the FITS.
[Demonstration sources](../../examples/replay_contract_demo.py) and [tests](../../tests/test_replay_contract.py) remain available.

4. If the state is `ready_for_future_replay`, display the contract hash.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg09-demo/prepared/contract.json
```

**Expected result.** The `Hash` field matches `contract_sha256`, ignoring letter case.
A difference retains its reason; do not replace the expected hash.

5. Check the scope of the prepared contract.

**Expected result.** Rules remain frozen, but no detector or fit has run.
The French edition uses the same commands, units, examples and limits.

### Locate evidence in generated files

The result uses schema `gar-local-replay-preparation-1`.
`status=ready_for_future_replay` indicates conforming preparation; `status=blocked` retains a blockage.
`frames` retains eight checks, their `reasons` and local aliases.
Each frame retains `sha256`, `sha256_before` and `sha256_after`: expected, before and after hashes.
`header_opened` indicates whether the header was opened.
`blocking_reasons` retains per-frame reasons and incompatibilities between frames.

`json_inputs_unchanged` and `copies_unchanged` describe integrity checks performed.
`fits_header_opens` counts header openings without indicating pixel decoding.
`external_source_paths_accessed` and `USB_access` stay `false`.
`pixels_decoded`, `fit_performed`, `new_candidate_search`, `COM01_executed` and `matrix_revalidated` also stay `false`.
`clock_qualified` and `absolute_astrometry_qualified` stay `false`; times and celestial positions remain unqualified.

If all eight copies conform, `prepared/contract.json` uses schema `gar-local-replay-contract-1`.
Its state `sealed_not_executed` means sealed but not executed.
The result retains its hash in `contract_sha256`.
The contract fixes `selection`, `frames`, `source_pins`, `registration_parameters`, `criteria`, `processing_parameters` and `execution_limits`.
`operations` retains `gar.registration.detect` and `gar.archive_processing.fit_registration` for future replay.
These names describe planned functions; they do not mean those functions were called.
`image_processing_authorized_by_this_file=false` and `next_step_required=true` retain separation from execution.
A blocked contract produces no `contract.json` file.

## 6. Respect read limits

| Item | REG-09 limit |
|---|---:|
| Authorized JSON | Files from the sealed manifest |
| One JSON size | At most `8` MiB |
| Combined JSON size | At most `32` MiB |
| Retained FITS copies | `8` |
| One copy size | At most `32` MiB |
| Combined copy size | At most `256` MiB |
| FITS opening | Once per file, read-only, for the header |
| Monitored runtime | At most `600` seconds |
| Process memory | Below `4` GiB |
| Free RAM | Above `1` GiB |
| Free disk | Above `3` GiB |

The [REG-09 reader](../../examples/prepare_local_replay.py) keeps paths and outputs within authorized local directories.
New reports remain private under `local/`, in a fresh directory without symbolic links or junctions.
Real identifiers, dates, positions, paths and headers are not published.
No historical engine, threshold, cap or previous outcome is replaced.
REG-09 searches for no moving object and does not run COM-01.

## 7. Troubleshoot by symptom

| Symptom | Action and checkable result |
|---|---|
| Python command not found | Repeat installation; check that the local environment exists |
| Output directory already present | Choose another fresh directory; retain previous results |
| Expected copy absent | Retain blockage; do not search USB |
| Different hash | Retain refusal; replace neither copy nor expected hash |
| Several paths for the same hash | Read aliases and the fixed choice rule |
| Header differs from retained cards | Keep both evidence items and the mismatch reason |
| Unreadable time or inconsistent order | Retain uncertainty; invent no time |
| Blocked contract | Read reasons; prepare their resolution in a separate step |
| Ready contract | Retain recipe; wait for the separate replay step |

## 8. Outcome and checks

### Entirely fictional check

The demonstration completed successfully on eight entirely fictional FITS files.
Pixels and metrics are declared inputs without a detector or fit.
Fictional files have `16 × 16` pixel images; this size does not test stellar detection.

| Checked field | Fictional result |
|---|---|
| `status` | `ready_for_future_replay` |
| `fits_header_opens` | `8` |
| `copies_unchanged` | `true` |
| `json_inputs_unchanged` | `true` |
| Contract state | `sealed_not_executed` |
| Contract hash | Matches `contract_sha256` |
| `pixels_decoded` and `fit_performed` | `false` |
| `clock_qualified` | `false`, even with declared `TIMESYS` |

The contract hash was also checked with `Get-FileHash`.
These checks exercise preparation, not star detection or registration accuracy.

### General real outcome

Monitored real verification completed; all `307` targeted and historical tests pass.
Eight copies were located by hash and primary HDU `0` in local manifests.
Their eight headers conform to retained cards and expected configuration.
Times remain on the same declared date, in increasing order, with gaps permitted by the contract.
Copies and the JSON chain stay unchanged.

The result is `ready_for_future_replay` and contains no blocking reason.
The contract is `sealed_not_executed`; its hash was checked.
No pixel was decoded and no fit was performed.
No FITS write, USB access or analysis network was used.
Real identifiers, dates, paths, hashes and other details remain private.

This outcome qualifies neither UTC, matrix, astrometry nor stellar identity.
No new candidate was searched for; COM-01 remains unexecuted.
**Proposed next step REG-10, not executed.** Run one bounded registration replay on these eight copies from the sealed contract.
Retain historical functions `detect` and `fit_registration`, their parameters and all refusals.
That next trial would include no moving-object search or COM-01 processing.

Software checks do not constitute independent scientific validation.
A diagram or translation demonstrates no WCAG compliance, ISO audit or beginner trial.

[Tutorial chapter115](TUTORIEL.md#115-verify-copies-and-seal-the-replay--reg-09) accompanies the exercise.
The [current roadmap](../../ROADMAP.en.md) retains proposed, executed and still-open steps.
