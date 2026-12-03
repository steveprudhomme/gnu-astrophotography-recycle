# DITA manual publication — 3 December 2026 report

[Version française](VERIFICATION.md).

**Goal.** Choose a format and understand the checks completed before publication.
This report accompanies the manual; [DITA sources](../dita/en/manual.ditamap) remain the texts to edit.
The [preparation guide](../en/MANUEL-CLI.md) provides prerequisites, steps and troubleshooting.

## Rebuild both languages

From the root of a prepared copy, choose a destination that does not exist:

```powershell
powershell -File .\scripts\build-cli-manual.ps1 -Output .\local\manuals-man4-01
```

The command uses `.venv/Scripts/python.exe` and `local/doc-tools/manual-tools.json` by default.
Options `-Python` and `-ToolsConfig` select tools prepared elsewhere inside the permitted boundaries.
Verification uses a prepared environment, without claiming a fresh Windows installation.
A complete publication returns `0`. An incomplete publication returns a nonzero code and retains its evidence.
The program refuses an existing destination; keep previous trials.

## Open a product and understand its scope

| Language | Format and published path | Generation | Completed checks |
|---|---|---|---|
| FR | [PDF](fr/pdf/manual.pdf) | Successful, PDF2/FOP | 33 pages rendered and inspected; accents, commands, complete figure, embedded fonts; 28 bookmarks and links checked in the structure |
| EN | [PDF](en/pdf/manual.pdf) | Successful, PDF2/FOP | 33 pages rendered and inspected; commands, complete figure, embedded fonts; 28 bookmarks and links checked in the structure |
| FR | [HTML5](fr/html/index.html) | Successful, DITA-OT | Entry and topic opened offline; local links, image, keyboard, focus and width of 390 pixels checked |
| EN | [HTML5](en/html/index.html) | Successful, DITA-OT | Entry and topic opened offline; local links, image, keyboard, focus and width of 390 pixels checked |
| FR | [man](fr/man/man1/gar.1) | Successful, roff | Thirteen pages rendered by GNU groff; commands and tables displayed; warnings retained |
| EN | [man](en/man/man1/gar.1) | Successful, roff | Thirteen pages rendered by GNU groff; commands and tables displayed; warnings retained |
| FR | [GNU Info](fr/info/gar.info) | Successful, makeinfo | Opened in GNU Info; Top, menus and internal cross-reference followed |
| EN | [GNU Info](en/info/gar.info) | Successful, makeinfo | Opened in GNU Info; Top, menus and internal cross-reference followed |

Each command's man page is in the same folder as `gar.1`.
The `.texi` beside `.info` is a generated intermediate, not an editorial source.
Required HTML resources are local; external links remain optional.
For offline reading, download the entire HTML folder, not only `index.html`.

## Separate the evidence

- All 56 XML documents are well formed and valid against official OASIS DITA 1.3 XSDs.
- Hashes check the official ZIP and loaded grammar files; validation does not use the network.
- The 41 lightweight publisher tests use simulated tools; they do not establish actual rendering.
- A separate scenario executed the twelve actual commands on synthetic workshops, with their reports and refusals.
- The real publication command produced all eight outputs in a new folder, with unchanged inputs.
- DITA-OT 4.4.2 uses Apache FOP 2.11; GNU makeinfo/Info 7.1 and groff 1.23.0 run under WSL Ubuntu.
- Publication does not call LaTeX. The five protected scientific-article files remain identical.

Useful commands, tables and references from the former manuals were preserved in DITA.
Former TeX trials remain archived locally; their workflow was removed from the software manual.
This migration did not change scientific engines, thresholds or data.

## Retain the limits

The Chrome PDF reader was opened. PDF cross-references were also resolved and checked in their structure.
Interactive activation remains to be tested: the reader control tool was unavailable.
The PDFs are not tagged; no PDF/UA compliance is claimed.
Some running headers can name the next topic on a page that continues the previous one.
Content headings and the table of contents help locate the correct command.

Fourteen of 26 man pages produce a `cannot adjust line` warning related to long links.
Rendering succeeds; retain these warnings and widen the terminal if needed.
HTML trials remain partial; they do not replace a complete WCAG audit or a beginner trial.
Formal ISO/IEC/IEEE 26514:2022 review and testing with the target public remain open.
The accompanied reading goal from age 10 remains separate from WCAG criterion 3.1.5 AAA.

The [writing rules](../en/REDACTION-ACCESSIBLE.md) apply to every new section and both languages.
They combine plain language, explained vocabulary, short steps, described images and explicit checks.
