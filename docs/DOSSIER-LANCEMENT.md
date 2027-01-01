# Dossier de lancement — GNU Astrophotography Recycle

[English version](en/DOSSIER-LANCEMENT.md).

Version de cadrage du 15 novembre 2026, actualisée pour l’Alpha 0.10 le 17 novembre. Les deux prompts fournis servent de cahier des charges ; leurs formulations techniques sont examinées comme des propositions à vérifier. Une inspection privée des en-têtes a guidé l’inventaire ; les contrôles stellaires, la préparation temporelle et le prototype de mobiles fictifs livrés ensuite sont décrits ci-dessous, avec leurs limites. Les références sont rassemblées dans [SOURCES.md](SOURCES.md).

<a id="asteroid-requirements"></a>

## Cahier des charges de recherche d’astéroïdes sur séquences Seestar S50

Extension prévue, 1er janvier 2027. Le moteur historique d’empilement décalé sert de référence. Conserver les seuils, les résultats et les autorisations existantes.

**AST-01 — Recalage préalable.** Consigner le verdict REG-07 sur la capacité avant et après plafond. Pour chaque fenêtre réelle, exiger un recalage accepté selon les critères historiques, dont 20 étoiles d’ajustement et 10 de contrôle. Conserver les refus et leurs motifs.

**AST-02 — Grille de vitesses.** Comparer les neuf vecteurs historiques à un profil séparé. Déduire le pas de grille de la durée entre la première et la dernière pose, de la largeur mesurée des étoiles et du flou admissible. Figer la tolérance et le budget avant essai. Tester les vitesses entre deux cases, y compris en diagonale. Rapporter unités, domaine couvert et limites atteintes.

**AST-03 — Perte de signal des mobiles lents.** Injecter les mobiles dans les champs fictifs avant de construire la référence. Comparer la médiane actuelle à une référence issue de poses plus éloignées dans le temps lorsque la cadence le permet. Mesurer la fraction de signal conservée et le taux de récupération selon le déplacement exprimé en largeurs d’étoile.

**AST-04 — Regroupement et mesure.** Regrouper les pics voisins en position et en vitesse selon une règle figée. Conserver les occurrences et leur lien au groupe. Tester un ajustement de source mobile sur les intensités natives. Vérifier la trajectoire sur des groupes de poses disjoints si le signal le permet. Distinguer positions prédites et mesurées. Pour toute position céleste datée, documenter la convention de l’heure FITS, le milieu de pose et les incertitudes temporelle et astrométrique.

**AST-05 — Sensibilité et fausses alertes.** Figer les paramètres, les critères de récupération et un jeu fictif réservé avec et sans mobile. Comparer sur les mêmes séquences le profil historique, la grille seule, la référence seule et les deux changements ensemble. Rapporter effectifs et taux de récupération par éclat et vitesse, fausses alertes par fenêtre, refus et temps de calcul. Comparer les gains à taux de fausses alertes comparable.

**AST-06 — Contrôle naturel et séance T1.** Après validation fictive et recalage accepté, chercher un astéroïde connu et ponctuel à l’aveugle. Garder l’éphéméride à part jusqu’au gel des candidats. Consigner succès ou échec, rang, écarts de position et nombre de candidats concurrents. COM-01 conserve son rôle distinct de contrôle diffus. Après récupération naturelle vérifiable, traiter une séance T1 admissible avec le profil figé. Rapporter fraction fouillée, vitesses couvertes, candidats distincts et chaque exclusion motivée.

Fondements scientifiques — [Shao et al. (2014)](https://doi.org/10.1088/0004-637X/782/1/1), [Heinze et al. (2015)](https://doi.org/10.1088/0004-6256/150/4/125), [Zhai et al. (2024)](https://doi.org/10.1088/1538-3873/ad23fc).

[Feuille de route](../ROADMAP.md#ast-s50).

<a id="comet-requirements"></a>

## Cahier des charges de recherche de comètes sur séquences Seestar S50

Essais prévus, 1er janvier 2027. Le recalage du précédent essai réel a été refusé. Conserver les moteurs, les seuils et les autorisations historiques.

**COM-S50-01 - Témoins et jeu réservé.** Préparer des séquences fictives au format Bayer du S50 avec un champ sans mobile, un mobile ponctuel, une chevelure compacte et une chevelure étendue. Injecter les objets avant la construction de la référence stellaire. Faire varier séparément flux, vitesse et largeur de chevelure. Conserver la vérité terrain à part. Figer les critères, les paramètres et le jeu réservé avant son évaluation.

**COM-S50-02 - Détection après empilement.** Appliquer le profil ponctuel historique et un profil diffus expérimental aux mêmes empilements décalés selon le mouvement. Utiliser les mêmes poses, références et vitesses. Inclure les vitesses intermédiaires d’AST-02. Regrouper les pics selon AST-04. Rapporter les effectifs, le rang, les erreurs de position, les fausses alertes par fenêtre, les refus et la durée. Retenir le profil complémentaire s’il récupère davantage de comètes étendues sur le jeu réservé à taux de fausses alertes comparable. Figer la tolérance de comparaison avant l’essai.

**COM-S50-03 - Flux de la chevelure.** Mesurer le flux dans des ouvertures de rayons croissants avec un fond local extérieur à la chevelure simulée. Comparer le flux mesuré au flux injecté dans chaque ouverture, avec son incertitude. Comparer les deux références d’AST-03, notamment quand le déplacement total est inférieur à la largeur de la chevelure. À poses et trajectoire identiques, comparer aussi le traitement actuel au canal vert extrait après dématriçage documenté. Évaluer chaque canal par rapport au flux injecté correspondant.

**COM-S50-04 - Forme du candidat.** Construire une référence ponctuelle avec des étoiles voisines, non saturées et d’éclat comparable. Modéliser le déplacement du candidat pendant chaque pose et appliquer le même rééchantillonnage. Vérifier le classement sur les témoins ponctuels et diffus. Rapporter « compatible avec une source ponctuelle », « excès diffus mesurable » ou « signal insuffisant ». Conserver les candidats mobiles dans les trois cas.

**COM-S50-05 - Contrôle naturel C/2023 A3.** Rattacher cet essai à COM-01. Après les essais fictifs, consigner le verdict REG-07 et exiger le recalage admis des huit poses locales selon AST-01. En cas de refus, consigner « recherche indisponible ». Sinon, appliquer le profil figé et sauvegarder toutes les candidatures avant de consulter la région attendue. Rapporter rang, concurrents, écarts mesurables, ambiguïtés et limites des heures UTC et de l’éphéméride géocentrique. Réserver tout empilement guidé ultérieur à la caractérisation. Une compatibilité régionale seule laisse l’identité ouverte.

Compte rendu d’observation et articles scientifiques — [Pearce (2026), *Using the Seestar S50 for Comet Photometry*, p. 28](https://britastro.org/wp-content/uploads/2015/11/tail44.pdf#page=28), [Heinze et al. (2015)](https://doi.org/10.1088/0004-6256/150/4/125), [Hsieh et al. (2012)](https://doi.org/10.1088/2041-8205/748/1/L15).

[Feuille de route](../ROADMAP.md#com-s50).

<a id="satellite-requirements"></a>

## Cahier des charges de recherche de satellites artificiels sur séquences Seestar S50

Essais prévus le 1er janvier 2027. Les 16 FITS publics des séries 3 et 4 servent à reproduire les résultats historiques. Les 935 propositions de lignes, les quatre traces revues et les trois associations plausibles correspondent à des étapes différentes. L’évaluation à l’aveugle exige un jeu distinct. Conserver les moteurs et les seuils historiques comme références.

**SAT-S50-01 — Détection sur une pose.** Sur les mêmes FITS fictifs, comparer les composantes connexes, la somme historique le long de droites et un filtre adapté inspiré de Hickson. Inclure des poses sans mobile, des artefacts et des traces faibles, interrompues ou coupées au bord. Varier longueur, éclat et angle, y compris près de la verticale. Figer le jeu réservé, les règles de regroupement, les tolérances et les seuils avant son ouverture. Comparer la récupération par catégorie à taux de fausses alertes par pose comparable. Rapporter effectifs, doublons et temps de calcul.

**SAT-S50-02 — Géométrie de la trace.** Ajuster une droite par sa normale et sa distance au centre sur les pixels natifs. Mesurer les deux extrémités visibles et indiquer pour chacune si le cadre la tronque. Distinguer la portion mesurée du prolongement géométrique. Sur le jeu réservé, mesurer l’erreur aux extrémités en pixels et l’erreur d’orientation en degrés. Une trace présente sur une seule pose reste admissible.

**SAT-S50-03 — Association orbitale.** Geler les mesures avant la comparaison au catalogue historique local. Calculer les passages depuis le site d’observation. Grouper les prévisions par numéro NORAD et conserver chaque jeu d’éléments orbitaux et son âge. Comparer les deux meilleurs satellites distincts, lorsqu’ils existent. Rapporter séparément l’écart transversal, l’écart d’orientation, l’intervalle temporel compatible et les incertitudes de l’horloge et de l’étalonnage céleste. Pour une trace tronquée, ne pas assimiler la durée de visibilité au temps de pose. Tester la stabilité du rang dans les limites justifiées et mesurer les associations fortuites à des heures décalées fixées à l’avance. Rejouer les quatre traces historiques, y compris S04-01, dont l’identité reste ouverte.

**SAT-S50-04 — Empilement selon le mouvement.** Pour chaque fenêtre recalée, convertir la grille de vitesses en secondes d’arc par seconde avec l’échelle du plan traité. Rapporter la cadence et le nombre de poses où la trajectoire reste dans le champ utile. Réutiliser AST-02 et AST-03. Injecter les mobiles fictifs avant de calculer la référence médiane. Mesurer le flux conservé et la récupération sur la grille, entre deux vitesses et juste hors grille. Comparer aux poses individuelles à taux de fausses alertes comparable. Consigner les fenêtres où le recouvrement ou le recalage empêche l’empilement.

**SAT-S50-05 — Séance naturelle réservée.** Après validation fictive, appliquer les profils figés à une séance locale autorisée, distincte des séries 3 et 4. Figer séparément les propositions automatiques et les annotations d’une revue visuelle indépendante avant de les comparer. Rapporter poses admissibles, exclusions motivées, traces retrouvées ou manquées par rapport à la revue et fausses alertes par pose. Consigner les cas indécidables et les identités concurrentes. Conserver les détails réels selon les autorisations existantes.

Fondements scientifiques — [Hickson (2018)](https://doi.org/10.1016/j.asr.2018.08.039), [Smith (2022)](https://doi.org/10.3847/2515-5172/aca152), [Yanagisawa et al. (2002)](https://doi.org/10.2322/tjsass.44.190).

[Feuille de route](../ROADMAP.md#sat-s50).

## 1. Identité du projet et modèle de README

**Nom confirmé par le fondateur : GNU Astrophotography Recycle.** Le [dépôt public](https://github.com/steveprudhomme/gnu-astrophotography-recycle) utilise `gnu-astrophotography-recycle`. Le module et la commande locale sont `gar` ; aucun paquet PyPI n’est publié et la disponibilité de ce nom sur un registre n’est pas affirmée. Le préfixe GNU appartient au nom choisi ; il ne désigne pas une reconnaissance officielle. La procédure d’admission comme paquet GNU est distincte du choix de licence.

Mission : réutiliser les archives de poses individuelles du Seestar S50 pour produire des inventaires puis, lorsque leur qualité le permet, des mesures astronomiques traçables. Priorités : préserver les originaux, rendre les erreurs visibles et quantifier les incertitudes.

Le [README livré](../README.md) présente la mission, la licence `GPL-3.0-or-later`, le statut Alpha 0.10, les fonctionnalités disponibles et les limites. Il donne accès au [parcours complet pour débuter dès 10 ans](DEMARRER-DE-ZERO.md), au tutoriel de référence, aux exemples synthétiques et à leur animation. Les performances sur mobiles réels, la photométrie et la distribution portable restent à développer ou valider.

Le [banc de limites du lot 12](LIMITES-DETECTEUR.md) conserve le moteur 0.10 gelé : 120 séquences fictives, cinq nouvelles graines, 19 contrôles supplémentaires et **260 tests** au total. Ses graphiques et son animation expliquent les manqués faibles/lents et les faux candidats dus au déplacement commun du champ. Ces essais descriptifs ne qualifient aucune observation réelle ; le tutoriel ajoute une mission illustrée pour les reproduire.

La [recette recalage/mobiles du lot 13](RECALAGE-MOBILES-SYNTHETIQUES.md) ajoute 17 contrôles, soit **277 tests**, et 40 séquences fictives. Les critères globaux ne sont pas tous satisfaits : cinq séquences principales sont refusées pour couverture de contrôle insuffisante. Les mêmes moteurs et pixels sont conservés ; le tutoriel distingue réduction de faux candidats sur les séquences comparables et indisponibilité sur les autres, avec graphiques et superposition animée de coordonnées.

Le [lot 14](CONTROLES-SPATIAUX.md) ajoute vingt cas, soit **297 tests**, et une partition spatiale expérimentale séparée du module habituel. Sur cinquante nouvelles séquences fictives, elle atteint 20/20 principales disponibles contre 17/20 pour l’ancienne partition sur les mêmes images, sans faux candidat et en bloquant les quinze négatifs. Le [prochain jalon Seestar](PASSAGE-AUX-IMAGES-SEESTAR.md) proposé est la préparation d’une série réelle et d’un pilote exploratoire distinct ; l’échantillon actuel est trop court et les temps scientifiques restent à qualifier.

Le [lot 15](PREPARER-SERIE-SEESTAR.md) prépare huit poses réelles en copies locales vérifiées, sans modifier le support source. Il ajoute 19 tests synthétiques, soit **316 tests**, et six commandes d'exercice public. Deux PNG réels sont diffusés avec l'autorisation du mainteneur sous [CC0 1.0](images/reels/LICENCE.md), avec provenance et métadonnées retirées ; le code reste GPL. Les FITS et rapports restent privés.

Le [lot 16](PILOTE-MOBILES-SEESTAR.md) a ensuite exécuté le premier pilote réel : sept alignements contrôlés acceptés, recherche achevée avec zéro candidat et GIF local avant/après. Il ajoute 19 tests fictifs, soit **335 tests**, et neuf commandes pour mobile, témoin et refus. Aucune nouvelle lecture USB ; temps déclarés non qualifiés, performances de détection réelles non validées. À ce lot, les nouveaux GIF réels et positions restaient privés ; les trois illustrations publiques étaient fictives. L'autorisation réaffirmée au lot 17 permet maintenant de publier le GIF réel et deux illustrations sous CC0 ; les positions et rapports restent privés.

Le lot 17 porte la suite à **338 tests réussis** et la [notice CC0](images/reels/LICENCE.md) à cinq médias réels exactement listés. Les rendus sont publiés dans le tutoriel dès 10 ans, sans FITS, journal ou chemin privé. Le résultat du pilote reste inchangé : aucune nouvelle recherche ou découverte.

Le [lot 18](INJECTIONS-SEESTAR.md) mesure descriptivement la récupération de points ajoutés aux dérivés d'intensité, conditionnellement au recalage gelé. Sur fond réel : 10/36 ajouts artificiels retrouvés, 26 manqués et zéro indisponible ; témoin identique au pilote naturel à zéro candidat. Sur le fond fictif de l'exercice : 12/36, sans extrapolation entre ces fonds différents. Dix-neuf tests nouveaux, soit **357 tests réussis**, cinq commandes pédagogiques et figures fictives nouvelles. Aucun FITS modifié ou accès USB, dérivés et rapports mixtes locaux ; travail en branche dédiée puis PR vers `main` après vérification.

Le [lot 19](DIAGNOSTIC-MANQUES.md) lit ensuite les positions gelées sans changer les seuils : les 26 manques sont réconciliés en neuf hors plage de vitesse et 17 avec moins de cinq images contenant un point enregistré proche dès la détection, aux deux rayons de diagnostic. Les étapes de champ commun et de filtre n'enlèvent pas de support supplémentaire observé dans ces 17 cas. Deux commandes et vignettes dès 10 ans complètent le parcours ; les causes physiques restent non établies. Les candidats, scores, copies et moteurs sont préservés, sans accès USB ou nouvelle recherche.

Ses 24 nouveaux tests entièrement fictifs portent la suite à **381 tests réussis**. La reproduction depuis `234c439` conserve les diagnostics des 36 injections de chaque fond et les figures, sans régénérer les injections ou modifier les anciens résultats.

Le [lot 20](TRACE-DETECTEUR.md), plan `08219f0` et mandat des trois agents publiés avant code, trace les décisions internes du détecteur. Les 136 listes des 17 manques sont reproduites : 115 images sans maximum brut proche et 21 avec point retenu aux deux rayons, sans rejet de forme ou de marge proche observé. Les causes amont restent non départagées. Un banc de douze images indépendamment inventées illustre les portes ; 42 nouveaux tests portent la suite à **423 tests réussis en 139,60 s**. Reproduction depuis le commit propre `f6ec207` : trois commandes aux codes 0, douze images/traces et deux figures identiques, 136 traces réelles identiques, copies/scores/candidats intacts. Les rapports restent locaux, les nouvelles figures publiques sont fictives, sans modification des seuils ou nouvel accès USB. La mission autonome est bornée dans AGENTS et la revue des agents reste interne.

**Base de cette proposition :** objectifs des deux prompts ; publication graduée de l’information légale préconisée par GNU ; sources officielles décrivant les formats scientifiques.

Le [lot 22](MOBILES-REALISTES.md), plan `082e162` et complément de refus `e823f6c` publiés avant leurs opérations, met à l'épreuve le domaine de mouvement. Deux fonds fictifs indépendants des observations, avec grille commune, et deux blocs réels admissibles reçoivent chacun un témoin, seize mouvements angulaires et deux contrôles techniques rapides, avec seuils inchangés. Les vitesses lentes visées sont sous la borne nominale ~861″/h et restent manquées ; les contrôles sont récupérés. Troisième bloc réel refusé pour durée >120 s, pas transformé en résultat nul. L'aptitude aux mouvements lents est négative et le contrôle positif sur objet naturel connu reste non réalisé ; cette conclusion précède toute généralisation aux archives. Seize copies source vérifiées avant/copie/après, aucune écriture sur le support, analyses ensuite exclusivement locales ; nouveaux médias réels privés.

Quarante-six nouveaux tests portent la suite à **517 tests réussis en 210,82 s**. Depuis le commit propre `61cac96`, neuf commandes reproduisent seize images fictives, 152 dérivés et 19 rapports par fond, scores et trois figures identiques sur quatre fonds analysés. A5/18 et B4/18, lents 0/12 et contrôles 2/2 chacun, C refusé ; 24 copies réelles et cinq médias CC0 intacts. Revue de 220 fichiers publics et 46 ancres, sans nouvelle lecture du support pour reproduire ni validation scientifique indépendante.

Le [lot 21](ABSENCES-MAXIMA.md), plan `4a5bd4b` publié avant code, poursuit la cohorte fixe des 115 absences avec trois agents. Les cartes sont calculées sans réponses forcées puis rapprochées aux deux rayons préexistants : 105 cercles sans réponse au-dessus du seuil et dix avec réponse au-dessus mais sans maximum local proche, avec voisin plus haut enregistré. Les premières portes vides diffèrent dans 22 situations entre les deux rayons ; les obstacles simultanés restent visibles. Aucune cause physique exclusive, changement de seuil, nouvelle association ou injection réelle. Nouveau banc indépendant et illustrations fictives, détails réels privés ; copies, candidats et cinq médias CC0 préservés.

Ses 48 tests nouveaux portent la suite à **471 tests réussis en 172,63 s**. La reproduction depuis `f1f159f` propre donne trois commandes aux codes 0, douze images et traces fictives et deux figures identiques, mêmes 17 cas et 136 traces réels, cohorte 115/contexte 21 conservés. Les 380 entrées et traces surveillées restent intactes ; 211 fichiers publics et 45 ancres contrôlés. Revue interne et tests locaux, sans qualification scientifique indépendante.

## 2. Arborescence unifiée et composants

Les fichiers racines, modèles GitHub et documents ci-dessous sont livrés. L’arborescence suivante reste la cible modulaire à terme ; les paragraphes par version décrivent les composants effectivement disponibles. Le premier module a introduit `src/gar/contracts.py`, `inventory.py`, `reports.py` et `cli.py`, avec `__main__.py`, le lanceur `scripts/gar-inventory.bat`, `tests/test_inventory.py` et `examples/make_demo.py`. Son interface est décrite dans [CONTRAT-INVENTAIRE.md](CONTRAT-INVENTAIRE.md). Le recalage et les comparaisons stellaires exploratoires sont désormais livrés ; les mesures de mobiles et la photométrie restent à développer.

Le lot suivant ajoute `sessions.py`, `session_reports.py`, `scripts/gar-sessions.bat`, les tests et le générateur d’exemple multi-séances. Cette commande travaille sur le manifeste local existant ; elle ne rouvre pas les archives. Son [contrat spécifique](CONTRAT-SEANCES.md) décrit un regroupement indicatif, avec dates et configurations déclarées, sans qualification scientifique des heures. La suite réunit désormais 67 cas synthétiques.

Le diagnostic temporel ajoute `timing.py`, `timing_reports.py`, `scripts/gar-timing.bat`, ses tests et un exemple illustré. Le parseur de date est partagé dans `contracts.py` ; l’orchestrateur fournit les groupes au diagnostic, sans importation réciproque des modules métier. La suite compte désormais 100 cas. Le [contrat temporel](CONTRAT-HORODATAGES.md) laisse l’horloge et la convention instrumentale non qualifiées sans preuve indépendante ; aucune mesure ou heure de milieu de pose n’est inventée.

La version 0.4 ajoute `wcs_audit.py`, `wcs_reports.py` et `scripts/gar-wcs.bat`, leur exemple synthétique et 36 cas supplémentaires, soit 136 au total. Le [diagnostic WCS](CONTRAT-WCS.md) ne consomme que le manifeste partiel ; il ne calcule aucune coordonnée céleste et ne valide pas les solutions sur des étoiles. La collecte complète du contexte et les images de travail seront nécessaires à la suite scientifique.

La version 0.5 ajoute `workset.py` et `gar workset` : sélection explicite, copies locales vérifiées et en-têtes complets, séparés du manifeste 1.0. Les modèles WCS sont construits uniquement depuis les copies et restent non validés. La suite compte 147 tests ; le [contrat workset](CONTRAT-WORKSET.md) décrit les limites, protections et rapports privés.

La version 0.6 ajoute `astrometry.py`, `astrometry_reports.py`, Photutils/SciPy et une comparaison hors ligne sur références locales. Les seuils sont fixés avant mesure, sans nouveau modèle ajusté ni écrêtage des résidus après association. La suite compte 156 tests. Le [contrat astrométrique](CONTRAT-ASTROMETRIE.md) limite la conclusion à une compatibilité empirique sur l’échantillon, sans certification de soumission ou qualification temporelle.

La version 0.7 ajoute `registration.py`, `registration_reports.py` et `gar register` : recalage rigide sur copies locales, étoiles réservées avant ajustement et composition vers la WCS gelée. La suite compte 177 tests. Le [contrat de recalage](CONTRAT-RECALAGE.md) distingue précision relative et erreur absolue héritée ; aucune WCS FITS n’est copiée ou réécrite et les heures restent non qualifiées. Le tutoriel propose trois injections Bayer fictives et leurs graphiques réellement calculés.

La version 0.8 ajoute `gaia_frames.py`, `gaia_frames_reports.py` et `gar gaia-frames`, avec sélection/propagation Gaia commune au contrôle de l’empilement. Les modèles restent gelés ; seul l’échantillon réservé détermine le verdict par pose. Les 197 tests couvrent notamment les biais conservés et la cohérence des partitions/provenances. Le [contrat Gaia des poses](CONTRAT-GAIA-POSES.md) distingue références communes, contrôle empirique et budget absolu incomplet. Les trois copies réelles satisfont les critères, sans accès USB ; seuls les exemples fictifs sont publics.

La version 0.9 ajoute `time_evidence.py`, `time_evidence_reports.py` et `gar time-evidence` : en-têtes complets des copies, inconnues, canevas de preuves et [protocole illustré](PROTOCOLE-QUALIFICATION-TEMPS.md). Les 223 tests vérifient notamment l’absence d’accès aux pixels/réseau, la préservation et le refus de qualification même avec des déclarations riches. Le [contrat des preuves temporelles](CONTRAT-PREUVES-TEMPS.md) maintient l’horloge et les exports non qualifiés ; aucune mesure physique n’est réalisée et l’applicabilité aux anciennes archives reste à démontrer.

Un complément documentaire fournit la [fiche opérationnelle de campagne](CAMPAGNE-TEMPORELLE.md) et cinq canevas : configuration, blocs proposés, journal vide, budget à renseigner et revue. Il ne change pas la version 0.9 ou le code d’analyse. Les références, versions et critères inconnus restent à confirmer ; aucune acquisition n’est effectuée ou déclarée prête, et les anciennes archives demeurent non qualifiées.

La version 0.10 ajoute `moving.py`, `moving_reports.py` et `gar moving-synthetic`, avec 18 nouveaux cas portant la suite à 241 tests. Dix-huit séquences entièrement fictives évaluent des trajectoires avant comparaison à la vérité ; 16/21 injections sont retrouvées et les cinq manquées restent visibles. Les critères nominaux et intermittents sont satisfaits, sans certification sur données réelles. Le parcours pédagogique permet de reconstruire l’application depuis le code et reproduire chaque module avec commandes, résultats attendus, images et dépannage. Les PNG/GIF facultatifs emploient Matplotlib/Pillow ; aucune donnée privée ou lecture USB n’est impliquée.

```text
gnu-astrophotography-recycle/
├── README.md                 # Mission, statut et limites
├── COPYING                   # GPL v3 officielle intégrale, inchangée
├── LICENSE-NOTICE.md         # Choix GPL-3.0-or-later et en-tête type
├── INSTALL.md                # Situation actuelle et cible Windows
├── CONTRIBUTING.md           # Goal / Produce / Submit / Wait / Repeat
├── GOVERNANCE.md             # Responsabilités et création GitHub
├── ROADMAP.md                # Phases et critères de sortie
├── .gitignore                # Archives et données locales exclues
├── .gitattributes            # Fins de ligne et licence préservée
├── .github/
│   ├── ISSUE_TEMPLATE/       # Bug et proposition
│   ├── pull_request_template.md
│   └── workflows/ci.yml      # Futur : tests et audit des dépendances
├── docs/
│   ├── DOSSIER-LANCEMENT.md
│   ├── VALIDATION-PILOTE.md
│   ├── LICENCES-TIERCES.md
│   ├── DONNEES.md
│   ├── SOURCES.md
│   └── decisions/            # Futur : décisions d’architecture
├── pyproject.toml            # Futur : paquet et configuration pytest
├── requirements/             # Futur : versions, empreintes, audit Windows
├── src/gar/                  # Futur : application
│   ├── contracts/            # Schémas, unités, statuts et provenance
│   ├── inventory/            # Lecture récursive, HDU et métadonnées
│   ├── calibration/          # Copies de travail et modèles d’erreurs
│   ├── registration/         # Géométrie, WCS et contrôle qualité
│   ├── motion/               # Candidats mobiles et trajectoires
│   ├── photometry/           # Flux différentiels et incertitudes
│   ├── gateway/              # Validation et exports scientifiques
│   ├── reports/              # CSV/JSON, PNG et GIF
│   └── cli/                  # Orchestration, sans algorithme scientifique
├── scripts/                  # Futur : lanceurs sans élévation
│   ├── gar-inventory.bat
│   ├── gar-qualify.bat
│   └── gar-report.bat
├── tests/                    # Futur : pytest
│   ├── unit/
│   ├── integration/
│   ├── science/
│   └── fixtures/             # Générateurs synthétiques, pas les FITS privés
└── examples/                 # Futur : configuration fictive et exemples publics
```

Les archives réelles, catalogues, index, caches et résultats résident hors du dépôt. Leurs emplacements sont choisis dans une configuration locale ignorée.

### Contrats et absence de cycles

Chaque composant fait une tâche et échange des produits versionnés sur disque. Les interfaces CLI seront spécifiées lors de l’implémentation ; aucun lanceur factice n’est livré.

| Composant | Entrées | Sorties | Importations internes permises |
|---|---|---|---|
| contracts | Aucun module métier | Types et schémas versionnés | Aucune |
| inventory | Racine d’archives en lecture seule | Manifeste, anomalies, regroupements | contracts |
| calibration | Manifeste et calibrations identifiées | Dérivés, masques, variance | contracts |
| registration | Dérivés et catalogue local | Transformations et qualité WCS | contracts |
| motion | Manifeste, dérivés, transformations | Détections, associations, vitesses | contracts |
| photometry | Manifeste, dérivés, positions | Flux, magnitudes instrumentales, erreurs | contracts |
| gateway | Tables de mesures et provenance | Validation, export ou refus motivé | contracts |
| reports | Produits de chaque étape | CSV/JSON, PNG et GIF | contracts |
| cli | Arguments et configuration | Plan d’exécution et codes de sortie | Composants ci-dessus |

Les dépendances entre étapes passent par les fichiers, pas par des importations réciproques. `motion` n’importe pas `photometry` ; `gateway` ne relance pas une mesure. Les utilitaires partagés restent dans une couche inférieure sans imports métier. Un contrôle statique des imports devra vérifier cette règle.

Persistance initiale : manifeste JSON et tables CSV, avec unités et valeurs manquantes décrites dans un schéma. Pas de base de données obligatoire. Un index SQLite pourra être étudié si le volume le justifie ; il restera reconstruisible.

## 3. Cadre GPL et gouvernance

Le second prompt précise « or any later version » ; le projet retient donc **GPL-3.0-or-later**, plutôt que GPL-3.0-only. Le texte de la GPL reste intact dans `COPYING` ; [LICENSE-NOTICE.md](../LICENSE-NOTICE.md) contient l’avis applicable et l’en-tête Python complet.

La GPL protège les libertés d’usage, de modification et de redistribution ; elle n’interdit pas les usages commerciaux. Lors d’une distribution de binaires, prévoir un mécanisme conforme pour le code source correspondant, les scripts nécessaires à sa construction et les avis requis. Un lien vers une branche évolutive ne suffit pas à identifier le source exact d’un binaire. Conserver une archive source par version distribuée et documenter le mode de fourniture retenu.

Les droits des tiers sont conservés ; les catalogues et données ont leurs propres conditions. Aucune obligation de publier les archives personnelles n’est créée par l’utilisation locale de l’outil. Les conditions propres aux données ne doivent pas être confondues avec celles du logiciel.

Les guides [CONTRIBUTING](../CONTRIBUTING.md) et [GOVERNANCE](../GOVERNANCE.md) définissent contributions, revue et décisions. Avant une publication : choisir le titulaire et son contact public, vérifier les droits sur les apports, examiner l’historique, puis publier le dépôt public dès son premier envoi. Aucun mot de passe ni réglage privé n’entre dans Git.

**Base :** texte GPL et guide GNU ; les modalités concrètes sont des choix de gouvernance proposés au fondateur, pas des obligations inventées de la Free Software Foundation.

## 4. Compatibilité des licences tierces

| Élément | Licence principale observée | Position de cadrage | Vérification avant distribution |
|---|---|---|---|
| CPython moderne | PSF et notices historiques | Compatibilité GPL indiquée par Python | Licence complète du runtime et modules embarqués |
| Astropy | BSD 3 clauses | Compatible en principe avec GPL v3 | Notices et composants tiers de la version retenue |
| Photutils | BSD 3 clauses | Compatible en principe avec GPL v3 | Dépendances transitives et avis |
| NumPy | BSD 3 clauses | Compatible en principe avec GPL v3 | Bibliothèques natives réellement dans les roues Windows |
| Matplotlib | Licence propre fondée sur PSF | Compatible en principe, audit à achever | Polices, moteurs, ressources et avis embarqués |
| ExifTool | Choix Artistic/GPL, selon distribution | Optionnel, exclu du socle | Terme exact de la version et de son runtime Perl |

Il s’agit d’une préanalyse, **pas d’un audit de versions distribuables**. Aucune version n’est verrouillée. Le [registre de licences](LICENCES-TIERCES.md) décrit l’audit requis. Astropy suffit à la lecture FITS ; ExifTool ne doit pas devenir une dépendance obligatoire sans besoin démontré.

L’intégration continue future exécutera les tests sur Windows, produira un inventaire des dépendances directes et transitives, et signalera les licences absentes ou modifiées. La décision de compatibilité restera une revue humaine des artefacts exacts, en particulier pour les bibliothèques natives. Conserver les preuves par version.

## 5. Architecture scientifique du traitement FITS

### Ingestion et provenance

Parcourir récursivement les archives sans suivre les liens de répertoire par défaut. Ouvrir les FITS en lecture seule ; jamais de réparation sur place ni de renommage automatique. Énumérer toutes les HDU : une HDU primaire vide n’est pas nécessairement un fichier invalide. Identifier chaque image par empreinte SHA-256 du fichier et index de HDU. Les doublons physiques partagent l’empreinte mais leurs chemins restent inventoriés localement.

Séparer la valeur brute de chaque mot-clé, son interprétation normalisée et la justification. Rechercher notamment `DATE-OBS`, `EXPTIME`, `FILTER`, `RA`, `DEC`, `SITELAT`, `SITELONG`, `TIMESYS`, informations Bayer et WCS ; **leur présence et leur sens sur les fichiers S50 ne sont pas garantis**. L’absence devient un statut explicite, jamais une valeur inventée. Préserver aussi dimensions, type, `BSCALE`/`BZERO`, unités, saturation et historique de traitement quand ils sont connus.

Chaque exécution reçoit un identifiant, le commit du programme, les versions des bibliothèques, la configuration effective, les empreintes des entrées et références locales, les graines aléatoires et les décisions de rejet. Les JSON utilisent `null` pour une valeur inconnue, pas un zéro ni un NaN non standard.

### Temps et lieu

Lire les échelles temporelles selon le standard FITS ; enregistrer les valeurs par défaut éventuelles comme hypothèses. Le fuseau Windows et l’heure de modification du fichier ne sont pas l’heure d’observation. Vérifier par documentation instrumentale et observations de contrôle si `DATE-OBS` représente effectivement le début de pose de ces archives.

Si le début est établi, calculer `t_mid = t_start + EXPTIME / 2` avec `astropy.time` et conserver UTC, JD UTC et durée ; si la convention est inconnue, le temps de milieu reste non validé. Une précision d’écriture à la milliseconde ne prouve pas une horloge exacte. Mesurer ou borner son erreur. Pas de mélange silencieux entre JD UTC, HJD et BJD TDB ; toute correction nécessite lieu, cible, échelle et éphéméride identifiés.

Vérifier unités et signes de latitude/longitude, altitude et référentiel lorsqu’ils sont requis. Les valeurs privées peuvent venir d’une configuration locale avec provenance ; ne jamais les déduire d’un nom de dossier. Le mode hors ligne doit interdire les téléchargements implicites et enregistrer l’âge des tables temporelles locales.

### Géométrie et WCS

Des valeurs RA/DEC de pointage ne constituent pas une WCS complète. Contrôler `CTYPE`, `CRPIX`, `CRVAL`, matrice de transformation, unités, distorsion et couverture du champ. Comparer les positions d’étoiles à un catalogue local daté, avec époque et mouvements propres si nécessaires. Rapporter les résidus et leur distribution, pas uniquement le succès du parseur.

Sans WCS validée, autoriser l’exploration en pixels, mais bloquer positions célestes et vitesses en secondes d’arc. Une résolution astrométrique locale peut être ajoutée par adaptateur ; le solveur, ses index, leur volume et leurs licences restent à sélectionner.

En mode altazimutal, modéliser rotation du champ et translation, puis examiner les résidus spatiaux. Ne pas se contenter de recaler un point central. Le manuel officiel S50 indique aussi un mode équatorial : ne pas supposer que toutes les séances ont la même géométrie. Les transformations servent aux aperçus et aux associations ; privilégier les pixels natifs pour les mesures afin de limiter les erreurs corrélées du rééchantillonnage.

### Calibration, Bayer et photométrie

Vérifier si les archives sont brutes, déjà corrigées ou dématricées avant toute calibration. Pas de soustraction de dark en double. Enregistrer dark, flat, masques et domaine de validité lorsqu’ils existent ; déclarer les calibrations manquantes et étudier leur effet.

Ne pas imposer une matrice RGGB sans preuve. Si la mosaïque est connue, extraire et caractériser les deux sous-réseaux verts en conservant leur géométrie, ou utiliser une méthode documentée qui préserve le flux. Une image RGB déjà interpolée demande une autre stratégie. Luminance d’affichage et flux photométrique sont deux produits distincts.

Mesurer un fond local robuste ; choisir apertures et anneaux de fond en fonction de la PSF, de la contamination et des bords. Écarter saturation et non-linéarité. Construire un ensemble d’étoiles de comparaison avec critères explicites puis tester sa stabilité avec une étoile de contrôle indépendante ; ne pas déclarer stables les étoiles seulement parce qu’elles ont servi à l’ajustement.

Pour un flux positif `F`, `m_inst = -2,5 log10(F)` à constante près. Dans le régime d’erreurs faibles, `sigma_m ≈ (2,5/ln(10)) sigma_F/F`. Le budget doit inclure bruit du signal, fond, lecture, calibrations, références et corrélations pertinentes ; le gain et le bruit de lecture du capteur ne sont pas inventés. Les erreurs de catalogue et effets communs du zéro photométrique ne disparaissent pas par simple moyenne. En cas de paramètres inconnus, utiliser une estimation empirique justifiée et marquer sa portée.

Une courbe différentielle instrumentale peut être utile sans être une magnitude standard. Aucune conversion automatique du vert Bayer en Johnson V ; indiquer le système réellement mesuré, les filtres installés et les transformations validées, le cas échéant.

### Objets mobiles, rapports et passerelle

Après contrôle qualité et alignement stellaire, détecter les résidus et associer les sources entre poses avec temps irréguliers, interruptions et incertitudes. Pour les angles, traiter le passage RA 0/360° et la projection `cos(dec)` ; ajuster dans un plan tangent ou avec une géométrie sphérique adéquate. Propager les erreurs de centroïde, WCS et temps dans les vitesses et résidus de trajectoire.

Un pixel chaud fixe sur le détecteur peut devenir un faux mobile dans une vue recalée ; un rayon cosmique, un satellite ou un résidu au bord d’une galaxie peut aussi tromper une détection. Ce sont des cas de test, pas un diagnostic déjà établi sur votre capteur. Le manuel confirme l’IMX462, sans établir ses caractéristiques de bruit dans vos archives.

Produire CSV/JSON et graphiques PNG ; les GIF montrent un aperçu global et des zooms annotés en UTC, avec saturation visuelle séparée des mesures. Préserver les motifs d’exclusion.

La passerelle est un dernier contrôle local, sans réseau : unités, valeurs requises, identifiants, qualité et provenance. **WebObs 2.0 est une application de soumission ; AAVSO Extended est un format distinct.** ADES syntaxiquement valide n’est pas nécessairement recevable par le MPC. ALCDEF concerne les séries photométriques d’astéroïdes. Aucun identifiant d’observateur, code d’observatoire, filtre ou cible n’est inventé. Un export peut être refusé sans empêcher les rapports exploratoires.

## 6. Protocole pilote et validation

Le [protocole détaillé](VALIDATION-PILOTE.md) lance les phases 1 et 2 avec une séance locale complète de 30 à plus de 60 minutes si disponible. Il associe inventaire exhaustif, contrôle des temps, WCS et Bayer, et qualification par usage. Les essais de détection et de photométrie deviennent des conditions des phases suivantes.

| Décision | Preuve minimale attendue |
|---|---|
| Phase 1 acceptée | Comptage réconcilié, erreurs expliquées, manifestes déterministes et empreintes inchangées |
| Phase 2 acceptée | Rapport de temps, géométrie, WCS, traitement des pixels et inconnues ; aptitude séparée par usage |
| Astrométrie possible | Référence céleste contrôlée, temps et erreurs qualifiés ; aucun défaut bloquant |
| Photométrie possible | Flux linéaires qualifiés, comparaisons et contrôle indépendants, budget d’incertitude |
| Export possible | Critères scientifiques et spécification exacte du destinataire vérifiés |

Le premier inventaire est vérifié par 25 cas synthétiques et un pilote privé avec comparaison des empreintes. Cela ne qualifie pas encore les temps, les solutions WCS ou les mesures scientifiques ; les critères correspondants restent ouverts.

**Biais et limites du cadrage :** priorité donnée à Windows 11, Python et au S50 selon la demande ; ce n’est pas une comparaison exhaustive de logiciels. Les archives disponibles peuvent favoriser les belles images plutôt que les meilleures séries scientifiques. Le pilote peut échouer faute de calibrations, de références ou d’heure fiable. Ces résultats devront être consignés aussi soigneusement qu’un succès.
