# Local working sample 1.0

[Version française](../CONTRAT-WORKSET.md).

`gar workset` reads an explicit JSON selection, copies files using read-only source access, then works only on copies. No recursive archive traversal, moving, deletion, repair or writing on source storage is performed.

## Selection and destination

Selection has `selection_schema_version` equal to `1.0` and a `files` list. Each entry contains `source`, an absolute path, and optionally `expected_sha256`, a historical hash of 64 lowercase hexadecimal characters. Annotations such as `role` may document the choice. Real paths make this document private: keep it in `local/`.

Sources must be regular files without links or junctions in their paths. Repeated sources and malformed hashes are rejected. Destination must be new and strictly inside this project's `local/` directory; paths escaping through junctions are rejected. This boundary deliberately prevents placing copies or reports on external storage.

Copy names start with a selection number, avoiding name collisions between folders. No existing file is overwritten. An error may leave a partial folder with `success: false` and a diagnostic: do not use it as a validated batch, then rerun into a new folder. No automatic source or output cleanup is undertaken.

## Byte checks

For each file: calculate SHA-256 before copying, compare historical hash if supplied, stream-copy using `rb` into a new file, then compare copy hash and reread source hash. Source size and modification date are also checked during copying. The copy is hashed again after header collection.

This verifies content at checked instants, without locking archives or guaranteeing their future state. Work on an inactive archive. Historical comparison is optional: a previously unhashed stack benefits from immediate comparisons, but lacks preservation evidence dating to an old inventory.

## Headers and WCS model

`workset.json` preserves every Astropy-interpreted card for each HDU of every copy: order, keyword, value, type, comment and card text image. Files `headers/*.hdr` contain a text representation of the header, including comments and history. This is a library representation, not a promise of physical byte-for-byte extraction; the exact FITS copy remains complete evidence, with its hash.

Images are not resaved. If primary axes are declared, Astropy attempts a two-axis model from the complete header and copy's HDU context (`relax=True`, `fix=False`). Distortions and library-normalized units are reported, with warnings and errors. Library defaults are not presented as keywords written in the original.

Construction may consult WCS context data within the copy; no star measurement, coordinate transformation, plate solving or catalogue comparison is performed. `scientifically_validated` and `sky_coordinates_computed` remain false. A primary without declared axes does not support conclusions about every possible alternative solution.

## Usage

```powershell
.\.venv\Scripts\python.exe -m gar workset ".\local\selection.json" --output ".\local\echantillon-01"
```

Code `0`: copying and collection completed, without scientific certification. Code `1`: failed selection, integrity or processing. Products are private: FITS copies, `workset.json` and `headers/`.

The program does not silently choose a frame/stack association. Matching target, filter and frame count do not prove a stack's exact source list.

[Batch 15 series preparation (French)](../PREPARER-SERIE-SEESTAR.md) uses this contract unchanged: explicit selection from a local manifest, explicitly bound source root, then eight copies verified by `gar workset`. Its later audit opens only local copies and qualifies neither registration, time nor moving object. Two authorized real documentation renderings are identified separately under [CC0 (French notice)](../images/reels/LICENCE.md); workset and headers remain private.

References: [Astropy headers](https://docs.astropy.org/en/stable/io/fits/api/headers.html), [WCS construction](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html). Compatibility of inventory manifest 1.0 and its old diagnostics is preserved; complete headers are a separate product.
