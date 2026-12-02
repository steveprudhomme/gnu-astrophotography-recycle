# Experimental local archive survey contract

[Version française](../CONTRAT-FOUILLE-ARCHIVES.md).

Contract introduced in `0.17.0-alpha.1` (`0.17.0a1`), applicable to `0.17.0-alpha.3` (`0.17.0a3`).
The two C5 commands remain unchanged; the second prerelease improves private-registry error handling.
Results remain exploratory. This delivery confirms no new real object.

R29-D2 clarifies disabled profiles in early refusals. Without `--shift-stack`, this profile stays `not_requested`; with explicit activation, an unmet prerequisite keeps it `unavailable` with its reason. Calculations and historical reports stay unchanged. See the [profile-status guide](PROFILS-NON-DEMANDES.md).

## Understand the workflow

A **frame** is an image taken during an exposure.
A **manifest** lists files and their information.
A **SHA-256 hash** is a code calculated from a file's contents.
A **window** groups at most eight frames for a search here.
A **candidate** is a proposal requiring review.

![Bilingual fictional diagram: manifests and local copies pass checks, then produce searches, checkpoints and a gallery](../images/schema-integration-c5.svg)

**Description.** Lists designate local copies. The program checks declared provenance and file hashes.
It checks headers before pixels. The search records each window and its refusals.
The gallery retains every review card and renders only requested media.
This diagram contains no observation or reconstructed screenshot.

## Inputs and confinement

Run commands from the project's main folder.
The default private root is `local/` under the **current working directory**.
All inputs and outputs must stay within this root, without links or junctions.
These commands neither scan source devices nor copy observations.

`--local-root` selects a private subfolder or an explicitly approved additional root.
An external root requires an exact entry in `local/private-workspaces.json`:

```json
{"private_workspace_roots": ["D:/dedicated-private-folder"]}
```

This example grants no permission for a new drive or analysis. The maintainer must have chosen that destination.
The registry must be a JSON object and `private_workspace_roots` a list of nonempty paths.
UTF-8 with or without a BOM is accepted. One invalid entry rejects the whole list; no registry is rewritten automatically.
Existing relative-path resolution is preserved; prefer explicit absolute paths.
The local registry is not an operating-system security boundary.
Never use a drive root, public folder or source device as the destination.

## Search command

After [installation](../../INSTALL.md), open PowerShell in the project:

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m gar archive-survey --help
```

**Expected result.** Help lists the options. No FITS file is opened.
If Python cannot be found, check installation and the current folder.

```powershell
& $python -m gar archive-survey .\local\workshop\inventory.json --workset .\local\workshop\workset.json --output .\local\workshop\survey
```

Replace these paths with prepared-copy paths. Choose a new output folder.
The [illustrated workshop in French](../FOUILLE-ARCHIVES.md) first creates fictional FITS images for practice.

| Option | Meaning and default |
|---|---|
| `--workset` | One or more verified-copy manifests; required. |
| `--output` | New private folder; required. |
| `--source-map` | Optional JSON map from legacy path to full source identifier. |
| `--maximum-load-mib` | Positive integer, default 256 MiB. |
| `--resume` | Reuse verified windows in the same output folder. |
| `--exploratory-registration` | Select a weaker registration check, explicitly exploratory. |
| `--shift-stack` | Add the collective profile over its frozen motion grid. |
| `--references` | Local JSON ephemeris list, validated before analysis; no network query. |
| `--gallery` | New private media folder after the search. |
| `--local-root` | Private root; default is `local/` under the current directory. |

Normal mode requires reserved registration checks.
Point, diffuse and streak profiles remain separate. The collective profile is optional.
Historical engines and thresholds do not change.

### Exact provenance

An identical filename cannot establish which copy belongs to an observation.
A declared complete source identifier requires an exact match.
A legacy relative path needs an exact match or an explicit map:

```json
{"old-session/frame.fit": "Z:/declared-archive/old-session/frame.fit"}
```

These identifiers are fictional. The program does not open the `Z:` source path.
Duplicate keys, including Windows-normalized aliases, are rejected.
A map cannot replace a contradictory complete identifier.
See the [provenance guide in French](../PROVENANCE-COPIES.md).

### Budget before pixels

One **MiB** is 1,048,576 bytes. A byte is a storage unit.
The model allows eight bytes per decoded pixel, one largest-frame transient copy and a 16 MiB reserve.
The survey checks the summed inputs of a window before reading pixels.
It accepts at most eight native frames, each limited to 20,000,000 pixels.
Native processors require two even dimensions of at least 64 pixels, shared across the window.
Only ordinary uncompressed 2D FITS images are supported.

This estimate does not bound the process-wide memory peak.
Registration, searches, display panels, libraries and the operating system can require more memory.
Raising the budget changes no geometry limit and cannot guarantee sufficient memory.
See the [loading-budget guide in French](../BUDGET-CHARGEMENT.md).

## Results and resume

| File | Contents |
|---|---|
| `survey.json` | Summary, every input record's state, frames, windows, candidates, reasons and parameters. |
| `checkpoint.json` | Resume signature and hash of every completed window. |
| `windows/*.json` | Each window's measurements and diagnostics, including refusals. |

`survey_version` and `gallery_schema_version` are `1.0`.
These schema numbers are separate from the application version.
Coordinates `x,y` are native pixel centers with zero-based indexing.
Seconds derive from declared times; no clock qualification is implied.

Resume requires identical inputs, copies, parameters, normalized map, budget and Python sources.
Each cached result has a checked hash. An incompatible change rejects resume.
Keep the previous output and choose a new folder; never edit the checkpoint to bypass rejection.

Reference comparison is a later stage. Changing that file can rerun comparison after resuming pixel analysis.
Its hash is recorded as `identification_summary.reference_file_sha256`.
A change during processing is rejected.

`search_complete=True` covers only configured hypotheses.
`temporal_seed_domain` records admissible and excluded temporal pairs.
A short passage can remain missed. See the [English explanation](PASSAGES-COURTS.md).

## Gallery

```powershell
& $python -m gar archive-gallery .\local\workshop\survey\survey.json --output .\local\workshop\gallery --maximum-load-mib 256
```

Outputs include `index.html`, `index.md`, `gallery.json` and one Markdown card per candidate.
Selected media receive a PNG sheet and GIF; a single-frame signal stays static.
Contrast stretching and resampling are for display only. FITS files remain unchanged.

`--media-limit` defaults to 12; `0` produces cards only.
`--candidate` selects one or more exact identifiers to illustrate.
Selection ranks support count, then kind and identifier; this is not a reliability estimate.
All referenced hash declarations are checked, including deferred media.
Only represented copies are actually opened and verified.

Every selected-media header is checked before output creation and pixel decoding.
The descriptor is checked again before decoding. The budget applies **per frame**, because reading is sequential.
Retained panels are outside this estimate. A long gallery can still use substantial memory.
`load_preflights` records each decision. A rendering error can leave partial output: choose a new folder.

## Identification and scientific limits

An ephemeris predicts a celestial position at a particular time.
`--references` contains a list of references with designation, source, observer geometry and positions.
Each position requires `frame_id`, `epoch_key`, `ra_deg` and `dec_deg`.
Source, geometry and designation must be nonempty strings; frame and epoch identifiers must also be strings.

The general processor currently produces **pixel positions**, without automatic qualified celestial composition.
Supplying references alone therefore cannot identify its candidates.
Comparison requires at least three measured celestial positions at matching frames and epochs.
Collectively predicted positions do not count toward this minimum.
A geocentric calculation remains approximate for the actual site; matches can remain plausible or ambiguous.
These commands perform no scientific submission or astronomical network query.

## Exit codes and checks

| Code | Correct interpretation |
|---|---|
| `0` | Survey: every record was analysed within the configured domain. Gallery: creation finished. |
| `2` | Partial, refused, unavailable or empty survey: inspect every reason. Invalid CLI argument: help explains the error. |
| `1` | Path, input or output error: read the message and correct it before retrying. |

Code `0` certifies neither sensitivity, astrometry, clock accuracy nor a discovery.
A complete register does not mean an archive contains no moving object; recovery and false-alert rates need independent truth.
Code review is internal. Public tests use fictional images.
The [accessible-writing rules](../REDACTION-ACCESSIBLE.md) aim to explain from age ten, without claiming certification or child-user testing.
