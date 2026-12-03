# Organiser les versions françaises et anglaises

[English version](en/BILINGUISME.md).

## Manuel DITA et référence man — 3 décembre 2026

Le [manuel CLI](MANUEL-CLI.md) relie les quatre formats et leurs sources DITA canoniques dans les deux langues.
**MAN4 : une source, quatre formats.** Les deux maps DITA et leurs sujets sont canoniques pour le manuel CLI seulement.
Chaque langue couvre 23 sujets principaux, dont douze références de commandes, puis quatre sujets S1 en annexe.
Le tutoriel complet et les autres Markdown restent distincts ; les annexes S1 conservent leur provenance datée.
PDF2/FOP et HTML5 sont produits par DITA-OT 4.4.2 ; roff et Texinfo sont générés depuis le même graphe.
Le `.texi` compilé en Info n’est jamais une source à maintenir séparément.

| État | Preuve à conserver | Limite |
|---|---|---|
| Sources | Maps, sujets FR/EN, images, styles, version et empreintes | Aucune édition manuelle des quatre produits |
| Structure | XML bien formé puis XSD officiel hors réseau ; liens et identifiants | XML bien formé seul ne suffit pas |
| Exemples | Douze traitements réellement exécutés sur cinq ateliers fictifs ; codes et intégrité conservés | Une aide seule ou un résultat fictif ne valide aucune observation |
| Production | Rapport distinct par langue et format, outils, erreurs et empreintes | Échec partiel conservé ; ne pas annoncer une sortie complète |
| Lecture | PDF ouvert, HTML hors ligne parcouru, man affiché, menus et renvois Info suivis | Noter les lecteurs réellement utilisés, sans annoncer ceux non testés |
| Accessibilité et public | Clavier, focus, contraste, écran étroit, équivalent texte et essai débutant | Ouverts sans preuve ; ni PDF/UA, audit global ou niveau scolaire inventé |

Les [vérifications datées par format](MANUEL-CLI.md#5-repérer-les-produits-et-garder-les-refus) distinguent les lectures réalisées et les limites ouvertes.
Les anciennes preuves TeX du manuel sont historiques ; elles ne démontrent pas la livraison en quatre formats.
L’article scientifique et sa chaîne LaTeX restent intacts.

### Continuer sans créer deux vérités

1. Choisir le prochain besoin scientifique et ses paragraphes Markdown canoniques.
2. Planifier les sujets FR/EN et leurs relations avant de convertir le contenu.
3. Conserver commandes, nombres, unités, permissions et limites sans les traduire silencieusement.
4. Reporter le commit source et les liens ; vérifier qu’aucune consigne dérivée ne contredit la source.
5. Valider chaque sujet et chaque map avec les grammaires officielles figées.
6. Contrôler le rendu et l’usage réel séparément de la seule validité XML.

- [ ] Inventorier le tutoriel complet par besoin et type de sujet, sans convertir son historique d’un seul bloc.
- [ ] Étendre la chaîne de génération et de synchronisation avant toute nouvelle migration au-delà du manuel CLI.
- [ ] Étendre ensuite les références de formats et les dépannages utiles aux essais scientifiques.
- [ ] Revoir l’aide et les erreurs dans un plan applicatif distinct ; la page man ne les localise pas.
- [ ] Conserver ouverts l’essai débutant, l’audit d’accessibilité et la revue ISO formelle tant que leurs preuves manquent.

Les [règles DITA et man](REDACTION-ACCESSIBLE.md#manuel-structuré-dita-et-pages-man--3-décembre-2026) fixent sources et limites.
La validité des structures ne confirme aucune candidature, mesure ou horloge.

**But.** Permettre de lire et de reconstruire le projet dans les deux langues.
Ce guide organise le travail. Il ne déclare pas tout le projet déjà bilingue ou entièrement révisé.
Le [guide de rédaction](REDACTION-ACCESSIBLE.md) s'applique aux deux versions, avec les mêmes résultats et les mêmes limites.
L'objectif pédagogique dès 10 ans reste distinct d'une certification ou d'un essai avec des enfants.

## Couverture rédactionnelle globale — 3 décembre 2026

Les [règles communes](REDACTION-ACCESSIBLE.md#règles-communes-à-tous-les-supports--3-décembre-2026) s’appliquent désormais à tous les supports documentaires.
La cible est WCAG 2.2 AA avec le critère de lecture 3.1.5 AAA ; le français et l’anglais gardent les mêmes faits.
Les quatre besoins Diátaxis et le dépannage par symptôme organisent les accès.
L’anglais prend ASD-STE100 édition 9 comme référence ; la revue formelle ISO/IEC/IEEE 26514:2022 reste ouverte.
Ces objectifs ne donnent aucun statut de conformité aux anciens supports.

### Réutiliser les relevés sans effacer leur histoire

Les [instantanés conservés](i18n/inventory.json), les bilans par lot ci-dessous et le [tableau du code](code-bilingue/README.md) restent les points de départ.
Ils recensent des chemins, des correspondances et des vérifications datées, pas une qualité rédactionnelle uniforme.
Le lot F constate un chemin miroir pour les 76 sources Markdown de son périmètre ; ce compte reste attaché à ce lot.
Les nouvelles pages s’ajoutent au suivi sans réécrire les anciens relevés ou leur version observée.
Aucun inventaire de ce lot ne lit de pixel FITS ou de nouveau média réel.

| Famille et point d’entrée | Présence à distinguer | Revue selon les règles du 3 décembre |
|---|---|---|
| Manuel et tutoriel : [tutoriel principal](TUTORIEL.md) | Miroir anglais présent ; les chapitres ont des bilans datés | Relecture globale par lots ouverte ; conserver les commandes et résultats historiques |
| Guides pratiques : [navigation par besoin](LIRE-EN-DEUX-LANGUES.md) et [séance complète](OBSERVER-SEANCE-COMPLETE.md) | Guides FR/EN présents dans les périmètres livrés | Priorité aux parcours qui accompagnent la prochaine étape scientifique ; ne pas étendre leur résultat |
| Références : [sources](SOURCES.md) et contrats reliés par la navigation | Miroirs présents ; titres, versions et limites conservés | Vérifier structure de référence, provenance, unités et différences entre versions ; couverture globale ouverte |
| Accueil : [README](../README.md) | Les deux langues sont restructurées dans ce lot | Concordance du texte et liens contrôlés ; affichage et essai débutant ouverts |
| Versions : [changelog](../CHANGELOG.md) et [versionnement](../VERSIONING.md) | Paires FR/EN présentes | Conserver chaque bilan historique ; réviser les nouvelles annonces dans les deux langues |
| Formulaires : [tickets](../.github/ISSUE_TEMPLATE/bug.md) et [proposition de fusion](../.github/pull_request_template.md) | Compagnons anglais présents ; modèle de fusion français par défaut conservé | Vérifier les mêmes champs, la protection des données et les consignes ; aucun envoi de ticket requis pour lire le modèle |
| Aide : [interface de commande](../src/gar/cli.py) | Une source commentée en deux langues ne localise pas son affichage | Inventaire des libellés et parcours d’aide à poursuivre ; modification applicative dans un plan distinct |
| Erreurs, rapports et galeries : [lecture des états](PROFILS-NON-DEMANDES.md) | Explications FR/EN présentes ; messages applicatifs encore distincts | Relever les symptômes et les textes exacts ; planifier séparément leur localisation et leur affichage |
| Figures et manuscrit : [étude illustrée](article-satellites/README.md) | Guide anglais et résumés présents ; manuscrit complet et inscriptions ne sont pas tous traduits | Vérifier descriptions, lecture sans couleur et équivalents fixes ; ne pas fabriquer de capture ou nouveau média réel |

Cette matrice est un suivi de travail, pas un audit d’accessibilité ou une déclaration de bilinguisme intégral.

**Affichage des README, vérification partielle du 3 décembre 2026.** Les deux versions du commit `bc68879` sont relues sur GitHub.
À 390×844 pixels émulés, aucun débordement horizontal du contenu n’est détecté ; l’image et son texte de remplacement sont présents.
Depuis le lien de langue, une pression réelle sur Tab atteint le parcours débutant avec un contour de focus visible.
Les premiers textes et liens échantillonnés ont un contraste calculé d’environ 15,80:1 et 5,19:1 sur fond blanc.
Ces contrôles ne couvrent ni toute la navigation, toutes les couleurs ou tous les supports.
Le texte français hérite de la langue anglaise de la page GitHub : cette limite reste ouverte.
Aucun essai débutant ou audit complet n’est annoncé.
Le texte officiel des licences et les données ne sont pas réécrits pour satisfaire une préférence de style.

### Conserver cinq états de preuve indépendants

| État à renseigner pour un lot | Preuve à garder |
|---|---|
| Présence | Fichiers, langues, liens et version observée |
| Revue rédactionnelle | Sections relues, termes, faits, unités, résultats, limites et points encore ouverts |
| Parcours exécuté | Commandes exactes, entrées fictives ou autorisées, environnement, code réellement chargé, sorties et codes de retour |
| Affichage | Format et écran visés, clavier, focus, contraste, écran étroit et limites du contrôle |
| Essai débutant | Tâche proposée, date, obstacles et explication donnée par la personne ; ouvert si aucun essai n’a eu lieu |

Indiquer pour chaque état « vérifié dans ce périmètre », « partiel », « non effectué » ou « à reprendre » avec la raison.
La présence ne prouve pas la revue. Un parcours exécuté ne prouve pas la compréhension du lecteur.
Un contrôle XML, de liens ou de phrases ne remplace pas l’essai d’un affichage réel.
Le début du secondaire reste un repère de rédaction ; le tutoriel accompagné dès 10 ans reste à évaluer séparément.

### Préparer les lots suivants

- [ ] Attribuer les supports des inventaires conservés à une famille de cette matrice, sans remettre leurs anciens bilans à zéro.
- [ ] Revoir d’abord les pages qui accompagnent un résultat scientifique et leurs liens de démarrage.
- [ ] Organiser les accès du manuel en tutoriel, guide pratique, référence et explication, avec dépannage par symptôme.
- [ ] Revoir notes de version et formulaires lors de leur prochaine modification FR/EN.
- [ ] Inventorier les aides et erreurs visibles avant tout plan de traduction applicative ; conserver les libellés exacts dans les exemples.
- [ ] Vérifier séparément clavier, contraste et écran étroit ; consigner un essai débutant lorsqu’il est réellement effectué.
- [ ] Étudier les exigences complètes ISO/IEC/IEEE 26514:2022 si le texte devient disponible légalement, avant toute revendication formelle.

Les [tâches documentaires de ROADMAP](../ROADMAP.md) gardent l’attribution, les critères et la publication des lots.
Cette étape n’autorise aucune nouvelle analyse, modification de seuil, migration générale ou réécriture de résultat scientifique.

## 1. Voir ce qui existe

Un **inventaire** est une liste de supports à examiner.
Un **miroir anglais** est la version anglaise d'un document, avec un lien vers le français.
Un **instantané** décrit les fichiers à un commit donné. Un commit est un état enregistré dans Git.

![Schéma fictif bilingue : inventorier, relire, traduire ou commenter, puis vérifier ; présence d'un miroir ne prouve pas son équivalence](images/schema-bilinguisme.svg)

**Description sans image.** Le relevé fournit une liste de travail.
Une personne ou un agent relit le contexte. La traduction ou le commentaire vient ensuite dans un lot publié.
Les liens, commandes, unités, résultats et réserves sont vérifiés avant l'intégration.
Ce schéma est un dessin explicatif, sans capture d'écran ou donnée d'observation.

Le relevé manuel initial porte sur le commit `8584e0e` :

| Support | État constaté dans cet instantané |
|---|---|
| Markdown | 73 fichiers, dont trois modèles GitHub. |
| Paires FR/EN déjà présentes | Six paires ; leur présence seule ne certifie pas leur équivalence. |
| Documents français sans miroir anglais | 61 ; la traduction reste à faire. |
| Supports visuels, manuscrit et référence légale | 124 supports repérés, dont 32 SVG, 76 PNG et 12 GIF. |

Les fichiers ajoutés après cet instantané apparaissent dans le [relevé automatique](i18n/inventory.json).
Il donne le commit observé. Ne pas mélanger ses comptes avec ceux de l'instantané manuel plus ancien.
L'outil ne certifie pas la propreté de la copie Git ; les empreintes décrivent les textes publics lus et les chemins viennent de l'index.
Un [nouvel instantané après le lot B](i18n/inventory-after-b-2026-12-02.json) décrit le commit `6f820d5`, avant le lot C.
Il recense 454 supports suivis : 99 Markdown, dont 74 sources avec 25 miroirs repérés ; 49 sources restent sans chemin miroir suivi.
Ces nombres décrivent des chemins, pas la qualité ou la complétude des traductions. Les 169 fichiers Python comprennent 157 sources existantes et 12 copies de lecture.
Les FITS et médias binaires sont seulement listés, sans lecture de leur contenu. Les anciens relevés restent disponibles avec leurs commits.

Les relevés ciblés du [moteur](i18n/review-core.json), du [pipeline](i18n/review-pipeline.json) et des [documents](i18n/review-documents.json) indiquent leur portée et leurs limites.
Ces revues internes ne constituent pas une validation scientifique ou un audit exhaustif.
Le suivi des tâches reste dans [ROADMAP](../ROADMAP.md#projet-bilingue-français-et-anglais).

## 2. Garder des chemins stables

| Source conservée | Cible anglaise |
|---|---|
| `README.md` | `README.en.md` |
| Autre Markdown à la racine | Même nom avec `.en.md`, par exemple `INSTALL.en.md`. |
| `docs/UN-GUIDE.md` | `docs/en/UN-GUIDE.md` |
| Markdown d'un exemple | Fichier voisin avec `.en.md`. |
| Recommandations Seestar existantes | Conserver `PROPOSITIONS-SEESTAR-S50.md` et `SEESTAR-S50-FITS-RECOMMENDATIONS.en.md`. |

Chaque paire reçoit des liens réciproques de langue.
Les chemins français restent valables. Les illustrations peuvent être partagées avec des descriptions dans les deux langues.
Ne pas renommer des fichiers de données pour les traduire.
Préserver le texte officiel de `COPYING`. Traduire les explications du projet séparément.
Conserver les titres bibliographiques officiels, noms propres, licences et identifiants scientifiques.

## 3. Employer les mêmes mots

Le glossaire ci-dessous fixe les termes du projet. La version anglaise garde les mêmes distinctions.

| Français | English | Sens à conserver |
|---|---|---|
| pose | frame | Une image individuelle obtenue pendant une exposition. |
| exposition | exposure | L'acquisition ou sa durée ; ce n'est pas le fichier lui-même. |
| pixel | pixel | Une case de l'image ; préciser son repère et son origine. |
| séance | session | Groupe de poses selon les règles de configuration et de temps déclarés. |
| fenêtre | window | Sous-groupe de poses examiné ensemble. |
| recouvrement | overlap | Poses partagées par deux fenêtres ; la fermeture finale peut le modifier. |
| inventaire | inventory | Liste des entrées et de leur état. |
| manifeste | manifest | Description explicite des fichiers, identifiants et preuves conservées. |
| copie | copy | Fichier local utilisé pour l'analyse ; l'original reste intact. |
| empreinte SHA-256 | SHA-256 hash | Code calculé depuis les octets d'un fichier. |
| provenance déclarée | declared provenance | Origine renseignée ; une empreinte seule ne prouve pas cette origine. |
| recalage | registration | Mise dans un repère commun à partir des étoiles. |
| empilement | stack | Image obtenue en combinant plusieurs poses. |
| traînée | streak | Forme étirée dans une image ; sa cause reste à vérifier. |
| objet mobile | moving object | Objet dont une position peut varier entre les poses. |
| forme diffuse | diffuse source | Signal étendu ; sa nature n'est pas identifiée par sa forme seule. |
| candidat | candidate | Proposition conservée pour examen, pas découverte confirmée. |
| correspondance plausible | plausible match | Association possible, avec limites et preuves à examiner. |
| non identifié | unidentified | Sans identification étayée ; cela ne signifie pas nouvel objet. |
| heure déclarée | declared time | Heure inscrite, sans qualification implicite de l'horloge. |
| horloge qualifiée | qualified clock | Horloge évaluée selon un protocole et un budget d'erreur documentés. |
| éphéméride | ephemeris | Position prévue à une date donnée, avec sa géométrie. |
| étoiles de contrôle réservées | held-out check stars | Étoiles exclues de l'ajustement pour son contrôle ; pas étude indépendante. |
| bruit | noise | Variations mesurées selon une statistique précisée. |
| seuil | threshold | Limite de décision ; conserver valeur, unité et domaine. |
| mémoire résidente | resident memory | Mémoire physique du processus, distincte du budget de chargement estimé. |
| reprise | resume | Réutilisation de résultats dont les entrées, paramètres et sources correspondent. |
| fictif | synthetic / fictional | Image calculée ou exemple inventé, à distinguer d'une observation. |

Garder inchangés les mots-clés FITS, commandes, noms Python, clés JSON, colonnes CSV et codes de statut.
Expliquer leur sens dans chaque langue. Leur traduction effective dans l'application demande un contrat distinct.
Une interface entièrement anglaise n'est pas encore livrée : des aides et messages restent français.

## 4. Commenter le code avec précision

Un **commentaire** explique une instruction sans devenir une instruction Python.
Une **docstring** est un texte associé à un module, une classe ou une fonction ; les outils peuvent l'afficher.
Expliquer le rôle, les étapes, les unités, hypothèses, refus et limites dans les deux langues.
Ne pas répéter chaque ligne avec d'autres mots.

Pour un lot de commentaires seuls :

1. Enregistrer les sources et leurs empreintes avant le travail.
2. Publier le plan et les fichiers attribués.
3. Ajouter les explications FR/EN sans changer les calculs ou constantes.
4. Comparer la structure Python en retirant seulement les docstrings.
5. Relire les explications et exécuter les vérifications adaptées.
6. Publier les limites et conserver les anciens résultats.

La structure Python, appelée **AST**, décrit les instructions reconnues par l'analyseur.
Une structure égale ne prouve pas toute équivalence observable : `__doc__`, l'aide et les empreintes peuvent changer.
Dans la fouille, un commentaire modifié dans `src/gar/` change la signature de reprise.
Une ancienne reprise peut donc être refusée même avec les mêmes calculs. Conserver sa version du code et ses preuves.
Ne jamais réécrire un ancien rapport pour lui appliquer de nouvelles empreintes.

## 5. Refaire le relevé statique

Ouvrir PowerShell dans le projet. Python et Git doivent être installés.
Suivre d'abord [l'installation](../INSTALL.md) pour créer l'environnement `.venv`.
Le script consulte uniquement les fichiers suivis par Git. Il n'exécute pas le contenu des sources Python.
Les dossiers privés restent exclus même si un fichier y a été suivi de force.
Il ne lit pas les contenus des FITS, images binaires ou tableaux scientifiques.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$output = Join-Path $projectRoot 'local\inventaire-bilingue-01.json'
& $python .\examples\audit_bilingual_inventory.py --root $projectRoot --output $output
```

**Résultat attendu.** Le script affiche les comptes et crée un JSON privé avec un chemin relatif par support.
Le nombre dépend du commit. Le script refuse un fichier de sortie déjà présent ou hors du dépôt.
Si la sortie existe, choisir `inventaire-bilingue-02.json`. Si Git manque, terminer son installation.

```powershell
$inventory = Get-Content -LiteralPath $output -Raw | ConvertFrom-Json
$inventory.source_revision
$inventory.summary
$inventory.all_project_bilingual_verified
```

**Petite vérification.** La dernière valeur reste `False`.
Des marqueurs `FR:` et `EN:` ou un fichier miroir ne prouvent pas la qualité de la traduction.
Un fichier illisible, un lien symbolique ou une erreur de syntaxe garde un état explicite.
L'inventaire exclut son propre JSON pour éviter un calcul d'empreinte qui se contient lui-même.

## 6. Continuer par petits lots

Priorités : accès au projet et installation, parcours depuis zéro, contrats, guides scientifiques, puis autres supports.
Pour le code : commencer par provenance, contrôles, unités et refus, puis étendre les explications aux moteurs et rapports.
Planifier séparément les changements de messages ou d'options visibles.
Les défauts découverts pendant la relecture gardent leurs propres tâches et tests ; ne pas les cacher dans une traduction.
Les images réelles conservent leurs octets. Adapter légendes et descriptions sans fabriquer de capture.
Vérifier chaque version avec les mêmes faits et réserves, sans annoncer le chantier terminé avant sa revue complète.

## Six pages d’entrée en anglais

Ce lot ajoute les miroirs complets de README, INSTALL, CONTRIBUTING, GOVERNANCE, VERSIONING et LICENSE-NOTICE.
Le [parcours de choix de langue](LIRE-EN-DEUX-LANGUES.md) relie les six paires et explique le retour au français.
L’application reste en `0.17.0-alpha.2` / `0.17.0a2`. Les annonces de version courante d’INSTALL et GOVERNANCE sont actualisées dans les deux langues ; les versions historiques restent conservées.
Les inventaires précédents gardent leur commit et leurs comptes d’origine. Ce sont des instantanés, sans certification de traduction à jour.
Le plan complet, le grand tutoriel et les autres guides continuent par lots distincts. Les quatre miroirs de règles et journaux figurent ci-dessous.
Les blocs de commandes sont identiques, commentaires français éventuels compris. Leur sens est expliqué en anglais autour du bloc.

## Huit copies de recettes commentées

Le deuxième lot de lecture ajoute huit copies sous `docs/code-bilingue/examples/`.
Le [tableau des correspondances](code-bilingue/README.md) donne leurs originaux conservés et leurs rôles.
Les explications FR/EN couvrent provenance, unités, contrôles, refus et limites scientifiques.
Les sources de l’application, recettes et tests restent intactes. À la fin de ce lot précédent, l’index vérifiait douze paires, avec les quatre moteurs précédents.
Cela ne termine pas la revue de tous les exemples ou tests. L’application reste en `0.17.0-alpha.3`.
Un point possible sur les échantillons orbitaux est consigné séparément dans ROADMAP ; aucune explication ne change les anciens calculs ou résultats.

## Quatre miroirs complets des règles et journaux

Les règles de travail, le journal des changements, le journal des candidats et le guide de rédaction ont maintenant leurs miroirs anglais complets.
Ils conservent mandats, droits, observations déclarées, incertitudes et résultats historiques. Le miroir AGENTS reste une traduction informative de la source opérationnelle.
Le [parcours de langue, chapitre 57 du tutoriel](TUTORIEL.md#57-lire-les-règles-et-les-journaux-dans-les-deux-langues) donne les paires et les vérifications proposées.
À la fin du lot B, le grand tutoriel possède son miroir anglais complet : 57 chapitres, commandes et figures conservées. La feuille de route complète possède aussi son miroir anglais, avec les tâches et bilans datés.
Les figures existantes sont préservées ; alternatives et descriptions anglaises accompagnent le texte traduit. L’adaptation des inscriptions graphiques et de l’interface reste distincte.
Lorsqu’une page en miroir change, vérifier ses deux langues. Les inventaires datés gardent leurs commits et comptes d’origine.

## Huit autres exemples relus

Le lot C ajoute huit copies de lecture avec 24 docstrings FR/EN. Le tableau relie maintenant vingt paires : quatre moteurs et seize exemples.
Les contrôles vérifient empreintes et instructions écrites. Les 157 sources existantes sont conservées ; aucune recette scientifique rejouée.
Le [chapitre 58 du tutoriel](TUTORIEL.md#58-choisir-un-parcours-et-lire-les-exemples-dans-les-deux-langues) explique le choix d’un guide et une petite lecture du code.
Les deux questions RC-F3 restent des pistes diagnostiques distinctes, sans impact réel établi.

## Deux parcours complets supplémentaires

Le [parcours débutant](DEMARRER-DE-ZERO.md) et la [reproduction satellitaire](REPRODUIRE-SATELLITES.md) ont leurs miroirs anglais complets.
Ils conservent 34 et 14 blocs de commandes, ainsi que 51 et neuf références d’images, avec descriptions traduites.
La revue précise les annonces de version et tests historiques, les prérequis du profil lent et les quadrants du champ.
Le guide satellitaire distingue la pause ancienne de la reprise ; il explique aussi le filtre d’époque avant ou après l’observation.
Le tutoriel atteint 58 chapitres traduits. Les anciennes commandes ne sont pas toutes rejouées avec la version courante.
Les autres guides, l’interface, les modèles GitHub et les inscriptions graphiques restent au programme.

## Un diagnostic nouveau expliqué dans les deux langues

La revue RC-F3 ajoute un [guide de mesure isolée](ROBUSTESSE-MESURE-LIGNE.md), son miroir et un schéma bilingue.
Le programme de diagnostic et ses tests contiennent des explications FR/EN. Le chapitre 59 du tutoriel présente quatre cas fictifs et leurs limites.
Les vingt anciennes copies de lecture et leurs originaux restent conservés. Cette étape ne termine pas les autres traductions.

## Un contrôle local expliqué dans les deux langues

Le [guide des quatre mesures publiques](CONTROLE-MESURES-PUBLIEES.md) et son miroir décrivent la méthode et ses limites.
Le nouveau programme et ses tests sont commentés en FR/EN. Les tests utilisent exclusivement des fichiers fictifs.
Le chapitre 60 reprend une figure historique autorisée avec descriptions françaises et anglaises. Aucun nouveau média réel n’est publié.
Les autres guides et l’interface restent à traduire selon les tâches ouvertes de ROADMAP.

## Quatorze guides de règles et huit ateliers expliqués

Le lot D ajoute quatorze miroirs complets : contrats d’inventaire, séances, copies, WCS, astrométrie, recalage et comparaison Gaia ; puis temps déclaré, preuves, campagne, protocole, provenance, budget et galerie.
Le [choix des guides](LIRE-EN-DEUX-LANGUES.md#6-lire-les-règles-des-données) relie chaque paire.
Les commandes restent littérales. Déclarations, refus et incertitudes ne deviennent pas des validations par traduction.
Huit copies supplémentaires expliquent les ateliers fictifs correspondants ; l’index atteint 28 paires.
Le [chapitre 61](TUTORIEL.md#61-comprendre-les-règles-et-lire-un-atelier-fictif) propose une lecture illustrée, sans lancer ces copies.
Les originaux et les vingt copies antérieures restent intacts. Les autres guides, messages, modèles et inscriptions graphiques restent à traiter.

## Guides des essais, droits et autres ateliers

Un [instantané après le lot D](i18n/inventory-after-d-2026-12-02.json) décrit `f3f39cf`, avant le lot E : 496 supports, 119 Markdown, 76 sources dont 43 avec miroir suivi. Il reste alors 33 sources sans miroir. Les 189 Python comprennent 161 sources et 28 copies de lecture ; les textes sont lus, les FITS et médias binaires seulement listés. Les relevés antérieurs ne sont pas remplacés.

Le lot E ajoute 27 miroirs de méthode, données, droits et fiches. Le [choix des essais et droits](LIRE-EN-DEUX-LANGUES.md#7-lire-les-essais-et-les-droits) relie ces pages.
Huit autres copies commentées FR/EN portent l’index à 36 paires. Le [chapitre 62](TUTORIEL.md#62-lire-un-essai-de-détection-et-vérifier-ses-limites) distingue récupération et faux candidats sur une figure historique fictive.
Les résultats datés et réserves restent conservés, sans nouveau traitement astronomique ni publication d’archives privées.
Les six Markdown encore sans miroir dans ce périmètre sont SOURCES, DOSSIER-LANCEMENT, VALIDATION-PILOTE et les trois modèles GitHub. Les messages du logiciel, scripts, manuscrit complet et inscriptions des figures restent à examiner séparément.
Un chemin miroir présent ne prouve ni traduction parfaite, compréhension enfant ou bilinguisme intégral du logiciel.

## Synthèses et modèles GitHub

Un [instantané après le lot E](i18n/inventory-after-e-2026-12-02.json) décrit `1b97f11` avant F : 532 supports, 146 Markdown, 76 sources dont 70 avec miroir, 197 Python dont 36 copies de lecture. Ce sont des comptes de chemins et de textes, sans lecture des FITS ou médias binaires par l’inventaire ; les anciens relevés restent conservés.
Le lot F ajoute les trois synthèses restantes et trois modèles GitHub en anglais. Le [chapitre 63](TUTORIEL.md#63-lire-les-synthèses-et-choisir-un-modèle-de-contribution) relie ces paires, avec un schéma et des étapes de lecture.
Les choix de ticket ont des noms distincts ; le compagnon de PR anglais est à copier manuellement, le défaut français conservé. Aucun ticket n’est envoyé pour tester ce parcours.
Après ce lot, les 76 sources Markdown ont un chemin miroir attendu. Cette présence ne certifie pas une qualité parfaite ou un logiciel intégralement bilingue.
L’interface, scripts, manuscrit complet, inscriptions graphiques et suite de revue du code restent ouverts. Les 36 copies de lecture et leurs originaux demeurent conservés.
