# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Configurer des outils documentaires déjà téléchargés et vérifiés.
EN: Configure already downloaded documentation tools. No network, system
installation, LaTeX, astronomical data or shell evaluation is involved.
The lock file pins public archives/fonts; setup details remain in local/.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    """FR : Hacher les octets. EN: Hash file bytes without interpreting content."""
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def ordinary(path):
    """FR : Refuser chemins sortants, liens et jonctions avant lecture/écriture.
    EN: Reject escaping paths, symlinks and junctions before reading or writing.
    """
    path = Path(path).absolute()
    try:
        relative = path.relative_to(ROOT)
    except ValueError as exc:
        raise ValueError('Path must remain inside the project.') from exc
    if '..' in relative.parts:
        raise ValueError('Parent path components are refused.')
    current = ROOT
    for part in relative.parts:
        current /= part
        try:
            state = current.lstat()
        except FileNotFoundError:
            continue
        if current.is_symlink() or getattr(state, 'st_file_attributes', 0) & 0x400:
            raise ValueError('Link/junction refused: ' + str(current))
    return path


def configure(output, overwrite=False):
    """FR : Valider le cache puis écrire un lanceur Java et une config FOP.
    EN: Check the pinned cache, then write Java/FOP/publication configuration.
    Existing cache files are never deleted; explicit overwrite concerns setup
    files only. Texinfo/Info remain separately installed prerequisites.
    """
    output = ordinary(output)
    if ROOT/'local' not in output.parents or output.suffix != '.json':
        raise ValueError('Choose a JSON setup file under local/.')
    if output.exists() and not overwrite:
        raise ValueError('Setup exists; retain it or use explicit --overwrite.')
    tools = ordinary(ROOT/'local/doc-tools')
    lock = json.loads((ROOT/'requirements/manual-tools.lock.json').read_text(encoding='utf-8'))
    resources = lock['resources']
    archives = {}
    for item in resources:
        name = item['filename']
        if Path(name).name != name:
            raise ValueError('Unexpected resource filename.')
        candidates = [tools/'tool-downloads'/name, tools/name]
        if item.get('destination'):
            candidates.insert(0, ROOT/item['destination']/name)
        source = next((ordinary(p) for p in candidates if ordinary(p).is_file()), None)
        if source is None or digest(source) != item['sha256']:
            raise ValueError('Missing or changed pinned resource: ' + name)
        if name.endswith('.zip'):
            archives[item['name']] = source
    dita = ordinary(tools/'dita-ot-4.4.2')
    with zipfile.ZipFile(archives['Temurin JRE']) as zipped:
        java_name = zipped.namelist()[0].split('/')[0]
    java = ordinary(tools/java_name)
    if not (java/'bin/java.exe').is_file():
        raise ValueError('Extract the pinned Windows Java archive first.')
    grammar = tools/'dita-v1.3-os-part2-tech-content-grammars.zip'
    if not grammar.exists():
        grammar.write_bytes(archives['OASIS DITA grammars'].read_bytes())
    plugins = []
    for line in (dita/'config/env.bat').read_text(encoding='utf-8').splitlines():
        match = re.fullmatch(r'set "CLASSPATH=%CLASSPATH%;%DITA_HOME%([^\"]+)"', line.strip())
        if not match:
            raise ValueError('Unexpected DITA-OT classpath assignment.')
        path = ordinary(dita/match[1].lstrip('\\/').replace('\\','/'))
        if not path.is_file():
            raise ValueError('Missing DITA-OT plugin library.')
        plugins.append(path.as_posix())
    quote = lambda value: '"'+value.replace('\\','/')+'"'
    arguments = ['-Xmx2g', '-Djava.awt.headless=true', '-Dcli.log-format=plain',
        '-Dcli.color=false', '-Dfile.encoding=UTF-8', '-classpath',
        quote((dita/'lib/ant-launcher.jar').as_posix()+';'+(dita/'config').as_posix()),
        quote('-Dant.home='+dita.as_posix()), quote('-Ddita.dir='+dita.as_posix()),
        'org.apache.tools.ant.launch.Launcher', '-cp', quote(';'.join(plugins)),
        '-buildfile', quote((dita/'build.xml').as_posix()), '-main', 'org.dita.dost.invoker.Main']
    argument_file = ordinary(tools/'dita-java.args')
    argument_file.write_text('\n'.join(arguments)+'\n', encoding='utf-8')
    fop = ET.Element('fop', {'version':'1.0'})
    for name in ('strict-configuration','strict-validation'):
        ET.SubElement(fop,name).text='true'
    ET.SubElement(fop,'use-cache').text='false'
    renderer = ET.SubElement(ET.SubElement(fop,'renderers'),'renderer',{'mime':'application/pdf'})
    fonts = ET.SubElement(renderer,'fonts')
    for item in resources:
        name=item['filename']
        if not name.endswith('.ttf'):
            continue
        mono='Mono' in name
        entry=ET.SubElement(fonts,'font',{'embed-url':(tools/'fonts'/name).as_uri(),'kerning':'yes'})
        families=['Noto Sans Mono','monospace','Monospaced'] if mono else ['Noto Sans','sans-serif','serif','Sans','Serif']
        for family in families:
            ET.SubElement(entry,'font-triplet',{'name':family,'style':'italic' if 'Italic' in name else 'normal','weight':'bold' if 'Bold' in name else 'normal'})
    ET.indent(fop)
    fop_file=ordinary(tools/'fop-fonts.xml')
    ET.ElementTree(fop).write(fop_file,encoding='utf-8',xml_declaration=True)
    launcher=[(java/'bin/java.exe').as_posix(),'@'+argument_file.as_posix()]
    config={'publication_configuration_schema_version':'1.0',
        'maps':{lang:f'docs/dita/{lang}/manual.ditamap' for lang in ('fr','en')},
        'commands':{
            'pdf':launcher+['--input={map}','--format=pdf','--output={output}','--temp={temp}',
                '-Dpdf.formatter=fop','-Dcustomization.dir={pdf_style}','-Dargs.fo.userconfig='+fop_file.as_posix()],
            'html':launcher+['--input={map}','--format=html5','--output={output}','--temp={temp}',
                '-Dnav-toc=full','-Dargs.copycss=yes','-Dargs.css={html_style}','-Dargs.csspath=css'],
            # FR : Le nom court évite un chemin personnel dans l'en-tête Info.
            # EN: A basename avoids exposing a personal path in the Info header.
            'info':['wsl.exe','-d','Ubuntu','--cd','{output}','--exec','/usr/bin/makeinfo','--info','--no-split','--output=gar.info','gar.texi']},
        'path_styles':{'pdf':'native','html':'native','info':'wsl'},
        'java_home':java.as_posix(),
        'styles':{'pdf':['docs/dita/publishing/pdf'],'html':['docs/dita/publishing/manual.css']},
        'timeout_seconds':600}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return output


def main(argv=None):
    parser=argparse.ArgumentParser(description='Configurer les outils locaux figés, sans téléchargement ni installation. / Configure pinned local tools without downloading or installing them.')
    parser.add_argument('--output',type=Path,default=ROOT/'local/doc-tools/manual-tools.json',
        help='Nouveau JSON sous local/. / New JSON file beneath local/.')
    parser.add_argument('--overwrite',action='store_true',
        help='Régénérer la configuration existante. / Regenerate existing setup files.')
    args=parser.parse_args(argv)
    try:
        result=configure(args.output, args.overwrite)
    except (OSError,ValueError,KeyError,zipfile.BadZipFile) as exc:
        print('Configuration refusée / Setup refused: '+str(exc),file=sys.stderr)
        return 1
    print('Configuration du manuel / Manual tool configuration: '+str(result))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
