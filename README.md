# GNU Astrophotography Recycle

[English version](README.en.md).

GNU Astrophotography Recycle aide à réutiliser les archives du Seestar S50 pour explorer des objets mobiles et préparer des mesures traçables.
Il préserve les originaux et distingue les essais fictifs des observations réelles.

**Logiciel libre et gratuit — GNU GPL version 3 ou ultérieure** : [licence intégrale](COPYING), [avis du projet](LICENSE-NOTICE.md).
La GPL permet aussi la redistribution commerciale.

Une **pose** est une image prise pendant une exposition. Le format **FITS** conserve les pixels et leurs renseignements d’acquisition.
L’accueil vise une première orientation en 30 secondes ; cet objectif éditorial n’a pas été mesuré auprès de lecteurs.

Les personnes débutantes peuvent suivre un [parcours illustré dès 10 ans](docs/DEMARRER-DE-ZERO.md), avec de l’aide pour préparer les outils.
Cet objectif ne constitue ni niveau scolaire vérifié, essai enfant ou certification d’accessibilité.
Les nouvelles pages suivent les [règles de rédaction accessible](docs/REDACTION-ACCESSIBLE.md).

## Possibilités actuelles et limites

**Version de développement : [0.17.0-alpha.21](VERSION)**, équivalent Python `0.17.0a21`.
Le projet est expérimental : aucun paquet PyPI ou binaire portable n’est publié.
Les livraisons suivent les critères de la [feuille de route](ROADMAP.md), sans cadence fixe promise.

| Possibilité disponible | Ce qu’il faut garder en tête |
|---|---|
| Inventorier les FITS et regrouper les séances depuis un manifeste local | L’inventaire est une liste de fichiers ; un groupe ne prouve pas une séance scientifiquement exploitable |
| Examiner les dates, les en-têtes et la WCS, modèle reliant pixels et ciel | Une déclaration ou un modèle construit ne qualifie ni l’horloge ni les positions célestes |
| Préparer des copies vérifiées, comparer les étoiles et recaler les poses | Le recalage place les étoiles dans un repère commun ; ses contrôles restent exploratoires |
| Chercher avec des profils expérimentaux de points, formes diffuses et traînées | Une recherche est bornée par ses paramètres et ses ressources ; des domaines peuvent rester indisponibles ou partiels |
| Produire des rapports, fiches et galeries locales | Un **candidat** est une proposition à vérifier, pas une découverte ou une identité confirmée |
| Observer huit époques prédéfinies d’une séance réconciliée | La recette T1-S1 prépare une future mesure ; elle ne mesure pas le déplacement d’une condensation |

Le [guide de séance complète](docs/OBSERVER-SEANCE-COMPLETE.md) fournit la recette et son exercice fictif.
Les critères scientifiques ne sont pas franchis et le jalon T1 reste ouvert.
Le [profil guidé illustré](docs/MESURER-PROFIL-GUIDE.md) mesure un déplacement relatif sur un exercice fictif.
Son application réelle exige encore les correspondances stellaires ; aucun déplacement réel qualifié n’en découle.
Le [diagnostic des repères](docs/EXAMINER-REPERES-GUIDES.md) décrit bords, saturation et fond, sans mesurer un centre.
Le [guide de préparation des repères](docs/PREPARER-REPERES-COMMUNS.md) explique comment copier un plan sans perdre les choix précédents.
Le [premier profil stellaire](docs/MESURER-ETOILES-PRF.md) conserve son résultat réservé de 118 centres sur 120.
Le [départ stellaire plus large](docs/ESSAYER-DEPART-STELLAIRE-LARGE.md) passe un nouveau banc fictif : 120/120 centres et 21/21 recalages.
La passe locale prévue est complète, mais les critères stellaires ne sont pas satisfaits ; T1 reste ouvert.
Le [guide des parités](docs/EXAMINER-GEOMETRIE-PARITES.md) distingue les indices de pixels, les métadonnées et les inconnues géométriques.
Le [diagnostic fictif du centre commun](docs/DIAGNOSTIQUER-CENTRE-PARITES.md) isole les effets du centre, de la largeur et du bruit.
Il admet les huit cas alignés de même largeur et refuse les 24 cas perturbés ; cela n’explique aucune image réelle à lui seul.
Le [modèle par groupe](docs/MESURER-PARITES-INDEPENDANTES.md) admet 32 profils et 128 centres dans un nouvel exercice ouvert.
Ses quatre centres restent distincts.
Le [recalage par groupe](docs/RECALER-PAR-GROUPE.md) passe un réservé interne de coordonnées : 28 recalages nominaux hors référence sur 28.
Les défauts prévus sont bloqués ; cela ne qualifie pas la chaîne de traitement des images.
La [chaîne guidée sur images fictives](docs/VALIDER-CHAINE-PAR-GROUPE.md) atteint ses cibles sur 24 images nouvelles.
Ses 56 recalages nominaux hors référence réussissent ; le lecteur FITS et les images réelles restent à qualifier.
Le [raccord FITS guidé](docs/ESSAI-FITS-PAR-GROUPE.md) est vérifié sur des fichiers fictifs.
Un essai limité sur copies réelles est terminé ; ses nouveaux résultats restent privés et non qualifiés scientifiquement.
Le [diagnostic des refus enregistrés](docs/EXPLIQUER-REFUS-PAR-GROUPE.md) explique les blocages depuis les seuls rapports JSON.
Il conserve les décisions et n’établit aucune cause physique.
Le [protocole des hypothèses T1](docs/PREPARER-HYPOTHESES-T1.md) prépare cinq mécanismes à départager.
Le [bilan des départs H1](docs/DEPARTS-NUMERIQUES-T1.md) vérifie 2880 accords sur le banc fictif préparé.
Les autres essais préparés restent à exécuter ; les seuils et décisions historiques sont conservés.
Un [essai H1 réel limité](docs/DEPARTS-REELS-LIMITES-T1.md) est terminé ; ses détails restent privés.
Le guide public reproduit un atelier fictif distinct, sans nouvelle admission.
Le [profilage H2 du centre](docs/PROFILER-INFORMATION-CENTRE-T1.md) explore la compensation par la forme et le fond sur quatre images fictives conservées.
Ce profil local ne qualifie pas une cause réelle ou une nouvelle mesure.
La [trace des arrêts H2](docs/TRACER-ARRETS-NUISANCES-T1.md) examine vingt rejeux identiques avant de lire leurs conditions d’arrêt.
Elle conserve les résultats précédents et ne corrige aucun réglage.
L’[audit des branches de bruit](docs/BRANCHES-BRUIT-T1.md) lit les rapports JSON et vérifie des facteurs algébriques conditionnels.
Les audits fictif et réel sont complets, sans nouvelle mesure, réadmission ou validation expérimentale de H3.
**À développer ou valider.** La mesure guidée réelle du déplacement, la récupération automatique sur une séance complète, la photométrie, les budgets d’erreur absolus et la qualification du temps restent des objectifs.
Les étapes et critères de passage sont dans la [feuille de route](ROADMAP.md) ; leur présence n’annonce pas leur réussite.
Aucun contrôle positif naturel n’est validé à ce stade.

**Lire les états avant les comptes.** Un profil non demandé, un traitement indisponible, un résultat partiel et une recherche terminée sont différents.
Zéro candidat ne démontre pas l’absence d’objet. Un GIF ou un nom de cible ne confirme pas une comète.
La [lecture d’un bilan](docs/LIRE-BILAN-PILOTE.md) explique ces distinctions.

## Démarrer avec des données fictives

**Prérequis.** Python **3.12 ou plus récent**, PowerShell et une installation depuis les sources sous **Windows 11**.
Suivre le [guide d’installation](INSTALL.md) pour préparer les dépendances.
L’espace disque et la mémoire nécessaires dépendent des images, du profil et de la sortie ; le [budget de chargement](docs/BUDGET-CHARGEMENT.md) décrit leurs contrôles.
Ces estimations ne définissent pas un minimum matériel universel ni un pic mémoire garanti.

1. Récupérer une copie complète du [dépôt public](https://github.com/steveprudhomme/gnu-astrophotography-recycle).
2. Suivre [l’installation Windows](INSTALL.md), puis ouvrir PowerShell à la racine du projet.
3. Commencer par l’exemple ci-dessous, sans télescope, archive personnelle ou clé USB.

Avec Python installé, préparer l’environnement :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/dev-tested.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
```

L’installation peut nécessiter Internet ou des paquets préparés à l’avance ; les analyses décrites sont locales.
Les versions directes testées figurent dans `requirements/dev-tested.txt` ; ce fichier n’est pas un verrouillage complet des dépendances.
Vérifier la version :

```powershell
.\.venv\Scripts\gar.exe --version
```

**Extrait de sortie réelle**, commande de version vérifiée le 17 décembre 2026 depuis les sources de la version affichée :

```text
0.17.0a21
```

Cette commande rend `0` et ne lit aucune pose. La version du paquet au format Python correspond à `0.17.0-alpha.21` ; ce n’est pas un résultat scientifique.
Si Python ou une dépendance manque, reprendre les étapes et le dépannage du guide d’installation.

## Un exemple illustré : chercher des points inventés

Choisir des noms de sorties encore inutilisés sous `local/`, puis exécuter :

```powershell
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\gar.exe moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

La première commande fabrique des images et un fichier de réponses séparé.
La seconde fige les candidats avant de comparer leurs positions aux réponses.
Lire `moving.json`, `candidates.csv` et `report.md` dans la sortie : récupérations, manqués et faux candidats restent visibles.
Le [contrat du prototype](docs/CONTRAT-MOBILES-SYNTHETIQUES.md) explique les critères, les codes de retour et les limites.
Conserver un essai interrompu ou refusé ; choisir une nouvelle sortie après correction.

![Exemple entièrement fictif : deux suites de positions candidates sur la dernière des huit images, avec axes x et y en pixels](docs/images/exemple-mobiles-image.png)

**Lire sans image.** Le fond et les sources sont inventés. Deux suites de points relient les positions mesurées dans huit images.
La vue finale indique un temps relatif fictif de 70 secondes ; les coordonnées sont en pixels.
L’une des suites est en bas à gauche, l’autre plus haut à droite.
Cette image calculée résume le déplacement des candidats ; elle n’est ni une capture d’écran ni une découverte astronomique.
L’[animation facultative](docs/images/exemple-mobiles-animation.gif) et le [parcours débutant](docs/DEMARRER-DE-ZERO.md) complètent cette lecture fixe.

## Choisir une ressource

| Besoin | Où aller |
|---|---|
| Apprendre et reproduire les modules | [Missions pour débuter](docs/DEMARRER-DE-ZERO.md) · [Tutoriel de référence](docs/TUTORIEL.md) |
| Préparer une exploration locale | [Pilote local](docs/PREPARER-PILOTE-LOCAL.md) · [Atelier fictif de fouille](docs/FOUILLE-ARCHIVES.md) · [Contrat de fouille](docs/CONTRAT-FOUILLE-ARCHIVES.md) |
| Trouver une commande ou un format | [Manuel CLI : PDF, HTML, man, Info et sources DITA](docs/MANUEL-CLI.md) · [PDF français](docs/manual-cli/fr/pdf/manual.pdf) · [HTML hors ligne FR](docs/manual-cli/fr/html/index.html) · [man FR](docs/manual-cli/fr/man/man1/gar.1) · [Info FR](docs/manual-cli/fr/info/gar.info) · [formats anglais](docs/en/MANUEL-CLI.md#1-choose-an-entry-point) · [Contrat d’inventaire](docs/CONTRAT-INVENTAIRE.md) · [Contrat des séances](docs/CONTRAT-SEANCES.md) |
| Comprendre les protections et refus | [Provenance des copies](docs/PROVENANCE-COPIES.md) · [Budget de chargement](docs/BUDGET-CHARGEMENT.md) · [Galerie cohérente](docs/GALERIE-COHERENTE.md) |
| Résoudre un problème selon son symptôme | [Dépannage du parcours débutant](docs/DEMARRER-DE-ZERO.md#15-si-quelque-chose-ne-marche-pas) |
| Examiner les mesures et leurs limites | [Robustesse fictive](docs/ROBUSTESSE-MESURE-LIGNE.md) · [Contrôle des mesures publiques](docs/CONTROLE-MESURES-PUBLIEES.md) · [Faisabilité du repère guidé](docs/EXAMINER-REFERENCE-GUIDEE.md) · [Protocole pilote](docs/VALIDATION-PILOTE.md) |
| Refaire l’étude ciblée autorisée | [Journal des candidats](JOURNAL-CANDIDATS.md) · [Reproduction illustrée](docs/REPRODUIRE-SATELLITES.md) · [Manuscrit et résumés FR/EN](docs/article-satellites/README.md) |
| Lire les contrats et le code dans les deux langues | [Navigation FR/EN](docs/LIRE-EN-DEUX-LANGUES.md) · [Glossaire](docs/BILINGUISME.md) · [Copies de lecture commentées](docs/code-bilingue/README.md) |
| Retrouver décisions, versions et références | [Feuille de route](ROADMAP.md) · [Changements et bilans datés](CHANGELOG.md) · [Versionnement](VERSIONING.md) · [Sources](docs/SOURCES.md) |

Les bilans historiques et leurs tests restent dans ces documents ; ils ne sont pas des garanties de performance actuelle.
L’étude ciblée conserve trois associations plausibles de satellites connus ; la trace faible `S04-01` reste douteuse et non identifiée.
Le manuscrit n’a pas été évalué par les pairs. Aucune identité ou horloge n’est confirmée.

## Contribuer, protéger les données et respecter les licences

Proposer un objectif limité, expliquer les hypothèses, produire un changement, puis demander une revue.
Les guides [CONTRIBUTING](CONTRIBUTING.md) et [GOVERNANCE](GOVERNANCE.md) précisent la démarche.
Utiliser le [traqueur de tickets public](https://github.com/steveprudhomme/gnu-astrophotography-recycle/issues) pour signaler un problème ou discuter une proposition.
Consulter le [journal des changements](CHANGELOG.md) pour les livraisons.
Aucun fichier distinct de code de conduite n’est versionné au 3 décembre 2026 ; une politique dédiée reste à définir dans un prochain lot.
Ne pas joindre de données ou chemins privés aux contributions ; suivre la [politique des données](docs/DONNEES.md).
Les originaux et supports sources restent préservés ; rapports et nouveaux médias réels restent locaux.

Les [licences tierces](docs/LICENCES-TIERCES.md) et les droits des catalogues restent distincts de la GPL du projet.

L’autorisation **CC0-1.0** couvre précisément les [cinq médias initiaux](docs/images/reels/LICENCE.md), les [seize FITS publics et leurs en-têtes](examples/data/seestar-series34/README.md) et leurs [figures autorisées](docs/images/satellites/LICENCE.md).
Elle rend publics les dates et le site inscrits dans ces seize poses, sans ouvrir les autres archives.
Le code conserve GPL-3.0-or-later.
Le projet est indépendant, sans affiliation officielle revendiquée à GNU, ZWO, l’AAVSO ou le Minor Planet Center.
