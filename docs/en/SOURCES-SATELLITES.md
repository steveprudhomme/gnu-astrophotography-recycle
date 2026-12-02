# Study references — UQAM-APA

[Version française](../SOURCES-SATELLITES.md).

The following references follow UQAM's adaptation of APA's 7th edition.
Names are arranged alphabetically. People are named using their initials.
In the text, three or more authors become, for example, Rood *et al.* (2022).
Evolving pages were consulted on **18 November 2026**.
The PDF bibliography comes from [references.bib](../article-satellites/references.bib).

Astropy Project. (s. d.). *Working with Earth satellites using Astropy Coordinates*. Retrieved 18 November 2026 from [Astropy documentation](https://docs.astropy.org/en/stable/coordinates/satellites.html).

Club d’Astronomie Bois de Belle-Rivière-Mirabel. (s. d.). *Club d’astronomie Bois de Belle-Rivière-Mirabel*. Retrieved 18 November 2026 from [its earlier official website](https://cabbrm.wordpress.com/).

European Citizen Science Association. (2015). *Ten principles of citizen science*. [https://doi.org/10.17605/OSF.IO/XPR2N](https://doi.org/10.17605/OSF.IO/XPR2N).

IAU CPS SatHub. (s. d.). *SatChecker ephemeris API documentation*. Retrieved 18 November 2026 from [SatChecker documentation](https://satchecker.readthedocs.io/en/latest/).

IAU FITS Working Group. (2018). *Definition of the Flexible Image Transport System (FITS): Version 4.0*. [FITS normative document](https://fits.gsfc.nasa.gov/standard40/fits_standard40aa-le.pdf).

PROJ contributors. (s. d.). *Canadian transformation grids: ca_nrc_README.txt*. Retrieved 18 November 2026 from [the Canadian grids notice](https://cdn.proj.org/ca_nrc_README.txt).

Ressources naturelles Canada. (s. d.). *Canadian Digital Elevation Model: Product specifications*. [Official terrain-model specifications](https://download-telecharger.services.geo.ca/pub/nrcan_rncan/elevation/cdem_mnec/doc/CDEM_product_specs.pdf).

Rood, W., Wijnen, T. et Stuik, R. (2022). Automated satellite detection and sky-position extraction in astronomical images. In *Proceedings of the Advanced Maui Optical and Space Surveillance Technologies Conference*. [Primary AMOS record and abstract](https://amostech.space/year/2022/automated-satellite-detection-and-sky-position-extraction-in-astronomical-images/).

Société d’Astronomie de Montréal. (s. d.). *La Société d’Astronomie de Montréal*. Retrieved 18 November 2026 from [its official website](https://www.lasam.ca/).

Université du Québec à Montréal, Service des bibliothèques. (s. d.). *Style UQAM-APA*. Retrieved 18 November 2026 from [the official UQAM-APA guide](https://style-apa.uqam.ca/).

Vallado, D. A., Crawford, P., Hujsak, R. et Kelso, T. S. (2006). Revisiting Spacetrack Report #3. In *AIAA/AAS Astrodynamics Specialist Conference and Exhibit*. American Institute of Aeronautics and Astronautics. [https://doi.org/10.2514/6.2006-6753](https://doi.org/10.2514/6.2006-6753).

## What these sources contribute

AMOS inspires a family of methods. Its performance is not transferred to Seestar.
The text presents our guided study, not a complete reproduction of the AMOS pipeline.
SGP4 and Astropy document propagation and the reference frames used.
FITS describes the format; it does not certify Seestar's clock.
ECSA provides participation and sharing principles; no certification is claimed.
The two club websites verify names, not the author's private membership.

## Numerical references for reproduction

The SatChecker request uses `epoch=2460938.5`, `per_page=2000`, `format=json`, with page numbering starting at 1.
The [historical public receipt](../../examples/data/seestar-series34/orbital-provenance.json) gives the endpoint and counts.
The historical raw catalogue has SHA-256 hash:

```text
ce11532b3fdfc9eb54fd34fb0b2ed00319d9b70adce386f14b774a11ebab3db3
```

The grid is [ca_nrc_HT2_2010v70.tif](https://cdn.proj.org/ca_nrc_HT2_2010v70.tif).
Its SHA-256 hash is:

```text
5033fa377cb734a99a849b11bf6f8e99ec998b131224969f00f22f966456b773
```

The catalogue and grid are not redistributed under the images' licence.
Responses may evolve. Keep downloads and receipts to allow an exact rerun.
Verified UQAM references include [in-text citations](https://style-apa.uqam.ca/dans-le-texte/) and [bibliography](https://style-apa.uqam.ca/dans-la-bibliographie/) pages.
