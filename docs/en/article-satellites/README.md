# Scientific article — a citizen-science study

[Version française](../../article-satellites/README.md).

The [article PDF (French, with an English abstract)](../../article-satellites/article.pdf) presents three plausible matches with known satellites.
It starts with a French summary and an **English abstract**, with the same results and limits.
The manuscript has not been peer reviewed. The author must review it before any submission.
Mentioning the clubs does not imply their endorsement of the study.

Sources are [article.tex (French manuscript)](../../article-satellites/article.tex) and [references.bib](../../article-satellites/references.bib).
Citations follow **UQAM-APA**, with explicit French adaptations of `biblatex-apa`.
The word “et” connects authors; *et al.* appears in italics.
References are sorted by author, with initials, dates and verified links.
Evolving pages give a consultation date. A missing date remains “s. d.”.
See also [readable Markdown references](../SOURCES-SATELLITES.md).

The text covers the question, competing hypotheses, data, method and results.
It describes limits, citizen contributions, rights and AI assistance.
Funding and conflicts of interest remain for the author to confirm before submission.
Photographs are real and authorized. Lines, charts and diagrams are identified calculations.
Figure descriptions are also available in the [tutorial from scratch](../REPRODUIRE-SATELLITES.md).

## Rebuild the PDF

This part is optional for repeating the FITS analysis.
Install [TeX Live](https://www.tug.org/texlive/) with XeLaTeX, Biber, `biblatex-apa`, French Babel and TeX Gyre fonts.
From the repository root, run in PowerShell:

```powershell
powershell -File .\scripts\build-satellite-article.ps1
```

The script runs XeLaTeX, Biber, then two XeLaTeX passes.
Intermediate files stay in `local/article-build`.
The final PDF replaces only `docs/article-satellites/article.pdf`.
If a command is unknown, check that the TeX Live tools folder is in `PATH`.
The script installs nothing and downloads no astronomical data.

Before publishing a new version, open every PDF page.
Check accents, tables, captions, links and all references.
Keep the change log; do not turn a hypothesis into confirmed identity without evidence.
