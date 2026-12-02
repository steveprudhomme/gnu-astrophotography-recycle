# Prepare a consistent gallery

[Version française](../GALERIE-COHERENTE.md).

**C5 update.** The [complete gallery](CONTRAT-FOUILLE-ARCHIVES.md#gallery) integrates this rule and header preflight before pixels.
References to the local connection below describe the preparatory C3 publication.

This R29-C3 guide is for beginners, with explanations for ages 10 and up.
It follows the project's [accessible-writing rules](REDACTION-ACCESSIBLE.md).
Structure, defined terms, short steps and image descriptions apply those guidelines.
No verified school level, trial with a child or full compliance is claimed.

## Understand both problems

A **gallery** gathers cards and images for examining candidates.
A **candidate** is a signal to check, not a confirmed discovery.
A **SHA-256 hash** is a code calculated from file contents.
A **declaration** is the information expected in a report; it can be incorrect.

Two frame identifiers can designate the same local copy.
They must then declare the same hash. The program must not ignore the second declaration.

![Fictional diagram: two identifiers pointing to the same copy must have consistent hashes; contradictions are refused before output](../images/schema-galerie-c3.svg)

**Read without the image.** A and B point to the same copy.
If their declared hashes are identical, the declaration is consistent.
If they differ, the gallery is refused before its folder is created.
The diagram is invented; it does not represent private observations.

The second problem concerned a **relative path**, written from the current folder.
The program accepted that path but later failed while building the card link.
It now reuses the already checked absolute path.
An **absolute path** gives the complete location. The local link is prepared before output.
The convention remains that of the current folder; the path is not silently interpreted from another folder.

## Repeat the example without an image

You need Python 3.12 or newer and a repository copy.
The [getting-started guide](DEMARRER-DE-ZERO.md) explains preparation.
The example uses only tools supplied with Python.

1. Open the repository folder.
2. Open PowerShell in that folder.
3. Run:

```powershell
python examples/check_gallery_integrity.py
```

The program prints JSON text: named fields and their values.
Expected results:

| Field | Value | Simple reading |
|---|---|---|
| `repeated_consistent_copy` | `accepted` | The same copy keeps a consistent hash. |
| `conflicting_declaration` | `refused` | A different hash for that copy is refused. |
| `deferred_copy_content` | `not_verified` | A deferred copy's content has not been verified. |

Return code `0` means these fictional decisions match expectations.
No photograph, source disk or network is used.
The exercise checks labels in memory; it does not calculate a real image's hash.

**Small check.** Does a consistent declaration prove the file is intact?
Expected answer: no. Its contents must also be read and their actual hash compared when the file is used.

## Understand deferred media

**Deferred media** are images or animations whose production is postponed.
Their cards retain positions and available information.
The program checks declared-hash format and contradictions for every copy referenced by cards.
It reads pixels and actual hashes only for copies used in produced media.
The summary therefore distinguishes checked declarations from actually verified copies.
Copies not referenced by cards are outside this check.

## Resolve an error

| Problem | Useful action |
|---|---|
| Python or the example cannot be found | Review installation, the current folder and repository version. |
| Incorrect declared hash | Find the value in the verified manifest; do not invent a code. |
| Conflicting hashes | Check both declarations and their provenance before restarting. |
| Path outside the local folder | Use the authorized local copy; do not point to originals. |

Do not modify photographs to make hashes match.
A reading or drawing error can still interrupt gallery creation.
C3 corrects the two inputs described here; it does not promise complete output after every possible failure.

## Publication scope

The standalone registry, its tests and this example are public.
The [integration patch](../patches/r29-c3-integration.patch) and its [hash manifest](../patches/r29-c3-integration.json) describe two local-pilot files.
Their starting files are not yet public: the patch alone does not reconstruct them.
The connection is checked locally; full public reproduction remains C5.
The public version remains `0.16.0-alpha.1`. No astronomical threshold or result changes.

For someone whose test environment is already prepared:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_gallery_integrity.py -q
```

Writing rules distinguish WCAG criterion 3.1.5, at AAA level, from the educational goal for ages 10 and up.
The reference guide preserves CAN-ASC-3.1:2025, current and updated 2027–2028 Québec guidelines, and Simple French.
