# Candidate passage journal

[French source](JOURNAL-CANDIDATS.md).

Three passages of known satellites are proposed. **No identity is confirmed. No new satellite has been discovered.**

The journal preserves hypotheses, their evidence and their changes. An isolated numerical result is not enough to change a status.

Real data authorized under CC0: [sixteen FITS and manifest (French)](examples/data/seestar-series34/README.md).
Reproduction: [tutorial from scratch (French)](docs/REPRODUIRE-SATELLITES.md). Article: [LaTeX sources and PDF (French)](docs/article-satellites/README.md).

## The three initial entries

| Persistent identifier | Frame | Proposed satellite | NORAD | Median offset | Orientation | Status |
|---|---|---|---:|---:|---:|---|
| GAR-2026-0001 | S03-03 | KUIPER-00116 | 65153 | 60.1″ | 0.056° | Plausible, unconfirmed |
| GAR-2026-0002 | S03-08 | STARLINK-1301 | 45361 | 33.7″ | 0.057° | Plausible, unconfirmed |
| GAR-2026-0003 | S04-04 | CENTISPACE-1 S13 | 62582 | 29.7″ | 0.114° | Plausible, unconfirmed |

## GAR-2026-0001 — KUIPER-00116

**Declared date:** 2025-09-20T00:25:29.904624; UTC and exposure start are assumed, not qualified.
**Source:** [S03-03.fit](examples/data/seestar-series34/S03-03.fit), frame with a 10 s exposure.
**SHA-256 hash:** `c65b3d8fd631364201188f2afaaf14987911937187d4d7c280f7219a2e8fdce6`.

The match has a median cross-track offset of 60.05″ and an orientation difference of 0.0562°.
The orbital elements are about 0.104 day apart from the frame.
The measurement fits a line to native pixels. The streaks reach the field boundaries.

![Real excerpt without annotation, followed by measurement and orbital prediction](docs/images/satellites/S03-03-comparison.png)

**Read without the image.** The measured line and calculated passage have similar orientations, with a nonzero offset.
The dashed line represents the measurement; the solid line represents the prediction. The FITS remains intact.

**Other explanations to check:** another satellite, aircraft, meteor or artefact; no formal probability is assigned.
**To confirm:** independent qualification of time and geometry, orbital and instrumental uncertainties, and an additional check of the passage.

**History:** 18 November 2026, public creation from the targeted review and guided replay; status preserved.

## GAR-2026-0002 — STARLINK-1301

**Declared date:** 2025-09-20T00:50:36.029572; UTC and exposure start are assumed, not qualified.
**Source:** [S03-08.fit](examples/data/seestar-series34/S03-08.fit), frame with a 10 s exposure.
**SHA-256 hash:** `cae088746ab8387a1e00387afd647423f08092db76f87b1249a8b50c02acf980`.

The match has a median cross-track offset of 33.65″ and an orientation difference of 0.0567°.
The orbital elements are about 0.226 day apart from the frame.
The measurement fits a line to native pixels. The streaks reach the field boundaries.

![Real excerpt without annotation, followed by measurement and orbital prediction](docs/images/satellites/S03-08-comparison.png)

**Read without the image.** The measured line and calculated passage have similar orientations, with a nonzero offset.
The dashed line represents the measurement; the solid line represents the prediction. The FITS remains intact.

**Other explanations to check:** another satellite, aircraft, meteor or artefact; no formal probability is assigned.
**To confirm:** independent qualification of time and geometry, orbital and instrumental uncertainties, and an additional check of the passage.

**History:** 18 November 2026, public creation from the targeted review and guided replay; status preserved.

## GAR-2026-0003 — CENTISPACE-1 S13

**Declared date:** 2025-09-20T01:10:26.594465; UTC and exposure start are assumed, not qualified.
**Source:** [S04-04.fit](examples/data/seestar-series34/S04-04.fit), frame with a 10 s exposure.
**SHA-256 hash:** `3ca53f84a5566e98626c54f8304f65edba204c36487408607fde08038b9a9000`.

The match has a median cross-track offset of 29.74″ and an orientation difference of 0.1141°.
The orbital elements are about 0.434 day apart from the frame.
The measurement fits a line to native pixels. The streaks reach the field boundaries.

![Real excerpt without annotation, followed by measurement and orbital prediction](docs/images/satellites/S04-04-comparison.png)

**Read without the image.** The measured line and calculated passage have similar orientations, with a nonzero offset.
The dashed line represents the measurement; the solid line represents the prediction. The FITS remains intact.

**Other explanations to check:** another satellite, aircraft, meteor or artefact; no formal probability is assigned.
**To confirm:** independent qualification of time and geometry, orbital and instrumental uncertainties, and an additional check of the passage.

**History:** 18 November 2026, public creation from the targeted review and guided replay; status preserved.

## A streak that remains uncertain

`S04-01` is not one of the three retained associations. It remains faint and unidentified.
The first numerical match differs by 73.6° and about 2 904″; it is not a plausible association.
Its uncertainty is preserved in the structured file, without turning it into a discovery.

## Update the journal

1. Keep the initial identifier. Do not reassign it to another passage.
2. Add a date, the new evidence, its author and the reason for the change.
3. Keep previous statuses and reasons for rejection.
4. Distinguish candidate, plausible association, confirmed identification and a possible new object.
5. Declare a confirmation or discovery only with appropriate evidence and checks.

Structured data are in [journal/candidates.json](journal/candidates.json).
The [full report](journal/study-results.json) preserves the four classifications, measurements and environment.
The large search remains paused. This journal is neither a scientific submission nor independent validation.
