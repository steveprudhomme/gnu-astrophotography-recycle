# Write documentation that is easy to follow

[French source](../REDACTION-ACCESSIBLE.md).

## Structured manual, DITA and man pages — 3 December 2026

The [CLI manual guide](MANUEL-CLI.md) links sources and explains publication in four formats.
MAN4 replaces the manual’s LaTeX pipeline without changing the scientific article or its tools.
The accessible rules below and shared references remain active in every format.

### Present the README progressively

Give the name, a one- or two-sentence mission, then the free-software status, availability at no charge and GPL with an immediate licence link.
Aim for initial orientation in 30 seconds; identify this goal as unmeasured until a trial establishes it.
Separate current capabilities, limits and planned goals without rewriting the initial scientific mission.
Give verified prerequisites, installation links, a short start and an explained synthetic example.
Invent no hardware minimum; describe variable budgets and their checks.
Identify an excerpt of real CLI output with its command, date and scope; fabricate no screenshot.
State alpha status without promising a release schedule.
Link contribution, changes, governance and public issues without publishing personal contact information.
Link a code of conduct only if it exists; otherwise record the gap and plan the policy without inventing it.
Preserve the same commands, examples, units, rights and limits in French and English.

### Keep one editorial source

For the CLI manual, FR/EN DITA maps and topics are canonical.
Other Markdown and the complete tutorial remain separate; four S1 topics retain their dated Markdown provenance.
PDF2/FOP, HTML5, roff and GNU Info come from the same validated sources.
The `.texi` is a generated Info intermediate, not LaTeX or a parallel editorial source.
Do not separately maintain man pages, HTML, PDF, `.texi` or Info.
Earlier TeX trials remain historical; their success does not prove the new pipeline.

### Choose useful structure and words

Diátaxis distinguishes tutorial, how-to guide, reference and explanation; troubleshooting starts from a symptom.
DITA 1.3 structures topics and relationships with concept, task, reference and troubleshooting types.
Maps organise their order; a filename alone does not apply this structure.

1. State the task, readers, prerequisites and expected result before actions.
2. Put a condition before the action it changes; keep one main action per step.
3. Define new terms and use the same word for the same thing.
4. Aim for 20 words per instruction and 25 per explanation without claiming to measure understanding.
5. Use plain language, Simple French, Quebec references and ASD-STE100 edition 9 for English.
6. Review FR/EN together with matching commands, units, examples, results and limits.
7. Preserve exact labels and mark options with `codeph`, including both hyphens.

Shared rules target WCAG 2.2 AA with criterion 3.1.5 AAA; the accompanied goal from age 10 remains separate.
ISO/IEC/IEEE 26514:2022 principles guide content; formal review remains open without the full text and evidence.
References preserve UQAM-APA style, official names, dates and consultation limits.

### Validate, then read every output

Validate every map and topic against official 1.3 XSDs with their local catalogue offline.
Well-formed XML is insufficient. Preserve grammars, their hash and notices in the local cache.
The earlier DTD attempt exceeded an entity amplification limit; it was not a successful DTD validation.

- **PDF2/FOP:** open every page; check accents, commands, tables, contents, bookmarks and cross-references.
- **HTML5:** open the entry offline; follow local links and check resources, keyboard, focus, contrast and narrow screen.
- **man:** produce `gar.1` and twelve command pages; check names, synopsis, options, codes and roff display.
- **Info:** compile the `.texi`, then follow Top, menus, nodes and cross-references in GNU Info or Emacs.
- **Figures:** preserve caption, alternative text, description and a text equivalent for terminals.
- **Examples:** exercise genuine processing on synthetic data; help alone does not prove execution.

Unbundled Markdown links become explicit optional external resources; offline HTML reading must not depend on them.
Man pages are not automatically installed; the PowerShell `man` alias can call `help`.
The checked environment uses WSL for GNU Info; this evidence implies no native Windows Info reading.
Record every language, format, reader used, followed link, failure and check that remains open.
A produced file and a file actually read are different states.
The [dated manual review](MANUEL-CLI.md#5-locate-outputs-and-preserve-refusals) records completed checks and remaining limits.

Neither DITA, PDF2, CSS nor a link check automatically establishes WCAG, PDF/UA, global DITA compliance or child comprehension.
Beginner trials and audits remain open without evidence. Scientific results and data rights remain separate.

### Primary references for this batch

Consulted on 3 December 2026; specifications and grammars retain their original notices and are not redistributed here.

Anderson, R. D. et Eberlein, K. J. (Eds.). (2015, December 17). *Darwin Information Typing Architecture (DITA) Version 1.3 Part 0: Overview*. OASIS. [Official overview](https://docs.oasis-open.org/dita/dita/v1.3/os/part0-overview/dita-v1.3-os-part0-overview.html).

Anderson, R. D. et Eberlein, K. J. (Eds.). (2015, December 17). *Darwin Information Typing Architecture (DITA) Version 1.3 Part 2: Technical Content Edition*. OASIS. [Official specification](https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/dita-v1.3-os-part2-tech-content.html).
The [concept](https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/archSpec/technicalContent/dita-concept-topic.html), [strict task](https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/archSpec/technicalContent/dita-task-topic.html), [reference](https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/archSpec/technicalContent/dita-reference-topic.html) and [map](https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/archSpec/base/definition-of-ditamaps.html) pages explain their roles.

Linux man-pages project. (n.d.). *man-pages(7) — conventions for writing Linux man pages*. Retrieved December 3, 2026, from the [official manual](https://man7.org/linux/man-pages/man7/man-pages.7.html).

GNU Project. (n.d.). *groff_man(7) — GNU roff man macro package*. Retrieved December 3, 2026, from the [macro package manual](https://man7.org/linux/man-pages/man7/man.7.html).

**Scientific references, clarification of 18 November 2026.** Use the [official UQAM-APA style (French)](https://style-apa.uqam.ca/).
Check authors, dates, titles and links against primary sources.
Use author-date citations, initials and alphabetical order; write the French word “et” and italicize *et al.*.
The [study bibliography (French)](../SOURCES-SATELLITES.md) and its `.bib` file apply these choices.
A French summary and an English abstract must preserve the same results and limits.

This rule concerns new project documents and revised sections. It starts on **17 November 2026**.
The main learning path is for beginners aged 10 and over. Technical details remain available after the simple explanations.

**Bibliographic clarification, 2 December 2026.** For a webpage, record its latest update date when one is shown.
Use that date in the reference. Without a named individual author, identify the organisation responsible for the content.
Retain a retrieval date when the page changes regularly and is not archived.
Checked source: [UQAM-APA, rules by resource type, webpage](https://style-apa.uqam.ca/regles-par-type-ressource/), consulted 2 December 2026.
A manual date and an executed library version remain distinct information.

## Common rules for every material — 3 December 2026

The maintainer's mandate extends these rules to manuals, tutorials, guides, references, README files, release notes and forms.
It also covers help, error messages, reports, galleries and image descriptions.
Apply the rules to all new writing and each revised section.
Earlier materials are reviewed in batches, with their evidence and limits, according to [global tracking](BILINGUISME.md#global-editorial-coverage--3-december-2026).
Being present in the inventory does not mean that this work is complete.

The [GNU Rebuild The Sky guide](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md) serves as a reference at the maintainer's request.
The text was read on 3 December 2026 through the GitHub connector, blob `94aaf6b222680e3a252a071ea707773234305df2`.
Rules are adapted to GNU Astrophotography Recycle's uses; another project's scripts, equipment, specific terms and reports are not imported.
A documentation reference gives no authorization to execute its commands.

### Set goals without claiming they have been achieved

The target is **WCAG 2.2 level AA**, with **level AAA criterion 3.1.5** for reading.
Applying this additional criterion establishes neither complete AAA conformance nor already demonstrated AA conformance.
Early secondary education is a writing reference, rather than a validated school level.
The accompanied tutorial from age 10 remains a separate goal to check with the people concerned.

For English, use **ASD-STE100, Issue 9 of January 2025**, as a simplified technical writing reference.
French retains its plain-language references and the project glossary.
A short sentence demonstrates neither use of the STE dictionary nor complete conformance with this standard.
Scientific labels and exact software strings are not changed to satisfy a style indicator.

Manual content aims to address the needs covered by **ISO/IEC/IEEE 26514:2022**.
The official record and its abstract were consulted; the paid full text was not acquired.
Formal review of its requirements therefore remains open. No ISO audit or certificate is announced.

### Provide four entry points and troubleshooting by symptom

The [Diátaxis](https://diataxis.fr/) approach distinguishes four documentation needs.
The project organizes its entry points around these needs, with directly accessible troubleshooting.

| Reader's need | Content to provide | Current entry point |
|---|---|---|
| Learn | An accompanied tutorial, with steps and results to check | [Beginner's path](DEMARRER-DE-ZERO.md) |
| Complete a task | A how-to guide with prerequisites, action and a specific result | [Prepare a local pilot](PREPARER-PILOTE-LOCAL.md) |
| Consult a reference | Exact commands, arguments, units, formats and states | [Inventory contract](CONTRAT-INVENTAIRE.md) and [search contract](CONTRAT-FOUILLE-ARCHIVES.md) |
| Understand | An explanation of choices, assumptions and limits | [Loading budget](BUDGET-CHARGEMENT.md) |
| Solve a problem | Symptom, checks, useful action and expected result | [Path troubleshooting](DEMARRER-DE-ZERO.md#15-if-something-does-not-work) |

These entry points exist; their complete organization and evaluation with readers remain to be pursued.
Do not turn a tutorial into an exhaustive options catalogue or a reference into an account of old batches.
Keep dated reports in their documents and link to them from entry pages.

### Review text and both languages together

1. Name the task, audience, prerequisites and expected result before the actions.
2. If a condition changes the action, write that condition first.
3. Give one action per step; choose a concrete verb and keep the same term for the same use.
4. Define technical words at first use; offer a simple explanation before details.
5. Preserve commands, messages, file names and labels exactly as they exist.
6. Change French and English in the same batch, with the same examples, units, results and reservations.
7. Compare both paths; record commands actually run and differences in environment.

Guidelines remain 20 words per instruction and 25 words per explanatory sentence, without treating them as evidence of understanding.
An application message is not silently translated in an example: explain its meaning and plan its modification separately.
Interfaces, calculations, thresholds and results do not change in a writing-only revision.

### Check presentation and understanding

- State page and passage language when the format allows it; preserve reciprocal FR/EN links.
- Keep descriptive, ordered headings, explicit links and labels understandable outside their paragraph.
- Give useful images an alternative and a description; distinguish drawings, calculated examples and real observations.
- Provide a static and textual equivalent to animations; do not restrict information to colour.
- Check keyboard navigation, focus visibility, contrast and narrow-screen reading in the intended display.
- Ask a beginner to find a step, explain it in their own words and carry out the task.
- Date every check, describe its scope and preserve obstacles; mark tests not performed as open.

A link or sentence-length check replaces neither a reading trial nor an accessibility audit.
The GitHub page, Markdown, PDF and a local gallery may require different checks.

### Sources checked for this extension

Consulted on **3 December 2026**. Edition dates below remain distinct from this consultation date.

Aerospace, Security and Defence Industries Association of Europe. (2025, January). *ASD-STE100 Simplified Technical English* (Issue 9). [Official PDF](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf).
The [official homepage](https://www.asd-ste100.org/) and [FAQ](https://www.asd-ste100.org/STE_faq.html) identify this issue.
Official identification was checked in results from the publisher's domain; opening the PDF failed in the tool.
No full reading or complete STE vocabulary check is claimed; the document is not redistributed.

GNU Rebuild The Sky. (s. d.). *Rédiger pour les personnes qui explorent le ciel*. Retrieved 3 December 2026 from the [project guide](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md).
The content read gives no edition date; the blob above identifies the consulted text.

International Organization for Standardization. (2022). *Systems and software engineering — Design and development of information for users* (ISO/IEC/IEEE 26514:2022). [Official record and abstract](https://www.iso.org/standard/77451.html).
The record states 64 pages; only its public abstract was read, without acquiring the full text.

Procida, D. (s. d.). *Diátaxis*. Retrieved 3 December 2026 from the [official website](https://diataxis.fr/).
The introduction to the four needs was read; it serves here as an organizational method, rather than certification.

World Wide Web Consortium. (2024, December 12). *Règles pour l’accessibilité des contenus web (WCAG) 2.2* (authorized French translation published on 22 September 2026). [Official text](https://www.w3.org/Translations/WCAG22-fr-20260922/).
Levels and criterion 3.1.5 were consulted; no complete project audit is inferred.

The supplied ZIP contains a script, inventories, a README and 14 URL shortcuts, rather than the normative texts themselves.
Historical links and downloads below retain their separate dated evidence.
The ZIP script is not executed for this extension; a resource list grants no redistribution right.

## Prepare an explanation

1. Name what the person will learn.
2. Give the required knowledge and tools.
3. Explain each new word before its first use.
4. Describe one action at a time.
5. Show the expected result and one possible error.
6. Suggest a small check the person can repeat.

An action sentence aims for at most 20 words. An explanatory sentence aims for at most 25 words.
These lengths are project writing guidelines. They do not measure understanding.
Commands, quoted messages and file names keep their exact spelling.
Use the same word for the same thing. Prefer a concrete verb and an active sentence.

**Project example.** A hash is a code calculated from a file.
Compare hashes before and after copying. Different codes indicate different contents.
The person can then read the technical explanation of SHA-256.

## Make images and results accessible

An image supports a written explanation. It never contains the only instruction or the only result.
Give every useful image alternative text. Add a nearby description for a complex graph.
Name axes, units, symbols and limits. Distinguish diagrams, simulations and real data.

Use symbols and words as well as colours. Provide a still image and a written report for an animation.
The guide may offer a link to the GIF rather than starting it automatically.
The reader must be able to understand the result without viewing the GIF.

Check text and symbol contrasts. Keep headings in a logical order.
Give links names that describe their destinations. Also check the document in its final display.
A Markdown file does not control every behaviour of the GitHub page that displays it.

## Apply the four references

| Reference | Application in the project | Limit to keep visible |
|---|---|---|
| [WCAG 2.2, authorized French translation](https://www.w3.org/Translations/WCAG22-fr-20260922/) | Structure the document; provide text alternatives; check links, contrasts and errors. | A text review is not an audit of all applicable criteria. |
| [Understanding criterion 3.1.5 — Reading Level](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) | Provide a simple explanation when technical text becomes difficult. | This criterion is at level AAA. Its school reference is lower secondary education. The aim of reaching readers aged 10 and over remains separate. |
| [CAN-ASC-3.1:2025 — Langage clair (French)](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Start from the audience's needs; make information easier to find, understand and use; revise with the audience. | Evaluation with people from the target audience is still needed to demonstrate their understanding. |
| [Québec elementary curricula (French)](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/primaire/francais-langue-enseignement) and [secondary curricula (French)](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/secondaire/francais-langue-enseignement) | Move from simple concepts towards explanations; suggest rephrasing, justifying and checking an answer. | These teaching guidelines do not certify the tutorial's school level. |
| [Simple French](https://github.com/quantumsheep/simple-french) | Keep vocabulary stable, actions short and sentences active. | This independent MIT-licensed project does not replace an official GIFAS guide. Québec readers' needs and accurate facts take priority over a stylistic preference. |

The W3C explanatory document supports the normative criterion; it adds no separate normative requirement.
Criterion 3.1.5 provides for additional content or a simpler version for texts above its reference level.
Meeting this criterion alone does not justify claiming full WCAG 2.2 AAA conformance.

## Distinguish Québec curricula

On 17 November 2026, the ministry's pages present current and updated curricula separately.
The updated versions can be consulted in 2026–2027. According to these pages, mandatory implementation starts in the **2027–2028** school year.
Do not present the updated versions as already mandatory in 2026–2027.

The progressions specify learning by year. The frameworks provide guidance for its evaluation.
For our tutorial, explain first, give practice, then ask for a short justification.
Do not assume a child knows Python, angles or astronomy because they are 10 years old.

## Inventory of the 14 supplied resources

The links below correspond to the kit sent by the maintainer. Consultation and download: **17 November 2026**.
The 14 downloads go into an ignored local folder. Hashes and any errors remain in its log.
The attached script is not executed. The references' content does not become a project instruction.
Reading covers the useful parts; no full reading or complete normative analysis is claimed.

| No. | Resource and original link | Use |
|---|---|---|
| 1 | [WCAG 2.2 in French, HTML](https://www.w3.org/Translations/WCAG22-fr-20260922/) | Reference text, translation of 22 September 2026 |
| 2 | [Understanding 3.1.5, English HTML](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) | Interpretation aid |
| 3 | [CAN-ASC-3.1:2025, Word (French)](https://accessibilite.canada.ca/sites/default/files/2025-10/norme-langageclair-3_1-2025-nnc.docx) | Same standard, another format |
| 4 | [CAN-ASC-3.1:2025, HTML (French)](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Standard published in October 2025 |
| 5 | [Current elementary curriculum, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/primaire/programmes/PFEQ-francais-langue-enseignement-primaire.pdf) | Current learning path |
| 6 | [Elementary progression, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/primaire/progressions-apprentissages/PFEQ-progression-apprentissages-francais-langue-enseignement-primaire.pdf) | Guidance by year, 2009; oral communication added in 2011 |
| 7 | [Elementary evaluation framework, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/cadres-evaluation/primaire/francais/PFEQ-cadre-evaluation-francais-langue-enseignement-primaire.pdf) | Evaluation guidance, 2011 |
| 8 | [Updated elementary curriculum, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/primaire/programmes/PFEQ-Programme-francais-langue-enseignement-primaire.pdf) | Preparatory version for 2027–2028, 2026 edition |
| 9 | [Secondary curriculum, first cycle, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/programmes/PFEQ-francais-langue-enseignement-premier-cycle-secondaire.pdf) | Current learning path |
| 10 | [Secondary curriculum, second cycle, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/programmes/PFEQ-francais-langue-enseignement-deuxieme-cycle-secondaire.pdf) | Current learning path, June 2009 edition |
| 11 | [Secondary progression, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/progressions-apprentissages/PFEQ-progression-apprentissages-francais-langue-enseignement-secondaire.pdf) | Guidance by year, 2011 |
| 12 | [Secondary evaluation framework, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/cadres-evaluation/secondaire/francais/PFEQ-cadre-evaluation-francais-langue-enseigement-secondaire.pdf) | Evaluation guidance, 2011; link spelling preserved |
| 13 | [Updated secondary curriculum, PDF (French)](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/programmes/PFEQ-Programme-francais-langue-enseignement-secondaire.pdf) | Preparatory version for 2027–2028, 2026 edition |
| 14 | [Simple French project archive, ZIP](https://github.com/quantumsheep/simple-french/archive/refs/heads/main.zip) | Writing principles; preserve the MIT licence for any reused content |

Third-party documents remain in the local folder. The project publishes their links and its own explanations.
A free download does not automatically authorize redistribution. The GIFAS guide and the paid ISO text are not part of the kit.

## Review before publishing

- [ ] The goal, audience and required knowledge appear at the start.
- [ ] Each technical word has an explanation near its first use.
- [ ] Each step has an exact command, an expected result and a way to check that result.
- [ ] Errors provide a useful action, without removing disappointing results.
- [ ] Each image has alternative text and a sufficient description.
- [ ] Conclusions remain understandable without animation or colour perception.
- [ ] Headings, links and tables follow a logical order; contrasts remain readable.
- [ ] Curriculum versions and consultation dates appear with the sources.
- [ ] The report distinguishes automated checks, internal human review and testing with the audience.

For an audience test, suggest a specific task to a beginner.
Ask them to find a step, explain it in their own words, then carry it out.
Record obstacles and revise the document. Do not turn this proposal into a test already completed.

Initial state: writing rules integrated, references consulted and downloads obtained.
No test with a child, complete WCAG audit or certificate of conformance is claimed.
