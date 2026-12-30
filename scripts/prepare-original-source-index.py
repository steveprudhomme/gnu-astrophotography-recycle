# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Préparer des instantanés exacts, sans exécuter de source historique.
EN: Prepare exact snapshots without executing historical source.
Only explicitly declared JSON links and project Python paths are examined.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(ROOT))).absolute()
SHA=re.compile(r'[0-9a-f]{64}\Z')

def digest(data):return hashlib.sha256(data).hexdigest()

def checked_relative(name,suffix,roots):
    """FR : Refuser les supports externes et traversées. EN: Refuse other drives and traversal."""
    if not isinstance(name,str) or '\\' in name or PureWindowsPath(name).drive:
        raise ValueError('Relative project path required / Chemin relatif requis')
    q=Path(name)
    if q.is_absolute() or '..' in q.parts or not q.parts or q.parts[0] not in roots or q.suffix.lower()!=suffix:
        raise ValueError('Path outside scope / Chemin hors périmètre')
    return q

def unlinked(q):
    for part in (q,*q.parents):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Linked path refused / Lien refusé')
    return q

def _git(*args):
    """FR : Lire Git local, jamais le réseau. EN: Read local Git, never the network."""
    return subprocess.check_output(['git','-c','gc.auto=0','-c','maintenance.auto=false',*args],cwd=ROOT,stderr=subprocess.DEVNULL)

def exact_source(name,expected):
    """FR : Chercher uniquement ce chemin déclaré. EN: Search only this declared path."""
    relative=checked_relative(name,'.py',('examples','src','scripts','tests'));working=unlinked(ROOT/relative)
    if working.is_file():
        raw=working.read_bytes()
        if digest(raw)==expected:return raw,dict(origin='worktree_exact_bytes',revisions_examined=0)
    # FR : Limite de périmètre explicite, sans affirmer une absence globale.
    # EN: Explicit scope limit, without claiming global absence.
    commits=_git('log','--all','--format=%H','--',name).decode('ascii').splitlines()[:512]
    for i,commit in enumerate(commits):
        try:raw=_git('show',commit+':'+name)
        except subprocess.CalledProcessError:continue
        if digest(raw)==expected:return raw,dict(origin='local_git_exact_bytes',commit=commit,revisions_examined=i+1)
    return None,dict(origin='not_found_in_scope',revisions_examined=len(commits),scope='worktree_and_first_512_local_path_revisions')

def prepare(protocol_path,expected,output):
    """FR : Figer un index sans modifier les originaux. EN: Freeze an index without modifying originals."""
    protocol_path=Path(protocol_path).absolute();output=Path(output).absolute()
    if not protocol_path.is_relative_to(BASE) or not output.is_relative_to(BASE/'local'):raise ValueError('Local scope required')
    checked_relative(protocol_path.relative_to(BASE).as_posix(),'.json',('local',));unlinked(protocol_path);unlinked(output)
    if output.exists():raise ValueError('Fresh output required / Dossier neuf requis')
    raw=protocol_path.read_bytes()
    if not SHA.fullmatch(expected) or digest(raw)!=expected:raise ValueError('Protocol SHA differs / SHA du protocole différent')
    protocol=json.loads(raw);history=protocol['source_manifest']['history']
    if set(history)!={'path','sha256'}:raise ValueError('Explicit history link required')
    queue=[(protocol_path.relative_to(BASE).as_posix(),expected)];seen={};sources=set();missing=[];excluded=[]
    def scan(value):
        if isinstance(value,dict):
            name=value.get('path');h=value.get('sha256')
            if isinstance(name,str) and isinstance(h,str) and SHA.fullmatch(h):
                if name.endswith('.json'):

                    try:checked_relative(name,'.json',('local','docs'))
                    except ValueError:excluded.append(dict(path=name,sha256=h,reason='JSON_link_outside_explicit_root_scope'))
                    else:queue.append((name,h))
                elif name.endswith('.py'):
                    checked_relative(name,'.py',('examples','src','scripts','tests'));sources.add((name,h))
            for key,item in value.items():
                if isinstance(key,str) and key.endswith('.py') and isinstance(item,str) and SHA.fullmatch(item):
                    checked_relative(key,'.py',('examples','src','scripts','tests'));sources.add((key,item))
                elif isinstance(key,str) and key.endswith('.json') and isinstance(item,str) and SHA.fullmatch(item):

                    try:checked_relative(key,'.json',('local','docs'))
                    except ValueError:excluded.append(dict(path=key,sha256=item,reason='JSON_map_outside_explicit_root_scope'))
                    else:queue.append((key,item))
                scan(item)
        elif isinstance(value,list):
            for item in value:scan(item)
    while queue:
        name,h=queue.pop(0)
        if name in seen:
            if seen[name]!=h:raise ValueError('Conflicting declared JSON versions')
            continue
        q=unlinked(BASE/checked_relative(name,'.json',('local','docs')))
        if not q.is_file():missing.append(dict(path=name,sha256=h,reason='declared_JSON_not_found'));seen[name]=h;continue
        data=q.read_bytes()
        if digest(data)!=h:raise ValueError('Declared JSON SHA differs: '+name)
        seen[name]=h;scan(json.loads(data))
        if len(seen)>4096:raise ValueError('Declared JSON scope exceeded')
    if history['path'] not in seen or any(m['path']==history['path'] for m in missing):raise ValueError('History report unavailable')
    output.mkdir(parents=True);entries=[];origins=[]
    for name,h in sorted(sources):
        data,origin=exact_source(name,h);snapshot=None
        if data is not None:
            target=output/'snapshots'/h/checked_relative(name,'.py',('examples','src','scripts','tests'))
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);assert digest(target.read_bytes())==h
            snapshot=target.relative_to(BASE).as_posix()
        entries.append(dict(original_path=name,sha256=h,snapshot_path=snapshot,status='available' if snapshot else 'not_found_in_scope',reason='exact_declared_bytes_preserved' if snapshot else 'no_exact_bytes_in_examined_local_scope'))
        origins.append(dict(original_path=name,sha256=h,**origin))
    # FR : Revérifier les JSON après lecture. EN: Recheck JSON after reading.
    for name,h in seen.items():
        if any(m['path']==name for m in missing):continue
        if digest(unlinked(BASE/name).read_bytes())!=h:raise ValueError('JSON changed during preparation')
    index=dict(schema='gar-original-fit-source-index-1',history=history,sources=entries)
    (output/'index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    proof=dict(JSON_pins=seen,missing_JSON=missing,excluded_JSON_links=excluded,origins=origins,no_source_executed=True,no_FITS_access=True,no_network=True,source_search_scope='declared_project_paths_only; worktree_or_first_512_local_git_path_revisions')
    (output/'preparation.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(sources=len(entries),available=sum(e['status']=='available' for e in entries),JSON_files=len(seen))))
    return index

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('protocol',type=Path);p.add_argument('--expected-protocol-sha',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    prepare(a.protocol,a.expected_protocol_sha.lower(),a.output)

if __name__=='__main__':main()
