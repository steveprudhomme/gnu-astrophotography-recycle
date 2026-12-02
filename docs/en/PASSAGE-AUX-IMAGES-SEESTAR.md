# When should we try Seestar S50 images?

[Version française](../PASSAGE-AUX-IMAGES-SEESTAR.md).

**The first pilot on eight real Seestar frames is now complete: seven accepted alignments, a completed search with zero candidates, and a real before/after GIF published under CC0.** [Batch 15](PREPARER-SERIE-SEESTAR.md) prepared the copies and [batch 16](PILOTE-MOBILES-SEESTAR.md) analysed them using an adapted intensity path and reserved checks. This first trial does not qualify detection performance or scientific measurements.

![Three milestones for preparing the real pilot and then scientific measurements](../images/passage-seestar-pilote.png)

*Conceptual diagram, not a measurement or screenshot. The first two stages have now been completed for eight frames; measurement qualification remains open.*

## What already uses observations

The project has already used Seestar data for inventory, metadata diagnostics, registration and comparisons on stars, with private reports and preserved source files. The earlier sample of **three frames and one stack** remains preserved; a new series of **eight individual frames** supplements it. These preparations are not a validated search for moving objects; previous checks are described in the [pilot protocol (French)](../VALIDATION-PILOTE.md).

Batch 14, which allocated the checks, had read only the manifest and documents. Batch 15 then used authorization to read the drive for the eight selected copies; audits and previews worked on these copies without writing to the drive.

## Two concrete stages leading to the first real trial

| Stage | Work | Condition for proceeding |
|---|---|---|
| Prepare the series — done | Eight frames selected from the manifest, copied and checked locally | Byte identity and observed configuration checked; scientific quality not inferred |
| Real exploratory pilot — done | 2×2 intensity path, alignment and search, before/after GIF | Seven accepted models; zero candidates at the specified thresholds, private reports and intact copies |

The prepared series enabled this first trial without further USB access. This search detected no moving object; this result demonstrates neither the absence of an object nor sufficient sensitivity for all possible moving objects.

## Series to prepare

For a first trial, aim for **at least eight successive individual frames of the same field**, with compatible dimensions, mode and configuration, rather than a collection of attractive images or stacks alone. Eight is a starting target for this project, rather than a scientific standard. The current association engine requires at least five temporal detections to form a trajectory, and the fictional recipe works with eight images; three frames are therefore insufficient to reproduce this chain.

The following must be checked on local copies:

- presence of all selected frames, hashes and integrity; duplicates and excluded images preserved in the report;
- consistency of the field and reference, number and coverage of fitting and check stars;
- actual pixel type: Bayer mosaic, mono or RGB, saturation and processing already applied; define the detection path and return to native coordinates;
- image order and declared cadences, interruptions, ambiguous times and exclusions, without inventing a mid-exposure time;
- reading candidates in successive images, artefacts and known objects, before any astronomical interpretation.

The local inventory may indicate that a more complete session exists in the archives; it does not prove that its files are already copied and usable. No historical USB source must be opened automatically from a stored path. Any preparation of new copies must be planned in a separate batch, with a new local destination and the source drive strictly read-only, without a cache or report on it.

## Exploratory trials and scientific measurements are two different uses

| Use | What may be examined | Limits to retain |
|---|---|---|
| Local exploration | Motion in images, candidates, false signals, pixel positions and series order | No guaranteed candidate; signal origin requires human review |
| Speed and celestial-position measurements intended for science | Qualified astrometry and chronology, uncertainties, calibration and traceability | Independent time evidence and an error budget still needed |

A first trial may express motion in pixels per image or according to **declared** intervals, with the corresponding reservations. It must not announce a physical speed or exact UTC date from an unqualified clock. The [time campaign](CAMPAGNE-TEMPORELLE.md) remains necessary for uses requiring this precision; fictional trials do not replace it.

The command for synthetic images **must not receive relabelled real observations**. The new real analysis path is separate, with suitable provenance and limits; no `GARSYNTH` or fictional time is added to Seestar files. The [spatial control review](CONTROLES-SPATIAUX.md) sheds light on registration, but does not validate Bayer data, noise, calibrations or the telescope clock.

## What we decide after this batch

Preserve the first trial and its thresholds. [Batch 18](INJECTIONS-SEESTAR.md) measured conditional recovery of 10/36 additions on the copies' background, with the natural control unchanged. [Batch 19](DIAGNOSTIC-MANQUES.md) now explains the recorded limiting stage for the 26 misses: nine outside the speed range and 17 with fewer than five images containing a nearby position starting at detection, at both neighbourhoods. It does not prove a single physical cause. Future investigation of the detector's internal criteria or other profiles must be preregistered and checked on a separate dataset, without automatically lowering thresholds based on these results. No new archive is consulted; reports, distances, derivatives, coordinates, FITS and headers remain local, with the five authorized real media still published under CC0.

The maintainer reaffirmed authorization to publish real images as public examples under [CC0 1.0](images/reels/LICENCE.md), including the pilot GIF and its illustrations. They appear in the tutorial without private headers or metadata. This exception does not distribute FITS archives or reports. USB authorization remains exclusively read-only for project tools; no source file has been rewritten.

[Batch 20](TRACE-DETECTEUR.md) performs the preregistered internal investigation: the 136 replays of the 17 cases reproduce the frozen positions, with 115 images without a nearby raw maximum and 21 with a retained point at both radii. No nearby shape or margin rejection is observed; the absence of a maximum remains compatible with several causes that have not been distinguished. These 136 images are not independent trials. No new real series or injection, no changed threshold, no evidence of universal sensitivity. New traces remain local and new public figures come from an entirely fictional benchmark.

[Batch 21](ABSENCES-MAXIMA.md) follows the gates before maxima, on the same cohort: 105 circles have no response strictly exceeding the threshold, and ten have one without a nearby local maximum, with a recorded higher neighbour, at both radii. At 1.5 pixels, the first empty gate is local comparison in 69 situations and the threshold in 46; at 3 pixels, 47 and 68. These counts must not be added to the 105 threshold obstacles, because obstacles overlap. Changing the circle is not a new search setting and does not demonstrate a single physical cause. The 21 contextual retained centres remain unchanged; a seed may be outside the small circle while its centroid is inside. No new candidate or archive is added.

[Batch 22](MOBILES-REALISTES.md) reuses the initial background and sixteen new authorized copies, selected from the existing manifest and read only in `rb`. All three registrations are accepted, but the third block falls outside the injection contract (139.4 s >120 s), a refusal preserved without replacement. The two injectable contexts recover 5/18 and 4/18 additions respectively: 0/12 slow ones each, 2/2 technical controls each, and 3/4 then 2/4 at 900″/h. Natural controls identical at zero candidates, new details private. This result does not allow a general search for slow asteroids to be presented as validated; a separate protocol adapted to their domain and a natural positive control will remain necessary.
