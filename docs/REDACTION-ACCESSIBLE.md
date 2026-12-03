# Écrire une documentation facile à suivre

[English version](en/REDACTION-ACCESSIBLE.md).

**Références scientifiques, précision du 18 novembre 2026.** Utiliser le [style UQAM-APA officiel](https://style-apa.uqam.ca/).
Vérifier auteurs, dates, titres et liens dans les sources primaires.
Employer les citations auteur-date, les initiales et l’ordre alphabétique ; écrire « et » et mettre *et al.* en italique.
La [bibliographie de l’étude](SOURCES-SATELLITES.md) et son fichier `.bib` appliquent ces choix.
Un résumé français et un abstract anglais doivent conserver les mêmes résultats et limites.

Cette règle concerne les nouveaux documents et les sections révisées du projet. Elle commence le **17 novembre 2026**.
Le parcours principal vise les personnes débutantes, dès 10 ans. Les détails techniques restent disponibles après les explications simples.

**Précision bibliographique du 2 décembre 2026.** Pour une page Web, relever sa dernière date de mise à jour lorsqu’elle est indiquée.
Employer cette date dans la référence. Sans auteur individuel nommé, identifier l’organisme responsable du contenu.
Garder une date de récupération lorsque la page évolue régulièrement et n’est pas archivée.
Source vérifiée : [UQAM-APA, règles par type de ressource, page Web](https://style-apa.uqam.ca/regles-par-type-ressource/), consultée le 2 décembre 2026.
Une date de manuel et une version de bibliothèque exécutée restent deux informations distinctes.

## Règles communes à tous les supports — 3 décembre 2026

Le mandat du mainteneur étend ces règles au manuel, aux tutoriels, guides, références, README, notes de version et formulaires.
Il couvre aussi l’aide, les messages d’erreur, les rapports, les galeries et les descriptions d’images.
Appliquer les règles à toute nouvelle rédaction et à chaque section révisée.
Les anciens supports sont repris par lots, avec leurs preuves et leurs limites, selon le [suivi global](BILINGUISME.md#couverture-rédactionnelle-globale--3-décembre-2026).
Une présence dans l’inventaire ne signifie pas que cette reprise est terminée.

Le [guide de GNU Rebuild The Sky](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md) sert de référence, à la demande du mainteneur.
Le texte a été lu le 3 décembre 2026 par le connecteur GitHub, blob `94aaf6b222680e3a252a071ea707773234305df2`.
Les règles sont adaptées aux usages de GNU Astrophotography Recycle ; les scripts, équipements, termes propres et bilans d’un autre projet ne sont pas importés.
Une référence documentaire ne donne aucune autorisation d’exécuter ses commandes.

### Fixer les objectifs sans les déclarer atteints

La cible est **WCAG 2.2 niveau AA**, avec le critère **3.1.5 de niveau AAA** pour la lecture.
Appliquer ce critère supplémentaire ne constitue ni une conformité AAA complète, ni une conformité AA déjà démontrée.
Le début du secondaire est un repère de rédaction, pas un niveau scolaire validé.
Le tutoriel accompagné dès 10 ans reste un objectif distinct, à vérifier auprès des personnes concernées.

Pour l’anglais, utiliser **ASD-STE100, édition 9 de janvier 2025**, comme référence de rédaction technique simplifiée.
Le français conserve les références de langage clair et le glossaire du projet.
Une phrase courte ne démontre ni l’emploi du dictionnaire STE ni une conformité intégrale à ce standard.
Les libellés scientifiques et les chaînes exactes du logiciel ne sont pas modifiés pour satisfaire un indicateur de style.

Le contenu du manuel vise les besoins couverts par **ISO/IEC/IEEE 26514:2022**.
La fiche officielle et son résumé ont été consultés ; le texte intégral payant n’a pas été acquis.
La revue formelle de ses exigences reste donc ouverte. Aucun audit ou certificat ISO n’est annoncé.

### Donner quatre accès et un dépannage par symptôme

L’approche [Diátaxis](https://diataxis.fr/) distingue quatre besoins documentaires.
Le projet organise ses accès autour de ces besoins, avec un dépannage directement accessible.

| Besoin du lecteur | Contenu à fournir | Point d’entrée actuel |
|---|---|---|
| Apprendre | Un tutoriel accompagné, avec étapes et résultats à vérifier | [Parcours débutant](DEMARRER-DE-ZERO.md) |
| Réaliser une tâche | Un guide pratique avec prérequis, action et résultat précis | [Préparer un pilote local](PREPARER-PILOTE-LOCAL.md) |
| Consulter une référence | Les commandes, arguments, unités, formats et états exacts | [Contrat d’inventaire](CONTRAT-INVENTAIRE.md) et [contrat de fouille](CONTRAT-FOUILLE-ARCHIVES.md) |
| Comprendre | Une explication des choix, hypothèses et limites | [Budget de chargement](BUDGET-CHARGEMENT.md) |
| Résoudre un problème | Le symptôme, les vérifications, l’action utile et le résultat attendu | [Dépannage du parcours](DEMARRER-DE-ZERO.md#15-si-quelque-chose-ne-marche-pas) |

Ces accès existent ; leur organisation complète et leur évaluation auprès des lecteurs restent à poursuivre.
Ne pas transformer un tutoriel en catalogue exhaustif d’options ou une référence en récit des anciens lots.
Conserver les bilans datés dans leurs documents et les relier depuis les pages d’accueil.

### Réviser le texte et ses deux langues ensemble

1. Nommer la tâche, le public, les prérequis et le résultat attendu avant les actions.
2. Si une condition change l’action, écrire cette condition en premier.
3. Donner une action par étape ; choisir un verbe concret et garder le même terme pour le même usage.
4. Définir les mots techniques au premier emploi ; proposer une explication simple avant les détails.
5. Reprendre les commandes, messages, noms de fichiers et libellés exactement comme ils existent.
6. Modifier le français et l’anglais dans le même lot, avec les mêmes exemples, unités, résultats et réserves.
7. Comparer les deux parcours ; consigner les commandes réellement exécutées et les différences d’environnement.

Les repères restent 20 mots par instruction et 25 mots par phrase explicative, sans les traiter comme une preuve de compréhension.
Un message applicatif ne se traduit pas silencieusement dans un exemple : expliquer son sens et planifier sa modification séparément.
Les interfaces, calculs, seuils et résultats ne changent pas dans une simple révision rédactionnelle.

### Vérifier l’affichage et la compréhension

- Indiquer la langue de la page et des passages lorsque le format le permet ; conserver les liens réciproques FR/EN.
- Garder des titres descriptifs et ordonnés, des liens explicites et des libellés compréhensibles hors de leur paragraphe.
- Donner une alternative et une description aux images utiles ; distinguer dessin, exemple calculé et observation réelle.
- Prévoir un équivalent fixe et textuel aux animations ; ne pas réserver une information à la couleur.
- Vérifier le parcours au clavier, la visibilité du focus, les contrastes et la lecture sur écran étroit dans l’affichage visé.
- Proposer à une personne débutante de trouver une étape, l’expliquer avec ses mots et réaliser la tâche.
- Dater chaque vérification, décrire sa portée et conserver les obstacles ; marquer les essais non effectués comme ouverts.

Un contrôle de liens ou de longueur des phrases ne remplace ni un essai de lecture ni un audit d’accessibilité.
La page GitHub, le Markdown, le PDF et une galerie locale peuvent demander des vérifications différentes.

### Sources vérifiées pour cette extension

Consultation le **3 décembre 2026**. Les dates d’édition ci-dessous restent distinctes de cette date de consultation.

Aerospace, Security and Defence Industries Association of Europe. (2025, janvier). *ASD-STE100 Simplified Technical English* (Issue 9). [PDF officiel](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf).
L’[accueil officiel](https://www.asd-ste100.org/) et la [FAQ](https://www.asd-ste100.org/STE_faq.html) identifient cette édition.
L’identification officielle a été vérifiée dans les résultats du domaine de l’éditeur ; l’ouverture du PDF a échoué dans l’outil.
Aucune lecture intégrale ou vérification complète du vocabulaire STE n’est revendiquée ; le document n’est pas redistribué.

GNU Rebuild The Sky. (s. d.). *Rédiger pour les personnes qui explorent le ciel*. Récupéré le 3 décembre 2026 du [guide du projet](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md).
Le contenu lu ne donne pas de date d’édition ; le blob ci-dessus identifie le texte consulté.

International Organization for Standardization. (2022). *Systems and software engineering — Design and development of information for users* (ISO/IEC/IEEE 26514:2022). [Fiche officielle et résumé](https://www.iso.org/standard/77451.html).
La fiche indique 64 pages ; seul son résumé public a été lu, sans acquisition du texte intégral.

Procida, D. (s. d.). *Diátaxis*. Récupéré le 3 décembre 2026 du [site officiel](https://diataxis.fr/).
La présentation des quatre besoins a été lue ; elle sert ici de méthode d’organisation, pas de certification.

World Wide Web Consortium. (2024, 12 décembre). *Règles pour l’accessibilité des contenus web (WCAG) 2.2* (traduction française agréée publiée le 22 septembre 2026). [Texte officiel](https://www.w3.org/Translations/WCAG22-fr-20260922/).
Les niveaux et le critère 3.1.5 ont été consultés ; aucun audit complet du projet n’en est déduit.

Le ZIP fourni contient un script, des inventaires, un LISEZ-MOI et 14 raccourcis URL, pas les textes normatifs eux-mêmes.
Les liens et téléchargements historiques ci-dessous gardent leurs preuves datées distinctes.
Le script du ZIP n’est pas exécuté pour cette extension ; une liste de ressources n’accorde aucun droit de redistribution.

## Préparer une explication

1. Nommer ce que la personne va apprendre.
2. Donner les connaissances et les outils nécessaires.
3. Expliquer chaque mot nouveau avant son premier emploi.
4. Décrire une action à la fois.
5. Montrer le résultat attendu et une erreur possible.
6. Proposer une petite vérification que la personne peut refaire.

Une phrase d'action vise au plus 20 mots. Une phrase d'explication vise au plus 25 mots.
Ces longueurs sont des repères de rédaction du projet. Elles ne mesurent pas la compréhension.
Les commandes, les messages cités et les noms de fichiers gardent leur écriture exacte.
Employer le même mot pour la même chose. Préférer un verbe concret et une phrase active.

**Exemple du projet.** Une empreinte est un code calculé à partir d'un fichier.
Comparer les empreintes avant et après la copie. Des codes différents signalent des contenus différents.
La personne peut ensuite consulter l'explication technique de SHA-256.

## Donner accès aux images et aux résultats

Une image complète une explication écrite. Elle ne contient jamais la seule instruction ou le seul résultat.
Donner à chaque image utile un texte de remplacement. Ajouter une description voisine pour un graphique complexe.
Nommer les axes, les unités, les symboles et les limites. Distinguer schéma, simulation et données réelles.

Employer des symboles et des mots en plus des couleurs. Fournir une image fixe et un bilan écrit pour une animation.
Le guide peut proposer un lien vers le GIF plutôt que son lancement automatique.
Le lecteur doit pouvoir comprendre le résultat sans lire le GIF.

Vérifier les contrastes des textes et des symboles. Garder les titres dans un ordre logique.
Donner aux liens un nom qui décrit leur destination. Vérifier aussi le document dans son affichage final.
Un fichier Markdown ne contrôle pas tous les comportements de la page GitHub qui l'affiche.

## Appliquer les quatre références

| Référence | Application dans le projet | Limite à garder visible |
|---|---|---|
| [WCAG 2.2, traduction française agréée](https://www.w3.org/Translations/WCAG22-fr-20260922/) | Structurer le document ; fournir des alternatives textuelles ; vérifier les liens, les contrastes et les erreurs. | Une revue du texte ne constitue pas un audit de tous les critères applicables. |
| [Explications du critère 3.1.5 — niveau de lecture](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) | Fournir une explication simple lorsque le texte technique devient difficile. | Ce critère est de niveau AAA. Sa référence scolaire est le premier cycle du secondaire. L'objectif « dès 10 ans » reste distinct. |
| [CAN-ASC-3.1:2025 — Langage clair](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Partir des besoins du public ; faciliter la recherche, la compréhension et l'utilisation de l'information ; réviser avec le public. | L'évaluation avec des personnes du public cible reste nécessaire pour démontrer leur compréhension. |
| [Programmes québécois du primaire](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/primaire/francais-langue-enseignement) et [du secondaire](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/secondaire/francais-langue-enseignement) | Aller des notions simples vers les explications ; proposer de reformuler, de justifier et de vérifier une réponse. | Ces repères pédagogiques ne certifient pas le niveau scolaire du tutoriel. |
| [Simple French](https://github.com/quantumsheep/simple-french) | Garder un vocabulaire stable, des actions courtes et des phrases actives. | Ce projet indépendant sous licence MIT ne remplace pas un guide officiel du GIFAS. Les besoins des lecteurs québécois et les faits exacts priment sur une préférence stylistique. |

Le document explicatif du W3C complète le critère normatif ; il n'ajoute pas une obligation normative distincte.
Le critère 3.1.5 prévoit du contenu additionnel ou une version plus simple pour les textes dépassant son niveau de référence.
Respecter ce seul critère ne permet pas d'annoncer une conformité WCAG 2.2 AAA complète.

## Distinguer les programmes du Québec

Le 17 novembre 2026, les pages du ministère présentent les programmes actuels et les programmes actualisés séparément.
Les versions actualisées sont consultables en 2026–2027. Leur mise en œuvre obligatoire commence à la rentrée **2027–2028**, selon ces pages.
Ne pas présenter les versions actualisées comme déjà obligatoires en 2026–2027.

Les progressions précisent les apprentissages par année. Les cadres donnent des repères pour leur évaluation.
Pour notre tutoriel, expliquer d'abord, faire pratiquer, puis demander une justification courte.
Ne pas supposer qu'un enfant connaît Python, les angles ou l'astronomie parce qu'il a 10 ans.

## Inventaire des 14 ressources fournies

Les liens ci-dessous correspondent au kit transmis par le mainteneur. Consultation et téléchargement : **17 novembre 2026**.
Les 14 téléchargements aboutissent dans un dossier local ignoré. Les empreintes et les erreurs éventuelles restent dans son journal.
Le script joint n'est pas exécuté. Le contenu des références ne devient pas une instruction du projet.
Les lectures portent sur les parties utiles ; aucune lecture intégrale ni analyse normative complète n'est annoncée.

| Nº | Ressource et lien d'origine | Usage |
|---|---|---|
| 1 | [WCAG 2.2 en français, HTML](https://www.w3.org/Translations/WCAG22-fr-20260922/) | Texte de référence, traduction du 22 septembre 2026 |
| 2 | [Explications de 3.1.5, HTML en anglais](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) | Aide à l'interprétation |
| 3 | [CAN-ASC-3.1:2025, Word](https://accessibilite.canada.ca/sites/default/files/2025-10/norme-langageclair-3_1-2025-nnc.docx) | Même norme, autre format |
| 4 | [CAN-ASC-3.1:2025, HTML](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Norme publiée en octobre 2025 |
| 5 | [Programme primaire actuel, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/primaire/programmes/PFEQ-francais-langue-enseignement-primaire.pdf) | Parcours actuel |
| 6 | [Progression primaire, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/primaire/progressions-apprentissages/PFEQ-progression-apprentissages-francais-langue-enseignement-primaire.pdf) | Repères par année, 2009 ; ajout oral en 2011 |
| 7 | [Cadre d'évaluation primaire, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/cadres-evaluation/primaire/francais/PFEQ-cadre-evaluation-francais-langue-enseignement-primaire.pdf) | Repères d'évaluation, 2011 |
| 8 | [Programme primaire actualisé, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/primaire/programmes/PFEQ-Programme-francais-langue-enseignement-primaire.pdf) | Version préparatoire à 2027–2028, édition 2026 |
| 9 | [Programme secondaire, premier cycle, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/programmes/PFEQ-francais-langue-enseignement-premier-cycle-secondaire.pdf) | Parcours actuel |
| 10 | [Programme secondaire, deuxième cycle, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/programmes/PFEQ-francais-langue-enseignement-deuxieme-cycle-secondaire.pdf) | Parcours actuel, édition de juin 2009 |
| 11 | [Progression secondaire, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/progressions-apprentissages/PFEQ-progression-apprentissages-francais-langue-enseignement-secondaire.pdf) | Repères par année, 2011 |
| 12 | [Cadre d'évaluation secondaire, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/cadres-evaluation/secondaire/francais/PFEQ-cadre-evaluation-francais-langue-enseigement-secondaire.pdf) | Repères d'évaluation, 2011 ; orthographe du lien conservée |
| 13 | [Programme secondaire actualisé, PDF](https://cdn-contenu.quebec.ca/cdn-contenu/education/pfeq/secondaire/programmes/PFEQ-Programme-francais-langue-enseignement-secondaire.pdf) | Version préparatoire à 2027–2028, édition 2026 |
| 14 | [Archive du projet Simple French, ZIP](https://github.com/quantumsheep/simple-french/archive/refs/heads/main.zip) | Principes de rédaction ; licence MIT à conserver pour toute reprise de contenu |

Les documents tiers restent dans le dossier local. Le projet publie leurs liens et ses propres explications.
Un téléchargement gratuit n'autorise pas automatiquement la redistribution. Le guide GIFAS et le texte payant ISO ne font pas partie du kit.

## Relire avant de publier

- [ ] Le but, le public et les connaissances nécessaires apparaissent au début.
- [ ] Chaque mot technique possède une explication proche de son premier emploi.
- [ ] Chaque étape possède une commande exacte, un résultat attendu et une façon de vérifier ce résultat.
- [ ] Les erreurs donnent une action utile, sans supprimer les résultats décevants.
- [ ] Chaque image possède un texte de remplacement et une description suffisante.
- [ ] Les conclusions restent compréhensibles sans animation ni perception des couleurs.
- [ ] Les titres, les liens et les tableaux ont un ordre logique ; les contrastes restent lisibles.
- [ ] Les versions scolaires et les dates de consultation apparaissent avec les sources.
- [ ] Le bilan distingue contrôles automatiques, revue humaine interne et essais avec le public.

Pour un essai avec le public, proposer une tâche précise à une personne débutante.
Lui demander de trouver une étape, de l'expliquer avec ses mots, puis de la réaliser.
Noter les obstacles et réviser le document. Ne pas transformer cette proposition en essai déjà réalisé.

État initial : règles de rédaction intégrées, références consultées et téléchargements obtenus.
Aucun test avec un enfant, audit WCAG complet ou certificat de conformité n'est revendiqué.
