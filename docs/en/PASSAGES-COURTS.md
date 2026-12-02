# Understanding short passages

[Version française](../PASSAGES-COURTS.md)

**C5 update.** The diagnostic is now integrated into the [complete pilot](CONTRAT-FOUILLE-ARCHIVES.md).
References to the patch and preparatory version below preserve the C4 history.

This R29-C4 guide explains a retained limitation of the experimental profile. It is written for beginners, aiming to be useful from age 10.
It follows the project's [accessible writing rules](../REDACTION-ACCESSIBLE.md), without claiming a certified reading level, testing with children or complete compliance.

## 1. Understand the case

A **window** groups several exposures. A **frame** is an exposure image.
A **detection** is a position found in an image. It can also be noise or a star.
A **seed** is a pair of positions used to propose a motion.
The profile then applies other checks. A seed is not an identification.

Our synthetic example has six frames at 0, 10, 20, 30, 40 and 100 seconds.
A point appears only in the first three frames. It moves two pixels over twenty seconds.
A **pixel** is one cell of an image. These are declared seconds, with no qualification of a real clock.

![Synthetic bilingual diagram: detections at 0, 10 and 20 seconds within a 100-second window; the minimum seed pair span is 50 seconds](../images/schema-passages-courts.svg)

**Read without the image.** The window spans 100 seconds. The frozen rule requires a pair separated by at least half that duration: 50 seconds.
The three detections span only 20 seconds. No pair meets this rule.
The engine therefore proposes no hypothesis in this case, despite the three positions.
The drawing explains invented times; it is neither a photograph nor a screenshot.

## 2. Read the result without overstating it

`search_complete=True` means that the hypotheses in the configured domain were examined.
It does not mean that every possible moving object was searched for or recovered.
The new `temporal_seed_domain` field makes this limitation visible.

| Field | Meaning |
|---|---|
| `minimum_seed_span_seconds` | Minimum duration between the two seed frames. |
| `admissible_seed_frame_pairs` | Nonempty frame pairs allowed by the time rule alone. |
| `temporally_excluded_pairs` | Number of those pairs excluded by that rule. |
| `geometric_hypotheses_not_counted` | This diagnostic does not count the position combinations actually tested. |

An allowed frame pair can still be rejected because of speed, shape, support count or fit quality.
Multiple detections in one frame do not become multiple frame pairs.
The diagnostic measures neither a discovery probability nor real detection sensitivity.

## 3. Repeat the public example

You need Python 3.12 or later and a copy of the repository.
The [getting-started path](../DEMARRER-DE-ZERO.md) explains preparation; its English translation is planned separately.
This exercise uses only Python's standard tools, without FITS files, network or USB access.

1. Open the repository folder.
2. Open PowerShell in that folder.
3. Run:

```powershell
python examples/check_short_passage_coverage.py
```

The program prints two JSON diagnostics: text with named fields.

| Synthetic case | Allowed pairs | Excluded pairs |
|---|---|---|
| Short passage: 0, 10, 20 s | `[]` | 3 |
| Boundary case: 0, 25, 50 s | `[[0, 2]]` | 2 |

In the second case, the full window still spans 100 seconds.
The first-to-third-frame pair reaches exactly 50 seconds, so it is allowed.
Indices start at zero. `[0, 2]` denotes the first and third frames.
The program exits with code `0` when the diagnostics match expectations.
It does not search positions. Local integration tests exercise the actual engine separately.

**Quick check.** Why can the short passage be missed despite appearing in three frames?
Expected answer: no pair of its positions spans the required 50 seconds.

## 4. Understand errors and limitations

If Python cannot be found, review installation and reopen PowerShell.
If the example cannot be found, check the current folder and repository version.
Times must be finite and strictly increasing. Detection counts must be nonnegative integers.
An invalid input causes an explicit refusal, without observations or external requests.

C4 preserves the miss: it lowers no threshold and creates no new association.
A different window policy or profile needs its own plan and comparison.
The short and boundary cases are tested with point and diffuse profiles, including shifted time origins.
Previous candidates, scores and hypothesis counts are compared on synthetic catalogues reserved for this check.
This internal review is not independent scientific validation.

## 5. Publication scope

The standalone diagnostic, its tests and example are public.
The [local patch](../patches/r29-c4-integration.patch) and its [hash manifest](../patches/r29-c4-integration.json) describe two files of the unfinished engine.
The complete starting files are not public yet; full reproduction of the integration remains part of C5.
The public version stays at `0.16.0-alpha.1`, and the profiles remain frozen.
The new diagnostic has French and English comments; project-wide bilingual coverage is planned separately.

For readers who have already prepared the test environment:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_time_coverage.py -q
```

The structure, defined terms, alternative text and figure description follow the project's writing guidance.
WCAG criterion 3.1.5 is AAA; the age-10 teaching goal is separate. The reference guide retains CAN-ASC-3.1:2025, current and updated 2027–2028 Quebec educational guidance, and Simple French.
