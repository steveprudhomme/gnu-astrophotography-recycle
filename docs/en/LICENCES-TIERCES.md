# Preliminary licence audit and distribution procedure

[Version française](../LICENCES-TIERCES.md).

## Optional DITA manual tools — 3 December 2026

These tools build documentation; they are not dependencies of the scientific engine.
Prepared archives and fonts remain in `local/`, with their notices.
The [documentation lock](../../requirements/manual-tools.lock.json) lists official sources and hashes.

| Item | Use | Notice read in the local distribution |
|---|---|---|
| lxml 6.2.1 | XML and XSD validation | Three-clause BSD for lxml; native libraries retain their own notices |
| DITA-OT 4.4.2 and bundled Apache FOP | HTML5 and PDF2 | DITA-OT Apache 2.0 licence; also retain notices for bundled components |
| Temurin JRE 21.0.13.1+2 | Run DITA-OT | GPL version 2, Classpath clarification and notices for the relevant components |
| Noto Sans and Noto Sans Mono | PDF text and commands | SIL Open Font License 1.1; notices remain with cached fonts |
| Installed GNU Texinfo/Info and groff | Info compilation and terminal reading | Existing system tools; their distributions and notices remain separate |

The repository publishes original sources and generated manuals, not these third-party archives or executables.
Fonts embedded in a PDF retain their rights; they do not change the licence of the original text.
This inventory is not a complete audit of transitive dependencies or a future binary package.
The scientific article's LaTeX workflow remains separate and preserved.

## Satellite recipe — 18 November 2026

The optional recipe adds SGP4 2.27 and PyProj 3.8.0, declared MIT in installed distributions.
See [SGP4 2.27 and its reference example](https://pypi.org/project/sgp4/2.27/) and [the PyProj 3.8.0 licence](https://raw.githubusercontent.com/pyproj4/pyproj/3.8.0/LICENSE).
Pillow 13.0.0 declares MIT-CMU; see [its official notice](https://pillow.readthedocs.io/en/stable/about.html#license).
These libraries are installed separately. The repository does not redistribute their wheels or executables.
Requirements for a future portable distribution remain separate.

The manuscript uses installed TeX Live, BibLaTeX and TeX Gyre/Latin Modern fonts.
Their licences remain specific to their components; text and illustrations do not relicense them.
The GUST Font License is provided in TeX Live font documentation.
TeX programs and complete font files are not attached to the repository.
Geodetic grids and the orbital catalogue are obtained from their providers, under their own rights.
The [maintainer's sixteen FITS files](../../examples/data/seestar-series34/README.en.md) and [authorized figures](images/satellites/LICENCE.md) have a separate CC0 notice.

## Historical preliminary audit of the base

State on 15 November 2026: official sources consulted and first development combination specified in `requirements/dev-tested.txt`. Transitive dependencies, native wheels and the portable package have not yet undergone an exhaustive redistribution audit. A main licence does not cover every obligation of embedded components. Conclusions below are guidance to confirm against exact artifacts.

| Item | Official evidence | Considered compatibility / action |
|---|---|---|
| Python | [Python copyright](https://www.python.org/doc/copyright/) | Modern versions declared GPL-compatible; preserve PSF licence and historical notices |
| Astropy | [Official repository licence](https://raw.githubusercontent.com/astropy/astropy/main/LICENSE.rst) | BSD-3-Clause; preserve notices, conditions and disclaimer |
| Photutils | [Official licence](https://docs.astropy.org/projects/photutils/en/latest/development/license.html) | BSD-3-Clause; same obligations, check dependencies |
| NumPy | [Official licence](https://numpy.org/doc/stable/license.html) | BSD-3-Clause; also check BLAS/LAPACK and other selected-wheel components |
| Matplotlib | [Licence and embedded components](https://matplotlib.org/stable/project/license.html) | PSF-derived Matplotlib licence; preserve notices and additional licences; summarize changes if necessary |
| ExifTool, optional | [Official README](https://raw.githubusercontent.com/exiftool/exiftool/master/README), [LICENSE](https://raw.githubusercontent.com/exiftool/exiftool/master/LICENSE) | README: choice under Perl terms, Artistic or GPL; current LICENSE file: GPL v3. Resolve exact-distribution terms before integration, including Perl and modules; no Artistic version assumed |

Using permissive components within a GPL collection does not remove their notices or change their original licences. ExifTool is excluded from the initial base: Astropy handles FITS reading.

## Audit each version

1. Select the Python version and lock compatible Windows x64 packages with their hashes; include transitive dependencies and distributed build tools.
2. Produce a bill of materials: name, version, origin, hash, declared licence, observed licence files, role and redistribution destination. PyPI metadata names are only a starting point.
3. Examine actual wheel contents, runtime and any portable-package creation tool, including native libraries, fonts and resources. List exceptions and multiple licences.
4. Check every redistribution condition and compatibility with the chosen GPL v3. An unknown or incompatible licence blocks the affected distribution; replace or remove the item.
5. Assemble `THIRD_PARTY_NOTICES` and a licence folder containing required texts. Do not produce a notice today implying that unselected versions have been audited.
6. Provide corresponding application-version source and required materials for redistributed components according to their licences. Document building, changes and how sources are supplied.
7. Review catalogue, ephemeris and astrometric-index terms separately: open access does not mean redistribution is authorized. Prefer explicit acquisition when rehosting is not authorized.
8. Archive the audit report and its approval with the version; automatically flag every new dependency or licence change.

An automatic check does not replace reading conditions. Ambiguity will be documented and resolved before distribution, rather than declared compatible by default.

## Dependencies added for stellar checks

Photutils 3.1.1 and SciPy 1.18.1 are used in the development environment (Python ≥3.12). Photutils retains its BSD 3-clause licence; SciPy announces a [modified BSD licence](https://scipy.org/about/). This does not replace auditing native wheel components. No binary of these libraries is redistributed by this batch. Gaia data and their acknowledgement obligations are separate from the code licence; the real excerpt and request are not included in Git.

Registration 0.7 reuses these libraries without a new scientific dependency. Optional PNG rendering uses Matplotlib already mentioned above; application SVGs do not depend on it. Project generators, tests and plotting scripts carry GPL-3.0-or-later and the copyright holder. No binary package or real catalogue is delivered in this batch.

Gaia frame checking 0.8 does not change this base. The generator's Gaia-shaped columns are entirely fictional; no real excerpt or third-party binary is redistributed. This preliminary audit remains separate from a full native-wheel or portable-distribution audit.

Timing preparation 0.9 retains the existing base; no new scientific package or binary is redistributed. FITS and GUM texts are linked, without copying their PDFs into the repository. Project figures and examples are original, conceptual or synthetic; optional PNG rendering reuses Matplotlib.

Prototype 0.10 preserves the existing scientific engine and separately specifies figure tools: Matplotlib 3.10.8 and Pillow 13.0.0 in `requirements/figures-tested.txt`. Pillow announces an [MIT-CMU licence](https://pillow.readthedocs.io/en/stable/about.html#license); retain notices in any redistribution. Native libraries and transitive dependencies are not exhaustively audited here. No binary of these packages enters Git; public images and the GIF are original outputs from fictional data.

The batch 12 limits benchmark changes neither engine nor dependencies. New recipes and tests carry the same GPL-3.0-or-later notice and copyright holder; figures are original outputs from local synthetic data. No wheel, real archive or native library is added to the repository. A complete redistribution audit remains separate from this trial.

The batch 13 registration/moving-object recipe reuses the same packages and stays within this scope. New Python sources carry GPL-3.0-or-later and the copyright holder; figures and GIF use the project's synthetic pixels and measurements, without external media. No third-party binary is redistributed and an exhaustive native-wheel audit remains to be done.

The batch 14 spatial-partition work changes no dependencies. Its new sources and tests are GPL-3.0-or-later with the copyright holder; conceptual diagram, images and GIF are original outputs calculated locally. No observation medium, binary package or catalogue is published. The experimental result does not replace a redistribution audit for the future portable package.

## Real project images authorized under CC0

The maintainer explicitly authorized publication on 17 November 2026 of the two PNGs listed in [images/reels/LICENCE.md](images/reels/LICENCE.md) under **CC0 1.0 Universal**. Their notice specifies the person making them available, provenance and rendering, exact scope and PNG hashes, with links to the [CC0 summary](https://creativecommons.org/publicdomain/zero/1.0/) and [legal text](https://creativecommons.org/publicdomain/zero/1.0/legalcode). Official sources distinguish CC0, a holder's dedication, from the Public Domain Mark, which identifies a work already free of known copyright restrictions.

This project-image exception does not relicense code or other GPL-3.0-or-later documents, and does not distribute FITS, headers or reports. Matplotlib/Pillow produce rendering and remove PNG metadata; no new dependency or binary distribution is added. Batch 15 tests remain synthetic, including simulation of the real-distribution branch.

The batch 16 pilot retains installed dependencies. `scipy.ndimage.map_coordinates` serves only display interpolation; Matplotlib/Pillow make figures and GIF. Its three fictional media remain under the project's GPL terms. In batch 17, reaffirmed maintainer authorization adds the real GIF and two illustrations to the exact list of five [CC0 media](images/reels/LICENCE.md). Reports and FITS remain private. New Python sources carry the holder and GPL-3.0-or-later notice; no dependency is added.

Batch 18 injection/recovery reuses NumPy, frozen functions and existing drawing tools; no new dependency or binary distribution. Code and three entirely fictional new public figures are original project content under GPL-3.0-or-later. Derivatives and mixed animations on real backgrounds stay local, without extending the five-CC0-media list. Use of `.npy` without pickle adds no third-party catalogue or medium.

Batch 19 reuses these dependencies to diagnose frozen positions and draw them. Two Python recipes, tests and three new fictional public PNGs are original content under GPL-3.0-or-later, with the copyright holder in each source. No new dependency, third-party image or CC0-notice extension; mixed real thumbnails stay local.

Batch 20 calls installed Photutils 3.1.1 to trace its proposals and filters. Hashes identify the implementation used without redistributing the package or copying its source into the repository. Photutils retains its BSD three-clause licence; new recipes, tests, texts and original fictional project figures carry GPL-3.0-or-later. Tracing is not a full dependency-redistribution audit and does not change the five-CC0-media list.

Batch 21 reuses that library and its internal convolution, circular-maxima and equality functions, with sources identified by hashes. No package copy or new binary dependency is distributed. New recipes, tests and fictional illustrations are original project content under GPL-3.0-or-later, with the holder in each Python source. Five CC0 media remain unchanged; the summary remains separate from a complete redistribution audit.

Batch 22 reuses installed dependencies for a representative-motion recipe and figures from the new fictional benchmark. New original sources, tests and figures are GPL-3.0-or-later, with the holder in each Python file. Manufacturer and IMCCE pages are linked; no catalogue, third-party image, wheel or complete text is redistributed. No new real medium enters the CC0 notice.
