# GNU Astrophotography Recycle

[English version](README.en.md).

**Donner une seconde vie scientifique aux archives du Seestar S50.**

Ce logiciel libre aide les astronomes amateurs à inventorier leurs images, examiner leur qualité et explorer des objets mobiles.
Une **pose** est une image prise pendant une exposition. Le format **FITS** conserve les pixels et leurs renseignements d’acquisition.
Le projet vise des mesures traçables et reproductibles, en préservant les originaux.

Les personnes débutantes peuvent suivre un [parcours illustré dès 10 ans](docs/DEMARRER-DE-ZERO.md), avec de l’aide pour préparer les outils.
Cet objectif ne constitue ni niveau scolaire vérifié, essai enfant ou certification d’accessibilité.
Les nouvelles pages suivent les [règles de rédaction accessible](docs/REDACTION-ACCESSIBLE.md).

## Possibilités actuelles et limites

**Version de développement : [0.17.0-alpha.4](VERSION)**, équivalent Python `0.17.0a4`.
Le projet est expérimental. L’installation depuis les sources est disponible pour Windows 11 ; aucun paquet PyPI ou binaire portable n’est publié.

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
La photométrie, les budgets d’erreur absolue, la qualification des heures et les performances sur mobiles réels restent à développer ou valider.
Aucun contrôle positif naturel n’est validé à ce stade.

**Lire les états avant les comptes.** Un profil non demandé, un traitement indisponible, un résultat partiel et une recherche terminée sont différents.
Zéro candidat ne démontre pas l’absence d’objet. Un GIF ou un nom de cible ne confirme pas une comète.
La [lecture d’un bilan](docs/LIRE-BILAN-PILOTE.md) explique ces distinctions.

## Démarrer avec des données fictives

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
Vérifier la version avec `.\.venv\Scripts\gar.exe --version`.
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
| Trouver une commande ou un format | [Contrat d’inventaire](docs/CONTRAT-INVENTAIRE.md) · [Contrat des séances](docs/CONTRAT-SEANCES.md) |
| Comprendre les protections et refus | [Provenance des copies](docs/PROVENANCE-COPIES.md) · [Budget de chargement](docs/BUDGET-CHARGEMENT.md) · [Galerie cohérente](docs/GALERIE-COHERENTE.md) |
| Résoudre un problème selon son symptôme | [Dépannage du parcours débutant](docs/DEMARRER-DE-ZERO.md#15-si-quelque-chose-ne-marche-pas) |
| Examiner les mesures et leurs limites | [Robustesse fictive](docs/ROBUSTESSE-MESURE-LIGNE.md) · [Contrôle des mesures publiques](docs/CONTROLE-MESURES-PUBLIEES.md) · [Protocole pilote](docs/VALIDATION-PILOTE.md) |
| Refaire l’étude ciblée autorisée | [Journal des candidats](JOURNAL-CANDIDATS.md) · [Reproduction illustrée](docs/REPRODUIRE-SATELLITES.md) · [Manuscrit et résumés FR/EN](docs/article-satellites/README.md) |
| Lire les contrats et le code dans les deux langues | [Navigation FR/EN](docs/LIRE-EN-DEUX-LANGUES.md) · [Glossaire](docs/BILINGUISME.md) · [Copies de lecture commentées](docs/code-bilingue/README.md) |
| Retrouver décisions, versions et références | [Feuille de route](ROADMAP.md) · [Changements et bilans datés](CHANGELOG.md) · [Versionnement](VERSIONING.md) · [Sources](docs/SOURCES.md) |

Les bilans historiques et leurs tests restent dans ces documents ; ils ne sont pas des garanties de performance actuelle.
L’étude ciblée conserve trois associations plausibles de satellites connus ; la trace faible `S04-01` reste douteuse et non identifiée.
Le manuscrit n’a pas été évalué par les pairs. Aucune identité ou horloge n’est confirmée.

## Contribuer, protéger les données et respecter les licences

Proposer un objectif limité, expliquer les hypothèses, produire un changement, puis demander une revue.
Les guides [CONTRIBUTING](CONTRIBUTING.md) et [GOVERNANCE](GOVERNANCE.md) précisent la démarche.
Ne pas joindre de données ou chemins privés aux contributions ; suivre la [politique des données](docs/DONNEES.md).
Les originaux et supports sources restent préservés ; rapports et nouveaux médias réels restent locaux.

Le logiciel est libre et distribué gratuitement sous **GNU GPL version 3 ou ultérieure** : [texte intégral](COPYING), [avis du projet](LICENSE-NOTICE.md).
La GPL permet aussi la redistribution commerciale. Les [licences tierces](docs/LICENCES-TIERCES.md) et les droits des catalogues restent distincts.

L’autorisation **CC0-1.0** couvre précisément les [cinq médias initiaux](docs/images/reels/LICENCE.md), les [seize FITS publics et leurs en-têtes](examples/data/seestar-series34/README.md) et leurs [figures autorisées](docs/images/satellites/LICENCE.md).
Elle rend publics les dates et le site inscrits dans ces seize poses, sans ouvrir les autres archives.
Le code conserve GPL-3.0-or-later.
Le projet est indépendant, sans affiliation officielle revendiquée à GNU, ZWO, l’AAVSO ou le Minor Planet Center.
