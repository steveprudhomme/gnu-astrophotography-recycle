# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Contrôles DITA publics, validation XSD locale et rendu man/Info.

Aucune source scientifique ou archive d'observation n'est importée. Les DITA
publics restent sous docs/ ; la grammaire figée est l'exception de cache local.
EN: Public DITA guards, offline XSD validation, man/Info rendering. No scientific
engine or observational archive is imported. Content stays below docs/; the
pinned official grammar is the dedicated local-cache exception.
"""
from pathlib import Path
import copy
import html
import shutil
import argparse
import hashlib
import json
import os
import re
import stat
import sys
from urllib.parse import quote, unquote, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
_RUNTIME = ROOT / 'local/doc-runtime'
if _RUNTIME.is_dir():
    sys.path.insert(0, str(_RUNTIME))
from lxml import etree

GRAMMAR_ZIP_SHA256 = '2189a73cdc8f1d10b9045418ad46c81c355eb52cad721116978a87a3006467dd'
GRAMMAR_URL = 'https://docs.oasis-open.org/dita/dita/v1.3/os/part2-tech-content/tech-content-grammars/'
REPOSITORY_BLOB = 'https://github.com/steveprudhomme/gnu-astrophotography-recycle/blob/main/'
XML_LANG = '{http://www.w3.org/XML/1998/namespace}lang'
XML_SPACE = '{http://www.w3.org/XML/1998/namespace}space'
TOPICS = {'topic', 'concept', 'reference', 'task', 'troubleshooting'}
SUPPORTED = TOPICS | {'map', 'title', 'topicmeta', 'shortdesc', 'prolog', 'metadata',
    'othermeta', 'topicref', 'body', 'conbody', 'refbody', 'refsyn', 'section',
    'taskbody', 'prereq', 'context', 'steps', 'step', 'cmd', 'info', 'stepresult',
    'result', 'postreq', 'troublebody', 'condition', 'troubleSolution', 'cause',
    'remedy', 'p', 'codeph', 'codeblock', 'ul', 'ol', 'li', 'simpletable',
    'sthead', 'stentry', 'strow', 'fig', 'image', 'alt', 'desc', 'xref',
    'related-links', 'link', 'linktext', 'b', 'i', 'u', 'note'}
COMMON_ATTRIBUTES = {'id', 'class', XML_LANG, XML_SPACE, 'outputclass'}
ATTRIBUTES = {
    'topicref': {'href', 'format', 'scope', 'type', 'navtitle'},
    'xref': {'href', 'format', 'scope', 'type'},
    'link': {'href', 'format', 'scope', 'type'},
    'image': {'href', 'placement', 'align'},
    'othermeta': {'name', 'content'},
    'simpletable': {'relcolwidth', 'keycol'},
    'note': {'type'},
}
BLOCK_CONTAINERS = {'body', 'conbody', 'refbody', 'taskbody', 'troublebody', 'info', 'remedy', 'troubleSolution'}
INLINE = {'codeph', 'xref', 'b', 'i', 'u', 'linktext'}


def _path(path, root, *, regular=False):
    """FR : Vérifier la frontière avant tout sondage et refuser les reparse points.
    EN: Check lexical containment before probing and reject every reparse point.
    This guard is not a race-free operating-system sandbox.
    """
    root = Path(os.path.abspath(os.fspath(root)))
    path = Path(path)
    path = Path(os.path.abspath(os.fspath(path if path.is_absolute() else root / path)))
    if path == root or root not in path.parents:
        raise ValueError('A dedicated path beneath the project root is required.')
    for component in (*reversed(path.parents), path):
        try:
            info = component.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(info.st_mode)
                or getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError('Links, junctions and reparse points are refused.')
    if regular and not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError('A regular project file is required.')
    return path


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _public(path, root, *, regular=False):
    """FR : Les contenus publiables restent sous docs/, jamais dans local/.
    Vérifier cette frontière avant le sondage d'un chemin privé potentiel.
    EN: Publishable content stays below docs/, never local/. Check this boundary
    before probing a potentially private source; grammar caches use another guard.
    """
    root = Path(root).absolute()
    candidate = Path(path)
    candidate = Path(os.path.abspath(candidate if candidate.is_absolute() else root/candidate))
    if root/'docs' not in candidate.parents:
        raise ValueError('Manual sources, links and images must remain beneath project docs/.')
    return _path(candidate, root, regular=regular)


class _DenyExternal(etree.Resolver):
    def resolve(self, url, pubid, context):
        raise ValueError('External XML resolution is disabled: ' + str(url))


def _parse(path, raw=None):
    """FR : Aucun DTD chargé, aucune entité résolue, aucun réseau.
    Les limites d'amplification libxml restent actives (huge_tree=False).
    EN: Load no DTD, resolve no entity and use no network. Keep libxml's
    amplification limits active; reject entity declarations and processing instructions.
    """
    parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True,
                             huge_tree=False, remove_blank_text=False)
    parser.resolvers.add(_DenyExternal())
    try:
        element = etree.fromstring(path.read_bytes() if raw is None else raw, parser, base_url=path.as_uri())
    except (etree.XMLSyntaxError, OSError) as exc:
        raise ValueError('Invalid or externally dependent XML: ' + str(path.name)) from exc
    tree = element.getroottree()
    dtd = tree.docinfo.internalDTD
    if ((dtd is not None and list(dtd.iterentities()))
            or any(isinstance(node, etree._Entity) for node in tree.iter())
            or tree.xpath('//processing-instruction()')):
        raise ValueError('XML entities and processing instructions are unsupported.')
    return tree


class OfficialValidator:
    """FR : XSD officiels et catalogues locaux vérifiés contre le ZIP figé.
    Chaque fichier réellement chargé est comparé à son membre dans l'archive.
    Aucun téléchargement, expansion DTD ou repli réseau n'est possible.
    EN: Official XSDs/catalogues checked against the pinned local archive. Check
    every loaded file against its ZIP member; never download or fall back to a network.
    """
    def __init__(self, project_root=ROOT):
        self.root = Path(project_root).absolute()
        self.grammar = _path('local/doc-tools/dita-1.3/tech-content-grammars', self.root)
        archive = _path('local/doc-tools/dita-v1.3-os-part2-tech-content-grammars.zip', self.root, regular=True)
        if _sha(archive) != GRAMMAR_ZIP_SHA256:
            raise ValueError('Official DITA grammar archive SHA-256 differs.')
        self.expected, self.registry, self.schemas, self.loaded = {}, {}, {}, {}
        with zipfile.ZipFile(archive) as zipped:
            for member in zipped.infolist():
                if member.is_dir():
                    continue
                name = member.filename
                if not name.startswith('tech-content-grammars/'):
                    raise ValueError('Unexpected official grammar archive layout.')
                relative = name[len('tech-content-grammars/'):]
                if any(p in ('', '.', '..') for p in relative.split('/')) or relative in self.expected:
                    raise ValueError('Unsafe or repeated grammar archive member.')
                self.expected[relative] = hashlib.sha256(zipped.read(member)).hexdigest()
        for relative in sorted(self.expected):
            # FR : Utiliser la distribution XSD schema/, sans la mélanger à
            # l'alternative schema-url/ qui redéfinit les mêmes URN.
            # EN: Use the schema/ XSD distribution, not its alternative
            # schema-url/ catalogues which redefine the same URNs.
            if relative.startswith('schema/') and relative.endswith('catalog.xml'):
                path, raw = self._checked(self.grammar / relative)
                catalog = etree.fromstring(raw, self._parser(), base_url=path.as_uri())
                for item in catalog.iter():
                    if not isinstance(item.tag, str):
                        continue
                    kind = etree.QName(item).localname
                    key = item.get('name') if kind == 'uri' else item.get('systemId') if kind == 'system' else item.get('publicId') if kind == 'public' else None
                    if key and item.get('uri'):
                        # FR : Des catalogues DTD officiels citent des modules
                        # absents et inutilisés ici. Vérifier leurs octets seulement
                        # s'ils sont réellement demandés par la validation XSD.
                        # EN: Official DTD catalogues also name absent modules;
                        # verify bytes only when actually requested by XSD validation.
                        target = _path(path.parent / item.get('uri'), self.grammar)
                        if key in self.registry and self.registry[key] != target:
                            raise ValueError('Conflicting official catalogue identifiers.')
                        self.registry[key] = target

    def _checked(self, path):
        path = _path(path, self.grammar, regular=True)
        relative = path.relative_to(self.grammar).as_posix()
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if self.expected.get(relative) != digest:
            raise ValueError('Extracted grammar differs from the pinned archive: ' + relative)
        self.loaded[relative] = digest
        return path, raw

    def _parser(self):
        owner = self
        class LocalOfficial(etree.Resolver):
            def resolve(self, url, pubid, context):
                target = owner.registry.get(url) or owner.registry.get(pubid)
                if target is None and url.startswith(GRAMMAR_URL):
                    target = owner.grammar / unquote(url[len(GRAMMAR_URL):])
                if target is None:
                    split = urlsplit(url)
                    if split.scheme == 'file':
                        text = unquote(split.path)
                        if re.match(r'^/[A-Za-z]:/', text):
                            text = text[1:]
                        target = Path(text)
                    elif not split.scheme:
                        target = Path(unquote(url))
                    else:
                        raise ValueError('Unknown external grammar identifier: ' + url)
                path, raw = owner._checked(target)
                return self.resolve_string(raw, context, base_url=path.as_uri())
        parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True, huge_tree=False)
        parser.resolvers.add(LocalOfficial())
        return parser

    def __call__(self, path, tree):
        kind = tree.getroot().tag
        if kind not in TOPICS | {'map'}:
            raise ValueError('No supported official schema for root: ' + str(kind))
        if kind not in self.schemas:
            schema_path, raw = self._checked(self.grammar / f'schema/technicalContent/xsd/{kind}.xsd')
            self.schemas[kind] = etree.XMLSchema(etree.fromstring(raw, self._parser(), base_url=schema_path.as_uri()))
        schema = self.schemas[kind]
        if not schema.validate(tree):
            raise ValueError('Official DITA XSD validation failed: ' + str(schema.error_log))
        return dict(method='official_dita_1.3_xsd', valid=True,
                    schema=f'schema/technicalContent/xsd/{kind}.xsd', grammar_zip_sha256=GRAMMAR_ZIP_SHA256)


def _structure(tree):
    """FR : Refuser explicitement toute balise ou sémantique non projetée.
    EN: Explicitly refuse unsupported elements/attributes instead of flattening them.
    """
    ids, metadata = {}, []
    for node in tree.iter():
        if not isinstance(node.tag, str):
            continue
        if node.tag not in SUPPORTED:
            raise ValueError('Unsupported DITA element: ' + node.tag)
        allowed = COMMON_ATTRIBUTES | ATTRIBUTES.get(node.tag, set())
        if set(node.attrib) - allowed:
            raise ValueError('Unsupported DITA attribute on ' + node.tag + ': ' + ', '.join(sorted(set(node.attrib) - allowed)))
        identifier = node.get('id')
        if identifier:
            if identifier in ids:
                raise ValueError('Repeated DITA ID: ' + identifier)
            ids[identifier] = node
        if node.tag == 'othermeta':
            if not node.get('name') or node.get('content') is None:
                raise ValueError('othermeta requires name and content.')
            metadata.append(dict(name=node.get('name'), content=node.get('content')))
        if node.tag in ('codeblock', 'codeph') and len(node):
            raise ValueError('Mixed markup inside code is unsupported; preserve plain code text.')
    root = tree.getroot()
    if not root.get('id') or root.find('title') is None:
        raise ValueError('Every map/topic requires an ID and a title.')
    return ids, metadata


def _reference(source, href, root):
    """FR : Classer un lien sans requête ; confiner avant toute lecture locale.
    EN: Classify a link without requests; confine local paths before reading them.
    """
    if not isinstance(href, str) or not href or any(ord(c) < 32 for c in href):
        raise ValueError('A nonempty link without control characters is required.')
    split = urlsplit(href)
    if split.scheme:
        if split.scheme not in ('https', 'http', 'mailto'):
            raise ValueError('Unsupported link scheme: ' + split.scheme)
        return dict(external=True, href=href)
    if split.netloc or split.query:
        raise ValueError('Network-relative or queried local links are unsupported.')
    target = _public(source.parent / unquote(split.path), root, regular=True) if split.path else source
    return dict(external=False, path=target, fragment=unquote(split.fragment), href=href)


def _anchor(path, identifier, root):
    return 'dita-' + hashlib.sha256((path.relative_to(root).as_posix() + '#' + identifier).encode('utf-8')).hexdigest()[:20]


def collect_graph(map_path, *, project_root=ROOT, validator=None):
    """FR : Graphe ordonné, parents explicites et validation de tous les liens.
    EN: Ordered graph with explicit parents and validation of every local link.
    Injected validators are labelled fixtures, never official validation.
    """
    root = Path(project_root).absolute()
    entry = _public(map_path, root, regular=True)
    validation = OfficialValidator(root) if validator is None else validator
    documents, order, sequence, parents, proofs, active = {}, [], [], {}, [], set()
    def visit(path, parent=None, navigation=None):
        if path in active:
            raise ValueError('DITA inclusion cycle.')
        if path in documents:
            raise ValueError('Repeated DITA inclusion.')
        active.add(path)
        raw = path.read_bytes()
        tree = _parse(path, raw)
        ids, metadata = _structure(tree)
        proof = validation(path, tree)
        if not isinstance(proof, dict) or proof.get('valid') is False:
            raise ValueError('Document validation refused.')
        kind = tree.getroot().tag
        if kind not in TOPICS | {'map'}:
            raise ValueError('Unsupported included root.')
        documents[path] = dict(tree=tree, ids=ids, kind=kind, metadata=metadata,
            sha256=hashlib.sha256(raw).hexdigest(), navigation_title=navigation)
        proofs.append(dict(path=path.relative_to(root).as_posix(), **proof))
        parents[path] = parent
        sequence.append(path)
        if kind == 'map':
            def references(container, ancestor):
                for ref in container:
                    if not isinstance(ref.tag,str) or ref.tag != 'topicref':
                        continue
                    target = _reference(path, ref.get('href'), root)
                    if target['external'] or target['path'].suffix not in ('.dita','.ditamap'):
                        raise ValueError('Only explicit local DITA inclusions are supported.')
                    visit(target['path'], ancestor, ref.get('navtitle'))
                    item = documents[target['path']]
                    if target['fragment'] and target['fragment'] != item['tree'].getroot().get('id'):
                        raise ValueError('topicref must select a whole root.')
                    if ref.get('type') and ref.get('type') != item['kind']:
                        raise ValueError('topicref type disagrees with its target.')
                    references(ref, target['path'])
            references(tree.getroot(), path)
        else:
            order.append(path)
        active.remove(path)
    visit(entry)
    if documents[entry]['kind'] != 'map':
        raise ValueError('The entry point must be a map.')
    language = documents[entry]['tree'].getroot().get(XML_LANG,'')[:2]
    if language not in ('fr','en'):
        raise ValueError('French or English xml:lang is required.')
    graph = dict(project_root=root,map=entry,documents=documents,order=order,
        sequence=sequence,parents=parents,language=language,validations=proofs,
        validation_mode='official_xsd' if validator is None or isinstance(validation,OfficialValidator) else 'injected_fixture',
        grammar_loaded=dict(validation.loaded) if isinstance(validation,OfficialValidator) else {},
        assets={},linked_files={},links={})
    for path,doc in documents.items():
        lang=doc['tree'].getroot().get(XML_LANG)
        if lang and lang[:2]!=language:
            raise ValueError('Mixed manual languages.')
        for node in doc['tree'].iter():
            if not isinstance(node.tag,str):
                continue
            if node.tag=='image':
                fig=node.getparent()
                if (fig is None or fig.tag!='fig' or node.find('alt') is None
                        or not _text(node.find('alt')).strip() or fig.find('desc') is None
                        or not _text(fig.find('desc')).strip()):
                    raise ValueError('Images require figure, alternative text and description.')
            if node.tag not in ('xref','link','image'):
                continue
            link=_reference(path,node.get('href'),root)
            graph['links'][path,node.get('href')]=link
            if link['external']:
                if node.tag=='image':
                    raise ValueError('Remote images are forbidden.')
                continue
            target=link['path']
            if node.tag=='image':
                if link['fragment'] or target.suffix.casefold() not in ('.png','.jpg','.jpeg','.svg','.pdf'):
                    raise ValueError('Unsupported image asset.')
                graph['assets'][target]=_sha(target)
            elif target.suffix in ('.dita','.ditamap'):
                if target not in documents:
                    raise ValueError('Linked topics must be explicitly included.')
                fragment=link['fragment'] or documents[target]['tree'].getroot().get('id')
                parts=fragment.split('/')
                if (len(parts)>2 or any(x not in documents[target]['ids'] for x in parts)
                        or len(parts)==2 and parts[0]!=documents[target]['tree'].getroot().get('id')):
                    raise ValueError('Unknown DITA link ID.')
                if documents[target]['ids'][parts[-1]].tag in ('prolog','metadata','othermeta','topicmeta','topicref'):
                    raise ValueError('Links into non-displayed editorial metadata are unsupported.')
            else:
                graph['linked_files'][target]=_sha(target)
                if link['fragment']:
                    if target.suffix!='.md':
                        raise ValueError('Unsupported non-Markdown local fragment.')
                    anchors=[]; counts={}
                    for title in re.findall(r'^#{1,6}\s+(.+)$',target.read_text(encoding='utf-8'),re.M):
                        base=''.join(c for c in re.sub(r'<[^>]*>','',title).lower().strip().replace('`','') if c.isalnum() or c in (' ','-','_')).replace(' ','-')
                        count=counts.get(base,0); counts[base]=count+1
                        anchors.append(base+('-'+str(count) if count else ''))
                    if link['fragment'] not in anchors:
                        raise ValueError('Missing Markdown anchor.')
    graph['files']={path:doc['sha256'] for path,doc in documents.items()}
    for collection in (graph['assets'],graph['linked_files']):
        for path,digest in collection.items():
            if path in graph['files'] and graph['files'][path]!=digest:
                raise ValueError('Input changed during graph construction.')
            graph['files'][path]=digest
    verify_inputs(graph)
    return graph


def _text(node):
    return ''.join(node.itertext()) if node is not None else ''


def verify_inputs(graph):
    """FR : Recontrôler les seules entrées publiques, jamais leur source privée.
    EN: Recheck public inputs only, never an observational source device.
    """
    for path,digest in graph['files'].items():
        if _sha(_public(path,graph['project_root'],regular=True))!=digest:
            raise ValueError('A publication input changed: '+path.name)


def external_url(graph,link):
    if link['external']:
        return link['href']
    url=REPOSITORY_BLOB+quote(link['path'].relative_to(graph['project_root']).as_posix(),safe='/')
    if link['fragment']:
        url+='#'+quote(link['fragment'],safe='-_/')
    return url


def stage_graph(graph,destination):
    """FR : Une racine commune contient maps, sujets et toutes leurs images.
    Les commandes et le texte ne sont jamais remplacés, seuls les href changent.
    EN: Stage maps/topics/assets under one root. Rewrite href attributes only;
    never substitute text or command strings.
    """
    root=graph['project_root']; destination=_path(destination,root)
    if root/'local' not in destination.parents or destination.exists():
        raise ValueError('Choose a new staging directory below local/.')
    destination.mkdir(parents=True,exist_ok=False)
    locations={}
    for i,path in enumerate(graph['sequence']):
        if path==graph['map']:
            relative=Path('manual.ditamap')
        else:
            folder='maps' if graph['documents'][path]['kind']=='map' else 'topics'
            relative=Path(folder)/(f'{i:03}-'+hashlib.sha256(path.relative_to(root).as_posix().encode()).hexdigest()[:12]+path.suffix)
        locations[path]=destination/relative
    asset_locations={}
    for path,digest in graph['assets'].items():
        name=hashlib.sha256(path.relative_to(root).as_posix().encode()).hexdigest()[:12]+path.suffix.casefold()
        target=destination/'assets'/name
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(path,target)
        if _sha(target)!=digest:
            raise ValueError('Staged asset differs.')
        asset_locations[path]=target
    for path,doc in graph['documents'].items():
        element=copy.deepcopy(doc['tree'].getroot())
        target=locations[path]
        target.parent.mkdir(parents=True,exist_ok=True)
        for node in element.iter():
            if not isinstance(node.tag,str) or node.get('href') is None:
                continue
            link=_reference(path,node.get('href'),root)
            if not link['external'] and link['path'] in locations:
                href=quote(os.path.relpath(locations[link['path']],target.parent).replace('\\','/'),safe='/')
                if link['fragment']:
                    href+='#'+quote(link['fragment'],safe='-/')
                node.set('href',href)
            elif node.tag=='image':
                node.set('href',quote(os.path.relpath(asset_locations[link['path']],target.parent).replace('\\','/'),safe='/'))
            else:
                node.set('href',external_url(graph,link)); node.set('scope','external'); node.set('format','html')
        kind=doc['kind']; title={'map':'Map','topic':'Topic','concept':'Concept','reference':'Reference','task':'Task','troubleshooting':'Troubleshooting'}[kind]
        public='-//OASIS//DTD DITA '+('' if kind=='map' else '1.3 ')+title+'//EN'
        doctype=f'<!DOCTYPE {kind} PUBLIC "{public}" "{GRAMMAR_URL}dtd/technicalContent/dtd/{kind}.dtd">'
        target.write_bytes(etree.tostring(element,encoding='UTF-8',xml_declaration=True,doctype=doctype,pretty_print=False))
    verify_inputs(graph)
    return dict(map=locations[graph['map']],documents=locations,assets=asset_locations,
                files={str(p.relative_to(destination)).replace('\\','/'):_sha(p) for p in [*locations.values(),*asset_locations.values()]})


def roff_escape(text):
    """FR : Les données ne deviennent jamais des requêtes roff.
    EN: Never let literal data become roff requests or escapes.
    """
    result=text.replace('\\',r'\e').replace('-',r'\-')
    return '\n'.join((r'\&'+line if line.startswith(('.',"'")) else line) for line in result.split('\n'))


def texinfo_escape(text,argument=False):
    """FR : Protéger @ et accolades ; les commandes restent littérales.
    EN: Escape @ and braces; input commands remain literal, not Texinfo controls.
    """
    value=text.replace('@','@@').replace('{','@{').replace('}','@}')
    return value.replace(',','@comma{}') if argument else value


def _outline(graph):
    nodes=[]; by_doc={}; by_element={}; used={'Top'}
    def name(raw,path):
        raw=re.sub(r'[^\w.-]','-',raw)
        value=raw if raw not in used else raw+'-'+hashlib.sha256(path.as_posix().encode()).hexdigest()[:8]
        if value in used:raise ValueError('Repeated Info node.')
        used.add(value); return value
    top=dict(name='Top',path=graph['map'],element=graph['documents'][graph['map']]['tree'].getroot(),parent=None,children=[],depth=0)
    nodes.append(top);by_doc[graph['map']]=top
    def sections(container,parent,path):
        for item in container:
            if not isinstance(item.tag,str):continue
            if item.tag=='section':
                node=dict(name=name(item.get('id') or parent['name']+'-s'+str(len(parent['children'])+1),path),path=path,element=item,parent=parent,children=[],depth=parent['depth']+1)
                parent['children'].append(node);nodes.append(node);by_element[path,item]=node;sections(item,node,path)
            elif item.tag not in ('prolog','metadata','related-links'):
                sections(item,parent,path)
    for path in graph['sequence']:
        if path==graph['map']:continue
        element=graph['documents'][path]['tree'].getroot();parent=by_doc[graph['parents'][path]]
        node=dict(name=name(element.get('id'),path),path=path,element=element,parent=parent,children=[],depth=parent['depth']+1)
        parent['children'].append(node);nodes.append(node);by_doc[path]=node;by_element[path,element]=node
        sections(element,node,path)
    ordered=[]
    def walk(node):
        if node['depth']>4:raise ValueError('Info hierarchy exceeds four supported heading levels.')
        ordered.append(node)
        for child in node['children']:walk(child)
    walk(top)
    return ordered,by_doc,by_element


def _render(graph,backend,topic_path=None):
    """FR : Un rendu explicite par balise, sans aplatir les avertissements.
    EN: Explicit element rendering; unsupported positions fail rather than drop content.
    """
    root=graph['project_root']; info=backend=='info';esc=texinfo_escape if info else roff_escape
    outline,by_doc,by_element=_outline(graph)
    label={'fr':{'prereq':'Prérequis','context':'Contexte','stepresult':'Résultat attendu','result':'Résultat','postreq':'Après les étapes','condition':'Symptôme','cause':'Cause','remedy':'Solution','refsyn':'Syntaxe','related-links':'Liens associés'},'en':{'prereq':'Prerequisites','context':'Context','stepresult':'Expected result','result':'Result','postreq':'After the steps','condition':'Symptom','cause':'Cause','remedy':'Remedy','refsyn':'Syntax','related-links':'Related links'}}[graph['language']]
    def mixed(node,path):
        value=esc(node.text or '')
        for child in node:
            if isinstance(child.tag,str):
                if child.tag not in INLINE:raise ValueError('Unsupported inline content: '+child.tag)
                value+=block(child,path)
            value+=esc(child.tail or '')
        return value
    def children(node,path,omit=()):
        if (node.text or '').strip():raise ValueError('Unexpected structural text: '+node.tag)
        value=''
        for child in node:
            if isinstance(child.tag,str) and child.tag not in omit:value+=block(child,path)
            if (child.tail or '').strip():raise ValueError('Unexpected structural tail.')
        return value
    def mark(node,path):
        if not info or not node.get('id') or (path,node) in by_element:return ''
        return '@anchor{'+_anchor(path,node.get('id'),root)+'}\n'
    def reference(node,path):
        link=graph['links'][path,node.get('href')]
        caption=mixed(node,path) if node.tag=='xref' else mixed(node.find('linktext'),path) if node.find('linktext') is not None else esc(node.get('href'))
        if not caption.strip():caption=esc(node.get('href'))
        if not info:return caption+' ('+roff_escape(external_url(graph,link))+')'
        if not link['external'] and link['path'] in graph['documents']:
            dest=link['path'];identifier=(link['fragment'] or graph['documents'][dest]['tree'].getroot().get('id')).split('/')[-1]
            element=graph['documents'][dest]['ids'][identifier]
            target=by_element.get((dest,element)) or (by_doc[dest] if element is graph['documents'][dest]['tree'].getroot() else None)
            anchor=target['name'] if target else _anchor(dest,identifier,root)
            return '@ref{'+texinfo_escape(anchor,True)+',,'+caption.replace(',','@comma{}')+'}'
        return '@uref{'+texinfo_escape(external_url(graph,link),True)+','+caption.replace(',','@comma{}')+'}'
    def block(node,path):
        tag=node.tag;prefix=mark(node,path)
        if tag in ('prolog','metadata','othermeta','topicmeta'):return ''
        if tag=='section':
            if info:return emit_node(by_element[path,node])
            title=node.find('title');return '.SS "'+esc(_text(title)).replace('"',r'\(dq')+'"\n'+children(node,path,('title',))
        if tag in BLOCK_CONTAINERS:return prefix+children(node,path)
        if tag in ('p','shortdesc','cmd','desc'):return prefix+('' if info else '.PP\n')+mixed(node,path)+'\n\n'
        if tag in ('codeph','b','i','u'):
            value=mixed(node,path)
            return prefix+(('@'+{'codeph':'code','b':'strong','i':'emph','u':'emph'}[tag]+'{'+value+'}') if info else r'\f['+('CW' if tag=='codeph' else 'B' if tag=='b' else 'I')+']'+value+r'\f[]')
        if tag=='codeblock':
            text=node.text or ''
            return prefix+('@example\n'+texinfo_escape(text)+('' if text.endswith('\n') else '\n')+'@end example\n\n' if info else '.nf\n.ft CW\n'+roff_escape(text)+('' if text.endswith('\n') else '\n')+'.ft\n.fi\n')
        if tag in ('xref','link'):
            value=prefix+(mark(node.find('linktext'),path) if node.find('linktext') is not None else '')+reference(node,path)
            if tag=='link':
                if any(c.tag not in ('linktext','desc') for c in node if isinstance(c.tag,str)):raise ValueError('Unsupported related link content.')
                value+='\n\n'+''.join(block(d,path) for d in node.findall('desc'))
            return value
        if tag in ('ul','ol','steps'):
            environment='itemize @bullet' if tag=='ul' else 'enumerate'
            return prefix+('@'+environment+'\n'+children(node,path)+'@end '+environment.split()[0]+'\n' if info else '.RS\n'+children(node,path)+'.RE\n')
        if tag in ('li','step'):
            value=children(node,path) if len(node) and node[0].tag not in INLINE else mixed(node,path)
            return ('@item\n' if info else '.IP \\(bu 2\n')+prefix+value+'\n'
        if tag in label:
            return prefix+('@subheading '+label[tag]+'\n' if info else '.SS "'+label[tag]+'"\n')+children(node,path)
        if tag=='note':
            title=node.get('type','note')
            content=children(node,path) if len(node) and node[0].tag not in INLINE else mixed(node,path)
            return prefix+('@quotation '+esc(title)+'\n'+content+'\n@end quotation\n' if info else '.RS\n.B "'+esc(title)+'"\n'+content+'\n.RE\n')
        if tag=='simpletable':
            rows=[r for r in node if isinstance(r.tag,str)]
            counts={len(r.findall('stentry')) for r in rows}
            if len(counts)!=1 or not next(iter(counts)):raise ValueError('Ragged table.')
            n=next(iter(counts));value='@multitable @columnfractions '+' '.join([str(1/n)]*n)+'\n' if info else '.TS\nallbox tab(|);\n'+' '.join(['l']*n)+'.\n'
            for row in rows:
                if row.tag not in ('sthead','strow'):raise ValueError('Unsupported table row.')
                cells=[mark(c,path)+(children(c,path) if len(c) and c[0].tag not in INLINE else mixed(c,path)).strip() for c in row]
                cells[0]=mark(row,path)+cells[0]
                if info:value+=('@headitem ' if row.tag=='sthead' else '@item ')+' @tab '.join(cells)+'\n'
                else:value+='|'.join('T{\n'+c+'\nT}' for c in cells)+'\n'+('_\n' if row.tag=='sthead' else '')
            return prefix+value+('@end multitable\n' if info else '.TE\n')
        if tag=='fig':
            image=node.find('image');description=node.find('desc');title=node.find('title')
            if image is None or description is None:raise ValueError('Incomplete described figure.')
            if any(c.tag not in ('title','image','desc') for c in node if isinstance(c.tag,str)):raise ValueError('Unsupported figure content.')
            alt=mixed(image.find('alt'),path);desc=mixed(description,path);caption=mixed(title,path) if title is not None else alt
            words=('Figure : ','Texte de remplacement : ','Description : ') if graph['language']=='fr' else ('Figure: ','Alternative text: ','Description: ')
            value=esc(words[0])+caption+'\n\n'+esc(words[1])+alt+'\n\n'+esc(words[2])+desc+'\n\n'
            positions=''.join(mark(item,path) for item in (title,image,image.find('alt'),description) if item is not None)
            return prefix+positions+('@quotation\n'+value+'@end quotation\n' if info else '.RS\n'+value+'.RE\n')
        raise ValueError('Unsupported rendering position: '+str(tag))
    def title_of(node,navigation=False):
        doc=graph['documents'][node['path']]
        if navigation and node['element'] is doc['tree'].getroot() and doc.get('navigation_title'):
            return doc['navigation_title']
        return _text(node['element'].find('title'))
    def menu(node):
        if not node['children']:return ''
        return '@menu\n'+''.join('* '+child['name']+':: '+texinfo_escape(title_of(child,True)).replace('\n',' ')+'\n' for child in node['children'])+'@end menu\n\n'
    def emit_node(node):
        siblings=node['parent']['children'] if node['parent'] else []
        index=siblings.index(node) if siblings else 0
        nxt=siblings[index+1]['name'] if index+1<len(siblings) else ''
        previous=siblings[index-1]['name'] if index else ''
        up=node['parent']['name'] if node['parent'] else '(dir)'
        heading=['top','chapter','section','subsection','subsubsection'][node['depth']]
        result='@node '+node['name']+', '+nxt+', '+previous+', '+up+'\n@'+heading+' '+texinfo_escape(title_of(node))+'\n'+mark(node['element'].find('title'),node['path'])+menu(node)
        element=node['element'];path=node['path']
        if graph['documents'][path]['kind']=='map':
            for short in element.findall('./topicmeta/shortdesc'):result+=block(short,path)
        else:result+=children(element,path,('title',))
        for child in node['children']:
            if child['element'].tag!='section':result+=emit_node(child)
        return result
    if info:return emit_node(outline[0])
    paths=[topic_path] if topic_path is not None else graph['sequence']
    result='.\" t\n.TH "GAR'+('' if topic_path is None else '-'+graph['documents'][topic_path]['tree'].getroot().get('id','').removeprefix('cmd-')).upper()+'" "1" "" "GNU Astrophotography Recycle" "User Commands"\n'
    for path in paths:
        node=graph['documents'][path]['tree'].getroot()
        result+='.SH "'+roff_escape(_text(node.find('title'))).replace('"',r'\(dq')+'"\n'
        if graph['documents'][path].get('navigation_title'):result+='.PP\n'+roff_escape(graph['documents'][path]['navigation_title'])+'\n'
        if graph['documents'][path]['kind']=='map':
            for short in node.findall('./topicmeta/shortdesc'):result+=block(short,path)
        else:result+=children(node,path,('title',))
    return result


def render_roff(graph,topic_path=None):
    """FR : Source roff UTF-8 ; tbl est indiqué par le préambule man.
    EN: UTF-8 roff source; the man preamble declares the tbl preprocessor.
    """
    if topic_path is not None:topic_path=Path(topic_path)
    return _render(graph,'roff',topic_path)


def render_texinfo(graph,*,info_filename='gar.info'):
    """FR : Vraie structure Info Top/nœuds/menus, à compiler par makeinfo.
    EN: Actual Top/node/menu structure for a real makeinfo compiler, not plain text.
    Images retain their caption, alternative and full description in terminal Info.
    """
    if not re.fullmatch(r'[A-Za-z0-9_.-]+',info_filename):raise ValueError('Simple Info filename required.')
    return '\\input texinfo\n@documentencoding UTF-8\n@documentlanguage '+graph['language']+'\n@setfilename '+info_filename+'\n@settitle '+texinfo_escape(_text(graph['documents'][graph['map']]['tree'].getroot().find('title')))+'\n'+_render(graph,'info')+'\n@bye\n'
