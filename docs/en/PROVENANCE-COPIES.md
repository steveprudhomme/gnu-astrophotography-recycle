# Know which observation a copy comes from

[Version française](../PROVENANCE-COPIES.md).

**C5 update.** The [complete pilot](CONTRAT-FOUILLE-ARCHIVES.md) now integrates this rule and the `--source-map` option.
References to the local connection below preserve C1's historical state; no older patch should be applied to `0.17`.

This guide explains R29-C1. It is for beginners, with explanations for ages 10 and up.
It follows the [project's writing rules](REDACTION-ACCESSIBLE.md).
No verified school level, trial with a child or compliance audit is claimed.

## 1. Understand the problem

Imagine two notebooks. Each contains a page called “drawing 1”.
The page title alone cannot tell you which notebook it came from.
Our image files can also have the same name in two different archives.

**Provenance** indicates a file's declared origin.
A **local copy** is a file placed in our working folder.
A **manifest** lists files and associated information.
The **source identifier** designates the observation in that list.
This identifier is a label: the correction does not open that path on a disk.

![Fictional diagram: an observation expected from A cannot be replaced by a copy from B, even with the same name](../images/schema-provenance-c1.svg)

**Read without the image.** The inventory expects `archive-A/champ/pose.fit`.
The copy manifest offers only `archive-B/champ/pose.fit`.
The name ending is identical. The origin differs: this copy is not permitted for the expected observation.
The drawing explains a rule. It is neither a Seestar photograph nor a screenshot.

## 2. Apply three simple rules

1. A known complete identifier must match the copy manifest's identifier exactly.
2. An older relative path can match an exactly identical relative identifier.
3. Otherwise, an explicit provenance mapping is required. The program does not guess the archive from the name ending.

A **relative path** starts within an already designated folder, for example `champ/pose.fit`.
It does not contain the drive name or complete archive root.
An **explicit mapping** links this path to a declared identifier:

```json
{
  "champ/pose.fit": "Z:/archive-A/champ/pose.fit"
}
```

These names are invented. The example's `Z:` drive is neither read nor required.
The mapping must come from known provenance. Inventing it at random would repeat the problem.
It cannot replace a complete identifier already present in the inventory.

Comparison follows the project's Windows convention: uppercase and lowercase are equivalent.
Separators `/` and `\` are also equivalent. This choice does not define a general rule for every filesystem.
Segments `.` and `..` are rejected to avoid different interpretations of the same identifier.

## 3. Repeat the example without a real image

You need a repository copy and Python 3.12 or newer.
The [getting-started guide](DEMARRER-DE-ZERO.md) explains how to prepare these tools.
The example below uses only tools supplied with Python.
It needs neither FITS files, astronomical connections nor USB access.

1. Open the repository folder.
2. Open PowerShell in that folder.
3. Run this command:

```powershell
python examples/check_archive_provenance.py
```

The program prints three decisions in JSON format.
**JSON** is text organized into field names and values.
Read fields `case`, `status`, `reason` and `source_identifier`.

| Fictional case | Expected `status` value | Meaning |
|---|---|---|
| `autre_archive_refusee` | `unavailable` | The copy from the expected origin is unavailable. A copy from another archive is not substituted. |
| `ancien_chemin_non_devine` | `refused` | A declaration needed to choose the origin is missing. |
| `correspondance_declaree` | `matched` | The mapping designates an identifier present in the copy list. |

The program ends with code `0` if all three decisions match expectations.
It creates no report or image. Fictional observations are simple labels in memory.
`matched` means only “declared identifier found”. It does not validate a scientific observation.

**Small check.** Why does the first row not become `matched`, even though the name `pose.fit` is identical?
Expected answer: the name is insufficient; the proposed copy comes from archive B rather than A.

## 4. Understand errors

| Message or reason | Explanation | Useful action |
|---|---|---|
| Python not found | The terminal cannot find Python. | Follow installation in the getting-started guide, then reopen PowerShell. |
| Example file not found | The terminal is not at this repository copy's root, or the copy is old. | Check the folder and obtain the version containing this guide. |
| `complete_source_unavailable` | The expected complete identifier is not offered. | Check the manifest. Do not rename another observation's copy to make it pass. |
| `source_mapping_required` | The relative path provides insufficient provenance. | Prepare a mapping from already known archives and manifests. |
| `source_mapping_conflicts_with_identifier` | The mapping tries to replace an already known identifier. | Correct the declaration. A mapping must not hide this contradiction. |
| `mapped_source_unavailable` | The mapped identifier is unavailable. | Keep the unavailable state and check the copy list. |
| `invalid_source_identifier` | The identifier is empty, of the wrong type or contains a forbidden segment. | Correct the manifest from its provenance, without modifying originals. |

In the structured format, every file path must be relative to `input_root`.
An absolute path, added drive or `..` segment is rejected before header reading.
This prevents the file from replacing the inventory's declared root.

## 5. Check the copy as well as its origin

A **SHA-256 hash** is a code calculated from file bytes.
It helps check that a copy preserves its contents.
Two files with identical contents can have the same hash while carrying different origin identifiers.
The correction therefore keeps two separate checks: declared origin and content integrity.

In batch 29's local work, the summary keeps a `copy_provenance` decision for each eligible entry.
It records the method, retained identifier and acceptance or rejection reason.
Mapping `source_map` is included in the resume signature.
Changing this mapping requires new output: older results are not silently reused.
Older outputs are preserved. This correction does not rewrite them.

## 6. Know what is published

Component `src/gar/archive_provenance.py`, its tests and the example are published and separately reproducible.
They do not depend on the still-unfinished moving-object detector.
The public version remains `0.16.0-alpha.1`, under [VERSIONING.en.md](../../VERSIONING.en.md).
Complete delivery of batch `0.17` remains step C5.

The [integration patch](../patches/r29-c1-integration.patch) shows changes applied to `archive_survey.py` and its local tests.
Its [hash manifest](../patches/r29-c1-integration.json) identifies starting and resulting files.
Those two starting files are not yet in `main`: the patch alone does not reconstruct them.
Integration is checked locally; full public reproduction awaits C5.
Do not apply this patch to a different version. It is not a photograph-analysis command.

For a developer whose test environment is already prepared:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_provenance.py -q
```

These tests use fictional names. They cover both origins, mappings, invalid inputs and the isolated example.
Local integration tests also check that a wrong copy never reaches pixel processing.
Internal review is not independent scientific validation.
C2 to C5 and real trials remain to be done. C1 changes no detection threshold.
