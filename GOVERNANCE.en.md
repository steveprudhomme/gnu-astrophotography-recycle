# Governance

[Version française](GOVERNANCE.md).

## Proposed responsibilities

| Role | Responsibility | Initial assignment |
|---|---|---|
| Founder / maintainer | Direction, versions, review and reasoned decisions | Steve Prud'Homme — [steveprudhomme](https://github.com/steveprudhomme) |
| Scientific lead | Methods, uncertainties, validation | To be filled |
| Contributors | Changes and validation evidence | Community |

The maintainer may hold several roles at the start.
This concentration of responsibility is explicit; independent validation will be sought before claiming scientific fitness.

Architecture decisions are proposed in an issue, discussed, then recorded in the documentation with their status and rationale.
A rejection decision must be explained.
Method or format changes require a dedicated pull request.
Published measurements must remain reproducible with their original version.

An inconclusive diagnostic is a result to preserve.
The 0.3 timing check distinguishes consistent metadata from a scientifically qualified clock.
Evidence and private reports are not implicitly published with software versions.

The 0.4 WCS diagnostic preserves the same distinction.
Numerical consistency of a subset of parameters and astrometric validation are different results.
Information not collected is not replaced with an assumed solution.

`main` contains reviewed changes. It does not guarantee scientific fitness.
Before a delivery, check code, documents, licences and stated limitations.
Follow the [SemVer rules](VERSIONING.en.md) to choose a version and preserve versions already published.
No delivery date is promised.

## GitHub creation plan

1. Choose the owning account or organisation and the maintainer's public identity.
2. Create the **public** `gnu-astrophotography-recycle` repository from the first publication. Do not generate another README or licence on GitHub.
3. Review all files and history before the first push. `.gitignore` does not protect a file already tracked by Git.
4. Publish the documentation foundation. Proposed description: “Local scientific reuse of Seestar S50 FITS archives — GPL-3.0-or-later — Alpha”.
5. Enable Issues. Add the labels `documentation`, `science`, `bug`, `phase-1`, `phase-2`, `good first issue` and `needs-data`.
6. Create Phase 1 and Phase 2 milestones; use the roadmap's tasks. Do not put real FITS files or private parameters in issues.
7. Configure `main` rules according to the account's capabilities: review before merging, no force pushes and required checks once those checks exist. Do not require a check that does not yet exist.
8. Add continuous integration with the first module. Run external contributions without secrets or write privileges. Avoid using `pull_request_target` to execute contributor code.
9. Publish versions with corresponding source code, third-party notices and a changelog. Review the list of authorised people whenever someone joins or leaves.

**Current status as of December 2, 2026.** The repository has been public since November 15.
The development version is [0.17.0-alpha.3](VERSION), without creating a tag or release.
The [changelog (French)](CHANGELOG.md) summarises changes.
The [roadmap (French)](ROADMAP.md) preserves historical plans and evidence.

Work package 23 uses three agents, with internal coordination and review. Its plan is published before code.
The slow-moving profile is separate; historical engines and results remain intact.
This work package passed 594 tests. Its workflow is reproduced from clean commit `6f9950f`.

The reserved trials remain partial: each fictional background recovers 5/12 additions and misses the planned criterion.
One fictional background also reveals an ambiguity in registration orientation.
The real backgrounds recover 6/12, then 9/12 additions, without a proposed natural candidate.
These results do not qualify scientific sensitivity or an object's identity.

Work package 24 adds a diagnostic without a new search on real images, plus an irregular fictional test scene.
It preserves the three missed bright additions and their insufficient nearby support.
Orientations in the new scene pass the generation check; its bright-object criteria remain unmet.
This work package passed 620 tests. Historical thresholds and engines remain unchanged.

Work package 25 traces detector decisions on existing fictional derivatives, without a new track search.
The six initial absences have no nearby local maximum, despite a response above the threshold.
The ten following images have a nearby retained centre. Recorded positions and scores are preserved.
This work package passed 638 tests. The numerical diagnostic is not scientific qualification.

Work package 26 compares a new detector with a smaller neighbourhood, keeping the brightness threshold and historical engines unchanged.
Both reserved fictional backgrounds recover their six bright additions, without false synthetic candidates or lost recoveries.
Results on real backgrounds remain unchanged, without a new natural candidate. This work package passed 668 tests.
The coordinator performs the review; no independent validation is claimed.

Work package 27 extends the trial to four preselected windows: 32 distinct frames from two sessions of the same field.
Alignments and both searches are available; every series gives zero candidates with each profile.
No threshold, engine or historical result changes. No natural positive control is available yet.
This work package passed 689 tests. The coordinator's review remains internal.

Work package 28 prepares a control using a comet mentioned by the maintainer.
A request limited to its name and eight dates is explicitly authorised; responses remain private.
The reference remains geocentric, with UTC assumed. Eight intact copies retain their historical-contract refusal.
The reference speed is also outside the preserved domain. No engine, threshold or header is changed.
No natural positive control is validated. The coordinator's review remains internal.
The final suite has 728 passing tests. The workflow is reproduced offline from clean commit `f189c22`.

Analyses use verified local copies. Selected sources are read only to copy them.
New real-observation details remain private.
The five real media already authorised retain their CC0 licence and hashes.
New public figures and all tests use synthetic data.

The [accessible writing rules (French)](docs/REDACTION-ACCESSIBLE.md) apply to new documents and revised sections.
The tutorial explains operations with images and descriptions. No full WCAG audit or child-user test is claimed.

Times, the absolute error budget, photometry and performance on real moving objects still require qualification.
Branch rules and continuous integration still need configuration.
A local commit does not prove remote publication: also check the GitHub commit, following the [tutorial (French)](docs/TUTORIEL.md#14-mettre-à-jour-github-et-vérifier-la-publication).
