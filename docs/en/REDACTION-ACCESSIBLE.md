# Write documentation that is easy to follow

[French source](../REDACTION-ACCESSIBLE.md).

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
