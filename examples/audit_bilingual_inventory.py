# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Recenser les supports suivis par Git, sans exécuter leurs sources.

EN: Inventory Git-tracked language surfaces without executing source files.
Counts and FR/EN markers are review aids, never translation-quality scores.
No archive, network service, ignored local folder or FITS contents are read.
"""
import argparse
import ast
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import subprocess
import tokenize

ROOT = Path(__file__).resolve().parents[1]
SELF_REPORT = 'docs/i18n/inventory.json'
SPECIAL_PAIRS = {'docs/PROPOSITIONS-SEESTAR-S50.md':
                 'docs/SEESTAR-S50-FITS-RECOMMENDATIONS.en.md'}
TEXT_EXTENSIONS = {'.md','.py','.svg','.tex','.bib','.ps1','.txt','.bat','.sh'}
PRIVATE_ROOTS = {'local','private','data','catalogs','indexes','runs','reports','cache',
                 '.agents','.codex','.aws','.venv','venv'}


def _git(root, *args, allow_missing=False):
    """FR : Lire les métadonnées Git locales. EN: Read local Git metadata."""
    result = subprocess.run(['git','-C',str(root),*args],capture_output=True,check=False)
    if result.returncode and not allow_missing:
        raise ValueError('Métadonnées Git indisponibles / Git metadata unavailable.')
    return None if result.returncode else result.stdout


def markdown_peer(name):
    """FR : Garder les liens existants. EN: Preserve existing language paths."""
    reverse = {v:k for k,v in SPECIAL_PAIRS.items()}
    if name in SPECIAL_PAIRS:
        return 'source',SPECIAL_PAIRS[name]
    if name in reverse:
        return 'english_mirror',reverse[name]
    path = PurePosixPath(name)
    if path.parts[:2] == ('docs','en'):
        return 'english_mirror',str(PurePosixPath('docs',*path.parts[2:]))
    if name.endswith('.en.md'):
        return 'english_mirror',name[:-6]+'.md'
    if path.parts[0] == 'docs':
        return 'source',str(PurePosixPath('docs','en',*path.parts[1:]))
    return 'source',str(path.with_name(path.stem+'.en.md'))


def classify(name):
    """FR : Classer sans interpréter de données scientifiques. EN: Classify only."""
    path = PurePosixPath(name)
    suffix = path.suffix.casefold()
    if name == 'COPYING': return 'official_license_preserve'
    if name.startswith('docs/i18n/'): return 'inventory_metadata'
    if suffix == '.md': return 'markdown'
    if suffix == '.py': return 'python_comments_and_docstrings'
    if suffix == '.svg': return 'figure_text_and_descriptions'
    if suffix in ('.png','.gif','.jpg','.jpeg','.pdf'): return 'binary_media_captions'
    if suffix == '.tex': return 'scientific_manuscript'
    if suffix == '.bib': return 'bibliography_preserve_official_titles'
    if suffix in ('.fit','.fits','.fts','.csv'): return 'scientific_data_preserve'
    if suffix in ('.json','.toml','.yml','.yaml'): return 'machine_format_context_review'
    if suffix in ('.txt','.ps1','.bat','.sh'): return 'other_text_context_review'
    return 'repository_metadata_or_other'


def python_signals(text):
    """FR : Analyser la syntaxe, jamais le comportement. EN: Parse, never run.

    A missing marker does not prove monolingual content. A present marker does
    not prove that every explanation is bilingual, useful or correct.
    """
    try:
        tree = ast.parse(text)
        functions = [n for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))]
        classes = [n for n in ast.walk(tree) if isinstance(n,ast.ClassDef)]
        carriers = [tree]+functions+classes
        docs = [ast.get_docstring(n,clean=False) for n in carriers]
        comments = [t.string for t in tokenize.generate_tokens(io.StringIO(text).readline)
                    if t.type == tokenize.COMMENT]
    except (SyntaxError,tokenize.TokenError,IndentationError) as exc:
        return dict(parse_status='error',error_type=type(exc).__name__,
                    line=getattr(exc,'lineno',None),language_quality_assessed=False)
    prose = '\n'.join([d for d in docs if d]+comments)
    return dict(parse_status='parsed_without_execution',function_count=len(functions),
        class_count=len(classes),docstring_count=sum(d is not None for d in docs),
        functions_without_docstrings=sum(ast.get_docstring(n) is None for n in functions),
        comment_token_count=len(comments),has_fr_marker=bool(re.search(r'\bFR\s*:',prose)),
        has_en_marker=bool(re.search(r'\bEN\s*:',prose)),language_quality_assessed=False)


def _linked_component(root, name):
    """FR : Arrêter avant un parent lié. EN: Stop before traversing a linked parent."""
    current = root
    for part in PurePosixPath(name).parts:
        current = current/part
        if current.is_symlink() or current.is_junction():
            return True
    return False


def _checked_root(path):
    """FR : Vérifier avant résolution. EN: Check root components before resolution."""
    lexical = Path(os.path.abspath(path))
    if _linked_component(Path(lexical.anchor),lexical.relative_to(lexical.anchor).as_posix()):
        raise ValueError('Racine liée refusée / Linked repository root refused.')
    return lexical.resolve()


def _new_output(root, path):
    """FR : Confiner avant tout sondage. EN: Confine before filesystem probes."""
    lexical = Path(os.path.abspath(path))
    if root not in lexical.parents or '.git' in lexical.relative_to(root).parts:
        raise ValueError('Choisir un nouveau fichier dans le dépôt / Choose a new repository file.')
    if _linked_component(root,lexical.relative_to(root).as_posix()):
        raise ValueError('Sortie liée refusée / Linked output refused.')
    output = lexical.resolve()
    if root not in output.parents or output.exists():
        raise ValueError('Choisir un nouveau fichier dans le dépôt / Choose a new repository file.')
    return output


def inventory(root):
    """FR : Créer un instantané des fichiers suivis. EN: Snapshot tracked files.

    Git modes are checked before touching a file. Symlinks, submodules and
    scientific/binary data are listed without following links or reading bytes.
    The generated inventory excludes itself to avoid recursive self-hashing.
    """
    root = _checked_root(root)
    top = _git(root,'rev-parse','--show-toplevel').decode('utf-8').strip()
    if Path(top).resolve() != root:
        raise ValueError('Choisir la racine du dépôt / Choose the repository root.')
    staged = _git(root,'ls-files','--stage','-z')
    tracked = {}
    for raw in staged.split(b'\0'):
        if not raw: continue
        header,name = raw.split(b'\t',1)
        mode,oid,stage = header.decode('ascii').split()
        name = name.decode('utf-8')
        path = PurePosixPath(name)
        if path.is_absolute() or '..' in path.parts or PureWindowsPath(name).drive or stage != '0':
            raise ValueError('Index Git non résolu ou chemin invalide / Invalid Git index path.')
        tracked[name] = (mode,oid)
    records = []
    private_skipped = 0
    for name,(mode,oid) in sorted(tracked.items()):
        if name == SELF_REPORT: continue
        if PurePosixPath(name).parts[0] in PRIVATE_ROOTS:
            private_skipped += 1
            continue
        path = root/name
        kind = classify(name)
        row = dict(path=name,category=kind,git_blob_oid=oid,content_read=False,
                   review_status='manual_review_pending',language_quality_assessed=False)
        if kind == 'markdown':
            role,peer = markdown_peer(name)
            row.update(language_role=role,peer=peer,peer_tracked=peer in tracked,
                       parity_verified=False)
        if mode == '120000':
            row['review_status'] = 'symlink_not_followed'
        elif mode == '160000':
            row['review_status'] = 'submodule_not_traversed'
        elif (PurePosixPath(name).suffix.casefold() in TEXT_EXTENSIONS
              and kind not in ('scientific_data_preserve','inventory_metadata')):
            try:
                if _linked_component(root,name):
                    row['review_status'] = 'linked_component_not_followed'
                    records.append(row)
                    continue
                # FR : Normaliser seulement les fins de ligne du relevé textuel.
                # EN: Canonicalise line endings for the textual snapshot only.
                text = path.read_text(encoding='utf-8-sig')
                canonical = text.replace('\r\n','\n').replace('\r','\n').encode('utf-8')
                row.update(content_read=True,canonical_text_sha256=hashlib.sha256(canonical).hexdigest(),
                           line_count=len(text.splitlines()))
                if kind == 'python_comments_and_docstrings':
                    row['python_signals'] = python_signals(text)
            except (OSError,UnicodeError) as exc:
                row.update(review_status='unreadable',error_type=type(exc).__name__)
        records.append(row)
    revision = _git(root,'rev-parse','--verify','HEAD',allow_missing=True)
    committed_at = _git(root,'show','-s','--format=%cI','HEAD',allow_missing=True) if revision else None
    sources = [r for r in records if r['category'] == 'markdown' and r.get('language_role') == 'source']
    return dict(inventory_schema_version='1.0',source_revision=revision.decode('ascii').strip() if revision else None,
        source_commit_time=committed_at.decode('ascii').strip() if committed_at else None,
        working_tree_dirty=None,working_tree_status_assessed=False,
        scope='git_index_paths_and_current_public_text',excluded_self_report=SELF_REPORT,
        source_execution_performed=False,scientific_data_file_contents_read=False,
        fits_contents_read=False,binary_media_contents_read=False,
        all_project_bilingual_verified=False,language_quality_assessed=False,
        summary=dict(tracked_records=len(records),categories=dict(sorted(Counter(r['category'] for r in records).items())),
                     excluded_private_entries=private_skipped,
                     markdown_sources=len(sources),sources_with_tracked_peer=sum(r['peer_tracked'] for r in sources)),
        records=records)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--output',type=Path,help='Nouveau fichier dans le dépôt / New file inside the repository')
    args = parser.parse_args()
    try:
        result = inventory(args.root)
        if args.output:
            root = _checked_root(args.root)
            output = _new_output(root,args.output)
            output.parent.mkdir(parents=True,exist_ok=True)
            output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(result['summary'],ensure_ascii=False))
    except (OSError,ValueError) as exc:
        parser.exit(1,f'Erreur / Error: {exc}\n')
