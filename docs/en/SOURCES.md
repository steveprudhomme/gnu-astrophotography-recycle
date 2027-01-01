# Sources and status of claims

[Version française](../SOURCES.md).

The targeted study of 18 November 2026 has a [verified UQAM-APA bibliography](SOURCES-SATELLITES.md).
It covers methods, orbital references, citizen science and terms used by clubs.
The earlier dates below describe the history of other modules.

Official sources consulted on **15 November 2026**. Links labelled `stable`, `latest` and `main` can change; exact versions and hashes will be archived before validated development and distribution.

## Sources for the Seestar S50 trials

### Asteroids and synthetic tracking

- Shao, M., et al. (2014). Finding very small near-Earth asteroids using synthetic tracking. *The Astrophysical Journal, 782*, 1. [DOI](https://doi.org/10.1088/0004-637X/782/1/1).
- Heinze, A. N., Metchev, S., & Trollo, J. (2015). Digital tracking observations can discover asteroids 10 times fainter than conventional searches. *The Astronomical Journal, 150*, 125. [DOI](https://doi.org/10.1088/0004-6256/150/4/125).
- Zhai, C., et al. (2024). Near-Earth object observations using synthetic tracking. *Publications of the Astronomical Society of the Pacific, 136*, 034401. [DOI](https://doi.org/10.1088/1538-3873/ad23fc).

### Comets and photometry

- Hsieh, H. H., et al. (2012). Discovery of main-belt comet P/2006 VW139 by Pan-STARRS1. *The Astrophysical Journal Letters, 748*, L15. [DOI](https://doi.org/10.1088/2041-8205/748/1/L15).
- Pearce, A. (2026). Using the Seestar S50 for comet photometry. *The Comet’s Tale*, 44, p. 28. [Observation report](https://britastro.org/wp-content/uploads/2015/11/tail44.pdf#page=28).

Heinze et al. (2015), listed above, also informs the comet stacking trials.

### Artificial satellites and orbital debris

- Hickson, P. (2018). A fast algorithm for the detection of faint orbital debris tracks in optical images. *Advances in Space Research, 62*(11). [DOI](https://doi.org/10.1016/j.asr.2018.08.039).
- Smith, J. (2022). Automatic satellite identification in digital images. *Research Notes of the AAS, 6*, 234. [DOI](https://doi.org/10.3847/2515-5172/aca152).
- Yanagisawa, T., Nakajima, A., Kimura, T., Isobe, T., Futami, H., & Suzuki, M. (2002). Detection of small GEO debris by use of the stacking method. *Transactions of the Japan Society for Aeronautical and Space Sciences, 44*(146), 190–199. [DOI](https://doi.org/10.2322/tjsass.44.190).

[Requirements](DOSSIER-LANCEMENT.md#asteroid-requirements).

## Licence and identity

- [GPL v3, official plain text](https://www.gnu.org/licenses/gpl-3.0.txt): source of the file `COPYING`, without rewriting.
- [GNU guide to applying licences](https://www.gnu.org/licenses/gpl-howto.html): licence notices and headers; the project explicitly chooses “version 3 or later”.
- [Software evaluation for the GNU Project](https://www.gnu.org/help/evaluation.html): inclusion as a GNU package is a separate process from using the GPL. No official affiliation is claimed.
- [Third-party licence register](LICENCES-TIERCES.md): links to upstream projects' licences.

## FITS and instrument

- [NASA — FITS standard page](https://fits.gsfc.nasa.gov/fits_standard.html): reference for format, WCS and time representation; use the identified applicable version.
- [Astropy — FITS verification](https://docs.astropy.org/en/stable/io/fits/usage/verification.html): file checks; the project requires preserving originals even if a library can correct some deviations.
- [Astropy — times and dates](https://docs.astropy.org/en/stable/time/index.html): tools for time scales and conversions; conversion precision does not demonstrate instrumental clock accuracy.
- [ZWO — official S50 parameters](https://i.zwoastro.com/wp-content/uploads/2025/06/4a9ec16c2b004b518b414facc5eab5e5.pdf): IMX462 sensor, altazimuth mount and equatorial-mode support. This document does not prove which keywords or processing your FITS actually use.

## Acceptance of measurements

- [AAVSO — WebObs 2.0](https://archive.aavso.org/index.php/blog/webobs2): submission application, distinct from file format.
- [AAVSO — Extended File Format](https://archive.aavso.org/index.php/aavso-extended-file-format): format for numerical observations. The consulted page indicates version 1.2; do not call this format “WebObs 2.0”.
- [MPC — ADES](https://docs.minorplanetcenter.net/mpc-ops-docs/observations/ades-format/): XML/PSV representations and specific submission constraints; structural validation and acceptance are distinct.
- [MPC — reporting observations](https://docs.minorplanetcenter.net/mpc-ops-docs/astrometry/reporting-observations/): mid-exposure time according to the measurement, astrometric quality, multiple observations and observatory prerequisites.
- [ALCDEF — official specification](https://alcdef.org/docs/ALCDEF_Standard.pdf): asteroid photometric time series.

## What is established and what remains to be checked

| Topic | Status |
|---|---|
| Project name | Confirmed by the user: GNU Astrophotography Recycle |
| Windows 11, local operation, GPL and phases | Requirements from the prompts; not capabilities already delivered |
| Licence text | Downloaded officially; bytes preserved in COPYING |
| Libraries | Main licences consulted; versions and transitive dependencies not audited |
| S50 metadata, Bayer, calibrations, time and WCS | Keyword presence examined locally; actual processing, time accuracy and WCS validity remain to be qualified |
| Algorithms, thresholds and performance | Exploratory stellar checks and registration available, synthetic/public tests and a private pilot; absolute budgets and photometry remain to be developed |
| Suitability for AAVSO/MPC/ALCDEF | Later goal conditional on validation, not certification |

Preservation rules, module contracts, error budgets and injection checks are proposed engineering decisions. They must be tested against images and reviewed by scientific contributors. The scope favours Python/Windows/S50 as requested and does not claim to compare every existing solution.

## References for the first inventory

- [Astropy — opening FITS and reading options](https://docs.astropy.org/en/stable/io/fits/api/files.html) and [HDU units](https://docs.astropy.org/en/stable/io/fits/api/hdus.html): read-only access, traversing units and storage information. Behaviours actually used are covered by tests with installed version 7.2.0.
- [pytest — configuration](https://docs.pytest.org/en/stable/reference/customize.html): configuration of the test directory and source path.
- [NumPy 2.4.1 on PyPI](https://pypi.org/project/numpy/2.4.1/): replacement version chosen after the NumPy 2.4.0 withdrawal warning during installation. Direct development versions are recorded in `requirements/dev-tested.txt`; this is neither a complete dependency lock nor a redistribution audit.
- [Inventory contract 1.0](CONTRAT-INVENTAIRE.md) and [illustrated tutorial](TUTORIEL.md): actual behaviour, provenance, synthetic examples and limits.

## Indicative grouping

The [session contract 1.0](CONTRAT-SEANCES.md) defines engineering choices: exact metadata, separate folders and dates, configurable threshold, exclusion of copies and no time conversion. This grouping is not an astronomical submission standard. Its reference is behaviour covered by synthetic cases, not a promise to reconstruct the instrument's real nights. The tutorial's illustrated example comes from the public generator `examples/make_sessions_demo.py` and reports actually produced.

## Time diagnosis

The [timestamp contract](CONTRAT-HORODATAGES.md) references the FITS 4.0 standard and official Seestar/ZWO pages consulted on 15 November 2026. Standard defaults are distinguished from declarations and instrumental evidence. No accuracy applicable to the user's firmware was established in the sources examined; cases from other cameras are not transferred to the S50. Public plots come from the synthetic generator `examples/make_timing_demo.py` and reports actually produced, not personal observations.

## Community note on Seestar FITS

The [proposal note](../SEESTAR-S50-FITS-RECOMMENDATIONS.en.md) adds primary references: [FITS and Bayer interoperability in Siril](https://siril.readthedocs.io/en/stable/file-formats/FITS.html), [AAVSO DSLR guide](https://www.aavso.org/sites/default/files/publications_files/dslr_manual/AAVSO_DSLR_Observing_Manual_V1-4.pdf) and [FITS integrity-check conventions](https://science.data.nasa.gov/fits/documentation/conventions). These references explain practices; they do not prove a general S50 defect. Priorities and verification criteria are project proposals based on its scientific-reuse goal.

The [English version](../SEESTAR-S50-FITS-RECOMMENDATIONS.en.md) preserves the same references and limits; it is not an additional investigation of devices or firmware.

## WCS diagnosis on a partial manifest

The [WCS contract](CONTRAT-WCS.md) draws on the FITS 4.0 standard and official [Astropy WCS](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html) and [validation](https://docs.astropy.org/en/stable/wcs/validation.html) documentation. The module does not invoke WCS reconstruction by filling missing fields: it inspects a declared subset, using NumPy for the CD block. Categories, numerical thresholds and next actions are project diagnostic choices, not equivalents of measured astrometric residuals.

## Local copies and complete headers

The [workset contract](CONTRAT-WORKSET.md) uses the official [Header](https://docs.astropy.org/en/stable/io/fits/api/headers.html) and [WCS](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html) APIs. The new complete product is distinct from the partial manifest: WCS construction can now be attempted on copies with their HDU context. This remains model construction, not a catalogue comparison. Public plots come solely from the synthetic generator.

## Exploratory stellar comparison

Primary references: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html), [propagating proper motions with Astropy](https://docs.astropy.org/en/stable/coordinates/apply_space_motion.html), [Gaia astrometric solution](https://arxiv.org/abs/2012.03380) and the ESA Gaia archive for the DR3 extract. The [astrometric contract](CONTRAT-ASTROMETRIE.md) distinguishes published algorithms from exploratory thresholds chosen by this project. Acquisition was explicitly authorized, and the field query remains local with its hash.

## Relative registration on copies

APIs consulted on 16 November 2026: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html), [SciPy cKDTree](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.cKDTree.html) and [Astropy WCS](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html). Triangles, rigid fitting and thresholds in the [registration contract](CONTRAT-RECALAGE.md) are project choices, not instrumental prescriptions from these libraries. SIP-distortion serialization and separation of check stars are tested. Public plots are calculated from injections in `examples/make_registration_demo.py`; real-pilot figures are not published. No new catalogue or scientific package is acquired for this batch.

## Gaia check of frames

Primary documentation consulted on 16 November 2026: [Astropy — proper motions](https://docs.astropy.org/en/stable/coordinates/apply_space_motion.html), [matching, separations and offsets](https://docs.astropy.org/en/stable/coordinates/matchsep.html), [WCS](https://docs.astropy.org/en/stable/api/astropy.wcs.WCS.html). The `stable` pages now describe a later version; the project remains tested with Astropy 7.2.0. The [Gaia frame contract](CONTRAT-GAIA-POSES.md) fixes the project's exploratory thresholds and limits of independence, selection and uncertainty. Public positions and figures come from the synthetic generator `examples/make_gaia_frames_demo.py` with known bias, without acquiring additional Gaia observations. Pilot references are those already cached locally.

## Prepare time evidence

Primary references consulted on 16 November 2026: [FITS 4.0, section 9 and table 35](https://fits.gsfc.nasa.gov/standard40/fits_standard40aa-le.pdf), [Rots et al., FITS time representations](https://arxiv.org/abs/1409.7583), [Astropy, opening FITS](https://docs.astropy.org/en/stable/io/fits/api/files.html) and [JCGM 100:2008, GUM](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf), sections 5–6 for uncertainties and correlations. The [evidence contract](CONTRAT-PREUVES-TEMPS.md) describes deliberately limited diagnoses; the [protocol](PROTOCOLE-QUALIFICATION-TEMPS.md) distinguishes normative prescriptions, preparation for a future test and project choices. The list of eight requirements and proposed 30 repetitions are not S50 instrumental standards. No new synchronization evidence applicable to its firmware or old archives is claimed. Public figures come from the synthetic generator or an explicitly identified conceptual diagram.

The [operational campaign sheet](CAMPAGNE-TEMPORELLE.md), its five templates and proposed blocks are a project documentation supplement to this protocol. They are neither a new instrumental source nor a measurement result. Their diagram is conceptual and unknown values remain unfilled; hardware reference and versions are not inferred from archives.

## Synthetic prototype and teaching material

Primary sources consulted on 17 November 2026: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html), [SciPy linear_sum_assignment](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html), [Python on Windows](https://docs.python.org/3.13/using/windows.html) and [official Git installation](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git). The stationary filter, associations and thresholds in the [moving-object contract](CONTRAT-MOBILES-SYNTHETIQUES.md) are this project's experimental choices. Figures/animation come from the public generator and frozen report, not real archives. The [beginner guide](DEMARRER-DE-ZERO.md) distinguishes learning, rebuilding from code, software tests and instrumental validation; its diagrams are not screenshots.

## Limits bench for the frozen engine

For [batch 12](LIMITES-DETECTEUR.md), primary documentation consulted on 17 November 2026: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html) and [NumPy Generator](https://numpy.org/doc/stable/reference/random/generator.html). The NumPy `stable` page now describes 2.5; the bench remains run with 2.4.1, without dependency changes. New seeds, paired comparisons, conditions and counts are project choices and results. This simplified Gaussian model is neither a calibrated Seestar sensor model nor a calibration of real sensitivity. Plots and the GIF are calculated from synthetic pixels and frozen reports.

## Connect registration and synthetic searching

Primary sources reviewed on 17 November 2026: [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html) and [SciPy cKDTree](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.cKDTree.html). The [batch 13 recipe](RECALAGE-MOBILES-SYNTHETIQUES.md) reuses the project's tested algorithms and versions, without new engine parameters or dependencies. Per-frame control separation, coverage criteria, the gate blocking sequences and synthetic conditions are project choices. The overall negative result and conditional comparisons are preserved; library sources do not make them S50 validation.

## Spatial partition and preparation of Seestar images

The [SciPy cKDTree](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.cKDTree.html) API was reviewed on 17 November 2026; earlier algorithms and versions are reused. The [batch 14 partition](CONTROLES-SPATIAUX.md), traversal of quadrants/cells, profiles and criteria are project choices, without new instrumental prescriptions. The [transition to real data](PASSAGE-AUX-IMAGES-SEESTAR.md) draws on already documented contracts and pilot, plus only the existing local manifest; no real FITS, provider or USB medium is consulted. Timelines remain conditional on copy availability and suitable processing, not synthetic results alone.

## Prepare a Seestar series and CC0 examples

[Batch 15](PREPARER-SERIE-SEESTAR.md) reuses session/workset contracts and [Astropy FITS](https://docs.astropy.org/en/stable/io/fits/api/files.html). Selection parameters (eight frames, largest group and first block, declared intervals ≤30 s) are project choices, not an instrumental-validation standard. Real data remain local, and the two authorized PNGs have provenance described in their [notice](images/reels/LICENCE.md), without publishing headers or paths.

Primary Creative Commons sources consulted on 17 November 2026: [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) and [public-domain tools](https://creativecommons.org/public-domain/). They explain the CC0 dedication used at the maintainer's explicit request. Tests and the reproducible exercise use synthetic pixels; the shared real example is not a validated scientific measurement.

## First moving-object pilot on real copies

[Batch 16](PILOTE-MOBILES-SEESTAR.md) reuses installed engines and versions. Primary sources consulted on 17 November 2026: [Astropy FITS](https://docs.astropy.org/en/stable/io/fits/api/files.html), [Photutils DAOStarFinder](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html), [SciPy map_coordinates](https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.map_coordinates.html). The last API interpolates at input coordinates: in this project, it is reserved for display, never position measurement. The `stable` pages can describe newer versions; local dependencies were not updated. Bayer 2×2 averaging, control criteria, thresholds, common field and declared times belong to the project's protocol. The first real result without candidates does not establish instrumental performance.

## Conditional injections on intensity planes

[Batch 18](INJECTIONS-SEESTAR.md) uses [NumPy load](https://numpy.org/doc/stable/reference/generated/numpy.load.html) and [NumPy save](https://numpy.org/doc/stable/reference/generated/numpy.save.html), primary documentation consulted on 17 November 2026. Calls set `allow_pickle=False` for local float32 arrays. The `stable` page describes NumPy 2.5; the environment keeps 2.4.1, without an update. Peaks relative to noise, Gaussian width, paths, matching criteria and separation of generation/analysis/scoring are preregistered project choices, not calibration or a manufacturer's prescription. Counts over three paths provide no universal detection probability.

## Position diagnosis after scoring

[Batch 19](DIAGNOSTIC-MANQUES.md) draws on the project's frozen arrays, scores and recipes: [moving-object engine](../../src/gar/moving.py), [injection recipe](../../examples/injection_recovery.py) and [diagnosis](../../examples/diagnose_injection_misses.py). Proximity radii of 1.5/3 pixels, support comparison, categories and the example rule are choices in the prepublished protocol; they are neither new detector settings nor an instrumental prescription. Diagnosis does not replay internal detector criteria or demonstrate the physical cause of a missing recorded point. Libraries and versions remain unchanged.

## Internal trace of the frozen detector

[Batch 20](TRACE-DETECTEUR.md) consulted, on 17 November 2026, the [official DAOStarFinder 3.1.1 source](https://photutils.readthedocs.io/en/3.1.1/_modules/photutils/detection/daofinder.html), along with files of that same installed version. Maxima detection precedes finiteness, position and shape criteria; the project then applies its usual margin. The threshold applies to a convolved image, with an internal factor related to the kernel. Absence of a proposed maximum is therefore insufficient to attribute a physical cause or single filter. Library hashes and outputs compared with the engine identify the replay precisely; proximity radii and the synthetic bench are project protocol choices.

## Creation of maxima and absences

[Batch 21](ABSENCES-MAXIMA.md) draws on **installed Photutils 3.1.1 sources**, consulted on 17 November 2026: `detection/peakfinder.py`, `detection/core.py`, `detection/daofinder.py` and `utils/_convolution.py`. The installed copy and its hashes, with the project's frozen lists, are replay references; version-specific documentation links could not be retrieved during this batch. Circular-maximum comparison, mask, edge, strict threshold and plateau tie-breaking belong to this library's implementation. Per-circle assessment, simultaneous obstacles, both radii and the synthetic bench are project protocol choices. No proximity or convolved-response result is a photometric measurement or proof of a unique physical cause.

## Future identification of candidates

At the maintainer's request, primary references consulted on 17 November 2026: [SkyBoT, searching a dated field](https://ssp.imcce.fr/webservices/skybot/api/conesearch/) and [JPL Horizons manual](https://ssd.jpl.nasa.gov/horizons/manual.html). SkyBoT searches known Solar System objects in a field at an epoch; Horizons provides predicted positions and motions according to time and observer. Using them to compare several candidate positions and their uncertainties is a proposed project method, not a delivered feature or identification guarantee. No observed field, site or FITS was sent for this documentation review. Qualification of times and the astrometric budget remains necessary for reliable identification; no match found would suffice to establish a discovery.

## Representative motions and nominal scale

Primary sources for batch 22 consulted on 17 November 2026: [SkyBoT scientific notes](https://ssp.imcce.fr/webservices/skybot/) and [official Seestar S50 specifications](https://www.seestar.com/products/seestar-s50). The former describe main-belt motions from a few to several tens of arcseconds per hour; the manufacturer states an S50 focal length of 250 mm. Pixel sizes and focal lengths actually used are declarations from FITS copies, not a new instrumental calibration. The small-angle geometric formula and scenarios 10/30/60/900″ per hour are protocol choices; 900 is not presented as typical of the main belt. No identified object, ephemeris or magnitude is injected; fast technical controls remain distinct from approximate astronomical scenarios.

## Prepare a natural positive control

Primary sources consulted on 18 November 2026: [JPL Horizons API](https://ssd-api.jpl.nasa.gov/doc/horizons.html), [Horizons manual](https://ssd.jpl.nasa.gov/horizons/manual.html) and [NASA's introduction to comets](https://science.nasa.gov/solar-system/comets/facts/).
The API describes TLIST date lists and calendar or Julian outputs. The manual defines geocentre `500@399`, astrometric coordinates and velocity components in the observer table.
The component is supplied with the cosine-of-declination factor; this factor is not applied a second time. The norm of the components serves only nominal comparison with the preserved profile.
API documentation displays 1.3; the received response reports 1.2. Its headers and units are checked without updating project dependencies.
A geocentric reference with assumed UTC does not qualify a topocentric position or the clock. NASA distinguishes nucleus, coma and tails; a central patch in an image does not guarantee that the solid nucleus is resolved.
The [preparation](CONTROLE-POSITIF-REEL.md), its cadence choices, rejection statuses and examples belong to the project. Only one query is authorized for the fixed series; resumptions use its private cache. These sources validate neither a natural positive control nor a new moving-object search.

## Archive searching and tracking

Primary references consulted on 18 November 2026 for [tracking planning](../../ROADMAP.en.md#tracking-moving-objects): [trajectory searching and shift-and-stack in KBMOD](https://epyc.astro.washington.edu/~kbmod/user_manual/search_space.html), [JPL small-body identification by field and date](https://ssd-api.jpl.nasa.gov/doc/sb_ident.html) and [streak detection and orbital comparison, work by Rood, Wijnen and Stuik presented at AMOS in 2022](https://amostech.space/year/2022/automated-satellite-detection-and-sky-position-extraction-in-astronomical-images/).
KBMOD describes exploring assumed displacements, with a trade-off between cost and missed objects.
The JPL service searches for known small bodies in a dated field; it does not certify a detection's identity.
The AMOS work uses alignment, image differences, segment searching and comparison with satellite orbital elements.
It reports limits to TLE accuracy and validity. These results from another instrument do not validate Seestar.
Their adaptation, profiles and output criteria remain to be evaluated in the project. No dependency is installed for this planning.
This documentation review transmits no archive image, date or coordinate.

## Targeted identification of streaks

Documentation consulted on 18 November 2026 for series 3 and 4:

- [SatChecker, historical orbit access](https://satchecker.readthedocs.io/en/develop/tools_data_access.html): TLE elements at a given date, pagination and provenance. A received page does not necessarily represent the whole catalogue.
- [International Meteor Organization, photographic manual](https://www.imo.net/docs/01faint_meteors.pdf): aircraft, meteor and satellite streaks can look alike. Appearance alone does not provide certain identification.
- [Method presented at AMOS](https://amostech.space/year/2022/automated-satellite-detection-and-sky-position-extraction-in-astronomical-images/): comparison of streaks with positions calculated by SGP4 from orbital elements; limits of validity and accuracy.

Two authorized SatChecker queries transmit only the observation date, represented at midnight, without observed time or coordinates.
They time out without a usable catalogue. No orbital element, satellite identity or successful comparison is inferred.
Any location and direction calculations will remain local. Observations, queries and detailed errors remain private.

The following test reuses steps described in the AMOS technical abstract: alignment, differences, a composite with time index and line searching.
The link to the authors' complete PDF could not be opened by the consultation tool.
The private recipe is an independent adaptation with an integer angular grid, not a reproduction of their probabilistic Hough transform.
The study's performance figures are not transferred to Seestar. Five-minute intervals also limit usable time continuity.

## Local orbital calculation

References consulted on 18 November 2026 for the targeted test:

- [SGP4 documentation maintained by the package author](https://pypi.org/project/sgp4/): calculation from orbital elements, check vector and TEME coordinate system. The library alone does not perform all celestial conversions.
- [Astropy: Earth-satellite coordinates](https://docs.astropy.org/en/stable/coordinates/satellites.html): conversion from TEME to ITRS, explicit subtraction of the site's position, then topocentric direction, to avoid an incorrect aberration conversion.
- [SatChecker: historical orbital data](https://satchecker.readthedocs.io/en/develop/tools_data_access.html): catalogue at a given date, pagination and provenance.

Calculation uses already installed Astropy 7.2.0 and SGP4 2.27 in a private test folder.
Satellite elements may be imperfect or old; a close pass does not become a confirmed identification.
Named real results and their illustrations are not published with these references.

## Heights and intervals in the targeted review

References consulted on 18 November 2026:

- [PROJ, RNCan geodetic grids](https://cdn.proj.org/ca_nrc_README.txt) and [file catalogue](https://cdn.proj.org/): provenance and references for grid HT2_2010v70. The file is downloaded without coordinates, then used locally under its original licence; it is not redistributed in the repository.
- [PROJ, vertical grid shift](https://proj.org/en/stable/operations/transformations/vgridshift.html): shift direction and multiplier. The test's conversion uses the direction from CGVD28 to ellipsoidal height and checks the round trip.
- [RNCan, CDEM model specifications](https://download-telecharger.services.geo.ca/pub/nrcan_rncan/elevation/cdem_mnec/doc/CDEM_product_specs.pdf): CGVD28 vertical reference for mapped elevations. This conversion measures neither terrain nor telescope height.

Pyproj 3.8.0 and the grid are placed in private test folders. Automatic grid downloads are disabled.
The synthetic-interval calculation is an original project explanation under explicit assumptions; it is not a published time-certification method.
The separate pass used in the real assessment shares the references and has already been examined. It is not independent or blind validation of the clock.
## Comet searches in Seestar S50 sequences

These publications support the [COM-S50 trials in the requirements](DOSSIER-LANCEMENT.md#comet-requirements).

- **Pearce, A. (2026).** Using the Seestar S50 for Comet Photometry. *The Comet’s Tale*, no. 44, starting on p. 28. This British Astronomical Association observing report describes monitoring C/2025 R2 (SWAN) with the S50. It motivates the green-channel comparison for measuring coma flux (COM-S50-03). [Bulletin, p. 28](https://britastro.org/wp-content/uploads/2015/11/tail44.pdf#page=28).
- **Heinze, A. N., Metchev, S., & Trollo, J. (2015).** Digital Tracking Observations Can Discover Asteroids Ten Times Fainter than Conventional Searches. *The Astronomical Journal*, 150(4), article 125. The authors evaluated stacking at multiple trial velocities on asteroids. COM-S50-02 adapts that method to compare point-source and diffuse detectors on identical stacks. [Article](https://doi.org/10.1088/0004-6256/150/4/125).
- **Hsieh, H. H., et al. (2012).** Discovery of Main-Belt Comet P/2006 VW139 by Pan-STARRS1. *The Astrophysical Journal Letters*, 748(1), L15. Comparing the object's profile with stellar profiles flagged possible activity. This motivates the candidate shape check in COM-S50-04. [Article](https://doi.org/10.1088/2041-8205/748/1/L15).
