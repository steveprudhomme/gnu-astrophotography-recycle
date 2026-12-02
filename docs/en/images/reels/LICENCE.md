# Real Seestar images — CC0 1.0 Universal

[Version française](../../../images/reels/LICENCE.md).

At the request and with explicit authorization of Steve Prud'Homme, maintainer and observation provider, received and reaffirmed on **17 November 2026**, the following five files are made available under **CC0 1.0 Universal**. Reaffirmed authorization covers the pilot GIF and its illustrations in addition to the initial two PNGs.

| Covered file | Type | SHA-256 of published medium |
|---|---|---|
| [seestar-serie-cc0.png](../../../images/reels/seestar-serie-cc0.png) | Montage of eight real Seestar S50 frames | `303a644bbde534637ba825106a73af51133d92cec4a47d0978bfe9c6f50e4b91` |
| [seestar-pose-01-cc0.png](../../../images/reels/seestar-pose-01-cc0.png) | First frame in this series, grayscale rendering | `4729c99aebfb0b7fa0be95bd7a4c5bd5a2dd91fa904307a1fa2a4b5ecd675459` |
| [seestar-pilote-cc0.gif](../../../images/reels/seestar-pilote-cc0.gif) | Eight real frames, raw and aligned display; 600 ms per view, looping | `cbc427e3a9c274ce1c3c7715387a75d8dd795c9fab70da1ab7c86424cae614f3` |
| [seestar-pilote-premiere-vue-cc0.png](../../../images/reels/seestar-pilote-premiere-vue-cc0.png) | First view of this real animation | `2360751cf8e3938376ed7cd6873168da0259f3b2e6ab2ea326bcc6175154ddf5` |
| [seestar-pilote-controles-cc0.png](../../../images/reels/seestar-pilote-controles-cc0.png) | Real chart of stars held out to check registration | `bc403f43705fbc75e71cd9455bdf430900fb72c400cedf33d29854099b83dd4f` |

Read the [official CC0 1.0 summary](https://creativecommons.org/publicdomain/zero/1.0/) and [legal text](https://creativecommons.org/publicdomain/zero/1.0/legalcode). CC0 is Creative Commons' public-domain dedication, to the extent permitted by applicable law. This notice specifies the images' scope; it changes neither the code's GPL-3.0-or-later licence nor the status of other repository files.

## Provenance and rendering

These images come from genuine Seestar S50 frames supplied by the maintainer, copied locally and verified by hash against the inventory and sources before/after copying. They are neither synthetic nor screenshots.

Rendering averages 2×2 blocks, then uses grayscale display with an asinh stretch. Bounds are calculated at percentiles 5 and 99.7 of the first frame and shared by all eight views. The FITS file is not rewritten. Rendering provides neither scientific demosaicing nor scientific calibration. It is not a photometric measurement. Labels were added for learning.

PNGs are re-encoded as RGB without inherited EXIF, text or image metadata. No FITS header, private path, observation date or terrestrial coordinate is supplied with them. The star field is real. Sharing these sky pixels is authorised without a promise of field anonymization.

The GIF and its two illustrations come from the [batch 16 pilot](../../PILOTE-MOBILES-SEESTAR.md), reproduced from commit `80ada2e` on the same verified copies. The [batch 17 plan (French)](../../../../ROADMAP.md#lot-17--diffuser-le-gif-et-les-illustrations-réels-autorisés-sous-cc0) precedes distribution mode. Left: raw frames; right: display aligned by seven accepted models. Linear interpolation concerns display only; it does not measure positions. The 600 ms per view cadence is artificial, without inferred physical speed. The result remains **zero candidates at planned thresholds**, without proving absence of all moving objects. The chart shows residuals and counts of actual check stars, not invented values.

The GIF includes no inherited comment, EXIF, XMP or profile; it retains information needed for dimensions, colours, eight views, durations and loop. The initial two PNGs are unchanged. Private export logs, FITS hashes and complete models are not attached to public media.

Exact FITS files, headers and private reports remain in ignored directories. Their distribution is not part of these five documentary media. For context and limits, read [series preparation](../../PREPARER-SERIE-SEESTAR.md) and the [distribution tutorial](../../TUTORIEL.md#23-publish-authorized-real-examples-under-cc0).
