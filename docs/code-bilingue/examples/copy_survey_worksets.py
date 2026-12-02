# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# COPIE DE LECTURE / READING COPY — original: examples/copy_survey_worksets.py
# FR : Copie documentaire seulement ; ne pas importer ni exécuter.
# EN: Documentation-only copy; do not import or execute.
# FR : Le code garde le contexte du fichier original au commit db874af.
# EN: Code retains the original file context at commit db874af.
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Copier les seuls fichiers d'un plan, avec priorité aux copies locales.

Le plan et ses règles sont contrôlés avant la copie. Le cache est indexé par
empreinte de contenu ; cette égalité ne prouve pas une origine indépendante.
Sans entrée de cache pour l'empreinte choisie, la recette originale peut lire
le seul chemin d'archive sélectionné, sans parcourir les dossiers.

EN: Explicit manifest-selected copies only; local cache first, never scan archives.
The plan and its rules are checked before copying. Cache lookup uses content
hashes, which do not independently establish origin. The original recipe may
read an explicitly selected archive source only when its hash has no cache
entry; it never scans archive directories.
"""
import argparse
from pathlib import Path
from gar.astrometry import local_path
from gar.workset import digest,prepare_workset
import seestar_survey as survey

ROOT=Path(__file__).resolve().parents[1]


def copy(plan_path,output,cache_path=None,base=None):
    """FR : Construire des worksets et conserver un état pour chaque série.

    Un workset décrit les copies et leurs empreintes. Une ancienne copie
    modifiée reste un refus, sans remplacement automatique par l'archive.
    Les rapports sont locaux ; cette étape ne recherche aucun objet mobile.
    EN: Build worksets and retain an outcome for each selected series.
    A workset records copies and hashes. A changed cached copy remains a
    refusal, without automatic replacement from the archive. Reports stay
    local; this step searches for no moving objects.
    """
    # FR : checked_plan vérifie sélection, politique, inventaire et sources figées.
    # Cette lecture du manifeste ne vérifie pas la présence des archives.
    # EN: checked_plan verifies selection, policy, inventory and frozen sources.
    # Reading the manifest does not establish archive-device availability.
    base=ROOT/'local' if base is None else base;pp,p,watched=survey.checked_plan(plan_path,base)
    manifest=survey.slow.read(p['inventory_path']);known={}
    if cache_path is not None:
        # FR : Le cache est une liste explicite de worksets locaux à consulter.
        # Il ne déclenche aucune recherche de fichier sur un autre support.
        # EN: The cache explicitly lists local worksets to inspect.
        # It triggers no file discovery on another device.
        cp=local_path(cache_path,base);cache=survey.slow.read(cp);watched[cp]=digest(cp)
        if cache.get('survey_copy_cache_version')!='1.0' or not isinstance(cache.get('worksets'),list):
            raise ValueError('Liste locale de worksets version 1.0 requise.')
        for name in cache['worksets']:
            wp=local_path(name,base);w=survey.slow.read(wp);watched[wp]=digest(wp)
            if w.get('workset_schema_version')!='1.0' or w.get('success') is not True:raise ValueError('Workset local incomplet.')
            for item in w['files']:
                h=item['sha256_copy']
                # FR : Ces trois valeurs sont des déclarations conservées.
                # Les octets réels seront revérifiés si cette copie est utilisée.
                # EN: These three values are retained declarations.
                # Actual bytes are rechecked if the cached copy is selected.
                if item['sha256_before']!=h or item['sha256_after']!=h:raise ValueError('Ancienne copie non vérifiée.')
                source=local_path(wp.parent/item['local_copy'],base)
                if wp.parent not in source.parents:raise ValueError('Ancienne copie hors de son workset.')
                known.setdefault(h,source)
                # FR : La première copie pour cette empreinte reste la candidate.
                # L'index rapproche des contenus, pas des identités de source.
                # EN: The first copy for a hash remains the cache candidate.
                # This index matches content, not declared source identities.
    output=survey.slow._new_output(output,base)
    index=dict(survey_worksets_version='1.0',plan_sha256=watched[pp],status='running',entries={},errors={},copy_origins={})
    path=output/'worksets.json';survey.slow.save(path,index)
    try:
        for row in p['rows']:
            sid=row['series_id']
            # FR : Une sélection indisponible garde sa raison dans errors.
            # EN: An unavailable selection keeps its reason in errors.
            if not row['selection_available']:
                index['errors'][sid]=row['reason'];survey.slow.save(path,index);continue
            try:
                files=[];origins=[]
                for frame in row['frames']:
                    h=frame['sha256'];source=known.get(h)
                    if source is not None:
                        # FR : Si le cache existe mais diffère, arrêter cette série.
                        # Ne pas cacher l'écart en relisant silencieusement l'archive.
                        # EN: If a cached copy exists but differs, refuse this series.
                        # Never hide the mismatch by silently reading the archive.
                        if digest(source)!=h:raise ValueError('Copie locale modifiée ; aucun remplacement par l’archive.')
                        watched[source]=h;origins.append('local_verified_copy')
                    else:
                        # FR : Lier seulement le chemin sélectionné du manifeste.
                        # La copie originale utilisera une lecture seule vérifiée.
                        # EN: Bind only the manifest's selected source path.
                        # The original copying protocol uses verified read-only access.
                        source=survey.source_path(Path(manifest['input_root']),frame['path']);origins.append('manifest_source_readonly')
                    files.append(dict(source=str(source),expected_sha256=h))
                folder=output/sid;folder.mkdir()
                prepare_workset(dict(selection_schema_version='1.0',files=files),folder/'workset',base)
                # FR : Le protocole de copie compare les empreintes avant/copie/après
                # et collecte les en-têtes, sans qualifier les mesures célestes.
                # EN: The copy protocol compares before/copy/after hashes and
                # captures headers without qualifying celestial measurements.
                wp=folder/'workset/workset.json';index['entries'][sid]=dict(path=str(wp),sha256=digest(wp))
                index['copy_origins'][sid]=origins
            except (ValueError,OSError,KeyError,TypeError) as exc:index['errors'][sid]=str(exc)
            # FR : Sauvegarder après chaque série, y compris les refus individuels.
            # EN: Save after every series, including individual refusals.
            survey.slow.save(path,index)
        survey.slow.unchanged(watched)
        # FR : complete signifie que les séries ont été examinées ; errors peut
        # rester non vide. Le code 2 distingue cette préparation partielle.
        # EN: complete means every series was considered; errors may remain.
        # Exit code 2 distinguishes this partial preparation.
        index.update(status='complete',inputs_unchanged=True);survey.slow.save(path,index)
    except Exception as exc:
        # FR : Garder un index incomplet si le contrôle global échoue.
        # EN: Retain an incomplete index if an overall integrity check fails.
        index.update(status='incomplete',error=str(exc));survey.slow.save(path,index);raise
    return index


if __name__=='__main__':
    # FR : Lecture seule documentaire. Dans l'original : 0 pour des copies sans
    # erreur, 2 pour erreurs de séries ou absence de copies, 1 pour erreur globale.
    # EN: Documentation-only reading copy. In the original: 0 for error-free
    # copies, 2 for series errors or no copies, 1 for a global error.
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('plan',type=Path);parser.add_argument('output',type=Path)
    parser.add_argument('--cache',type=Path);args=parser.parse_args()
    try:
        result=copy(args.plan,args.output,args.cache);print('Copies locales préparées ; sources seulement lues.')
        raise SystemExit(2 if result['errors'] or not result['entries'] else 0)
    except (ValueError,OSError,KeyError,TypeError) as exc:parser.exit(1,f'Erreur : {exc}\n')
