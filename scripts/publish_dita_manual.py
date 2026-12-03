# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Publier FR/EN en PDF2/FOP, HTML5, man et Info depuis DITA.

Les outils sont préparés explicitement, jamais téléchargés par cette commande.
Une erreur de format n'efface ni les preuves ni les autres formats réussis.
EN: Publish FR/EN PDF2/FOP, HTML5, man and Info from DITA. Tools must already
be prepared; this command never downloads them. Preserve independent successful
formats and all logs when a format fails. No scientific engine is imported.
"""
from pathlib import Path
import argparse
import html
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import zipfile

sys.path.insert(0,str(Path(__file__).resolve().parent))
import dita_support as support

ROOT=Path(__file__).resolve().parents[1]
COMMAND_IDS=('inventory','archive-survey','archive-gallery','sessions','timing','wcs',
             'workset','astrometry','register','gaia-frames','time-evidence','moving-synthetic')
PLACEHOLDERS={'map','output','temp','texi','info','lang','pdf_style','html_style'}
MINIMUM_FREE_BYTES=512*1024**2


def _unique(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise ValueError('Repeated configuration key.')
        result[key]=value
    return result


def _read_config(path,root):
    """FR : Configuration explicite ; les tableaux d'arguments ne sont pas du shell.
    Les maps/styles sont publics ; les chemins d'outils et JAVA_HOME ne donnent
    aucune autorité aux documents DITA. Aucun outil n'est installé ici.
    EN: Explicit argument-array configuration, not shell source. Public maps/styles
    cannot choose commands; only this selected configuration defines prepared tools.
    """
    path=support._path(path,root,regular=True)
    with path.open('rb') as stream:raw=stream.read(1024**2+1)
    if len(raw)>1024**2:raise ValueError('Publication configuration exceeds one MiB.')
    def reject(value):raise ValueError('Non-finite configuration constant: '+value)
    value=json.loads(raw.decode('utf-8-sig'),object_pairs_hook=_unique,parse_constant=reject)
    if (not isinstance(value,dict) or value.get('publication_configuration_schema_version')!='1.0'
            or not isinstance(value.get('maps'),dict) or set(value['maps'])!={'fr','en'}):
        raise ValueError('Publication configuration1.0 needs explicit fr/en maps.')
    allowed={'publication_configuration_schema_version','maps','commands','path_styles',
             'java_home','styles','timeout_seconds','tool_versions','tool_manifest'}
    if set(value)-allowed:raise ValueError('Unknown publication configuration field.')
    maps={lang:support._public(name,root,regular=True) for lang,name in value['maps'].items()}
    tools=value.get('commands',{})
    if not isinstance(tools,dict) or set(tools)-{'pdf','html','info'}:raise ValueError('Unknown tool role.')
    for role,command in tools.items():
        if not isinstance(command,list) or any(not isinstance(v,str) or not v or '\0' in v for v in command):
            raise ValueError('Each tool command must be an argument array.')
        for token in command:
            if set(re.findall(r'\{([A-Za-z_]+)\}',token))-PLACEHOLDERS:raise ValueError('Unknown tool placeholder.')
    styles=value.get('styles',{})
    if not isinstance(styles,dict) or set(styles)-{'pdf','html'}:raise ValueError('Unknown style role.')
    resolved_styles={}
    for role,names in styles.items():
        if not isinstance(names,list) or any(not isinstance(n,str) for n in names):raise ValueError('Styles must be arrays of public paths.')
        resolved_styles[role]=[support._public(n,root) for n in names]
    modes=value.get('path_styles',{})
    if not isinstance(modes,dict) or set(modes)-{'pdf','html','info'} or any(m not in ('native','wsl') for m in modes.values()):
        raise ValueError('Tool path style must be native or wsl.')
    timeout=value.get('timeout_seconds',600)
    if type(timeout) is not int or timeout<=0:raise ValueError('Positive integer timeout required.')
    java=value.get('java_home')
    if java is not None and (not isinstance(java,str) or not java or '\0' in java):raise ValueError('Invalid JAVA_HOME.')
    return value,maps,resolved_styles,path,support._sha(path)


def _walk(directory,root):
    """FR : Parcours sans suivre de liens, pour styles et sorties contrôlés.
    EN: Walk styles/output without following symlinks or reparse points.
    """
    directory=support._path(directory,root)
    stack=[directory];files=[]
    while stack:
        folder=stack.pop()
        with os.scandir(folder) as entries:
            for entry in entries:
                path=support._path(Path(entry.path),root)
                if entry.is_dir(follow_symlinks=False):stack.append(path)
                elif entry.is_file(follow_symlinks=False):files.append(path)
                else:raise ValueError('Unsupported generated filesystem entry.')
    return sorted(files)


def _copy_styles(styles,staging,root):
    files={};targets={}
    for role,paths in styles.items():
        targets[role]=[]
        for i,path in enumerate(paths):
            path=support._public(path,root)
            if not path.exists():raise ValueError('A public style is missing.')
            target=staging/'styles'/role/str(i)
            if path.is_dir():
                target.mkdir(parents=True,exist_ok=False)
                for source in _walk(path,root):
                    support._public(source,root,regular=True)
                    dest=target/source.relative_to(path);dest.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(source,dest);files[source]=support._sha(source)
            else:
                target=target/path.name;target.parent.mkdir(parents=True,exist_ok=False)
                shutil.copyfile(path,target);files[path]=support._sha(path)
            targets[role].append(target)
    return targets,files


def _wsl(path):
    text=str(path).replace('\\','/')
    if re.match(r'^[A-Za-z]:/',text):return '/mnt/'+text[0].lower()+text[2:]
    if text.startswith('/'):return text
    raise ValueError('A Windows drive or POSIX absolute path is required for WSL conversion.')


def _command(config,role,values):
    """FR : Remplacer uniquement les jetons de chemins, en une seule passe.
    EN: Substitute declared path tokens once; WSL conversion never rewrites
    executable prefixes or literal arguments, and inserted values are not rescanned.
    """
    command=config.get('commands',{}).get(role,[])
    if not command:raise ValueError('Tool command is unavailable: '+role)
    mode=config.get('path_styles',{}).get(role,'native')
    converted={key:(_wsl(value) if mode=='wsl' and key!='lang' and value else str(value)) for key,value in values.items()}
    return [re.sub(r'\{([A-Za-z_]+)\}',lambda m:converted[m.group(1)],token) for token in command]


def _run(command,*,cwd,env,timeout):
    return subprocess.run(command,cwd=cwd,env=env,timeout=timeout,capture_output=True,
                          text=True,encoding='utf-8',errors='replace',shell=False)


def validate_html(directory):
    """FR : Vérifier les dépendances locales HTML/CSS sans ouvrir de navigateur.
    Les hyperliens externes restent des liens, jamais des ressources embarquées.
    EN: Check local HTML/CSS dependencies without fetching or executing them.
    External navigation links are allowed; remote embedded resources are not.
    """
    directory=Path(directory).absolute()
    files=_walk(directory,directory.parent)
    if not (directory/'index.html').is_file():raise ValueError('HTML entry index.html is missing.')
    trees={};checked=[]
    def target(source,href,resource):
        split=urlsplit(href.strip())
        if split.scheme or split.netloc:
            if resource or split.scheme not in ('https','http','mailto'):raise ValueError('Remote or unsupported HTML resource.')
            return
        path=support._path(source.parent/unquote(split.path),directory,regular=True) if split.path else source
        if split.fragment and path.suffix.casefold() in ('.html','.htm'):
            if path not in trees:trees[path]=support.etree.HTML(path.read_bytes())
            ids=set(trees[path].xpath('//@id | //@name'))
            if unquote(split.fragment) not in ids:raise ValueError('Broken HTML anchor: '+href)
        checked.append(dict(source=source.relative_to(directory).as_posix(),href=href,resource=bool(resource)))
    for path in files:
        suffix=path.suffix.casefold()
        if suffix in ('.html','.htm'):
            tree=support.etree.HTML(path.read_bytes());trees[path]=tree
            if tree is None:raise ValueError('Empty generated HTML.')
            for element in tree.iter():
                for attribute in ('src','poster','href'):
                    value=element.get(attribute)
                    if value is not None:target(path,value,attribute!='href' or element.tag!='a')
                if element.get('srcset'):
                    for candidate in element.get('srcset').split(','):target(path,candidate.strip().split()[0],True)
                if element.get('style'):
                    for url in re.findall(r'url\(\s*[\"\']?([^\)\"\']+)',element.get('style'),re.I):target(path,url,True)
        elif suffix=='.css':
            text=path.read_text(encoding='utf-8-sig')
            for url in re.findall(r'url\(\s*[\"\']?([^\)\"\']+)',text,re.I):target(path,url.strip(),True)
            for url in re.findall(r'@import\s+[\"\']([^\"\']+)',text,re.I):target(path,url,True)
    return dict(static_resources_checked=True,network_requests=False,browser_verified=False,
                files=len(files),links=checked)


def _index(graph,staged,html_directory):
    """FR : Fournir une entrée locale si DITA-OT produit seulement les sujets.
    EN: Provide local navigation if DITA-OT produced topic pages but no entry.
    Never manufacture success when expected transformed topics are absent.
    """
    if (html_directory/'index.html').exists():return
    links=[]
    for path in graph['order']:
        relative=staged['documents'][path].relative_to(staged['map'].parent).with_suffix('.html')
        if not (html_directory/relative).is_file():raise ValueError('Expected DITA-OT HTML topic is missing.')
        title=support._text(graph['documents'][path]['tree'].getroot().find('title'))
        links.append('<li><a href="'+html.escape(relative.as_posix(),quote=True)+'">'+html.escape(title)+'</a></li>')
    title=support._text(graph['documents'][graph['map']]['tree'].getroot().find('title'))
    text='<!doctype html><html lang="'+graph['language']+'"><meta charset="utf-8"><title>'+html.escape(title)+'</title><body><h1>'+html.escape(title)+'</h1><nav><ul>'+''.join(links)+'</ul></nav></body></html>'
    (html_directory/'index.html').write_text(text,encoding='utf-8',newline='\n')


def publish(config_path,output,*,project_root=ROOT,validator=None,runner=None):
    """FR : Traiter chaque langue/format indépendamment, sans installer d'outil.
    EN: Process each language/format independently without tool installation.
    A nonempty generated artifact is not a reader/visual accessibility validation.
    """
    root=Path(project_root).absolute()
    config,maps,styles,config_path,config_sha=_read_config(config_path,root)
    version_path=support._path('VERSION',root,regular=True)
    version_raw=version_path.read_bytes()
    version_sha=hashlib.sha256(version_raw).hexdigest()
    output=support._path(output,root)
    if root/'local' not in output.parents or output.exists():raise ValueError('Choose a new output directory below local/.')
    output.mkdir(parents=True,exist_ok=False)
    execute=_run if runner is None else runner
    report=dict(publication_report_schema_version='1.0',status='partial',complete=False,
        configuration_sha256=config_sha,runner_mode='subprocess' if runner is None else 'injected_fixture',
        languages={},errors=[],readers_verified=False,download_performed=False,
        software_version=version_raw.decode('utf-8').strip(),version_sha256=version_sha,
        tool_versions=config.get('tool_versions',{}),minimum_free_before_tool_bytes=MINIMUM_FREE_BYTES,
        code_sources={'scripts/dita_support.py':support._sha(Path(support.__file__)),
                      'scripts/publish_dita_manual.py':support._sha(Path(__file__))})
    for lang in ('fr','en'):
        folder=output/lang;folder.mkdir()
        result=dict(status='partial',validation=None,formats={},inputs={},errors=[])
        report['languages'][lang]=result
        try:
            graph=support.collect_graph(maps[lang],project_root=root,validator=validator)
            if graph['language']!=lang:raise ValueError('Configuration language disagrees with the map.')
            result['validation']=dict(mode=graph['validation_mode'],documents=graph['validations'],grammar_loaded=graph['grammar_loaded'])
            staged=support.stage_graph(graph,folder/'staging')
            staged_styles,style_files=_copy_styles(styles,folder/'staging',root)
            inputs=dict(graph['files']);inputs.update(style_files)
            result['inputs']={p.relative_to(root).as_posix():h for p,h in inputs.items()}
        except (OSError,ValueError,support.etree.LxmlError,zipfile.BadZipFile) as exc:
            result['errors'].append(str(exc))
            for role in ('pdf','html','man','info'):result['formats'][role]=dict(status='failed',reason='source_validation_failed',reader_verified=False)
            continue
        for role in ('pdf','html','man','info'):
            destination=folder/role;destination.mkdir()
            state=dict(status='failed',generated=False,reader_verified=False,files=[],errors=[])
            result['formats'][role]=state
            try:
                if role=='man':
                    man1=destination/'man1';man1.mkdir()
                    (man1/'gar.1').write_text(support.render_roff(graph),encoding='utf-8',newline='\n')
                    commands={graph['documents'][p]['tree'].getroot().get('id','').removeprefix('cmd-'):p for p in graph['order'] if graph['documents'][p]['tree'].getroot().get('id','').startswith('cmd-')}
                    if validator is None and set(commands)!=set(COMMAND_IDS):raise ValueError('Exactly twelve command references are required.')
                    for name,path in commands.items():(man1/('gar-'+name+'.1')).write_text(support.render_roff(graph,path),encoding='utf-8',newline='\n')
                    state['page_count']=1+len(commands);state['fixture_only']=validator is not None
                else:
                    temp=folder/'temp'/role;temp.mkdir(parents=True)
                    texi=folder/'info/gar.texi';info=folder/'info/gar.info'
                    if role=='info':texi.write_text(support.render_texinfo(graph),encoding='utf-8',newline='\n')
                    values=dict(map=staged['map'],output=destination,temp=temp,texi=texi,info=info,lang=lang,
                        pdf_style=staged_styles.get('pdf',[''])[0] if staged_styles.get('pdf') else '',
                        html_style=staged_styles.get('html',[''])[0] if staged_styles.get('html') else '')
                    command=_command(config,role,values)
                    if runner is None and not (Path(command[0]).is_file() or shutil.which(command[0])):raise ValueError('Tool executable is unavailable.')
                    environment=os.environ.copy()
                    if config.get('java_home'):
                        environment['JAVA_HOME']=config['java_home']
                        environment['PATH']=str(Path(config['java_home'])/'bin')+os.pathsep+environment.get('PATH','')
                    # FR : Ne pas lancer de processus si la réserve est déjà
                    # perdue ; man et le Texinfo généré restent conservés.
                    # EN: Do not launch below reserve; preserve lightweight man
                    # and generated Texinfo. Root separately monitors running tools.
                    state['disk_free_before_tool_bytes']=shutil.disk_usage(destination).free
                    if state['disk_free_before_tool_bytes']<MINIMUM_FREE_BYTES:
                        raise ValueError('Insufficient disk reserve before external tool (512 MiB).')
                    process=execute(command,cwd=destination,env=environment,timeout=config.get('timeout_seconds',600))
                    logs=folder/'logs';logs.mkdir(exist_ok=True)
                    for field in ('stdout','stderr'):
                        text=getattr(process,field,'') or ''
                        if isinstance(text,bytes):text=text.decode('utf-8',errors='replace')
                        (logs/(role+'.'+field+'.txt')).write_text(text,encoding='utf-8',newline='\n')
                    state['returncode']=process.returncode;state['command']=command
                    if process.returncode:raise ValueError('Tool returned nonzero: '+str(process.returncode))
                    expected=destination/('manual.pdf' if role=='pdf' else 'index.html' if role=='html' else 'gar.info')
                    if role=='html':_index(graph,staged,destination)
                    if not expected.is_file() or expected.stat().st_size==0:raise ValueError('Expected generated artifact is missing or empty.')
                    if role=='html':state['offline_check']=validate_html(destination)
                state['files']=[dict(path=p.relative_to(output).as_posix(),sha256=support._sha(p)) for p in _walk(destination,output)]
                state.update(status='generated',generated=True)
            except (OSError,ValueError,RuntimeError,subprocess.SubprocessError,support.etree.LxmlError) as exc:
                state['errors'].append(str(exc))
            finally:
                try:
                    state['files']=[dict(path=p.relative_to(output).as_posix(),sha256=support._sha(p)) for p in _walk(destination,output)]
                except (OSError,ValueError) as exc:
                    state.update(status='failed',generated=False)
                    state['errors'].append('Output audit failed: '+str(exc))
        try:
            for path,digest in inputs.items():
                if support._sha(support._public(path,root,regular=True))!=digest:raise ValueError('An input changed during publication.')
            result['all_inputs_unchanged']=True
        except (OSError,ValueError) as exc:
            result['all_inputs_unchanged']=False;result['errors'].append(str(exc))
        result['status']='complete' if not result['errors'] and all(s['generated'] for s in result['formats'].values()) else 'partial'
    if support._sha(support._path(config_path,root,regular=True))!=config_sha:report['errors'].append('Configuration changed during publication.')
    if support._sha(support._path(version_path,root,regular=True))!=version_sha:report['errors'].append('VERSION changed during publication.')
    report['complete']=bool(not report['errors'] and all(l['status']=='complete' for l in report['languages'].values()))
    report['status']='complete' if report['complete'] else 'partial'
    with (output/'publication.json').open('x',encoding='utf-8',newline='\n') as stream:json.dump(report,stream,ensure_ascii=False,indent=2,allow_nan=False)
    return report


def main(argv=None):
    parser=argparse.ArgumentParser(description='Publier FR/EN depuis DITA en PDF2/FOP, HTML5, man et Info / Publish FR/EN from DITA to PDF2/FOP, HTML5, man and Info.')
    parser.add_argument('--config',required=True,help='Configuration JSON des outils préparés / JSON configuration of prepared tools')
    parser.add_argument('--output',required=True,help='Nouveau dossier sous local/, sans écrasement / New folder under local/, no overwrite')
    args=parser.parse_args(argv)
    try:report=publish(args.config,args.output)
    except (OSError,ValueError,support.etree.LxmlError) as exc:
        print('Publication refusée / Publication refused: '+str(exc),file=sys.stderr);return 1
    print('Tous les formats sont générés / All formats generated.' if report['complete'] else 'Publication partielle : lire publication.json et les journaux / Partial publication: read publication.json and format logs.')
    return 0 if report['complete'] else 1


if __name__=='__main__':raise SystemExit(main())
