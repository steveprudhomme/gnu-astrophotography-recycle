# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU Astrophotography Recycle: inventory exchange constants and safe values.
# This program is free software under the GNU GPL, version 3 or later.
# It is distributed WITHOUT ANY WARRANTY. See COPYING for the full license.
"""FR : Définir les valeurs échangées par l'inventaire, sans lire de fichier.

JSON est le format texte des rapports. Sa valeur null signifie « inconnu » ;
elle ne signifie ni zéro ni une mesure réussie. La version du schéma décrit
la forme du rapport et reste distincte de la version de l'application.

EN: Define inventory exchange values without reading files.
JSON is the report text format. Its null value means unknown, neither zero
nor a successful measurement. The schema version describes report structure
and remains separate from the application version.
"""
import math
from datetime import datetime
import re

SCHEMA_VERSION = "1.0"
# FR : L'inventaire conserve cette sélection ; elle n'est pas un en-tête complet.
# EN: The inventory retains this selection, not the complete FITS header.
KEYWORDS = (
    "OBJECT", "INSTRUME", "IMAGETYP", "DATE-OBS", "TIMESYS", "EXPTIME",
    "EXPOSURE", "FILTER", "RA", "DEC", "SITELAT", "SITELONG", "BAYERPAT",
    "XBAYROFF", "YBAYROFF", "BSCALE", "BZERO", "BITPIX", "BUNIT", "GAIN",
    "EQMODE", "STACKCNT", "TOTALEXP", "CTYPE1", "CTYPE2", "CRPIX1", "CRPIX2",
    "CRVAL1", "CRVAL2", "CD1_1", "CD1_2", "CD2_1", "CD2_2",
)

# FR : Ce sous-ensemble accepte au plus six décimales et aucun suffixe de fuseau.
# EN: This subset accepts at most six fractional digits and no timezone suffix.
DATE_PATTERN = re.compile(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?\Z')


def parse_declared_time(value):
    """FR : Lire une date déclarée, sans choisir ni convertir son échelle de temps.

    Le résultat n'a pas de fuseau. Une date impossible ou hors du sous-ensemble
    accepté lève ValueError. Aucune précision de l'horloge n'est ainsi démontrée.
    EN: Parse the supported subset without assigning or converting a time scale.
    The result has no timezone. Impossible or unsupported dates raise ValueError.
    Parsing alone does not establish the instrument clock's accuracy.
    """
    if not isinstance(value, str) or not DATE_PATTERN.fullmatch(value):
        raise ValueError('Date complète sans suffixe, avec au plus 6 décimales, attendue.')
    return datetime.fromisoformat(value)


def json_value(value):
    """FR : Garder les valeurs simples FITS utilisables dans un rapport JSON.

    Un flottant non fini devient null. Les autres types deviennent du texte ;
    cette conversion ne leur attribue ni unité ni signification scientifique.
    EN: Keep primitive FITS values; never emit JSON NaN or Infinity.
    Nonfinite floats become null. Other types become text, without assigning
    them a unit or scientific meaning.
    """
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, (str, int, float, bool, type(None))):
        return value
    return str(value)
