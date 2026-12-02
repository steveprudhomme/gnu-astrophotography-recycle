# Contribute

[Version française](CONTRIBUTING.md).

Documentation is mainly French; English mirrors are added in batches. Module, field and interface names are in English to support international contributions. Translations are welcome.

For every new page and revised section, follow the [accessible writing guide](docs/en/REDACTION-ACCESSIBLE.md).
It provides references, practical rules and evidence to retain.
Explain technical words when first used. Give one action per step and state the expected result.
Add a text description for each figure.
Identify checks that are still missing: a writing guide does not prove full compliance or a reading level.

## Goal / Produce / Submit / Wait / Repeat

1. **Goal**: open an issue describing the problem, intended use, phase and a verifiable result. For a method change, describe assumptions and references before implementation.
2. **Produce**: create a short-lived branch from `main`. Make a focused change, its documentation and the necessary tests. Use reproducible synthetic cases.
3. **Submit**: open a pull request linked to the issue. Explain the result, validation, effects on formats and the provenance and licences of additions.
4. **Wait**: allow time for review. Answer questions and provide missing information. Changes affecting measurements require scientific review.
5. **Repeat**: correct the change, rerun useful checks and submit again.

## Version a delivery

For upcoming deliveries, follow [SemVer and the project's procedure](VERSIONING.en.md).
Describe effects on public commands and contracts, choose the appropriate version change and keep [French CHANGELOG](CHANGELOG.md) and [English CHANGELOG](CHANGELOG.en.md) updated.
Check that `VERSION` is equivalent to the package's Python version and the installed version.
Never replace a published tag or release. Work-package numbers are not application versions.

## Report a problem

Provide the version or commit, Windows/Python versions, operation, expected result, error and an anonymised minimal case.
Remove private paths, coordinates, identifiers, addresses and raw headers.
Do not attach a personal FITS file without an explicit publication decision and a rights check.

An ordinary issue cannot validate an astronomical candidate: provide diagnostics and apply the scientific protocol.

## Rights and quality

By proposing a contribution, confirm that you have the necessary rights and accept `GPL-3.0-or-later` for the relevant original content.
Each person retains their rights; no blanket assignment is requested.
Preserve third-party notices and document any new dependency before integration.

Prefer small interfaces and explicit exchange files.
Do not add circular dependencies, implicit downloads, telemetry or changes to inputs.
Inventory tests use `pytest`; run `python -m pytest -q` from the project root.
Their scope is described in [VALIDATION-PILOTE.md (French)](docs/VALIDATION-PILOTE.md).

Before coding a new work package, detail its steps in `ROADMAP.md` and commit the plan.
Document operations in [TUTORIEL.md (French)](docs/TUTORIEL.md), with explanatory images or actual results from synthetic data.
Update other affected Markdown files. Persistent working rules are in [AGENTS.md (French)](AGENTS.md), with an [informative English mirror](AGENTS.en.md).

Keep discussions respectful. Critique methods and results without personal attacks.
The maintainer explains decisions and records technical disagreements.
