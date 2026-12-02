# Choisir le français ou l’anglais

[English version](en/LIRE-EN-DEUX-LANGUES.md).

**But.** Trouver les mêmes explications dans les deux langues, sans changer le fonctionnement du logiciel.
Ce petit parcours ne demande aucune observation ni connaissance de Python.
Un navigateur ou un lecteur Markdown suffit. Markdown est le format des pages du dépôt.

## 1. Reconnaître une paire de pages

Un **miroir anglais** est la traduction d’une page française.
Un **lien** ouvre une autre page quand on le sélectionne.
Le nom du projet, les commandes et les noms de fichiers restent identiques.

![Schéma explicatif bilingue : choisir la page française ou anglaise, puis suivre les mêmes commandes ; une page encore française reste signalée](images/schema-choix-langue.svg)

**Description sans image.** Le dessin propose deux chemins : français et anglais.
Ils conduisent aux mêmes actions et aux mêmes limites.
Certaines autres pages sont encore seulement françaises. Leur langue est indiquée dans le lien anglais.
Ce dessin est un schéma, sans capture d’écran ni observation astronomique.

## 2. Ouvrir une page

1. Ouvrir la [page d’accueil française](../README.md).
2. Sélectionner son lien « English version » près du début.
3. Vérifier le titre anglais et le lien « Version française ».
4. Sélectionner ce dernier pour revenir au français.

**Résultat attendu.** La page anglaise s’appelle `README.en.md`. Le retour ouvre `README.md`.
Les deux pages décrivent le même projet et les mêmes limites.
Il n’est pas nécessaire de renommer, copier ou traduire soi-même les fichiers.

Si le lien manque dans une ancienne copie, vérifier le commit utilisé.
Un **commit** est un état du projet enregistré dans Git.
Conserver l’ancienne copie pour reproduire ses anciens essais.
Consulter ensuite la version courante sur GitHub, ou suivre les consignes de mise à jour de l’installation.

## 3. Choisir son parcours

| Votre besoin | Français | English |
|---|---|---|
| Comprendre le projet | [Accueil](../README.md) | [Overview](../README.en.md) |
| Installer les outils | [Installation](../INSTALL.md) | [Installation](../INSTALL.en.md) |
| Proposer une amélioration | [Contribution](../CONTRIBUTING.md) | [Contributing](../CONTRIBUTING.en.md) |
| Comprendre les responsabilités | [Gouvernance](../GOVERNANCE.md) | [Governance](../GOVERNANCE.en.md) |
| Comprendre les numéros de version | [Versions](../VERSIONING.md) | [Versioning](../VERSIONING.en.md) |
| Lire les droits et licences | [Avis de licences](../LICENSE-NOTICE.md) | [Licence notices](../LICENSE-NOTICE.en.md) |

Les six traductions couvrent ces pages entières.
Cela ne signifie pas que tous les guides, messages du logiciel et supports scientifiques sont déjà bilingues.
Le [suivi du bilinguisme](BILINGUISME.md) indique ce qui reste à faire.

## 4. Garder les commandes exactes

Une **commande** est une instruction donnée à l’ordinateur.
Copier son texte exact depuis le guide d’installation.
Ne pas traduire les mots comme `archive-gallery`, les options ou les noms de fichiers.
Le texte autour explique leur sens dans la langue choisie.

Les blocs de commandes des six paires restent identiques, y compris leurs commentaires français éventuels.
L’aide et plusieurs messages du logiciel restent français.
Une traduction de page ne change pas la langue du programme.

**Petite vérification.** Ouvrir les deux installations côte à côte.
Repérer la première commande. Vérifier qu’elle est écrite de la même façon.
Expliquer avec vos mots ce que le paragraphe voisin demande.
Cette activité est proposée ; aucun essai avec un enfant n’est revendiqué.

## 5. Comprendre les limites

Les mots « candidat », « correspondance plausible » et « découverte confirmée » gardent leurs distinctions.
Une traduction ne rend pas une hypothèse plus certaine.
Les résultats datés restent rattachés à leur version et à leurs données.

Le texte officiel de la licence GPL reste dans [COPYING](../COPYING).
Les pages françaises et anglaises en expliquent l’usage sans remplacer cette référence.
Les données tierces gardent leurs propres droits.

Les règles de [rédaction accessible](REDACTION-ACCESSIBLE.md) guident ce travail.
L’objectif dès 10 ans reste un objectif pédagogique, sans certification, conformité WCAG complète ou niveau scolaire vérifié.


## 6. Lire les règles des données

Ces quatorze guides ont leur miroir anglais complet. Ils décrivent les mêmes entrées, sorties, refus et limites.
Une traduction ne relance aucun calcul et ne change pas les critères.

| Besoin | Français | English |
|---|---|---|
| Inventaire | [Inventaire](CONTRAT-INVENTAIRE.md) | [Inventory](en/CONTRAT-INVENTAIRE.md) |
| Séances | [Séances](CONTRAT-SEANCES.md) | [Sessions](en/CONTRAT-SEANCES.md) |
| Copies de travail | [Copies de travail](CONTRAT-WORKSET.md) | [Work copies](en/CONTRAT-WORKSET.md) |
| Repère WCS | [Repère WCS](CONTRAT-WCS.md) | [WCS coordinates](en/CONTRAT-WCS.md) |
| Astrométrie | [Astrométrie](CONTRAT-ASTROMETRIE.md) | [Astrometry](en/CONTRAT-ASTROMETRIE.md) |
| Recalage | [Recalage](CONTRAT-RECALAGE.md) | [Registration](en/CONTRAT-RECALAGE.md) |
| Comparaison Gaia des poses | [Comparaison Gaia des poses](CONTRAT-GAIA-POSES.md) | [Frame comparison with Gaia](en/CONTRAT-GAIA-POSES.md) |
| Horodatages déclarés | [Horodatages déclarés](CONTRAT-HORODATAGES.md) | [Declared timestamps](en/CONTRAT-HORODATAGES.md) |
| Preuves de temps | [Preuves de temps](CONTRAT-PREUVES-TEMPS.md) | [Time evidence](en/CONTRAT-PREUVES-TEMPS.md) |
| Fiche de campagne | [Fiche de campagne](CAMPAGNE-TEMPORELLE.md) | [Campaign sheet](en/CAMPAGNE-TEMPORELLE.md) |
| Protocole de temps | [Protocole de temps](PROTOCOLE-QUALIFICATION-TEMPS.md) | [Time protocol](en/PROTOCOLE-QUALIFICATION-TEMPS.md) |
| Provenance des copies | [Provenance des copies](PROVENANCE-COPIES.md) | [Copy provenance](en/PROVENANCE-COPIES.md) |
| Budget de chargement | [Budget de chargement](BUDGET-CHARGEMENT.md) | [Load budget](en/BUDGET-CHARGEMENT.md) |
| Cohérence de galerie | [Cohérence de galerie](GALERIE-COHERENTE.md) | [Gallery consistency](en/GALERIE-COHERENTE.md) |

Le [chapitre 61](TUTORIEL.md#61-comprendre-les-règles-et-lire-un-atelier-fictif) relie ces règles aux copies de code expliquées, avec un schéma et un exercice de lecture.
