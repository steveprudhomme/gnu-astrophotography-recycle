# GNU Astrophotography Recycle

[English version](README.en.md).

GNU Astrophotography Recycle aide à réutiliser les archives du Seestar S50 pour explorer des objets mobiles et préparer des mesures traçables.
Il préserve les originaux et distingue les essais fictifs des observations réelles.

**Logiciel libre et gratuit — GNU GPL version 3 ou ultérieure** : [licence intégrale](COPYING), [avis du projet](LICENSE-NOTICE.md).
La GPL permet aussi la redistribution commerciale.

**Version de développement : [0.17.0-alpha.62](VERSION)**, équivalent Python `0.17.0a62`.
Le projet est expérimental : aucun paquet PyPI ou binaire portable n’est publié.
Le jalon scientifique T1 reste ouvert ; la mesure réelle du déplacement et H2 réel restent à qualifier.
La [feuille de route](ROADMAP.md) donne les critères, sans cadence fixe promise.

L’accueil vise une première orientation en 30 secondes ; cet objectif éditorial n’a pas été mesuré auprès de lecteurs.
Une **pose** est une image prise pendant une exposition.
Le format **FITS** conserve les pixels et leurs renseignements d’acquisition.
Pour commencer avec accompagnement dès 10 ans, suivre le [parcours illustré](docs/DEMARRER-DE-ZERO.md).
Cet objectif ne constitue ni niveau scolaire vérifié, essai enfant ou certification d’accessibilité.
Les [règles de rédaction](docs/REDACTION-ACCESSIBLE.md) guident les nouvelles pages.

[Recalage contrôlé REG-01](docs/RECALAGE-CONTROLE.md) : composant distinct livré, essai réel arrêté faute de témoins suffisants.

[Sélection stellaire locale REG-02](docs/SELECTION-ETOILES-LOCALES.md) : catalogues mesurés, facteur 5 conservé ; référence encore insuffisante pour le recalage.

[Appariement géométrique REG-03](docs/APPARIER-CATALOGUES.md) : un modèle conditionnel satisfait les six critères ; la couverture reste insuffisante.

[Audit des votes REG-04](docs/VOTES-TRIANGLES-COMPATIBLES.md) : comparaison sans gain de paires, avec seuils et résultats historiques conservés.

[Trace du soutien REG-05](docs/TRACER-BUDGET-TRIANGLES.md) : votes reproduits exactement ; le budget seul n’explique pas tous les manques.

[Faisabilité des votes REG-06](docs/AMBIGUITES-ET-FAISABILITE.md) : capacité des graphes conservés certifiée, aucun nouveau modèle réel déclenché.

[Capacité avant plafond REG-07](docs/CAPACITE-AVANT-PLAFOND.md) : les comparaisons refusées examinées restent sous 30 paires possibles, même avant sélection. Aucun nouveau modèle réel.

[Fenêtres locales REG-08](docs/FENETRES-LOCALES-PREPAREES.md) : une fenêtre de huit poses est préparée depuis ses métriques enregistrées. Copies, métadonnées et recalage restent à vérifier.

[Contrat de rejeu REG-09](docs/CONTRAT-REJEU-LOCAL.md) : huit copies et leurs en-têtes vérifiés ; contrat scellé, recalage non exécuté.

[Rejeu de recalage REG-10](docs/REJEU-RECALAGE-HISTORIQUE.md) : sept recalages relatifs acceptés sur huit copies réelles ; modèles historiques reproduits exactement. Aucune recherche de mobiles.

[Recherche de passages REG-11](docs/RECHERCHE-PASSAGES-BORNEE.md) : trois profils historiques exécutés ; propositions déjà enregistrées retrouvées, aucun nouveau signal distinct établi.

[Revue visuelle REG-12](docs/REVUE-VISUELLE-PROPOSITIONS.md) : échantillon examiné avec huit poses par fiche ; traînée non identifiée et associations ambiguës, sans mobile naturel établi.

[Revue par lots REG-13](docs/REVUE-PROPOSITIONS-DIFFEREES.md) : propositions différées examinées sur atlas réduits ; aucun mobile naturel distinct établi.

[Contrôle positif REG-14](docs/CONTROLE-POSITIF-COMETE.md) : préconditions vérifiées, fenêtre conservée bloquée ; aucune récupération de comète évaluée.

[Poses rapprochées REG-15](docs/POSES-COMETE-RAPPROCHEES.md) : nouvelle fenêtre essayée, recalages encore refusés par manque de contrôles ; aucune récupération.

[Capacité REG-16](docs/CAPACITE-CONTROLES.md) : réserve de contrôles insuffisante confirmée depuis les JSON, sans nouveaux ajustements.

[Protocole REG-17](docs/PROTOCOLE-EXTRACTION-STELLAIRE.md) : expérience stellaire future scellée ; aucune détection ou récupération supplémentaire démontrée.

[Sauvegarde REG-18](docs/ESSAI-STELLAIRE-FICTIF.md) : comparaison fictive sans gain d’effectif ; nouveaux essais suspendus, ancienne preuve mémoire incomplète.

[Surveillance REG-18-G](docs/SURVEILLANCE-PROCESSUS.md) : vrai processus Windows vérifié sans images ; anciennes preuves mémoire toujours incomplètes, essais scientifiques suspendus.

[Diagnostic REG-19](docs/MANQUE-ETOILES-CONTROLE.md) : deux copies comparées ; le manque de contrôles commence avant les filtres finaux, sans réglage de seuil.

[Audit REG-20](docs/FENETRES-COMETES-RAPPORTS.md) : aucune fenêtre de comète admissible établie dans les rapports retenus ; 18 identités hors couverture.

## Démarrer avec des données fictives

**Prérequis déclarés.** Python **3.12 ou plus récent**, PowerShell et installation depuis les sources sous **Windows 11**.
La combinaison testée utilise Python **3.13.6** ; les autres combinaisons restent à vérifier.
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

**Extrait de sortie réelle**, commande de version vérifiée le 2 janvier 2027 depuis les sources de la version affichée :

```text
0.17.0a62
```

Cette commande rend `0` et ne lit aucune pose.
La version du paquet correspond à `0.17.0-alpha.62`, sans résultat scientifique.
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

## Possibilités actuelles et limites

| Possibilité disponible | Ce qu’il faut garder en tête |
|---|---|
| Inventorier les FITS et regrouper les séances depuis un manifeste local | L’inventaire est une liste de fichiers ; un groupe ne prouve pas une séance scientifiquement exploitable |
| Examiner les dates, les en-têtes et la WCS, modèle reliant pixels et ciel | Une déclaration ou un modèle construit ne qualifie ni l’horloge ni les positions célestes |
| Préparer des copies vérifiées, comparer les étoiles et recaler les poses | Le recalage place les étoiles dans un repère commun ; ses contrôles restent exploratoires |
| Chercher avec des profils expérimentaux de points, formes diffuses et traînées | Une recherche est bornée par ses paramètres et ses ressources ; des domaines peuvent rester indisponibles ou partiels |
| Produire des rapports, fiches et galeries locales | Un **candidat** est une proposition à vérifier, pas une découverte ou une identité confirmée |
| Observer huit époques prédéfinies d’une séance réconciliée | La recette T1-S1 prépare une future mesure ; elle ne mesure pas le déplacement d’une condensation |

**À développer ou valider.** La mesure guidée réelle, la récupération automatique d’une séance complète, la photométrie et les budgets d’erreur absolus restent des objectifs.
La qualification du temps reste aussi à établir ; aucun contrôle positif naturel n’est validé.
Les moteurs, seuils et résultats historiques sont conservés.

**Lire les états avant les comptes.** Un profil non demandé, un traitement indisponible, un résultat partiel et une recherche terminée sont différents.
Zéro candidat ne démontre pas l’absence d’objet. Un GIF ou un nom de cible ne confirme pas une comète.
La [lecture d’un bilan](docs/LIRE-BILAN-PILOTE.md) explique ces distinctions.

Les recettes et bilans détaillés restent dans le [tutoriel](docs/TUTORIEL.md), la [feuille de route](ROADMAP.md) et les [changements datés](CHANGELOG.md).
Le [guide de séance complète](docs/OBSERVER-SEANCE-COMPLETE.md) prépare le travail T1.
Le [protocole des hypothèses](docs/PREPARER-HYPOTHESES-T1.md) distingue les mécanismes à examiner.
La [fonction distincte pour petits déplacements](docs/ESSAYER-FONCTION-PETITS-PAS-T1.md) a terminé ses 400 cellules fictives et 65 tests.
L’[arrêt de l’ancien exécuteur](docs/VERIFIER-EXECUTEUR-PETITS-PAS-T1.md) reste conservé ; les photos réelles demandent un essai distinct.
Le [guide de l’essai limité Seestar](docs/ESSAI-SEESTAR-PETITS-PAS-T1.md) présente le témoin fictif et le statut réel général.
L’essai réel est terminé ; les détails restent privés et les décisions historiques sont conservées.
L’ancien [lecteur d’asymétrie](docs/ASYMETRIE-COUTS-T1.md) conserve son arrêt de format.
Le [lecteur compatible natif](docs/ASYMETRIE-NATIVE-T1.md) a terminé les analyses JSON fictive et réelle, sans nouvel ajustement.
Les nouvelles valeurs réelles restent privées ; les décisions historiques sont conservées.
Le [suivi des directions et paramètres](docs/SUIVRE-DIRECTIONS-T1.md) est terminé sur les JSON fictifs et réels, sans nouvel ajustement.
Les nouvelles comparaisons réelles restent privées ; les répétitions ne deviennent pas des observations indépendantes.
L’[audit des preuves d’incertitude](docs/AUDITER-INCERTITUDES-T1.md) est terminé sur les JSON fictifs et réels.
Il distingue les déclarations historiques et les preuves disponibles ; une valeur documentée ne certifie aucune covariance.
Ces diagnostics ne qualifient ni une cause physique, une précision instrumentale ou une admission réelle.

Le [bilan S36 et son tutoriel](docs/CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) closent le diagnostic comptable après 55 tests propres.
L’essai sur huit copies réelles conserve des vues brutes, mais le recalage bloque les recherches ponctuelle et diffuse.
Les refus et inconnues restent conservés ; aucune récupération naturelle n’est qualifiée.

## Choisir une ressource

| Besoin | Où aller |
|---|---|
| Apprendre et reproduire les modules | [Missions pour débuter](docs/DEMARRER-DE-ZERO.md) · [Tutoriel de référence](docs/TUTORIEL.md) |
| Préparer une exploration locale | [Pilote local](docs/PREPARER-PILOTE-LOCAL.md) · [Atelier fictif de fouille](docs/FOUILLE-ARCHIVES.md) · [Contrat de fouille](docs/CONTRAT-FOUILLE-ARCHIVES.md) |
| Trouver une commande ou un format | [Manuel CLI : PDF, HTML, man, Info et sources DITA FR/EN](docs/MANUEL-CLI.md) · [Contrat d’inventaire](docs/CONTRAT-INVENTAIRE.md) · [Contrat des séances](docs/CONTRAT-SEANCES.md) |
| Comprendre les protections et refus | [Provenance des copies](docs/PROVENANCE-COPIES.md) · [Budget de chargement](docs/BUDGET-CHARGEMENT.md) · [Galerie cohérente](docs/GALERIE-COHERENTE.md) |
| Résoudre un problème selon son symptôme | [Dépannage du parcours débutant](docs/DEMARRER-DE-ZERO.md#15-si-quelque-chose-ne-marche-pas) |
| Examiner les mesures et leurs limites | [Robustesse fictive](docs/ROBUSTESSE-MESURE-LIGNE.md) · [Contrôle des mesures publiques](docs/CONTROLE-MESURES-PUBLIEES.md) · [Faisabilité du repère guidé](docs/EXAMINER-REFERENCE-GUIDEE.md) · [Protocole pilote](docs/VALIDATION-PILOTE.md) |
| Refaire l’étude ciblée autorisée | [Journal des candidats](JOURNAL-CANDIDATS.md) · [Reproduction illustrée](docs/REPRODUIRE-SATELLITES.md) · [Manuscrit et résumés FR/EN](docs/article-satellites/README.md) |
| Lire les contrats et le code dans les deux langues | [Navigation FR/EN](docs/LIRE-EN-DEUX-LANGUES.md) · [Glossaire](docs/BILINGUISME.md) · [Copies de lecture commentées](docs/code-bilingue/README.md) |
| Retrouver décisions, versions et références | [Feuille de route](ROADMAP.md) · [Historique](ROADMAP-HISTORY.md) · [Comprendre les étapes](docs/REVISION-ROADMAP.md) · [Changements et bilans datés](CHANGELOG.md) · [Versionnement](VERSIONING.md) · [Sources](docs/SOURCES.md) |

Les bilans historiques et leurs tests restent dans ces documents ; ils ne sont pas des garanties de performance actuelle.
L’étude ciblée conserve trois associations plausibles de satellites connus ; la trace faible `S04-01` reste douteuse et non identifiée.
Les diagnostics récents vérifient les mesures ; ils ne recherchent pas de nouveaux passages et ne produisent pas de nouveaux candidats.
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
