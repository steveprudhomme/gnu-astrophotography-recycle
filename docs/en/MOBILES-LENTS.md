# Try the slow-moving-object profile

[Version française](../MOBILES-LENTS.md).

This guide adds a new experimental search. It keeps the old engine and its results.
Plan [0f06368](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/0f063684ec85495f4497348d18cbac566d41a2ea) precedes the code.
Three agents prepare the profile, its checks and explanations. Their review remains internal to the project.

## Understand the goal from age 10

Imagine a tortoise in eight photos. If the photos are almost simultaneous, its position changes very little.
Spacing photos further apart lets you compare its start and finish more easily.
For points in the sky, we try eight photos spread over about 35 minutes here.

![The slow profile's five steps: prepare, add, search, compare and explain](../images/exemple-lents-etapes.svg)

**Diagram description.** The exercise has one photo every five minutes.
The program aligns stars and preserves that alignment.
It then creates additions whose paths we know.
Searching keeps answers closed. Assessment opens them after all searches finish.

This diagram explains a method. It represents neither an observation nor a screenshot.

## Learn useful words

| Word | Its meaning in this exercise |
|---|---|
| Native pixel | A cell in the original image |
| Reduced plane | A working image: each block of 2 × 2 cells becomes one average cell |
| Registration | A calculation placing stars from different photos in the same coordinate system |
| Candidate | A path proposed by the program before its identity is known |
| Control | A series without an added point, analysed with the same rules |
| Injection | Artificial addition of a point to a working copy |
| Answers | Known positions and velocities of added points |
| Hash | A code calculated from a file to check its content |

An **arcsecond** measures a very small angle in the sky. The symbol `″` represents it.
The speed `30″/h` means thirty arcseconds in one hour.
Here, nominal scale connects angle to image: about **2.393″ per native pixel**.
It comes from declared pixel size and focal length. This calculation does not calibrate observations.

In 35 minutes, expected displacements are about 2.44 pixels at 10″/h, 7.31 at 30″/h and 14.63 at 60″/h.
These numbers explain choosing a long comparison. They do not guarantee detection of a faint point or one hidden near a star.

## What changes in the new profile

The detector measuring bright points stays identical. Stellar registration also keeps its rules.
The new association searches for slow paths between these measurements. It does not first remove points near a fixed position.
Instead, it compares two explanations: “stays in the same place” and “advances steadily”.

The moving model must explain positions sufficiently better. Random discrepancies do not automatically become a displacement.
A result can remain ambiguous. Registration error can also resemble displacement.

| New profile rule | Value fixed before testing |
|---|---|
| Number of photos | Eight, distinct and in time order |
| Duration between first and last | From 1800 to 2700 declared seconds |
| Interval between photos | From 240 to 360 declared seconds |
| Proposed speed | From 5 to 120″/h, using nominal scale |
| Required measurements | At least six photos and 1800 seconds of support |
| Fitted displacement | At least 1.5 native pixels |
| Search radius around the path | 1.5 native pixels |
| Limits on path discrepancies | RMS ≤ 0.75 pixel and P95 ≤ 1.5 pixels |
| Maximum hypotheses | 100 000; exceeding this causes rejection |

**RMS** summarizes the size of path discrepancies. **P95** is the value that 95% of discrepancies do not exceed.
Support is the set of photos in which the candidate has a measurement.
The speed range is not sufficient: displacement and discrepancy rules must also be met.
Thus, announcing 5–120″/h is no guarantee across that entire range.
At 5″/h over 35 minutes, nominal displacement is about 1.22 native pixels.
This case does not exceed the 1.5-pixel limit and remains rejected by this rule.

### Explore the calculation further

The program forms hypotheses from two photos separated by at least half the total duration.
It associates the nearest measurement in each photo, then refits associations twice.
A final fit then measures path discrepancies.
It retains accepted hypotheses in deterministic order. Shared points serve deduplication.

For `n` measurements, `SSE_fixe` sums squared discrepancies from the fixed model.
`SSE_linéaire` sums squared discrepancies from the fitted path.
The new rule requires:

```text
(SSE_fixe - SSE_linéaire) / max(0,25² ; SSE_linéaire / (2*n - 4)) >= 25
```

The 0.25-pixel floor is an experimental choice fixed before testing.
This formula is not a calibrated measure of telescope uncertainty.
It does not eliminate all confusion or registration effects.

## Prepare the synthetic workshop

Start with the installation steps in [Build the application, step by step](DEMARRER-DE-ZERO.md).
Open PowerShell in the project folder. Use Python from `.venv`, with figure dependencies already installed.
All outputs below stay in `local/`. No USB connection is needed.

Choose unused output names. Keep old tests so you can compare them.
Copy one command line, then press Enter.

### 1. Create both backgrounds

```powershell
.\.venv\Scripts\python.exe examples/make_slow_motion_demo.py local/exercice-lents-fonds
```

The program creates two sets of eight entirely synthetic FITS images.
Seeds 2026112301 and 2026112302 fix their invented numbers.
Stars, noise, small rotation and drift do not come from private observations.
The program also prepares copies and registration models in each `baseline/` folder.

**Check:** open `local/exercice-lents-fonds/contexts.json`.
The assessment must preserve each context's status. Rejected registration stays visible; do not replace it with another seed.

### 2. Add points and keep answers

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py generate local/exercice-lents-fonds/context-s2026112301/baseline/baseline.json local/exercice-lents-injections-1
```

This command prepares thirteen series: one control and twelve separate additions.
The twelve cases combine three speeds, two amplitudes and two fixed paths.
Speeds are 10, 30 and 60″/h. Amplitudes are six or twelve times the reduced plane's initial noise.

A larger amplitude produces a brighter point in this model. This number is not a calibrated astronomical magnitude.
The model divides the point among seven positions during the declared exposure.
It represents an approximate streak and preserves model flux before masks.
It does not exactly simulate Seestar colour, photon noise or star shape.

**Check:** the folder contains `manifest.json` and `truth.json`.
The first describes series. The second contains answers; the next search does not read it.

### 3. Search without reading answers

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py analyze local/exercice-lents-injections-1/manifest.json local/exercice-lents-analyse-1
```

Searching measures points, applies frozen models and proposes candidates.
All lists are finished and their hashes preserved before answers are opened.
The file `analysis.json` describes analysed or unavailable series.

**Check:** consult this file. Keep rejections and their reasons.
A candidate remains a proposed path, even when searching finishes without error.

### 4. Compare candidates with answers

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py score local/exercice-lents-injections-1/manifest.json local/exercice-lents-injections-1/truth.json local/exercice-lents-analyse-1/analysis.json local/exercice-lents-score-1
```

Assessment opens answers after candidates are frozen.
To recover an addition, a candidate must have at least six measurements.
The RMS discrepancy from known positions must be at most one native pixel.
Velocity-vector error must be at most 0.0005 native pixel per declared second.

**Check:** read `score.json` and its assessment.
Count recovered, missed and unavailable additions separately. Also read the number of candidates in the control.
A candidate without a known match counts separately. On a real background, lack of a match does not prove it false.

### 5. Draw preserved results

```powershell
.\.venv\Scripts\python.exe examples/plot_slow_motions.py local/exercice-lents-score-1/score.json local/exercice-lents-figures-1
```

The drawing program checks links and hashes. It searches for no new candidate.
It produces a fixed assessment, a first view, an animation and the log `figures.json`.
A static comparison complements the animation's eight views.

**Check:** compare figure counts with those in `score.json`.
Animation playback speed is artificial. A view lasts 0.6 second; synthetic photos remain five minutes apart.

### 6. Repeat steps with the second background

Both backgrounds already exist. Run these four lines in order:

```powershell
.\.venv\Scripts\python.exe examples/slow_motion_profile.py generate local/exercice-lents-fonds/context-s2026112302/baseline/baseline.json local/exercice-lents-injections-2
.\.venv\Scripts\python.exe examples/slow_motion_profile.py analyze local/exercice-lents-injections-2/manifest.json local/exercice-lents-analyse-2
.\.venv\Scripts\python.exe examples/slow_motion_profile.py score local/exercice-lents-injections-2/manifest.json local/exercice-lents-injections-2/truth.json local/exercice-lents-analyse-2/analysis.json local/exercice-lents-score-2
.\.venv\Scripts\python.exe examples/plot_slow_motions.py local/exercice-lents-score-2/score.json local/exercice-lents-figures-2
```

**Small personal check:** explain why we keep a series without additions.
Answer: it shows what searching already proposes in the background without receiving our moving point.
Zero candidates in this control does not guarantee the program recovers all moving objects.

## Understand statuses and correct an error

| Situation | What it means | Useful action |
|---|---|---|
| Output already present | A test already uses this name | Choose a new name; keep the first test |
| Series too short | The slow profile lacks the required duration | Keep rejection; prepare a series meeting the new contract |
| Registration rejected | Checks do not permit using this context | Read the reason; do not lower limits to obtain a result |
| Different hash | A file linked to the result changes | Stop; find intact inputs or restart in a new output |
| Addition unavailable | The test cannot measure its recovery | Count separately; do not write “missed” or “no object” |
| Addition missed | The testable addition has no matched candidate | Keep the failure in the assessment |
| Unmatched candidate | The candidate matches no addition under the rules | Examine separately; assign no identity |

Exit code `1` signals an input or integrity error.
Code `2` preserves a rejection or unmet synthetic criterion at relevant steps.
Code `0` indicates completion of the procedure and its applicable checks. It does not certify scientific suitability.

## Read results without premature conclusions

Planned criteria require six bright additions recovered per held-out background and a control without candidates.
Faint and real tests remain descriptive. Failure of this criterion stays in the assessment, without changing parameters after results.
Two synthetic backgrounds do not give a universal detection probability.

### Results of both held-out synthetic backgrounds

The nine commands finish with codes `0, 0, 0, 2, 0, 0, 0, 2, 0`.
Both codes `2` come from assessment: the criterion of six bright additions is unmet.
The twelve additions remain testable in each background. No parameter changes after these results.

| Held-out background | Additions recovered | Bright recovered | Faint recovered | Missed | Unavailable | Control | Unmatched candidates |
|---|---:|---:|---:|---:|---:|---:|---:|
| Seed 2026112301 | 5/12 | 5/6 | 0/6 | 7 | 0 | 0 | 0 |
| Seed 2026112302 | 5/12 | 4/6 | 1/6 | 7 | 0 | 0 | 0 |

![Calculated assessment of the first synthetic background: five bright additions recovered out of six, none of six faint additions](../images/exemple-lents-bilan.png)

**Read the table without an image.** For the first background, both faint additions remain missed at each of the three speeds.
Among bright additions, the profile recovers one of two at 10″/h, two at 30″/h and two at 60″/h.
In the second background, bright counts are 1/2, 1/2 and 2/2.
Faint counts are 0/2, 0/2 and 1/2.

The new profile therefore recovers some slow displacements. It does not meet the fixed criterion on held-out backgrounds.
The result represents partial capability without overall positive validation.
Controls without candidates do not compensate for missed additions.

### Observe preselected examples

![First synthetic photo: control and three bright additions at speeds 10, 30 and 60 arcseconds per hour](../images/exemple-lents-premiere-vue.png)

The four panels show the control and three speeds for the first bright path.
A circle indicates the known added position after searching.
A cross `+` marks a measurement of the candidate matched by assessment.
The absence of a cross in a photo does not by itself prove why a measurement is missing.

![Eight synthetic photos of the example at 30 arcseconds per hour, with known circles and matched-candidate crosses](../images/exemple-lents-huit-vues.png)

**Description of eight views.** Photos run from 0 to 2100 synthetic seconds, in row order.
Circles follow the small added displacement. The matched candidate has measurements in some photos, marked with crosses.
Stars should keep their position after good registration.
However, the third view shows a different neighbourhood: this finding is preserved and explained below.

[Open the eight-photo synthetic animation](../images/exemple-lents-animation.gif).
This link is optional. Still images and preceding counts provide the necessary information without animation.
Playback uses 600 milliseconds per view without representing real frame durations.

The drawing program preserves hashes of the four media in `figures.json`.
Publication copies exactly the media from the first held-out background. No example replaces the fixed path after results.

### A visible registration ambiguity

The first synthetic background contains a regular star grid. Its symmetry permits another positional correspondence.
For the third photo, frozen registration accepts a rotation of about **179.859°**.
Yet the generator rotates this photo by only about **+0.143°**.
The expected inverse transformation is therefore close to **−0.143°**, not a half-turn.

This finding compares the preserved model with known generation, after analysis.
It shows registration accepted by internal checks can have an incorrect orientation on this grid.
The second background has no such half-turn in its seven models.
We correct neither models nor test bench after results.

Recovery remains conditional on the frozen models used for additions and searching.
This defect limits interpretation of the bench. By itself, it does not prove the cause of each missed addition.
A future protocol must control this ambiguity better without rewriting present results.

The coordinator also prepares two real series from the existing local manifest.
Selection chooses eight times close to `début + 300*k` seconds before viewing searches.
Only selected files may be copied read-only. Hashes before, copy and after must match.
No report, folder or cache is written to the medium. All subsequent analyses use local copies.

A real context can be rejected for duration or registration. This rejection remains a result.
New real details and mixed figures remain private. This guide's public illustrations are entirely synthetic.
The two sessions of the same field do not represent two independent nights.

### Results on both real backgrounds

| Local context | Additions recovered | Bright recovered | Faint recovered | Missed | Unavailable | Natural control | Unmatched |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 6/12 | 6/6 | 0/6 | 6 | 0 | 0 | 0 |
| B | 9/12 | 6/6 | 3/6 | 3 | 0 | 0 | 0 |

In B, the profile recovers one faint addition out of two at each of the three speeds.
Controls are identical to each context's starting search.
Both registrations are accepted. These artificial-addition results identify no natural object.
They do not replace the missed synthetic criterion, calibration or a natural positive control.

The sixteen selected copies preserve their hashes and source modification times.
Protected analyses do not touch the medium. The 838 monitored old files remain intact.
Guards record no FITS writing, old NPY derivative modification or external analysis connection.
Mixed real figures stay local; no new real media are published.

No known natural positive control is presumed available. No added object is a discovery.
Dating, scale and candidate identity are not qualified by this exercise.
The new profile remains experimental; general searching of archives still needs a decision based on results.

Writing rules and their sources appear in [Write documentation that is easy to follow](REDACTION-ACCESSIBLE.md).
The guide targets beginners from age 10. No comprehension test with a child or complete WCAG audit is claimed.

## Checks of the new guide

The 77 targeted tests pass in 23.37 seconds.
Development drawing succeeds with detection and association calls blocked.
The three public PNGs are inspected: titles, counts, markers and legends remain visible.
The GIF has eight views of 600 milliseconds each.
Dark text in the new tables has calculated contrast greater than 12:1 on both backgrounds.
This local colour check is not a WCAG audit of the whole page.

New-guide links and diagram XML are checked.
The first development drawing preserves its negative assessment; it does not replace both held-out backgrounds.
Held-out tests stay separate from development. No later tuning aims to turn their failure into success.

The full suite passes: **594 tests in 230.44 seconds**.
Reproduction from clean commit `6f9950f` preserves nine codes, results and four media for each background.
It also compares sixteen synthetic FITS, 104 derivatives and thirteen candidate reports per context.
Both real backgrounds reproduce 6/12 and 9/12 without medium access or repeated source copying.
The 571 files of the first test and 838 monitored old files remain intact.
This evidence of reproducible software does not certify scientific detection of all slow moving objects.
