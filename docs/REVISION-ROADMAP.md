# Lire la feuille de route et choisir la suite

[English version](en/REVISION-ROADMAP.md).

**But.** Trouver l’état actuel, comprendre les preuves et repérer la prochaine étape du projet.
La révision R37 organise la documentation ; elle ne lance aucun essai scientifique.
Elle accompagne `0.17.0-alpha.41`, équivalent de paquet `0.17.0a41`.
**État : réorganisation vérifiée — livraison documentaire R37.** Aucun nouveau résultat scientifique n’est annoncé.

Ce parcours vise les débutants dès 10 ans avec accompagnement.
Ce but reste distinct d’un niveau scolaire vérifié ou d’un essai enfant.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables, sans annonce de conformité globale.

## 1. Choisir le bon document

Imagine un voyage avec une carte, un carnet et une liste de décisions.
La carte indique le prochain passage ; le carnet garde les chemins déjà essayés.
La liste explique pourquoi une tâche change de statut.
Ces trois documents se complètent, sans confondre un essai avec une réussite scientifique.

| Besoin du lecteur | Document | Ce qu’il conserve |
|---|---|---|
| Savoir où aller ensuite | [Feuille de route active](../ROADMAP.md) | État actuel, priorités, jalons et dépendances |
| Retrouver un ancien plan | [Historique des plans](../ROADMAP-HISTORY.md) | Textes, ordre, bilans datés et limites historiques |
| Comprendre une case corrigée | [Registre de révision des tâches](roadmap/TASK-REVIEW.md) | Décision, preuve, portée et éventuel remplacement |

Un **jalon** est une étape avec un résultat que le lecteur peut vérifier.
Une **dépendance** est une condition nécessaire avant une autre étape.
Une **preuve** est un document ou un contrôle qui soutient une affirmation, dans une portée définie.
La **portée** précise ce que cette preuve permet réellement d’affirmer.

Le registre examine les `69` cases initialement ouvertes ; il ne mesure pas tout le travail du projet.
Les tâches n’ont pas toutes la même taille ou difficulté.
Leur nombre ne donne donc pas un pourcentage global d’avancement.
La révision retient `30` tâches réalisées, `8` remplacées et `31` encore ouvertes.
Ces tâches ouvertes comprennent `24` partielles, `1` bloquée et `6` à faire.
Ces comptes décrivent une révision documentaire, sans nouveaux essais scientifiques.

## 2. Séparer la tâche et le niveau de preuve

Une case décrit la livraison d’une tâche selon son contrat.
Le contrat précise ce qui était demandé, avec ses conditions et ses limites.
Une qualification scientifique demande des preuves adaptées à un usage ; elle ne découle pas automatiquement d’une livraison.

| État de la tâche | Lecture simple |
|---|---|
| Réalisé | Le travail demandé est livré, avec ses limites documentées |
| Partiel | Une partie seulement est livrée |
| Bloqué | Une condition empêche le travail prévu |
| Remplacé | Un nouveau contrat prend le relais ; l’ancien n’est pas déclaré exécuté |
| À faire | Le travail reste prévu |
| À vérifier | La preuve ne suffit pas encore pour décider |

Si le contrat demandait un résultat ou un refus expliqué, une livraison complète peut garder un refus scientifique.
Si le contrat exigeait un essai réel non exécuté, la tâche reste bloquée.
Une tâche remplacée conserve le lien vers son remplacement.
Une ancienne preuve retrouvée n’est pas annoncée comme un essai rejoué aujourd’hui.

| Niveau de preuve | Ce qui est établi |
|---|---|
| Proposé | Une étape est décrite ; elle n’est pas encore exécutée |
| Construit | Le code ou le document existe |
| Essayé sur données fictives | Le parcours est exercé avec des données inventées |
| Essayé sur copies réelles | Un essai utilise des observations locales, avec ses états et ses refus |
| Qualifié pour un usage défini | Les critères de cet usage sont satisfaits et leurs preuves sont disponibles |

Ces niveaux s’appliquent à une fonction et à son domaine, sans qualifier tout le logiciel d’un seul coup.
Un fichier présent ne prouve pas que son contenu a été vérifié.
Un essai réel terminé peut conserver un profil indisponible, dont l’aptitude n’a pas été évaluée.
Le [bilan de la comète](CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) montre cette distinction.
Son diagnostic comptable est clos ; les recherches ponctuelle et diffuse restent indisponibles faute de contrôle du recalage.
Cela ne démontre ni absence de comète ni récupération naturelle qualifiée.

## 3. Lire les six champs d’un jalon

Le coordinateur a consulté le guide de projet privé fourni par le mainteneur le 30 décembre 2026.
Ce guide n’est ni redistribué ni modifié ; aucun lien Drive privé n’est publié.
Ses exemples ne remplacent pas les choix techniques du projet.
Le manuel logiciel conserve sa chaîne DITA ; l’article scientifique conserve son usage de LaTeX.

| Champ | Question à laquelle il répond |
|---|---|
| Objectif | Quel besoin veut-on satisfaire ? |
| Livrable | Quel résultat observable doit être fourni ? |
| Critère de fin | Quelle preuve permettra de vérifier ce résultat ? |
| Étapes | Quelles actions faut-il accomplir, dans quel ordre ? |
| Responsable | Qui prépare le travail et répond de sa livraison ? |
| Dépendances | Quelles conditions doivent être disponibles avant de commencer ? |

Le niveau de preuve reste distinct de ces six champs.
Les prochains jalons portent l’état commun « proposé, non exécuté » dans la feuille active.
Un critère est fixé avant l’essai ; un résultat difficile ne permet pas de le déplacer après coup.
Les seuils historiques ne sont pas changés par cette révision documentaire.

### Exemple entièrement fictif

Cette fiche montre comment remplir les champs ; elle ne décrit pas une tâche réalisée.

| Champ | Exemple inventé |
|---|---|
| Objectif | Permettre de trouver trois fiches fictives depuis une page |
| Livrable | Une page d’entrée avec les liens vers ces trois fiches |
| Critère de fin | Les trois liens ouvrent la fiche annoncée |
| Étapes | Créer les fiches, ajouter les liens, puis ouvrir chaque lien |
| Responsable | Une personne volontaire chargée de cet exercice fictif |
| Dépendances | Une copie de travail locale autorisée est disponible |

Niveau de preuve de cet exemple : proposé ; aucun essai n’est annoncé.
La présence des liens et leur vérification sont deux faits différents.
Une preuve devra préciser les fichiers et les liens effectivement ouverts.

## 4. Comprendre les prochaines étapes proposées

Les identifiants ci-dessous servent à retrouver chaque jalon dans la feuille active.
Ils ne sont pas des commandes du logiciel.
Cette mission ne lance ni n’autorise leurs futurs essais ; chaque contrat scientifique devra suivre sa propre planification.

![Schéma conceptuel des jalons proposés : recalage, comète, séance, archive et identification ; photométrie distincte et exports sous conditions](images/roadmap-prochaines-etapes.svg)

**Lire sans image.** Le parcours des mobiles commence par `REG-01`, puis `COM-01`, `SESSION-01`, `SURVEY-01` et `ID-01`.
`ID-01` peut commencer dès que des candidats existent, sans attendre toute l’archive.
`PHOTO-01` conserve une voie distincte pour la photométrie et les étoiles variables.
`EXPORT-01` dépend des données, mesures et formats vérifiés correspondant à chaque export.
Les exports suivent leurs propres conditions de mesure et de format, sans imposer une identité de satellite confirmée.
Les travaux documentaires, l’accessibilité, la gouvernance et la distribution accompagnent ces voies.
Les flèches indiquent l’ordre proposé et des conditions ; elles ne prouvent aucune réussite ou date de livraison.

| Jalon proposé | But à préparer | Résultat à vérifier dans son futur contrat |
|---|---|---|
| `REG-01` | Obtenir un recalage contrôlé pour le champ peu étoilé | Modèles et contrôles indépendants, avec refus conservés |
| `COM-01` | Évaluer la récupération de la comète sur les copies choisies | Résultat de recherche mesuré et limites, sans confondre visibilité et récupération |
| `SESSION-01` | Examiner une séance complète admissible | Couverture des poses et profils, avec chaque indisponibilité expliquée |
| `SURVEY-01` | Étendre progressivement la fouille des archives | Bilan traçable par fichier et reprise des lots, sans omission cachée |
| `ID-01` | Examiner les identifications possibles | Correspondances, ambiguïtés et hypothèses temporelles ou géométriques conservées |
| `PHOTO-01` | Préparer photométrie et recherche d’étoiles variables | Mesures et courbes de lumière contrôlées dans un domaine défini |
| `EXPORT-01` | Préparer les exports MPC ADES, AAVSO WebObs et ALCDEF | Fichiers locaux vérifiés selon les formats identifiés, sans soumission automatique |

La **photométrie** mesure la luminosité ; une courbe de lumière décrit son évolution dans le temps.
Une **étoile variable** change de luminosité ; sa recherche ne se confond pas avec celle d’un objet mobile.
L’**astrométrie** mesure les positions des objets dans le ciel.
Un **petit corps** désigne ici notamment un astéroïde ou une comète.

| Nom cité | Usage prévu dans le projet |
|---|---|
| MPC ADES | Format visé pour les positions des petits corps |
| AAVSO WebObs | Destination visée pour les observations d’étoiles variables |
| ALCDEF | Format visé pour les courbes de luminosité des astéroïdes |

Ces noms précisent les usages prévus ; ils ne prouvent aucun export produit ou qualifié.
`EXPORT-01` devra vérifier les spécifications applicables, leurs versions et leurs conditions avant le développement.
Une proposition sans correspondance demeure non identifiée ; elle ne devient pas automatiquement un nouvel objet.

Les chantiers documentaires et bilingues restent suivis, avec l’accessibilité, la revue du code, la gouvernance et la distribution.
La gouvernance organise les responsabilités ; la distribution prépare la manière de fournir le logiciel.
Un manuel ou un PDF présent ne prouve pas toutes ses vérifications de publication.
Le [guide du manuel CLI](MANUEL-CLI.md) conserve les formats, les contrôles réalisés et ceux encore ouverts.
Le contrôle `MAN4-07` reste ouvert pour un clic observé dans un lien interne du PDF.
Aucune conformité générale, localisation complète ou distribution qualifiée n’est déduite de cette réorganisation.

## 5. Vérifier une case avant de la changer

1. Trouver l’identifiant de la tâche dans le registre.

**À vérifier.** Le texte et son ancien contrat correspondent à la tâche recherchée.

2. Ouvrir la preuve citée.

**À vérifier.** La preuve décrit le livrable et sa portée, avec les refus ou limites éventuels.
Si la preuve détaillée est privée, conserver sa limite publique ; ne pas publier les observations.

3. Comparer la livraison au contrat demandé.

**À vérifier.** Un document construit, un essai fictif et une qualification réelle restent distingués.
Un travail partiel ou remplacé n’est pas déclaré réalisé sous son ancien contrat.

4. Inscrire la décision et sa justification dans le registre.

**À vérifier.** La correction garde sa preuve et le lien de remplacement lorsqu’il existe.

5. Mettre à jour le français et l’anglais ensemble.

**À vérifier.** Les deux langues conservent les mêmes identifiants, états, critères et limites.

6. Faire relire la modification avant sa publication.

**À vérifier.** Les liens, le cochage, les preuves et les limites concordent.
Un commit local ne prouve pas que GitHub a été mis à jour.

Les phrases de procédure visent `20` mots au maximum ; les explications visent `25` mots.
Définir les termes, reprendre les libellés exacts et décrire les figures utiles.
La cible reste WCAG 2.2 AA, avec le critère de lecture 3.1.5 AAA ; ce ne sont pas des conformités annoncées.
Les structures Diátaxis séparent apprentissage, tâche pratique, référence et explication ; le dépannage part d’un symptôme.
Le lecteur débutant et les contrôles d’accessibilité doivent être essayés et documentés, sans essai inventé.

## 6. Retrouver un ancien lien et résoudre un problème

Les anciennes ancres restent accessibles depuis la feuille active.
Une **ancre** est un repère dans une page, souvent placé sur un titre.
Le repère conservé donne un lien explicite vers l’historique ; il ne prétend pas rediriger automatiquement le navigateur.
Les archives en racine conservent les chemins relatifs des anciens documents.
Les corrections de cases sont expliquées dans le registre, sans réécriture des résultats historiques.

| Symptôme | Action et résultat à vérifier |
|---|---|
| Un lien ouvre un ancien jalon | Suivre son lien historique, puis lire le statut courant |
| Une case paraît ancienne | Lire la décision et la preuve dans le registre |
| Un essai est refusé | Vérifier si le contrat prévoyait un refus documenté ou exigeait un essai non exécuté |
| Un livrable existe sans preuve | Garder « à vérifier » selon les éléments disponibles |
| Une traduction diffère | Corriger les deux langues dans la même modification |
| Une tâche a changé de méthode | Conserver le remplacement et son nouveau contrat |
| La science semble prête grâce aux cases | Revenir au niveau de preuve de chaque fonction et à ses limites |

Cette révision ne lit aucun FITS, ne lance aucun calcul scientifique et ne change aucune donnée, seuil ou moteur.
Les nouvelles observations et les preuves privées restent hors de GitHub.
Le [guide de contribution](../CONTRIBUTING.md) décrit la préparation des modifications.

## 7. Référence et bilan documentaire

*Guide-projets-open-source-FR-EN.docx*. (s. d.). [Guide de travail privé fourni par le mainteneur, éditions FR/EN]. Consulté le 30 décembre 2026.
La consultation du guide organise le projet ; elle ne constitue ni essai scientifique ou autorité d’exécution indépendante.

**Bilan documentaire vérifié.** La feuille active, les archives, le registre, les guides et le schéma sont disponibles dans les deux langues.
La revue interne documentaire des décisions et des preuves passe, dans le périmètre de cette livraison.
Elle ne constitue pas une validation scientifique externe ou un rejeu des anciens essais.

| Contrôle réalisé | Résultat conservé |
|---|---|
| Registre | Les `69` décisions sont relues ; les réalisations et limites restent distinguées |
| Liens et anciennes ancres | Les contrôles locaux passent dans les deux langues |
| Concordance FR/EN | Nombres, identifiants, statuts et parcours concordent |
| Tutoriel | Les préfixes des `105` chapitres précédents restent identiques |
| Sources applicatives | Sources préservées ; seules les métadonnées de version évoluent |
| Schéma | SVG canonique affiché dans Chromium en grande largeur ; répliques large et étroite relues |

Le rendu SVG réel en largeur étroite n’a pas été vérifié.
L’heuristique de longueur des phrases passe ; elle ne mesure pas un niveau scolaire ou la compréhension réelle.
L’audit complet d’accessibilité et l’essai débutant restent ouverts.
Le clic interactif dans le lien PDF demandé par `MAN4-07` reste aussi ouvert.
La publication s’effectue par proposition de fusion, avec contrôle distant après intégration par le coordinateur.
Cette revue locale ne prouve pas que GitHub est déjà à jour.
