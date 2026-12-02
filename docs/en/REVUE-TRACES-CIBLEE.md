# Examining two series before processing the whole archive

[Version française](../REVUE-TRACES-CIBLEE.md).

This page explains the targeted examination of series 3 and 4. Work on the 16 frames is complete.
The large search remains stopped.
Since the authorization of November 18, 2026, only the sixteen selected frames are public with their headers.
The [real journal](../../JOURNAL-CANDIDATS.en.md), [complete tutorial](REPRODUIRE-SATELLITES.md) and [illustrated manuscript](article-satellites/README.md) supplement this page.
The example below remains entirely fictional. Other archives remain private.

You can reproduce the fictional example below with Python and the project code.
You need neither the telescope, personal photos nor an account with an astronomical service.

## 1. Understanding what we seek

A **trail** is an elongated shape visible in an image.
A **plausible match** is a calculated passage resembling this trail in direction, position and possible time.
This is not enough to confirm the object's identity.

The targeted review contains four trails retained after visual inspection of the 16 frames.
Three give plausible orbital matches. The fourth is very faint and remains unidentified.
The other twelve frames have no clear additional trail in this review. This does not prove an absence of a passage.

## 2. Separating proposals from real objects

The supplementary search adds signal along several possible lines.
It preserves the parameters published before the trial: angles every 0.5 degrees, minimum support and a robust accumulator threshold.
Its score expresses contrast internal to the calculation; it is not a probability.

Fictional controls recover the bright and faint lines. Their noise-only image proposes no line.
On the real data, however, the supplement produces 935 proposals, including edges and star residuals.
These are not 935 objects. Visual selection and native measurement remain necessary.
Parameters are not adjusted to remove these proposals after examining the results.

## 3. Measuring in the actual pixels

Aligned views help locate changes. Measurements of the four trails then use native pixels.
Reserved stars check the link between the two series; they are not used to fit this model.
Initial lines are chosen visually before the new orbital comparison.
These guided measurements are not a blind validation of the detector.

A trail cut off by the field edge does not necessarily indicate the start or end of the exposure.
Its visible length must therefore not automatically be divided by the exposure duration to calculate a speed.

## 4. Comparing with a consistent height

A map elevation and a height used in an orbital calculation may have different references.
This trial's conversion locally uses an NRCan HT2 grid distributed by PROJ.
No private coordinate is sent to the distributor: the complete grid is downloaded, then queried on the computer.

The conversion round trip is checked. This does not measure the exact ground elevation or telescope height.
The precise horizontal reference for the coordinates also remains to be confirmed.
Orbits, coordinates, hypothesis names and real figures remain private.

## 5. Understanding a compatible time range

Imagine a camera open for ten seconds.
An object crosses its entire field between the third and fifth seconds after the time recorded in the file.
If the actual start is too late, the camera misses the entrance. If it is too early, it closes before the exit.

Let us call the actual exposure start minus the recorded time the **offset**.
In this fictional example, the compatible offset ranges from minus five to plus three seconds.
This range assumes that identity, trajectory and geometry are correct.
It does not represent a certified clock error margin.

![Three entirely fictional cases and the intersection of their compatible time ranges](../images/exemple-intervalles-fictifs.svg)

**Read without the image.** Fictional case A accepts −5 to +3 seconds; B accepts −6 to +1.
Their common part is −5 to +1. The separate case C accepts −4 to +2.
The three cases therefore leave −4 to +1 seconds. These numbers are fictional, with no Seestar observation result.
Colour is not needed to understand: each bar has its bounds written on it.

## 6. Repeating this example on your computer

Open PowerShell at the project root. Check that the `examples` directory is present.
Use a new output name if you have already run the command.

```powershell
.\.venv\Scripts\python.exe examples/trace_time_intervals.py local/mon-exemple-intervalles-01.svg
```

The program displays the three ranges, their intersection and `clock_qualified: false`.
It creates the requested SVG diagram. Open this file to read the bars and their bounds.
Expected results are:

| Fictional stage | Common range |
|---|---|
| A and B | −5 to +1 seconds |
| A, B and C | −4 to +1 seconds |

The code uses only Python's standard library. It consults no real image or orbit.
It also checks the case of a passage too long to fit within the exposure.
If the output exists, it requests a new file instead of replacing the previous one.

## 7. Interpreting times in the real series

The three plausible passages allow a similar conditional calculation, preserved in the private report.
Two passages serve for the first calculation; a third separate passage checks its consistency.
This check shares the catalogue and geometry. It has already been examined: it is not a blind or independent validation of the clock.

The UTC and exposure-start hypothesis remains compatible with these passages.
Midpoint and end conventions are also calculated, without assuming that firmware times are already accurate.
Orbital errors, geometry, times and site data prevent complete time qualification.
A filename and FITS time may share the same clock; their agreement provides no independent reference.

## 8. Stopping at the right place

The private gallery contains the 16 frames, four records, measured lines and any predictions.
Figures distinguish actual photos from calculated annotations. Hashes of the 16 FITS remain identical.
Prototypes and their limits are preserved; this examination does not modify the historical engine or the paused general implementation.

**Stopped before the large search.** This review does not launch it or provide either a confirmed identity or clock qualification.
The general application batch remains unfinished. No new published version, tag or release is created by this documentary closure.

Consult the [tutorial](TUTORIEL.md#41-finish-targeted-review-before-the-general-search),
the [geodetic sources (French)](../SOURCES.md#hauteurs-et-intervalles-de-la-revue-ciblée)
and the [time protocol](PROTOCOLE-QUALIFICATION-TEMPS.md) for future stages.
