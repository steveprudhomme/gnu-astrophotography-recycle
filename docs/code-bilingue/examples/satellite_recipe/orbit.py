# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
# FR : Copie de lecture seule de examples/satellite_recipe/orbit.py ; ne pas importer ni exécuter.
# EN: Read-only reading copy of examples/satellite_recipe/orbit.py; do not import or execute.
# FR : Les originaux restent inchangés. EN: The original files remain unchanged.
"""FR : Prévoir localement des directions apparentes à partir de TLE.

Un TLE décrit des éléments orbitaux utilisés par SGP4. Les coordonnées calculées
passent du centre terrestre au site de l'observateur ; la réfraction est coupée.
Les tables terrestres disponibles restent locales. Une position prévue, un test
numérique ou un intervalle compatible ne confirme pas une identité ni l'horloge.
EN: Predict local apparent directions from TLE orbital elements using SGP4.
Computed coordinates move from an Earth-centred frame to the observer's site;
refraction is disabled. Available Earth-orientation tables stay local. A predicted
position, numerical check or compatible interval confirms neither identity nor
clock accuracy."""
import numpy as np
from sgp4.api import Satrec,SatrecArray
from astropy.time import Time
from astropy import units as u
from astropy.coordinates import TEME,ITRS,AltAz,EarthLocation,CartesianRepresentation,SkyCoord,SkyOffsetFrame
from astropy.utils import iers
# FR : Utiliser les tables locales ; aucune mise à jour IERS implicite.
# EN: Use local tables without an implicit IERS download.
iers.conf.auto_download=False

def altaz(satellites,times,site):
    """FR : Propager chaque satellite à chaque temps, puis retirer le site.

Les deux parties du jour julien conservent la précision fournie par Astropy.
SGP4 rend des positions TEME en kilomètres et des codes d'erreur par échantillon.
La transformation ITRS tourne avec la Terre. Soustraire le site donne le vecteur
topocentrique, vu depuis l'observateur. AltAz utilise une pression nulle : aucune
réfraction atmosphérique n'est ajoutée. L'appelant doit filtrer les codes d'erreur.
EN: Propagate each satellite at each time, then subtract the observing site.
Two Julian-date parts retain Astropy's supplied precision. SGP4 returns TEME
positions in kilometres and per-sample error codes. ITRS rotates with Earth.
Subtracting the site produces the topocentric vector, seen from the observer.
Zero pressure disables atmospheric refraction in AltAz. The caller must filter
the returned error codes."""
    error,position,_=SatrecArray(satellites).sgp4(np.asarray(times.jd1),np.asarray(times.jd2))
    # FR : Dimensions SGP4 : satellite, temps, puis composante cartésienne.
    # EN: SGP4 axes are satellite, time, then Cartesian component.
    representation=CartesianRepresentation(position[:,:,0]*u.km,position[:,:,1]*u.km,position[:,:,2]*u.km)
    geo=TEME(representation,obstime=times).transform_to(ITRS(obstime=times))
    # FR : Retirer le site avant la conversion angulaire d'un objet proche.
    # EN: Subtract the site before converting a nearby object's direction.
    topo=ITRS(geo.cartesian-site.get_itrs(times).cartesian,obstime=times,location=site)
    aa=topo.transform_to(AltAz(obstime=times,location=site,pressure=0*u.hPa))
    return aa,error

def checks():
    """FR : Vérifier un vecteur SGP4 connu et un aller-retour angulaire.

La tolérance du vecteur est en kilomètres ; celle de l'aller-retour est en
secondes d'arc. Le site fictif à zéro sert au contrôle numérique seulement.
Ces contrôles ne valident ni les TLE de l'étude ni ses temps ou sa calibration.
EN: Check a known SGP4 vector and an angular round trip. The vector tolerance
uses kilometres; the round-trip tolerance uses arcseconds. The zero-coordinate
fictional site is only a numerical check. These checks validate neither the
study's TLEs nor its times or calibration."""
    s=Satrec.twoline2rv('1 25544U 98067A   19343.69339541  .00001764  00000+0  38792-4 0  9991',
        '2 25544  51.6439 211.2001 0007417  17.6667  85.6398 15.50103472202482')
    e,r,v=s.sgp4(2458826.5,.8625)
    assert e==0 and np.allclose(r,[-6088.92,-936.13,-2866.44],atol=.1)
    t=Time([2458826.5+.8625],format='jd',scale='utc');site=EarthLocation.from_geodetic(0*u.deg,0*u.deg,0*u.m)
    aa,error=altaz([s],t,site)
    assert np.isfinite(aa.alt.deg).all() and not error.any()
    angular=SkyCoord(az=aa.az,alt=aa.alt,frame=AltAz(obstime=t,location=site,pressure=0*u.hPa))
    back=angular.icrs.transform_to(AltAz(obstime=t,location=site,pressure=0*u.hPa))
    assert angular.separation(back).arcsec.max()<.001
    return dict(sgp4_reference_vector_passed=True,angular_roundtrip_arcsec=float(angular.separation(back).arcsec.max()))

def compatible_intervals(offsets,along,exposure):
    """FR : Encadrer un décalage de date sous une hypothèse de passage.

Les offsets et la durée d'exposition sont en secondes. along est la fraction
sans unité le long du segment : zéro au premier bout, un au second. Le tri et
l'interpolation estiment les deux instants de franchissement, puis les ordonnent.
Ils supposent un passage interprétable ; ils ne traitent pas plusieurs passages
ou les erreurs orbitales. Les intervalles début, milieu et fin expriment la date
réelle supposée moins la date enregistrée. Ils ne sont pas des intervalles de
confiance et n'autorisent aucune correction automatique de l'horloge.
EN: Bound a timestamp offset under a passage hypothesis. Offsets and exposure
use seconds. along is the dimensionless segment fraction: zero at the first
endpoint, one at the second. Sorting and interpolation estimate both crossing
times, then order them. They assume an interpretable passage, without modelling
multiple passages or orbital errors. Beginning, midpoint and ending intervals
express assumed actual timestamp minus recorded timestamp. They are not
confidence intervals and do not authorize an automatic clock correction."""
    if np.nanmin(along)>0 or np.nanmax(along)<1:return None
    order=np.argsort(along);ta,tb=np.interp([0,1],along[order],offsets[order]);enter,leave=sorted([float(ta),float(tb)])
    # FR : Le passage entier doit tenir dans l'exposition supposée.
    # EN: The whole predicted crossing must fit within the assumed exposure.
    if leave-enter>exposure:return None
    return dict(predicted_field_entry_offset_seconds=enter,predicted_field_exit_offset_seconds=leave,
        beginning_timestamp_offset_interval=[leave-exposure,enter],
        midpoint_timestamp_offset_interval=[leave-exposure/2,enter+exposure/2],
        ending_timestamp_offset_interval=[leave,enter+exposure],
        uncertainty='conditional_interval_ignores_unquantified_orbit_geometry_clock_errors')
