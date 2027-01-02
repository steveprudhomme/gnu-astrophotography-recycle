# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Sélection temporelle fixée sans pixels ou scores.
EN: Time-based selection fixed without pixels or scores. External source paths
are labels only and are never resolved. This does not qualify UTC or recovery.
"""
from .contracts import parse_declared_time

CONFIG=('NAXIS','NAXIS1','NAXIS2','BITPIX','OBJECT','INSTRUME','FILTER','BAYERPAT','EXPTIME','GAIN','EQMODE','TIMESYS')


def select(workset):
    """FR : Retenir les huit premières identités par heure déclarée.
    EN: Retain the first eight identities by declared time. Hash-identical
    aliases must have identical cached headers; lexical copy path breaks ties.
    Incompatible selected frames block the trial rather than triggering fallback.
    """
    if workset.get('success') is not True:raise ValueError('Workset incomplet. / Incomplete workset.')
    by_hash={}
    for f in workset['files']:
        value=f['sha256_copy']
        if (len(value)!=64 or any(c not in '0123456789abcdef' for c in value)
                or value!=f['sha256_before'] or value!=f['sha256_after']):
            raise ValueError('Empreintes incohérentes. / Inconsistent hashes.')
        hdus=[h for h in f['hdus'] if h['hdu_index']==0 and h['type']=='PrimaryHDU']
        if len(hdus)!=1:raise ValueError('HDU primaire requis. / Primary HDU required.')
        h={}
        for card in hdus[0]['cards']:
            key=card['keyword']
            if key in (*CONFIG,'DATE-OBS','BSCALE','BZERO'):
                if key in h:raise ValueError('Carte répétée. / Repeated header card.')
                h[key]=card['value']
        date=parse_declared_time(h.get('DATE-OBS'))
        entry=dict(frame_id=value+':0',sha256=value,local_copy=f['local_copy'],header=h)
        if value in by_hash:
            prior=by_hash[value]
            if prior[1]['header']!=h:raise ValueError('Alias incompatible. / Inconsistent alias.')
            if entry['local_copy']>=prior[1]['local_copy']:continue
        by_hash[value]=(date,entry)
    ordered=sorted(by_hash.values(),key=lambda row:(row[0],row[1]['sha256']))[:8]
    if len(ordered)!=8:raise ValueError('Huit poses distinctes requises. / Eight distinct frames required.')
    dates,frames=zip(*ordered)
    first=frames[0]['header']
    if (first.get('NAXIS')!=2 or any(type(first.get(k)) is not int or first[k]<64 or first[k]%2 for k in ('NAXIS1','NAXIS2'))
            or any(tuple(f['header'].get(k) for k in CONFIG)!=tuple(first.get(k) for k in CONFIG) for f in frames)
            or any(t.date()!=dates[0].date() for t in dates)
            or any(not 0<(b-a).total_seconds()<=1800 for a,b in zip(dates,dates[1:]))):
        raise ValueError('Fenêtre incompatible. / Incompatible window.')
    return dict(schema='gar-close-comet-selection-1',frames=list(frames),
        seconds_declared=[(d-dates[0]).total_seconds() for d in dates],
        reference_frame_id=frames[0]['frame_id'],selection_rule='earliest_eight_distinct_declared_times',
        selection_uses_pixels=False,clock_qualified=False)
